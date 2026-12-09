"""The verifier as the judge wants it (PREREG step 4.1):

    python <r4>/barrels/tools/judge.py --cand-fit hog_fit.py:fit_today --base-callable hog_fit.py:base_today --name hog_today --out ...

``base_<V>(stem, frame)``: version V's boxes on that clean photo, as stored by collect.py (the version run from
wip/exp-r4-half @ 6339508). ``fit_<V>(train_stems, held_place)``: the template and threshold of PREREG step 2 fitted
on ``train_stems`` (brightness 1 dropped inside ``data.fit``), returned as a detect_frame that computes each box's HOG
on the photo it is given and drops the boxes scoring under the threshold. It only ever removes boxes.
"""
from __future__ import annotations

import time

import common as C
import data as D

TIMES: list[tuple[int, float]] = []          # (boxes, seconds) per frame, crop + HOG + dot product


def verified(vi: int, w, t: float, seed: int = 0):
    def detect_frame(stem, frame):
        boxes = D.barrels_of(stem, vi, seed)
        if not boxes:
            return []
        t0 = time.perf_counter()
        sc = C.feats(C.gray_of(frame), [b.bbox for b in boxes]) @ w
        TIMES.append((len(boxes), time.perf_counter() - t0))
        return [b for b, x in zip(boxes, sc) if x >= t]
    return detect_frame


def _fit(vi: int):
    def fit(train_stems, held_place):
        f = D.fit(train_stems)
        d = verified(vi, f.w, f.t)
        d.describe = f"{C.VERSIONS[vi]} + HOG verifier (t = {f.t:.4f}, {f.n_pos} barrels + mirrors, {f.n_neg} negatives)"
        return d
    fit.describe = f"{C.VERSIONS[vi]} + the HOG verifier, fitted leave one place out"
    return fit


def _base(vi: int):
    def base(stem, frame):
        return D.barrels_of(stem, vi, 0)
    base.describe = f"{C.VERSIONS[vi]} (stored boxes, wip/exp-r4-half @ {C.VERSIONS_COMMIT}), no verifier"
    return base


fit_today, fit_today_H0, fit_N10S1, fit_N10S1_H0 = (_fit(i) for i in range(4))
base_today, base_today_H0, base_N10S1, base_N10S1_H0 = (_base(i) for i in range(4))
