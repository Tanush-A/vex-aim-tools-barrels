"""Use 1 of L-g (PREREG.md): the wider color windows only when the table read from the bottom rows says the frame is
safe. EXPERIMENT ONLY: loaded by ``experiments/2026-12-04_color/arms.py`` for a spec whose ``"sized"`` has a
``"table"`` rule, and by nothing else.

Per frame, inside the color step (so before any box of the version exists):

1. the fixed colors' mask, and stages 1 to 10 on it: the boxes the detector already has at this point (found barrels,
   and the close-ups of stage 4);
2. ``tablerow.read`` on the picture the color step reads, with those boxes masked out;
3. the rule: the frame is SAFE when the reader says ok and every limit of the rule holds. Then the version's own color
   step runs (the wide windows in barrel-sized patches). Otherwise the fixed colors' mask is the color step's answer.

The rule is a dict: ``{"max": {measure: limit, ...}, "min": {measure: limit, ...}, "not_ok": false}``. Measures, all read
off the ``TableRead``: ``in_wide`` (the share of the read table pixels the wide windows paint), ``S`` and ``V`` (the
table's median saturation and brightness), ``hue_gap`` (the distance of its hue to the nearer wide window), ``uneven``.
``not_ok``: what to answer when the reader has too little clean table (default false: no reading, no wide windows).
"""
from __future__ import annotations

from barrels import detector as det, tablerow as tr
from barrels.io import OTHER

WIDE_HUE = ((3.0, 20.0), (95.0, 119.0))


def _circ(a: float, b: float) -> float:
    d = abs(a - b) % 180.0
    return min(d, 180.0 - d)


def hue_gap(h: float) -> float:
    return min(0.0 if lo <= h <= hi else min(_circ(h, lo), _circ(h, hi)) for lo, hi in WIDE_HUE)


def measures(r: tr.TableRead, wide_mask, names) -> dict:
    out = {}
    for n in names:
        if n == "in_wide":
            out[n] = float((wide_mask()[r.mask] != OTHER).mean())
        elif n == "S":
            out[n] = r.hsv[1]
        elif n == "V":
            out[n] = r.hsv[2]
        elif n == "hue_gap":
            out[n] = hue_gap(r.hsv[0])
        elif n == "uneven":
            out[n] = r.uneven
        else:
            raise ValueError(f"unknown table measure {n!r}")
    return out


def safe(r: tr.TableRead, wide_mask, rule: dict) -> tuple[bool, dict]:
    """(is the frame safe for the wide windows, the measures the rule read). ``wide_mask``: a function that gives the
    wide windows' class mask of the picture (asked for only when the rule reads ``in_wide``)."""
    if not r.ok:
        return bool(rule.get("not_ok", False)), {"ok": False}
    mx, mn = rule.get("max", {}), rule.get("min", {})
    v = measures(r, wide_mask, list(dict.fromkeys(list(mx) + list(mn))))
    good = all(v[k] <= lim for k, lim in mx.items()) and all(v[k] >= lim for k, lim in mn.items())
    return good, {"ok": True, **v}


def gate(seg_wide, core_fn, wide_fn, rule: dict, cam, dcfg, cfg: tr.TableRowConfig = tr.TableRowConfig()):
    """A color step ``seg(frame) -> class mask``: ``seg_wide(frame)`` (the version's own, with the wide windows) when
    the table says the frame is safe, else ``core_fn(frame)`` (the fixed colors). ``wide_fn(frame)``: the wide windows'
    per-pixel class mask. ``seg.last`` holds the last frame's reading and answer (for measuring; nothing reads it)."""
    def seg(fr):
        core = core_fn(fr)
        boxes = det.detect(core, dcfg, cam)
        r = tr.read(fr.rgb, boxes, cam, cfg)
        ok, info = safe(r, lambda: wide_fn(fr), rule)
        seg.last = {"safe": ok, **info}
        return seg_wide(fr) if ok else core
    seg.last = {}
    return seg
