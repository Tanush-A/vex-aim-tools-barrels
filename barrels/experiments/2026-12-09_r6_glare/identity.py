#!/usr/bin/env python3
"""The switch is off by default: ``today`` (pipeline.detect_frame) on this branch must still find 168.08 of 219
placements, and a version with ``x_glare_min = 0`` given explicitly must draw the same boxes on every train frame.

    python identity.py [--jobs 3]
"""
from __future__ import annotations

import argparse
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg, pipeline as pl  # noqa: E402

_OFF = None


def _one(stem):
    global _OFF
    if _OFF is None:
        _OFF = V.make({"contrast": {"x_glare_min": 0.0}})
    f = jg.load_frame(stem)
    a = pl.detect_frame(f)
    b = _OFF(f)
    return stem, a, [x.bbox for x in a] == [x.bbox for x in b] and [x.color for x in a] == [x.color for x in b]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    run = jg.Run("today")
    same = 0
    with Pool(a.jobs) as pool:
        for stem, preds, eq in pool.imap_unordered(_one, stems, chunksize=2):
            run.boxes[stem] = preds
            run.counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
            same += eq
    j = jg.compare(run, run, frames, truth)
    b, c = j.total
    print(f"today on this branch: found {c.found_w:.2f} of {c.placements} placements (per frame {c.found}); "
          f"boxes not on a barrel {c.extra_w:.2f}; switch off given explicitly draws the same boxes on {same} of {len(stems)} frames")
    return 0 if abs(c.found_w - 168.08) < 0.01 and same == len(stems) else 1


if __name__ == "__main__":
    sys.exit(main())
