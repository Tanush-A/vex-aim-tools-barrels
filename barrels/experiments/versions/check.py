#!/usr/bin/env python3
"""One command that checks a detector version the same way every time (ground rules of 2026-12-09):

1. the pass rule (``judge.compare``, the standard margins) against a base version on the clean train frames;
2. the same on six photo-noise seeds (both sides on the same re-shot photo);
3. flicker on STILL frames (Dave: the detector is off while the robot moves): every train frame played as 11 frames
   (clean + noise seeds 1..10) through the version and the live tracker, measured by ``barrels.flicker``, the code
   ``report.py --gate`` uses. Raw: steady barrels; barrels found in some runs and not in others, of the barrels ever
   found; barrels whose box edges move over 10 % of the height; stray boxes that come and go. Shown (the tracker): barrels
   whose box goes on or off, or jumps. A version with ``hints`` or ``track`` in its spec (a live setup) is played with them;
4. the never-regress gate: the counts (``tools/report.py --gate --no-flicker`` with ``pipeline.detect_frame`` replaced
   in-process) and the flicker clause (the records of step 3 against ``results/baseline/flicker.json`` with the stored
   margins: ``flicker.compare``, exactly what ``--gate`` does for an arm).

    python check.py R1 [MORE ...] [--base today] [--jobs 8] [--skip judge,gate,flicker]

Writes results/versions/<name>/ (judge.json, judge_vs_<base>/, gate.md, flicker.json, summary.md) and prints the summary.
A version is compared with ``today`` unless ``--base`` names another version (then the gate is skipped: it is always
against the stored baseline of today). Measuring only: nothing in the repo is changed.

Options (2026-12-09, experiments/2026-12-09_noise_calib), off by default: ``--noise cal`` re-shoots the photo with the
calibrated camera noise (``barrels.camnoise``) in steps 2 and 3 and judges with the margins measured under it, read from
``--cal-dir`` (margins.json, flicker_margins.json, today's flicker run flicker.json, and copies of the stored
baseline.json and protected.json: the counts of the gate are on the photo itself and do not change with the noise);
``--out DIR`` writes the results there instead of results/versions.

``--clean`` (2026-12-13) is the cheap first stage: step 1 only, on the clean photos. A full check of one version costs
about an hour of a job slot per noise model, so candidates are screened with ``--clean`` and only finalists get steps 2 to 4.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import functools
import importlib.util
import io as sio
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, cv as bcv, flicker as fk, judge as jg, pipeline as pl, tracker as trk  # noqa: E402

OUT = ROOT / "results" / "versions"
SEEDS = (1, 2, 3, 4, 5, 6)
_D: dict = {}
LIMIT = 0
NOISE = "old"                       # "cal": the calibrated photo noise (option)
CAL_DIR = ROOT / "results" / "2026-12-09_noise_calib" / "baseline_cal"


def _paths() -> dict:
    """The stored files the judge, the gate and the flicker clause read: the defaults, or those of --cal-dir."""
    if NOISE == "old":
        return {"margins": jg.MARGINS_PATH, "flicker": fk.FLICKER_PATH, "fmargins": fk.MARGINS_PATH, "baseline": None}
    return {"margins": CAL_DIR / "margins.json", "flicker": CAL_DIR / "flicker.json", "fmargins": CAL_DIR / "flicker_margins.json",
            "baseline": CAL_DIR / "baseline.json"}


def _init(names, noise="old", seeds=None):
    global _D, NOISE, SEEDS
    if seeds is not None:
        SEEDS = tuple(seeds)
    import cv2
    cv2.setNumThreads(1)            # one core per worker: the workers are the parallelism
    _D = {n: V.make(n) for n in names}
    NOISE = noise


def _one(stem):
    f0 = jg.load_frame(stem)
    out = {}
    for s in (0,) + SEEDS:
        f = f0 if s == 0 else fk.reshot(f0, s, stem, NOISE)
        for n, d in _D.items():
            if getattr(d, "still", None):           # a version that reads the last k frames of a still camera as one picture
                # (R2, 2026-12-09): the clean photo is one frame, read unchanged; a noise seed is k re-shot copies of the
                # photo, the newest of them the same copy the base reads
                out[(s, n)] = list(d.still([f0] if s == 0 else [fk.reshot(f0, 1000 * j + s, stem, NOISE) for j in range(d.k - 1, 0, -1)] + [f]))
            else:
                if hasattr(d, "reset"):    # R2 favg: every still photo is its own scene (an empty buffer)
                    d.reset()
                out[(s, n)] = list(d(f))
    return stem, out


def row(j) -> dict:
    b, c = j.total
    g = [x for x in j.changes if x.judged and x.kind == "gained"]
    lo = [x for x in j.changes if x.judged and x.kind == "lost"]
    return {"verdict": j.result, "found": round(c.found_w, 2), "base_found": round(b.found_w, 2), "d_found": round(c.found_w - b.found_w, 2),
            "per_frame": c.found, "base_per_frame": b.found, "gained": len(g), "lost": len(lo), "extra": round(c.extra_w, 2),
            "base_extra": round(b.extra_w, 2), "clean_empty": c.clean_empty, "cluttered_empty": round(c.cluttered_empty_w, 2),
            "base_cluttered_empty": round(b.cluttered_empty_w, 2),
            "places": {p: [round(bb.found_w, 2), round(cc.found_w, 2)] for p, (bb, cc) in j.places.items()},
            "reason": j.verdict.reason}


def judge_all(names: list[str], base: str, jobs: int) -> dict:
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    if LIMIT:                                   # a smoke test of the harness only: its verdicts mean nothing
        frames = {k: (v[::max(1, len(v) // LIMIT)] if k == cnd.ORDINARY else []) for k, v in frames.items()}
        stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    runs: dict = {}
    todo = list(dict.fromkeys([base] + names))
    with Pool(jobs, initializer=_init, initargs=(todo, NOISE, SEEDS)) as pool:
        for stem, out in pool.imap_unordered(_one, stems, chunksize=2):
            for k, preds in out.items():
                r = runs.setdefault(k, jg.Run(k[1] + (f" seed {k[0]}" if k[0] else "")))
                r.boxes[stem] = preds
                r.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
    if "today" in todo:
        same = all([b.bbox for b in runs[(0, "today")].boxes[s]] == [b.bbox for b in jg.fixed_detector()(s, jg.load_frame(s))] for s in stems[:40])
        print("today identical to pipeline.detect_frame (first 40 frames):", same)
        assert same, "the version 'today' is no longer pipeline.detect_frame: a default changed"
    res = {}
    M = jg.load_margins(_paths()["margins"])
    for n in names:
        j = jg.compare(runs[(0, base)], runs[(0, n)], frames, truth, margins=M)
        (OUT / n).mkdir(parents=True, exist_ok=True)
        jg.write(j, OUT / n / f"judge_vs_{base}")
        res[n] = {"base": base, "photo_noise": NOISE, "margins": str(_paths()["margins"]), "clean": row(j),
                  "noise": [{"seed": s} | row(jg.compare(runs[(s, base)], runs[(s, n)], frames, truth, margins=M)) for s in SEEDS]}
        # per frame, by scope: normal light / harsh light without brightness 1 / brightness 1
        box = {s: [(b.color, list(b.bbox), b.source) for b in runs[(0, n)].boxes[s]] for s in stems}
        (OUT / n / "boxes.json").write_text(json.dumps(box))
        (OUT / n / f"judge_vs_{base}.json").write_text(json.dumps(res[n], indent=1))
    return res


def gate(name: str, snap: dict | None = None) -> tuple[int, str]:
    """The never-regress gate for a version. The counts: ``report.py --gate --no-flicker`` with ``pipeline.detect_frame``
    replaced in this process. The flicker clause: ``snap`` (this version's flicker run, ``flicker()`` below) against the
    stored flicker run with the stored margins, by ``flicker.compare``, which is what ``--gate`` does for an arm; done
    here so that the replay can use worker processes (they would not see the replaced ``detect_frame``)."""
    d = V.make(name)
    keep = pl.detect_frame
    busy = [False]

    def patched(frame, *a, **k):
        if busy[0]:                             # a version without a stack calls pipeline.detect_frame itself: the real one
            return keep(frame, *a, **k)         # (without this the gate of such a version called itself for ever)
        busy[0] = True
        try:
            if getattr(d, "still", None):
                return d.still([frame])     # still: one photo, no memory (R2 mask)
            if hasattr(d, "reset"):
                d.reset()                    # R2 favg: an empty buffer
            return d(frame)
        finally:
            busy[0] = False
    pl.detect_frame = patched
    try:
        spec = importlib.util.spec_from_file_location("report_tool", ROOT / "tools" / "report.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        buf = sio.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = mod.main(["--gate", "--no-flicker"] + (["--baseline", str(_paths()["baseline"])] if _paths()["baseline"] else []))
    finally:
        pl.detect_frame = keep
    text = buf.getvalue()
    line = "; ".join(l for l in text.splitlines() if l.startswith("RESULT"))
    P = _paths()
    if snap is not None and P["flicker"].exists():      # the counts ran with --no-flicker; the clause is added here, so say so
        skipped = " The flicker clause was NOT checked (--no-flicker): this is not the full check."
        line = line.replace(skipped, " (the counts; the flicker clause follows)")
        text = text.replace(skipped, " (the counts; the flicker clause follows)").replace(
            "FLICKER ON STILL FRAMES: NOT CHECKED (--no-flicker). A quick run: it does not show that this detector passes the flicker clause.",
            "FLICKER ON STILL FRAMES: from this version's own flicker run, at the end of this file.")
    if snap is None or not P["flicker"].exists():
        why = "flicker was skipped" if snap is None else f"no stored flicker run at {P['flicker']}"
        line += f" | FLICKER: not checked ({why})"
    else:
        res = fk.compare(fk.load_baseline(P["flicker"]), snap, fk.load_margins(P["fmargins"]))
        text += "\n" + fk.format_flicker(res) + "\n"
        line += " | " + fk.format_flicker(res).splitlines()[-1].strip()
        rc = rc or (0 if res.passed else 1)
    (OUT / name).mkdir(parents=True, exist_ok=True)
    (OUT / name / "gate.md").write_text(f"# gate, {name} (pipeline.detect_frame replaced in-process; the flicker clause from this version's flicker run; photo noise {NOISE})\n\n{text}")
    return rc, line


def flick_row(records) -> dict:
    """The numbers of a flicker run (``flicker.summarize``) on every train frame and on the frames the gate decides on
    (brightness 1 left out), with the names earlier summaries used for four of them."""
    def part(rows):
        s = fk.summarize(rows)
        s = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in s.items()}
        return s | {"edge_moves_over_10": s["edge_moves"], "shown_onoff": s["shown_changes"], "stray_mean": s["extra_mean"], "stray_blinking": s["strays_blinking"]}
    records = list(records)
    return {"all": part(records), "in_scope": part(fk.gated(records, fk.load_margins().not_gated))}


def _fresh_per_photo(name: str):
    """A version that remembers frames (``avg``, a sticky ``x_mask``: R2) for the flicker replay. ``flicker.frame_record``
    plays each photo as exactly 1 + len(flicker.SEEDS) frames in order, one photo after another in a worker, so the
    version forgets everything every 1 + len(SEEDS) calls: no photo's frames leak into the next photo's runs."""
    d = V.make(name)
    per = 1 + len(fk.SEEDS)
    n = [0]

    def detect(frame, hints=()):
        if n[0] % per == 0 and getattr(d, "reset", None):
            d.reset()
        n[0] += 1
        return d(frame, hints)
    return detect


def flicker(names: list[str], jobs: int, fresh: bool) -> tuple[dict, dict]:
    """(name -> its numbers, name -> its flicker run as a ``flicker.snapshot``). ``today`` is read from the stored
    flicker run of the gate (``results/baseline/flicker.json``) unless ``--fresh``; every other version is measured."""
    res, snaps = {}, {}
    stems = fk.gate_stems()
    if LIMIT:
        stems = stems[::max(1, len(stems) // LIMIT)]
    for n in names:
        if n == "today" and _paths()["flicker"].exists() and not fresh and not LIMIT:
            snaps[n] = fk.load_baseline(_paths()["flicker"])
        else:
            sp = V.spec(n)
            track, hints = trk.TrackConfig(**sp.get("track", {})), bool(sp.get("hints"))
            t0 = time.time()
            mk = functools.partial(_fresh_per_photo, n) if (sp.get("avg") or sp.get("x_mask") or sp.get("favg")) else functools.partial(V.make, n)
            records = fk.measure(mk, stems, jobs=jobs, track=track, hints=hints, noise=NOISE)
            snaps[n] = fk.snapshot(records, made=dt.date.today().isoformat(), git=bcv.git_hash(), arm=f"version {n}", track=track, hints=hints,
                                   seconds=time.time() - t0, noise=NOISE)
        res[n] = flick_row(snaps[n]["frames"])
        (OUT / n).mkdir(parents=True, exist_ok=True)
        (OUT / n / "flicker.json").write_text(json.dumps({"summary": res[n], "snapshot": snaps[n]}))
    return res, snaps


FL = [("steady", "steady barrels"), ("flickering", "flickering"), ("ever_found", "ever found"), ("share", "share"),
      ("edge_moves", "barrels with an edge moving over 10 %"), ("boxes_compared", "of"), ("strays_blinking", "stray boxes that come and go"),
      ("shown_unsteady", "shown box goes on or off"), ("shown_barrels", "of"), ("shown_jumpy", "shown box jumps"), ("shown_twice", "of"),
      ("found_mean", "found, mean of 11 runs"), ("extra_mean", "boxes off a barrel, mean"), ("clean_empty", "boxes on clean empty frames, 11 runs")]


def summary(name: str, base: str, J: dict | None, G, F: dict | None) -> str:
    L = [f"# {name} against {base}", "", V.load()[name].get("note", ""), ""]
    if J:
        c = J["clean"]
        L += ["## The pass rule", "", "| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |", "|---|---|---|---|---|---|---|---|"]
        for tag, r in [("clean", c)] + [(f"noise seed {r['seed']}", r) for r in J["noise"]]:
            L.append(f"| {tag} | {r['verdict']} | {r['base_found']} -> {r['found']} | {r['d_found']:+.2f} | {r['gained']} / {r['lost']} | {r['base_extra']} -> {r['extra']} | {r['clean_empty']} | {r['base_cluttered_empty']} -> {r['cluttered_empty']} |")
        d = [r["d_found"] for r in J["noise"]]
        L += ["", f"Noise seeds: change {min(d):+.2f} to {max(d):+.2f}, mean {np.mean(d):+.2f}; verdicts {[r['verdict'] for r in J['noise']]}." if d
              else "Noise seeds: not run (--clean, the first stage: the clean photos only).", "",
              "| place | " + base + " | " + name + " |", "|---|---|---|"]
        L += [f"| {p} | {b} | {v} |" for p, (b, v) in c["places"].items()]
        L += ["", f"Reason: {c['reason']}", ""]
    if G:
        L += ["## The never-regress gate", "", f"exit code {G[0]}: {G[1]}", ""]
    if F:
        for sc, title in (("in_scope", "Flicker on still frames (brightness 1 left out)"), ("all", "Flicker on still frames (every train frame)")):
            L += [f"## {title}", "", "| | " + " | ".join(t for _, t in FL) + " |", "|" + "---|" * (len(FL) + 1)]
            for n in dict.fromkeys([base, name]):
                if n in F:
                    L.append(f"| {n} | " + " | ".join(str(F[n][sc][k]) for k, _ in FL) + " |")
            L.append("")
    return "\n".join(L)


def main() -> int:
    global LIMIT, OUT, NOISE, CAL_DIR, SEEDS
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--base", default="today")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--skip", default="", help="comma list of judge, gate, flicker")
    ap.add_argument("--fresh", action="store_true", help="measure today's flicker again instead of reading results/versions/today/flicker.json")
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames, no gate, results under results/versions/_smoke")
    ap.add_argument("--noise", choices=("old", "cal"), default="old", help="the photo noise of the seeds and the flicker run (default old: the judge's)")
    ap.add_argument("--cal-dir", default=None, help=f"with --noise cal: the stored files measured under it (default {CAL_DIR})")
    ap.add_argument("--clean", action="store_true", help="first stage only: the pass rule on the clean photos; no noise seeds, no flicker, no gate (minutes, not hours)")
    ap.add_argument("--out", default=None, help="results folder (default results/versions)")
    a = ap.parse_args()
    skip = set(filter(None, a.skip.split(",")))
    LIMIT = a.limit
    if a.clean:
        SEEDS = ()
        skip |= {"flicker", "gate"}
    NOISE = a.noise
    if a.cal_dir:
        CAL_DIR = Path(a.cal_dir)
    if a.out:
        OUT = Path(a.out)
    if NOISE != "old":
        missing = [str(p) for p in _paths().values() if p is not None and not p.exists()]
        if missing:
            raise SystemExit(f"--noise cal: missing {missing}")
    if LIMIT:
        skip.add("gate")
        OUT = OUT / "_smoke"
    OUT.mkdir(parents=True, exist_ok=True)
    J = judge_all(a.names, a.base, a.jobs) if "judge" not in skip else {}
    F, snaps = flicker(list(dict.fromkeys([a.base] + a.names)), a.jobs, a.fresh) if "flicker" not in skip else ({}, {})
    G = {n: gate(n, snaps.get(n)) for n in a.names} if "gate" not in skip and a.base == "today" else {}
    for n in a.names:
        text = summary(n, a.base, J.get(n), G.get(n), F or None)
        (OUT / n).mkdir(parents=True, exist_ok=True)
        (OUT / n / (f"summary_vs_{a.base}.md")).write_text(text)
        print(text)
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
