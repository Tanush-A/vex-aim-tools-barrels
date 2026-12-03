"""The arms of the flicker block: today and each fix, as a ``detect(frame, hints=()) -> list[Barrel]``. Plan:
PROPOSALS.md. Every arm is today's ``pipeline.detect_frame`` with numbers changed; ``base`` is exactly today."""
from __future__ import annotations

import dataclasses

from barrels import contrast as cn, detector as det, geometry as geo, pipeline as pl

CAM = geo.AIM_4A8B6118_BOXFIT
DARK_GAIN = 2.0                      # S5: the brightest 1 % of the frame under 100 (of 255)
HINT = {"hint_strength_min": 0.9, "hint_orange_min": 0.5}

ARMS: dict[str, dict] = {
    "base": {},
    "F1a": {"det": {"edge_mix": 0.5}},
    "F1b": {"det": {"edge_mix": 0.25}},
    "F2": {"contrast": HINT, "hints": True},
    "F12": {"det": {"edge_mix": 0.5}, "contrast": HINT, "hints": True},
    "S4": {"stack": ("W", True, True)},                                        # 2026-12-02 stack (wip/exp-stack)
    "S3": {"stack": ("K", True, True)},
    "S4F": {"stack": ("W", True, True), "det": {"edge_mix": 0.25}},           # the stack + F1b
    "S3F": {"stack": ("K", True, True), "det": {"edge_mix": 0.25}},
    "S5F": {"stack": ("auto", True, True), "det": {"edge_mix": 0.25}},
    "S6F": {"stack": ("auto3", True, True), "det": {"edge_mix": 0.25}},
    "S3FH": {"stack": ("K", True, True), "det": {"edge_mix": 0.25}, "hints": True},   # + F2 (stage 11's hints, defaults 0.9 / 0.5)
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
    if "stack" in spec:
        import sys
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-02_stack"))
        import stack

        def detect_stack(frame, hints=()):
            global _MODEL
            if _MODEL is None:
                _MODEL = pl.default_model()
            mode = spec["stack"]
            if mode[0] == "auto3":          # S6: as S5, but not past gain 3 (chosen AFTER seeing S5's wrong-color boxes on the brightness-1 wood desk)
                import numpy as np
                p = max(float(np.percentile(np.asarray(frame.bgr)[50:].max(-1), 99.0)), 1.0)
                mode = ("W" if DARK_GAIN <= 200.0 / p < 3.0 else "K",) + tuple(mode[1:])
            if mode[0] == "auto":           # W on a dark frame (exposure gain >= DARK_GAIN), else K (2026-12-03, fixed before running)
                import numpy as np
                p = max(float(np.percentile(np.asarray(frame.bgr)[50:].max(-1), 99.0)), 1.0)
                mode = ("W" if 200.0 / p >= DARK_GAIN else "K",) + tuple(mode[1:])
            return stack.run(frame, *mode, model=_MODEL, cam=CAM, det_cfg=dcfg, hints=tuple(hints) if use_hints else ())
        detect_stack.uses_hints = use_hints
        detect_stack.track = {}
        return detect_stack

    def detect(frame, hints=()):
        global _MODEL
        if _MODEL is None:
            _MODEL = pl.default_model()
        boxes = _DETECT(frame, _MODEL, CAM, dcfg, contrast_cfg=ccfg, hints=tuple(hints) if use_hints else ())
        return post(frame, boxes, dcfg) if post else boxes
    detect.uses_hints = use_hints
    detect.track = spec.get("track", {})
    return detect
