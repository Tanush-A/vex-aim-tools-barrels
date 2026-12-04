"""The close-up boxes (stage 4) again: is a true close-up a solid patch where a box on wood grain is streaks? For an
arm's color mask, clean and 3 noise seeds: per close-up box, on a barrel or not,
- fill: the share of the box painted a barrel color;
- open: the share left after an opening with a square a tenth of the box's width (thin streaks vanish);
- big: the largest connected patch after that opening, as a share of the box.
Measuring only.    python closeups2.py N10"""
import dataclasses, sys
from multiprocessing import Pool
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A
from flick_cause import noisy
from barrels import counting as ct, detector as det, judge as jg
ARM = sys.argv[1]


def work(stem):
    f0 = jg.load_frame(stem); t = jg.load_truth([stem])
    dc = dataclasses.replace(det.DetConfig(), **A.ARMS[ARM].get("det", {}))
    out = []
    for s in range(4):
        m = A.color_mask(ARM, f0 if s == 0 else noisy(f0, s, stem))
        bs = det.detect(m, dc, A.CAM)
        fc = ct.classify_frame(stem, bs, t.gts[stem], t.clean[stem])
        for b, st in zip(bs, fc.boxes):
            if b.source != "det1":
                continue
            x0, y0, x1, y1 = b.bbox
            sub = np.isin(m[y0:y1, x0:x1], (1, 2)).astype(np.uint8)
            k = max(3, int(round(0.1 * (x1 - x0))))
            op = cv2.morphologyEx(sub, cv2.MORPH_OPEN, np.ones((k, k), np.uint8))
            n, lab, stt, _ = cv2.connectedComponentsWithStats(op, connectivity=8)
            big = max((int(stt[i][4]) for i in range(1, n)), default=0) / sub.size
            out.append((stem, s, st in ("found", "off"), st, b.bbox, round(float(sub.mean()), 2), round(float(op.mean()), 2), round(big, 2)))
    return out


if __name__ == "__main__":
    stems = sorted(jg.train_frames()["ordinary"])
    with Pool(3) as p:
        rows = [r for rs in p.map(work, stems) for r in rs]
    for on in (True, False):
        sel = [r for r in rows if r[2] == on]
        print(f"== close-up boxes {'on a barrel' if on else 'NOT on a barrel'}: {len(sel)} (over clean + 3 noise runs)")
        for j, nm in ((5, "fill"), (6, "open"), (7, "big")):
            v = np.array([r[j] for r in sel])
            print(f"   {nm:5s} min {v.min():.2f}  p10 {np.percentile(v, 10):.2f}  median {np.median(v):.2f}  p90 {np.percentile(v, 90):.2f}  max {v.max():.2f}")
    print("the lowest 'big' on a barrel:")
    for r in sorted([r for r in rows if r[2]], key=lambda r: r[7])[:8]:
        print("   ", r[0][5:], "seed", r[1], r[4], "fill", r[5], "open", r[6], "big", r[7])
    print("NOT on a barrel, all:")
    for r in sorted([r for r in rows if not r[2]], key=lambda r: -r[7]):
        print("   ", r[0][5:], "seed", r[1], r[3], r[4], "fill", r[5], "open", r[6], "big", r[7])
