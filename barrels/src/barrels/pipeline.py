"""Barrel color segmentation (docs/PROBLEM.md): per-pixel gates + per-class color models fit on labeled
training pixels. Two color models (``Config.color_model``):

  "rgb_box" (v1, frozen at config afd85483): per-image priors + per-class RGB boxes.
    horizon gate -> brightness gate -> table prior -> background prior
    -> per class: saturation floor AND inside the class box -> tie rule -> mask {0,1,2}
  "hs" (2026-11-08, the redesign candidate after the campus attribution): per class a hue sector and a floor on
    HSV saturation (S = (max-min)/max, which a shaded face keeps and a gray wall never reaches), both read off the
    labeled training pixels as percentiles; only the horizon and brightness gates remain, nothing is adapted per
    image — the top-row priors and the per-image saturation floor are what removed the barrels in a real room.
    horizon gate -> brightness gate -> per class: hue in sector AND S >= floor -> tie rule -> mask {0,1,2}
  "hs" with ``Config.hs_adapt`` set (2026-11-23, OFF by default): the same, but some of the six thresholds are moved
    per frame along a line on one number read off that frame's own histogram (``adaptive.py``). Pixels are never
    changed and nothing is carried between frames.
  "hs" with ``Config.hs_light`` set (2026-11-25, OFF by default): the blue box's S floor and hue low end are lowered
    per frame by how yellow the frame's light is (``lightcolor.py``); orange and the pixels are untouched.

No image correction anywhere: pixel values are never rescaled; the priors compare pixels to
band statistics and the boxes are fixed thresholds. Frames with no barrels need no special
handling because the boxes come from the training fold, never from the frame itself.

The whole path, photo in, boxes out, is ``detect_frame`` at the end of this file (2026-11-27): this color step, then
``detector.detect``, then ``contrast.add_boxes``. Everything that detects a frame calls it.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field, replace

import cv2
import numpy as np

from . import boxfit as bf
from . import priors
from .io import BLUE, ORANGE, OTHER

CLASSES = (ORANGE, BLUE)
HUE_SHIFT = {ORANGE: 30, BLUE: 0}        # orange's hue (~5-12) sits next to the 0/180 wrap; +30 makes its sector contiguous


@dataclass(frozen=True)
class RefitConfig:
    """v1.5: barrel-referenced re-fit of the class boxes inside each image."""
    inner_pct: tuple[float, float] = (10.0, 90.0)   # train-fold "high-confidence" inner box
    min_px: int = 300                               # fewer confident pixels -> keep the v1 box
    pct: tuple[float, float] = (1.0, 99.0)          # percentile box of the confident in-image pixels
    margin_scale: float = 1.0                       # dilate by margin_scale * MAD per channel
    outer_pct: tuple[float, float] = (0.1, 99.9)    # train-fold box the refit may never exceed
    n_iter: int = 2


@dataclass(frozen=True)
class Config:
    # geometry
    horizon_row: int | None = 50            # rows above are never barrel; None = gate off
    bg_rows: tuple[int, int] = (0, 50)      # background prior band
    table_rows: int = 80                    # table prior band = bottom N rows
    # pixel gates
    s_min: int = 40                         # saturation floor (max-min), orange and default for blue
    s_min_blue: int | None = None           # per-class override; None = s_min
    v_min: int = 40                         # brightness floor (max channel)
    s_min_mode: str = "fixed"               # "fixed" | "band": floor = percentile of the known-background band's saturation + margin, per image
    s_band_q: float = 99.5                  # band mode: percentile of band saturation
    s_band_margin: float = 10.0             # band mode: added on top of that percentile
    s_band_source: str = "bg"               # band mode: "bg" (rows above the horizon only) | "both" (bg + bottom table rows)
    s_min_lo: int = 20                      # band mode: clamp
    s_min_hi: int = 120
    # priors
    table_prior: bool = True
    bg_prior: bool = True
    k_table: float = 3.0
    k_bg: float = 3.0
    prior_fit: str = "lowsat"               # "lowsat": fit band stats on band pixels with sat < s_min; "all"
    scale_floor: float = 4.0
    prior_min_frac: float = 0.3
    # class boxes
    box_space: str = "rgb"                  # "rgb" | "yuv_chroma" (v1.5)
    box_pct: tuple[float, float] = (1.0, 99.0)
    fit_after_gates: bool = True            # sample training pixels after horizon/v_min/s_min gates
    fit_max_px_per_image: int | None = 3000
    tie: str = "rb_sign"                    # pixel in both boxes: "rb_sign" (R>B -> orange) | "orange" | "blue"
    seed: int = 0
    refit: RefitConfig | None = None
    # v1.5 cleanup stages (default off = identity). Omitted from the hash at their defaults so the
    # hashes of every pre-v1.5 config (e.g. the v1 final `afd85483`) stay valid.
    min_blob_px: int = 0
    open_px: int = 0
    fill_holes: bool = False
    # the "hs" color model (2026-11-08); omitted from the hash at their defaults, like the cleanup fields
    color_model: str = "rgb_box"            # "rgb_box" (v1) | "hs" (hue sector + HSV-saturation floor per class; priors and s_min unused)
    hs_s_pct: float | tuple[float, float] = 10.0   # hs: the class's S floor = this percentile of its labeled pixels' S; a pair = (orange, blue)
    hs_h_pct: tuple[float, float] = (2.0, 98.0)   # hs: the hue sector = these percentiles of the labeled pixels above the S floor ...
    hs_h_margin: float = 0.0                # hs: ... widened by this many hue units (OpenCV 0-179) on each side
    # hs: the adaptive rule (2026-11-23, OFF by default; adaptive.py): terms (threshold, feature, b, f_home, max_delta)
    # that move a threshold per frame by b * (this frame's feature - f_home). Empty = off = the fixed model.
    hs_adapt: tuple = ()
    # hs: the blue box follows the light's warmth (2026-11-25, OFF by default; lightcolor.py): (w0, w1, s_warm, h_warm).
    # Empty = off = the fixed model.
    hs_light: tuple = ()

    _HASH_OMIT_AT_DEFAULT = ("min_blob_px", "open_px", "fill_holes", "color_model", "hs_s_pct", "hs_h_pct", "hs_h_margin", "hs_adapt", "hs_light")
    _DEFAULTS = {"min_blob_px": 0, "open_px": 0, "fill_holes": False, "color_model": "rgb_box", "hs_s_pct": 10.0, "hs_h_pct": (2.0, 98.0), "hs_h_margin": 0.0,
                 "hs_adapt": (), "hs_light": ()}

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Config":
        d = dict(d)
        for key in ("bg_rows", "box_pct", "hs_h_pct"):
            if key in d and d[key] is not None:
                d[key] = tuple(d[key])
        if isinstance(d.get("hs_s_pct"), list):
            d["hs_s_pct"] = tuple(d["hs_s_pct"])
        if "hs_adapt" in d:
            d["hs_adapt"] = tuple(tuple(t) for t in (d["hs_adapt"] or ()))
        if "hs_light" in d:
            d["hs_light"] = tuple(float(x) for x in (d["hs_light"] or ()))
        if d.get("refit") is not None:
            r = dict(d["refit"])
            for key in ("inner_pct", "pct", "outer_pct"):
                r[key] = tuple(r[key])
            d["refit"] = RefitConfig(**r)
        return cls(**d)

    def short_hash(self) -> str:
        d = self.to_dict()
        for k in self._HASH_OMIT_AT_DEFAULT:
            if d.get(k) == self._DEFAULTS[k]:
                d.pop(k, None)
        return hashlib.sha1(json.dumps(d, sort_keys=True).encode()).hexdigest()[:8]

    def s_min_for(self, cls: int) -> int:
        return self.s_min_blue if (cls == BLUE and self.s_min_blue is not None) else self.s_min


@dataclass
class Frame:
    """Per-image features computed once (BGR in, everything else derived)."""
    bgr: np.ndarray
    rgb: np.ndarray      # HxWx3 int16, RGB order
    sat: np.ndarray      # HxW int16, max - min
    val: np.ndarray      # HxW int16, max channel
    uv: np.ndarray | None = None   # HxWx2 float32 YUV chroma, lazily built
    _hs: dict = field(default_factory=dict, repr=False)   # hue shift -> HxWx2 float32 (shifted hue, HSV saturation), lazily built

    @classmethod
    def from_image(cls, bgr: np.ndarray) -> "Frame":
        rgb = bgr[..., ::-1].astype(np.int16)
        return cls(bgr=bgr, rgb=rgb, sat=(rgb.max(-1) - rgb.min(-1)).astype(np.int16), val=rgb.max(-1).astype(np.int16))

    def hs(self, shift: int = 0) -> np.ndarray:
        """(hue, HSV saturation) per pixel, OpenCV units (H 0-179, S 0-255), the hue rotated by ``shift`` so a class
        sitting at the 0/180 wrap (orange) gets a contiguous sector."""
        if shift not in self._hs:
            hsv = cv2.cvtColor(np.ascontiguousarray(self.bgr), cv2.COLOR_BGR2HSV)
            out = hsv[..., :2].astype(np.float32)
            if shift:
                out[..., 0] = (out[..., 0] + shift) % 180
            self._hs[shift] = out
        return self._hs[shift]

    @property
    def shape(self) -> tuple[int, int]:
        return self.rgb.shape[:2]

    def features(self, space: str) -> np.ndarray:
        if space == "rgb":
            return self.rgb
        if space == "yuv_chroma":
            if self.uv is None:
                self.uv = rgb_to_uv(self.rgb)
            return self.uv
        raise ValueError(f"unknown box_space {space!r}")


def rgb_to_uv(rgb: np.ndarray) -> np.ndarray:
    """8-bit YUV chroma (U = blueness, V = redness), Dave's slides (NAVIGATOR.md K-1)."""
    r, g, b = [rgb[..., i].astype(np.float32) for i in range(3)]
    u = (-37.945 * r - 74.494 * g + 112.439 * b) / 256 + 128
    v = (112.439 * r - 94.154 * g - 18.285 * b) / 256 + 128
    return np.stack([u, v], -1)


