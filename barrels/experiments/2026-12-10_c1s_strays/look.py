#!/usr/bin/env python3
"""Pictures for step 1 (looking only): a frame with a version's blinking stray boxes (every run's box, thin), the true
barrels (green), and beside it the version's step view on one re-shot run (stage 12's paint in cream, stage 11's in
red, the frame-edge rule's in violet, the color step's in gray), on the picture its still camera makes.

    python look.py C1s STEM [STEM ...] [--run 5] [--noise cal]   -> results/2026-12-10_c1s_strays/look/<stem>.jpg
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
sys.path.insert(0, str(ROOT / "experiments" / "2026-12-09_r2_mask"))
import tavg  # noqa: E402

from barrels import counting as ct, flicker as fk, judge as jg  # noqa: E402

R = ROOT / "results" / "2026-12-10_c1s_strays"
COL = {1: (0, 140, 255), 2: (255, 120, 0)}
STEP = {"stage12": (180, 230, 255), "contrast": (0, 0, 255), "edge": (200, 0, 200)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("stems", nargs="+")
    ap.add_argument("--run", type=int, default=5)
    ap.add_argument("--noise", default="cal")
    a = ap.parse_args()
    cen = json.loads((R / f"census_{a.noise}" / f"{a.name}.json").read_text())["frames"]
    out = R / "look"
    out.mkdir(parents=True, exist_ok=True)
    sp = V.spec(a.name)
    for stem in a.stems:
        f0 = jg.load_frame(stem)
        img = np.ascontiguousarray(f0.bgr).copy()
        gts, _ = ct.load_gts([stem])
        for g in gts[stem]:
            x0, y0, x1, y1 = g.bbox
            cv2.rectangle(img, (x0, y0), (x1, y1), (0, 200, 0), 1)
        for g in cen[stem]["strays"]:
            if len(g["runs"]) == cen[stem]["n"]:
                continue
            for r, bb, src in g["boxes"]:
                cv2.rectangle(img, tuple(bb[:2]), tuple(bb[2:]), COL[g["color"]], 1)
        inner = V._arms().make({k: v for k, v in sp.items() if k not in ("avg", "body")})
        st = tavg.Still(**{"k": 3, "how": "median", **sp["avg"]}) if sp.get("avg") else None
        frames = [f0] + [fk.reshot(f0, s, stem, a.noise) for s in fk.SEEDS]
        tr: dict = {}
        for i, f in enumerate(frames[: a.run + 1]):
            pic = st.push(f) if st else f
            boxes = inner(pic, trace=tr if i == a.run else None)
        view = (np.ascontiguousarray(pic.bgr) * 0.45).astype(np.uint8)
        prev = None
        for name, m in tr.get("masks", []):
            new = (m > 0) if prev is None else ((m > 0) & (prev == 0))
            view[new] = STEP.get(name, (160, 160, 160))
            prev = m
        for b in boxes:
            x0, y0, x1, y1 = b.bbox
            cv2.rectangle(view, (x0, y0), (x1, y1), COL[b.color], 1)
            cv2.putText(view, b.source, (x0, max(10, y0 - 2)), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 255), 1)
        cv2.imwrite(str(out / f"{stem}.jpg"), np.hstack([img, view]), [cv2.IMWRITE_JPEG_QUALITY, 85])
        print(out / f"{stem}.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
