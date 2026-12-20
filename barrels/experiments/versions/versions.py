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
    """Every version by name. A file with ``"alias": "<name>"`` is a plain name for another version (DECISIONS
    2026-12-19: Current, No-correction, With-correction): it runs that version's spec, whatever that spec becomes."""
    d = {p.stem: json.loads(p.read_text()) for p in sorted(SPECS.glob("*.json"))}
    for v in d.values():
        if "alias" in v:
            v["spec"] = d[v["alias"]]["spec"]
    return d


def names() -> list[str]:
    return list(load())


def spec(name: str) -> dict:
    return load()[name]["spec"]


def make(name: str):
    """``detect(frame, hints=()) -> list[Barrel]`` for a version name (or a spec dict, for a quick try)."""
    sp = spec(name) if isinstance(name, str) else name
    d = d0 = _arms().make(sp)
    if sp.get("avg"):                           # R2 (2026-12-09): the last k frames of a still camera read as one picture
        if "r2_tavg" not in sys.modules:        # (experiments/2026-12-09_r2_mask/tavg.py); one still photo is read unchanged
            s2 = importlib.util.spec_from_file_location("r2_tavg", HERE.parent / "2026-12-09_r2_mask" / "tavg.py")
            sys.modules["r2_tavg"] = importlib.util.module_from_spec(s2)
            s2.loader.exec_module(sys.modules["r2_tavg"])
        d = sys.modules["r2_tavg"].wrap(d, sp["avg"])
        if sp.get("still_gentle"):              # M5a (2026-12-20): a gentler still camera; its color step also reads the copies
            d0.state["still_buf"] = d.buf       # themselves (experiments/2026-12-20_m5a_still_camera/gentle.py)

    def detect(frame, hints=(), trace=None):     # trace: a dict that gets the mask after each step (stack.run), for gallery.py
        return d(frame, hints) if trace is None else d(frame, hints, trace=trace)
    if (sp.get("x_mask") or {}).get("kind") == "sticky":   # R2: a color step that remembers the frame before. A fresh still
        def reset():                                        # scene = the frames in order, every one detected, no memory left
            d0.state.pop("x_mem", None)
            d0.state.pop("s12_mem", None)                   # stage 12 through the still camera (2026-12-10_c1s_strays)
            if sp.get("avg"):
                d.reset()

        def still(frames, hints=()):
            reset()
            out = []
            for f in frames:
                out = d(f, hints)
            reset()
            return out
        detect.still, detect.reset, detect.k = still, reset, max(3, d.k if sp.get("avg") else 0)
    elif sp.get("avg"):
        detect.still, detect.reset, detect.k = d.still, d.reset, d.k
    detect.track = sp.get("track", {})
    detect.uses_hints = bool(sp.get("hints"))
    detect.name = name if isinstance(name, str) else "spec"
    if hasattr(d, "reset") and not hasattr(detect, "reset"):   # a version that keeps frames (R2 favg): reset() = a new still scene
        detect.reset = d.reset                                  # (a sticky version keeps its own reset, which also clears the mask memory)
        detect.averager = d.averager
    return detect


if __name__ == "__main__":
    for n, v in load().items():
        print(f"{n:14s} {v.get('note', '')}")