@dataclass
class Model:
    cfg: Config
    boxes: dict[int, bf.Box]                 # class -> box in cfg.box_space
    inner: dict[int, bf.Box] = field(default_factory=dict)   # refit: high-confidence boxes
    outer: dict[int, bf.Box] = field(default_factory=dict)   # refit: never exceed
    fit_info: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {"cfg": self.cfg.to_dict(), "boxes": {str(c): b.to_dict() for c, b in self.boxes.items()},
                "inner": {str(c): b.to_dict() for c, b in self.inner.items()},
                "outer": {str(c): b.to_dict() for c, b in self.outer.items()}, "fit_info": self.fit_info}


# ---------------------------------------------------------------- gates

def effective_s_min(frame: Frame, cfg: Config) -> tuple[dict[int, int], dict]:
    """Per-class saturation floor for this frame. "fixed": the config constants. "band": the
    cfg.s_band_q percentile of the saturation of the frame's own known-non-barrel rows (above the
    horizon, optionally plus the bottom table rows) plus a margin, clamped to [s_min_lo, s_min_hi]
    — the floor adapts to how colorful this image's background is, no pixel is ever changed."""
    if cfg.s_min_mode == "fixed":
        return {ORANGE: cfg.s_min, BLUE: cfg.s_min_for(BLUE)}, {"s_min_mode": "fixed", "s_min_eff": cfg.s_min}
    h = frame.shape[0]
    parts = [frame.sat[cfg.bg_rows[0]:cfg.bg_rows[1]].ravel()]
    if cfg.s_band_source == "both":
        parts.append(frame.sat[max(0, h - cfg.table_rows):h].ravel())
    band = np.concatenate(parts)
    base = float(np.percentile(band, cfg.s_band_q)) if band.size else float(cfg.s_min)
    s_eff = int(round(min(max(base + cfg.s_band_margin, cfg.s_min_lo), cfg.s_min_hi)))
    return {ORANGE: s_eff, BLUE: s_eff}, {"s_min_mode": "band", "band_sat_pct": base, "s_min_eff": s_eff}


