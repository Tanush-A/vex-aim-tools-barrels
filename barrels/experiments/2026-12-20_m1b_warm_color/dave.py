#!/usr/bin/env python3
"""M1b: what each rule paints on Dave's two frames. LOOKING ONLY: these frames choose no number and are in no table
that decides anything (every number of the rules was fixed in PREREG.md before this ran).

    python dave.py      -> results/2026-12-20_m1b_warm_color/dave.md   (pictures: cache/dave_*.png, not committed)
"""
from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

import common as C
from common import V

from barrels import geometry as geo, lightcolor as lc, pipeline as pl, warmcolor as wc  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
FRAMES = [Path.home() / "Downloads" / "robot_snap0.png", Path.home() / "Downloads" / "robot_snap2.png"]
ADDS = ("", "+light-following-blue", "+light-following-blue-no-size-guard", "+light-following-blue-in-color-step", "+light-following-blue+bluer-than-sides")
NAME = {ORANGE: "orange", BLUE: "blue"}


def run(name: str, frame):
    d = V.make(name)
    return list(d.still([frame]) if getattr(d, "still", None) else d(frame))


def main():
    model = pl.default_model()
    L = ["# M1b: Dave's two frames, looking only", "",
         "Made by `experiments/2026-12-20_m1b_warm_color/dave.py` after every number was fixed. Nothing here chose a number, a rule or a version.", ""]
    for p in FRAMES:
        if not p.exists():
            L += [f"## {p.name}: not found", ""]
            continue
        fr = pl.Frame.from_image(cv2.imread(str(p)))
        rgb = np.asarray(fr.rgb)
        fixed = pl.segment(fr, model)[0]
        spec = V.spec("No-correction+light-following-blue")["warm"]
        cfg1 = wc.from_spec(spec)
        cfg2 = wc.from_spec(V.spec("No-correction+light-following-blue+bluer-than-sides")["warm"])
        w_top, w_all, w = lc.light_warmth(rgb[:cfg1.rows], cfg1.top_pct), lc.light_warmth(rgb, cfg1.all_pct), wc.light_reading(rgb, cfg1)
        lim = wc.blue_limits(w, cfg1, float(model.boxes[BLUE].lo[0]), float(model.boxes[BLUE].lo[1]))
        L += [f"## {p.name}", "",
              f"- Light: above row 50 reads {w_top:.3f}, the whole picture {w_all:.3f}; the reading is {w:.3f}. Rule 1 starts at {cfg1.w0} and is fully on at {cfg1.w0 + cfg1.ramp:.2f}; rule 2 is on from {cfg2.w_rel}.",
              f"- Rule 1's blue limits here: hue from {lim[0]}, saturation from {lim[1]} (fixed: 103, 113).",
              f"- Fixed colors: {int((fixed == ORANGE).sum())} px orange, {int((fixed == BLUE).sum())} px blue."]
        pics = {"fixed": fixed}
        for tag, cfg in (("rule 1, no guard", wc.from_spec({**spec, "patch": False})), ("rule 1, with the size guard", cfg1), ("rules 1 and 2, with the size guard", cfg2),
                         ("rule 2 alone, no guard", wc.WarmConfig(relative=True, patch=False, w_rel=cfg2.w_rel, delta=cfg2.delta))):
            info = {}
            ext = wc.extra_blue(fr, fixed, cfg, CAM, model, info)
            L.append(f"- {tag}: {int(ext.sum())} px of new blue paint on the fixed colors' mask ({info.get('raw', 0)} before the guard).")
            pics[tag] = ext
        hyp = wc.WarmConfig(light=True, patch=False, w0=-1.0, ramp=cfg1.ramp, h1=cfg1.h1, s1=cfg1.s1)     # what the full limits WOULD paint if the light read as a lamp
        m = wc.light_blue(fr, model, 1.0, hyp)
        full = (m & (fixed == OTHER)) if m is not None else np.zeros(fr.shape, bool)
        L.append(f"- For looking only: the full lamp limits (hue from {cfg1.h1}, saturation from {cfg1.s1}), if the light had read as a lamp, would paint {int(full.sum())} px.")
        pics["full limits (hypothetical)"] = full
        L += ["", "| version | boxes (color, box, the step that drew it) |", "|---|---|"]
        for base in ("Current", "No-correction", "With-correction"):
            for add in (ADDS if base != "Current" else ("",)):
                boxes = run(base + add, fr)
                L.append(f"| {base + add} | " + ("; ".join(f"{NAME[int(b.color)]} {tuple(int(v) for v in b.bbox)} {b.source}" for b in boxes) or "none") + " |")
        L.append("")
        C.CACHE.mkdir(parents=True, exist_ok=True)
        bgr = np.asarray(fr.bgr)
        for tag, m in pics.items():
            vis = (bgr * 0.45).astype(np.uint8)
            if tag == "fixed":
                vis[m == ORANGE] = (0, 140, 255)
                vis[m == BLUE] = (255, 120, 0)
            else:
                vis[fixed == ORANGE] = (0, 90, 160)
                vis[fixed == BLUE] = (160, 80, 0)
                vis[m] = (255, 255, 0)
            cv2.imwrite(str(C.CACHE / f"dave_{p.stem}_{tag.replace(' ', '_').replace(',', '').replace('(', '').replace(')', '')}.png"), vis)
    (C.OUT / "dave.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
