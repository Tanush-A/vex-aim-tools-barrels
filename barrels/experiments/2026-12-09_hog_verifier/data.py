"""The stored boxes and features (collect.py) and the fit of PREREG.md, step 2."""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np

import common as C

NOTHING = C.ct.NOTHING
_BG: dict = {}


@dataclass
class Fit:
    w: np.ndarray
    t: float
    n_pos: int
    n_neg: int
    n_true: int


@lru_cache(maxsize=None)
def load(stem: str) -> dict:
    z = np.load(C.CACHE / f"{stem}.npz")
    return {k: z[k] for k in z.files}


def props(stem: str, seed: int = 0, ver: int | None = None) -> dict:
    d = load(stem)
    m = d["p_seed"] == seed
    if ver is not None:
        m &= d["p_ver"] == ver
    return {k[2:]: d[k][m] for k in ("p_ver", "p_bb", "p_col", "p_state", "p_f", "p_src")}


def barrels_of(stem: str, ver: int, seed: int = 0) -> list:
    p = props(stem, seed, ver)
    return [C.Barrel(color=int(c), bbox=tuple(int(v) for v in b), source=str(s)) for b, c, s in zip(p["bb"], p["col"], p["src"])]


def _distinct(bb: np.ndarray) -> np.ndarray:
    """Index of the first copy of each distinct box."""
    seen, keep = set(), []
    for i, b in enumerate(map(tuple, bb.astype(int))):
        if b not in seen:
            seen.add(b); keep.append(i)
    return np.array(keep, int)


def pieces(stem: str) -> dict:
    """Per frame, clean photo: positives (labelled + mirrors, paired), negatives (distinct boxes on nothing, random),
    the true boxes of all versions (for the threshold; not made distinct), and the evaluation sets of step 3."""
    d = load(stem)
    p = props(stem, 0)
    nothing = np.where(p["state"] == NOTHING)[0]
    nothing = nothing[_distinct(p["bb"][nothing])] if len(nothing) else nothing
    true = np.where(np.isin(p["state"], C.TRUE_STATES))[0]
    true_d = true[_distinct(p["bb"][true])] if len(true) else true
    return {"pos": d["gt_f"], "pos_m": d["gt_fm"], "neg_nothing": p["f"][nothing], "neg_rand": d["rnd_f"],
            "true_all": p["f"][true], "true_distinct": p["f"][true_d]}


def fit(stems, n_pos: int | None = None, rng=None) -> Fit:
    """The template and threshold of PREREG step 2, from these frames (brightness 1 dropped here, always)."""
    stems = C.in_scope(stems)
    P = [pieces(s) for s in stems]
    pos = np.concatenate([q["pos"] for q in P]); pos_m = np.concatenate([q["pos_m"] for q in P])
    if n_pos is not None and n_pos < len(pos):
        idx = (rng or np.random.default_rng(0)).choice(len(pos), n_pos, replace=False)
        pos, pos_m = pos[idx], pos_m[idx]
    Pos = np.concatenate([pos, pos_m])
    key = tuple(sorted(stems))
    if key not in _BG:                                  # the background statistics depend on the frames only
        Neg = np.concatenate([q["neg_nothing"] for q in P] + [q["neg_rand"] for q in P])
        if len(_BG) > 40:
            _BG.clear()
        _BG[key] = C.background(Neg)
    mn, Sinv, n_neg = _BG[key]
    w = (Sinv @ (Pos.mean(0, dtype=np.float64) - mn)).astype(np.float32)
    Neg = range(n_neg)
    T = np.concatenate([q["true_all"] for q in P])
    t = float(np.percentile(T @ w, C.PCT)) if len(T) else float("-inf")
    return Fit(w, t, len(pos), len(Neg), len(T))


def eval_sets(stems):
    """(positives, negatives, hard negatives) features of step 3 on these frames."""
    P = [pieces(s) for s in stems]
    pos = np.concatenate([q["true_distinct"] for q in P])
    hard = np.concatenate([q["neg_nothing"] for q in P])
    neg = np.concatenate([hard] + [q["neg_rand"] for q in P])
    return pos, neg, hard


def score_auc(f: Fit, stems) -> tuple[float, float, int, int]:
    pos, neg, hard = eval_sets(stems)
    a = C.auc(pos @ f.w, neg @ f.w)
    ah = C.auc(pos @ f.w, hard @ f.w) if len(hard) >= 5 else float("nan")
    return a, ah, len(pos), len(hard)


def places(stems) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for s in stems:
        out.setdefault(C.ct.place_of(s), []).append(s)
    return out
