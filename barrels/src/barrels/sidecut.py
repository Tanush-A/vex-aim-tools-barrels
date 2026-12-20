"""EXPERIMENT M4 (2026-12-20), off by default: a barrel hidden at ONE SIDE by a thing that is not a barrel.

Stage 3 gives a partly seen stripe a box only when something says which side is hidden: the frame edge, a nearer found
barrel, body and stripe ending apart, or the barrel's rounded outline. A box, a book or a charger standing in front of
a barrel is "other" in the class mask, like bare table, so it is never a reason; the barrel then gets no box
(``barrel/side_unexplained``, or ``barrel/outline_unknown`` for a thin slice).

This is the rule of experiment 2026-11-27_occl_photo (branch ``wip/exp-occl-photo``, arm ``cut``; with
``DetConfig.x_side_slack`` 0.1 its arm ``slack``), carried over with every number as it was fixed then. Nothing was fit
again. It reads the PHOTO, which the detector does not have, so the caller hands it over for the time one frame is
read:

    with sidecut.photo(frame.rgb):
        boxes = ...            # any number of ``detector.detect`` calls on masks of this frame

and the detector asks ``place`` only when ``DetConfig.x_side_photo`` is above 0, and only for a partly seen stripe that
no reason and no outline places. With no photo handed over, or the field at 0, nothing here runs and the detector is
today's, box for box.

**The idea.** A thing in front of a barrel has a straight, near-upright edge in the photo, and that edge runs on past
the barrel: above its top (the thing is taller) or below its bottom (it stands nearer, so its foot is lower in the
picture). A barrel's own side stops at its lid and its base. So the photo can say which end of the seen part is cut.
Exactly one end cut: the box is one barrel wide from the other end.

``RECORD``: diagnostics only. When it is a list, every stripe ``place`` is asked about is appended with what the two
ends measured; the answer never depends on it.
"""
from __future__ import annotations

import contextlib

import cv2
import numpy as np

from . import detector as det
from .io import BLUE, ORANGE

PHOTO_BAND = (0.1, 0.5)      # the band above a barrel is the rows 0.1 H to 0.5 H above its top; the band below, as far below its bottom
PHOTO_REACH = 0.3            # in a band row the edge is looked for within this x W of the seen end, inward and outward
PHOTO_STEP = 60.0            # a row carries an edge when its strongest step is at least this (|I(x + 2) - I(x - 2)|, R + G + B, 0..255 each)
PHOTO_TOL_PX = 1.5           # a row lies on the line when its edge is within this many px of it
PHOTO_LEAN = 0.5             # an occluder's edge is near upright: at most this many px sideways per row
PHOTO_TOUCH = (3.0, 0.15)    # the line meets the seen part: the median gap between the line and the barrel's outermost pixel at most max(3 px, 0.15 W)
PHOTO_CROSS_PX = 2           # barrel color counts as beyond the line when more than this many px beyond it
PHOTO_FRAC = 0.6             # a band carries the cut line when at least this share of its rows lie on it
PHOTO_CROSS = 0.1            # ... and barrel color lies beyond the line in at most this share of the barrel's rows

RECORD: list | None = None
_STATE: dict = {"photo": None, "steps": None}


@contextlib.contextmanager
def photo(rgb: np.ndarray | None):
    """Hand the photo of the frame being read to the rule (H x W x 3; it is not changed). None: no photo."""
    old = dict(_STATE)
    _STATE["photo"], _STATE["steps"] = rgb, None
    try:
        yield
    finally:
        _STATE.update(old)


def photo_steps(rgb: np.ndarray) -> np.ndarray:
    """The horizontal step at every pixel of the photo: |I(x + 2) - I(x - 2)| summed over the three channels, on the
    photo smoothed 3 x 3 (float32, H x W; 0 in the two columns at each side of the frame). The photo is not changed."""
    img = cv2.GaussianBlur(np.asarray(rgb, np.float32), (3, 3), 0)
    g = np.zeros(img.shape[:2], np.float32)
    g[:, 2:-2] = np.abs(img[:, 4:] - img[:, :-4]).sum(axis=2)
    return g


