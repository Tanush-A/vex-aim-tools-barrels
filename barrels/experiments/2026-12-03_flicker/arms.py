"""The arms of the flicker block: today and each fix, as a ``detect(frame, hints=()) -> list[Barrel]``. Plan:
PROPOSALS.md. Every arm is today's ``pipeline.detect_frame`` with numbers changed; ``base`` is exactly today."""
from __future__ import annotations

import dataclasses

from barrels import contrast as cn, detector as det, geometry as geo, pipeline as pl

CAM = geo.AIM_4A8B6118_BOXFIT
HINT = {"hint_strength_min": 0.9, "hint_orange_min": 0.5}

ARMS: dict[str, dict] = {
    "base": {},
    "F1a": {"det": {"edge_mix": 0.5}},
    "F1b": {"det": {"edge_mix": 0.25}},
    "F2": {"contrast": HINT, "hints": True},
    "F12": {"det": {"edge_mix": 0.5}, "contrast": HINT, "hints": True},
    "F1b2": {"det": {"edge_mix": 0.25}, "contrast": HINT, "hints": True},     # the pick: F1b + F2
    # "F4": {"det": {"side_first": 1.0}},  tried 2026-12-03: no effect on flicker (shown jumps 89 -> 87), code removed
    "T5": {"det": {"edge_mix": 0.5}, "contrast": HINT, "hints": True, "track": {"smooth": 5}},
    "T3w": {"det": {"edge_mix": 0.5}, "contrast": HINT, "hints": True, "track": {"window": 5, "min_hits": 3, "smooth": 5}},
}

_MODEL = None
_DETECT = pl.detect_frame          # kept: gate_check.py replaces pl.detect_frame with an arm


def make(arm: str):
    spec = ARMS[arm]
    dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    use_hints = bool(spec.get("hints"))
    post = spec.get("post")

    def detect(frame, hints=()):
        global _MODEL
        if _MODEL is None:
            _MODEL = pl.default_model()
        boxes = _DETECT(frame, _MODEL, CAM, dcfg, contrast_cfg=ccfg, hints=tuple(hints) if use_hints else ())
        return post(frame, boxes, dcfg) if post else boxes
    detect.uses_hints = use_hints
    detect.track = spec.get("track", {})
    return detect
