"""R3 (2026-12-09): cut a barrel out of a bigger blob by its stripe. EXPERIMENT ONLY; plan and arms: PREREG.md.

Tanush: "even if something below the horizon adds to the blob, we should probably be able to 'cut out' a barrel from a
blob if stripe and body exists, and stripe matches properly". In the order it runs, BEFORE stages 1-10:

1. ``outlines``: the stripe, seen in the PHOTO. A stage-11 candidate (``contrast.find``: a band bluer, or redder, than
   what is right above and right below it, over the width its row predicts) that passes stage 11's own two checks
   (``contrast.measure``: the orange part reads reddish; the barrel ends where its row says). Its row gives the distance,
   the distance gives the barrel: W wide, H tall, the stripe at its known height. That predicted box, with the rounded
   corners of ``detector.Outline``, is the OUTLINE. No candidate is skipped: no box exists yet.
2. ``fit``, ``check_runs``: the outline is checked against the colors. The mask of the WIDE color windows is laid over
   the outline's layout (``detector.outline_layout``: body color in the body rows, either color within half a stripe
   height of the stripe's two edges). It fits when (i) more barrel-colored pixels agree with the layout than clash with
   it (stripe color in the body-only rows clashes), (ii) the body-only rows hold the body color at all
   (``DetConfig.body_min``, the detector's own "the box holds the body color"), and (iii) the stripe is one barrel wide:
   where the stripe that runs through the outline is wider than one barrel (``DetConfig.body_width`` x W) and goes on
   past a side of the outline (by more than ``edge_tol`` of W), a neighbouring outline of the same color must begin
   there; else the outline sits across two barrels.
3. ``accept`` (part a): inside a fitting outline, a pixel the color step left unpainted takes its wide-window color
   where the layout says that color belongs. The patch around it may be as big as it likes (a hand, the wood desk, a
   neighbour of the same color): the outline cuts the barrel out of it. No pixel the color step painted is changed.
4. ``cuts`` (part b): between two neighbouring fitting outlines of the same body color at the same rows, the middle
   column between their stripe points is a boundary; stage 2 does not join pieces of stripe across it
   (``DetConfig.x_cuts``, read by ``_join_pieces``). So specks of two neighbours' stripes are never one stripe.

Then the version runs as it did (stages 1-10, stage 11, and its other pieces), on that mask and with those boundaries.

Numbers: none is new. Stage 11's ``ContrastConfig`` (unchanged), the wide windows of N10S1 (orange hue to 20, blue hue
from 95, blue S from 60), ``DetConfig.body_min`` (0.1), ``body_width`` (1.2), the edge tolerance (15 %, at least 4 px),
"more agree than clash" (a majority), gaps of 2 columns (as ``_body_columns``)."""
from __future__ import annotations

import dataclasses
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))

from barrels import contrast as cn, detector as det, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

WIDE = {"o_hi": 20, "b_lo": 95, "b_s": 60}          # the wide windows of N10S1 (2026-12-04), unchanged
_MODELS: dict = {}


def _arms():
    import versions as V
    return V._arms()


def wide_model(win: dict | None = None):
    key = tuple(sorted((win or WIDE).items()))
    if key not in _MODELS:
        _MODELS[key] = _arms().model_for(dict(key))
    return _MODELS[key]


def color_frame(frame, corrected: bool):
    """The picture the color step reads: the photo, or the corrected photo in a version with image correction."""
    if not corrected:
        return frame
    return pl.Frame.from_image(_arms().stack.corr.exposure_then_half_gray(np.asarray(frame.bgr)))


@dataclass
class Cut:
    """One outline: a stripe seen in the photo, and the barrel the geometry puts around it."""
    color: int                      # the barrel's body color
    x: int                          # the stripe's middle column
    row: int                        # ... and middle row
    box: tuple                      # the predicted barrel, ints: x0, top, x1, bottom
    strength: float
    stripe: tuple = (0.0, 0.0)      # the predicted stripe rows
    W: float = 0.0                  # the predicted width
    layout: np.ndarray | None = None    # detector.outline_layout of ``box`` (0 outside, the body color, -1 = either color)
    agree: int = 0
    clash: int = 0
    body_share: float = 0.0
    run: tuple | None = None        # the columns of the stripe that runs through the outline, in the wide colors (``stripe_run``)
    fits: bool = False
    why: str = ""                   # why it does not fit: "clash", "body", "stripe_runs_on"


