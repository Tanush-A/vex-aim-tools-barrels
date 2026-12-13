"""Shared pieces of the L-g experiment (PREREG.md): the wide windows, the corrected picture, the families of step 2c,
the numbers read off a ``tablerow.TableRead``. EXPERIMENT ONLY: nothing that runs by default imports this."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, geometry as geo, pipeline as pl, tablerow as tr  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
OUT = ROOT / "results" / "2026-12-12_lg_table"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")       # brightness 1: out of every number
WIN = {"o_hi": 20, "b_lo": 95, "b_s": 60}                            # N10S1's wide windows (sized.win)
WIDE_HUE = ((3.0, 20.0), (95.0, 119.0))                              # their hue ranges: orange, blue
CFG = tr.TableRowConfig()
_M: dict = {}


def arms():
    """experiments/2026-12-04_color/arms.py (loaded once by ``versions``)."""
    return V._arms()


def in_scope(stem: str) -> bool:
    return ct.condition_of(stem) not in DIM1


def core_model():
    return pl.default_model()


def wide_model():
    if "wide" not in _M:
        _M["wide"] = arms().model_for(WIN)
    return _M["wide"]


def corrected(frame):
    """The picture the color step of a stack "K" version (N10S1) reads."""
    return pl.Frame.from_image(arms().stack.corr.exposure_then_half_gray(np.asarray(frame.bgr)))


def sized_kw() -> dict:
    s = V.spec("N10S1")["sized"]
    assert s["win"] == WIN
    return {k: v for k, v in s.items() if k != "win"}


def families() -> dict[str, dict]:
    """The six specs of step 2c: core (fixed colors), patch (N10S1's wide windows in barrel-sized patches), wide (the
    wide windows frame-wide), in family N (N10S1's stack, corrected picture) and family C (C1, original picture)."""
    n, c = V.spec("N10S1"), V.spec("C1")
    n_core = {k: v for k, v in n.items() if k != "sized"}
    return {"N_core": n_core, "N_patch": n, "N_wide": {**n_core, "color": WIN},
            "C_core": c, "C_patch": {**c, "sized": n["sized"]}, "C_wide": {**c, "color": WIN}}


def stored_boxes(name: str) -> dict[str, list[tuple]]:
    """The clean boxes ``check.py`` stored for a version: stem -> [(x0, y0, x1, y1), ...]."""
    d = json.loads((ROOT / "results" / "versions" / name / "boxes.json").read_text())
    return {s: [tuple(int(x) for x in b[1]) for b in v] for s, v in d.items()}


def off_barrel(shape, gts, cfg: tr.TableRowConfig = CFG) -> np.ndarray:
    """True outside every label box grown as the reader grows a box (sides and above ``margin`` x width, below
    ``below`` x height)."""
    h, w = shape[:2]
    m = np.ones((h, w), bool)
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        bw, bh = x1 - x0, y1 - y0
        m[max(0, math.floor(y0 - cfg.margin * bw)):min(h, math.ceil(y1 + cfg.below * bh)),
          max(0, math.floor(x0 - cfg.margin * bw)):min(w, math.ceil(x1 + cfg.margin * bw))] = False
    return m


def circ(a: float, b: float) -> float:
    """The distance between two hues around the circle (OpenCV units, 0-180)."""
    d = abs(a - b) % 180.0
    return min(d, 180.0 - d)


def hue_gap(h: float | None) -> float | None:
    """The distance from a hue to the nearer wide window (0 inside one)."""
    if h is None:
        return None
    return min(0.0 if lo <= h <= hi else min(circ(h, lo), circ(h, hi)) for lo, hi in WIDE_HUE)


def pack(r: tr.TableRead) -> dict:
    rd = lambda t, k=1: None if t is None else [round(float(v), k) for v in t]
    return {"ok": bool(r.ok), "n": int(r.n), "share": round(r.share, 3), "closeups": int(r.closeups), "rgb": rd(r.rgb), "hsv": rd(r.hsv),
            "sp_hsv": rd(r.spread_hsv), "sp_rgb": rd(r.spread_rgb), "uneven": round(r.uneven, 3), "q": None if r.q is None else round(r.q, 3),
            "ab": None if r.chans is None else [round(r.chans[0], 4), round(r.chans[1], 4)],
            "hue_gap": None if r.hsv is None else round(hue_gap(r.hsv[0]), 1)}


def shares(r: tr.TableRead, core: np.ndarray, wide: np.ndarray) -> dict:
    """Of the pixels the reader used: the share the wide windows paint (either color; per color), and the share the
    fixed windows paint. ``core`` / ``wide``: the class masks of the two color models on the picture that was read."""
    if not r.n:
        return {"in_wide": None, "in_wide_o": None, "in_wide_b": None, "in_fixed": None}
    w, c = wide[r.mask], core[r.mask]
    return {"in_wide": round(float((w != OTHER).mean()), 4), "in_wide_o": round(float((w == ORANGE).mean()), 4),
            "in_wide_b": round(float((w == BLUE).mean()), 4), "in_fixed": round(float((c != OTHER).mean()), 4)}


def _rank(a) -> np.ndarray:
    a = np.asarray(a, float)
    order = np.argsort(a, kind="mergesort")
    r = np.empty(len(a))
    r[order] = np.arange(len(a), dtype=float)
    for v in np.unique(a):                    # ties share the mean rank
        sel = a == v
        r[sel] = r[sel].mean()
    return r


def spearman(x, y) -> float | None:
    ok = [(a, b) for a, b in zip(x, y) if a is not None and b is not None]
    if len(ok) < 5:
        return None
    rx, ry = _rank([a for a, _ in ok]), _rank([b for _, b in ok])
    if rx.std() == 0 or ry.std() == 0:
        return None
    return round(float(np.corrcoef(rx, ry)[0, 1]), 2)


def vals(a) -> list:
    return [v for v in a if v is not None]


def med(a, k: int = 2):
    a = vals(a)
    return round(float(np.median(a)), k) if a else None


def pct(a, p: float, k: int = 2):
    a = vals(a)
    return round(float(np.percentile(a, p)), k) if a else None


def mx(a, k: int = 2):
    a = vals(a)
    return round(float(max(a)), k) if a else None


def mn(a, k: int = 2):
    a = vals(a)
    return round(float(min(a)), k) if a else None
