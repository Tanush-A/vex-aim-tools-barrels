#!/usr/bin/env python3
"""``experiments/versions/check.py`` against several bases in ONE pass (L-e, 2026-12-12). EXPERIMENT ONLY.

``check.py NAME --base B`` runs the base and every named version on the clean photo and six noise seeds. Judging the
same versions against today, C1s and N10S1 would run every version three times. This driver runs each version once
(the same worker code: ``check._init`` and ``check._one``), then makes every comparison from those runs with the same
calls (``judge.compare``, ``check.row``, ``check.flicker``, ``check.gate``, ``check.summary``). Nothing of the standard
check is changed: the verdict against a base is what ``check.py --base`` gives for it.

    python check_multi.py NAME [MORE ...] --bases today,C1s,N10S1 [--noise cal] [--out DIR] [--jobs 3] [--skip gate,flicker]

Writes, under ``--out``: ``<name>/judge_vs_<base>.json`` and ``summary_vs_<base>.md`` for every base, ``<name>/boxes.json``
for every version that ran (the bases too: the proof that an existing version still gives its stored boxes), and for
the named versions ``flicker.json`` and ``gate.md`` (always against today, as in ``check.py``).
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import check as C  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402


def judge_all(names: list[str], bases: list[str], jobs: int) -> dict:
    """{base: {name: the judge record of ``check.judge_all``}} from one run of every version."""
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    if C.LIMIT:                                 # a smoke test of the harness only
        frames = {k: (v[::max(1, len(v) // C.LIMIT)] if k == cnd.ORDINARY else []) for k, v in frames.items()}
        stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    runs: dict = {}
    todo = list(dict.fromkeys(bases + names))
    with Pool(jobs, initializer=C._init, initargs=(todo, C.NOISE, C.SEEDS)) as pool:
        for stem, out in pool.imap_unordered(C._one, stems, chunksize=2):
            for k, preds in out.items():
                r = runs.setdefault(k, jg.Run(k[1] + (f" seed {k[0]}" if k[0] else "")))
                r.boxes[stem] = preds
                r.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
    if "today" in todo:
        same = all([b.bbox for b in runs[(0, "today")].boxes[s]] == [b.bbox for b in jg.fixed_detector()(s, jg.load_frame(s))] for s in stems[:40])
        print("today identical to pipeline.detect_frame (first 40 frames):", same)
        assert same, "the version 'today' is no longer pipeline.detect_frame: a default changed"
    M = jg.load_margins(C._paths()["margins"])
    for n in todo:
        (C.OUT / n).mkdir(parents=True, exist_ok=True)
        box = {s: [(b.color, list(b.bbox), b.source) for b in runs[(0, n)].boxes[s]] for s in stems}
        (C.OUT / n / "boxes.json").write_text(json.dumps(box))
        if C.SEEDS:
            seeds = {str(sd): {s: [(b.color, list(b.bbox), b.source) for b in runs[(sd, n)].boxes[s]] for s in stems} for sd in C.SEEDS}
            (C.OUT / n / "boxes_seeds.json").write_text(json.dumps(seeds))
    res: dict = {}
    for base in bases:
        res[base] = {}
        for n in names:
            if n == base:
                continue
            j = jg.compare(runs[(0, base)], runs[(0, n)], frames, truth, margins=M)
            jg.write(j, C.OUT / n / f"judge_vs_{base}")
            res[base][n] = {"base": base, "photo_noise": C.NOISE, "margins": str(C._paths()["margins"]), "clean": C.row(j),
                            "noise": [{"seed": s} | C.row(jg.compare(runs[(s, base)], runs[(s, n)], frames, truth, margins=M)) for s in C.SEEDS]}
            (C.OUT / n / f"judge_vs_{base}.json").write_text(json.dumps(res[base][n], indent=1))
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--bases", default="today")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--skip", default="", help="comma list of judge, gate, flicker")
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY")
    ap.add_argument("--noise", choices=("old", "cal"), default="old")
    ap.add_argument("--out", required=True)
    ap.add_argument("--clean", action="store_true", help="stage 1 (as check.py --clean): the pass rule on the clean photos only; no seeds, no flicker, no gate")
    a = ap.parse_args()
    skip = set(filter(None, a.skip.split(",")))
    bases = a.bases.split(",")
    if a.clean:
        C.SEEDS = ()
        skip |= {"flicker", "gate"}
    C.LIMIT, C.NOISE, C.OUT = a.limit, a.noise, Path(a.out)
    if C.NOISE != "old":
        missing = [str(p) for p in C._paths().values() if p is not None and not p.exists()]
        if missing:
            raise SystemExit(f"--noise cal: missing {missing}")
    if C.LIMIT:
        skip.add("gate")
        C.OUT = C.OUT / "_smoke"
    C.OUT.mkdir(parents=True, exist_ok=True)
    J = judge_all(a.names, bases, a.jobs) if "judge" not in skip else {}
    F, snaps = C.flicker(list(dict.fromkeys(["today"] + a.names)), a.jobs, False) if "flicker" not in skip else ({}, {})
    G = {n: C.gate(n, snaps.get(n)) for n in a.names} if "gate" not in skip and "today" in bases else {}
    for base in bases:
        for n in a.names:
            if n == base:
                continue
            text = C.summary(n, base, J.get(base, {}).get(n), G.get(n) if base == "today" else None, (F or None) if base == "today" else None)
            (C.OUT / n / f"summary_vs_{base}.md").write_text(text)
            if base == "today":
                print(text)
                print()
            elif J:
                c = J[base][n]
                print(f"{n} against {base}: clean {c['clean']['verdict']} {c['clean']['base_found']} -> {c['clean']['found']} {c['clean']['d_found']:+.2f} "
                      f"({c['clean']['gained']} / {c['clean']['lost']}); boxes off a barrel {c['clean']['base_extra']} -> {c['clean']['extra']}; clean-empty {c['clean']['clean_empty']}; "
                      f"seeds {[r['verdict'] for r in c['noise']]} {[r['d_found'] for r in c['noise']]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
