#!/usr/bin/env python3
"""Run versions on every train frame (clean and photo-noise seeds) with the disk memo on, so that check.py and the
other scripts of this folder read stored boxes. Measuring only; nothing is judged here.

    python fill.py today todayK R1 R1K [--seeds 0-6] [--jobs 4]

Seed 0 is the clean frame; seeds 1..10 are ``metric.noisy`` (the six of the judge, the ten of the flicker runs).
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MEMO = ROOT / "results" / "2026-12-09_r5_addonly" / "_memo"
os.environ.setdefault("R5_MEMO", str(MEMO))
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import versions as V  # noqa: E402
import metric as M  # noqa: E402

from barrels import conditions as cnd, judge as jg  # noqa: E402

_D: dict = {}
_SEEDS: tuple = ()


def _init(names, seeds):
    global _D, _SEEDS
    _D = {n: V.make(n) for n in names}
    _SEEDS = tuple(seeds)


def _one(stem):
    f0 = jg.load_frame(stem)
    n = 0
    for s in _SEEDS:
        f = f0 if s == 0 else M.noisy(f0, s, stem)
        for d in _D.values():
            n += len(d(f))
    return stem, n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--seeds", default="0-6")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    lo, _, hi = a.seeds.partition("-")
    seeds = range(int(lo), int(hi or lo) + 1)
    stems = jg.train_frames()[cnd.ORDINARY]
    t0 = time.time()
    with Pool(a.jobs, initializer=_init, initargs=(a.names, seeds)) as pool:
        for i, (stem, n) in enumerate(pool.imap_unordered(_one, stems, chunksize=2)):
            if i % 20 == 0:
                print(f"{i:4d} / {len(stems)}  {time.time() - t0:7.0f} s  {stem}", flush=True)
    print(f"done: {a.names} seeds {a.seeds} in {time.time() - t0:.0f} s; memo {os.environ['R5_MEMO']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
