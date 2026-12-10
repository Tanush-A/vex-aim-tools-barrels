#!/usr/bin/env python3
"""R2 cheap checks (PREREG part B, design points 3 and 4), measuring only:

1. On one clean photo an averaging version is its base (the first frame of a scene is used alone): boxes identical on
   N train frames for each base, with a fresh buffer and with check.py's reuse-and-reset.
2. The "real" noise model reproduces the audit's numbers (neighbour correlation, 4-frame mean ratio).
3. Cost of the averaging itself (push of one 640 x 480 frame, k = 4), and the guard on the recordings: resets on
   moving pairs and on still pairs (the audit's still rule).

    python check_avg.py [--n 30]   -> results/2026-12-09_r2_average/check_avg.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402
import audit as AU  # noqa: E402
import yard as Y  # noqa: E402

from barrels import conditions as cnd, frameavg as fa, io, judge as jg  # noqa: E402

OUT = AU.OUT.parent


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=30)
    a = ap.parse_args()
    res = {}
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    stems = stems[:: max(1, len(stems) // a.n)][: a.n]
    same = {}
    for base in ("today", "R1", "N10S1_live"):
        for arm in (f"{base}_avg4", f"{base}_lr4"):
            b, reuse = V.make(base), V.make(arm)
            ok = True
            for s in stems:
                f = jg.load_frame(s)
                fresh = V.make(arm)
                reuse.reset()
                want = [(x.color, x.bbox) for x in b(f)]
                ok &= want == [(x.color, x.bbox) for x in fresh(f)] == [(x.color, x.bbox) for x in reuse(f)]
            same[arm] = ok
    res["clean_identical"] = same
    print("1. clean photo, averaging version == base:", same)

    f0 = jg.load_frame(stems[len(stems) // 2]).bgr
    fr = Y.real_noise_seq(f0, range(1, 25), "x")
    sim = AU.noise_stats(fr)
    res["real_model"] = {k: sim[k] for k in ("pixel_sd_all", "spatial", "temporal_corrected", "avg4_ratio", "gain_sd_pct")}
    print("2. real model:", res["real_model"])

    A = fa.FrameAverager(fa.AvgConfig(k=4, guard=True))
    frames = Y.real_noise_seq(f0, range(1, 41), "x")
    t0 = time.perf_counter()
    for f in frames:
        A.push(f)
    dt = (time.perf_counter() - t0) / len(frames) * 1000
    A2 = fa.FrameAverager(fa.AvgConfig(k=4, mode="logratio"))
    t0 = time.perf_counter()
    for f in frames:
        A2.push(f)
    dt2 = (time.perf_counter() - t0) / len(frames) * 1000
    res["ms_per_frame"] = {"pixels_k4": round(dt, 2), "logratio_k4": round(dt2, 2)}
    print("3a. ms per frame (shared machine):", res["ms_per_frame"])

    aud = json.loads((AU.OUT / "audit.json").read_text())
    tab = {"still": [0, 0], "moving": [0, 0]}
    per = {}
    for c in aud["clips"]:
        A = fa.FrameAverager(fa.AvgConfig(k=4))
        files = sorted((AU.RECS / c["clip"]).glob("frame_*.png"))
        r = []
        for i, f in enumerate(files):
            before = A.resets
            A.push(io.load_image(f))
            if i == 0:
                continue
            tripped = A.resets > before
            kind = "still" if c["pairs"][i - 1]["still"] else "moving"
            tab[kind][0] += tripped
            tab[kind][1] += 1
            r.append(int(tripped))
        per[c["clip"]] = "".join(map(str, r))
    res["guard_on_recordings"] = {"trips/pairs": tab, "per_clip": per}
    print("3b. guard resets on recordings (trips, pairs):", tab)
    for k, v in per.items():
        print(f"   {k}: {v}")
    (OUT / "check_avg.json").write_text(json.dumps(res, indent=1, default=float))
    return 0


if __name__ == "__main__":
    sys.exit(main())
