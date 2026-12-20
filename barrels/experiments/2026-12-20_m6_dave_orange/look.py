#!/usr/bin/env python3
"""M6, step 0: LOOKING ONLY at Dave's two frames (``~/Downloads/robot_snap0.png``, ``robot_snap2.png``). No label, no
score; no number read here is a setting.

    python look.py

Prints, per frame: the boxes of Current, No-correction and With-correction (the still camera reads the one photo); a
row profile down the middle columns of each barrel pointed at by eye (median R, G, B; median hue, saturation and
brightness in OpenCV units; stage 11's channel log((R + 8) / (B + 8)); the share of those pixels the fixed colors paint
orange and blue); column profiles along a few rows; and what the camera geometry says of a barrel whose top, stripe
middle or bottom is on a given row. The rows and columns of each part (``PARTS`` in ``routes.py``) were typed from this
print-out.
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import contrast as cn, detector as det, geometry as geo, pipeline as pl  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
VERSIONS = ("Current", "No-correction", "With-correction")
# middle columns of each barrel, by eye: (frame, name, first column, one past the last, first row, last row)
COLUMNS = (("robot_snap2", "the orange barrel", 290, 350, 150, 480), ("robot_snap2", "the blue barrel", 80, 140, 150, 480),
           ("robot_snap0", "the orange barrel", 290, 360, 180, 480))
ROWS = (("robot_snap2", (120, 180, 200, 226, 262, 290, 320, 350, 382, 400, 430)), ("robot_snap0", (260, 350, 436, 470)))


def boxes_of(name: str, frame) -> list:
    d = V.make(name)
    return list(d.still([frame])) if getattr(d, "still", None) else list(d(frame))


def load(snap: str):
    p = Path.home() / "Downloads" / f"{snap}.png"
    return pl.Frame.from_image(cv2.imread(str(p))) if p.exists() else None


def main() -> int:
    cv2.setNumThreads(1)
    frames = {}
    for snap in ("robot_snap2", "robot_snap0"):
        fr = load(snap)
        if fr is None:
            print(snap, "is not in ~/Downloads")
            continue
        frames[snap] = fr
        print("=====", snap, fr.shape)
        for n in VERSIONS:
            print(f"{n}: {[(int(b.color), tuple(int(v) for v in b.bbox), b.source, sorted(b.flags)) for b in boxes_of(n, fr)]}")
    model = pl.default_model()
    for snap, what, c0, c1, r0, r1 in COLUMNS:
        if snap not in frames:
            continue
        fr = frames[snap]
        rgb = np.asarray(fr.rgb).astype(float)
        hsv = cv2.cvtColor(np.ascontiguousarray(fr.bgr), cv2.COLOR_BGR2HSV).astype(float)
        q = cn.channel(fr.rgb, 8.0)
        mask = pl.segment(fr, model)[0]
        print(f"\n== {snap}, {what}, columns {c0} to {c1}")
        print("row    R   G   B |   H   S   V |     q | fixed colors: orange, blue")
        for y in range(r0, r1, 4):
            sl = (slice(y, min(y + 4, r1)), slice(c0, c1))
            r, g, b = (np.median(rgb[sl][..., i]) for i in range(3))
            h, s, v = (np.median(hsv[sl][..., i]) for i in range(3))
            print(f"{y:3d} {r:4.0f}{g:4.0f}{b:4.0f} |{h:4.0f}{s:4.0f}{v:4.0f} | {np.median(q[sl]):5.2f} | {(mask[sl] == 1).mean():.2f} {(mask[sl] == 2).mean():.2f}")
    for snap, rows in ROWS:
        if snap not in frames:
            continue
        fr = frames[snap]
        rgb = np.asarray(fr.rgb).astype(float)
        hsv = cv2.cvtColor(np.ascontiguousarray(fr.bgr), cv2.COLOR_BGR2HSV).astype(float)
        q = cn.channel(fr.rgb, 8.0)
        mask = pl.segment(fr, model)[0]
        for y in rows:
            print(f"\n== {snap}, rows {y} to {y + 3}, every 10 columns: column: H/S/V q fixed-orange-share")
            line = []
            for x in range(0, 640, 10):
                sl = (slice(y, y + 4), slice(x, x + 10))
                h, s, v = (np.median(hsv[sl][..., i]) for i in range(3))
                line.append(f"{x}:{h:.0f}/{s:.0f}/{v:.0f} {np.median(q[sl]):.2f} {(mask[sl] == 1).mean():.1f}")
            for i in range(0, len(line), 8):
                print("   ".join(line[i:i + 8]))
    print("\n== the camera geometry (AIM_4A8B6118_BOXFIT), a barrel whose STRIPE MIDDLE is on the row")
    print("row | top, stripe top, stripe bottom, bottom | width | distance mm")
    for y in (300, 320, 329, 340, 345, 350, 355, 360, 380, 400, 420, 436, 438, 440):
        b = cn.barrel_at(CAM, y + 0.5)
        print(y, None if b is None else f"| {b.top:.0f}, {b.stripe_top:.0f}, {b.stripe_bottom:.0f}, {b.bottom:.0f} | {b.width_px:.0f} | {b.d_axis_mm:.0f}")
    print("\n== a barrel whose TOP is on the row: predicted bottom; the stripe rows of the close-up rule (stripe bottom at or below 480 = a close-up)")
    for y in (190, 198, 200, 210, 220, 226, 232, 241, 248, 260):
        st = det._closeup_stripe_rows(CAM, y)
        print(y, f"bottom {det.predicted_bottom(CAM, y):.0f}, stripe {st[0]:.0f} to {st[1]:.0f}, width {det.expected_width_px((0, y, 1, 480), CAM, 480):.0f}")
    print("\n== a barrel whose BOTTOM is on the row")
    for y in (395, 400, 405, 410, 415, 420, 479):
        b = CAM.barrel_rows(CAM.d_axis_from_bottom_row(float(y)))
        print(y, f"top {b.top:.0f}, stripe {b.stripe_top:.0f} to {b.stripe_bottom:.0f}, width {b.width_px:.0f}, distance {b.d_axis_mm:.0f}")
    print("\n== a barrel of a given WIDTH")
    for wpx in (170, 176, 180, 182, 186, 190, 228):
        b = CAM.barrel_rows(CAM.f * geo.BARREL_BULGE_DIAMETER_MM / wpx)
        print(wpx, f"top {b.top:.0f}, stripe {b.stripe_top:.0f} to {b.stripe_bottom:.0f}, bottom {b.bottom:.0f}, distance {b.d_axis_mm:.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
