#!/usr/bin/env python3
"""M1a, step 1: MEASURING ONLY. Nothing is judged, no detector is changed, no pixel is changed. Train frames only;
brightness 1 is never opened.

    python measure.py [--jobs 3] [--limit N]     # -> results/2026-12-20_m1a_table_far/measure.json.gz
    python tables.py                             # measure.md from it

The question (Tanush's idea): may a pixel take a WIDER color range only when its color is far from the table's own
colors? Per in-scope train frame, in two families (C: the original picture, what No-correction's color step reads;
N: the corrected picture, what With-correction's color step reads):

1. the fixed colors' mask; stages 1 to 10 on it (the boxes the detector has when the color step runs); the table from
   the bottom rows with those boxes masked (``tablerow.read``); the table's colors as a cloud (``tablefar.cloud``);
2. three wider windows: ``w60`` (With-correction's patches: orange hue to 20, blue hue from 95, blue S from 60), ``w35``
   (the same with the blue floor at 35), ``xl`` (a ceiling for looking: orange hue to 24 and S from 120, blue hue 80 to
   125 and S from 25). The pixels a window ADDS = inside it, not painted by the fixed colors;
3. each added pixel sorted by what it is:
   - ``right``: inside a part of a labelled barrel (lid, upper body, stripe, lower body: the middle 60 % of the label
     box, rows from the camera geometry, as L-f) and of that part's own color: the paint we want;
   - ``wrong``: inside a part, of the other color;
   - ``rim``: inside a label box grown as the table reader grows a box, in no part: the barrel's edge, its shadow;
   - off every barrel, by zone: ``band`` (the bottom 96 rows: table, and where the cloud was read), ``mid`` (below the
     horizon row 76 and above the band: the table farther away and whatever stands on it), ``far`` (rows 50 to 75,
     above the horizon: walls, cabinets);
4. for each added pixel its distance to the table's colors, four ways (``tablefar.distances``), kept as histograms.

Per labelled barrel: per window the right-colored added pixels with their distance histograms, and whether the stored
clean boxes of No-correction (C2) and With-correction (N2) found it.
"""
from __future__ import annotations

import argparse
import dataclasses
import gzip
import importlib.util
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m1a_table_far"
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-12_lg_table"))
import versions as V  # noqa: E402
import lg  # noqa: E402

from barrels import conditions as cnd, counting as ct, detector as det, geometry as geo, judge as jg, pipeline as pl  # noqa: E402
from barrels import tablefar as tf, tablerow as tr  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
HORIZON = 76                                        # the camera's horizon row: above it nothing is table
DIM1 = lg.DIM1
WINDOWS = {"w60": {"o_hi": 20, "b_lo": 95, "b_s": 60}, "w35": {"o_hi": 20, "b_lo": 95, "b_s": 35},
           "xl": {"o_hi": 24, "o_s": 120, "b_lo": 80, "b_hi": 125, "b_s": 25}}
BASES = {"C": "C2", "N": "N2"}                      # family -> the version whose color step reads that picture
STORED = {"C2": "2026-12-13_c2/clean_vs_today/C2", "N2": "2026-12-13_c2/clean_vs_today/N2"}
CNAME = {ORANGE: "orange", BLUE: "blue"}
CATS = ("right", "wrong", "rim", "band", "mid", "far")
# histogram edges per distance measure (the last bin also holds everything beyond it)
EDGES = {"hs": np.arange(0, 41, 1.0), "ab": np.arange(0, 1.0001, 0.02), "med_ab": np.arange(0, 1.0001, 0.02), "med_abz": np.arange(0, 25.001, 0.5)}
PLAIN_BAD = ("occluded", "truncated", "held", "no_stripe")
_S: dict = {}


