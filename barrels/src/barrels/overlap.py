"""EXPERIMENT L-a (2026-12-12): the detector's own "is a box already there?" test. Off by default.

Every later step of the detector (stage 11, the frame-edge rule, stage 12, the body proposer, the half pass) only ADDS a
box where none is "already there". Until now that test was ``counting.is_on``: at least half of the smaller of the two
boxes lies inside the other. It does not look at color or at depth, so a barrel standing in front of (or behind) a
found barrel of the other color is refused whenever the two boxes overlap enough.

``counting.is_on`` is also the JUDGE's rule for "this box is on this barrel". It is not changed, and nothing in the
eval reads this file. This file is the detector's side only. With ``DetConfig.x_overlap`` at 0 (the default) every
function here answers exactly as before. With it above 0 (plan: experiments/2026-12-12_la_overlap/PREREG.md):

1. ``already_there(new, old)``, the add test. As ``counting.is_on``, EXCEPT that an earlier box does not block a new
   one when the two are two barrels (``two_barrels``): they have different colors, they are staggered (the box with
   the higher bottom edge also has the higher top edge: a barrel farther away is higher in the picture at both ends),
   and their barrels stand at least one barrel width (25.5 mm) apart on the table, each placed by its box's
   bottom-middle point.
2. ``found_already(candidate, found)``, stage 11's test. A candidate whose stripe point lies inside an earlier box is
   left alone, as before, EXCEPT when that box has the other color and the candidate's predicted box stands in front
   of it (``in_front``: its top edge and its bottom edge are both lower in the picture). A stripe seen inside the box
   of a barrel standing behind it is not that barrel's stripe.

No fitted number: ``counting.ON_SHARE`` (through ``is_on``) and the barrel's measured width. A same-color box always
blocks. Nothing here moves or removes a box.

``blocked(new, olds, det_cfg, cam, site)`` is what a call site asks. ``RECORD``: diagnostics only (the census,
``experiments/2026-12-12_la_overlap/census.py``). When it is a list, every new box that lies on an earlier box is
appended to it with the boxes it lies on; the answer never depends on it.
"""
from __future__ import annotations

import math

from . import counting as ct
from . import geometry as geo

RECORD: list | None = None


def _cam(cam):
    return cam if cam is not None else geo.AIM_4A8B6118_BOXFIT


def apart_mm(a: tuple, b: tuple, cam=None) -> float:
    """How far apart the barrels of two boxes (x0, y0, x1, y1) stand on the table, in mm: each barrel's axis from its
    box's bottom-middle point (``geometry.barrel_axis_xy``). 0 when a bottom edge is at or above the horizon: such a
    box has no place on the table, so nothing can be said."""
    cam = _cam(cam)
    ax, ay = cam.barrel_axis_xy((a[0] + a[2]) / 2, float(a[3]))
    bx, by = cam.barrel_axis_xy((b[0] + b[2]) / 2, float(b[3]))
    if any(math.isinf(v) or math.isnan(v) for v in (ax, ay, bx, by)):
        return 0.0
    return math.hypot(ax - bx, ay - by)


def staggered(a: tuple, b: tuple) -> bool:
    """The box with the higher bottom edge also has the higher top edge (level edges are not staggered)."""
    return (a[3] - b[3]) * (a[1] - b[1]) > 0


def in_front(box: tuple, old: tuple) -> bool:
    """``box`` stands in front of ``old``: its top edge and its bottom edge are both lower in the picture."""
    return box[1] > old[1] and box[3] > old[3]


def two_barrels(new, old, cam=None) -> bool:
    """Two boxes that cannot be one barrel: different colors, staggered, at least one barrel width apart on the table."""
    return (new.color != old.color and staggered(new.bbox, old.bbox)
            and apart_mm(new.bbox, old.bbox, cam) >= geo.BARREL_BULGE_DIAMETER_MM)


def already_there(new, old, cam=None, rule: float = 0.0) -> bool:
    """Is ``old`` a box of the barrel that ``new`` is a box of? ``rule`` 0: ``counting.is_on`` (half of the smaller box
    inside the other; color and depth not looked at). ``rule`` above 0: the same, unless the two are ``two_barrels``."""
    if not ct.is_on(new, old):
        return False
    return not (rule and two_barrels(new, old, cam))


def blocked(new, olds, det_cfg=None, cam=None, site: str = "") -> bool:
    """Is the box ``new`` already there among the boxes ``olds``? Then the calling step does not add it. The rule is
    ``det_cfg.x_overlap`` (None or 0 = ``counting.is_on``). ``site`` names the caller for the record."""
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


def found_already(c, found, cam=None) -> bool:
    """Stage 11 with the rule on: is candidate ``c`` (``color``, stripe point ``x``, ``row``, predicted ``box``) a
    barrel already found? Yes when its stripe point lies inside a box of ``found`` that has its color, or that has the
    other color and does not stand behind the candidate's predicted box."""
    for o in found:
        x0, y0, x1, y1 = o.bbox
        if x0 <= c.x < x1 and y0 <= c.row < y1 and (o.color == c.color or not in_front(c.box, o.bbox)):
            return True
    return False
