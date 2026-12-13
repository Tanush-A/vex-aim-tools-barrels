"""The table's color from the bottom rows of the frame, after the close-up check (L-g, 2026-12-12; Tanush's idea).
EXPERIMENT ONLY: nothing that runs by default imports this module, and it changes no detector behaviour.

The robot's camera looks down at the table, so the bottom rows of a frame are table unless a barrel is close. The v1
table prior read those rows blindly and was dropped because a close-up barrel fills them (DECISIONS 2026-10-20,
EXPERIMENTS 2026-10-22). This reader looks at the boxes the detector already has first:

1. **The band**: the bottom ``band_rows`` rows of the picture (96 of 480: the table 33 to 48 mm ahead of the camera).
2. **Every box is masked out with a margin**: grown by ``margin`` x its width at the sides and above, and by ``below``
   x its height below (a shadow, a reflection in a glossy table lie under a barrel).
3. **A close-up is "no table here"**: a box that reaches into the band, or that is wider than ``big`` x one barrel's
   width at its bottom row (a barrel in the hand, a close-up whose bottom was drawn too high), takes its columns
   (grown by ``margin`` x its width) out of the WHOLE band, not only its own rows.
4. A pixel with a channel at or above ``clip`` (glare) is not read; ``exclude`` (optional, a picture-sized array of
   true / false) takes out whatever else the caller knows is not table, e.g. the pixels its color step painted.
5. **ok** only when at least ``min_share`` of the band's pixels is left ("enough clean table").

What it returns (``TableRead``): ``ok``, ``n`` (pixels used), the table's median color in RGB and in HSV (OpenCV
units: hue 0-180 taken around the circle so a red table does not read as cyan, saturation and brightness 0-255), the
spread of each (half the distance from the 16th to the 84th percentile: one sigma for a bell curve), how many boxes
were close-ups, the median color of each of ``cells`` column blocks of the band and ``uneven`` (how far the most
different block is from the whole, in log color ratios), and ``mask`` (the pixels used, for a caller that wants to
count something else on them, e.g. the share of the table inside a color window).

Inputs are the picture and the detector's boxes. Never labels. A pure function: no state, no pixel changed, nothing
learned. What it cannot know: a close-up the detector MISSED is read as table (measured in
``experiments/2026-12-12_lg_table``).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import cv2
import numpy as np

from . import geometry as geo

OFFSET = 8.0                    # as bodytable / contrast: log((R + 8) / (B + 8))


@dataclass(frozen=True)
class TableRowConfig:
    """Every number of the reader. All chosen before anything was measured (PREREG.md of the experiment)."""
    band_rows: int = 96         # the band: the bottom fifth of a 480-row frame
    margin: float = 0.25        # a box is grown by this x its width at the sides and above ...
    below: float = 0.5          # ... and by this x its height below
    big: float = 1.5            # a box wider than this x one barrel's width at its bottom row is a close-up
    clip: int = 250             # a pixel with a channel at or above this is glare: not read
    min_share: float = 0.25     # ok: at least this share of the band's pixels is left
    cells: int = 8              # the band cut into this many column blocks (the spread between parts of the table)
    cell_min: float = 0.25      # a block is read when at least this share of its pixels is left


@dataclass(frozen=True)
class TableRead:
    ok: bool                                    # enough clean table was left
    n: int                                      # pixels used
    share: float                                # n / the band's pixels
    rgb: tuple | None = None                    # median R, G, B of the pixels used
    hsv: tuple | None = None                    # median hue (0-180, around the circle), saturation, brightness (0-255)
    spread_rgb: tuple | None = None             # per channel, half the 16th-84th percentile distance
    spread_hsv: tuple | None = None             # the same for hue (around the circle), saturation, brightness
    closeups: int = 0                           # boxes treated as close-ups ("no table here")
    cells: tuple = ()                           # per column block: its median (R, G, B), or None when too little is left
    uneven: float = 0.0                         # the largest distance of a block from the whole, in (log R/G, log B/G)
    why: str = ""                               # "" when ok, else "little_table"
    mask: np.ndarray | None = field(default=None, repr=False, compare=False)    # H x W bool: the pixels used

    @property
    def chans(self) -> tuple | None:
        """(a, b, q) = (log R/G, log B/G, log R/B) of the median color, offset 8: ``bodytable.chans``' numbers."""
        return None if self.rgb is None else _chans(self.rgb)

    @property
    def q(self) -> float | None:
        """log((R + 8) / (B + 8)) of the median color: stage 11's channel, red against blue."""
        return None if self.rgb is None else _chans(self.rgb)[2]


def _chans(m) -> tuple[float, float, float]:
    r, g, b = (float(v) + OFFSET for v in m)
    return math.log(r / g), math.log(b / g), math.log(r / b)


def _bbox(b) -> tuple[float, float, float, float]:
    """A box is a ``Barrel`` (anything with ``.bbox``) or (x0, y0, x1, y1), half-open."""
    x0, y0, x1, y1 = getattr(b, "bbox", b)
    return float(x0), float(y0), float(x1), float(y1)


