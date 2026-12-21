#!/usr/bin/env python3
"""M2, after the build: every candidate the BUILT rule makes on the in-scope train frames, on Current's color mask
(``contrast.contrast_mask`` with ``x_dark`` on, stages 1 to 10's boxes skipped as in ``pipeline.detect_frame``).

Why: PREREG.md's candidate counts were made from ``measure.json``, where the two conditions (dark window, band ratio)
were asked of the point stage 11's search had already picked. The built rule asks them of every point BEFORE the
search, as PREREG.md's rule text says, so the search can settle on a neighbouring point that passes. This lists what
the build really proposes: on a missed barrel, on a found barrel, on a barrel of the other color, off every barrel; and
what refused it or how many pixels it painted. Measuring only. Writes results/2026-12-20_m2_dark_bands/built_cands.md.

    python built_cands.py [--jobs 3]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m2_dark_bands"

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, geometry as geo, judge as jg, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
SETTINGS = {"the rule": cn.ContrastConfig(x_dark=True), "offset 8": cn.ContrastConfig(x_dark=True, x_dark_offset=8.0),
            "no band ratio": cn.ContrastConfig(x_dark=True, x_dark_ratio=0.0)}
_S: dict = {}


def _init():
    import cv2
    cv2.setNumThreads(1)
    _S["stored"] = json.loads((ROOT / "results" / "versions" / "today" / "boxes.json").read_text())


def _one(stem):
    f = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts = truth.gts[stem]
    stored = [Barrel(color=c, bbox=tuple(b), source=s) for c, b, s in _S["stored"].get(stem, [])]
    state = ct.classify_frame("", stored, gts, True).gt
    mask = pl.segment(f, pl.default_model())[0]
    b10 = det.detect(mask, det.DetConfig(), CAM)
    out = {}
    for name, cfg in SETTINGS.items():
        _, cands = cn.contrast_mask(f.rgb, mask, CAM, cfg, skip_boxes=tuple(b.bbox for b in b10))
        rows = []
        for c in cands:
            if not c.info.get("dark"):
                continue
            mine = [i for i, g in enumerate(gts) if cn._inside(g.bbox, c.x, c.row) and g.color == c.color]
            oth = [i for i, g in enumerate(gts) if cn._inside(g.bbox, c.x, c.row) and g.color != c.color]
            kind = ("missed barrel" if state[mine[0]] != ct.FOUND else "found barrel") if mine else ("other color" if oth else "off")
            rows.append({"color": "orange" if c.color == ORANGE else "blue", "row": c.row, "x": c.x, "strength": round(c.strength, 2), "kind": kind,
                         "reasons": list(c.info.get("reasons", [])), "painted": int(c.info.get("painted", 0))})
        out[name] = rows
    return {"stem": stem, "negative": not gts, "clean": bool(truth.clean[stem]), "cands": out}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    stems = [s for s in sorted(jg.train_frames()[cnd.ORDINARY]) if ct.condition_of(s) not in DIM1]
    with Pool(a.jobs, initializer=_init) as pool:
        rows = sorted(pool.imap_unordered(_one, stems, chunksize=2), key=lambda r: r["stem"])
    L = ["# M2: what the built rule proposes on the in-scope train frames (Current's color mask)", "",
         "A candidate here has passed the search (both sides at 1.15 and 5 spreads, a dark window, the band ratio). \"Painted\" = it also passed stage 11's "
         "checks and got paint; whether stages 1 to 10 then make a box is in `compare.md`.", "",
         "| setting | on a missed barrel: painted / refused | on a found barrel or left alone (found already, stage 11 has it) | on a barrel of the other color: painted / refused | off every barrel, frames with barrels: painted / refused | cluttered empty frames: painted / refused | clean empty frames: painted / refused |",
         "|---|---|---|---|---|---|---|"]
    for name in SETTINGS:
        n = Counter()
        for r in rows:
            for c in r["cands"][name]:
                alone = any(x in c["reasons"] for x in ("found_already", "stage11_here"))
                where = "alone" if alone or c["kind"] == "found barrel" else c["kind"] if c["kind"] != "off" else ("clean" if r["negative"] and r["clean"] else "clutter" if r["negative"] else "off")
                n[(where, "painted" if c["painted"] else "refused")] += 1
        L.append(f"| {name} | {n[('missed barrel', 'painted')]} / {n[('missed barrel', 'refused')]} | {n[('alone', 'painted')] + n[('alone', 'refused')]} | "
                 f"{n[('other color', 'painted')]} / {n[('other color', 'refused')]} | {n[('off', 'painted')]} / {n[('off', 'refused')]} | "
                 f"{n[('clutter', 'painted')]} / {n[('clutter', 'refused')]} | {n[('clean', 'painted')]} / {n[('clean', 'refused')]} |")
    L += ["", "## Every candidate of the rule that is not left alone", "", "| frame | color | stripe point (row, x) | strength | where | painted px | refused by |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        for c in r["cands"]["the rule"]:
            if any(x in c["reasons"] for x in ("found_already", "stage11_here")):
                continue
            where = c["kind"] if c["kind"] != "off" else ("clean empty frame" if r["negative"] and r["clean"] else "cluttered empty frame" if r["negative"] else "off every barrel")
            L.append(f"| {r['stem'].replace('4A8B_', '')} | {c['color']} | {c['row']}, {c['x']} | {c['strength']} | {where} | {c['painted']} | {', '.join(c['reasons'])} |")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "built_cands.json").write_text(json.dumps(rows))
    (OUT / "built_cands.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
