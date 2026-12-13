#!/usr/bin/env python3
"""Step 2e of L-g (PREREG.md): what the table reader returns on Dave's two frames. LOOKING ONLY: no number is chosen
from them and they are in no table that decides anything.

    python -I experiments/2026-12-12_lg_table/dave.py ~/Downloads/robot_snap0.png ~/Downloads/robot_snap2.png

(``-I``: nothing is imported from the pictures' folder.) Writes results/2026-12-12_lg_table/dave.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))

import cv2  # noqa: E402

import lg  # noqa: E402
from lg import CAM, OUT, V  # noqa: E402

from barrels import detector as det, pipeline as pl, tablerow as tr  # noqa: E402


def main() -> int:
    L = ["# L-g step 2e: the table reader on Dave's two frames (looking only; nothing is chosen from these)", "",
         "| frame | picture | boxes from | boxes | close-ups | ok | band left | table R, G, B | hue / S / V | spread of S / V | uneven | in the wide windows (orange / blue) | in the fixed windows | q |",
         "|" + "---|" * 14]
    m, mw = lg.core_model(), lg.wide_model()
    dets = {n: V.make(n) for n in ("today", "C1s", "N10S1")}
    for p in sys.argv[1:]:
        fr = pl.Frame.from_image(cv2.imread(str(Path(p).expanduser())))
        pics = {"original": fr, "corrected": lg.corrected(fr)}
        core = {k: pl.segment(f, m)[0] for k, f in pics.items()}
        wide = {k: pl.segment(f, mw)[0] for k, f in pics.items()}
        boxes = {"none": [], "b10": det.detect(core["original"], det.DetConfig(), CAM)}
        for n, d in dets.items():
            boxes[n] = d.still([fr]) if getattr(d, "still", None) else d(fr)
        runs = [(n, "original", b) for n, b in boxes.items()] + [("b10c", "corrected", det.detect(core["corrected"], det.DetConfig(), CAM))]
        for n, k, b in runs:
            r = tr.read(pics[k].rgb, b, CAM)
            s = lg.shares(r, core[k], wide[k])
            f = lambda t, q=0: "-" if t is None else " / ".join(f"{v:.{q}f}" for v in t)
            L.append(f"| {Path(p).name} | {k} | {n} | {len(b)} | {r.closeups} | {r.ok} | {r.share:.2f} | {f(r.rgb)} | {f(r.hsv)} | "
                     f"{'-' if r.spread_hsv is None else f(r.spread_hsv[1:])} | {r.uneven:.2f} | {s['in_wide']} ({s['in_wide_o']} / {s['in_wide_b']}) | {s['in_fixed']} | "
                     f"{'-' if r.q is None else round(r.q, 2)} |")
            if n in dets or n == "b10":
                L[-1] += ""
        L.append(f"| {Path(p).name} | | boxes of today: {[(b.color_name, b.bbox, b.source) for b in boxes['today']]}; C1s: {[(b.color_name, b.bbox, b.source) for b in boxes['C1s']]}; "
                 f"N10S1: {[(b.color_name, b.bbox, b.source) for b in boxes['N10S1']]} | | | | | | | | | | | |")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "dave.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
