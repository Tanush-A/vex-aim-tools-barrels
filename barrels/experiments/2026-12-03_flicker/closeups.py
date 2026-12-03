"""Close-up boxes (stage 4) on the train frames, clean and 3 noise seeds: how much of its box the piece's own pixels
fill, for true close-ups and for close-ups on no barrel (B10, the blinking boxes on wood grain). Measuring only."""
from __future__ import annotations

import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ftrace as tr  # noqa: E402
import metric as M  # noqa: E402

from barrels import counting as ct, judge  # noqa: E402


def work(stem):
    f0 = judge.load_frame(stem)
    t_ = judge.load_truth([stem])
    gts = t_.gts[stem]
    out = []
    for s in (0, 1, 2, 3):
        f = f0 if s == 0 else M.noisy(f0, s, stem)
        t = tr.trace(f)
        fc = ct.classify_frame(stem, t["boxes"], gts, t_.clean[stem])
        for b, st, state in zip(t["boxes"], t["stages"], fc.boxes):
            if st != "closeup":
                continue
            x0, y0, x1, y1 = b.bbox
            m = t["mask"][y0:y1, x0:x1]
            fill = float(np.isin(m, (1, 2)).mean())
            rows = np.isin(m, (1, 2)).mean(1)
            out.append((stem, s, state, round(fill, 3), round(float((rows > 0.5).mean()), 3), b.bbox, b.area))
    return out


if __name__ == "__main__":
    stems = sorted(judge.train_frames()["ordinary"])
    with Pool(9) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    for r in sorted(rows, key=lambda r: r[3]):
        print(r[2][:7], r[3], r[4], r[0][5:], r[1], r[5], r[6])
