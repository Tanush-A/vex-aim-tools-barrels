"""Look at frames by eye: per arm one row: the picture with the arm's boxes (true barrels thin white) and its color
mask. ``python look.py OUTDIR arm1,arm2 stem1 stem2 ...`` (a stem may be a path to a picture). Measuring only."""
import sys
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A
from barrels import judge, pipeline as pl
COL = {1: (0, 140, 255), 2: (255, 120, 0)}
out, names, stems = Path(sys.argv[1]), sys.argv[2].split(","), sys.argv[3:]
out.mkdir(parents=True, exist_ok=True)
D = {n: A.make(n) for n in names}
for stem in stems:
    if "/" in stem:
        bgr = cv2.imread(stem); f = pl.Frame.from_image(bgr); gts = []; stem = Path(stem).stem
    else:
        f = judge.load_frame(stem); bgr = np.asarray(f.bgr); gts = judge.load_truth([stem]).gts[stem]
    rows = []
    for n in names:
        im = bgr.copy()
        for g in gts: cv2.rectangle(im, tuple(g.bbox[:2]), tuple(g.bbox[2:]), (255, 255, 255), 1)
        for b in D[n](f): cv2.rectangle(im, tuple(b.bbox[:2]), tuple(b.bbox[2:]), COL.get(b.color, (0, 255, 0)), 3)
        cv2.putText(im, n, (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
        m = A.color_mask(n, f); v = np.full(bgr.shape, 40, np.uint8); v[m == 1] = COL[1]; v[m == 2] = COL[2]; v[:50] //= 3
        rows.append(np.hstack([im, v]))
    cv2.imwrite(str(out / f"{stem}.jpg"), cv2.resize(np.vstack(rows), None, fx=0.5, fy=0.5), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(stem)
