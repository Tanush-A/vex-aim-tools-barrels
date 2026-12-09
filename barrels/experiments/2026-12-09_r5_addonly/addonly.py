"""R5 (2026-12-09): image correction, ADD-ONLY. EXPERIMENT ONLY: nothing that runs by default imports this file.

A version with ``"addonly"`` in its spec (``experiments/versions/specs``) is run like this, for one frame:

1. **The base pass.** The spec without ``"addonly"`` (for example ``R1``) runs on the picture as it is. Every box it
   draws is KEPT exactly as it is: never moved, never removed, never recolored.
2. **Each add pass**, in the order written. A pass is the base spec with some keys replaced (``"set"``), for example
   ``{"stack": ["K", true, true]}``: the same detector, but the color step reads the corrected picture. The pass
   runs on its own, as if the base pass had not happened. Of its boxes only those that are ON NO BOX SO FAR are added
   (``counting.is_on``: half of the smaller box inside the other; color is not looked at; the same rule stage 11 and
   stage 12 use to add). An added box has ``source = "add:<tag>:<its source in the pass>"``.
3. A pass may carry ``"when"``: numbers read off the ORIGINAL picture alone (``light``) that say whether the pass
   runs at all on this frame: ``gain_min`` / ``gain_max`` (the exposure gain the correction would apply: 1 = the
   picture is bright enough, 4 = the cap) and ``cast_min`` / ``cast_max`` (the size of the color cast the half gray
   world would remove: 1 = none). Every bound given must hold.
4. A pass may carry ``"picture"``: the whole pass then runs on another picture made from the frame (``PICTURES``):
   ``second_shot`` (THE CONTROL: the same picture with camera-like noise, no correction), ``exposure`` or
   ``halfgray`` (one half of the correction alone), ``corr`` (the whole correction, the same as mode W).

    {"stack": [null, true, true], "det": {...},
     "addonly": {"passes": [{"tag": "corr", "set": {"stack": ["K", true, true]}, "when": {"gain_min": 1.5}}]}}

The hook: ``arms.make`` (experiments/2026-12-04_color) asks ``hook(spec, make)`` first; it answers only for a spec
with ``"addonly"`` (or, for long runs, when the disk memo is on, see below).

**The disk memo** (speed of the experiment only; OFF unless the environment variable ``R5_MEMO`` names a folder). A
version's boxes on a frame are a pure function of (spec, picture). With the memo on, each (spec, picture) is computed
once and its boxes stored under ``$R5_MEMO``; the clean judge, the six noise seeds, the gate, the flicker runs and
every add-only combination of the same passes then read them. ``tests/test_r5_addonly.py`` checks that the memo
changes no box. Timing (``timing.py``) runs with the memo off.
"""
from __future__ import annotations

import hashlib
import json
import os
import pickle
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-02_imgcorr"))
import corr  # noqa: E402

from barrels import counting as ct  # noqa: E402

MEMO_VERSION = "1"          # raise when code that a memoized version runs is changed
WHEN_KEYS = ("gain", "p99", "cast", "warm")


# ---------------------------------------------------------------- the light of a picture (numbers from the picture only)

def light(bgr: np.ndarray) -> dict:
    """What the correction ``corr.exposure_then_half_gray`` would do to this picture, as numbers (nothing is changed):

    - ``gain``: the exposure gain, 200 / (the 99th percentile of the brightest channel below row 50), held in [1, 4].
      1 = the bright end already reaches 200; above 1 = the picture is dark by that factor; 4 = the cap.
    - ``p99``: that 99th percentile itself (0 to 255).
    - ``cast``: after the exposure gain, the largest of the three half-gray-world channel gains over the smallest.
      1 = the picture's mean color is gray; 1.2 = one channel is lifted 20 % against another.
    - ``warm``: the same as a signed number, log(mean red / mean blue) of the readable pixels: above 0 = warm light.
    """
    bgr = np.asarray(bgr)
    v = bgr[corr.GATE_ROW:].max(-1)
    p99 = max(float(np.percentile(v, corr.EXP_PCT)), 1.0)
    gain = float(np.clip(corr.EXP_TARGET / p99, 1.0, corr.EXP_MAX))
    e = corr.exposure_gain(bgr)
    keep = corr._readable(e)
    cast, warm = 1.0, 0.0
    if keep.sum() >= corr.MIN_PX:
        L = np.maximum(e[keep][:, ::-1].astype(np.float64).mean(0), 1.0)          # R, G, B
        g = np.clip((L.mean() / L) ** 0.5, corr.GAIN_LO, corr.GAIN_HI)
        cast = float(g.max() / g.min())
        warm = float(np.log(L[0] / L[2]))
    return {"gain": gain, "p99": p99, "cast": cast, "warm": warm}


