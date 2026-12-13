#!/usr/bin/env python3
"""Pictures for step 1 (looking only): one frame of a version's flicker replay, as stage 12 saw it. Left: the picture
stage 12 read (brightened), with the true barrels (green), the boxes stage 12 added (white) and refused (gray), every
other box thin in its color. Right: the paint. Dim orange / dim blue = painted before stage 12; bright orange / bright
blue = stage 12's paint in clumps the rule keeps; magenta = stage 12's paint in clumps the rule drops (``--rule``; none
= nothing dropped, and with ``--core C`` clumps under C x the stripe height are shown magenta without changing a box).

    python look.py C1s STEM --runs 0 5 [--noise cal] [--crop X0 Y0 X1 Y1] [--zoom 3] [--core 1.0]
        -> results/2026-12-12_lb_specks/look/<name>_<stem>_r<run>.jpg
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, flicker as fk, judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

R = ROOT / "results" / "2026-12-12_lb_specks"
COL = {ORANGE: (0, 140, 255), BLUE: (255, 120, 0)}
DIM = {ORANGE: (0, 60, 110), BLUE: (110, 50, 0)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("stem")
    ap.add_argument("--runs", type=int, nargs="+", default=[0])
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--crop", type=int, nargs=4, default=None)
    ap.add_argument("--zoom", type=int, default=2)
    ap.add_argument("--rule", default=None, help="json of an s12_solid rule: the version runs with it")
    ap.add_argument("--core", type=float, default=None, help="only mark clumps whose core is under this x the stripe height")
    ap.add_argument("--of", default="new")
    a = ap.parse_args()
    rule = json.loads(a.rule) if a.rule else {}
    d = V.make({**V.spec(a.name), "s12_solid": rule})
    S = V._arms()._solid()
    out = R / "look"
    out.mkdir(parents=True, exist_ok=True)
    f0 = jg.load_frame(a.stem)
    frames = [f0] + [fk.reshot(f0, s, a.stem, a.noise) for s in fk.SEEDS]
    gts, clean = ct.load_gts([a.stem])
    if getattr(d, "reset", None):
        d.reset()
    for r, f in enumerate(frames[: max(a.runs) + 1]):
        S.RECORD = rec = []
        boxes = list(d(f))
        S.RECORD = None
        if r not in a.runs:
            continue
        c = ct.classify_frame(a.stem, boxes, gts[a.stem], clean[a.stem])
        pic = rec[0]["frame"] if rec else f
        bgr = np.ascontiguousarray(pic.bgr)
        left = np.clip(255.0 * (bgr / 255.0) ** 0.6, 0, 255).astype(np.uint8)
        right = (bgr * 0.35).astype(np.uint8)
        if rec:
            base, seen, res = rec[0]["base"], rec[0]["seen"], rec[0]["res"]
            for cls in (ORANGE, BLUE):
                right[base.painted == cls] = DIM[cls]
            if seen is not None:
                paint, lab, t = seen["paint"], seen["lab"], seen["table"]
                keep = seen["keep"]
                if a.core is not None:
                    keep = S.kept(t, {"core": a.core, "of": a.of}, V._arms().CAM)
                for cls in (ORANGE, BLUE):
                    right[(paint == cls) & keep[lab]] = COL[cls]
                right[(paint != OTHER) & ~keep[lab]] = (255, 0, 255)
            for bb, why in (res.info.get("refused", []) if seen is not None else []):
                cv2.rectangle(left, tuple(bb[:2]), tuple(bb[2:]), (150, 150, 150), 1)
        for g in gts[a.stem]:
            x0, y0, x1, y1 = g.bbox
            cv2.rectangle(left, (x0, y0), (x1, y1), (0, 220, 0), 1)
        both = np.hstack([left, right])
        z = a.zoom
        if a.crop:
            x0, y0, x1, y1 = a.crop
            both = np.hstack([left[y0:y1, x0:x1], right[y0:y1, x0:x1]])
            ox, oy, wd = x0, y0, x1 - x0
        else:
            ox, oy, wd = 0, 0, left.shape[1]
        both = cv2.resize(both, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST)
        for b, s in zip(boxes, c.boxes):
            x0, y0, x1, y1 = b.bbox
            col = (255, 255, 255) if b.source == "stage12" else COL[b.color]
            for off in (0, wd):
                p0 = ((x0 - ox + off) * z, (y0 - oy) * z)
                p1 = ((x1 - ox + off) * z, (y1 - oy) * z)
                cv2.rectangle(both, p0, p1, col, 2 if b.source == "stage12" else 1)
            cv2.putText(both, f"{b.source}:{s[:5]}", ((x0 - ox) * z, max(10, (y0 - oy) * z - 3)), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        p = out / f"{a.name}_{a.stem}_r{r}{'_rule' if rule else ''}.jpg"
        cv2.imwrite(str(p), both, [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(p, [(b.source, s) for b, s in zip(boxes, c.boxes) if b.source == "stage12"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
