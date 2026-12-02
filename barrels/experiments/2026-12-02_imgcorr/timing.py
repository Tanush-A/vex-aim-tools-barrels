#!/usr/bin/env python3
"""ms per frame of each correction alone, one process, every ordinary train frame (run.py's timing ran 6 workers at
once). Also today's default pipeline on the same frames, for scale. Writes results/2026-12-02_imgcorr/timing_single.json.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corr  # noqa: E402

from barrels import conditions as cnd, judge as jg, pipeline as pl  # noqa: E402


def main() -> None:
    stems = jg.train_frames()[cnd.ORDINARY]
    t = {n: [] for n in corr.CORRECTIONS} | {"_default_pipeline": []}
    for s in stems:
        f = jg.load_frame(s)
        bgr = np.asarray(f.bgr)
        for n, fn in corr.CORRECTIONS.items():
            t0 = time.perf_counter(); fn(bgr); t[n].append(time.perf_counter() - t0)
        t0 = time.perf_counter(); pl.detect_frame(f); t["_default_pipeline"].append(time.perf_counter() - t0)
    out = {n: {"mean_ms": round(1000 * float(np.mean(v)), 2), "median_ms": round(1000 * float(np.median(v)), 2)} for n, v in t.items()}
    out["_frames"] = len(stems)
    p = corr.BARRELS / "results" / "2026-12-02_imgcorr" / "timing_single.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
