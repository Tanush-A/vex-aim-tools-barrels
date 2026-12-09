"""Leaving one place out, for the choice between the two robust-extent settings (PREREG.md, addendum 1).

For each held-out place: the setting (q = 0.25 or 0.5) with the higher found count on the OTHER places' clean train
frames is taken (tie: fewer boxes off a barrel, then 0.25) and run on the held-out place. The counts come from the
boxes ``check.py`` saved for both versions (``results/versions/<name>/boxes.json``), scored here against the labels.

    R2_BASE=R1 python tools/judge.py --cand-fit experiments/2026-12-09_r2_switch/lopo_fit.py:fit \
        --base-callable experiments/2026-12-09_r2_switch/lopo_fit.py:base --name r2_rb_lopo_R1
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

BASE = os.environ.get("R2_BASE", "R1")
ARMS = (f"{BASE}_rb25", f"{BASE}_rb50")
_SCORE: dict = {}
_DET: dict = {}
PICKS: dict = {}


def _scores(name: str) -> dict:
    """Per clean train frame: (found, boxes off a barrel) of a version, from its saved boxes."""
    if name not in _SCORE:
        boxes = json.loads((ROOT / "results" / "versions" / name / "boxes.json").read_text())
        truth = jg.load_truth(list(boxes))
        out = {}
        for stem, bs in boxes.items():
            preds = [Barrel(color=c, bbox=tuple(b), source=s) for c, b, s in bs]
            fc = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
            out[stem] = (fc.n_gt(ct.FOUND), fc.extra)
        _SCORE[name] = out
    return _SCORE[name]


def _det(name: str):
    if name not in _DET:
        _DET[name] = V.make(name)
    return _DET[name]


def fit(train_stems, held_place):
    tally = []
    for i, arm in enumerate(ARMS):
        sc = _scores(arm)
        tally.append((-sum(sc[s][0] for s in train_stems), sum(sc[s][1] for s in train_stems), i, arm))
    arm = min(tally)[3]
    PICKS[held_place] = arm
    print(f"   held out {held_place}: {[(t[3], -t[0], t[1]) for t in tally]} -> {arm}", flush=True)
    d = _det(arm)
    return lambda stem, frame: list(d(frame))


def base(stem, frame):
    return list(_det(BASE)(frame))


base.describe = f"the version {BASE}"