def outlines(rgb: np.ndarray, cam, ccfg: cn.ContrastConfig) -> list[Cut]:
    """Step 1: every stage-11 candidate of the photo that passes ``contrast.measure``."""
    resp = cn.respond(rgb, cam, ccfg)
    cands = cn.find(rgb, cam, ccfg, resp=resp)
    if not cands:
        return []
    feat = cn.features(rgb, ccfg.feat_offset, ccfg.bright)
    out = []
    for c in cands:
        cn.measure(c, resp, feat, ccfg)
        if not c.info.get("reasons"):
            out.append(Cut(c.color, c.x, c.row, tuple(int(round(v)) for v in c.box), float(c.strength),
                           stripe=(float(c.stripe[0]), float(c.stripe[1])), W=float(c.width)))
    return out


def fit(o: Cut, wide: np.ndarray, cam, body_min: float) -> Cut:
    """Step 2: lay the wide-window mask over the outline's layout and count."""
    lay = det.outline_layout(Barrel(color=o.color, bbox=o.box, confidence=1.0), cam, wide.shape)
    other = BLUE if o.color == ORANGE else ORANGE
    body_rows, either = lay == o.color, lay == -1
    wb, ws = wide == o.color, wide == other
    o.layout = lay
    o.agree = int((wb & (body_rows | either)).sum() + (ws & either).sum())
    o.clash = int((ws & body_rows).sum())
    o.body_share = float((wb & body_rows).sum()) / max(1, int(body_rows.sum()))
    o.why = "clash" if o.agree <= o.clash else "body" if o.body_share < body_min else ""
    o.fits = not o.why
    return o


def stripe_run(o: Cut, wide: np.ndarray, max_gap: int = 2) -> tuple | None:
    """The columns (a, b) of the stripe that runs through the outline, in the wide colors. A column counts when it holds
    the stripe color in the outline's stripe rows AND the body color above them and below them, inside the outline's rows
    (the detector's sandwich: so a neighbour's body of the stripe's color does not count). The run starts from the
    counting columns inside the outline and is walked left and right while columns count (gaps of up to 2 columns, as
    ``detector._body_columns``). None: no column inside the outline counts."""
    h, w = wide.shape
    other = BLUE if o.color == ORANGE else ORANGE
    t, bt = max(0, o.box[1]), min(h, o.box[3])
    s0 = min(max(int(round(o.stripe[0])), t), bt - 1)
    s1 = min(max(int(round(o.stripe[1])), s0 + 1), bt)
    cols = (wide[s0:s1] == other).any(axis=0) & (wide[t:s0] == o.color).any(axis=0) & (wide[s1:bt] == o.color).any(axis=0)
    inside = np.flatnonzero(cols[max(0, o.box[0]):min(w, o.box[2])])
    if len(inside) == 0:
        return None
    a, b = max(0, o.box[0]) + int(inside[0]), max(0, o.box[0]) + int(inside[-1]) + 1
    gap, c = 0, a - 1
    while c >= 0 and gap <= max_gap:
        if cols[c]:
            a, gap = c, 0
        else:
            gap += 1
        c -= 1
    gap, c = 0, b
    while c < w and gap <= max_gap:
        if cols[c]:
            b, gap = c + 1, 0
        else:
            gap += 1
        c += 1
    return a, b


def check_runs(outs: list[Cut], wide: np.ndarray, dcfg) -> None:
    """Step 2, the third question: is the stripe as wide as ONE barrel? A stripe is as wide as its barrel. When the
    stripe that runs through an outline is wider than one barrel (``DetConfig.body_width`` x W, the detector's own limit)
    and goes on past a side of the outline by more than the edge tolerance (``edge_tol`` of W), the rest must be a
    neighbour's: an outline of the same body color at the same rows whose box begins there. With no such neighbour the
    outline is not this barrel's (it sits across two barrels): it does not fit, "stripe_runs_on"."""
    good = [o for o in outs if o.fits]
    for o in good:
        o.run = stripe_run(o, wide)
        if o.run is None or o.run[1] - o.run[0] <= dcfg.body_width * o.W:
            continue
        tol = det.edge_tol(dcfg, o.W)

        def neighbour(right: bool) -> bool:
            return any(n is not o and n.color == o.color and det.same_rows(o.box[1], o.box[3], n.box[1], n.box[3])
                       and ((n.x > o.x and n.box[0] <= o.box[2] + tol) if right else (n.x < o.x and n.box[2] >= o.box[0] - tol)) for n in good)
        if (o.box[0] - o.run[0] > tol and not neighbour(False)) or (o.run[1] - o.box[2] > tol and not neighbour(True)):
            o.why = "stripe_runs_on"
    for o in good:
        o.fits = not o.why