def _line_fit(y: np.ndarray, x: np.ndarray, tol: float) -> tuple[float, float, np.ndarray]:
    """The straight line x = a + b y through the points, fitted again (three times) on the points within tol px of it:
    (a, b, which points lie on it)."""
    keep = np.ones(len(y), bool)
    a, b = float(np.median(x)), 0.0
    for _ in range(3):
        if keep.sum() >= 3 and np.ptp(y[keep]) > 0:
            b, a = (float(v) for v in np.polyfit(y[keep], x[keep], 1))
        elif keep.any():
            a, b = float(np.median(x[keep])), 0.0
        keep = np.abs(x - (a + b * y)) <= tol
    return a, b, keep


def cut_line_in_band(steps: np.ndarray, mask: np.ndarray, side: str, x_end: int, top: int, bottom: int, W: float, H: float,
                     row: float, band: str, slack: float = 0.0) -> dict:
    """The cut line in one band of rows, beside one end of the seen part of a barrel: ``side`` "L" / "R", ``x_end`` =
    the seen end (the first seen column on the left, one past the last on the right), ``top``, ``bottom`` = the
    barrel's rows, ``row`` = its stripe's middle row, ``band`` "up" (above its top) or "down" (below its bottom).

    In every row of the band, the strongest step (``steps``) within PHOTO_REACH x W of the seen end; the rows whose step
    is at least PHOTO_STEP get a straight line fitted (``_line_fit``). Returns ``frac`` = the share of the band's rows that
    lie on the line; ``lean`` (px per row); ``cross`` = the share of the barrel's rows (from this band's side to the
    stripe's middle row: the line is carried no further than half the barrel) in which barrel color lies more than
    PHOTO_CROSS_PX beyond the line (within 0.3 W of it); ``touch`` = the median gap between the line and the barrel's
    outermost pixel, inward (None: no barrel pixel near the line)."""
    h, w = steps.shape
    o = -1 if side == "L" else 1                                         # outward
    r = int(round(PHOTO_REACH * W))
    c0, c1 = max(2, x_end - r), min(w - 2, x_end + r + 1)
    g0, b0 = max(1, int(round(PHOTO_BAND[0] * H))), max(4, int(round(PHOTO_BAND[1] * H)))
    rows = np.arange(max(0, top - b0), max(0, top - g0)) if band == "up" else np.arange(min(h, bottom + g0), min(h, bottom + b0))
    out = {"frac": 0.0, "lean": None, "cross": None, "touch": None, "n": int(rows.size)}
    if rows.size < 4 or c1 - c0 < 3:
        return out
    win = steps[rows, c0:c1]
    j = win.argmax(axis=1)
    ok = win[np.arange(rows.size), j] >= PHOTO_STEP
    if ok.sum() < 3:
        return out
    a, b, on = _line_fit((rows[ok] - row).astype(float), (c0 + j[ok]).astype(float), PHOTO_TOL_PX)
    out["frac"], out["lean"] = float(on.sum() / rows.size), b
    crossed, counted, gaps = 0, 0, []
    near = range(max(0, top), min(h, int(row) + 1)) if band == "up" else range(max(0, int(row)), min(h, bottom))
    for yy in near:                                                  # the barrel's rows from this band's side to its stripe:
        xl = a + b * (yy - row)                                      # the line is carried no further than half the barrel
        margin = PHOTO_CROSS_PX + slack * abs(yy - (top if band == "up" else bottom))   # (slack: the line's lean is not exact)
        if o > 0:
            beyond = mask[yy, max(0, int(np.ceil(xl + margin))):max(0, min(w, int(xl + 0.3 * W) + 1))]
            i0 = max(0, int(xl - 0.5 * W))
            inner = np.isin(mask[yy, i0:max(0, min(w, int(np.ceil(xl + PHOTO_CROSS_PX))))], (ORANGE, BLUE))
            if inner.any():
                gaps.append(xl - (i0 + np.flatnonzero(inner)[-1] + 1))
        else:
            beyond = mask[yy, max(0, int(np.ceil(xl - 0.3 * W))):max(0, min(w, int(np.floor(xl - margin))))]
            i0 = max(0, int(np.floor(xl - PHOTO_CROSS_PX)))
            inner = np.isin(mask[yy, i0:max(0, min(w, int(xl + 0.5 * W) + 1))], (ORANGE, BLUE))
            if inner.any():
                gaps.append((i0 + np.flatnonzero(inner)[0]) - xl)
        counted += 1
        crossed += bool(np.isin(beyond, (ORANGE, BLUE)).any())
    out["cross"] = crossed / max(1, counted)
    out["touch"] = float(np.median(gaps)) if gaps else None
    return out


