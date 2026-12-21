"""Stage 12 in noise units (experiment 2026-12-20_m3_stage12_noise, item M3 of the color block; plan PREREG.md).
EXPERIMENT ONLY: reached through ``"s12_noise"`` in a version spec (``arms.make``); nothing that runs by default
imports this.

Stage 12 paints a pixel in a barrel's color when the pixel's color is nearer than a fixed distance to the color of a
barrel found in the same frame (``stage12.paint_feat``: the distance between the pixel's three features and the
reference's, under ``match`` x d, where d is the distance between the frame's two references). The distance is the
same number whatever the pixel's brightness. The camera's noise is not: on a dark pixel one gray level is a large
step in stage 12's features (they are logs of channel ratios), and in a dim scene the noise is 3.6 to 6.1 levels. So
on a dark surface whose true color is a little outside the limit, the noise carries single pixels inside it, another
set in every frame: the specks.

Here every pixel stage 12 wants to paint gets its own noise, from the camera noise model (``barrels.camnoise``, the
numbers calibrated on the still recordings of 2026-12-09; nothing is fitted here):

1. the kind of scene, bright or dim, is read from the picture itself (``camnoise.scene``), as the model does;
2. the noise of each channel at this pixel: the bright table by the channel's own level (1.1 to 4.9 levels), or the
   dim scene's one number per channel (R 3.74, G 3.59, B 6.06) (``channel_sigma``);
3. half of the noise is common to the three channels (``camnoise.CAL_CHANNEL_SHARED``), so a channel RATIO moves less
   than its two channels would alone. The noise of stage 12's three features follows from the features' formulas
   (first-order: ``feature_cov``; checked against a simulation in ``selfcheck.py``);
4. ``sd``: the noise of the pixel's distance to the reference = the features' noise along the line from the pixel to
   the reference.

Stage 12 has two tests for a pixel, and each gets a reading in noise units (``measure``):

- the LIMIT test, "nearer the barrel's color than ``match`` x d": ``z_in`` = (limit - distance) / sd, how many noise
  units INSIDE the limit the pixel sits (the same idea as the margins of the sticky color step,
  ``2026-12-09_r2_mask/maskx.py``). 0 = on the limit, where noise alone decides;
- the BACKGROUND test, "nearer the barrel's color than any background color" (the background colors are the medians
  of the grid cells of the frame and of the table): ``z_bg`` = (distance to the nearest background color - distance
  to the barrel's color) / the noise of that difference at this pixel. 0 = as near the background as the barrel.

Also measured: ``z_ref``, the distance from the reference itself in noise units (all three features together).

The rule (``kept``): ``{"background": k}`` keeps a pixel only when ``z_bg >= k``: it must be nearer the barrel's
color than every background color by k times its own noise. ``{"limit": k}`` asks the same of the limit test
(distance + k x sd <= limit), ``{"both": k}`` of both. ``{"within": K}`` (z_ref <= K) and ``{"ratio": t}`` (a smaller
fixed distance, no noise model) are what-ifs only. An empty rule keeps every pixel: the boxes are then exactly the
version's.

Where it sits: inside stage 12, on the paint, through ``Stage12.filter_paint`` (the hook of 2026-12-10), BEFORE the
clump-size rule of L-b (``s12_solid``): ``Noise12`` is a ``Solid12``, it takes its own pixels away and then hands the
paint to ``Solid12.filter_paint``. So with both keys in a spec the clumps are measured on the paint that is left.
Stage 12's flood test (a color that paints over 3 % of the frame is dropped) runs before both, on the full paint.
The reference's own noise is not counted (a median over 40 pixels or more). The noise is one camera frame's; a version
with the still camera reads the median of three frames, whose noise is about 0.67 of that, so k there is a little
stricter than it says.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np

from barrels import camnoise as cz
from barrels.io import OTHER

HERE = Path(__file__).resolve().parent
RECORD: list | None = None      # measuring only (measure.py, whatif.py): gets one dict per Noise12.run
RHO = cz.CAL_CHANNEL_SHARED     # how alike two channels' noise is (share of the variance common to the three)


def _solid():
    """The module of L-b (the clump-size rule), the same instance ``arms.make`` uses."""
    if "lb_solid" not in sys.modules:
        sp = importlib.util.spec_from_file_location("lb_solid", HERE.parent / "2026-12-12_lb_specks" / "solid.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["lb_solid"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["lb_solid"]


_BRIGHT = np.array([cz.CAL_BRIGHT[c] for c in "RGB"], np.float64)      # 3 x 8: R, G, B by 32-level bin
_DIM = np.array([cz.CAL_DIM[c] for c in "RGB"], np.float64)


def channel_sigma(px: np.ndarray, kind: str) -> np.ndarray:
    """N x 3 (R, G, B): the camera noise sd, in gray levels, of each channel of each pixel (``px``: N x 3 RGB levels),
    for a ``"bright"`` or ``"dim"`` scene. The numbers are ``camnoise``'s tables as measured (rounding included)."""
    px = np.asarray(px)
    if kind == "dim":
        return np.broadcast_to(_DIM, px.shape).astype(np.float64)
    if kind != "bright":
        raise ValueError(f"kind must be bright or dim, got {kind!r}")
    b = np.clip(px.astype(np.int64) // 32, 0, _BRIGHT.shape[1] - 1)
    return np.stack([_BRIGHT[c][b[:, c]] for c in range(3)], -1)


def features(px: np.ndarray, cfg) -> np.ndarray:
    """Stage 12's three features of N pixels (``stage12._feat_at`` on the pixels' levels)."""
    x = np.asarray(px, np.float64) + cfg.feat_offset
    r, g, b = x[:, 0], x[:, 1], x[:, 2]
    return np.stack([np.log(r / g), np.log(b / g), cfg.bright * np.log((r + g + b) / 3.0)], -1)


def feature_cov(px: np.ndarray, sig: np.ndarray, cfg) -> np.ndarray:
    """N x 3 x 3: the covariance of stage 12's features under channel noise ``sig`` (N x 3, R G B) whose channels are
    alike by ``RHO``. First order: J C J', with J the features' slopes at the pixel's levels."""
    x = np.asarray(px, np.float64) + cfg.feat_offset
    r, g, b = x[:, 0], x[:, 1], x[:, 2]
    s = r + g + b
    z = np.zeros_like(r)
    J = np.stack([np.stack([1 / r, -1 / g, z], -1), np.stack([z, -1 / g, 1 / b], -1), np.stack([cfg.bright / s] * 3, -1)], 1)
    C = RHO * sig[:, :, None] * sig[:, None, :]
    i = np.arange(3)
    C[:, i, i] = sig ** 2
    return J @ C @ J.transpose(0, 2, 1)


def measure(rgb: np.ndarray, paint: np.ndarray, refs: dict, d: float, cfg, kind: str, bgs=None) -> dict:
    """Every pixel stage 12 wants to paint (``paint`` != OTHER), in both units. Arrays over those pixels: ``ys xs``,
    ``color``, ``v`` (the brightest channel), ``dist`` (to its color's reference, stage 12's distance), ``limit`` (one
    number: ``match`` x d), ``sd`` (the noise of that distance at this pixel), ``z_in``, ``z_ref`` (module docstring),
    ``levels`` (the distance as gray levels at this pixel's brightness: dist x the mean channel level), ``dbg`` (the
    distance to the nearest background color of ``bgs``, stage 12's list; inf without one) and ``z_bg``: stage 12's
    second test is "nearer the barrel's color than any background color" (dist < dbg), and z_bg = (dbg - dist) / the
    noise of that difference at this pixel: how many noise units the pixel is clear of the nearest background color."""
    ys, xs = np.nonzero(paint != OTHER)
    px = np.asarray(rgb)[ys, xs]
    col = paint[ys, xs]
    limit = float(cfg.match) * float(d)
    if not len(ys):
        e = np.zeros(0)
        return {"ys": ys, "xs": xs, "color": col, "v": e, "dist": e, "limit": limit, "sd": e, "z_in": e, "z_ref": e, "levels": e, "dbg": e,
                "z_bg": e, "kind": kind}
    f = features(px, cfg)
    ref = np.zeros_like(f)
    for c, r in refs.items():
        ref[col == c] = np.asarray(r, np.float64)
    q = f - ref
    dist = np.sqrt((q * q).sum(-1))
    S = feature_cov(px, channel_sigma(px, kind), cfg)
    u = q / np.maximum(dist, 1e-12)[:, None]
    u[dist < 1e-12] = (1.0, 0.0, 0.0)
    sd = np.sqrt(np.einsum("ni,nij,nj->n", u, S, u))
    z_ref = np.sqrt(np.maximum(np.einsum("ni,ni->n", q, np.linalg.solve(S, q[:, :, None])[:, :, 0]), 0.0))
    mean_level = (px.astype(np.float64) + cfg.feat_offset).mean(-1)
    dbg = np.full(len(ys), np.inf)
    z_bg = np.full(len(ys), np.inf)
    if bgs is not None and len(bgs):
        B = np.asarray(bgs, np.float64)                                 # n_bg x 3
        qb = f[:, None, :] - B[None, :, :]
        db = np.sqrt((qb * qb).sum(-1))
        j = db.argmin(1)
        i = np.arange(len(ys))
        dbg = db[i, j]
        g = qb[i, j] / np.maximum(dbg, 1e-12)[:, None] - u              # the slope of (dbg - dist) in the features
        z_bg = (dbg - dist) / np.maximum(np.sqrt(np.einsum("ni,nij,nj->n", g, S, g)), 1e-9)
    return {"ys": ys, "xs": xs, "color": col, "v": px.max(-1), "dist": dist, "limit": limit, "sd": sd, "z_in": (limit - dist) / sd,
            "z_ref": z_ref, "levels": dist * mean_level, "dbg": dbg, "z_bg": z_bg, "kind": kind}


def kept(m: dict, rule: dict) -> np.ndarray:
    """Per measured pixel: does it keep its paint? An empty rule keeps every pixel."""
    keep = np.ones(len(m["ys"]), bool)
    if rule.get("background") is not None:      # the background test passed by k times the pixel's own noise
        keep &= m["z_bg"] >= float(rule["background"])
    if rule.get("limit") is not None:           # the limit test passed by k times the pixel's own noise
        keep &= m["z_in"] >= float(rule["limit"])
    if rule.get("both") is not None:            # both tests
        keep &= np.minimum(m["z_in"], m["z_bg"]) >= float(rule["both"])
    if rule.get("within") is not None:
        keep &= m["z_ref"] <= float(rule["within"])
    if rule.get("ratio") is not None:           # a what-if only, the control with no noise model: a smaller fixed distance
        keep &= m["dist"] <= float(rule["ratio"]) * m["limit"]
    return keep


class Noise12(_solid().Solid12):
    """Stage 12 with the noise-unit rule (``rule``), then L-b's clump rule (``solid``; None or {} = none)."""

    def __init__(self, cfg, model, cam, dcfg, *, rule: dict | None = None, solid: dict | None = None):
        super().__init__(cfg, model, cam, dcfg, rule=solid)
        self.nrule = dict(rule or {})
        unknown = set(self.nrule) - {"background", "limit", "both", "within", "ratio", "kind"}
        assert not unknown, f"s12_noise: unknown keys {sorted(unknown)}"
        self._frame = None
        self._nseen = None

    def run(self, frame, b=None):
        self._frame, self._nseen = frame, None
        self.paint_info = None
        res = super().run(frame, b)
        if RECORD is not None:
            RECORD.append({"frame": frame, "base": self._b, "res": res, "seen": self._nseen, "cfg": self.cfg, "det_cfg": self.det_cfg})
        return res

    def filter_paint(self, paint: np.ndarray) -> np.ndarray:
        measuring = RECORD is not None
        info = getattr(self, "paint_info", None) or {}
        refs, d = info.get("_refs"), info.get("_d")
        if (self.nrule or measuring) and refs and d:
            kind = self.nrule.get("kind") or cz.scene(np.asarray(self._frame.bgr))
            m = measure(self._frame.rgb, paint, refs, d, self.cfg, kind, info.get("_bgs"))
            keep = kept(m, self.nrule)
            if measuring:
                self._nseen = {"raw": paint.copy(), "m": m, "keep": keep}
            if not keep.all():
                paint = paint.copy()
                paint[m["ys"][~keep], m["xs"][~keep]] = OTHER
        return super().filter_paint(paint)
