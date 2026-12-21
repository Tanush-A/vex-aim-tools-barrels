#!/usr/bin/env python3
"""M2, LOOKING ONLY: Dave's two frames (``~/Downloads/robot_snap0.png``, ``robot_snap2.png``). No labels, no score;
nothing is chosen from them (they were opened after PREREG.md and after the judged runs were started).

Per frame: the noise model's scene class; how much of the search area is a dark window (the darkest band under 25) and
how much of that passes the band-ratio condition; every dark-band candidate with what refused it; and the boxes of
each base with and without the dark-band reading. Writes results/2026-12-20_m2_dark_bands/dave.md.

    python dave.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m2_dark_bands"
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import contrast as cn, contrast_dark as cd, detector as det, geometry as geo, pipeline as pl  # noqa: E402
from barrels.io import ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
ON = cn.ContrastConfig(x_dark=True)
FRAMES = [Path.home() / "Downloads" / "robot_snap0.png", Path.home() / "Downloads" / "robot_snap2.png"]
NAMES = ["Current", "Current+dark-band-channel", "No-correction", "No-correction+dark-band-channel", "With-correction", "With-correction+dark-band-channel"]


def main() -> int:
    L = ["# M2: Dave's two frames (looking only; no labels, nothing chosen from them)", ""]
    dets = {n: V.make(n) for n in NAMES}
    for p in FRAMES:
        if not p.exists():
            L += [f"## {p.name}: not found", ""]
            continue
        f = pl.Frame.from_image(cv2.imread(str(p)))
        rgb = f.rgb
        sm = cd.sums(rgb, CAM, ON, bright=True)
        rd = cd.read(sm, CAM, ON, ON.x_dark_offset)
        ok = np.repeat(sm.rb.ok[:, None], rgb.shape[1], axis=1) & (sm.win[0][2] > 0)
        dark = ok & (np.stack(sm.bright).min(0) < ON.v_min)
        gate = cd.dark_window(sm, ON) & ok
        st = cd.strength(rd, ON.x_dark_k)
        L += [f"## {p.name}", "",
              f"Scene class of the noise model: {sm.kind}. Of the stripe points stage 11 searches, {100 * dark.sum() / max(1, ok.sum()):.1f} % are dark windows "
              f"(the darkest band under 25) and {100 * gate.sum() / max(1, ok.sum()):.1f} % are dark and pass the band-ratio condition. "
              f"Strongest dark-band reading anywhere in those: orange {float(np.where(gate, st[ORANGE], 0).max()):.2f}, "
              f"blue {float(np.where(gate, st[2], 0).max()):.2f} (the floor is 1.15).", ""]
        mask = pl.segment(f, pl.default_model())[0]
        b10 = det.detect(mask, det.DetConfig(), CAM)
        _, cands = cn.contrast_mask(rgb, mask, CAM, ON, skip_boxes=tuple(b.bbox for b in b10))
        dk = [c for c in cands if c.info.get("dark")]
        L += ["Dark-band candidates on Current's color mask: " + ("none." if not dk else "; ".join(
            f"{'orange' if c.color == ORANGE else 'blue'} at row {c.row}, x {c.x}, strength {c.strength:.2f}, {'painted ' + str(c.info.get('painted')) + ' px' if c.info.get('painted') else 'refused: ' + ', '.join(c.info.get('reasons', []))}"
            for c in dk) + "."), "", "| version | boxes (color, source, x0 y0 x1 y1) |", "|---|---|"]
        for n, d in dets.items():
            boxes = d.still([f]) if getattr(d, "still", None) else d(f)
            L.append(f"| {n} | " + ("none" if not boxes else "; ".join(f"{'orange' if b.color == ORANGE else 'blue'} {b.source} {[int(v) for v in b.bbox]}" for b in boxes)) + " |")
        L.append("")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "dave.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