def passes_when(when: dict | None, bgr) -> bool:
    """Does this picture's light satisfy every bound of ``when`` (``<name>_min`` / ``<name>_max``)? No ``when`` = yes."""
    if not when:
        return True
    m = light(bgr)
    for k, v in when.items():
        name, _, side = k.rpartition("_")
        if name not in WHEN_KEYS or side not in ("min", "max"):
            raise ValueError(f"unknown 'when' key {k!r}: use <name>_min or <name>_max with a name of {WHEN_KEYS}")
        if (side == "min" and m[name] < v) or (side == "max" and m[name] > v):
            return False
    return True


# ---------------------------------------------------------------- the add-only merge

def merge(kept: list, more: list, tag: str = "add") -> list:
    """``kept`` (unchanged, the same objects) plus the boxes of ``more`` that are on none of them, left to right."""
    new = [replace(b, source=f"add:{tag}:{b.source}") for b in more if not any(ct.is_on(b, k) for k in kept)]
    return sorted(list(kept) + new, key=lambda b: b.bbox[0])


def split(spec: dict) -> tuple[dict, list[dict]]:
    """(the base spec, the add passes: each ``{"tag", "spec", "when"}``, plus ``"picture"`` when the pass has one)."""
    base = {k: v for k, v in spec.items() if k != "addonly"}
    out = []
    for i, p in enumerate(spec["addonly"]["passes"]):
        d = {"tag": p.get("tag", f"p{i + 1}"), "spec": {**base, **p.get("set", {})}, "when": p.get("when")}
        if p.get("picture"):
            if p["picture"] not in PICTURES:
                raise ValueError(f"unknown picture {p['picture']!r}: one of {sorted(PICTURES)}")
            d["picture"] = p["picture"]
        out.append(d)
    return base, out


# ---------------------------------------------------------------- a pass on another picture (controls and ablations)

NOISE_GAIN, NOISE_SIGMA, NOISE_SEED = 0.03, 2.0, 7001      # as the judge's photo noise (2026-12-01): gain 0.97-1.03, sigma 2


def second_shot(bgr: np.ndarray) -> np.ndarray:
    """THE CONTROL: the same picture "shot again": one gain from 0.97 to 1.03 and Gaussian noise of sigma 2 per
    channel, the generator seeded by the picture itself (the same picture always gives the same second shot). No
    correction of anything. An add pass on this picture shows what a second look adds by itself."""
    bgr = np.ascontiguousarray(bgr)
    rng = np.random.default_rng([NOISE_SEED, int(hashlib.sha1(bgr).hexdigest()[:12], 16)])
    x = bgr.astype(np.float32) * rng.uniform(1 - NOISE_GAIN, 1 + NOISE_GAIN) + rng.normal(0, NOISE_SIGMA, bgr.shape)
    return np.clip(np.rint(x), 0, 255).astype(np.uint8)


PICTURES = {
    "second_shot": second_shot,                              # the control: no correction, a second look
    "corr": corr.exposure_then_half_gray,                    # the whole correction on the whole pass (= mode W)
    "exposure": corr.exposure_gain,                          # its first half only: the exposure gain
    "halfgray": lambda b: corr.gray_world(b, 0.5),           # its second half only: half of a gray-world white balance
}


def on_picture(name: str, fn):
    """``fn`` run on the picture ``PICTURES[name]`` makes of the frame (a new picture; the frame is not written to)."""
    from barrels import pipeline as pl
    alter = PICTURES[name]

    def detect(frame, hints=()):
        return fn(pl.Frame.from_image(alter(np.asarray(frame.bgr))), hints)
    return detect


# ---------------------------------------------------------------- photo-only work shared between the passes (speed, same boxes)

import contextlib  # noqa: E402


