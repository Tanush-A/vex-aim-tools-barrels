#!/usr/bin/env python3
"""R4: pictures of the boxes the half pass adds (``collect_half.py`` listed them). Per box one row: the photo (true
barrels thin white, the base's boxes gray, the candidate's predicted box pale yellow, the half box green, the window as
a bar on the stripe row: green passes, red fails), the mask before the half pass, the mask after it. Four a sheet.

    python sheet_half.py H0 --base today --seed 0 --kind found|off|false|all [--jobs 2]
Writes results/2026-12-09_r4_half/look_half_<suffix>/<base>_s<seed>_<kind>_<nn>.jpg. MEASURING ONLY.
(For a stacked base the mask shown is stage 11's; the frame-edge rule's paint is not in it.)"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
import types
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import versions as V  # noqa: E402
import metric as M  # noqa: E402
import half_look as hl  # noqa: E402
import whatif as wi  # noqa: E402

from barrels import contrast as cn, judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r4_half"
BAD = ("nothing", "second", "wrong_color")


def _draw(args):
    r, suffix, kind = args
    f0 = jg.load_frame(r["stem"])
    f = f0 if r["seed"] == 0 else M.noisy(f0, r["seed"], r["stem"])
    gts = jg.load_truth([r["stem"]]).gts[r["stem"]]
    base = r["base"]
    t = hl.trace(V.spec(base), f)
    B = list(V.make(base)(f))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **V.spec(f"{base}_{suffix}").get("contrast", {}))
    mask = t.painted.copy()
    free = mask == 0
    mine = None
    for c in cn.half_candidates(f.rgb, t.resp, B, t.cands, hl.CAM, ccfg):
        c.info = {}
        if not cn.half_checks(c, t.resp, t.mask0, B, ccfg):
            cn.measure(c, t.resp, t.feat, ccfg)
            cn.paint(c, t.feat, t.resp.good, mask, ccfg, free)
        if r["cand"] and c.x == r["cand"]["x"] and c.row == r["cand"]["row"] and c.color == r["cand"]["color"]:
            mine = c
    n = (r["cand"] or {}).get("run", {})
    title = (f"{r['stem'][5:]} seed {r['seed']} {base}_{suffix} | {kind} | box {r['bbox']} {','.join(r['flags'])}\n"
             + (f"run width {n['width']:.2f} W, in one run {n['main']:.2f}, fixed body above/below {n['body_up']:.2f}/{n['body_low']:.2f}, "
                f"reason left/right {int(n['left'])}/{int(n['right'])}, strength over passing columns {r['cand']['strength']:.2f}" if n else ""))
    tt = types.SimpleNamespace(mask0=t.painted, painted=mask, b10=B, resp=t.resp)
    return hl.draw_case(f, tt, mine, tuple(r["bbox"]), gts, title, k=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("suffix")
    ap.add_argument("--base", default="today")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--kind", default="all")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--per", type=int, default=4)
    a = ap.parse_args()
    J = json.loads((OUT / f"half_{a.suffix}.json").read_text())
    K = wi.kinds()
    rows = [r for r in J["rows"] if r["base"] == a.base and r["seed"] == a.seed]
    groups = {"found": [r for r in rows if r["state"] == "found"], "off": [r for r in rows if r["state"] == "off"], "false": [r for r in rows if r["state"] in BAD]}
    out = OUT / f"look_half_{a.suffix}"
    out.mkdir(parents=True, exist_ok=True)
    for kind, sel in groups.items():
        if a.kind not in ("all", kind) or not sel:
            continue
        sel.sort(key=lambda r: (r["stem"], r["bbox"][0]))
        with Pool(a.jobs) as pool:
            ims = pool.map(_draw, [(r, a.suffix, wi.kind_of(r, K)) for r in sel])
        print(f"== {a.base}_{a.suffix} seed {a.seed} {kind}: {len(sel)}")
        for i, r in enumerate(sel):
            n = r["cand"]["run"]
            print(f"{i // a.per:02d}.{i % a.per} {r['stem'][5:]:30s} {wi.kind_of(r, K):14s} {str(r['bbox']):22s} width {n['width']:.2f} main {n['main']:.2f} "
                  f"body {n['body_up']:.2f}/{n['body_low']:.2f} L{int(n['left'])} R{int(n['right'])}")
        for i in range(0, len(ims), a.per):
            part = ims[i:i + a.per]
            wmax = max(p.shape[1] for p in part)
            part = [cv2.copyMakeBorder(p, 0, 0, 0, wmax - p.shape[1], cv2.BORDER_CONSTANT) for p in part]
            cv2.imwrite(str(out / f"{a.base}_s{a.seed}_{kind}_{i // a.per:02d}.jpg"), np.vstack(part), [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    main()
