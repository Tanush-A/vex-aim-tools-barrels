#!/usr/bin/env python3
"""L-d2 (2026-12-12): what a cut by the frame's side does to the row a stripe is read at. PURE GEOMETRY: no photo is
opened, no detector runs. The only inputs are four label boxes of train frames (typed in below) and the camera model.

    python geometry_check.py

The detector reads a stripe at the median row of its pixels and takes that row for the stripe's centre at the barrel's
NEAR side (``BarrelAt.from_stripe_row``: 12 mm up, one bulge radius nearer than the axis). This script builds the
barrel the label implies (its distance from the label's bottom row, its place sideways from the label's inner edge),
projects the visible part of its stripe with the pinhole camera, and reads the median row twice: over the whole stripe,
and over the columns that are inside the frame. Then it asks what bottom row each reading predicts.
"""
from __future__ import annotations

import math

import numpy as np

from barrels import geometry as geo

CAM = geo.AIM_4A8B6118_BOXFIT
R = geo.BARREL_BULGE_DIAMETER_MM / 2
HB = geo.BARREL_HEIGHT_MM
Z_TOP, Z_BOT = (HB + geo.STRIPE_HEIGHT_MM) / 2, (HB - geo.STRIPE_HEIGHT_MM) / 2
W_FRAME = 640

# label boxes of four train frames (read from data/labels, typed here; nothing is written)
CASES = {
    "4A8B_lampcool6_wood_core_01, orange, cut left": ([0, 168, 78, 309], "left"),
    "4A8B_both_abpgray_edge_01, blue, cut right": ([588, 150, 640, 260], "right"),
    "4A8B_window_black_clutter_02, orange, cut right": ([530, 144, 640, 247], "right"),
    "4A8B_lampmid6_ottoman_edge_01, blue, cut left": ([0, 141, 43, 229], "left"),
}


def stripe_columns(d_axis: float, y_axis: float) -> dict[int, tuple[float, float]]:
    """column -> (top row, bottom row) of the visible stripe of a barrel whose axis stands ``d_axis`` mm ahead of the
    camera and ``y_axis`` mm to its left. A point of the bulge is visible when it faces the camera."""
    x_cam = CAM.camera_from_origin_mm
    out: dict[int, tuple[float, float]] = {}
    for phi in np.linspace(-math.pi, math.pi, 2881):
        nx, ny = -math.cos(phi), math.sin(phi)                 # the outward normal; phi = 0 faces straight back at the camera's plane
        px, py = d_axis + R * nx, y_axis + R * ny              # mm ahead of the camera, mm to the left
        if nx * (0 - px) + ny * (0 - py) <= 0:
            continue                                           # turned away from the camera
        try:
            u, v_top = CAM.ground_to_image(px + x_cam, py, Z_TOP)
            _, v_bot = CAM.ground_to_image(px + x_cam, py, Z_BOT)
        except ValueError:
            continue
        out[int(math.floor(u))] = (v_top, v_bot)
    return out


def median_row(cols: dict, c0: int, c1: int):
    rows: list[int] = []
    n = 0
    for c, (a, b) in cols.items():
        if c0 <= c < c1:
            n += 1
            rows += list(range(int(round(a)), int(round(b))))
    return (float(np.median(rows)) + 0.5, min(rows), max(rows) + 1, n) if rows else None


def main() -> int:
    print(f"camera: f {CAM.f}, tilt {CAM.tilt_deg}, height {CAM.height_mm} mm; bulge radius {R} mm\n")
    for name, (label, side) in CASES.items():
        x0, y0, x1, y1 = label
        d = CAM.d_axis_from_bottom_row(float(y1))               # the barrel whose base is at the label's bottom row
        rows = CAM.barrel_rows(d)
        best = None
        for y_axis in np.arange(-250.0, 250.0, 0.5):            # sideways: the label's inner edge is the barrel's far silhouette
            cols = stripe_columns(d, float(y_axis))
            if not cols:
                continue
            edge = max(cols) + 1 if side == "left" else min(cols)
            miss = abs(edge - (x1 if side == "left" else x0))
            if best is None or miss < best[0]:
                best = (miss, float(y_axis), cols)
        _, y_axis, cols = best
        whole, seen = median_row(cols, -10 ** 6, 10 ** 6), median_row(cols, 0, W_FRAME)
        print(f"{name}: label {label}")
        print(f"  the barrel the label implies: axis {d:.0f} mm ahead, {y_axis:.0f} mm to the left (bearing {math.degrees(math.atan2(y_axis, d)):.0f} deg), "
              f"{len(cols)} columns wide, {seen[3]} of them in the frame")
        print(f"  straight-ahead model at that distance: top {rows.top:.1f}, stripe centre {rows.stripe_center:.1f}, bottom {rows.bottom:.1f}")
        for tag, m in (("the whole stripe", whole), ("the part in the frame", seen)):
            dd = CAM._d_axis_from_point_row(m[0], HB / 2, -R)
            rr = CAM.barrel_rows(dd)
            print(f"  median row of {tag}: {m[0]:.1f} (rows {m[1]} to {m[2]}) -> read as a barrel {dd:.0f} mm away: top {rr.top:.1f}, bottom {rr.bottom:.1f} "
                  f"({rr.bottom - y1:+.1f} against the label's {y1}; the scorer allows {max(3.0, 0.1 * (y1 - y0)):.1f})")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