def _lf():
    """fit_rows / part_rows of L-f's measure.py (the barrel's parts from its label box and the camera geometry)."""
    if "lf_measure" not in sys.modules:
        sp = importlib.util.spec_from_file_location("lf_measure", HERE.parent / "2026-12-12_lf_warm" / "measure.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["lf_measure"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["lf_measure"]


def hist(v: np.ndarray, key: str) -> list[int]:
    e = EDGES[key]
    h = np.histogram(np.clip(v, e[0], e[-1] - 1e-6), bins=e)[0]
    out = [int(x) for x in h]
    while out and out[-1] == 0:
        out.pop()
    return out


def part_masks(shape, gts) -> tuple[np.ndarray, list]:
    """(H x W uint8: 0 = no part, else the class that part should be painted; per barrel its parts' slices)."""
    lf = _lf()
    h, w = shape
    want = np.zeros((h, w), np.uint8)
    per = []
    for gt in gts:
        cut = gt.bbox[3] >= h - 1 or "truncated" in gt.flags or "occluded" in gt.flags
        g = lf.fit_rows(gt.bbox, cut)
        x0, _, x1, _ = gt.bbox
        cx, bw = (x0 + x1) / 2, x1 - x0
        c0, c1 = max(0, int(round(cx - 0.3 * bw))), min(w, int(round(cx + 0.3 * bw)))
        parts = {}
        for part, (ra, rb) in lf.part_rows(g).items():
            r0 = int(round(ra))
            r1 = max(r0 + 1, int(round(rb)))
            r0, r1 = max(0, r0), min(h, r1)
            if r1 <= r0 or c1 <= c0:
                continue
            c = gt.color if part != "stripe" else (BLUE if gt.color == ORANGE else ORANGE)
            parts[part] = (slice(r0, r1), slice(c0, c1), c)
            want[r0:r1, c0:c1] = c
        per.append({"parts": parts, "err": round(g["err"], 3)})
    return want, per


def zones(shape) -> np.ndarray:
    """1 = the band the table is read from, 2 = below the horizon and above the band, 3 = above the horizon."""
    h, w = shape
    band = tr.TableRowConfig().band_rows
    z = np.full((h, w), 2, np.uint8)
    z[h - band:] = 1
    z[:HORIZON] = 3
    return z


def one(stem: str) -> dict:
    fr = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts, clean = truth.gts[stem], bool(truth.clean[stem])
    h, w = fr.shape
    cond = ct.condition_of(stem)
    row = {"stem": stem, "cond": cond, "place": cnd.info(cond).place, "clean": clean, "negative": not gts, "n_gt": len(gts), "fam": {}}
    want, per = part_masks((h, w), gts)
    off = lg.off_barrel((h, w), gts)
    zone = zones((h, w))
    states = {}
    for v in STORED:
        preds = [Barrel(color=c, bbox=tuple(b), source=s) for c, b, s in _S["stored"][v].get(stem, [])]
        states[v] = ct.classify_frame(stem, preds, gts, clean).gt
    m = pl.default_model()
    for fam, pic in (("C", fr), ("N", lg.corrected(fr))):
        core = pl.segment(pic, m)[0]
        boxes = det.detect(core, _S["dcfg"][fam], CAM)
        r = tr.read(pic.rgb, boxes, CAM)
        cl = tf.cloud(pic, r)
        D = tf.distances(pic, cl)
        F = {"ok": bool(r.ok), "share": round(r.share, 3), "closeups": int(r.closeups), "hsv": None if r.hsv is None else [round(float(x), 1) for x in r.hsv],
             "cells_hs": cl.cells_hs, "cells_ab": cl.cells_ab, "n_bright": cl.n_bright, "boxes": len(boxes), "win": {}, "barrels": []}
        wide = {k: pl.segment(pic, _S["wide"][k])[0] for k in WINDOWS}
        for k, wm in wide.items():
            ext = (wm != OTHER) & (core == OTHER)
            W = {}
            for c in (ORANGE, BLUE):
                e = ext & (wm == c)
                cat = {"right": e & (want == c), "wrong": e & (want != 0) & (want != c), "rim": e & (want == 0) & ~off,
                       "band": e & off & (zone == 1), "mid": e & off & (zone == 2), "far": e & off & (zone == 3)}
                W[CNAME[c]] = {n: {"n": int(sel.sum()), **({q: hist(D[q][sel], q) for q in EDGES} if sel.any() else {})} for n, sel in cat.items()}
            F["win"][k] = W
        for i, gt in enumerate(gts):
            b = {"i": i, "color": CNAME[gt.color], "flags": sorted(gt.flags), "plain": not any(f in gt.flags for f in PLAIN_BAD), "err": per[i]["err"],
                 "state": states[BASES[fam]][i], "parts": {}, "win": {}}
            for part, (rs, cs, c) in per[i]["parts"].items():
                b["parts"][part] = {"n": int((rs.stop - rs.start) * (cs.stop - cs.start)), "fixed": int((core[rs, cs] == c).sum()),
                                    **{k: int((wide[k][rs, cs] == c).sum()) for k in WINDOWS}}
            for k, wm in wide.items():
                e = np.zeros((h, w), bool)
                for part, (rs, cs, c) in per[i]["parts"].items():
                    e[rs, cs] |= (wm[rs, cs] == c) & (core[rs, cs] == OTHER)
                b["win"][k] = {"n": int(e.sum()), **({q: hist(D[q][e], q) for q in EDGES} if e.any() else {})}
            F["barrels"].append(b)
        row["fam"][fam] = F
    return row


def setup():
    import cv2
    cv2.setNumThreads(1)
    A = V._arms()
    _S["wide"] = {k: A.model_for(win) for k, win in WINDOWS.items()}
    _S["dcfg"] = {fam: dataclasses.replace(det.DetConfig(), **V.spec(name).get("det", {})) for fam, name in BASES.items()}
    _S["stored"] = {v: json.loads((ROOT / "results" / sub / "boxes.json").read_text()) for v, sub in STORED.items()}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames, written to measure_smoke.json.gz")
    a = ap.parse_args()
    stems = [s for s in sorted(jg.train_frames()[cnd.ORDINARY]) if ct.condition_of(s) not in DIM1]      # brightness 1 is never opened
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    jg.require_train(stems)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    with Pool(a.jobs, initializer=setup) as pool:
        for n, r in enumerate(pool.imap_unordered(one, stems, chunksize=2)):
            rows.append(r)
            if n % 30 == 0:
                print(n, "of", len(stems), flush=True)
    rows.sort(key=lambda r: r["stem"])
    name = "measure_smoke.json.gz" if a.limit else "measure.json.gz"
    with gzip.open(OUT / name, "wt") as fh:
        json.dump({"windows": WINDOWS, "edges": {k: [float(e[0]), float(e[1] - e[0]), len(e) - 1] for k, e in EDGES.items()}, "frames": rows}, fh)
    print(len(rows), "frames ->", OUT / name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
