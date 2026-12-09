"""R4, looking tools: what stage 11 did on one frame for one version (``trace``), the structure numbers of one
candidate (``cand_numbers``) and a picture of one case (``draw_case``). MEASURING ONLY: nothing here changes a box."""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import contrast as cn, counting as ct, detector as det, geometry as geo  # noqa: E402
from barrels.io import ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
D = cn.ContrastConfig()
COL = {1: (0, 140, 255), 2: (255, 120, 0)}


def runs_of(p) -> list[tuple[int, int]]:
    e = np.flatnonzero(np.diff(np.concatenate(([0], np.asarray(p).astype(np.int8), [0]))))
    return list(zip(e[::2].tolist(), e[1::2].tolist()))


@dataclasses.dataclass
class Trace:
    mask0: np.ndarray
    painted: np.ndarray
    b10: list
    cands: list
    run2: list
    new: list
    log: list
    resp: object            # the response with TODAY's numbers (share, strength over the whole window)
    valid: np.ndarray
    feat: np.ndarray


def trace(spec: dict, frame) -> Trace:
    """Stage 11 of a version on one frame, step by step (the version's color mask, its DetConfig, its ContrastConfig).
    The later stages of a stack (frame edge, stage 12) and the close-up yield are not in here."""
    A = V._arms()
    mask0 = A.color_mask(spec, frame)
    dcfg = dataclasses.replace(det.DetConfig(), **spec.get("det", {}))
    ccfg = dataclasses.replace(cn.ContrastConfig(), **spec.get("contrast", {}))
    b10 = det.detect(mask0, dcfg, CAM)
    rgb = frame.rgb
    painted, cands = cn.contrast_mask(rgb, mask0, CAM, ccfg, skip_boxes=tuple(b.bbox for b in b10))
    log: list = []
    run2 = det.detect(painted, dcfg, CAM, log) if any(c.info.get("painted") for c in cands) else list(b10)
    new = [b for b in run2 if not any(ct.is_on(b, o) for o in b10)]
    resp = cn.respond(rgb, CAM, D)
    valid = cn.band_means(resp.chan, resp.good, resp.rb, D)[3]
    feat = cn.features(rgb, D.feat_offset, D.bright)
    return Trace(mask0, painted, b10, cands, run2, new, log, resp, valid, feat)


def _dist(a, b, d):
    return None if a is None or b is None or not d else round(float(np.linalg.norm(a - b)) / d, 3)


