#!/usr/bin/env python3
"""Round 2, part 3 (PREREG addendum): one picture per barrel D-W loses. Train frames only.

    python barrels/experiments/2026-12-02_imgcorr/losses.py [ARM_DIR]   (default judge_D_exposure_halfgray_W)

Four panels per lost barrel, cropped around it: (1) original, hand box green, today's boxes; (2) original, D-W's
boxes; (3) paint of the color step on the original; (4) paint on the corrected picture. Box colors: yellow orange
barrel, cyan blue barrel. Writes results/2026-12-02_imgcorr/losses/<n>_<stem>.png and losses.txt (the box numbers).
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corr  # noqa: E402

from barrels import judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

RES = corr.BARRELS / "results" / "2026-12-02_imgcorr"
BOX = {ORANGE: (0, 255, 255), BLUE: (255, 255, 0)}
PAINT = {ORANGE: (0, 140, 255), BLUE: (255, 80, 0)}
S = 260


def crop(img, bb):
    x0, y0, x1, y1 = bb
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    half = max(60, int(1.0 * max(x1 - x0, y1 - y0)))
    a0, b0 = int(cx - half), int(cy - half)
    out = np.zeros((2 * half, 2 * half, 3), np.uint8)
    xa, ya, xb, yb = max(0, a0), max(0, b0), min(img.shape[1], a0 + 2 * half), min(img.shape[0], b0 + 2 * half)
    out[ya - b0:yb - b0, xa - a0:xb - a0] = img[ya:yb, xa:xb]
    return cv2.resize(out, (S, S), interpolation=cv2.INTER_NEAREST)


def draw(img, preds, gt=None):
    img = img.copy()
    if gt is not None:
        cv2.rectangle(img, (gt[0], gt[1]), (gt[2] - 1, gt[3] - 1), (0, 255, 0), 1)
    for p in preds:
        x0, y0, x1, y1 = p.bbox
        cv2.rectangle(img, (x0, y0), (x1 - 1, y1 - 1), BOX[p.color], 2)
    return img


def painted(bgr, mask):
    img = (bgr.astype(np.float32) * 0.45).astype(np.uint8)
    for c, col in PAINT.items():
        img[mask == c] = col
    return img


def label(img, t):
    cv2.rectangle(img, (0, 0), (S, 14), (0, 0, 0), -1)
    cv2.putText(img, t, (2, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1, cv2.LINE_AA)
    return img


def main() -> None:
    arm_dir = sys.argv[1] if len(sys.argv) > 1 else "judge_D_exposure_halfgray_W"
    name, mode = "D_exposure_halfgray", "W"
    rows = [r for r in csv.DictReader((RES / arm_dir / "changes.csv").open()) if r["kind"] == "lost"]
    out = RES / "losses"
    out.mkdir(exist_ok=True)
    model = pl.default_model()
    base, cand = jg.fixed_detector(), corr.detector_for(name, mode)
    txt = []
    for i, r in enumerate(rows, 1):
        s = r["stem"]
        f = jg.load_frame(s)
        gt = tuple(int(v) for v in r["bbox"].split())
        pb, pc = base(s, f), cand(s, f)
        fc = pl.Frame.from_image(corr.CORRECTIONS[name](np.asarray(f.bgr)))
        m0, m1 = pl.segment(f, model)[0], pl.segment(fc, model)[0]
        bgr = np.asarray(f.bgr)
        panels = [label(crop(draw(bgr, pb, gt), gt), f"today  {s[5:]}"), label(crop(draw(bgr, pc, gt), gt), f"D-W  {r['color']} {r['before']}->{r['after']}"),
                  label(crop(painted(bgr, m0), gt), "paint, original"), label(crop(painted(fc.bgr, m1), gt), "paint, corrected")]
        cv2.imwrite(str(out / f"{i:02d}_{s}.png"), np.hstack(panels))
        near = lambda ps: [(("orange" if p.color == ORANGE else "blue"), tuple(int(v) for v in p.bbox)) for p in ps
                           if p.bbox[0] < gt[2] and p.bbox[2] > gt[0] and p.bbox[1] < gt[3] and p.bbox[3] > gt[1]]
        txt.append(f"{i:02d} {s} {r['color']} gt {gt} {r['before']}->{r['after']}\n   today {near(pb)}\n   D-W   {near(pc)}")
    (RES / "losses.txt").write_text("\n".join(txt) + "\n")
    print("\n".join(txt))


if __name__ == "__main__":
    main()
