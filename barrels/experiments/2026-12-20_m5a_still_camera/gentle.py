"""M5a (2026-12-20): a gentler still camera. EXPERIMENT ONLY (reached through ``still_gentle`` in a version spec;
nothing that runs by default imports this).

**The still camera today** (R2, 2026-12-09; ``tavg.py`` and the sticky pixels of ``maskx.py``). While the robot stands
still the last three camera frames ("copies") are read as one picture, the middle value per pixel and channel (the
median picture). A pixel is painted when the median picture passes today's color test. On top of that a pixel that was
painted on the frame before stays painted while the median picture's reading is within ``z0`` = 2 noise units of the
limit (the sticky pixels, the "memory").

**What the rules here change**, only once the three copies are there (a single photo, and the first two frames after a
stop, are read exactly as today):

- ``"memory": "touch"``: a pixel that only the memory keeps (the median picture does not paint it) stays only where it
  touches (8 neighbours) a pixel the median picture paints. Today the memory keeps every such pixel, so a clump that one
  old copy painted beside a barrel stays for as long as the scene is still. ``"all"`` = today, ``"none"`` = no memory.
- ``"newest": "touch"``: a pixel the newest copy paints on its own, and the median picture does not, is painted where it
  touches a pixel the median picture paints (and the median picture's reading is within ``z0`` of the limit, as for the
  memory). ``"all"``: every such pixel; ``"thin"``: the thin part of the newest copy's paint (what a 3 x 3 opening
  removes); ``"none"`` = today.
- ``"base": "vote"``: the paint the rest builds on is a vote of the three copies, each read on its own (painted in two
  of three), in place of the median picture's paint. ``"vote1"``: the vote with one pixel of tolerance (two of three
  copies paint the pixel or one of its 8 neighbours, and at least one paints the pixel itself). ``"median"`` = today.

No number is new: 3 x 3 = "touches", ``z0`` is the sticky pixels' own.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import cv2
import numpy as np

from barrels import pipeline as pl
from barrels.io import BLUE, ORANGE, OTHER

HERE = Path(__file__).resolve().parent
K3 = np.ones((3, 3), np.uint8)
RULE_KEYS = {"memory": ("all", "touch", "none"), "newest": ("none", "touch", "all", "thin"), "base": ("median", "vote", "vote1")}


def _maskx():
    if "r2_maskx" not in sys.modules:
        sp = importlib.util.spec_from_file_location("r2_maskx", HERE.parent / "2026-12-09_r2_mask" / "maskx.py")
        sys.modules["r2_maskx"] = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(sys.modules["r2_maskx"])
    return sys.modules["r2_maskx"]


def check_rule(rule: dict) -> dict:
    for k, v in rule.items():
        if k not in RULE_KEYS or v not in RULE_KEYS[k]:
            raise ValueError(f"still_gentle: unknown {k!r}: {v!r} (allowed: {RULE_KEYS})")
    return rule


def near(sel: np.ndarray) -> np.ndarray:
    """The pixels of ``sel`` and their 8 neighbours."""
    return cv2.dilate(sel.astype(np.uint8), K3) > 0


def thin(sel: np.ndarray) -> np.ndarray:
    """The pixels of ``sel`` a 3 x 3 opening removes: structure under 3 px wide in some direction."""
    return sel & ~(cv2.morphologyEx(sel.astype(np.uint8), cv2.MORPH_OPEN, K3) > 0)


def needs(rule: dict) -> str:
    """Which copies a rule reads on their own: "all", "newest" or "none"."""
    if rule.get("base", "median") != "median":
        return "all"
    return "newest" if rule.get("newest", "none") != "none" else "none"


def step(rule: dict, z_pic: dict, z_copies: list | None, prev: dict | None, z0: float, full: bool) -> dict:
    """One frame of a still scene: class -> painted. ``z_pic``: the margins of the picture read (``maskx.margins``;
    z >= 0 is today's test). ``z_copies``: the margins of the copies read on their own, oldest first (an entry the rule
    does not need may be None). ``prev``: this function's answer on the frame before, or None. ``full``: the three
    copies are there. Not ``full``, or an empty rule: exactly the sticky pixels of ``maskx.segment``."""
    out = {}
    for c in pl.CLASSES:
        base = z_pic[c] >= 0
        lim = z_pic[c] >= -z0
        if not (full and rule):
            out[c] = (base | (prev[c] & lim)) if prev is not None else base
            continue
        kind = rule.get("base", "median")
        if kind != "median":
            own = [zc[c] >= 0 for zc in z_copies]
            if kind == "vote":
                base = sum(o.astype(np.uint8) for o in own) >= 2
            else:
                base = (sum(near(o).astype(np.uint8) for o in own) >= 2) & np.logical_or.reduce(own)
        conf = near(base)                                   # touches paint the three copies confirm
        keep = np.zeros_like(base)
        mem = rule.get("memory", "all")
        if prev is not None and mem != "none":
            keep |= (prev[c] & conf) if mem == "touch" else prev[c]
        nw = rule.get("newest", "none")
        if nw != "none":
            new = z_copies[-1][c] >= 0
            keep |= new if nw == "all" else (new & conf) if nw == "touch" else thin(new)
        out[c] = base | (keep & lim)
    return out


def compose(cand: dict, frame: pl.Frame) -> np.ndarray:
    """class -> painted, to the class mask, as ``maskx.segment`` (and ``pipeline.segment``): redder than blue = orange."""
    cand = {c: v.copy() for c, v in cand.items()}
    both = cand[ORANGE] & cand[BLUE]
    if both.any():
        ow = frame.rgb[..., 0] > frame.rgb[..., 2]
        cand[ORANGE] &= ~both | ow
        cand[BLUE] &= ~both | ~ow
    mask = np.full(frame.shape, OTHER, np.uint8)
    mask[cand[ORANGE]] = ORANGE
    mask[cand[BLUE]] = BLUE
    return mask


def segment(frame: pl.Frame, model: pl.Model, xm: dict, memory: dict, rule: dict, copies: list | None = None, k: int = 3,
            zcache: list | None = None) -> np.ndarray:
    """The class mask of the newest frame of a still scene. ``frame``: the picture the still camera made of the last
    frames (``tavg.Still``); ``copies``: those frames themselves, oldest first, in the form the color step reads them
    (an entry the rule does not need may be None), or None; ``xm``: the version's sticky ``x_mask``; ``memory``: as
    ``maskx.segment``. With fewer than ``k`` copies this is ``maskx.segment`` exactly. ``zcache``: one dict per copy
    (model id -> its margins), so a copy is read once while it stays among the last ``k``; it changes no answer."""
    mx = _maskx()
    assert xm and xm.get("kind") == "sticky", "still_gentle needs the sticky x_mask"
    sigma, z0 = float(xm.get("sigma", mx.SIGMA)), float(xm["z0"])
    z = mx.margins(frame, model, sigma)
    full = copies is not None and len(copies) >= k

    def own(i: int):
        if copies[i] is None:
            return None
        if zcache is None:
            return mx.margins(copies[i], model, sigma)
        if id(model) not in zcache[i]:
            zcache[i][id(model)] = mx.margins(copies[i], model, sigma)
        return zcache[i][id(model)]
    zc = [own(i) for i in range(len(copies))] if (full and rule) else None
    prev = memory.get(id(model))
    if prev is not None and prev[ORANGE].shape != z[ORANGE].shape:
        prev = None
    cand = step(rule, z, zc, prev, z0, full)
    memory[id(model)] = {c: cand[c].copy() for c in pl.CLASSES}
    return compose(cand, frame)


def hook(spec: dict, state: dict, correct=None):
    """What ``arms.make`` calls for a spec with ``"still_gentle"``: the color step ``segfn(frame, model) -> mask``.
    ``state["still_buf"]`` is the still camera's own buffer of camera frames (BGR arrays, oldest first; put there by
    ``versions.make``). ``correct``: the version's picture correction (BGR -> BGR) when its color step reads the corrected
    picture, else None: the copies are read in the same form as the picture.

    What is kept between frames (``state["still_copies"]``): per camera frame still in the buffer, the frame itself (so
    its identity cannot be taken by a later frame), its ``pipeline.Frame`` in the form the color step reads, and its
    margins per color model. A frame that left the buffer is forgotten at the next call."""
    rule = check_rule(dict(spec["still_gentle"]))
    xm = spec.get("x_mask") or {}
    avg = spec.get("avg") or {}
    assert xm.get("kind") == "sticky" and avg.get("how", "median") == "median" and not spec.get("blur"), \
        "still_gentle is defined for the still camera: avg (median) + the sticky x_mask, no blur"
    k = int(avg.get("k", 3))
    want = needs(rule)

    def copies() -> tuple:
        buf = state.get("still_buf")
        memo = state.setdefault("still_copies", {})
        live = list(buf) if buf is not None else []
        for key in [key for key, e in memo.items() if not any(e["raw"] is a for a in live)]:
            del memo[key]
        if len(live) < k:
            return None, None
        frames, zs = [], []
        for i, a in enumerate(live):
            if want == "none" or (want == "newest" and i < len(live) - 1):
                frames.append(None)
                zs.append({})
                continue
            if id(a) not in memo:
                memo[id(a)] = {"raw": a, "frame": pl.Frame.from_image(np.ascontiguousarray(correct(a) if correct is not None else a)), "z": {}}
            frames.append(memo[id(a)]["frame"])
            zs.append(memo[id(a)]["z"])
        return frames, zs

    def segfn(fr, mdl):
        frames, zs = copies()
        return segment(fr, mdl, xm, state.setdefault("x_mem", {}), rule, frames, k, zs)
    return segfn