def cand_numbers(c, t: Trace) -> dict:
    """The structure numbers of candidate ``c`` (see PREREG.md, Part 1)."""
    resp, mask0 = t.resp, t.mask0
    rb, y, x = resp.rb, c.row, c.x
    h, w = mask0.shape
    sgn = 1.0 if c.color == ORANGE else -1.0
    s = sgn * resp.score[y]
    p = s > D.margin
    half, W = int(rb.half[y]), float(rb.width[y])
    lo, hi = x - half, x + half + 1
    clo, chi = max(0, lo), min(w, hi)
    win = p[clo:chi]
    rs = [(a + clo, b + clo) for a, b in runs_of(win)]
    n_pass = int(win.sum())
    out = {"color": int(c.color), "x": int(x), "row": int(y), "W": round(W, 1), "share": round(float(resp.share[c.color][y, x]), 3),
           "s_all": round(float(resp.strength[c.color][y, x]), 3), "win": [int(lo), int(hi)], "n_pass": n_pass,
           "pass": "".join("#" if v else "." for v in p[clo:chi]), "painted": int(c.info.get("painted") or 0),
           "reasons": list(c.info.get("reasons") or []), "box": [round(float(v), 1) for v in c.box]}
    out["s_pass"] = round(float(s[clo:chi][win].mean()), 3) if n_pass else 0.0
    out["half"] = bool(out["s_all"] < D.strength_min)
    if not rs:
        return out
    a, b = max(rs, key=lambda r: r[1] - r[0])
    A_, B_ = a, b
    while A_ > 0 and p[A_ - 1]:
        A_ -= 1
    while B_ < w and p[B_]:
        B_ += 1
    fail = ~win
    cols = np.arange(clo, chi)
    in_b10 = np.array([any(cn._inside(o.bbox, cx, y) for o in t.b10) for cx in cols])
    val = t.valid[y, clo:chi]
    du, dl = sgn * (resp.U[y, clo:chi] - resp.S[y, clo:chi]), sgn * (resp.L[y, clo:chi] - resp.S[y, clo:chi])
    nf = max(1, int(fail.sum()) + (clo - lo) + (hi - chi))
    out.update({
        "n_runs": len(rs), "n_runs2": sum(1 for r in rs if r[1] - r[0] >= 2), "main_share": round((b - a) / max(1, n_pass), 3),
        "main_in_win": round((b - a) / (2 * half + 1), 3), "run": [int(A_), int(B_)], "run_w": round((B_ - A_) / W, 3),
        "at_lo": bool(a <= clo + 1), "at_hi": bool(b >= chi - 1),
        "run_mid_off": round(((A_ + B_ - 1) / 2 - x) / W, 3),
        "fail_out": round(((clo - lo) + (hi - chi)) / nf, 3), "fail_found": round(float((fail & in_b10).sum()) / nf, 3),
        "fail_unread": round(float((fail & ~val & ~in_b10).sum()) / nf, 3),
        "fail_up_only": round(float((fail & val & (du > D.margin) & (dl <= D.margin)).sum()) / nf, 3),
        "fail_low_only": round(float((fail & val & (dl > D.margin) & (du <= D.margin)).sum()) / nf, 3),
        "fail_neither": round(float((fail & val & (dl <= D.margin) & (du <= D.margin)).sum()) / nf, 3),
        "fail_weak": round(float((fail & val & (np.minimum(du, dl) > 0.5 * D.margin)).sum()) / nf, 3),
    })
    ca, cb = max(0, A_), min(w, B_)

    def body(r0, r1):
        return round(float((mask0[r0:r1, ca:cb] == c.color).mean()), 3) if r1 > r0 and cb > ca else 0.0
    out["body_up"], out["body_low"] = body(int(rb.u0[y]), int(rb.u1[y])), body(int(rb.l0[y]), int(rb.l1[y]))
    out["stripe_fix"] = round(float((mask0[int(rb.s0[y]):int(rb.s1[y]), ca:cb] == c.stripe_color).mean()), 3) if cb > ca else 0.0
    x0b, yt, x1b, yb = [int(round(v)) for v in c.box]
    bx = mask0[max(0, yt):max(0, yb), max(0, x0b):max(0, x1b)]
    out["box_body_fix"] = round(float((bx == c.color).mean()), 3) if bx.size else 0.0
    out["box_stripe_fix"] = round(float((bx == c.stripe_color).mean()), 3) if bx.size else 0.0
    # the ends of the run: a reason for the hidden part?
    info = c.info
    d = info.get("d")
    r0, r1 = int(rb.u0[y]), int(rb.l1[y])
    cellL = cn._cell(t.feat, resp.good, A_ - 0.3 * W, r0, A_ - 1, r1)
    cellR = cn._cell(t.feat, resp.good, B_ + 1, r0, B_ + 0.3 * W, r1)
    ar = info.get("around") or {}
    for side, cell, edge_col, beside in (("L", cellL, A_, range(A_ - 3, A_)), ("R", cellR, B_, range(B_, B_ + 3))):
        out[f"{side}_frame"] = bool(edge_col <= 1) if side == "L" else bool(edge_col >= w - 1)
        out[f"{side}_nearer"] = bool(any(cn._inside(o.bbox, cx, y) and o.bbox[3] > c.box[3] for o in t.b10 for cx in beside))
        out[f"{side}_anybox"] = bool(any(cn._inside(o.bbox, cx, y) for o in t.b10 for cx in beside))
        out[f"{side}_body"] = _dist(cell, info.get("body"), d)
        out[f"{side}_stripe"] = _dist(cell, info.get("stripe"), d)
        out[f"{side}_below"] = _dist(cell, ar.get("below"), d)
        out[f"{side}_above"] = _dist(cell, ar.get("above"), d)
    out["d"] = None if d is None else round(float(d), 3)
    out["orange_part"] = None if info.get("orange_part") is None else round(float(info["orange_part"]), 3)
    out["off"] = {k: (None if v is None else round(float(v), 3)) for k, v in (info.get("off") or {}).items()}
    return out