@contextlib.contextmanager
def shared_photo_work():
    """Inside this block, stage 11's work that reads ONLY the photo is computed once per picture and handed to every
    caller: ``contrast.respond`` (today called twice in every pass that has the frame-edge rule, so four times in an
    add-only frame of mode K, always on the same original picture) and ``gaps.edge_response``. Nothing else is
    touched, so no box can change (checked in tests/test_r5_addonly.py and by ``timing.py --same``). Asked for with
    ``"addonly": {"share": true, ...}``; a note for the later speed task, not an optimisation of the detector."""
    from barrels import contrast as cn
    gaps = sys.modules.get("gaps")
    keep: dict = {}

    def key(tag, first, rest, kw):
        return (tag, id(first)) + tuple(rest) + tuple(sorted(kw.items()))

    orig_respond = cn.respond
    orig_edge = gaps.edge_response if gaps is not None else None

    def respond(rgb, *a, **k):
        kk = key("respond", rgb, a, k)
        if kk not in keep:
            keep[kk] = (rgb, orig_respond(rgb, *a, **k))          # the picture is held too, so its id stays its own
        return keep[kk][1]

    def edge_response(resp, *a, **k):
        kk = key("edge", resp, a, k)
        if kk not in keep:
            keep[kk] = (resp, orig_edge(resp, *a, **k))
        return keep[kk][1]

    cn.respond = respond
    if gaps is not None:
        gaps.edge_response = edge_response
    try:
        yield
    finally:
        cn.respond = orig_respond
        if gaps is not None:
            gaps.edge_response = orig_edge


# ---------------------------------------------------------------- the disk memo (off unless R5_MEMO is set)

def _memo_dir() -> Path | None:
    d = os.environ.get("R5_MEMO")
    return Path(d) if d else None


def _public(spec: dict) -> dict:
    return {k: v for k, v in spec.items() if not k.startswith("_")}


def spec_key(spec: dict) -> str:
    return hashlib.sha1((json.dumps(_public(spec), sort_keys=True) + "|" + MEMO_VERSION).encode()).hexdigest()[:16]


def memo(spec: dict, fn):
    """``fn(frame, hints)`` with its boxes kept on disk per picture (only without hints; only when R5_MEMO is set)."""
    root = _memo_dir()
    if root is None:
        return fn
    d = root / spec_key(spec)
    d.mkdir(parents=True, exist_ok=True)
    note = d / "spec.json"
    if not note.exists():
        note.write_text(json.dumps(_public(spec), sort_keys=True))

    uses_hints = bool(spec.get("hints"))              # arms.make drops hints for a spec without "hints": same boxes

    def detect(frame, hints=()):
        if hints and uses_hints:
            return fn(frame, hints)
        p = d / (hashlib.sha1(np.ascontiguousarray(frame.bgr)).hexdigest() + ".pkl")
        try:
            return pickle.loads(p.read_bytes())
        except (FileNotFoundError, EOFError, pickle.UnpicklingError):
            pass
        out = list(fn(frame, hints))
        tmp = p.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_bytes(pickle.dumps(out))
        os.replace(tmp, p)
        return out
    return detect


# ---------------------------------------------------------------- the hook of arms.make

def hook(spec: dict, make):
    """None for a spec this file has nothing to do with. ``make``: ``arms.make``."""
    if spec.get("_plain"):
        return None
    if "addonly" not in spec:
        if _memo_dir() is None:
            return None
        return memo(spec, make({**spec, "_plain": True}))
    base_spec, passes = split(spec)
    for p in passes:
        if p["spec"].get("hints") and not base_spec.get("hints"):
            raise ValueError("an add pass may not use hints the base does not use")

    def plain(sp):
        return memo(sp, make({**sp, "_plain": True}))
    base = plain(base_spec)
    runs = [(p, on_picture(p["picture"], plain(p["spec"])) if p.get("picture") else plain(p["spec"])) for p in passes]

    def detect(frame, hints=()):
        out = list(base(frame, hints))
        for p, d in runs:
            if not passes_when(p["when"], frame.bgr):
                continue
            out = merge(out, d(frame, hints), p["tag"])
        return out
    if not spec["addonly"].get("share"):
        return detect

    def detect_shared(frame, hints=()):
        with shared_photo_work():
            return detect(frame, hints)
    return detect_shared
