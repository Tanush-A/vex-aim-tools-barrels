"""Shared pieces of M1b (warm-light color by ways other than "far from the table"; 2026-12-20). EXPERIMENT ONLY:
nothing that runs by default imports this. Train frames only; brightness 1 is never opened."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m1b_warm_color"
CACHE = OUT / "cache"                       # big, not committed (see .gitignore there)
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")       # brightness 1: out of every number, never opened
WARM = ("lampwarm6_wood", "lampwarm3_wood", "lampwarm6_bathtile", "lampwarm6_ottoman", "lampwarm6_glass")
BASES = {"Current": "versions/today", "No-correction": "2026-12-13_c2/clean_vs_today/C2", "With-correction": "2026-12-13_c2/clean_vs_today/N2"}


def lamp_of(cond: str) -> str:
    """warm / mid / cool lamp, or 'window, overhead' (every set that is not a lamp set)."""
    for k in ("warm", "mid", "cool"):
        if cond.startswith("lamp" + k):
            return k
    return "other"


def train_stems(scope_only: bool = True) -> list[str]:
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    jg.require_train(stems)
    return [s for s in stems if ct.condition_of(s) not in DIM1] if scope_only else stems


def stored_boxes(name: str) -> dict[str, list[Barrel]]:
    """The clean boxes ``check.py`` stored for a base version: stem -> [Barrel]."""
    d = json.loads((ROOT / "results" / BASES[name] / "boxes.json").read_text())
    return {s: [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in v] for s, v in d.items()}


def load_module(name: str, path: Path):
    if name not in sys.modules:
        sp = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(sp)
        sys.modules[name] = mod
        sp.loader.exec_module(mod)
    return sys.modules[name]


def lf_measure():
    """experiments/2026-12-12_lf_warm/measure.py: the barrel's parts from its label box and the camera geometry."""
    return load_module("lf_measure", HERE.parent / "2026-12-12_lf_warm" / "measure.py")


GATE, BAND = 50, 96             # the color step's horizon gate row; the bottom band the table reader reads
PARTS = ("lid", "upper", "stripe", "lower")
PLAIN_BAD = ("occluded", "truncated", "held", "no_stripe")
OFF_ABOVE, OFF_BAND, SKIP = 0, 1, 255


def zone_map(shape, gts):
    """(code, bi, rows): what every pixel of a labelled train frame is, for measuring only.

    code: 0 = off every label box (each grown as the table reader grows a box) and above the bottom band; 1 = the same
    inside the bottom band (the table); 10 * color + part (lid 0, upper body 1, stripe 2, lower body 3) = that part of
    a PLAIN barrel (not hidden, cut, held; the camera geometry fits its box), the middle 60 % of its width;
    50 + color = the middle of the box of a barrel that is hidden, cut or held (rows 15 % to 90 %, the middle 60 % of
    the width); 255 = not read (above row 50, or inside a grown label box and in no part).
    bi: the barrel's index in ``gts`` (-1 off a barrel). rows: per barrel a dict (plain, err, width_pred)."""
    import numpy as np
    M = lf_measure()
    lg = load_module("lg", HERE.parent / "2026-12-12_lg_table" / "lg.py")
    h, w = shape
    code = np.full((h, w), SKIP, np.uint8)
    bi = np.full((h, w), -1, np.int32)
    off = lg.off_barrel((h, w), gts)
    code[off] = OFF_ABOVE
    code[h - BAND:][off[h - BAND:]] = OFF_BAND
    rows = [None] * len(gts)
    order = sorted(range(len(gts)), key=lambda i: not any(f in gts[i].flags for f in PLAIN_BAD))     # hidden / cut ones first, plain on top
    for i in order:
        g = gts[i]
        cut = g.bbox[3] >= h - 1 or "truncated" in g.flags or "occluded" in g.flags
        geom = M.fit_rows(g.bbox, cut)
        plain = not any(f in g.flags for f in PLAIN_BAD) and geom["err"] <= 0.25
        x0, y0, x1, y1 = g.bbox
        cx, bw, bh = (x0 + x1) / 2, x1 - x0, y1 - y0
        c0, c1 = max(0, int(round(cx - 0.3 * bw))), min(w, int(round(cx + 0.3 * bw)))
        rows[i] = {"plain": bool(plain), "err": round(geom["err"], 3), "width_pred": round(geom["width_px"], 1)}
        if plain:
            for pi, part in enumerate(PARTS):
                ra, rb = M.part_rows(geom)[part]
                r0 = max(0, int(round(ra)))
                r1 = min(h, max(r0 + 1, int(round(rb))))
                code[r0:r1, c0:c1] = 10 * int(g.color) + pi
                bi[r0:r1, c0:c1] = i
        else:
            r0, r1 = max(0, int(round(y0 + 0.15 * bh))), min(h, int(round(y1 - 0.10 * bh)))
            code[r0:r1, c0:c1] = 50 + int(g.color)
            bi[r0:r1, c0:c1] = i
    code[:GATE] = SKIP
    return code, bi, rows
