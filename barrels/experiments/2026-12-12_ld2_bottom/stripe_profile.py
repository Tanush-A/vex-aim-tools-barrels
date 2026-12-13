#!/usr/bin/env python3
"""L-d2 (2026-12-12): the shape of a side-cut barrel's stripe as the fixed colors paint it. MEASURING ONLY, a handful of
train frames, labels read and never written.

    python stripe_profile.py

For each named barrel: inside its label box, per column, the first and the last row of the stripe's color (the other
barrel color) between body color above and below; printed every few columns, with the median row of all those pixels
(what the detector reads the stripe at) and the lowest row. Beside it, the rows the camera model gives a barrel straight
ahead whose base is at the label's bottom row.
"""
from __future__ import annotations

import numpy as np

from barrels import counting as ct, geometry as geo, judge as jg, pipeline as pl
from barrels.io import BLUE, ORANGE

CAM = geo.AIM_4A8B6118_BOXFIT
CASES = [("4A8B_lampcool6_wood_core_01", 0), ("4A8B_both_abpgray_edge_01", 1), ("4A8B_window_black_clutter_02", 3),
         ("4A8B_lampmid6_ottoman_edge_01", 0)]


def main() -> int:
    for stem, gi in CASES:
        frame = jg.load_frame(stem)                               # refuses anything that is not a train frame
        mask = pl.segment(frame, pl.default_model())[0]
        g = ct.load_gts([stem])[0][stem][gi]
        x0, y0, x1, y1 = g.bbox
        other = BLUE if g.color == ORANGE else ORANGE
        rows = CAM.barrel_rows(CAM.d_axis_from_bottom_row(float(y1)))
        print(f"{stem} barrel {gi}, label {list(g.bbox)}; a barrel straight ahead with this bottom row: top {rows.top:.0f}, stripe {rows.stripe_top:.0f} to "
              f"{rows.stripe_bottom:.0f} (centre {rows.stripe_center:.0f})")
        allrows: list[int] = []
        line = []
        for c in range(max(0, x0), min(mask.shape[1], x1)):
            col = mask[y0:y1, c]
            ys = np.flatnonzero(col == other)
            body = np.flatnonzero(col == g.color)
            if len(ys) == 0 or len(body) == 0:
                continue
            ys = ys[(ys > body.min()) & (ys < body.max())]         # stripe color with body color above and below it in this column
            if len(ys) == 0:
                continue
            allrows += list(y0 + ys)
            if (c - x0) % 8 == 0:
                line.append(f"col {c}: {y0 + ys.min()}-{y0 + ys.max() + 1}, body to {y0 + body.max() + 1}")
        print("   " + "; ".join(line))
        if allrows:
            print(f"   stripe pixels: median row {np.median(allrows) + 0.5:.1f}, lowest row {max(allrows) + 1}, highest {min(allrows)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
