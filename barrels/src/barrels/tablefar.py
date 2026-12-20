"""Wider colors only far from the table's own colors (M1a, 2026-12-20; Tanush's idea).
EXPERIMENT ONLY: nothing that runs by default imports this module, and it changes no detector behaviour.

Under a warm lamp a barrel's colors leave the fixed ranges (lit blue keeps its hue and falls to saturation 40 to 50;
lit orange goes past hue 13). Plain wider ranges paint them, and also the wood desk, the tile and the glass table.
The idea: read the table's own colors from the bottom rows of this frame (``tablerow.read``, the detector's boxes
masked out), and let a pixel take the wider range only when its color is far from every color the table shows.

**The table's colors as a cloud** (``cloud``). The clean bottom-row pixels are counted in two small maps:

- ``hs``: hue (2 steps a cell, around the circle) against HSV saturation (8 steps a cell), 90 x 32 cells, from the
  table pixels bright enough to be painted at all (brightness at least ``v_min``, the color step's own gate);
- ``ab``: (log R/G, log B/G) with the offset 8 of stage 11, 0.03 a cell, 100 x 100 cells: a color without its
  brightness, so a shadow on the table stays a table color.

A cell is a table color when it holds at least ``share`` of the pixels the reader used (and at least ``min_px``):
a few stray pixels are not a color of the table; a glare streak or the grout of a tile is.

**The distance of a pixel** (``distances``): how far its own cell is from the nearest table cell, in each map
(``hs`` in hue steps, where 4 saturation steps count as one hue step: about the ratio of the camera noise in the two;
``ab`` in log units), and, for comparison, from the table's median color alone (``med_ab``, and ``med_abz`` = that
over the table's own spread). A table with no cell at all (a black table: nothing bright enough) is far from
everything in ``hs``: the distance is ``FAR``.

Pure functions: no state, no pixel changed, nothing learned.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import cv2
import numpy as np

from . import detector as det, tablerow as tr
from .io import OTHER

FAR = 99.0                     # the distance when the table shows no color at all
H_CELL, S_CELL = 2, 8           # hs map: hue steps and saturation steps per cell
S_PER_H = 4.0                   # 4 saturation steps count as 1 hue step
AB_CELL, AB_LIM = 0.03, 1.5     # ab map: cell size and half-range, in log units
NH, NS, NAB = 180 // H_CELL, 256 // S_CELL, int(round(2 * AB_LIM / AB_CELL))


@dataclass(frozen=True)
class CloudConfig:
    v_min: int = 40             # hs map: only table pixels at least this bright (the color step's own brightness gate)
    share: float = 0.0005       # a cell is a table color when it holds this share of the pixels the reader used ...
    min_px: int = 2             # ... and at least this many


@dataclass(frozen=True)
class Cloud:
    ok: bool                                            # the reader had enough clean table
    n: int = 0                                          # table pixels read
    n_bright: int = 0                                   # of them, bright enough for the hs map
    cells_hs: int = 0                                   # table cells in the hs map
    cells_ab: int = 0
    d_hs: np.ndarray | None = field(default=None, repr=False, compare=False)    # NH x NS: distance of each cell to the nearest table cell, hue steps
    d_ab: np.ndarray | None = field(default=None, repr=False, compare=False)    # NAB x NAB: the same, log units
    med_ab: tuple | None = None                         # the table's median (log R/G, log B/G)
    spread_ab: float = 0.0                              # the median distance of the table's pixels to that median


def _ab(rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    x = rgb.astype(np.float32) + tr.OFFSET
    g = np.log(x[..., 1])
    return np.log(x[..., 0]) - g, np.log(x[..., 2]) - g


def _ab_cell(a: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    ia = np.clip(((a + AB_LIM) / AB_CELL).astype(np.int32), 0, NAB - 1)
    ib = np.clip(((b + AB_LIM) / AB_CELL).astype(np.int32), 0, NAB - 1)
    return ia, ib


def _hsv(frame) -> np.ndarray:
    return cv2.cvtColor(np.ascontiguousarray(frame.bgr), cv2.COLOR_BGR2HSV)


def cloud(frame, read: tr.TableRead, cfg: CloudConfig = CloudConfig()) -> Cloud:
    """The table's colors of ``frame`` (a ``pipeline.Frame``: the picture the color step reads) from the pixels the
    table reader used (``read.mask``)."""
    if read.mask is None or read.n == 0:
        return Cloud(False)
    k = read.mask
    need = max(cfg.min_px, cfg.share * read.n)
    hsv = _hsv(frame)[k]
    bright = hsv[:, 2] >= cfg.v_min
    hist = np.bincount((hsv[bright, 0].astype(np.int32) // H_CELL) * NS + hsv[bright, 1].astype(np.int32) // S_CELL, minlength=NH * NS).reshape(NH, NS)
    occ = hist >= need
    d_hs = None
    if occ.any():
        tiled = np.concatenate([occ, occ, occ], 0)      # the hue goes around the circle
        # one cell = H_CELL hue steps along the hue and S_CELL / S_PER_H = 2 hue steps along the saturation: square cells
        d_hs = cv2.distanceTransform((~tiled).astype(np.uint8), cv2.DIST_L2, 5)[NH:2 * NH] * float(H_CELL)
    a, b = _ab(np.asarray(frame.rgb)[k])
    ia, ib = _ab_cell(a, b)
    occ2 = np.bincount(ia * NAB + ib, minlength=NAB * NAB).reshape(NAB, NAB) >= need
    d_ab = cv2.distanceTransform((~occ2).astype(np.uint8), cv2.DIST_L2, 5) * AB_CELL if occ2.any() else None
    ma, mb = float(np.median(a)), float(np.median(b))
    spread = float(np.median(np.hypot(a - ma, b - mb)))
    return Cloud(bool(read.ok), int(read.n), int(bright.sum()), int(occ.sum()), int(occ2.sum()), d_hs, d_ab, (ma, mb), spread)


def distance_hs(frame, cl: Cloud) -> np.ndarray:
    """Per pixel, the distance of its (hue, saturation) to the nearest table color, in hue steps (``FAR`` when the
    table shows no color bright enough to be painted)."""
    h, w = frame.shape
    if cl.d_hs is None:
        return np.full((h, w), FAR, np.float32)
    hsv = _hsv(frame)
    return cl.d_hs[hsv[..., 0].astype(np.int32) // H_CELL, hsv[..., 1].astype(np.int32) // S_CELL].astype(np.float32)


def distance_ab(frame, cl: Cloud) -> np.ndarray:
    """Per pixel, the distance of its (log R/G, log B/G) to the nearest table color, in log units."""
    h, w = frame.shape
    if cl.d_ab is None:
        return np.full((h, w), FAR, np.float32)
    ia, ib = _ab_cell(*_ab(np.asarray(frame.rgb)))
    return cl.d_ab[ia, ib].astype(np.float32)


def distances(frame, cl: Cloud) -> dict[str, np.ndarray]:
    """Per pixel, every distance of the measuring step: ``hs``, ``ab`` (to the cloud), ``med_ab`` (to the table's
    median color), ``med_abz`` (the same in units of the table's own spread, floor 0.02)."""
    h, w = frame.shape
    out = {"hs": distance_hs(frame, cl), "ab": distance_ab(frame, cl)}
    if cl.med_ab is None:
        out["med_ab"] = out["med_abz"] = np.full((h, w), FAR, np.float32)
    else:
        a, b = _ab(np.asarray(frame.rgb))
        d = np.hypot(a - cl.med_ab[0], b - cl.med_ab[1]).astype(np.float32)
        out["med_ab"] = d
        out["med_abz"] = d / max(0.02, cl.spread_ab)
    return out


# ---------------------------------------------------------------- the color step's piece

def far_pixels(frame, core_mask: np.ndarray, cam, dcfg, t: float, read_cfg: tr.TableRowConfig = tr.TableRowConfig(),
               cloud_cfg: CloudConfig = CloudConfig()) -> tuple[np.ndarray, dict]:
    """(H x W bool: the pixels at least ``t`` hue steps from every table color, what was read).

    ``core_mask``: the fixed colors' class mask of ``frame``. Stages 1 to 10 on it give the boxes the detector has when
    the color step runs; they are masked out of the bottom rows before the table is read. When the reader gives no
    answer (too little clean table) NO pixel is far: no reading, no wider colors."""
    boxes = det.detect(core_mask, dcfg, cam)
    r = tr.read(frame.rgb, boxes, cam, read_cfg)
    info = {"ok": bool(r.ok), "boxes": len(boxes), "closeups": int(r.closeups)}
    if not r.ok:
        return np.zeros(frame.shape, bool), info
    cl = cloud(frame, r, cloud_cfg)
    info["cells_hs"] = cl.cells_hs
    return distance_hs(frame, cl) >= t, info


def candidates(frame, base: np.ndarray, core_fn, wide_fn, cam, dcfg, t: float) -> tuple[np.ndarray, dict]:
    """(the class mask ``base`` plus the pixels a wider window adds that are far from the table, what happened).

    ``base``: the version's own color mask of ``frame``. ``wide_fn(frame)``: the wider window's class mask.
    ``core_fn(frame)``: the fixed colors' class mask (asked for only when the table is read). A pixel is added when
    the wider window paints it, ``base`` does not, and it is at least ``t`` from the table's colors (``far_pixels``).
    ``t`` <= 0: no table test, every pixel the window adds (the reader is not asked). Adds only: no pixel of ``base``
    changes; ``base`` itself comes back when nothing is added."""
    wide = wide_fn(frame)
    ext = (wide != OTHER) & (base == OTHER)
    info = {"ext": int(ext.sum()), "kept": 0}
    if not info["ext"]:
        return base, info
    if t > 0:
        far, rd = far_pixels(frame, core_fn(frame), cam, dcfg, t)
        info.update(rd)
        ext &= far
    info["kept"] = int(ext.sum())
    if not info["kept"]:
        return base, info
    out = base.copy()
    out[ext] = wide[ext]
    return out, info
