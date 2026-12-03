#!/usr/bin/env python3
"""ms per frame of each stack arm and of today's default, one process, every ordinary train frame (run alone).
Writes results/2026-12-02_stack/timing.json."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stack  # noqa: E402

from barrels import conditions as cnd, judge as jg, pipeline as pl  # noqa: E402


def main() -> None:
    stems = jg.train_frames()[cnd.ORDINARY]
    dets = {"today": lambda s, f: pl.detect_frame(f)} | {a: stack.detector(a) for a in ("S1", "S2", "S3", "S4")}
    t = {n: [] for n in dets}
    for s in stems:
        f = jg.load_frame(s)
        for n, d in dets.items():
            t0 = time.perf_counter(); d(s, f); t[n].append(time.perf_counter() - t0)
    out = {n: {"mean_ms": round(1000 * float(np.mean(v)), 1), "median_ms": round(1000 * float(np.median(v)), 1),
               "p90_ms": round(1000 * float(np.percentile(v, 90)), 1)} for n, v in t.items()} | {"_frames": len(stems)}
    (stack.BARRELS / "results" / "2026-12-02_stack" / "timing.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