def accept(mask: np.ndarray, wide: np.ndarray, outs: list[Cut]) -> np.ndarray:
    """Step 3 (part a): the wide colors inside the fitting outlines, where the layout says they belong."""
    out = mask.copy()
    for o in outs:
        if not o.fits:
            continue
        other = BLUE if o.color == ORANGE else ORANGE
        add = (out == OTHER) & (((wide == o.color) & (o.layout != 0)) | ((wide == other) & (o.layout == -1)))
        out[add] = wide[add]
    return out


def cuts(outs: list[Cut], adjacent: bool = False) -> tuple:
    """Step 4 (part b): (column, top row, bottom row) between neighbouring fitting outlines of one body color that share
    rows (``detector.same_rows``), with no third such outline between them.

    ``adjacent=False`` (the first build, versions ``R3j_*`` and ``R3_*``): "no third outline OF THE SAME COLOR between",
    and the boundary holds for the stripes of both body colors. That is not what the plan says ("neighbouring"): two blue
    barrels with an orange barrel between them got a boundary through the orange barrel's stripe. ``adjacent=True``
    (versions ``R3k_*``, the fix): no fitting outline of ANY color between them, and the boundary holds only for
    stripes on that body color (a fourth entry, the body color, read by ``detector.find_stripes``)."""
    res = []
    good = sorted((o for o in outs if o.fits), key=lambda o: o.x)
    for i, a in enumerate(good):
        for b in good[i + 1:]:
            if a.color != b.color or not det.same_rows(a.box[1], a.box[3], b.box[1], b.box[3]):
                continue
            if any((adjacent or m.color == a.color) and a.x < m.x < b.x and det.same_rows(a.box[1], a.box[3], m.box[1], m.box[3])
                   and det.same_rows(b.box[1], b.box[3], m.box[1], m.box[3]) for m in good):
                continue
            c = ((a.x + b.x + 1) / 2, min(a.box[1], b.box[1]), max(a.box[3], b.box[3]))
            res.append(c + (a.color,) if adjacent else c)
    return tuple(res)


def fitted_outlines(frame, opt, cam, dcfg, ccfg, corrected: bool):
    """(the outlines of a frame, each fitted; the wide-window mask). The outlines are read from the ORIGINAL photo (as
    stage 11 reads it); the wide windows are laid on the picture the color step reads."""
    opt = {} if opt is True else dict(opt)
    outs = outlines(frame.rgb, cam, ccfg)
    if not outs:
        return outs, None
    wide = pl.segment(color_frame(frame, corrected), wide_model(opt.get("win")))[0]
    for o in outs:
        fit(o, wide, cam, dcfg.body_min)
    check_runs(outs, wide, dcfg)
    return outs, wide


def prepare(frame, opt, model, cam, dcfg, ccfg, seg, corrected: bool = False):
    """What ``arms.make`` calls for a spec with ``"cutout"``: (the color step with part a, the DetConfig with part b).
    ``opt``: True (both parts) or {"colors": bool, "cuts": bool}. ``seg``: the version's own color step, or None for
    today's. ``corrected``: the version's color step reads the corrected picture."""
    o = {} if opt is True else dict(opt)
    outs, wide = fitted_outlines(frame, opt, cam, dcfg, ccfg, corrected)
    if not any(c.fits for c in outs):
        return seg, dcfg                                  # no stripe seen: the version runs as it is
    base = seg if seg is not None else (lambda fr: pl.segment(fr, model)[0])
    seg2 = (lambda fr: accept(base(fr), wide, outs)) if o.get("colors", True) else seg
    d2 = dataclasses.replace(dcfg, x_cuts=cuts(outs, o.get("adjacent", False))) if o.get("cuts", True) else dcfg
    return seg2, d2


def for_spec(spec: dict, frame):
    """(outlines, wide mask, the version's color mask, its DetConfig with the cuts) of a version spec with ``"cutout"``:
    for looking and measuring, not for scoring."""
    A = _arms()
    dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    corrected = bool(spec.get("stack") and spec["stack"][0])
    opt = spec.get("cutout", True)
    o = {} if opt is True else dict(opt)
    outs, wide = fitted_outlines(frame, opt, A.CAM, dcfg, ccfg, corrected)
    base = A.color_mask({k: v for k, v in spec.items() if k != "cutout"}, frame)
    mask = accept(base, wide, outs) if (wide is not None and o.get("colors", True)) else base
    if o.get("cuts", True):
        dcfg = dataclasses.replace(dcfg, x_cuts=cuts(outs, o.get("adjacent", False)))
    return outs, wide, mask, dcfg