def _fixed_keep(frame: Frame, cfg: Config) -> np.ndarray:
    """Pixels surviving the content-independent gates (horizon + brightness)."""
    keep = frame.val >= cfg.v_min
    if cfg.horizon_row is not None:
        keep[: max(0, cfg.horizon_row)] = False
    return keep


def _prior_keep(frame: Frame, cfg: Config, info: dict, s_floor: int) -> np.ndarray:
    """Pixels NOT rejected by the table/background priors; records BandStats in info."""
    h = frame.shape[0]
    keep = np.ones(frame.shape, bool)
    fit_mask = (frame.sat < s_floor) if cfg.prior_fit == "lowsat" else None
    for name, on, rows, k in (("table", cfg.table_prior, slice(max(0, h - cfg.table_rows), h), cfg.k_table),
                              ("bg", cfg.bg_prior, slice(cfg.bg_rows[0], cfg.bg_rows[1]), cfg.k_bg)):
        if not on:
            info[name] = None
            continue
        st = priors.band_stats(frame.rgb, rows, fit_mask=fit_mask, scale_floor=cfg.scale_floor, min_frac=cfg.prior_min_frac)
        rej = priors.reject_like(frame.rgb, st, k)
        info[name] = st.to_dict() | {"rejected_frac": float(rej.mean())}
        keep &= ~rej
    return keep


