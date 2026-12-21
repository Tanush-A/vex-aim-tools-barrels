#!/usr/bin/env python3
"""M6: every route to a box on Dave's orange barrel, and where each one stops. LOOKING ONLY.

    python routes.py            # writes results/2026-12-20_m6_dave_orange/dave_readout.md (+ .json, + pictures, not committed)

Dave's two frames (``~/Downloads/robot_snap0.png``, ``robot_snap2.png``) are read; nothing is fitted, chosen or
thresholded on them, no detector is changed and no version is made. The barrels are pointed at by eye (``BARRELS``: a
box and a rectangle inside each part, typed from ``look.py``'s print-out). They are not labels.

What it reads, per frame:

1. The parts: median R, G, B, hue, saturation, brightness and stage 11's channel of each part, and the share of it each
   color rule paints (the fixed colors, the wider windows per pixel, both again on the corrected picture).
2. Each version (Current, No-correction, With-correction), run as it is with taps on its own functions (``Taps``): every
   pass of stages 1 to 10 (the mask it read, its reason log, its boxes), stage 11's candidates, the frame-edge and
   one-sided candidates, the body proposer's rows, stage 12's notes and paint, the patch rule's notes. A tap calls the
   real function and keeps what it returned; the boxes are the version's own.
3. Stage 11 at the barrel: the bands its rows predict against the rows the parts really have, each side on its own.
4. WHAT-IFS, each one an input changed by hand to see which input the route is waiting for (never a setting):
   the mask with the stripe, the lower body or the lid painted by eye, or the hand taken off; stage 11 with its floor
   lowered to this barrel's own strength; the stripe against the upper body alone on every row; the asymmetric
   sandwich of L-f; a smaller offset in the channel; a camera whose tilt fits this barrel's rows.
"""
from __future__ import annotations

import json
import sys
from dataclasses import replace
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m6_dave_orange"
sys.path.insert(0, str(ROOT / "experiments" / "versions"))
import versions as V  # noqa: E402

from barrels import bodytable as bt, contrast as cn, contrast_asym as ca, counting as ct, detector as det  # noqa: E402
from barrels import geometry as geo, pipeline as pl, stage12 as s12  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
VERSIONS = ("Current", "No-correction", "With-correction")
NAME = {ORANGE: "orange", BLUE: "blue", OTHER: "none"}
WIDE = {"o_hi": 20, "b_lo": 95, "b_s": 60}          # With-correction's wider windows (specs/N2.json)

# By eye, from look.py's print-out (2026-12-20). NOT labels: never scored, never used to set a number.
# box = (x0, y0, x1, y1); parts = name -> (x0, y0, x1, y1, the color the part should be painted, or None)
BARRELS = {
    "robot_snap2": {
        "orange": {"color": ORANGE, "box": (228, 198, 408, 410), "rows": {"top": 198, "lid_near": 256, "stripe_top": 331, "stripe_bottom": 368, "bottom": 410},
                   "parts": {"hand above": (290, 156, 350, 194, None), "lid": (250, 204, 380, 252, ORANGE), "upper": (240, 264, 395, 324, ORANGE),
                             "stripe": (250, 336, 380, 364, BLUE), "lower": (285, 374, 360, 400, ORANGE), "table below": (260, 418, 380, 440, None)}},
        "blue": {"color": BLUE, "box": (18, 198, 205, 395), "rows": {"top": 200, "lid_near": 240, "stripe_top": 308, "stripe_bottom": 348, "bottom": 392},
                 "parts": {"hand above": (80, 156, 140, 192, None), "lid": (50, 206, 160, 236, BLUE), "upper": (40, 246, 150, 298, BLUE),
                           "stripe": (40, 314, 160, 342, ORANGE), "lower": (60, 356, 150, 386, BLUE), "table below": (60, 400, 150, 430, None)}},
    },
    "robot_snap0": {
        "orange": {"color": ORANGE, "box": (212, 226, 438, 480), "rows": {"top": 226, "lid_near": 298, "stripe_top": 412, "stripe_bottom": 460},
                   "parts": {"lid": (245, 232, 395, 292, ORANGE), "upper": (225, 320, 425, 402, ORANGE), "stripe": (245, 418, 395, 454, BLUE),
                             "lower": (260, 464, 385, 480, ORANGE)}},
    },
}
MAIN = ("robot_snap2", "orange")


def gt(b: dict) -> Barrel:
    return Barrel(color=b["color"], bbox=b["box"], source="by eye")


def fmt_box(b) -> str:
    return f"{NAME[b.color]} {tuple(int(v) for v in b.bbox)} {b.source}" + (f" {sorted(b.flags)}" if b.flags else "")


def r2(v):
    return None if v is None else round(float(v), 2)


# ---------------------------------------------------------------- the taps

