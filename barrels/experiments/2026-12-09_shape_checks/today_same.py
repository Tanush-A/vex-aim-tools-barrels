#!/usr/bin/env python3
"""The switch-off check: the version ``today`` (through arms.make, with this branch's ``shape`` key present in the code)
gives the same boxes as ``pipeline.detect_frame`` on every train frame, and found is still 168.08 of 219.

    python today_same.py [--jobs 3]
"""
import argparse
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg, pipeline as pl  # noqa: E402


def _one(stem):
    f = jg.load_frame(stem)
    a = list(V.make("today")(f))
    b = list(pl.detect_frame(f))
    return stem, a, [x.bbox for x in a] == [x.bbox for x in b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    j = ap.parse_args().jobs
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    run = jg.Run("today")
    same = True
    with Pool(j) as p:
        for stem, boxes, ok in p.imap_unordered(_one, stems, chunksize=2):
            same &= ok
            run.boxes[stem] = boxes
            run.counts[stem] = ct.classify_frame(stem, boxes, truth.gts[stem], truth.clean[stem])
    jd = jg.compare(run, run, frames, truth)
    print("identical boxes on every frame:", same)
    print("found:", round(jd.total[1].found_w, 2), "of", jd.total[1].placements)


if __name__ == "__main__":
    main()
