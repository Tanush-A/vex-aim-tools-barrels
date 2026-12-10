#!/usr/bin/env python3
"""Step 5: the simulator's prediction of boxes coming and going on the audit's still stretches, old model against the
calibrated one against the real camera. Today's detector (``pipeline.detect_frame``). No train frame is read.

For each of the audit's 9 still stretches (n frames): the real frames as recorded (``audit.flicker``); and for each of
three source frames (first, middle, last) n re-shots by a model, seeds 1..n, run through the same code; the model's
number is the mean over the three sources (the audit's method, ``audit.det_task``).

    python rec_pred.py [--jobs 4]  -> results/2026-12-09_noise_calib/rec_pred.json, rec_pred.md
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "2026-12-09_r2_average"))
import audit as AU  # noqa: E402
import calib as CB  # noqa: E402

from barrels import camnoise as cnz, io, pipeline as pl  # noqa: E402

OUT = CB.OUT
KEYS = ("come_go", "flips", "one_frame", "boxes_per_frame", "shown_onoff", "shown_jumps")


def task(args):
    kind, s, src = args
    import cv2
    cv2.setNumThreads(1)
    files = sorted((AU.RECS / s["clip"]).glob("frame_*.png"))[s["i0"]:s["i1"]]
    if kind == "real":
        frames = [io.load_image(f) for f in files]
    else:
        base = io.load_image(files[src])
        tag = f"{s['name']}:{src}"
        fn = cnz.noisy_bgr_old if kind == "old" else cnz.noisy_bgr_cal
        frames = [fn(base, k, tag) for k in range(1, len(files) + 1)]
    per = [list(pl.detect_frame(pl.Frame.from_image(f))) for f in frames]
    return kind, s["name"], src, AU.flicker(per)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    S = CB.stretches()
    tasks = []
    for s in S:
        n = s["i1"] - s["i0"]
        tasks.append(("real", s, None))
        for src in (0, n // 2, n - 1):
            tasks += [("old", s, src), ("cal", s, src)]
    got: dict = {}
    with Pool(a.jobs) as pool:
        for kind, name, src, out in pool.imap_unordered(task, tasks):
            got.setdefault(name, {}).setdefault(kind, []).append(out)
    rows = []
    tot = {k: {kk: 0.0 for kk in KEYS} for k in ("real", "old", "cal")}
    for s in S:
        g = got[s["name"]]
        r = {"stretch": s["name"], "frames": s["i1"] - s["i0"], "real": g["real"][0]}
        for kind in ("old", "cal"):
            r[kind] = {k: round(float(np.mean([x[k] for x in g[kind]])), 2) for k in KEYS}
        for kind in tot:
            for k in KEYS:
                tot[kind][k] += r[kind][k]
        rows.append(r)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "rec_pred.json").write_text(json.dumps({"rows": rows, "total": tot}, indent=1))
    cell = lambda x: " / ".join(f"{x[k]:g}" for k in KEYS)  # noqa: E731
    L = ["# Step 5: boxes that come and go on the still recordings: real camera, old model, calibrated model", "",
         "Today's detector. Per stretch: " + " / ".join(KEYS) + " (the audit's measure: clusters of boxes over the stretch; a model's "
         "number is the mean over three source frames, each re-shot as many times as the stretch has frames).", "",
         "| stretch | frames | real | old model | calibrated |", "|---|---:|---|---|---|"]
    for r in rows:
        L.append(f"| {r['stretch']} | {r['frames']} | {cell(r['real'])} | {cell(r['old'])} | {cell(r['cal'])} |")
    L.append(f"| **all** | {sum(r['frames'] for r in rows)} | {cell(tot['real'])} | {cell(tot['old'])} | {cell(tot['cal'])} |")
    (OUT / "rec_pred.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
