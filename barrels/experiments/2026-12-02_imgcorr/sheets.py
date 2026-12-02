#!/usr/bin/env python3
"""Contact sheets: what each correction does to a few TRAIN frames from each hard place (looked at before judging).

    python barrels/experiments/2026-12-02_imgcorr/sheets.py

For each frame, two rows: the picture (original, then every correction), and what the fixed color step paints on it
(orange / blue on the dimmed picture). Writes results/2026-12-02_imgcorr/sheets/*.png.
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corr  # noqa: E402

from barrels import judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

OUT = corr.BARRELS / "results" / "2026-12-02_imgcorr" / "sheets"
W, H = 200, 150
PAINT = {ORANGE: (0, 140, 255), BLUE: (255, 80, 0)}
GROUPS = {
    "black": ["4A8B_window_black_close_02", "4A8B_window_black_cluster_01", "4A8B_window_black_neg_01"],
    "wood_b1": ["4A8B_lampwarm1_wood_core_01", "4A8B_lampcool1_wood_cluster_01", "4A8B_lampmid1_wood_neg_02"],
    "wood_b3": ["4A8B_lampmid3_wood_core_01", "4A8B_lampwarm3_wood_neg_02", "4A8B_lampwarm6_wood_neg_02"],
    "ottoman": ["4A8B_lampmid3_ottoman_core_01", "4A8B_lampwarm6_ottoman_core_01", "4A8B_lampcool6_ottoman_clutter_01"],
    "bathroom_home": ["4A8B_lampwarm6_bathtile_core_01", "4A8B_lampwarm6_bathtile_neg_02", "4A8B_window_light_neg_01",
                      "4A8B_overheaddim_palewood_neg_02"],
}


def label(img, text):
    cv2.rectangle(img, (0, 0), (img.shape[1], 13), (0, 0, 0), -1)
    cv2.putText(img, text, (2, 10), cv2.FONT_HERSHEY_SIMPLEX, 0.36, (255, 255, 255), 1, cv2.LINE_AA)
    return img


def painted(bgr, mask):
    img = (bgr.astype(np.float32) * 0.45).astype(np.uint8)
    for c, col in PAINT.items():
        img[mask == c] = col
    return img


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    model = pl.default_model()
    names = ["original"] + list(corr.CORRECTIONS)
    for g, stems in GROUPS.items():
        rows = []
        for s in stems:
            f = jg.load_frame(s)
            pics = [np.asarray(f.bgr)] + [fn(np.asarray(f.bgr)) for fn in corr.CORRECTIONS.values()]
            top, bot = [], []
            for n, p in zip(names, pics):
                m = pl.segment(pl.Frame.from_image(p), model)[0]
                share = 100.0 * (m > 0).mean()
                top.append(label(cv2.resize(p, (W, H), interpolation=cv2.INTER_AREA), f"{n}  {s[5:]}" if n == "original" else n))
                bot.append(label(cv2.resize(painted(p, m), (W, H), interpolation=cv2.INTER_NEAREST), f"paint {share:.1f}%"))
            rows += [np.hstack(top), np.hstack(bot)]
        cv2.imwrite(str(OUT / f"{g}.png"), np.vstack(rows))
        print("wrote", OUT / f"{g}.png")


if __name__ == "__main__":
    main()
