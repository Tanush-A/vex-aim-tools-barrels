#!/usr/bin/env python3
"""L-f: crop sheets of the places OFF a barrel that the asymmetric sandwich's loosest setting admits (to name them by
looking: wood grain, tins, the jar), and of the missed barrels it admits. Train frames only. LOOKING ONLY.

    python look.py [KEY]        # KEY = a grid setting of measure.json, default "1.15|0.35|any"
Writes results/2026-12-12_lf_warm/look/off_<n>.jpg and on_<n>.jpg (not committed) and prints one line per tile.
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tables as T  # noqa: E402

from barrels import io, judge as jg  # noqa: E402


def tile(stem: str, r: list, text: str) -> np.ndarray:
    jg.require_train([stem])
    img = io.load_image(io.find_image(stem))
    x0, y0, x1, y1 = r[12]
    gx, gy = 0.9 * (x1 - x0), 0.6 * (y1 - y0)
    X0, Y0, X1, Y1 = int(max(0, x0 - gx)), int(max(0, y0 - gy)), int(min(img.shape[1], x1 + gx)), int(min(img.shape[0], y1 + gy))
    crop = img[Y0:Y1, X0:X1].copy()
    cv2.rectangle(crop, (int(x0 - X0), int(y0 - Y0)), (int(x1 - X0), int(y1 - Y0)), (0, 255, 0) if r[0] == "orange" else (255, 0, 255), 1)
    sy = int(r[1] - Y0)
    cv2.line(crop, (0, sy), (5, sy), (0, 0, 255), 2)
    s = 240 / max(crop.shape[:2])
    crop = cv2.resize(crop, (max(1, int(crop.shape[1] * s)), max(1, int(crop.shape[0] * s))), interpolation=cv2.INTER_NEAREST)
    pad = np.full((240, 240, 3), 255, np.uint8)
    pad[:crop.shape[0], :crop.shape[1]] = crop
    lab = np.full((34, 240, 3), 255, np.uint8)
    cv2.putText(lab, stem[5:][:34], (2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.36, (0, 0, 0), 1)
    cv2.putText(lab, text, (2, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.36, (0, 0, 0), 1)
    return np.vstack([lab, pad])


def sheets(tiles: list, name: str, per: int = 20, cols: int = 5):
    out = T.OUT / "look"
    out.mkdir(parents=True, exist_ok=True)
    for p in range(0, len(tiles), per):
        part = tiles[p:p + per]
        while len(part) % cols:
            part.append(np.full_like(tiles[0], 255))
        cv2.imwrite(str(out / f"{name}_{p // per}.jpg"), np.vstack([np.hstack(part[i:i + cols]) for i in range(0, len(part), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print("wrote", out / f"{name}_{p // per}.jpg")


if __name__ == "__main__":
    key = sys.argv[1] if len(sys.argv) > 1 else "1.15|0.35|any"
    D = T.load()
    off, on = [], []
    for f in D["frames"]:
        for kind, bi, r in T.admitted(f, key, "today"):
            n = len(on if kind == "on" else off)
            text = f"#{n} {r[0]} up{r[10]:+.2f} lo{r[11]:+.2f}" if r[10] is not None and r[11] is not None else f"#{n} {r[0]}"
            if kind == "on":
                st = f["barrels"][bi]["states"]["today"]
                on.append(tile(f["stem"], r, text + " " + st))
                print("on ", n, f["stem"], r[0], r[2], r[1], st)
            else:
                off.append(tile(f["stem"], r, text + " " + T.frame_kind(f)[:9]))
                print("off", n, f["stem"], r[0], r[2], r[1], kind, T.frame_kind(f))
    if off:
        sheets(off, "off")
    if on:
        sheets(on, "on")
