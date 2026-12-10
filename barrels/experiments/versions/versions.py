"""Every judged detector version, runnable by name, side by side (Tanush 2026-12-09, DECISIONS 2026-12-09).

One file per version in ``specs/<name>.json``: ``{"note": plain words, "from": the experiment folder, "spec": {...}}``.
``spec`` is an arm of ``experiments/2026-12-04_color/arms.py`` (``stack``, ``det``, ``sized``, ``contrast``, ``yield``,
``hints``, ``track``, ... and whatever a later experiment adds there). ``today`` is ``{}``: ``pipeline.detect_frame``.
A version whose spec has ``hints`` or ``track`` is a LIVE setup (it reads the boxes shown on the frame before); on one
still photo it is the same as its still version.

    from versions import make, names
    detect = make("R1")            # detect(frame, hints=()) -> list[Barrel];  detect.track = the tracker numbers

EXPERIMENT ONLY. Nothing that runs by default imports this. Check a version: ``check.py``.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPECS = HERE / "specs"


def _arms():
    if "arms_color" not in sys.modules:
        sp = importlib.util.spec_from_file_location("arms_color", HERE.parent / "2026-12-04_color" / "arms.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["arms_color"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["arms_color"]


def load() -> dict[str, dict]:
    return {p.stem: json.loads(p.read_text()) for p in sorted(SPECS.glob("*.json"))}


def names() -> list[str]:
    return list(load())


def spec(name: str) -> dict:
    return load()[name]["spec"]


def make(name: str):
    """``detect(frame, hints=()) -> list[Barrel]`` for a version name (or a spec dict, for a quick try)."""
    sp = spec(name) if isinstance(name, str) else name
    d = _arms().make(sp)

    def detect(frame, hints=()):
        return d(frame, hints)
    detect.track = sp.get("track", {})
    detect.uses_hints = bool(sp.get("hints"))
    detect.name = name if isinstance(name, str) else "spec"
    if hasattr(d, "reset"):                # a version that keeps frames (R2 "avg"): reset() = a new still scene
        detect.reset = d.reset
        detect.averager = d.averager
    return detect


if __name__ == "__main__":
    for n, v in load().items():
        print(f"{n:14s} {v.get('note', '')}")
