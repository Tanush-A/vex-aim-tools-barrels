#!/usr/bin/env python3
"""``experiments/versions/check.py`` for several versions with DIFFERENT bases, in one pass over the frames.

It uses check.py's own functions (``_one``, ``row``, ``gate``, ``flicker``, ``summary``) and ``judge.compare``: the same
frames, the same six photo-noise seeds, the same margins. The only difference: every version and every base is run once
per frame, and a version is then compared with its own base AND with today (check.py would run the frames again for the
second base). A version's own base is the part of its name after the first ``_`` (``R3_N10S1`` -> ``N10S1``).

    python run_check.py R3_today R3_R1 R3_N10S1 [--more R3c_today,...] [--jobs 4] [--skip judge,gate,flicker] [--limit 12]

``--more``: versions that get the pass rule and the noise seeds only (no gate, no flicker).
Writes results/versions/<name>/ as check.py does (judge_vs_<base>.json, judge_vs_<base>/, boxes.json, gate.md,
flicker.json, summary_vs_<base>.md), plus boxes_seeds.json (the boxes of every noise seed). Measuring only."""
from __future__ import annotations

import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import check as C  # noqa: E402

V, jg, ct, cnd = C.V, C.jg, C.ct, C.cnd


def own_base(name: str) -> str:
    return name.split("_", 1)[1]


def row(j) -> dict:
    """check.py's row, plus the boxes off a barrel per place."""
    r = C.row(j)
    r["extra_places"] = {p: [round(bb.extra_w, 2), round(cc.extra_w, 2)] for p, (bb, cc) in j.places.items()}
    return r


def gate(name: str):
    """check.py's gate, safe for a version WITHOUT the stack (``R3_today``): such a version calls ``pipeline.detect_frame``
    itself, and check.py's gate replaces that very function, so the call would come back to itself. Here the original is
    put back while the version runs, and the replacement while the report runs."""
    import contextlib
    import importlib.util
    import io as sio
    pl = C.pl
    d = V.make(name)
    keep = pl.detect_frame

    def patched(frame, *a, **k):
        pl.detect_frame = keep
        try:
            return d(frame)
        finally:
            pl.detect_frame = patched
    pl.detect_frame = patched
    try:
        spec = importlib.util.spec_from_file_location("report_tool", C.ROOT / "tools" / "report.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        buf = sio.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = mod.main(["--gate"])
    finally:
        pl.detect_frame = keep
    (C.OUT / name).mkdir(parents=True, exist_ok=True)
    (C.OUT / name / "gate.md").write_text(f"# gate, {name} (pipeline.detect_frame replaced in-process)\n\n{buf.getvalue()}")
    return rc, "; ".join(l for l in buf.getvalue().splitlines() if l.startswith("RESULT"))


def judge(plan: dict, jobs: int) -> dict:
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    if C.LIMIT:
        frames = {k: (v[::max(1, len(v) // C.LIMIT)] if k == cnd.ORDINARY else []) for k, v in frames.items()}
        stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    todo = list(dict.fromkeys([b for bs in plan.values() for b in bs] + list(plan)))
    runs: dict = {}
    t0 = time.time()
    with Pool(jobs, initializer=C._init, initargs=(todo,)) as pool:
        for i, (stem, out) in enumerate(pool.imap_unordered(C._one, stems, chunksize=2)):
            for k, preds in out.items():
                r = runs.setdefault(k, jg.Run(k[1] + (f" seed {k[0]}" if k[0] else "")))
                r.boxes[stem] = preds
                r.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
            if (i + 1) % 20 == 0:
                print(f"  judge: {i + 1} of {len(stems)} frames, {time.time() - t0:.0f} s", flush=True)
    if "today" in todo:
        same = all([b.bbox for b in runs[(0, "today")].boxes[s]] == [b.bbox for b in jg.fixed_detector()(s, jg.load_frame(s))] for s in stems[:40])
        print("today identical to pipeline.detect_frame (first 40 frames):", same, flush=True)
        assert same, "the version 'today' is no longer pipeline.detect_frame: a default changed"
    for n in todo:
        (C.OUT / n).mkdir(parents=True, exist_ok=True)
        (C.OUT / n / "boxes.json").write_text(json.dumps({s: [(b.color, list(b.bbox), b.source) for b in runs[(0, n)].boxes[s]] for s in stems}))
        (C.OUT / n / "boxes_seeds.json").write_text(json.dumps({str(sd): {s: [(b.color, list(b.bbox), b.source) for b in runs[(sd, n)].boxes[s]] for s in stems} for sd in C.SEEDS}))
    res: dict = {}
    for n, bases in plan.items():
        for base in bases:
            j = jg.compare(runs[(0, base)], runs[(0, n)], frames, truth)
            jg.write(j, C.OUT / n / f"judge_vs_{base}")
            res[(n, base)] = {"base": base, "clean": row(j),
                              "noise": [{"seed": s} | row(jg.compare(runs[(s, base)], runs[(s, n)], frames, truth)) for s in C.SEEDS]}
            (C.OUT / n / f"judge_vs_{base}.json").write_text(json.dumps(res[(n, base)], indent=1))
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--more", default="")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--skip", default="")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    skip = set(filter(None, a.skip.split(",")))
    more = list(filter(None, a.more.split(",")))
    C.LIMIT = a.limit
    if C.LIMIT:
        skip.add("gate")
        C.OUT = C.OUT / "_smoke"
    C.OUT.mkdir(parents=True, exist_ok=True)
    plan = {n: list(dict.fromkeys([own_base(n), "today"])) for n in a.names} | {n: [own_base(n)] for n in more}
    J = judge(plan, a.jobs) if "judge" not in skip else {}
    for (n, base), r in J.items():
        c, d = r["clean"], [x["d_found"] for x in r["noise"]]
        print(f"{n:12s} vs {base:6s} clean {c['verdict']:20s} {c['base_found']} -> {c['found']} ({c['d_found']:+.2f}) g/l {c['gained']}/{c['lost']} off-barrel {c['base_extra']} -> {c['extra']} "
              f"clean-empty {c['clean_empty']} | seeds {min(d):+.2f}..{max(d):+.2f} mean {sum(d) / len(d):+.2f} {[x['verdict'][:4] for x in r['noise']]} "
              f"off-barrel mean {sum(x['base_extra'] for x in r['noise']) / len(d):.2f} -> {sum(x['extra'] for x in r['noise']) / len(d):.2f}", flush=True)
    G = {}
    if "gate" not in skip:
        for n in a.names:
            G[n] = gate(n)
            print("gate", n, G[n], flush=True)
    F = {}
    if "flicker" not in skip:                       # a version measured before (its flicker.json is there) is read, not run again
        want = list(dict.fromkeys([b for n in a.names for b in plan[n]] + a.names))
        F = {n: json.loads((C.OUT / n / "flicker.json").read_text())["summary"] for n in want if (C.OUT / n / "flicker.json").exists()}
        todo = [n for n in want if n not in F]
        if todo:
            F |= C.flicker(todo, a.jobs, True)
    for n in list(a.names) + more:
        for base in plan[n]:
            jr = J.get((n, base))
            if jr is None and (C.OUT / n / f"judge_vs_{base}.json").exists():
                jr = json.loads((C.OUT / n / f"judge_vs_{base}.json").read_text())
            text = C.summary(n, base, jr, G.get(n) if base == "today" else None, F if (F and n in F and base in F) else None)
            (C.OUT / n / f"summary_vs_{base}.md").write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
