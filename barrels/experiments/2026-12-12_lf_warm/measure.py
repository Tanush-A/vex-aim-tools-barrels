#!/usr/bin/env python3
"""L-f, steps 1 and 2: MEASURING ONLY. Nothing is judged, no detector is changed, no pixel is changed. Train frames only;
brightness 1 is never opened.

    python measure.py collect [--jobs 3]      # every in-scope train frame once -> results/2026-12-12_lf_warm/measure.json
    python tables.py                          # parts.md (step 1), sides.md (step 2) from measure.json

Per labelled barrel:
- its four parts (lid, upper body, stripe, lower body) from the label box and the camera geometry: the distance whose
  predicted top and bottom rows fit the box best gives the lid's near edge and the stripe's rows; each part is the middle
  60 % of the box's width, with a margin at its row ends;
- per part, how many of its pixels each rule paints in the part's own color: the fixed colors (and which gate refuses
  the others: too dark, hue, saturation, both), today's stage 11, the frame-edge rule + stage 12 (version R1, traced),
  the corrected picture and the wider windows in barrel-sized patches (version N10S1, traced), the wider windows per
  pixel with no patch rule;
- stage 11's reading at its stripe: the difference to the body above and to the body below, each side on its own, as the
  window mean ``contrast.find`` reads and as the cell medians ``contrast.measure`` reads;
- whether today, C1s and N10S1 found it (their stored boxes, results/versions/<name>/boxes.json).
Per frame, for a grid of asymmetric-sandwich settings (``contrast_asym``): every candidate that is not stage 11's own,
marked on a barrel / wrong color / off a barrel, with stage 11's guards.
"""
from __future__ import annotations

import argparse
import json
import sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_lf_warm"
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, contrast as cn, contrast_asym as ca, counting as ct, detector as det, geometry as geo  # noqa: E402
from barrels import judge as jg, pipeline as pl  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE, OTHER  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
CNAME = {ORANGE: "orange", BLUE: "blue"}
WIDE = {"o_hi": 20, "b_lo": 95, "b_s": 60}          # N10S1's wider windows
BASES = ("today", "C1s", "N10S1")
PARTS = ("lid", "upper", "stripe", "lower")
STRONG = (1.15, 1.3, 1.5, 1.75, 2.0)                # the grid of step 2: the strong side's bar ...
WEAK = (0.35, 0.5, 0.65, 0.8, 0.95, 1.05)           # ... and the weak side's
PLAIN_BAD = ("occluded", "truncated", "held", "no_stripe")
_S: dict = {}


# ---------------------------------------------------------------- the barrel's rows from its label box

@lru_cache(maxsize=1)
def geom_table() -> dict:
    D = np.arange(34.0, 900.0, 0.5)
    rows = [CAM.barrel_rows(float(d)) for d in D]
    T = {k: np.array([getattr(r, k) for r in rows]) for k in ("top", "stripe_top", "stripe_center", "stripe_bottom", "bottom", "width_px")}
    T["lid_near"] = np.array([CAM.point_row(float(d) - geo._END_R, geo.BARREL_HEIGHT_MM) for d in D])
    T["d"] = D
    return T


def fit_rows(box, top_only: bool) -> dict:
    """The barrel (its rows, width and distance) whose predicted top and bottom fit the label box best (the top alone
    for a box the frame or something else cuts). ``err`` = the misfit of top and bottom, as a share of the height."""
    T = geom_table()
    x0, y0, x1, y1 = box
    err = np.abs(T["top"] - y0) + (0.0 if top_only else np.abs(T["bottom"] - y1))
    i = int(np.argmin(err))
    g = {k: float(v[i]) for k, v in T.items()}
    g["err"] = float((abs(g["top"] - y0) + abs(g["bottom"] - y1)) / max(1.0, g["bottom"] - g["top"]))
    return g


