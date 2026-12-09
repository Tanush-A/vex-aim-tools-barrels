#!/usr/bin/env python3
"""R4 Part 1: pictures of the cases ``collect.py`` listed. Per case one row: the photo, the color mask before stage 11,
the mask after (see ``half_look.draw_case``). Four cases a sheet.

    python sheet.py P_clean --base today --seed 0 --kind gained|false|all [--jobs 4]
Writes results/2026-12-09_r4_half/look_<tag>/<base>_s<seed>_<kind>_<nn>.jpg and prints one line per case.
MEASURING ONLY."""
from __future__ import annotations

import argparse
import json
import sys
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

from barrels import judge as jg  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r4_half"
BAD = ("nothing", "second", "wrong_color")


def line(r) -> str:
    c, b = r["cand"], r["box"]
    s = f"{r['stem'][5:]:30s} s{r['seed']} {r['base']:6s} {r['state']:11s} {b.get('rule') or '-':13s} {','.join(f[:5] for f in b.get('flags', [])):17s}"
    if c:
        s += (f" c{c['color']} ({c['x']:3d},{c['row']:3d}) W{c['W']:5.1f} sh {c['share']:.2f} s_all {c['s_all']:.2f} s_pass {c['s_pass']:.2f}"
              f" runs {c.get('n_runs2', 0)} main {c.get('main_share', 0):.2f} run_w {c.get('run_w', 0):.2f}"
              f" body {c.get('body_up', 0):.2f}/{c.get('body_low', 0):.2f} str {c.get('stripe_fix', 0):.2f} half {int(c['half'])}")
    return s


def _draw(args):
    r, suffix = args
    f0 = jg.load_frame(r["stem"])
    f = f0 if r["seed"] == 0 else M.noisy(f0, r["seed"], r["stem"])
    gts = jg.load_truth([r["stem"]]).gts[r["stem"]]
    t = hl.trace(V.spec(f"{r['base']}_{suffix}"), f)
    c = None
    if r["cand"]:
        c = next((k for k in t.cands if k.x == r["cand"]["x"] and k.row == r["cand"]["row"] and k.color == r["cand"]["color"]), None)
    cd, b = r["cand"] or {}, r["box"]
    title = (f"{r['stem'][5:]} seed {r['seed']} {r['base']} | {r['state']} | rule {b.get('rule')} {','.join(b.get('flags', []))} box {b['bbox']}\n"
             + (f"share {cd['share']:.2f} s_all {cd['s_all']:.2f} s_pass {cd['s_pass']:.2f} runs {cd.get('n_runs2')} main {cd.get('main_share')} run_w {cd.get('run_w')} "
                f"body fix {cd.get('body_up')}/{cd.get('body_low')} stripe fix {cd.get('stripe_fix')} orange {cd.get('orange_part')} d {cd.get('d')}" if cd else "no stage 11 candidate"))
    return hl.draw_case(f, t, c, tuple(b["bbox"]), gts, title, k=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--base", default="today")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--kind", default="all")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--per", type=int, default=4)
    a = ap.parse_args()
    J = json.loads((OUT / f"collect_{a.tag}.json").read_text())
    rows = [r for r in J["rows"] if r["base"] == a.base and r["seed"] == a.seed and not r["state"].startswith("GONE")]
    kinds = {"gained": [r for r in rows if r["state"] == "found"], "off": [r for r in rows if r["state"] == "off"],
             "false": [r for r in rows if r["state"] in BAD]}
    out = OUT / f"look_{a.tag}"
    out.mkdir(parents=True, exist_ok=True)
    for kind, sel in kinds.items():
        if a.kind not in ("all", kind) or not sel:
            continue
        sel.sort(key=lambda r: (r["stem"], r["box"]["bbox"][0]))
        with Pool(a.jobs) as pool:
            ims = pool.map(_draw, [(r, J["suffix"]) for r in sel])
        print(f"== {a.base} seed {a.seed} {kind}: {len(sel)}")
        for i, r in enumerate(sel):
            print(f"{i // a.per:02d}.{i % a.per} " + line(r))
        for i in range(0, len(ims), a.per):
            part = ims[i:i + a.per]
            wmax = max(p.shape[1] for p in part)
            part = [cv2.copyMakeBorder(p, 0, 0, 0, wmax - p.shape[1], cv2.BORDER_CONSTANT) for p in part]
            cv2.imwrite(str(out / f"{a.base}_s{a.seed}_{kind}_{i // a.per:02d}.jpg"), np.vstack(part), [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    main()
