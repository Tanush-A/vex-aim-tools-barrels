#!/usr/bin/env python3
"""Time per stage of pipeline.detect_frame on the ordinary train frames (Dave: what frame rate can we get?). Measuring
only: every stage is wrapped with a timer, nothing in the detector changes, and the boxes are checked to be the same
as an untimed run.

    python barrels/experiments/2026-11-30_timing/time_stages.py [--reps 3]

Each frame is run --reps times (after one warm-up frame); per frame and stage the median of the reps is kept. Writes
results/2026-11-30_timing/{per_frame.csv, summary.md}.
"""
from __future__ import annotations

import argparse
import csv
import platform
import statistics
import subprocess
import time
from collections import defaultdict

import numpy as np

from barrels import contrast as cn, detector as det, io, judge as jg, pipeline as pl

OUT = io.PKG_ROOT / "results" / "2026-11-30_timing"

DET_STAGES = ["sandwiches", "find_pieces", "find_stripes", "boxes_from_stripes", "closeup_pieces", "drop_seen_through",
              "caps_behind", "post_pairs", "half_stripes", "drop_single_reading"]
CN_STEPS = ["respond", "find", "features", "measure", "paint"]

times: dict = defaultdict(float)     # stage name -> seconds, for the frame being run
ctx = ["main"]                        # "main" = the detector's first run; "rerun" = its run inside the contrast stage
seen_calls: dict = defaultdict(int)


def wrap(mod, name, label_of):
    f = getattr(mod, name)

    def timed(*a, **k):
        label = label_of(name)
        t = time.perf_counter()
        try:
            return f(*a, **k)
        finally:
            times[label] += time.perf_counter() - t
    setattr(mod, name, timed)
    return f


def det_label(name):
    if name == "drop_seen_through":                  # runs twice: stage 5, then stage 9
        seen_calls[ctx[0]] += 1
        name = "drop_seen_through (5)" if seen_calls[ctx[0]] == 1 else "drop_seen_through (9)"
    return f"det:{name}" if ctx[0] == "main" else "contrast:detector re-run"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=3)
    args = ap.parse_args()
    stems = jg.train_frames()["ordinary"]
    jg.require_train(stems)
    frames = {s: jg.load_frame(s) for s in stems}
    model = pl.default_model()
    truth = {s: [b.bbox for b in pl.detect_frame(frames[s], model)] for s in stems}   # untimed answer, to compare

    orig_seg = wrap(pl, "segment", lambda n: "color step (segment)")
    for n in DET_STAGES:
        wrap(det, n, det_label)
    for n in CN_STEPS:
        wrap(cn, n, lambda n: f"contrast:{n}")
    orig_add = cn.add_boxes

    def add_boxes(*a, **k):
        ctx[0] = "rerun"
        seen_calls["rerun"] = 0
        t = time.perf_counter()
        try:
            return orig_add(*a, **k)
        finally:
            times["contrast (stage 11) total"] += time.perf_counter() - t
            ctx[0] = "main"
    cn.add_boxes = add_boxes

    pl.detect_frame(frames[stems[0]], model)          # warm-up
    rows, same = [], True
    for s in stems:
        reps = []
        for _ in range(args.reps):
            times.clear(); seen_calls.clear(); ctx[0] = "main"
            t = time.perf_counter()
            boxes = pl.detect_frame(frames[s], model)
            times["TOTAL detect_frame"] = time.perf_counter() - t
            reps.append(dict(times))
            same &= [b.bbox for b in boxes] == truth[s]
        keys = set().union(*reps)
        rows.append({"stem": s, **{k: statistics.median(r.get(k, 0.0) for r in reps) * 1000 for k in keys}})
    cols = ["color step (segment)"] + [f"det:{n}" for n in DET_STAGES if n != "drop_seen_through"][:5] \
        + ["det:drop_seen_through (5)"] + [f"det:{n}" for n in ("caps_behind", "post_pairs", "half_stripes")] \
        + ["det:drop_seen_through (9)", "det:drop_single_reading"] + [f"contrast:{n}" for n in CN_STEPS] \
        + ["contrast:detector re-run", "contrast (stage 11) total", "TOTAL detect_frame"]
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "per_frame.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["stem"] + cols)
        w.writeheader()
        for r in rows:
            w.writerow({"stem": r["stem"], **{c: f"{r.get(c, 0.0):.2f}" for c in cols}})
    cpu = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip()
    lines = [f"# Stage times, pipeline.detect_frame, {len(stems)} ordinary train frames ({args.reps} reps, median kept)",
             "", f"Machine: {cpu or platform.processor()}, Python {platform.python_version()}, numpy {np.__version__}. "
             f"Boxes identical to an untimed run: {'yes' if same else 'NO'}.", "",
             "| stage | mean ms | median ms | 90th pct ms | worst ms | share of total |", "|---|---|---|---|---|---|"]
    tot_mean = statistics.mean(r["TOTAL detect_frame"] for r in rows)
    for c in cols:
        v = sorted(r.get(c, 0.0) for r in rows)
        lines.append(f"| {c} | {statistics.mean(v):.1f} | {statistics.median(v):.1f} | {np.percentile(v, 90):.1f} | {v[-1]:.1f} | "
                     f"{100 * statistics.mean(v) / tot_mean:.0f} % |")
    worst = max(rows, key=lambda r: r["TOTAL detect_frame"])
    lines += ["", f"Slowest frame: {worst['stem']} ({worst['TOTAL detect_frame']:.0f} ms)."]
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
