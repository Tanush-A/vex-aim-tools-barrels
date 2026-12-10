#!/usr/bin/env python3
"""Step 1 of R6 rank 5 (PREREG.md): the glare-proof statistic G2 (and G1) against today's stage 11 strength LR, on the
train frames, nothing judged.

    python measure.py [--jobs 3]

Writes results/2026-12-09_r6_glare/ (barrels.csv, negatives.json, route.json, painted.json, summary.md) and prints the
summary with the stop condition. Measuring only: no setting is changed.
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-09_r6_glare"

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, geometry as geo  # noqa: E402
from barrels import glareproof as gp, judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
C0 = 20.0
GLARE_PLACES = ("home_black", "home_glass", "abp_gray")
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
STATS = ("LR", "G2", "G1")
ROUTE_FLOOR, ROUTE_LIMIT = 0.02, 60
GROW = 0.15


def glare_like(rgb: np.ndarray, rb) -> np.ndarray:
    """Per point, the share of its three bands' pixels (in its column, then over the counting window) that are bright and
    nearly gray (max >= 120, min >= 0.6 x max) or clipped. Measuring definition only."""
    x = np.asarray(rgb, np.float64)
    mx, mn = x.max(-1), x.min(-1)
    flag = (((mx >= 120) & (mn >= 0.6 * mx)) | (mx >= CFG.clip)).astype(np.float64)
    S, U, L, _ = cn.band_means(flag, np.ones(flag.shape, bool), rb, CFG)
    return cn._hmean((S + U + L) / 3.0, rb.half)


def one(stem: str) -> dict:
    f = jg.load_frame(stem)
    rgb = f.rgb
    h, w = rgb.shape[:2]
    gts, clean = ct.load_gts([stem])
    gts, clean = gts[stem], clean[stem]
    model = pl.default_model()
    mask0 = pl.segment(f, model)[0]
    b10 = det.detect(mask0, det.DetConfig(), CAM)
    today = pl.detect_frame(f)
    fc = ct.classify_frame(stem, today, gts, clean)
    resp = cn.respond(rgb, CAM, CFG)
    rb = resp.rb
    g2, g1 = gp.scores(rgb, resp.good, rb, CFG, C0)
    S = {"LR": resp.strength, "G2": gp.strengths(g2, rb), "G1": gp.strengths(g1, rb)}
    share = resp.share
    clipped = (np.asarray(rgb).max(-1) >= CFG.clip)
    yy, xx = np.mgrid[0:h, 0:w]
    # ---- barrels
    bars = []
    for i, g in enumerate(gts):
        x0, y0, x1, y1 = g.bbox
        inb = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
        pts = inb & (share[g.color] >= CFG.width_share)
        row = {"stem": stem, "i": i, "color": "orange" if g.color == ORANGE else "blue", "bbox": list(g.bbox),
               "height": y1 - y0, "state": fc.gt[i], "readable": bool(pts.any()),
               "clip_share": round(float(clipped[y0:y1, x0:x1].mean()) if (y1 > y0 and x1 > x0) else 0.0, 4)}
        for k in STATS:
            row[k] = round(float(S[k][g.color][pts].max()), 4) if pts.any() else None
        bars.append(row)
    # ---- negative points
    grown = np.zeros((h, w), bool)
    smear = np.zeros((h, w), bool)
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        bw, bh = x1 - x0, y1 - y0
        grown[max(0, int(y0 - GROW * bh)):int(y1 + GROW * bh), max(0, int(x0 - GROW * bw)):int(x1 + GROW * bw)] = True
        smear[max(0, int(y1 + GROW * bh)):int(y1 + 1.5 * bh), max(0, int(x0)):int(x1)] = True
    neg = ~grown
    gl = glare_like(rgb, rb) >= 0.25
    empty = len(gts) == 0
    kinds = {"smear": neg & smear, "glare": neg & ~smear & gl, "empty": neg if empty else np.zeros_like(neg)}
    kinds["other"] = neg & ~kinds["smear"] & ~kinds["glare"] & ~kinds["empty"]
    negs = {}
    for kind, m in kinds.items():
        for k in STATS:
            best = 0.0
            for color in (ORANGE, BLUE):
                pm = m & (share[color] >= CFG.width_share)
                if pm.any():
                    best = max(best, float(S[k][color][pm].max()))
            negs[f"{kind}_{k}"] = round(best, 4)
    # ---- route candidates (ranked by G2, only points today's floor does not take)
    route_strength = {c: np.where(resp.strength[c] < CFG.strength_min, S["G2"][c], 0.0) for c in (ORANGE, BLUE)}
    rresp = dataclasses.replace(resp, strength=route_strength)
    rcfg = dataclasses.replace(CFG, strength_min=ROUTE_FLOOR, max_candidates=ROUTE_LIMIT)
    feat = cn.features(rgb, CFG.feat_offset, CFG.bright)
    route = []
    for c in cn.find(rgb, CAM, rcfg, resp=rresp):
        rec = {"stem": stem, "color": "orange" if c.color == ORANGE else "blue", "row": c.row, "x": c.x,
               "G2": round(c.strength, 4), "LR": round(float(resp.strength[c.color][c.row, c.x]), 4),
               "G1": round(float(S["G1"][c.color][c.row, c.x]), 4)}
        if any(cn._inside(b.bbox, c.x, c.row) for b in b10):
            rec["reasons"] = ["found_already"]
        else:
            rec["reasons"] = list(cn.measure(c, resp, feat, CFG)["reasons"])
        rec["barrel"] = next((i for i, g in enumerate(gts) if g.color == c.color and cn._inside(g.bbox, c.x, c.row)), None)
        rec["other_color_box"] = any(g.color != c.color and cn._inside(g.bbox, c.x, c.row) for g in gts)
        route.append(rec)
    # ---- today's painted stage-11 candidates
    _, cands = cn.contrast_mask(rgb, mask0, CAM, CFG, skip_boxes=tuple(b.bbox for b in b10))
    painted = []
    for c in cands:
        if c.info.get("painted"):
            painted.append({"stem": stem, "color": "orange" if c.color == ORANGE else "blue", "row": c.row, "x": c.x,
                            "LR": round(c.strength, 4), "G2": round(float(S["G2"][c.color][c.row, c.x]), 4),
                            "barrel": next((i for i, g in enumerate(gts) if g.color == c.color and cn._inside(g.bbox, c.x, c.row)), None)})
    return {"stem": stem, "place": ct.place_of(stem), "cond": ct.condition_of(stem), "empty": empty, "clean": clean,
            "barrels": bars, "neg": negs, "route": route, "painted": painted,
            "today_boxes": [b.bbox for b in today], "today_box_states": list(fc.boxes)}


def dim1(stem: str) -> bool:
    return any(d in stem for d in DIM1)


def fit_gmin(frames: list[dict]) -> float:
    """The fit rule of PREREG: the largest G2 of a route candidate that passes measure, is not inside a stage 1-10 box,
    and lies in no true box of its own color; rounded up to the next 0.01. Brightness 1 left out."""
    best = 0.0
    for fr in frames:
        if dim1(fr["stem"]):
            continue
        for r in fr["route"]:
            if not r["reasons"] and r["barrel"] is None:
                best = max(best, r["G2"])
    return float(np.ceil(best * 100 - 1e-9) / 100)


def summary(res: list[dict]) -> str:
    L = ["# R6 rank 5, step 1: the glare-proof statistic against today's (measuring only)", "",
         f"{len(res)} train frames (ordinary). LR = today's stage 11 strength; G2 = paint difference / max(chroma, {C0:g}) "
         "(the candidate statistic); G1 = paint difference / brightness (the report's wording, reported only). "
         "Definitions: PREREG.md.", ""]
    by_place: dict[str, list] = {}
    for fr in res:
        by_place.setdefault(fr["place"], []).append(fr)
    # ---- table 1: the three places
    L += ["## 1. Barrels against the strongest glare or smear (the three glossy places)", "",
          "Per place: barrels (per frame), readable (some point in the box passes today's share test); for each statistic the "
          "strongest glare-or-smear negative point N and how many barrels are above it (C); then the strongest negative of "
          "any kind and the barrels above it.", "",
          "| place | barrels | readable | N LR | C LR | N G2 | C G2 | N G1 | C G1 | any-neg LR | above | any-neg G2 | above | any-neg G1 | above |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    s1 = {k: 0 for k in STATS}
    for p in GLARE_PLACES:
        frs = by_place.get(p, [])
        bars = [b for fr in frs for b in fr["barrels"]]
        row = [p, str(len(bars)), str(sum(b["readable"] for b in bars))]
        anyrow = []
        for k in STATS:
            n = max([fr["neg"][f"{kind}_{k}"] for fr in frs for kind in ("smear", "glare", "empty")] + [0.0])
            c = sum(1 for b in bars if b[k] is not None and b[k] > n)
            s1[k] += c
            row += [f"{n:.3f}", str(c)]
            na = max([fr["neg"][f"{kind}_{k}"] for fr in frs for kind in ("smear", "glare", "empty", "other")] + [0.0])
            anyrow += [f"{na:.3f}", str(sum(1 for b in bars if b[k] is not None and b[k] > na))]
        L.append("| " + " | ".join(row + anyrow) + " |")
    L += ["", f"Sum of C: LR {s1['LR']}, G2 {s1['G2']}, G1 {s1['G1']}. **S1** (G2 minus LR, stop if under 3): "
          f"{s1['G2'] - s1['LR']:+d} -> {'STOP' if s1['G2'] - s1['LR'] < 3 else 'continue'}.", ""]
    # per kind at each place
    L += ["Strongest negative by kind (LR / G2 / G1):", "", "| place | smear | glare-like | empty frame | other |", "|---|---|---|---|---|"]
    for p in GLARE_PLACES:
        frs = by_place.get(p, [])
        cells = []
        for kind in ("smear", "glare", "empty", "other"):
            cells.append(" / ".join(f"{max([fr['neg'][f'{kind}_{k}'] for fr in frs] + [0.0]):.2f}" for k in STATS))
        L.append(f"| {p} | " + " | ".join(cells) + " |")
    L.append("")
    # ---- the fit and S2
    gall = fit_gmin(res)
    L += ["## 2. The fit rule in-sample and S2", "", f"g_min fitted on every train place, brightness 1 left out: **{gall:.2f}**.", ""]
    top = sorted([(r["G2"], fr["stem"], r["color"], r["row"], r["x"]) for fr in res if not dim1(fr["stem"]) for r in fr["route"]
                  if not r["reasons"] and r["barrel"] is None], reverse=True)[:8]
    L += ["The strongest non-barrel route candidates that pass measure (what sets g_min):", "", "| G2 | frame | color | row | x |", "|---|---|---|---|---|"]
    L += [f"| {g:.3f} | {s} | {c} | {y} | {x} |" for g, s, c, y, x in top]
    L.append("")

    def gains(frs, gmin):
        out = []
        for fr in frs:
            for b in fr["barrels"]:
                if b["state"] not in ("missed", "off"):
                    continue
                rs = [r for r in fr["route"] if r["barrel"] == b["i"] and not r["reasons"] and r["G2"] >= gmin]
                if rs:
                    out.append((fr["stem"], b, max(r["G2"] for r in rs)))
        return out
    g3 = gains([fr for p in GLARE_PLACES for fr in by_place.get(p, [])], gall)
    L += [f"**S2** (today-missed barrel-frames at the three places that the in-sample rule admits; stop if under 3): "
          f"{len(g3)} -> {'STOP' if len(g3) < 3 else 'continue'}.", ""]
    L += ["| frame | barrel | state | LR | G2 best route |", "|---|---|---|---|---|"]
    L += [f"| {s} | {b['color']} {b['bbox']} | {b['state']} | {b['LR']} | {g:.3f} |" for s, b, g in g3]
    gin = gains([fr for fr in res if not dim1(fr["stem"])], gall)
    gb1 = gains([fr for fr in res if dim1(fr["stem"])], gall)
    L += ["", f"All places, brightness 1 left out: {len(gin)} today-missed barrel-frames admitted in-sample; brightness 1 alone: {len(gb1)}.", ""]
    # ---- today-missed barrels at the three places, all of them
    L += ["## 3. Every barrel today misses at the three places", "",
          "| frame | barrel | state | readable | clipped share | LR | G2 | G1 | best route candidate (G2, reasons) |", "|---|---|---|---|---|---|---|---|---|"]
    for p in GLARE_PLACES:
        for fr in by_place.get(p, []):
            for b in fr["barrels"]:
                if b["state"] in ("missed", "off"):
                    rs = sorted([r for r in fr["route"] if r["barrel"] == b["i"]], key=lambda r: -r["G2"])
                    rc = f"{rs[0]['G2']:.3f} {','.join(rs[0]['reasons']) or 'passes'}" if rs else "none"
                    L.append(f"| {fr['stem']} | {b['color']} {b['bbox']} | {b['state']} | {b['readable']} | {b['clip_share']:.2f} | "
                             f"{b['LR']} | {b['G2']} | {b['G1']} | {rc} |")
    L.append("")
    # ---- known limits
    L += ["## 4. Known limits", ""]
    allb = [b for p in GLARE_PLACES for fr in by_place.get(p, []) for b in fr["barrels"]]
    hi = [b for b in allb if b["clip_share"] >= 0.2]
    L += [f"- Clipped glare: {len(hi)} barrels at the three places have at least 20 % clipped pixels in their box; readable {sum(b['readable'] for b in hi)}; "
          f"median G2 of those {np.median([b['G2'] for b in hi if b['G2'] is not None]) if any(b['G2'] is not None for b in hi) else 'n/a'} "
          f"against {np.median([b['G2'] for b in allb if b['G2'] is not None and b['clip_share'] < 0.2]):.3f} for the rest."]
    gl = by_place.get("home_glass", [])
    gbar = sorted(b["G2"] for fr in gl for b in fr["barrels"] if b["G2"] is not None)
    gsm = max([fr["neg"]["smear_G2"] for fr in gl] + [0.0])
    L += [f"- Mirror image in glass: strongest smear G2 {gsm:.3f}; glass barrels below it: {sum(1 for v in gbar if v <= gsm)} of {len(gbar)} readable.", ""]
    # ---- all places
    L += ["## 5. Every place (context): barrels above the strongest negative of any kind", "",
          "| place | barrels | readable | any-neg LR | above | any-neg G2 | above | today missed or off | admitted in-sample (G2 >= g_min) |", "|---|---|---|---|---|---|---|---|---|"]
    for scope, keep in (("brightness 1 left out", lambda s: not dim1(s)), ("brightness 1 only", dim1)):
        L.append(f"| *{scope}* | | | | | | | | |")
        for p, frs in sorted(by_place.items()):
            frs = [fr for fr in frs if keep(fr["stem"])]
            if not frs:
                continue
            bars = [b for fr in frs for b in fr["barrels"]]
            cells = [p, str(len(bars)), str(sum(b["readable"] for b in bars))]
            for k in ("LR", "G2"):
                na = max([fr["neg"][f"{kind}_{k}"] for fr in frs for kind in ("smear", "glare", "empty", "other")] + [0.0])
                cells += [f"{na:.3f}", str(sum(1 for b in bars if b[k] is not None and b[k] > na))]
            cells += [str(sum(1 for b in bars if b["state"] in ("missed", "off"))), str(len(gains(frs, gall)))]
            L.append("| " + " | ".join(cells) + " |")
    L.append("")
    # ---- the guard question
    pt = [(fr["stem"], p) for fr in res if not dim1(fr["stem"]) for p in fr["painted"]]
    on = [p["G2"] for _, p in pt if p["barrel"] is not None]
    off = [(s, p) for s, p in pt if p["barrel"] is None]
    floor = (min(on) - 0.01) if on else 0.0
    refused = [(s, p) for s, p in off if p["G2"] < floor]
    L += ["## 6. The guard question (rule B)", "",
          f"Today's painted stage-11 candidates (brightness 1 left out): {len(on)} on a true barrel of their color, {len(off)} on none. "
          f"Floor = lowest G2 on a barrel - 0.01 = {floor:.3f}; it would refuse {len(refused)} of the {len(off)} -> rule B "
          f"{'is judged' if len(refused) >= 2 else 'is NOT judged (fewer than 2)'}.", ""]
    L += ["| frame | color | row | x | LR | G2 |", "|---|---|---|---|---|---|"]
    L += [f"| {s} | {p['color']} | {p['row']} | {p['x']} | {p['LR']} | {p['G2']} |" for s, p in off]
    L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="smoke test only")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    with Pool(a.jobs) as pool:
        res = list(pool.imap_unordered(one, stems, chunksize=2))
    res.sort(key=lambda r: r["stem"])
    out = OUT if not a.limit else OUT / "_smoke"
    out.mkdir(parents=True, exist_ok=True)
    (out / "frames.json").write_text(json.dumps(res, default=lambda o: list(o) if isinstance(o, tuple) else str(o)))
    with open(out / "barrels.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=["stem", "i", "color", "bbox", "height", "state", "readable", "clip_share", *STATS])
        wr.writeheader()
        for fr in res:
            for b in fr["barrels"]:
                wr.writerow(b)
    text = summary(res)
    (out / "summary.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