def part_rows(g: dict) -> dict:
    hl, hu = g["lid_near"] - g["top"], g["stripe_top"] - g["lid_near"]
    hs, hw = g["stripe_bottom"] - g["stripe_top"], g["bottom"] - g["stripe_bottom"]
    return {"lid": (g["top"] + 0.15 * hl, g["lid_near"] - 0.15 * hl), "upper": (g["lid_near"] + 0.1 * hu, g["stripe_top"] - 0.1 * hu),
            "stripe": (g["stripe_top"] + 0.2 * hs, g["stripe_bottom"] - 0.2 * hs), "lower": (g["stripe_bottom"] + 0.1 * hw, g["bottom"] - 0.25 * hw)}


# ---------------------------------------------------------------- one frame

def masks_of(frame) -> dict:
    """Every class mask the part table reads, by rule name."""
    model = pl.default_model()
    fixed = pl.segment(frame, model)[0]
    b10 = det.detect(fixed, det.DetConfig(), CAM)
    s11, _ = cn.contrast_mask(frame.rgb, fixed, CAM, CFG, skip_boxes=tuple(b.bbox for b in b10))
    out = {"fixed": fixed, "s11": s11, "wide_px": pl.segment(frame, _S["wide"])[0]}
    t: dict = {}
    _S["R1"](frame, trace=t)
    steps = t["masks"]
    names = [n for n, _ in steps]
    out["r1_final"] = steps[-1][1]
    out["r1_pre12"] = steps[names.index("stage12") - 1][1] if "stage12" in names else steps[-1][1]
    t = {}
    _S["N10S1"](frame, trace=t)
    steps = dict(t["masks"])
    out["n_corr"] = steps.get("corrected", fixed)
    out["n_sized"] = steps.get("sized", out["n_corr"])
    out["n_final"] = t["masks"][-1][1]
    return out


def read_parts(frame, masks: dict, box, color: int, g: dict) -> dict:
    """Per part: n pixels; per rule the pixels painted in the part's own color; of the pixels the fixed colors leave,
    which gate refuses them; the part's median hue (OpenCV units, orange's wrap undone: 178 reads -2), saturation, value."""
    h, w = frame.shape
    x0, _, x1, _ = box
    cx, bw = (x0 + x1) / 2, x1 - x0
    c0, c1 = max(0, int(round(cx - 0.3 * bw))), min(w, int(round(cx + 0.3 * bw)))
    model = pl.default_model()
    out = {}
    for part, (ra, rb_) in part_rows(g).items():
        r0 = int(round(ra))
        r1 = max(r0 + 1, int(round(rb_)))
        r0, r1 = max(0, r0), min(h, r1)
        want = color if part != "stripe" else (BLUE if color == ORANGE else ORANGE)
        if r1 <= r0 or c1 <= c0:
            out[part] = {"n": 0}
            continue
        sl = (slice(r0, r1), slice(c0, c1))
        n = (r1 - r0) * (c1 - c0)
        d = {"n": n, "want": CNAME[want]}
        for k, m in masks.items():
            d[k] = int((m[sl] == want).sum())
        d["s12_new"] = int(((masks["r1_final"][sl] == want) & (masks["r1_pre12"][sl] != want)).sum())
        d["wrong_fixed"] = int(((masks["fixed"][sl] != want) & (masks["fixed"][sl] != OTHER)).sum())
        hs = frame.hs(pl.HUE_SHIFT[want])[sl]
        bx = model.boxes[want]
        val = np.asarray(frame.val)[sl]
        dark = val < model.cfg.v_min
        hue_ok = (hs[..., 0] >= bx.lo[0]) & (hs[..., 0] <= bx.hi[0])
        sat_ok = (hs[..., 1] >= bx.lo[1]) & (hs[..., 1] <= bx.hi[1])
        left = masks["fixed"][sl] != want
        d["dark"] = int((left & dark).sum())
        d["hue_only"] = int((left & ~dark & ~hue_ok & sat_ok).sum())
        d["sat_only"] = int((left & ~dark & hue_ok & ~sat_ok).sum())
        d["hue_sat"] = int((left & ~dark & ~hue_ok & ~sat_ok).sum())
        d["hue_med"] = float(np.median(hs[..., 0]) - pl.HUE_SHIFT[want])
        d["sat_med"] = float(np.median(hs[..., 1]))
        d["val_med"] = float(np.median(val))
        out[part] = d
    return out


