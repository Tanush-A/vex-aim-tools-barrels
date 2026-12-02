"""Crops of every box an arm adds and every box it drops against today, on the ordinary train frames (PREREG.md: every
new box and every lost barrel is looked at). One sheet per arm: results/2026-12-02_weak_stripe/crops_<arm>.png, and a
CSV of the boxes with what they are on (a hand box of which color, or nothing).

    python barrels/experiments/2026-12-02_weak_stripe/crops.py A
"""
from __future__ import annotations

import csv
import sys

import cv2
import numpy as np

from barrels import counting as ct, judge
from barrels.io import BLUE, ORANGE

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from run import OUT, make  # noqa: E402

COL = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}   # BGR for drawing: orange / blue


def crop(frame, box, gts, other, tag):
    img = frame.bgr.copy()
    for g in gts:
        cv2.rectangle(img, g.bbox[:2], (g.bbox[2] - 1, g.bbox[3] - 1), (0, 255, 0), 1)
    for o in other:
        cv2.rectangle(img, o.bbox[:2], (o.bbox[2] - 1, o.bbox[3] - 1), (160, 160, 160), 1)
    cv2.rectangle(img, box.bbox[:2], (box.bbox[2] - 1, box.bbox[3] - 1), COL.get(box.color, (255, 0, 255)), 2)
    x0, y0, x1, y1 = box.bbox
    p = max(20, (x1 - x0) // 2)
    c = img[max(0, y0 - p):y1 + p, max(0, x0 - p):x1 + p]
    c = cv2.resize(c, (200, int(200 * c.shape[0] / max(1, c.shape[1]))))[:260]
    out = np.zeros((290, 200, 3), np.uint8)
    out[:c.shape[0]] = c
    cv2.putText(out, tag[:34], (2, 278), cv2.FONT_HERSHEY_SIMPLEX, 0.33, (255, 255, 255), 1)
    return out


def main(arm: str) -> int:
    frames = judge.train_frames()["ordinary"]
    truth = judge.load_truth(frames)
    cand, base = make(arm), make("today")
    tiles, rows = [], []
    for s in frames:
        f = judge.load_frame(s)
        a, b = cand(s, f), base(s, f)
        same = lambda x, ys: any(y.bbox == x.bbox and y.color == x.color for y in ys)  # noqa: E731
        gts = truth.gts[s]
        for kind, boxes, other in (("new", [x for x in a if not same(x, b)], b), ("dropped", [x for x in b if not same(x, a)], a)):
            for x in boxes:
                on = [g for g in gts if ct.is_on(x, g)]
                what = ("on " + ("own-color" if on[0].color == x.color else "other-color") + " barrel") if on else "on NO barrel"
                col = "orange" if x.color == ORANGE else "blue"
                rows.append({"stem": s, "kind": kind, "color": col, "bbox": " ".join(map(str, x.bbox)), "source": x.source, "what": what})
                tiles.append(crop(f, x, gts, other, f"{kind} {col} {what[3:]} {s[5:]}"))
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f"crops_{arm}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["stem", "kind", "color", "bbox", "source", "what"])
        w.writeheader(); w.writerows(rows)
    if tiles:
        n = 6
        tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % n)
        sheet = np.vstack([np.hstack(tiles[i:i + n]) for i in range(0, len(tiles), n)])
        cv2.imwrite(str(OUT / f"crops_{arm}.png"), sheet)
    for r in rows:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "A"))
