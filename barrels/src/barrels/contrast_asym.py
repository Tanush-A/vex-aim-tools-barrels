"""EXPERIMENT L-f (2026-12-12, experiments/2026-12-12_lf_warm): the asymmetric sandwich. Off by default
(``ContrastConfig.x_asym``); nothing that runs by default calls this module.

Stage 11 asks the stripe band to differ from the body above AND from the body below by the same bar: its score is the
SMALLER of the two differences. Under a lamp from above the lower half of a barrel is in its own shadow; a dark pixel's
red-against-blue ratio is squeezed toward 0 (the ``+ 8`` in the channel), so the lower difference comes out small and
the shaded side refuses the barrel. The asymmetric sandwich asks one side to be clearly above the bar and lets the
other be weaker, as long as it has the same sign.

Per pixel, with a = the difference to the body above and b = to the body below (both signed so that positive = "the
stripe differs the way this barrel color's stripe does"), and only where a > 0 and b > 0:

    t = min(strong / x_asym_strong, weak / x_asym_weak)            strong, weak = max(a, b), min(a, b)
    (with x_asym_lower: strong = a, the upper side, and weak = b, the lower, shaded side)

and the score is ``strength_min * t``: a candidate is then found exactly as stage 11 finds its own (``contrast.find``:
half of the window passes ``margin``, the mean over the window reaches ``strength_min``). With x_asym_strong =
x_asym_weak = strength_min the score is stage 11's own.

``asym_pass`` runs LAST (after stage 11, and in a stacked version after the frame-edge rule and stage 12, so that stage
12 never learns colors from its boxes) and only adds boxes.
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from . import contrast as cn
from .io import BLUE, ORANGE, OTHER

SOURCE = "contrast_asym"            # Barrel.source of a box this pass added


# ---------------------------------------------------------------- the score

def side_differences(resp: cn.Response, cfg: cn.ContrastConfig = cn.ContrastConfig()) -> tuple[np.ndarray, np.ndarray]:
    """(upper - stripe, lower - stripe) per pixel, 0 where one of the three bands is unreadable (stage 11's own rule)."""
    S, U, L, valid = cn.band_means(resp.chan, resp.good, resp.rb, cfg)
    return np.where(valid, U - S, 0.0), np.where(valid, L - S, 0.0)


def asym_score(du: np.ndarray, dl: np.ndarray, strong: float, weak: float, lower: bool, k: float) -> np.ndarray:
    """The signed asymmetric score (see the note above): positive = an orange barrel's stripe, negative = a blue one's."""
    out = np.zeros_like(du)
    for sgn in (1.0, -1.0):
        a, b = sgn * du, sgn * dl
        both = (a > 0) & (b > 0)
        t = np.minimum(a / strong, b / weak) if lower else np.minimum(np.maximum(a, b) / strong, np.minimum(a, b) / weak)
        out = np.where(both, sgn * k * t, out)
    return out


def asym_response(resp: cn.Response, strong: float, weak: float, lower: bool, cfg: cn.ContrastConfig = cn.ContrastConfig(),
                  sides: tuple | None = None) -> cn.Response:
    """``resp`` with the asymmetric score in place of the sandwich, and the share and strength maps ``contrast.find``
    reads computed from it. ``sides``: ``side_differences(resp, cfg)`` when the caller has it already."""
    du, dl = sides if sides is not None else side_differences(resp, cfg)
    score = asym_score(du, dl, strong, weak, lower, cfg.strength_min)
    share, strength = {}, {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        s = np.maximum(sgn * score, 0.0)
        share[color] = cn._hmean((s > cfg.margin).astype(np.float64), resp.rb.half)
        strength[color] = cn._hmean(s, resp.rb.half)
    return replace(resp, score=score, share=share, strength=strength)


# ---------------------------------------------------------------- the pass (run last; it only adds boxes)

def candidates(rgb: np.ndarray, resp: cn.Response, boxes: list, cands: list, cam, cfg: cn.ContrastConfig) -> list[cn.Candidate]:
    """The candidates of the asymmetric sandwich that nothing has taken yet: found by ``contrast.find`` on the asymmetric
    score; not stage 11's own point (its strength and share pass stage 11's own test there); its stripe point in no box
    found so far and in no stage 11 candidate's predicted box (painted or refused)."""
    ra = asym_response(resp, cfg.x_asym_strong, cfg.x_asym_weak, cfg.x_asym_lower, cfg)
    out: list[cn.Candidate] = []
    for c in cn.find(rgb, cam, cfg, resp=ra):
        if resp.strength[c.color][c.row, c.x] >= cfg.strength_min and resp.share[c.color][c.row, c.x] >= cfg.width_share:
            continue
        if any(cn._inside(b.bbox, c.x, c.row) for b in boxes) or any(cn._inside(k.box, c.x, c.row) for k in cands):
            continue
        out.append(c)
    return out


def asym_pass(rgb: np.ndarray, painted: np.ndarray, boxes: list, cands: list, cam=None, det_cfg=None,
              cfg: cn.ContrastConfig = cn.ContrastConfig(), log: list | None = None) -> list:
    """``boxes`` plus the boxes of the asymmetric sandwich. ``painted``: the class mask so far (a copy of it is painted,
    only where it is still OTHER); ``cands``: stage 11's candidates. Each candidate goes through stage 11's own two
    checks (``contrast.measure``) and its own paint (``contrast.paint``); then stages 1-10 run once on the painted mask
    and at most ONE box per candidate is added: a box of the candidate's color that holds its stripe point, lies on no
    box found so far, and agrees best with the candidate's predicted box. No box of ``boxes`` is moved or dropped.
    ``log``: one dict per candidate, diagnostics only."""
    from . import counting as ct, detector as det, geometry as geo
    cam = cam if cam is not None else geo.AIM_4A8B6118_BOXFIT
    resp = cn.respond(rgb, cam, cfg)
    mine = candidates(rgb, resp, boxes, cands, cam, cfg)
    if not mine:
        return list(boxes)
    mask = np.asarray(painted).copy()
    free = mask == OTHER
    feat = cn.features(rgb, cfg.feat_offset, cfg.bright)
    for c in mine:
        cn.measure(c, resp, feat, cfg)
        c.info["painted"] = cn.paint(c, feat, resp.good, mask, cfg, free)
    if log is not None:
        log.extend({"stage": "contrast_asym", "color": c.color, "row": c.row, "x": c.x, "strength": round(c.strength, 3),
                    "reasons": list(c.info.get("reasons", [])), "painted": int(c.info.get("painted", 0))} for c in mine)
    kept = [c for c in mine if c.info.get("painted")]
    if not kept:
        return list(boxes)
    new = det.detect(mask, det_cfg if det_cfg is not None else det.DetConfig(), cam)
    out = list(boxes)
    for c in kept:
        fit = [b for b in new if b.color == c.color and cn._inside(b.bbox, c.x, c.row) and not any(ct.is_on(b, o) for o in out)]
        if fit:
            out.append(replace(max(fit, key=lambda b: det.box_iou(b.bbox, c.box)), source=SOURCE))
    return sorted(out, key=lambda b: b.bbox[0])