# ---------------------------------------------------------------- fit

def fit_hs(frames: list[Frame], masks: list[np.ndarray], cfg: Config) -> Model:
    """The "hs" color model: per class, the S floor is the ``hs_s_pct`` percentile of the labeled pixels' HSV
    saturation (pixels past the horizon and brightness gates), and the hue sector the ``hs_h_pct`` percentiles of
    the labeled pixels above that floor, widened by ``hs_h_margin``. Stored as a Box in (shifted hue, S)."""
    boxes, info = {}, {}
    for c in CLASSES:
        px = []
        for frame, mask in zip(frames, masks):
            sel = (mask == c) & _fixed_keep(frame, cfg)
            px.append(frame.hs(HUE_SHIFT[c])[sel])
        f = np.concatenate(px) if px else np.zeros((0, 2), np.float32)
        if len(f) == 0:
            raise ValueError(f"no training pixels for class {c}")
        s_pct = cfg.hs_s_pct[0 if c == ORANGE else 1] if isinstance(cfg.hs_s_pct, tuple) else cfg.hs_s_pct
        s_lo = float(np.percentile(f[:, 1], s_pct))
        hh = f[f[:, 1] >= s_lo, 0]
        h_lo, h_hi = (float(np.percentile(hh, q)) for q in cfg.hs_h_pct)
        boxes[c] = bf.Box((h_lo - cfg.hs_h_margin, s_lo), (h_hi + cfg.hs_h_margin, 255.0))
        info[str(c)] = {"n_px": int(len(f)), "box": boxes[c].to_dict(), "hue_shift": HUE_SHIFT[c],
                        "hue_unshifted": [h_lo - cfg.hs_h_margin - HUE_SHIFT[c], h_hi + cfg.hs_h_margin - HUE_SHIFT[c]]}
    return Model(cfg=cfg, boxes=boxes, fit_info=info)


