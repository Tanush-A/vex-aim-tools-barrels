#!/usr/bin/env python3
"""L-d2 (2026-12-12): how steady is a stripe's lowest row under photo noise, against its median row? MEASURING ONLY, the
four side-cut train frames, labels read and never written. Not a judged run: no box is scored.

    python seam_noise.py

Per frame: the clean photo and ten re-shot copies (``flicker.reshot``, seeds 1..10), under the old noise and the
camera-matched noise. On each copy: today's color step, stage 11's paint, stage 2's stripes; the stripe on the labelled
side-cut barrel; the row the detector reads it at (the median row of its pixels) and its lowest row; the bottom each
reading predicts. Printed: the range of each over the eleven copies.
"""
from __future__ import annotations

import numpy as np

from barrels import contrast as cn, counting as ct, detector as det, flicker as fk, geometry as geo, judge as jg, pipeline as pl

CAM = geo.AIM_4A8B6118_BOXFIT
CASES = [("4A8B_lampcool6_wood_core_01", 0), ("4A8B_lampwarm3_wood_core_01", 0), ("4A8B_both_abpgray_edge_01", 1),
         ("4A8B_window_black_clutter_02", 3), ("4A8B_lampmid6_ottoman_edge_01", 0)]
Z_LOW = (geo.BARREL_HEIGHT_MM - geo.STRIPE_HEIGHT_MM) / 2


def stripe_on(frame, g):
    cfg, ccfg, model = det.DetConfig(), cn.ContrastConfig(), pl.default_model()
    mask0 = pl.segment(frame, model)[0]
    b10 = det.detect(mask0, cfg, CAM)
    painted, _ = cn.contrast_mask(frame.rgb, mask0, CAM, ccfg, skip_boxes=tuple(b.bbox for b in b10), hints=())
    stripes, _ = det.find_stripes(painted, CAM, cfg)
    x0, y0, x1, y1 = g.bbox
    mine = [s for s in stripes if s.body == g.color and x0 <= (s.bbox[0] + s.bbox[2]) / 2 <= x1 and y0 <= (s.bbox[1] + s.bbox[3]) / 2 <= y1]
    return max(mine, key=lambda s: s.n_other) if mine else None


def main() -> int:
    for noise in ("old", "cal"):
        print(f"== photo noise: {noise}")
        for stem, gi in CASES:
            f0 = jg.load_frame(stem)                              # refuses anything that is not a train frame
            g = ct.load_gts([stem])[0][stem][gi]
            rows = []
            for seed in range(11):
                f = f0 if seed == 0 else fk.reshot(f0, seed, stem, noise)
                s = stripe_on(f, g)
                if s is None:
                    continue
                at = det._at(s, CAM)
                lo = det.BarrelAt.from_seam_row(CAM, float(s.bbox[3]), Z_LOW)
                rows.append((s.center_row, s.bbox[3], at.bottom, lo.bottom if lo is not None else np.nan, s.bbox[0] <= 0 or s.bbox[2] >= f.rgb.shape[1]))
            if not rows:
                print(f"{stem}: no stripe on the barrel in any copy")
                continue
            a = np.array([r[:4] for r in rows], float)
            touch = sum(1 for r in rows if r[4])
            print(f"{stem} (label bottom {g.bbox[3]}): stripe in {len(rows)} of 11 copies, touching the frame side in {touch}; "
                  f"median row {a[:, 0].min():.1f} to {a[:, 0].max():.1f}; lowest row {a[:, 1].min():.0f} to {a[:, 1].max():.0f}; "
                  f"predicted bottom from the median row {a[:, 2].min():.1f} to {a[:, 2].max():.1f} (range {np.ptp(a[:, 2]):.1f}); "
                  f"from the lowest row {np.nanmin(a[:, 3]):.1f} to {np.nanmax(a[:, 3]):.1f} (range {np.nanmax(a[:, 3]) - np.nanmin(a[:, 3]):.1f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