def is_closeup(box, shape, cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: TableRowConfig = TableRowConfig()) -> bool:
    """A box that reaches into the band, or that is wider than ``big`` x one barrel's width at its bottom row."""
    x0, y0, x1, y1 = _bbox(box)
    h = shape[0]
    if y1 > h - cfg.band_rows:
        return True
    d = cam.d_axis_from_bottom_row(y1)
    if not math.isfinite(d) or d <= 0:              # its bottom is at or above the horizon: no barrel width to compare
        return False
    return (x1 - x0) > cfg.big * cam.f * geo.BARREL_BULGE_DIAMETER_MM / d


def clean_mask(shape, boxes=(), cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: TableRowConfig = TableRowConfig()) -> tuple[np.ndarray, int]:
    """(H x W bool: True on the band's pixels outside every grown box and every close-up's columns, the number of
    close-ups). Only the geometry: no pixel is looked at."""
    h, w = int(shape[0]), int(shape[1])
    top = max(0, h - cfg.band_rows)
    keep = np.zeros((h, w), bool)
    keep[top:] = True
    n_close = 0
    for b in boxes:
        x0, y0, x1, y1 = _bbox(b)
        bw, bh = x1 - x0, y1 - y0
        xa, xb = max(0, int(math.floor(x0 - cfg.margin * bw))), min(w, int(math.ceil(x1 + cfg.margin * bw)))
        if xb <= xa:
            continue
        if is_closeup((x0, y0, x1, y1), (h, w), cam, cfg):
            n_close += 1
            keep[top:, xa:xb] = False
            continue
        ya, yb = max(0, int(math.floor(y0 - cfg.margin * bw))), min(h, int(math.ceil(y1 + cfg.below * bh)))
        if yb > ya:
            keep[ya:yb, xa:xb] = False
    return keep, n_close


def _spread(v: np.ndarray) -> float:
    lo, hi = np.percentile(v, [16, 84])
    return float(hi - lo) / 2


def _hue(h: np.ndarray) -> tuple[float, float]:
    """(median, spread) of hues in OpenCV units (0-180), taken around the circle: the hues are turned so that their
    mean direction is at the middle, the median and the spread are read there, and the median is turned back."""
    ang = h.astype(np.float64) * (2 * math.pi / 180.0)
    c = math.atan2(float(np.sin(ang).mean()), float(np.cos(ang).mean())) * (180.0 / (2 * math.pi))
    rel = (h.astype(np.float64) - c + 90.0) % 180.0 - 90.0
    return float((np.median(rel) + c) % 180.0), _spread(rel)


def read(rgb: np.ndarray, boxes=(), cam: geo.CameraModel = geo.AIM_4A8B6118_BOXFIT, cfg: TableRowConfig = TableRowConfig(),
         exclude: np.ndarray | None = None) -> TableRead:
    """The table's color from the bottom rows of ``rgb`` (H x W x 3, RGB order, 0-255), with ``boxes`` (the detector's
    boxes: ``Barrel``s or (x0, y0, x1, y1)) masked out. See the module docstring. ``exclude``: optional H x W bool,
    pixels the caller knows are not table."""
    x = np.asarray(rgb)
    h, w = x.shape[:2]
    top = max(0, h - cfg.band_rows)
    keep, n_close = clean_mask((h, w), boxes, cam, cfg)
    band = np.ascontiguousarray(np.clip(x[top:], 0, 255).astype(np.uint8))
    keep[top:] &= band.max(-1) < cfg.clip
    if exclude is not None:
        keep &= ~np.asarray(exclude, bool)
    k = keep[top:]
    n = int(k.sum())
    total = max(1, k.size)
    share = n / total
    if n == 0:
        return TableRead(False, 0, 0.0, closeups=n_close, why="little_table", mask=keep)
    px = band[k].astype(np.float64)
    med = np.median(px, axis=0)
    hsv = cv2.cvtColor(band, cv2.COLOR_RGB2HSV)[k]
    hue, hue_sp = _hue(hsv[:, 0])
    cells = []
    edges = np.linspace(0, w, cfg.cells + 1).round().astype(int)
    for xa, xb in zip(edges[:-1], edges[1:]):
        kc = k[:, xa:xb]
        enough = kc.any() and kc.sum() >= cfg.cell_min * kc.size
        cells.append(tuple(float(v) for v in np.median(band[:, xa:xb][kc], axis=0)) if enough else None)
    a0, b0, _ = _chans(med)
    uneven = max((math.hypot(_chans(c)[0] - a0, _chans(c)[1] - b0) for c in cells if c is not None), default=0.0)
    ok = share >= cfg.min_share
    return TableRead(ok, n, share, tuple(float(v) for v in med),
                     (hue, float(np.median(hsv[:, 1])), float(np.median(hsv[:, 2]))),
                     tuple(_spread(px[:, i]) for i in range(3)),
                     (hue_sp, _spread(hsv[:, 1]), _spread(hsv[:, 2])),
                     n_close, tuple(cells), float(uneven), "" if ok else "little_table", keep)