def is_cut(m: dict, W: float) -> bool:
    """Does one band's measurement (``cut_line_in_band``) say "this end is cut by a thing in front"?"""
    return bool(m["frac"] >= PHOTO_FRAC and m["lean"] is not None and abs(m["lean"]) <= PHOTO_LEAN
                and m["cross"] is not None and m["cross"] <= PHOTO_CROSS
                and m["touch"] is not None and abs(m["touch"]) <= max(PHOTO_TOUCH[0], PHOTO_TOUCH[1] * W))


def cut_by_photo(steps: np.ndarray, mask: np.ndarray, s, cam, cfg, top: int, bottom: int, sx0: int, sx1: int,
                 keep: dict | None = None) -> tuple[bool, bool] | None:
    """Is the left end, and is the right end, of the seen part (columns sx0..sx1, rows top..bottom) cut by a thing
    standing in front: (left, right)? None when the stripe's row gives no barrel.

    A side is cut when, in the band above OR the band below (``cut_line_in_band``), the line
      - runs through at least PHOTO_FRAC of the band's rows, leaning at most PHOTO_LEAN px per row,
      - has barrel color beyond it in at most PHOTO_CROSS of the barrel's rows (a thing in front hides everything past
        its edge; an edge BEHIND the barrel is crossed by the barrel's bulge), and
      - meets the seen part: the barrel's outermost pixel is at most max(PHOTO_TOUCH) inside it.
    ``keep``: a dict that gets the four measurements (diagnostics)."""
    at = det._at(s, cam)
    if at is None:
        return None
    W, H, row = at.W, at.H, float(s.center_row)

    def cut(side: str, x_end: int) -> bool:
        yes = False
        for band in ("up", "down"):
            m = cut_line_in_band(steps, mask, side, x_end, top, bottom, W, H, row, band, float(cfg.x_side_slack))
            if keep is not None:
                keep[f"{side} {band}"] = {k: (None if v is None else round(float(v), 3)) for k, v in m.items()}
            yes = yes or is_cut(m, W)
        return yes

    return cut("L", sx0), cut("R", sx1)


def place(s, seen, mask: np.ndarray, cam, W: float, cfg, top: int, bottom: int) -> tuple[int, int] | None:
    """What stage 3 asks (``detector._cut_in_photo``): left and right edge of a box W wide from the end of the seen part
    that is NOT cut, when exactly one end is cut by a thing in front. None: no photo was handed over, or no end or both
    ends are cut."""
    if _STATE["photo"] is None:
        return None
    if _STATE["steps"] is None:
        _STATE["steps"] = photo_steps(_STATE["photo"])
    steps = _STATE["steps"]
    if steps.shape != mask.shape:
        return None
    keep: dict | None = {} if RECORD is not None else None
    cut = cut_by_photo(steps, mask, s, cam, cfg, top, bottom, seen.x0, seen.x1, keep)
    out = None
    if cut is not None and cut[0] != cut[1]:
        Wi = int(round(W))
        out = (seen.x1 - Wi, seen.x1) if cut[0] else (seen.x0, seen.x0 + Wi)
    if RECORD is not None:
        RECORD.append({"stripe": tuple(int(v) for v in s.bbox), "body": int(s.body), "thin": bool(s.thin), "seen": (int(seen.x0), int(seen.x1)),
                       "rows": (int(top), int(bottom)), "W": float(W), "cut": cut, "sides": out, "bands": keep})
    return out