class Taps:
    """While open, a version's own functions are followed: each tap calls the real function and keeps what it returned."""

    def __init__(self):
        self.passes, self.cmasks, self.finds, self.props, self.paints12, self.runs12, self.sized = [], [], [], [], [], [], []

    def __enter__(self):
        A = V._arms()
        self._real = {"detect": det.detect, "cmask": cn.contrast_mask, "find": cn.find, "propose": bt.propose, "paint_feat": s12.paint_feat,
                      "run12": s12.Stage12.run, "sized": A.colorx.sized}
        R, me = self._real, self

        def who(depth: int = 2) -> str:
            f = sys._getframe(depth)
            return f"{Path(f.f_code.co_filename).stem}.{f.f_code.co_name}"

        def detect(mask, cfg=det.DetConfig(), cam=CAM, log=None):
            mine = [] if log is None else log
            out = R["detect"](mask, cfg, cam, mine)
            me.passes.append({"caller": who(), "mask": np.asarray(mask).copy(), "log": list(mine), "boxes": list(out), "cfg": cfg})
            return out

        def cmask(*a, **k):
            out, cands = R["cmask"](*a, **k)
            me.cmasks.append({"caller": who(), "mask": np.asarray(out).copy(), "cands": cands})
            return out, cands

        def find(*a, **k):
            out = R["find"](*a, **k)
            me.finds.append({"caller": who(), "cands": out, "cfg": a[2] if len(a) > 2 else k.get("cfg")})
            return out

        def propose(*a, **k):
            rows = k.get("log") if k.get("log") is not None else []
            k["log"] = rows
            out = R["propose"](*a, **k)
            me.props.append({"rows": rows, "in": list(a[2]), "out": list(out)})
            return out

        def paint_feat(frame, b, cfg, info):
            out = R["paint_feat"](frame, b, cfg, info)
            me.paints12.append({"paint": None if out is None else out.copy(), "info": info})
            return out

        def run12(self_, frame, b=None):
            res = R["run12"](self_, frame, b)
            me.runs12.append({"info": {k: v for k, v in res.info.items() if not k.startswith("_")}, "new": None if res.new_paint is None else res.new_paint.copy(),
                              "mask": None if res.mask is None else res.mask.copy(), "added": list(res.added), "base": list(res.base.boxes)})
            return res

        def sized(*a, **k):
            rows = k.get("log") if k.get("log") is not None else []
            k["log"] = rows
            out = R["sized"](*a, **k)
            me.sized.append({"rows": rows, "mask": out.copy()})
            return out
        det.detect, cn.contrast_mask, cn.find, bt.propose, s12.paint_feat, s12.Stage12.run, A.colorx.sized = detect, cmask, find, propose, paint_feat, run12, sized
        return self

    def __exit__(self, *exc):
        A, R = V._arms(), self._real
        det.detect, cn.contrast_mask, cn.find, bt.propose, s12.paint_feat, s12.Stage12.run, A.colorx.sized = (
            R["detect"], R["cmask"], R["find"], R["propose"], R["paint_feat"], R["run12"], R["sized"])
        return False


def run_version(name: str, frame):
    d = V.make(name)
    with Taps() as t:
        boxes = list(d.still([frame])) if getattr(d, "still", None) else list(d(frame))
    plain = V.make(name)
    again = list(plain.still([frame])) if getattr(plain, "still", None) else list(plain(frame))
    same = sorted((b.color, tuple(b.bbox)) for b in boxes) == sorted((b.color, tuple(b.bbox)) for b in again)
    return boxes, t, same


# ---------------------------------------------------------------- reading a part

def hsv_of(frame) -> np.ndarray:
    return cv2.cvtColor(np.ascontiguousarray(frame.bgr), cv2.COLOR_BGR2HSV).astype(float)


def part_read(frame, rect) -> dict:
    x0, y0, x1, y1 = rect[:4]
    sl = (slice(y0, y1), slice(x0, x1))
    rgb = np.asarray(frame.rgb).astype(float)[sl]
    hsv = hsv_of(frame)[sl]
    q = cn.channel(frame.rgb, CFG.offset)[sl]
    return {"rgb": [int(np.median(rgb[..., i])) for i in range(3)], "hsv": [int(np.median(hsv[..., i])) for i in range(3)], "q": r2(np.median(q)),
            "dark": r2((np.asarray(frame.rgb)[sl].max(-1) < CFG.v_min).mean())}


def share(mask, rect, color) -> float:
    x0, y0, x1, y1 = rect[:4]
    return float((mask[y0:y1, x0:x1] == color).mean())


def shares_line(mask, parts: dict) -> str:
    return "; ".join(f"{k} {100 * share(mask, r, ORANGE):.0f} / {100 * share(mask, r, BLUE):.0f}" for k, r in parts.items())


def on_box(bbox, box) -> bool:
    """A log entry is "on the barrel" when half of the smaller box lies in the other (``counting.is_on``), or when it
    covers a quarter of the barrel's by-eye box (a piece of the hand's blob that holds part of the barrel)."""
    a, b = tuple(int(v) for v in bbox), tuple(box)
    iw, ih = max(0, min(a[2], b[2]) - max(a[0], b[0])), max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return ct.on_share(a, b) >= ct.ON_SHARE or iw * ih >= 0.25 * (b[2] - b[0]) * (b[3] - b[1])


def log_on(log: list, box) -> list[str]:
    """The reason-log entries on the barrel, one line per (stage, reason): how many, and the widest one with its numbers."""
    groups: dict = {}
    for e in log:
        if "bbox" in e and on_box(e["bbox"], box):
            groups.setdefault((e["stage"], e["why"], e.get("body")), []).append(e)
    out = []
    for (stage, why, body), es in groups.items():
        e = max(es, key=lambda e: (e["bbox"][2] - e["bbox"][0]) * (e["bbox"][3] - e["bbox"][1]))
        extra = {k: (round(v, 1) if isinstance(v, float) else v) for k, v in e.items() if k not in ("stage", "why", "bbox", "body")}
        out.append(f"`{stage}/{why}`" + (f" (body read as {NAME.get(body, body)})" if body else "") + f" x {len(es)}, e.g. {e['bbox']}"
                   + (f" {extra}" if extra else ""))
    return out


def cand_line(c) -> str:
    i = c.info or {}
    bits = [f"{NAME[c.color]} at row {c.row}, column {c.x}: strength {c.strength:.2f}, share {c.share:.2f}"]
    if i.get("oneside"):
        bits.append("one-sided")
    if "reasons" in i:
        bits.append("refused: " + "+".join(i["reasons"]) if i["reasons"] else
                    f"painted {int(i['painted'])} px" if "painted" in i else "passes stage 11's two checks")
    if i.get("orange_part") is not None:
        bits.append(f"orange part {i['orange_part']:.2f}")
    if i.get("off"):
        bits.append("around the box, in d: " + ", ".join(f"{k} {r2(v)}" for k, v in i["off"].items()))
    return "; ".join(bits)


# ---------------------------------------------------------------- stage 11 at a barrel

