"""The fit rule of PREREG.md (rule A, the second way to pass), for ``tools/judge.py --cand-fit fit.py:fit_<base>``.

g_min = the largest G2 of a route candidate on the training frames (the other places, brightness 1 left out) that
passes ``contrast.measure``, is not inside a box of stages 1-10, and whose stripe point lies in no true box of its own
color; rounded up to the next 0.01. The route candidates of every train frame were read once by ``measure.py`` (today's
path) into ``results/2026-12-09_r6_glare/frames.json``; the fit reads only the frames it is given.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
sys.path.insert(0, str(HERE))
import versions as V  # noqa: E402
from measure import fit_gmin  # noqa: E402

FRAMES = ROOT / "results" / "2026-12-09_r6_glare" / "frames.json"
_CACHE: dict = {}


def frames() -> dict:
    if "f" not in _CACHE:
        _CACHE["f"] = {fr["stem"]: fr for fr in json.loads(FRAMES.read_text())}
    return _CACHE["f"]


def gmin_for(stems) -> float:
    fr = frames()
    missing = [s for s in stems if s not in fr]
    if missing:
        raise KeyError(f"{len(missing)} training frames not in {FRAMES.name}: {missing[:3]}")
    return fit_gmin([fr[s] for s in stems])


def spec_with(base: str, gmin: float) -> dict:
    sp = copy.deepcopy(V.spec(base))
    sp["contrast"] = {**sp.get("contrast", {}), "x_glare_min": gmin}
    return sp


def _fit(base: str):
    def fit(train_stems, held_place):
        g = gmin_for(train_stems)
        d = V.make(spec_with(base, g))

        def detect_frame(stem, frame):
            return d(frame)
        detect_frame.describe = f"{base} + glare route, g_min {g:.2f} (fitted without {held_place})"
        detect_frame.gmin = g
        print(f"fold {held_place}: g_min {g:.2f}", flush=True)
        return detect_frame
    return fit


def _base(base: str):
    d = V.make(base)

    def detect_frame(stem, frame):
        return d(frame)
    detect_frame.describe = f"the version {base}"
    return detect_frame


fit_today, fit_R1, fit_N10S1 = _fit("today"), _fit("R1"), _fit("N10S1")
base_R1, base_N10S1 = _base("R1"), _base("N10S1")