def box_numbers(b, c, t: Trace) -> dict:
    """The box stages 1-10 drew on the painted mask: its rule, flags, where the candidate's run sits in it, how strong
    the edge of the body is at each side (the feature difference across the side, in d), how much of it is painted."""
    rule = next((e.get("rule") for e in t.log if e.get("why") == "kept" and tuple(e.get("box", ())) == tuple(b.bbox)), None)
    x0, y0, x1, y1 = b.bbox
    out = {"bbox": [int(v) for v in b.bbox], "rule": rule or b.source, "flags": sorted(b.flags), "src": b.source}
    m = t.painted[y0:y1, x0:x1]
    out["fill"] = round(float(np.isin(m, (1, 2)).mean()), 3)
    out["fill_fix"] = round(float(np.isin(t.mask0[y0:y1, x0:x1], (1, 2)).mean()), 3)
    if c is None:
        return out
    W = c.width
    d = c.info.get("d")
    out["w_rel"] = round((x1 - x0) / W, 3)
    hgt = y1 - y0
    ra, rb_ = y0 + 0.15 * hgt, y1 - 0.1 * hgt
    for side, xe in (("L", x0), ("R", x1)):
        if side == "L":
            ins = cn._cell(t.feat, t.resp.good, xe, ra, xe + 0.2 * W, rb_)
            outs = cn._cell(t.feat, t.resp.good, xe - 0.2 * W, ra, xe - 1, rb_)
        else:
            ins = cn._cell(t.feat, t.resp.good, xe - 0.2 * W, ra, xe, rb_)
            outs = cn._cell(t.feat, t.resp.good, xe + 1, ra, xe + 0.2 * W, rb_)
        out[f"edge_{side}"] = _dist(ins, outs, d)
        out[f"in_{side}_body"] = _dist(ins, c.info.get("body"), d)
        out[f"out_{side}_body"] = _dist(outs, c.info.get("body"), d)
    return out


def _mask_img(m):
    v = np.full(m.shape + (3,), 40, np.uint8)
    v[m == 1] = COL[1]
    v[m == 2] = COL[2]
    return v


def draw_case(frame, t: Trace, c, box, gts, title: str, k: int = 3, size: int = 110) -> np.ndarray:
    """One picture: the photo (true barrels thin white, boxes of stages 1-10 gray, the candidate's predicted box pale
    yellow, the new box green, the window as a bar on the stripe row: green passes, red fails), the color mask before
    stage 11, the mask after (the new box white)."""
    bgr = np.asarray(frame.bgr)
    h, w = bgr.shape[:2]
    if c is not None:
        cx, cy = c.x, int((c.box[1] + c.box[3]) / 2)
        size = int(max(size, 1.1 * c.width))
    else:
        cx, cy = int((box[0] + box[2]) / 2), int((box[1] + box[3]) / 2)
        size = int(max(size, 0.9 * (box[2] - box[0])))
    k = k if size <= 130 else 2
    xa, ya = cx - size, cy - size
    pad = size + 2

    def crop(img):
        big = cv2.copyMakeBorder(img, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0))
        y0, x0 = max(0, ya + pad), max(0, xa + pad)
        out = np.zeros((2 * size, 2 * size, 3), np.uint8)
        part = big[y0:y0 + 2 * size, x0:x0 + 2 * size]
        out[:part.shape[0], :part.shape[1]] = part
        return out

    def P(x, y):
        return int(round((x - xa) * k)), int(round((y - ya) * k))

    panels = []
    for i, img in enumerate((bgr, _mask_img(t.mask0), _mask_img(t.painted))):
        im = cv2.resize(crop(img), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC if i == 0 else cv2.INTER_NEAREST)
        if i == 0:
            for g in gts:
                cv2.rectangle(im, P(*g.bbox[:2]), P(*g.bbox[2:]), (255, 255, 255), 1)
            for o in t.b10:
                cv2.rectangle(im, P(*o.bbox[:2]), P(*o.bbox[2:]), (160, 160, 160), 1)
        if c is not None and i in (0, 2):
            cv2.rectangle(im, P(c.box[0], c.box[1]), P(c.box[2], c.box[3]), (200, 200, 200) if i else (120, 255, 255), 1)
        if box is not None and i in (0, 2):
            cv2.rectangle(im, P(*box[:2]), P(*box[2:]), (0, 255, 0) if i == 0 else (255, 255, 255), 2)
        if c is not None and i == 0:
            sgn = 1.0 if c.color == ORANGE else -1.0
            half = int(t.resp.rb.half[c.row])
            for x in range(max(0, c.x - half), min(w, c.x + half + 1)):
                ok = sgn * t.resp.score[c.row, x] > D.margin
                cv2.line(im, P(x, c.row + 0.5), P(x + 1, c.row + 0.5), (0, 255, 0) if ok else (0, 0, 255), 2)
            for x in (c.x - half, c.x + half + 1):
                cv2.line(im, P(x, c.row - 2), P(x, c.row + 3), (255, 255, 255), 1)
        panels.append(im)
    row = np.hstack(panels)
    bar = np.zeros((34, row.shape[1], 3), np.uint8)
    for j, line in enumerate(title.split("\n")[:2]):
        cv2.putText(bar, line, (4, 13 + 16 * j), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
    return np.vstack([bar, row])
