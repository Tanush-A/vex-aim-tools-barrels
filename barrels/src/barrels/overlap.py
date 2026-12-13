"""EXPERIMENT L-a (2026-12-12): the detector's own "is a box already there?" test. Off by default.

Every later step of the detector (stage 11, the frame-edge rule, stage 12, the body proposer, the half pass) only ADDS a
box where none is "already there". Until now that test was ``counting.is_on``: at least half of the smaller of the two
boxes lies inside the other. It does not look at color or at depth, so a barrel standing in front of (or behind) a
found barrel of the other color is refused whenever the two boxes overlap enough.

``counting.is_on`` is also the JUDGE's rule for "this box is on this barrel". It is not changed, and nothing in the
eval reads this file. This file is the detector's side only:

- ``already_there(new, old, cam, rule)``: is ``old`` a box of the barrel that ``new`` is a box of? ``rule`` 0 (the
  default) is ``counting.is_on``, exactly.
- ``blocked(new, olds, det_cfg, cam, site)``: what a call site asks: is ``new`` already there among ``olds``? The rule
  comes from ``det_cfg.x_overlap`` (0 = off = today's boxes).

``RECORD``: diagnostics only (the census, ``experiments/2026-12-12_la_overlap/census.py``). When it is a list, every
new box that lies on an earlier box is appended to it with the boxes it lies on; the answer never depends on it.
"""
from __future__ import annotations

from . import counting as ct

RECORD: list | None = None


def already_there(new, old, cam=None, rule: float = 0.0) -> bool:
    """Is ``old`` a box of the same barrel as ``new``? ``rule`` 0: ``counting.is_on`` (half of the smaller box inside
    the other; color and depth not looked at)."""
    return ct.is_on(new, old)


def blocked(new, olds, det_cfg=None, cam=None, site: str = "") -> bool:
    """Is the box ``new`` already there among the boxes ``olds``? Then the calling step does not add it. ``site``
    names the caller for the record."""
    rule = float(getattr(det_cfg, "x_overlap", 0.0) or 0.0)
    if RECORD is None and not rule:
        return any(ct.is_on(new, o) for o in olds)
    on = [o for o in olds if ct.is_on(new, o)]
    hit = [o for o in on if already_there(new, o, cam, rule)]
    if RECORD is not None and on:
        RECORD.append({"site": site, "new": (new.color, tuple(int(v) for v in new.bbox), new.source, sorted(new.flags)),
                       "on": [(o.color, tuple(int(v) for v in o.bbox), o.source, sorted(o.flags), o in hit) for o in on],
                       "blocked": bool(hit)})
    return bool(hit)