def fit(frames: list[Frame], masks: list[np.ndarray], cfg: Config) -> Model:
    """Fit the color model on labeled training frames. "rgb_box": per-class boxes (pixels sampled after the fixed
    gates when cfg.fit_after_gates, capped per image so no frame dominates). "hs": ``fit_hs``."""
    if cfg.color_model == "hs":
        return fit_hs(frames, masks, cfg)
    if cfg.color_model != "rgb_box":
        raise ValueError(f"unknown color_model {cfg.color_model!r}")
    rng = np.random.default_rng(cfg.seed)
    samples: dict[int, list[np.ndarray]] = {c: [] for c in CLASSES}
    for frame, mask in zip(frames, masks):
        feats = frame.features(cfg.box_space)
        base_keep = _fixed_keep(frame, cfg) if cfg.fit_after_gates else None
        smin, _ = effective_s_min(frame, cfg)
        for c in CLASSES:
            keep = None
            if cfg.fit_after_gates:
                keep = base_keep & (frame.sat >= smin[c])
            samples[c].append(bf.sample_class_pixels(feats, mask, c, keep=keep, max_px=cfg.fit_max_px_per_image, rng=rng))
    boxes, inner, outer, info = {}, {}, {}, {}
    for c in CLASSES:
        px = np.concatenate(samples[c]) if samples[c] else np.zeros((0, 3))
        if len(px) == 0:
            raise ValueError(f"no training pixels for class {c}")
        boxes[c] = bf.fit_box(px, *cfg.box_pct)
        info[str(c)] = {"n_px": int(len(px)), "box": boxes[c].to_dict(),
                        "fullness8": bf.fullness(px, boxes[c], 8), "pca": bf.pca(px) if px.shape[1] >= 2 else None}
        if cfg.refit is not None:
            inner[c] = bf.fit_box(px, *cfg.refit.inner_pct)
            outer[c] = bf.fit_box(px, *cfg.refit.outer_pct)
    return Model(cfg=cfg, boxes=boxes, inner=inner, outer=outer, fit_info=info)


# ---------------------------------------------------------------- segment

def _refit_box(feats: np.ndarray, cand: np.ndarray, model: Model, c: int, info: dict) -> bf.Box:
    """v1.5: re-fit class c's box to this image's high-confidence pixels (inside the inner box)."""
    rc = model.cfg.refit
    box = model.boxes[c]
    used = False
    for _ in range(rc.n_iter):
        conf = cand & bf.in_box(feats, model.inner[c]) & bf.in_box(feats, box)
        n = int(conf.sum())
        if n < rc.min_px:
            break
        px = feats[conf]
        new = bf.fit_box(px, *rc.pct)
        mad = np.median(np.abs(px - np.median(px, axis=0)), axis=0) * priors.MAD_TO_SIGMA
        new = bf.Box(tuple((np.array(new.lo) - rc.margin_scale * mad).tolist()), tuple((np.array(new.hi) + rc.margin_scale * mad).tolist()))
        box = new.clip_to(model.outer[c])
        used = True
    info.setdefault("refit", {})[str(c)] = {"used": used, "box": box.to_dict()}
    return box


