"""Any registered version as a judge function, by name: ``tools/judge.py --base-callable fns.py:R1`` or
``--cand-callable fns.py:R1A``. (``fns.NAME`` is ``lambda stem, frame: versions.make(NAME)(frame)``.)"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "versions"))
import versions as V  # noqa: E402

_MADE: dict = {}


def __getattr__(name: str):
    if name.startswith("_") or name not in V.names():
        raise AttributeError(name)
    if name not in _MADE:
        d = V.make(name)

        def detect_frame(stem, frame, _d=d):
            return _d(frame)
        detect_frame.describe = f"the version {name}: {V.load()[name].get('note', '')}"
        _MADE[name] = detect_frame
    return _MADE[name]
