#!/usr/bin/env python3
"""M1a on Dave's two frames. LOOKING ONLY: no number is chosen from them and they are in no table that decides anything.

    python -I experiments/2026-12-20_m1a_table_far/dave.py ~/Downloads/robot_snap0.png ~/Downloads/robot_snap2.png

(``-I``: nothing is imported from the pictures' folder.) Writes results/2026-12-20_m1a_table_far/dave.md: what the
table reader says, how many pixels the wider window adds and how many of them are far from the table, by zone, and
the boxes of each version.
"""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))

import cv2  # noqa: E402

import measure as M  # noqa: E402

from barrels import detector as det, pipeline as pl, tablefar as tf, tablerow as tr  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

T = 4.0
VERSIONS = ["Current", "No-correction", "No-correction+table-far-colors-in-patches", "No-correction+wider-colors-in-patches", "No-correction+table-far-colors",
            "With-correction", "With-correction+table-far-colors-in-patches", "With-correction+wider-colors-in-patches", "With-correction+table-far-colors"]


def main() -> int:
    A = M.V._arms()
    m, wide_model = pl.default_model(), A.model_for(M.WINDOWS["w35"])
    L = ["# M1a on Dave's two frames (looking only; nothing is chosen from these)", "",
         f"The wider window: orange hue to 20, blue hue from 95, blue S from 35. Far = at least {T:g} hue steps from every table color.", "",
         "## What the reader says and what the per-pixel rule would paint", "",
         "| frame | picture | reader | table hue / S / V | table cells | class | added by the window | far from the table | of the far ones: rows 50-75 / 76-383 / 384-479 |", "|---|---|---|---|---|---|---|---|---|"]
    dets = {n: M.V.make(n) for n in VERSIONS}
    boxes_md = ["## The boxes of each version", "", "| frame | version | boxes (color, box, the step that drew it) |", "|---|---|---|"]
    for p in sys.argv[1:]:
        path = Path(p).expanduser()
        fr = pl.Frame.from_image(cv2.imread(str(path)))
        for fam, pic in (("original", fr), ("corrected", M.lg.corrected(fr))):
            dcfg = dataclasses.replace(det.DetConfig(), **M.V.spec("C2" if fam == "original" else "N2").get("det", {}))
            core = pl.segment(pic, m)[0]
            far, info = tf.far_pixels(pic, core, M.CAM, dcfg, T)
            r = tr.read(pic.rgb, det.detect(core, dcfg, M.CAM), M.CAM)
            wide = pl.segment(pic, wide_model)[0]
            for c, name in ((ORANGE, "orange"), (BLUE, "blue")):
                ext = (wide == c) & (core == OTHER)
                k = ext & far
                hsv = "-" if r.hsv is None else " / ".join(f"{v:.0f}" for v in r.hsv)
                L.append(f"| {path.name} | {fam} | {'ok' if info['ok'] else 'no answer'}, {info['closeups']} close-up(s) masked | {hsv} | {info.get('cells_hs', '-')} | {name} | "
                         f"{int(ext.sum())} | {int(k.sum())} | {int(k[:76].sum())} / {int(k[76:384].sum())} / {int(k[384:].sum())} |")
        for n, d in dets.items():
            b = d.still([fr]) if getattr(d, "still", None) else d(fr)
            boxes_md.append(f"| {path.name} | `{n}` | {'; '.join(f'{x.color_name} {tuple(int(v) for v in x.bbox)} {x.source}' for x in b) or 'none'} |")
    L += [""] + boxes_md
    (M.OUT / "dave.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