def segment(frame: Frame, model: Model) -> tuple[np.ndarray, dict]:
    """Returns (mask uint8 {OTHER, ORANGE, BLUE}, info dict with per-stage survivor counts)."""
    cfg = model.cfg
    info: dict = {}
    keep = _fixed_keep(frame, cfg)
    info["after_fixed_gates"] = int(keep.sum())
    cand = {}
    if cfg.color_model == "hs":
        info["color_model"] = "hs"                        # no priors, no per-image floor: the sector and the S floor are the model
        boxes = model.boxes
        if cfg.hs_adapt:                                  # the adaptive rule (off by default): boxes moved by this frame's own histogram
            from . import adaptive
            boxes, info["adapt"] = adaptive.adapted_boxes(frame, model)
        if cfg.hs_light:                                  # the blue box follows the light's warmth (off by default)
            from . import lightcolor
            boxes, info["light"] = lightcolor.warm_blue_boxes(frame.rgb, boxes, cfg.hs_light)
        for c in CLASSES:
            cand[c] = keep & bf.in_box(frame.hs(HUE_SHIFT[c]), boxes[c])
            info[f"cand_{c}"] = int(cand[c].sum())
    else:
        smin, s_info = effective_s_min(frame, cfg)
        info.update(s_info)
        keep &= _prior_keep(frame, cfg, info, smin[ORANGE])
        info["after_priors"] = int(keep.sum())
        feats = frame.features(cfg.box_space)
        for c in CLASSES:
            base = keep & (frame.sat >= smin[c])
            box = model.boxes[c]
            if cfg.refit is not None and model.inner:
                box = _refit_box(feats, base, model, c, info)
            cand[c] = base & bf.in_box(feats, box)
            info[f"cand_{c}"] = int(cand[c].sum())
    both = cand[ORANGE] & cand[BLUE]
    info["both"] = int(both.sum())
    if both.any():
        if cfg.tie == "rb_sign":
            orange_wins = frame.rgb[..., 0] > frame.rgb[..., 2]
        elif cfg.tie == "orange":
            orange_wins = np.ones(frame.shape, bool)
        else:
            orange_wins = np.zeros(frame.shape, bool)
        cand[ORANGE] &= ~both | orange_wins
        cand[BLUE] &= ~both | ~orange_wins
    mask = np.full(frame.shape, OTHER, np.uint8)
    mask[cand[ORANGE]] = ORANGE
    mask[cand[BLUE]] = BLUE
    if cfg.min_blob_px or cfg.open_px or cfg.fill_holes:
        from . import cleanup
        mask = cleanup.apply(mask, cfg)
        info["after_cleanup"] = {str(c): int((mask == c).sum()) for c in CLASSES}
    return mask, info


def with_overrides(cfg: Config, **kw) -> Config:
    return replace(cfg, **kw)


# ---------------------------------------------------------------- the whole path: photo in, boxes out

_DEFAULT_MODEL: Model | None = None


def default_model() -> Model:
    """The adopted color model (``worldmap_bridge.DEFAULT_MODEL``, hs config eb863d84), read once and kept."""
    global _DEFAULT_MODEL
    if _DEFAULT_MODEL is None:
        from . import worldmap_bridge as wb
        _DEFAULT_MODEL = wb.BarrelDetectorHook.load(wb.DEFAULT_MODEL).model
    return _DEFAULT_MODEL


def detect_frame(frame: Frame, model: Model | None = None, cam=None, det_cfg=None, *, contrast: bool = True,
                 mask: np.ndarray | None = None, log: list | None = None, hints: tuple = (), contrast_cfg=None) -> list:
    """What runs by default, photo in, boxes out (2026-11-27): the one function every frame goes through (the live
    hook, ``tools/detect_image.py``, ``report.py`` and so ``--gate``, ``judge.py``).

    1. the color step: ``segment(frame, model)`` -> class mask (``model``: None = the adopted model);
    2. the detector: ``detector.detect(mask, det_cfg, cam)`` -> one Barrel per barrel (``det_cfg``: None = ``DetConfig()``;
       ``cam``: None = ``AIM_4A8B6118_BOXFIT``);
    3. the stripe by contrast: ``contrast.add_boxes`` adds the barrels the fixed colors missed, found from a stripe
       that is bluer (or redder) than the body above and below it, painted in that barrel's own colors.

    Returns the boxes, left to right. ``mask``: the class mask of step 1 when the caller has it already (the live hook
    keeps it for the seg view). ``contrast=False`` stops after step 2: the default until 2026-11-27, kept only so that
    the two can be compared (the planned test look, a judge against the previous default). ``log``: pass a list to get
    the detector's reason log and one line per contrast candidate; it never changes the answer. No pixel is changed."""
    from . import contrast as cn, detector as det, geometry as geo
    model = model if model is not None else default_model()
    cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
    det_cfg = det_cfg if det_cfg is not None else det.DetConfig()
    if mask is None:
        mask = segment(frame, model)[0]
    boxes = det.detect(mask, det_cfg, cam, log)
    if not contrast:
        return boxes
    return cn.add_boxes(frame.rgb, mask, boxes, cam, det_cfg, cfg=contrast_cfg or cn.ContrastConfig(), log=log, hints=tuple(hints))