def read_sides(R: dict, box, color: int, g: dict) -> dict:
    """Stage 11's reading at this barrel's stripe, each side on its own."""
    resp, rb = R["resp"], R["resp"].rb
    h, w = resp.good.shape
    x0, _, x1, _ = box
    cx = (x0 + x1) / 2
    y = int(round(g["stripe_center"]))
    out = {"row": y}
    if not (0 <= y < h) or not rb.ok[y]:
        out["cut"] = True                       # the frame cuts one of the row's bands (or the row is not searched)
        return out
    hs = g["stripe_bottom"] - g["stripe_top"]
    ry = max(2, int(round(hs / 2)))
    rx = max(2, int(round(0.2 * g["width_px"])))
    ya, yb = max(0, y - ry), min(h, y + ry + 1)
    xa, xb = max(0, int(round(cx)) - rx), min(w, int(round(cx)) + rx + 1)
    A, B = R["side"][color]
    z = (A + B)[ya:yb, xa:xb]
    i, j = np.unravel_index(int(np.argmax(z)), z.shape)
    py, px = ya + int(i), xa + int(j)
    st, sh = resp.strength[color][ya:yb, xa:xb], resp.share[color][ya:yb, xa:xb]
    ok = sh >= CFG.width_share
    out.update(up=float(A[py, px]), low=float(B[py, px]), strength=float(resp.strength[color][py, px]), share=float(resp.share[color][py, px]),
               s11_max=float(st[ok].max()) if ok.any() else 0.0, p=[py, px])
    c0, c1 = cx - 0.3 * g["width_px"], cx + 0.3 * g["width_px"]
    for k, (a, b) in (("stripe", (rb.s0[y], rb.s1[y])), ("upper", (rb.u0[y], rb.u1[y])), ("lower", (rb.l0[y], rb.l1[y]))):
        v = cn._cell(resp.chan[..., None], resp.good, c0, a, c1, b)
        out["cell_" + k] = None if v is None else float(v[0])
        ca0, ca1 = max(0, int(round(c0))), min(w, int(round(c1)))
        gd = resp.good[a:b, ca0:ca1]
        out["use_" + k] = float(gd.mean()) if gd.size else 0.0
    return out


def grid_candidates(R: dict, gts: list, stored: dict) -> dict:
    """Per grid setting ("strong|weak|any or low"): the asymmetric candidates that are not stage 11's own, as rows
    [color, row, x, strength, share, kind, barrel, reasons, in a stage 11 candidate's box, in a box of today / C1s / N10S1,
    cell upper - stripe, cell lower - stripe, predicted box]."""
    resp, rgb = R["resp"], R["rgb"]
    own = cn.find(rgb, CAM, CFG, resp=resp)
    feat = None
    out = {}
    for lower in (False, True):
        for s_bar in STRONG:
            for w_bar in WEAK:
                ra = ca.asym_response(resp, s_bar, w_bar, lower, CFG, sides=R["sides"])
                rows = []
                for c in cn.find(rgb, CAM, CFG, resp=ra):
                    if resp.strength[c.color][c.row, c.x] >= CFG.strength_min and resp.share[c.color][c.row, c.x] >= CFG.width_share:
                        continue                # stage 11's own point
                    if feat is None:
                        feat = cn.features(rgb, CFG.feat_offset, CFG.bright)
                    info = cn.measure(c, resp, feat, CFG)
                    mine = [i for i, g in enumerate(gts) if cn._inside(g.bbox, c.x, c.row) and g.color == c.color]
                    oth = [i for i, g in enumerate(gts) if cn._inside(g.bbox, c.x, c.row) and g.color != c.color]
                    kind = "on" if mine else ("wrong" if oth else "off")
                    cu, cs, cl = info.get("chan_upper"), info.get("chan_stripe"), info.get("chan_lower")
                    rows.append([CNAME[c.color], c.row, c.x, round(c.strength, 3), round(c.share, 3), kind, (mine or oth or [-1])[0],
                                 "|".join(info.get("reasons", [])), bool(any(cn._inside(k.box, c.x, c.row) for k in own)),
                                 [bool(any(cn._inside(b.bbox, c.x, c.row) for b in stored.get(v, []))) for v in BASES],
                                 None if cu is None or cs is None else round(cu - cs, 3), None if cl is None or cs is None else round(cl - cs, 3),
                                 [round(float(v), 1) for v in c.box]])
                out[f"{s_bar}|{w_bar}|{'low' if lower else 'any'}"] = rows
    return out