def sides(resp, color):
    du, dl = ca.side_differences(resp, CFG)
    sg = 1.0 if color == ORANGE else -1.0
    return cn._hmean(np.maximum(sg * du, 0.0), resp.rb.half), cn._hmean(np.maximum(sg * dl, 0.0), resp.rb.half)


def best_point(resp, color, box, need_share: bool = True):
    x0, y0, x1, y1 = box
    h, w = resp.good.shape
    st = resp.strength[color][max(0, y0):min(h, y1), max(0, x0):min(w, x1)]
    sh = resp.share[color][max(0, y0):min(h, y1), max(0, x0):min(w, x1)]
    z = np.where(sh >= CFG.width_share, st, -1.0) if need_share else st
    i, j = np.unravel_index(int(np.argmax(z)), z.shape)
    return max(0, y0) + int(i), max(0, x0) + int(j), float(z[i, j]), float(sh.max())


def stage11_at(frame, b: dict, cam=CAM, cfg=CFG) -> tuple[list[str], dict]:
    color, box, rows = b["color"], b["box"], b["rows"]
    rgb = frame.rgb
    resp = cn.respond(rgb, cam, cfg)
    rb = resp.rb
    up, low = sides(resp, color)
    y, x, st, shmax = best_point(resp, color, box)
    out = [f"Best point in the box where the width share passes: row {y}, column {x}, strength {st:.2f} (floor {cfg.strength_min}); "
           f"the largest share anywhere in the box {shmax:.2f} (needs {cfg.width_share}). There, over the window: upper side {up[y, x]:.2f}, lower side {low[y, x]:.2f}."]
    cx = (box[0] + box[2]) // 2
    out += ["", f"Down the middle column ({cx}); the bands are the rows the geometry gives for a stripe middle on that row; U, S, L the band means in that column; "
            "upper and lower side, share and strength over the window:", "",
            "| stripe middle row | predicted top, stripe, bottom, width | upper band | stripe band | lower band | U | S | L | upper side | lower side | share | strength |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    real_mid = (rows["stripe_top"] + rows["stripe_bottom"]) // 2
    ys = sorted(set(list(range(real_mid - 40, real_mid + 41, 10)) + [y, real_mid]))
    for yy in ys:
        if not (0 <= yy < rgb.shape[0]):
            continue
        if not rb.ok[yy]:
            out.append(f"| {yy} | not read (a band is cut by the frame, or no barrel can stand there) | | | | | | | | | | |")
            continue
        sg = 1.0 if color == ORANGE else -1.0
        out.append(f"| {yy}{' (best)' if yy == y else ''}{' (real middle)' if yy == real_mid else ''} | {rb.top[yy]:.0f}, {rb.s_top[yy]:.0f} to {rb.s_bot[yy]:.0f}, {rb.bottom[yy]:.0f}, {rb.width[yy]:.0f} | "
                   f"{rb.u0[yy]} to {rb.u1[yy]} | {rb.s0[yy]} to {rb.s1[yy]} | {rb.l0[yy]} to {rb.l1[yy]} | {resp.U[yy, cx]:.2f} | {resp.S[yy, cx]:.2f} | {resp.L[yy, cx]:.2f} | "
                   f"{up[yy, cx]:.2f} | {low[yy, cx]:.2f} | {resp.share[color][yy, cx]:.2f} | {sg * 0 + resp.strength[color][yy, cx]:.2f} |")
    return out, {"row": y, "x": x, "strength": st, "share_max": shmax, "up": float(up[y, x]), "low": float(low[y, x]), "resp": resp}


def free_sides(frame, b: dict) -> list[str]:
    """The two sides with the bands laid on the parts as they really are (the by-eye rectangles), for a few offsets."""
    p = b["parts"]
    rgb = np.asarray(frame.rgb).astype(float)
    out = ["| offset in the channel | upper | stripe | lower | upper - stripe | lower - stripe |", "|---|---|---|---|---|---|"]
    for off in (8.0, 4.0, 1.0):
        v = {}
        for k in ("upper", "stripe", "lower"):
            x0, y0, x1, y1 = p[k][:4]
            px = rgb[y0:y1, x0:x1]
            v[k] = float(np.median(np.log((px[..., 0] + off) / (px[..., 2] + off))))
        out.append(f"| {off:g} | {v['upper']:.2f} | {v['stripe']:.2f} | {v['lower']:.2f} | {v['upper'] - v['stripe']:.2f} | {v['lower'] - v['stripe']:.2f} |")
    return out


def fit_camera(rows: dict, width: float) -> tuple:
    """LOOKING ONLY: the tilt (f and the camera height kept) and the distance whose predicted rows are nearest this barrel's."""
    best = None
    for tilt in np.arange(15.0, 35.01, 0.05):
        cam = CAM.with_(tilt_deg=float(tilt))
        for d in np.arange(30.0, 120.0, 0.25):
            try:
                r = cam.barrel_rows(float(d))
                pred = {"top": r.top, "lid_near": cam.point_row(float(d) - geo._END_R, geo.BARREL_HEIGHT_MM), "stripe_top": r.stripe_top,
                        "stripe_bottom": r.stripe_bottom, "bottom": r.bottom}
            except ValueError:
                continue
            e = sum(abs(pred[k] - rows[k]) for k in rows)
            if best is None or e < best[0]:
                best = (e, float(tilt), float(d), pred, r.width_px)
    return best


# ---------------------------------------------------------------- the what-ifs on the mask

def hand_blob(mask, b: dict):
    """The blob of the fixed colors that holds the middle of the barrel's upper body."""
    x0, y0, x1, y1 = b["parts"]["upper"][:4]
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    for blob in det.find_blobs(mask):
        if blob.pixels[cy, cx]:
            return blob
    return None


def bridge(mask, b: dict) -> str:
    """How strongly the hand and the upper body hang together: the smallest erosion that parts them."""
    union = np.isin(mask, (ORANGE, BLUE)).astype(np.uint8)
    hx0, hy0, hx1, hy1 = b["parts"]["hand above"][:4]
    ux0, uy0, ux1, uy1 = b["parts"]["upper"][:4]
    for k in range(0, 40):
        m = union if k == 0 else cv2.erode(union, np.ones((2 * k + 1, 2 * k + 1), np.uint8))
        n, lab = cv2.connectedComponents(m, connectivity=8)
        hand = set(np.unique(lab[hy0:hy1, hx0:hx1])) - {0}
        body = set(np.unique(lab[uy0:uy1, ux0:ux1])) - {0}
        if not hand or not body:
            return f"after taking {k} px off every edge one of the two is gone before they part"
        if not (hand & body):
            return f"they part after {k} px are taken off every edge (a bridge about {2 * k} px wide)" if k else "they are not one blob"
    return "they do not part within 40 px"


def by_eye_paint(frame, b: dict) -> dict:
    """The barrel's parts as pixel sets, from the picture: inside the by-eye box, orange where the channel reads over
    0.3, split at the lid's near edge and at the stripe; the stripe = the rest of the stripe's rows."""
    h, w = frame.shape
    x0, y0, x1, y1 = b["box"]
    r = b["rows"]
    q = cn.channel(frame.rgb, CFG.offset)
    inbox = np.zeros((h, w), bool)
    inbox[y0:y1, x0:x1] = True
    rows = np.arange(h)[:, None]
    orangeish = inbox & (q > 0.3)
    mid = (r["stripe_top"] + r["stripe_bottom"]) / 2
    return {"lid": orangeish & (rows < r["lid_near"]), "upper": orangeish & (rows >= r["lid_near"]) & (rows < mid), "lower": orangeish & (rows >= mid),
            "stripe": inbox & (rows >= r["stripe_top"]) & (rows < r["stripe_bottom"]) & (q <= 0.3)}


def mask_whatifs(frame, b: dict, fixed) -> list[str]:
    g = gt(b)
    px = by_eye_paint(frame, b)
    blob = hand_blob(fixed, b)
    x0, y0, x1, y1 = b["box"]
    outside = np.ones(fixed.shape, bool)
    outside[y0:y1, x0:x1] = False
    out = ["| stripe painted blue | lower body painted orange | lid painted orange | hand taken off | boxes on the barrel (overlap with the by-eye box) | else, what the reason log says there |",
           "|---|---|---|---|---|---|"]
    for hand in (False, True):
        for lid in (False, True):
            for lower in (False, True):
                for stripe in (False, True):
                    m = fixed.copy()
                    if hand and blob is not None:
                        m[blob.pixels & outside] = OTHER
                    if stripe:
                        m[px["stripe"]] = BLUE
                    if lower:
                        m[px["lower"] & (m == OTHER)] = ORANGE
                    if lid:
                        m[px["lid"] & (m == OTHER)] = ORANGE
                    log: list = []
                    boxes = det.detect(m, det.DetConfig(), CAM, log)
                    on = [x for x in boxes if ct.is_on(x, g)]
                    yes = lambda v: "yes" if v else "no"            # noqa: E731
                    kept = [e for e in log if e.get("why") == "kept" and "box" in e and on_box(e["box"], b["box"])]
                    rule = "; ".join(sorted({f"{e['stage']} ({e.get('rule', '')})" for e in kept}))
                    out.append(f"| {yes(stripe)} | {yes(lower)} | {yes(lid)} | {yes(hand)} | "
                               + ("; ".join(f"{fmt_box(x)}, overlap {det.box_iou(x.bbox, g.bbox):.2f}" for x in on) + (f" [{rule}]" if rule else "") if on else "none")
                               + " | " + ("" if on else "; ".join(log_on(log, b["box"])[:6])) + " |")
    return out


# ---------------------------------------------------------------- the what-ifs on stage 11

def after_paint(frame, fixed, c, resp, feat, b: dict, cfg=CFG, force: bool = False) -> list[str]:
    """Paint one candidate into a copy of the fixed colors' mask (``force``: even when a check refuses it) and run
    stages 1 to 10: what is painted of each part, and the boxes on the barrel."""
    g = gt(b)
    m = fixed.copy()
    free = m == OTHER
    keep = list(c.info.get("reasons", []))
    if force:
        c.info["reasons"] = []
    n = cn.paint(c, feat, resp.good, m, cfg, free)
    c.info["reasons"] = keep
    if not n:
        return ["Nothing painted."]
    log: list = []
    boxes = det.detect(m, det.DetConfig(), CAM, log)
    on = [x for x in boxes if ct.is_on(x, g)]
    near = [x for x in boxes if x not in on and det.box_iou(x.bbox, g.bbox) > 0]
    out = [f"Painted {n} px{' (the checks set aside)' if force and keep else ''}. Parts painted after it, orange / blue %: {shares_line(m, b['parts'])}.",
           "Stages 1 to 10 on that mask: " + ("; ".join(f"{fmt_box(x)}, overlap with the by-eye box {det.box_iou(x.bbox, g.bbox):.2f}" for x in on) if on
                                             else "no box on the barrel. Reason log there: " + "; ".join(log_on(log, b["box"])[:8]))
           + (" Boxes that touch the by-eye box without being on it: " + "; ".join(f"{fmt_box(x)}, overlap {det.box_iou(x.bbox, g.bbox):.2f}" for x in near) + "." if near else "")]
    return out


def stage1_on_blob(fixed, b: dict) -> list[str]:
    """What stage 1 says of the pieces cut from the blob that holds the upper body, with and without the horizon clip."""
    ux0, uy0, ux1, uy1 = b["parts"]["upper"][:4]
    out = []
    for clip, who in ((False, "Current (no horizon clip)"), (True, "No-correction and With-correction (rows above the horizon cleared)")):
        cfg = replace(det.DetConfig(), x_horizon_clip=1.0 if clip else 0.0)
        m = fixed.copy()
        if clip:
            m[:det._horizon_rows(CAM)] = 0
        log: list = []
        kept = det.find_pieces(m, CAM, cfg, log)
        # by columns only: a refused piece is logged with the bottom row its top row predicts, which may lie far above the body
        rows = [e for e in log if e["stage"] == "piece" and min(e["bbox"][2], ux1) - max(e["bbox"][0], ux0) >= 0.5 * (ux1 - ux0) and e["bbox"][1] < uy1]
        got = [p.barrel for p in kept if min(p.barrel.bbox[2], ux1) > max(p.barrel.bbox[0], ux0) and min(p.barrel.bbox[3], uy1) > max(p.barrel.bbox[1], uy0)]
        out.append(f"- {who}: " + ("; ".join(f"the piece in columns {e['bbox'][0]} to {e['bbox'][2]}, top row {e['bbox'][1]}, is refused `{e['why']}`"
                                             + (f" (one barrel with its base on the row that top row predicts, {e['bbox'][3]}, is {e['expected_w']:.1f} px wide)" if "expected_w" in e else "")
                                             for e in rows) or "no piece refused")
                   + (". Pieces kept for stage 4: " + "; ".join(str(tuple(p.bbox)) for p in got) if got else ". No piece kept for stage 4") + ".")
    return out


def color_whatifs(frame, b: dict) -> list[str]:
    """Which orange window would paint the lit lid and the shadowed lower body, per pixel, and what else it paints."""
    A = V._arms()
    out = ["| orange hue up to | orange saturation from | lid | upper | lower | hand above | orange px in the whole frame |", "|---|---|---|---|---|---|---|"]
    for hi in (13, 16, 20):
        for s in (140, 120, 100, 80):
            m = pl.segment(frame, A.model_for({"o_hi": hi, "o_s": s}))[0]
            p = b["parts"]
            out.append(f"| {hi} | {s} | " + " | ".join(f"{100 * share(m, p[k], ORANGE):.0f} %" for k in ("lid", "upper", "lower", "hand above")) + f" | {int((m == ORANGE).sum())} |")
    return out


def stage11_whatifs(frame, b: dict, fixed, s11: dict) -> list[str]:
    rgb, box, color = frame.rgb, b["box"], b["color"]
    resp = s11["resp"]
    feat = cn.features(rgb, CFG.feat_offset, CFG.bright)
    out = []
    # (a) the floor lowered to this barrel's own strength
    floor = max(0.01, s11["strength"] - 0.005)
    cl = replace(CFG, strength_min=floor)
    cands = cn.find(rgb, CAM, cl, resp=resp, limit=200)
    mine = [c for c in cands if c.color == color and cn._inside(box, c.x, c.row)]
    out += [f"**(a) Stage 11's floor lowered to this barrel's own strength ({floor:.2f} in place of {CFG.strength_min}).** For looking: it shows what the rest of the chain "
            f"would do with the candidate. At that floor the frame has {len(cands)} candidates ({len(cn.find(rgb, CAM, CFG, resp=resp))} at 1.15); on the barrel: {len(mine)}.", ""]
    for c in mine[:2]:
        cn.measure(c, resp, feat, CFG)
        i = c.info
        out += [f"- {cand_line(c)}. Predicted box {tuple(round(v) for v in c.box)}, stripe rows {c.stripe[0]:.0f} to {c.stripe[1]:.0f}. "
                f"Channel: upper {r2(i.get('chan_upper'))}, stripe {r2(i.get('chan_stripe'))}, lower {r2(i.get('chan_lower'))}; d {r2(i.get('d'))}.",
                "  - " + " ".join(after_paint(frame, fixed, c, resp, feat, b, force=True))]
    # (b) the stripe against the upper body alone, on every row
    rb = resp.rb
    rb1 = replace(rb, l0=rb.u0, l1=rb.u1)
    r1 = cn.respond(rgb, CAM, CFG, rb=rb1)
    c1 = cn.find(rgb, CAM, CFG, resp=r1, limit=200)
    mine = [c for c in c1 if c.color == color and cn._inside(box, c.x, c.row)]
    y, x, st, shmax = best_point(r1, color, box)
    out += ["", f"**(b) The stripe against the upper body alone (the one-sided reading of L-c, allowed on every row instead of the frame-cut rows only).** "
            f"Best point on the barrel: row {y}, column {x}, strength {st:.2f} (floor {CFG.strength_min}). The frame then has {len(c1)} one-sided candidates; on the barrel: {len(mine)}.", ""]
    for c in mine[:2]:
        cn.measure(c, r1, feat, CFG)
        out += [f"- {cand_line(c)}. Predicted box {tuple(round(v) for v in c.box)}.", "  - " + " ".join(after_paint(frame, fixed, c, r1, feat, b, force=True))]
    # (c) the asymmetric sandwich of L-f
    out += ["", "**(c) The asymmetric sandwich of L-f** (upper side at 1.15, the lower side at a weaker bar, the weak side must be the lower one), through `pipeline.detect_frame`:", "",
            "| lower side's bar | asymmetric candidates in the frame | on the barrel | boxes on the barrel |", "|---|---|---|---|"]
    g = gt(b)
    for weak in (0.95, 0.8, 0.65, 0.5, 0.45, 0.4, 0.35, 0.2):
        ca_cfg = replace(CFG, x_asym=True, x_asym_strong=CFG.strength_min, x_asym_weak=weak, x_asym_lower=True)
        log: list = []
        boxes = pl.detect_frame(frame, contrast_cfg=ca_cfg, log=log)
        rows = [e for e in log if e.get("stage") == "contrast_asym"]
        here = [e for e in rows if e["color"] == color and cn._inside(box, e["x"], e["row"])]
        on = [x for x in boxes if ct.is_on(x, g)]
        out.append(f"| {weak} | {len(rows)} | " + ("; ".join(f"strength {e['strength']}, " + ("refused " + "+".join(e['reasons']) if e['reasons'] else f"painted {e['painted']} px") for e in here) or "none")
                   + " | " + ("; ".join(f"{fmt_box(x)}, overlap {det.box_iou(x.bbox, g.bbox):.2f}" for x in on) or "none") + " |")
    # (d) a smaller offset in the channel
    out += ["", "**(d) A smaller offset in the channel** (M2's idea; the rest of stage 11 as it is):", "", "| offset | best strength on the barrel (share passing) | upper side | lower side |", "|---|---|---|---|"]
    for off in (8.0, 4.0, 1.0):
        co = replace(CFG, offset=off)
        ro = cn.respond(rgb, CAM, co)
        y, x, st, _ = best_point(ro, color, box)
        du, dl = ca.side_differences(ro, co)
        sg = 1.0 if color == ORANGE else -1.0
        u, low = cn._hmean(np.maximum(sg * du, 0.0), ro.rb.half), cn._hmean(np.maximum(sg * dl, 0.0), ro.rb.half)
        out.append(f"| {off:g} | {st:.2f} at row {y} | {u[y, x]:.2f} | {low[y, x]:.2f} |")
    # (e) the stripe by structure (stage 11b of 2026-12-04; judged then, in no version): a band the color step left
    # unpainted, darker than the body, with the body color painted in both body bands
    import importlib.util
    sp = importlib.util.spec_from_file_location("m6_gray", ROOT / "experiments" / "2026-12-04_color" / "gray.py")
    g11 = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(g11)
    val = np.asarray(frame.val)
    kept, _ = g11.candidates(fixed, val, CAM, CFG, ())
    here = [k for k in kept if k["color"] == color and cn._inside(box, k["x"], k["row"])]
    y, x = s11["row"], s11["x"]
    hw = int(rb.half[y])
    cols = slice(max(0, x - hw), x + hw + 1)
    U = float((fixed[rb.u0[y]:rb.u1[y], cols] == color).mean())
    L = float((fixed[rb.l0[y]:rb.l1[y], cols] == color).mean())
    S = float((fixed[rb.s0[y]:rb.s1[y], cols] != OTHER).mean())
    dark = float(np.median(val[rb.s0[y]:rb.s1[y], cols])) / max(1.0, min(float(np.median(val[rb.u0[y]:rb.u1[y], cols])), float(np.median(val[rb.l0[y]:rb.l1[y], cols]))))
    out += ["", f"**(e) The stripe by structure (stage 11b of 2026-12-04, in no version):** a band the color step left unpainted, darker than the body, with the body color "
            f"painted in at least 0.6 of both body bands. On the fixed colors' mask the frame has {len(kept)} such candidates; on the barrel: {len(here)}. "
            f"At stage 11's best point (row {y}, column {x}), over the window: body color in the upper band {U:.2f}, in the lower band {L:.2f} (needs 0.6 in each); "
            f"paint in the stripe band {S:.2f} (at most 0.15); stripe brightness over the darker body band {dark:.2f} (at most 0.85)."]
    return out


# ---------------------------------------------------------------- pictures (for looking; not committed)

def picture(frame, mask, boxes, barrels: dict, path: Path) -> None:
    img = (0.45 * np.asarray(frame.bgr)).astype(np.uint8)
    img[mask == ORANGE] = (0, 140, 255)
    img[mask == BLUE] = (255, 120, 0)
    for b in barrels.values():
        x0, y0, x1, y1 = b["box"]
        cv2.rectangle(img, (x0, y0), (x1 - 1, y1 - 1), (255, 255, 255), 1)
        for r in b["parts"].values():
            cv2.rectangle(img, (r[0], r[1]), (r[2] - 1, r[3] - 1), (160, 160, 160), 1)
    for x in boxes:
        cv2.rectangle(img, (x.bbox[0], x.bbox[1]), (x.bbox[2] - 1, x.bbox[3] - 1), (0, 200, 255) if x.color == ORANGE else (255, 200, 0), 2)
    cv2.imwrite(str(path), img)


# ---------------------------------------------------------------- main

def main() -> int:
    cv2.setNumThreads(1)
    OUT.mkdir(parents=True, exist_ok=True)
    A = V._arms()
    model, wide = pl.default_model(), A.model_for(WIDE)
    md = ["# M6: Dave's two frames, the read-out behind `routes.md` (LOOKING ONLY)", "",
          "Made by `experiments/2026-12-20_m6_dave_orange/routes.py`. No label, no score. Every number here is read off Dave's frames and is a description, "
          "never a setting. The barrels are pointed at by eye (a box and a rectangle inside each part). Colors in OpenCV units (hue 0 to 179, saturation and brightness 0 to 255); "
          "q is stage 11's channel, log((R + 8) / (B + 8)).", ""]
    js: dict = {}
    for snap, barrels in BARRELS.items():
        p = Path.home() / "Downloads" / f"{snap}.png"
        if not p.exists():
            md.append(f"{p} is not there.")
            continue
        frame = pl.Frame.from_image(cv2.imread(str(p)))
        fc = pl.Frame.from_image(A.stack.corr.exposure_then_half_gray(np.asarray(frame.bgr)))
        fixed = pl.segment(frame, model)[0]
        masks = {"the fixed colors": fixed, "the wider windows, every pixel": pl.segment(frame, wide)[0],
                 "the fixed colors on the corrected picture": pl.segment(fc, model)[0], "the wider windows on the corrected picture, every pixel": pl.segment(fc, wide)[0]}
        md += [f"# {snap}", ""]
        js[snap] = {}
        # ---- 1. the parts
        for bname, b in barrels.items():
            md += [f"## {snap}, the {bname} barrel: its parts (by-eye box {b['box']}; rows by eye {b['rows']})", "",
                   "| part | should be | R, G, B | hue, saturation, brightness | q | too dark for stage 11 (under 25) | on the corrected picture: hue, saturation, brightness | "
                   + " | ".join(masks) + " |", "|---|---|---|---|---|---|---|" + "---|" * len(masks)]
            for k, r in b["parts"].items():
                a, c = part_read(frame, r), part_read(fc, r)
                md.append(f"| {k} {r[:4]} | {NAME[r[4]] if r[4] else 'not a barrel'} | {a['rgb']} | {a['hsv']} | {a['q']} | {100 * a['dark']:.0f} % | {c['hsv']} | "
                          + " | ".join(f"{100 * share(m, r, ORANGE):.0f} / {100 * share(m, r, BLUE):.0f}" for m in masks.values()) + " |")
            md += ["", "Painted shares are orange / blue, in % of the rectangle.", ""]
        # ---- 2. the versions
        runs = {}
        for name in VERSIONS:
            boxes, t, same = run_version(name, frame)
            runs[name] = (boxes, t)
            md += [f"## {snap}, {name}", "", f"Boxes: {'; '.join(fmt_box(x) for x in boxes) or 'none'}. The followed run gives the same boxes as the plain run: {same}.", ""]
            js[snap][name] = [[int(x.color), [int(v) for v in x.bbox], x.source] for x in boxes]
            picture(frame, t.passes[-1]["mask"] if t.passes else fixed, boxes, barrels, OUT / f"{snap}_{name}.jpg")
            for bname, b in barrels.items():
                g, box = gt(b), b["box"]
                md += [f"### the {bname} barrel", "", "Final boxes on it: " + ("; ".join(f"{fmt_box(x)}, overlap {det.box_iou(x.bbox, g.bbox):.2f}" for x in boxes if ct.is_on(x, g)) or "none") + ".", ""]
                for n, ps in enumerate(t.passes, 1):
                    on = [x for x in ps["boxes"] if ct.is_on(x, g)]
                    md += [f"- Stages 1 to 10, pass {n} (called by `{ps['caller']}`). Parts painted in the mask it read, orange / blue %: {shares_line(ps['mask'], b['parts'])}. "
                           f"Boxes it made on the barrel: {'; '.join(fmt_box(x) for x in on) or 'none'}."]
                    md += [f"  - {line}" for line in log_on(ps["log"], box)]
                for cm in t.cmasks:
                    here = [c for c in cm["cands"] if cn._inside(box, c.x, c.row)]
                    md.append(f"- Stage 11 (`{cm['caller']}`): {len(cm['cands'])} candidates in the frame; on this barrel: " + ("; ".join(cand_line(c) for c in here) or "none") + ".")
                for f in t.finds:
                    if f["caller"].endswith("contrast_mask"):
                        continue
                    here = [c for c in f["cands"] if cn._inside(box, c.x, c.row)]
                    md.append(f"- Candidates asked for by `{f['caller']}` (floor {getattr(f['cfg'], 'strength_min', '?')}): {len(f['cands'])} in the frame; on this barrel: "
                              + ("; ".join(cand_line(c) for c in here) or "none") + ".")
                for pr in t.props:
                    here = [r for r in pr["rows"] if cn._inside(box, r["x"], r["row"])]
                    added = [x for x in pr["out"] if x not in pr["in"]]
                    md.append(f"- Body against the table: {len(pr['rows'])} candidates looked at; on this barrel: "
                              + ("; ".join(f"{NAME[r['color']]} row {r['row']} column {r['x']} strength {r['strength']} body {r['body']}: {r['why']}" for r in here) or "none")
                              + f". Boxes it added in the frame: {'; '.join(fmt_box(x) for x in added) or 'none'}.")
                for k, r12 in enumerate(t.runs12):
                    raw = t.paints12[k]["paint"] if k < len(t.paints12) else None
                    line = f"- Stage 12: learned from the boxes {'; '.join(fmt_box(x) for x in r12['base']) or 'none'}; notes {r12['info']}."
                    if raw is not None:
                        line += f" Its paint before any clump rule, parts orange / blue %: {shares_line(raw, b['parts'])}; whole frame {int((raw == ORANGE).sum())} orange px, {int((raw == BLUE).sum())} blue px."
                    if r12["new"] is not None:
                        kept = np.where(r12["new"], r12["mask"], OTHER)
                        line += f" Paint kept: {shares_line(kept, b['parts'])}. Boxes added: {'; '.join(fmt_box(x) for x in r12['added']) or 'none'}."
                    md.append(line)
                for sz in t.sized[:1]:                  # the body proposer asks for the same color mask again: once is enough
                    rows = [r for r in sz["rows"] if ct.on_share(tuple(r["box"]), tuple(box)) > 0.2 or ct.on_share(tuple(box), tuple(r["box"])) > 0.2]
                    md.append("- The wider windows in barrel-sized patches: patches on this barrel: "
                              + ("; ".join(f"{NAME[r['cls']]} patch {r['box']}, one barrel there is {r['W']} px wide, {r['ext']} new px: {r['why']}" for r in rows) or "none")
                              + f". Parts painted after the patch rule, orange / blue %: {shares_line(sz['mask'], b['parts'])}.")
                md.append("")
        # ---- 3 and 4. stage 11 at each barrel; the what-ifs on the main barrel
        for bname, b in barrels.items():
            lines, s11 = stage11_at(frame, b)
            md += [f"## {snap}, the {bname} barrel: stage 11 as it reads it", ""] + lines + [""]
            md += ["The two sides with the bands laid on the parts as they really are (medians of the by-eye rectangles):", ""] + free_sides(frame, b) + [""]
            js[snap][f"stage11_{bname}"] = {k: v for k, v in s11.items() if k != "resp"}
            if (snap, bname) != MAIN:
                continue
            g = gt(b)
            md += [f"## {snap}, the {bname} barrel: the hand", ""]
            blob = hand_blob(fixed, b)
            if blob is not None:
                x0, y0, x1, y1 = blob.bbox
                W = det.expected_width_px(blob.bbox, CAM, fixed.shape[0])
                md += [f"In the fixed colors' mask the upper body is one blob with the hand: box {blob.bbox}, {int(blob.pixels.sum())} px, {x1 - x0} px wide; one barrel at its bottom row is {W:.0f} px wide, "
                       f"so the blob is {(x1 - x0) / W:.1f} barrels wide (a piece may be 0.4 to 1.6). Hand and upper body: {bridge(fixed, b)}.", "",
                       "Stage 1 cuts a blob that wide into barrel-wide pieces. The pieces that hold part of the upper body:", ""] + stage1_on_blob(fixed, b) + [""]
            md += [f"## {snap}, the {bname} barrel: which orange window would paint the lid and the lower body (every pixel, no patch rule)", ""] + color_whatifs(frame, b) + [""]
            md += [f"## {snap}, the {bname} barrel: what-ifs on the mask (stages 1 to 10, default numbers, on the fixed colors' mask changed by hand)", "",
                   "The parts are painted by eye from the picture (inside the by-eye box: orange where q is over 0.3; the stripe is the rest of the stripe's rows). "
                   "\"Hand taken off\" clears the pixels of the hand's blob outside the by-eye box.", ""] + mask_whatifs(frame, b, fixed) + [""]
            md += [f"## {snap}, the {bname} barrel: what-ifs on stage 11", ""] + stage11_whatifs(frame, b, fixed, s11) + [""]
            # the camera
            e, tilt, d, pred, wpx = fit_camera(b["rows"], b["box"][2] - b["box"][0])
            cam2 = CAM.with_(tilt_deg=tilt)
            r2_ = cn.respond(frame.rgb, cam2, CFG)
            y, x, st, _ = best_point(r2_, b["color"], b["box"])
            u, low = sides(r2_, b["color"])
            ours = CAM.barrel_rows(CAM.f * geo.BARREL_BULGE_DIAMETER_MM / (b["box"][2] - b["box"][0]))
            md += [f"## {snap}, the {bname} barrel: the camera geometry", "",
                   f"By eye the barrel's rows are {b['rows']} and it is {b['box'][2] - b['box'][0]} px wide. Our camera (tilt {CAM.tilt_deg}) for a barrel that wide: top {ours.top:.0f}, "
                   f"stripe {ours.stripe_top:.0f} to {ours.stripe_bottom:.0f}, bottom {ours.bottom:.0f}. From its top row ({b['rows']['top']}): bottom {det.predicted_bottom(CAM, b['rows']['top']):.0f}, "
                   f"stripe {det._closeup_stripe_rows(CAM, b['rows']['top'])[0]:.0f} to {det._closeup_stripe_rows(CAM, b['rows']['top'])[1]:.0f}. "
                   f"From its stripe's middle row ({(b['rows']['stripe_top'] + b['rows']['stripe_bottom']) // 2}): "
                   + (lambda r: f"top {r.top:.0f}, stripe {r.stripe_top:.0f} to {r.stripe_bottom:.0f}, bottom {r.bottom:.0f}, width {r.width_px:.0f}.")(cn.barrel_at(CAM, (b['rows']['stripe_top'] + b['rows']['stripe_bottom']) / 2)),
                   "",
                   f"Looking only: with f and the camera height kept, the tilt whose rows are nearest this barrel's is {tilt:.2f} degrees (ours 22.25) at {d:.0f} mm: "
                   + ", ".join(f"{k} {v:.0f} (seen {b['rows'][k]})" for k, v in pred.items() if k in b["rows"]) + f", width {wpx:.0f} (seen {b['box'][2] - b['box'][0]}); summed misfit {e:.0f} rows. "
                   f"Stage 11 with that camera: best strength on the barrel {st:.2f} at row {y} (upper side {u[y, x]:.2f}, lower side {low[y, x]:.2f}).", ""]
            # the close-up rule and the proposer's body test
            top = b["rows"]["top"]
            st_rows = det._closeup_stripe_rows(CAM, top)
            c350 = cn.barrel_at(CAM, (b["rows"]["stripe_top"] + b["rows"]["stripe_bottom"]) / 2)
            cx = (b["box"][0] + b["box"][2]) / 2
            rd = bt.read_box(bt.Pixels(frame.rgb), (cx - c350.width_px / 2, c350.top, cx + c350.width_px / 2, c350.bottom), (c350.stripe_top, c350.stripe_bottom),
                             others=[tuple(x.bbox) for x in runs["Current"][0]])
            md += [f"## {snap}, the {bname} barrel: the close-up rule and the body against the table", "",
                   f"Close-up (stage 4): a piece is a close-up when its box reaches the frame bottom (its top at row 232 or lower) or its top row puts the stripe's bottom edge at or below row 480 "
                   f"(top at row 241 or lower). This barrel's top is at row {top}: its top row puts the stripe at rows {st_rows[0]:.0f} to {st_rows[1]:.0f} and the bottom at {det.predicted_bottom(CAM, top):.0f}. "
                   f"Its stripe is in view at rows {b['rows']['stripe_top']} to {b['rows']['stripe_bottom']} and its base at row {b['rows']['bottom']}, {480 - b['rows']['bottom']} rows above the frame bottom.", "",
                   f"Body against the table (the proposer's second test), read on the box the geometry gives at the stripe's real middle row: body q {r2(rd.body[2]) if rd.body else None}, "
                   f"the table beside it {({k: r2(v[2]) for k, v in rd.sides.items()})} (dropped: {rd.dropped}), score {r2(rd.score(b['color']))} (needs {bt.ProposeConfig().body_min}); "
                   f"its first test is a stage 11 candidate at {bt.ProposeConfig().stripe_min}.", ""]
    (OUT / "dave_readout.md").write_text("\n".join(md) + "\n")
    (OUT / "dave_readout.json").write_text(json.dumps(js, indent=1))
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
