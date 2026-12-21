#!/usr/bin/env python3
"""M2, looking only: enlarged crops around the places the new reading proposes that are not barrels, and the dark
ottoman frames brightened four times. Train frames only (``judge.load_frame`` refuses the rest). Writes PNGs to
results/2026-12-20_m2_dark_bands/look/ (not committed). What they show is written down in PREREG.md.

    python look.py
"""
from pathlib import Path

import cv2
import numpy as np

from barrels import judge as jg

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-20_m2_dark_bands" / "look"
JOBS = [  # frame, crop (x0, y0, x1, y1), brightness gain, candidate stripe points (row, x) from measure.md section 4
    ("4A8B_lampmid6_glass_neg_02", (420, 60, 640, 190), 1.0, [(113, 523), (112, 501), (122, 611)]),
    ("4A8B_lampwarm6_glass_neg_02", (420, 60, 640, 190), 1.0, [(112, 501), (121, 601), (113, 524), (123, 618)]),
    ("4A8B_window_glass_occlx_16", (300, 60, 640, 200), 1.0, [(128, 390), (121, 344), (131, 632)]),
    ("4A8B_window_abpwhite_occlx_14", (100, 50, 300, 170), 1.0, [(105, 187)]),
    ("4A8B_lampmid3_ottoman_core_01", (0, 60, 640, 300), 4.0, []),
    ("4A8B_lampmid3_ottoman_touch_01", (0, 60, 640, 300), 4.0, []),
    ("4A8B_lampmid3_ottoman_clutter_01", (0, 60, 640, 300), 4.0, []),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for stem, (x0, y0, x1, y1), gain, pts in JOBS:
        f = jg.load_frame(stem)
        img = np.clip(f.bgr[y0:y1, x0:x1].astype(np.float32) * gain, 0, 255).astype(np.uint8)
        k = 4 if (x1 - x0) <= 340 else 2
        img = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_NEAREST)
        for r, x in pts:
            cv2.circle(img, ((x - x0) * k, (r - y0) * k), 6, (0, 255, 0), 1)
        cv2.imwrite(str(OUT / f"{stem}.png"), img)
        print(OUT / f"{stem}.png")