def response(frame) -> dict:
    rgb = frame.rgb
    resp = cn.respond(rgb, CAM, CFG)
    du, dl = ca.side_differences(resp, CFG)
    side = {}
    for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        side[color] = (cn._hmean(np.maximum(sgn * du, 0.0), resp.rb.half), cn._hmean(np.maximum(sgn * dl, 0.0), resp.rb.half))
    return {"resp": resp, "rgb": rgb, "sides": (du, dl), "side": side}


def read_frame(frame, gts: list, stored: dict | None = None, top_only: bool = False, grid: bool = True) -> dict:
    """Everything measured on one frame. ``gts``: Barrel list (label boxes). ``stored``: version -> its boxes here."""
    h, w = frame.shape
    stored = stored or {}
    masks = masks_of(frame)
    R = response(frame)
    states = {v: ct.classify_frame("", stored[v], gts, True).gt for v in stored}
    barrels = []
    for i, gt in enumerate(gts):
        cut = top_only or gt.bbox[3] >= h - 1 or "truncated" in gt.flags or "occluded" in gt.flags
        g = fit_rows(gt.bbox, cut)
        row = {"i": i, "color": CNAME[gt.color], "bbox": list(gt.bbox), "flags": sorted(gt.flags), "plain": not any(f in gt.flags for f in PLAIN_BAD),
               "err": round(g["err"], 3), "d_mm": g["d"], "width_pred": round(g["width_px"], 1), "states": {v: states[v][i] for v in states}}
        row["parts"] = read_parts(frame, masks, gt.bbox, gt.color, g)
        row["sides"] = read_sides(R, gt.bbox, gt.color, g)
        barrels.append(row)
    return {"barrels": barrels, "cands": grid_candidates(R, gts, stored) if grid else {}}


def setup():
    import cv2
    cv2.setNumThreads(1)
    _S["R1"], _S["N10S1"] = V.make("R1"), V.make("N10S1")
    _S["wide"] = V._arms().model_for(WIDE)
    _S["stored"] = {}
    for v in BASES:
        p = ROOT / "results" / "versions" / v / "boxes.json"
        _S["stored"][v] = json.loads(p.read_text())


def _one(stem):
    frame = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts = truth.gts[stem]
    stored = {v: [Barrel(color=c, bbox=tuple(b), source=s) for c, b, s in _S["stored"][v].get(stem, [])] for v in BASES}
    cond = ct.condition_of(stem)
    out = read_frame(frame, gts, stored)
    out.update(stem=stem, condition=cond, place=cnd.info(cond).place, negative=not gts, clean=bool(truth.clean[stem]))
    return out


def collect(jobs: int, limit: int = 0):
    stems = [s for s in sorted(jg.train_frames()[cnd.ORDINARY]) if ct.condition_of(s) not in DIM1]     # brightness 1 is never opened
    if limit:
        stems = stems[::max(1, len(stems) // limit)]
    jg.require_train(stems)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    with Pool(jobs, initializer=setup) as pool:
        for n, r in enumerate(pool.imap_unordered(_one, stems, chunksize=2)):
            rows.append(r)
            if n % 30 == 0:
                print(n, "of", len(stems), flush=True)
    rows.sort(key=lambda r: r["stem"])
    name = "measure.json" if not limit else "measure_smoke.json"
    (OUT / name).write_text(json.dumps({"grid": {"strong": STRONG, "weak": WEAK}, "frames": rows}))
    print(len(rows), "frames ->", OUT / name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("collect",))
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    collect(a.jobs, a.limit)
