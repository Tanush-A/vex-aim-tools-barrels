#!/usr/bin/env python3
"""R6 step 1, measuring only (plan: PREREG.md, "Step 1"). Nothing is judged; no detector setting changes.

For each statistic, per color, an evidence map E(y, x): the strength stage 11 ranks candidates by, where the share of
the counting window passes (>= 0.5), else 0.
  OLD          today's ``contrast.respond``: per-pixel log((R + 8) / (B + 8)), pixels under V 25 dropped.
  NEW          ``contrast_weighted.respond``: band values log((sum R + 8n) / (sum B + 8n)), no brightness floor;
               strength set to 0 where the window's sandwich is under 5 x its own noise (model sigma 2.0).  PRIMARY.
  report only: NEW with k 0 (no noise check); offsets 0, 2, 16; the black level subtracted (offset 2 after it);
               the noise figure from the band's own spread instead of the model.
A true stripe (a labelled barrel) gets the largest E of its color over its stripe zone (the middle 70 % of its box's
columns, rows 0.35-0.80 of its height). An empty frame gets the largest E of either color anywhere. A true stripe
CLEARS when its E is at least the floor 1.15 and above the best empty-frame window (of its set; and pooled over every
empty frame in scope). Brightness 1 is not read at all.

    python measure.py [--jobs 3]
Writes results/2026-12-09_r6_weighted/measure.md and measure.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from barrels import contrast as cn, contrast_weighted as cw, counting as ct, geometry as geo, judge as jg
from barrels.io import BLUE, ORANGE

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-09_r6_weighted"
CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
FLOOR = CFG.strength_min
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
SETS = {"ottoman mid 3": ("lampmid3_ottoman",), "black table": ("window_black",),
        "brightness 3": ("lampcool3_wood", "lampmid3_wood", "lampwarm3_wood", "lampmid3_glass", "lampmid3_bathtile")}
STATS = ["OLD", "NEW", "NEW k0", "NEW o0", "NEW o2", "NEW o16", "NEW black", "NEW own-spread"]
BLACK: dict = {}


def set_of(stem: str) -> str:
    c = ct.condition_of(stem)
    for k, v in SETS.items():
        if c in v:
            return k
    return "control (other places, not brightness 1)"


def own_spread_z(rgb, rb, offset, cfg, valid_cols):
    """z with the noise figure from the band's own pixel spread over the window (R, B variances and covariance)."""
    x = np.asarray(rgb, np.float64)
    keep = (np.asarray(rgb).max(-1) < cfg.clip).astype(np.float64)
    R, B = x[..., 0] * keep, x[..., 2] * keep
    chans = [R, B, keep, R * R, B * B, R * B]
    cs = [cw._vsum(c) for c in chans]
    vals, vars_ = [], []
    for a, b in ((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)):
        sums = [cw._hsum(np.where(valid_cols, c[b] - c[a], 0.0), rb.half) for c in cs]
        sr, sb, n, srr, sbb, srb = sums
        nn = np.maximum(n, 1.0)
        vr = np.maximum(srr / nn - (sr / nn) ** 2, 0.0) * n          # Var(sum R) = n s_R^2
        vb = np.maximum(sbb / nn - (sb / nn) ** 2, 0.0) * n
        cov = (srb / nn - (sr / nn) * (sb / nn)) * n
        num, den = sr + offset * n, sb + offset * n
        num, den = np.maximum(num, 0.1 * nn), np.maximum(den, 0.1 * nn)
        vals.append(np.where(n > 0, np.log(num / den), 0.0))
        vars_.append(np.where(n > 1, vr / num ** 2 + vb / den ** 2 - 2 * cov / (num * den), np.inf))
    zu = (vals[1] - vals[0]) / np.sqrt(np.maximum(vars_[1] + vars_[0], 1e-12))
    zl = (vals[2] - vals[0]) / np.sqrt(np.maximum(vars_[2] + vars_[0], 1e-12))
    return zu, zl


def evidence(rgb) -> dict:
    """{stat: {color: E map}}."""
    rgb = np.asarray(rgb)
    rb = cn.row_bands(CAM, rgb.shape[0], CFG)
    out = {}

    def ev(resp):
        return {c: np.where(resp.share[c] >= CFG.width_share, resp.strength[c], 0.0) for c in (ORANGE, BLUE)}
    out["OLD"] = ev(cn.respond(rgb, CAM, CFG, rb))
    new = cw.respond(rgb, CAM, CFG, rb, offset=8.0, sigma=2.0, k=5.0)
    out["NEW"] = ev(new)
    out["NEW k0"] = {c: np.where(new.share[c] >= CFG.width_share, new.raw_strength[c], 0.0) for c in (ORANGE, BLUE)}
    for o in (0.0, 2.0, 16.0):
        out[f"NEW o{int(o)}"] = ev(cw.respond(rgb, CAM, CFG, rb, offset=o, sigma=2.0, k=5.0))
    blk = np.clip(rgb.astype(np.float64) - np.array([BLACK["R"], BLACK["G"], BLACK["B"]]), 0, None)
    # clipped pixels keep their clip status from the original picture
    blk[np.asarray(rgb).max(-1) >= CFG.clip] = 255.0
    out["NEW black"] = ev(cw.respond(blk, CAM, CFG, rb, offset=2.0, sigma=2.0, k=5.0))
    # own spread: the same per-column share and strength as NEW k0, the noise check from the band's own spread
    valid = np.repeat(rb.ok[:, None], rgb.shape[1], axis=1)
    for (a, b), (sr, sb, n) in zip(((rb.s0, rb.s1), (rb.u0, rb.u1), (rb.l0, rb.l1)), cw.band_sums(rgb, rb, CFG.clip)):
        valid = valid & (n >= CFG.band_valid * np.maximum(b - a, 1)[:, None])
    zu, zl = own_spread_z(rgb, rb, 8.0, CFG, valid)
    out["NEW own-spread"] = {}
    for c, sgn in ((ORANGE, 1.0), (BLUE, -1.0)):
        z = np.nan_to_num(np.maximum(np.minimum(sgn * zu, sgn * zl), 0.0), nan=0.0, posinf=0.0)
        out["NEW own-spread"][c] = np.where((new.share[c] >= CFG.width_share) & (z >= 5.0), new.raw_strength[c], 0.0)
    return out


def black_level(rgb) -> dict:
    """Per channel, the 0.1th percentile of the pixels below the horizon gate row, and the mean R, G, B of the darkest
    1 % of them (by brightest channel): is black neutral, and how far above 0 is it?"""
    a = np.asarray(rgb)[CFG.top_row:].reshape(-1, 3).astype(np.float64)
    v = a.max(-1)
    dark = a[v <= np.percentile(v, 1)]
    return {"p01": [float(np.percentile(a[:, i], 0.1)) for i in range(3)], "darkest1": [float(x) for x in dark.mean(0)],
            "v_under25": float(np.mean(v < 25))}


def task(stem):
    f = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts = truth.gts[stem]
    E = evidence(f.rgb)
    h, w = f.rgb.shape[:2]
    rb = cn.row_bands(CAM, h, CFG)
    pos = []
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        bw, bh = x1 - x0, y1 - y0
        xa, xb = int(max(0, x0 + 0.15 * bw)), int(min(w, x1 - 0.15 * bw))
        ya, yb = int(max(0, y0 + 0.35 * bh)), int(min(h, y0 + 0.80 * bh + 1))
        row = {"color": int(g.color), "bbox": list(g.bbox), "searchable": bool(xb > xa and yb > ya and rb.ok[ya:yb].any())}
        for s in STATS:
            row[s] = float(E[s][g.color][ya:yb, xa:xb].max()) if xb > xa and yb > ya else 0.0
        pos.append(row)
    # off-barrel windows: stripe points outside every labelled box grown by half a width at the sides, 20 % in height
    off = np.ones((h, w), bool)
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        bw, bh = x1 - x0, y1 - y0
        off[max(0, int(y0 - 0.2 * bh)):int(y1 + 0.2 * bh) + 1, max(0, int(x0 - 0.5 * bw)):int(x1 + 0.5 * bw) + 1] = False
    neg = {s: max(float(E[s][c][off].max()) if off.any() else 0.0 for c in (ORANGE, BLUE)) for s in STATS}
    return {"stem": stem, "set": set_of(stem), "empty": not gts, "clean": bool(truth.clean[stem]), "pos": pos, "neg": neg,
            "black": black_level(f.rgb)}


def _init(black):
    BLACK.update(black)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    stems = [s for s in jg.train_frames()["ordinary"] if ct.condition_of(s) not in DIM1]
    # the black level for "NEW black": first pass over the dim sets only (report-only variant)
    dim = [s for s in stems if set_of(s) in SETS]
    with Pool(a.jobs) as pool:
        bl = pool.map(lambda_black, dim)
    black = {k: float(np.median([b["p01"][i] for b in bl])) for i, k in enumerate("RGB")}
    print("black level (median over the dim sets of the per-frame 0.1th percentile):", black)
    with Pool(a.jobs, initializer=_init, initargs=(black,)) as pool:
        rows = list(pool.imap_unordered(task, stems, chunksize=2))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "measure.json").write_text(json.dumps({"black": black, "rows": rows}))
    (OUT / "measure.md").write_text(report(rows, black))
    print(report(rows, black))
    return 0


def lambda_black(stem):
    return black_level(jg.load_frame(stem).rgb)


def report(rows, black) -> str:
    by = defaultdict(list)
    for r in rows:
        by[r["set"]].append(r)
    names = list(SETS) + ["control (other places, not brightness 1)"]
    pooled = {s: max(r["neg"][s] for r in rows if r["empty"]) for s in STATS}
    L = ["# R6 step 1: true stripes against empty-frame windows", "",
         f"Black level used by 'NEW black' (median over the dim sets of each frame's 0.1th percentile, R G B): {black}", "",
         "E = the strength stage 11 ranks by, where the window's share passes (0 elsewhere). A true stripe CLEARS when its E is "
         f">= {FLOOR} (the floor) and above the best empty-frame window. 'set' = against that set's own empty frames; 'pooled' = "
         "against every empty frame in scope.", ""]
    L += ["## Primary: OLD against NEW", "", "| set | true stripes (searchable) | empty frames | best empty OLD | best empty NEW | clears OLD (set / pooled) | clears NEW (set / pooled) | at floor OLD | at floor NEW |", "|---|---|---|---|---|---|---|---|---|"]
    tot = {"OLD": 0, "NEW": 0}
    detail = {}
    for nm in names:
        R = by.get(nm, [])
        P = [p for r in R for p in r["pos"]]
        em = [r for r in R if r["empty"]]
        best = {s: max([r["neg"][s] for r in em], default=0.0) for s in STATS}
        detail[nm] = (P, best, em)
        c = {s: (sum(1 for p in P if p[s] >= FLOOR and p[s] > best[s]), sum(1 for p in P if p[s] >= FLOOR and p[s] > pooled[s])) for s in STATS}
        fl = {s: sum(1 for p in P if p[s] >= FLOOR) for s in STATS}
        if nm in SETS:
            tot["OLD"] += c["OLD"][0]
            tot["NEW"] += c["NEW"][0]
        L.append(f"| {nm} | {len(P)} ({sum(p['searchable'] for p in P)}) | {len(em)} ({sum(r['clean'] for r in em)} clean) | {best['OLD']:.2f} | {best['NEW']:.2f} | "
                 f"{c['OLD'][0]} / {c['OLD'][1]} | {c['NEW'][0]} / {c['NEW'][1]} | {fl['OLD']} | {fl['NEW']} |")
    L += ["", f"Pooled best empty-frame window: OLD {pooled['OLD']:.2f}, NEW {pooled['NEW']:.2f}.", "",
          f"**Stop condition (PREREG): NEW clears {tot['NEW']} of the three sets' true stripes against their own empty frames, OLD {tot['OLD']}; "
          f"gain {tot['NEW'] - tot['OLD']:+d}; the plan needs +5 or more. {'STOP: not better' if tot['NEW'] - tot['OLD'] < 5 else 'GO: step 2 may run'}.**", ""]
    L += ["## Every statistic (report only except OLD and NEW): clears against the set's own empty frames / pooled; best empty-frame window", "",
          "| set | " + " | ".join(STATS) + " |", "|" + "---|" * (len(STATS) + 1)]
    for nm in names:
        P, best, em = detail[nm]
        cells = []
        for s in STATS:
            a = sum(1 for p in P if p[s] >= FLOOR and p[s] > best[s])
            b = sum(1 for p in P if p[s] >= FLOOR and p[s] > pooled[s])
            cells.append(f"{a} / {b}; {best[s]:.2f}")
        L.append(f"| {nm} ({len(P)}) | " + " | ".join(cells) + " |")
    L += ["", "Pooled best empty-frame window: " + ", ".join(f"{s} {pooled[s]:.2f}" for s in STATS), ""]
    L += ["## Secondary negatives: the best off-barrel window in frames WITH barrels (stripe points outside every labelled box grown by half a width)", "",
          "| set | " + " | ".join(f"{s}: best off-barrel; clears" for s in ("OLD", "NEW", "NEW k0", "NEW own-spread")) + " |", "|---|---|---|---|---|"]
    for nm in names:
        P, best, em = detail[nm]
        R = by.get(nm, [])
        cells = []
        for s in ("OLD", "NEW", "NEW k0", "NEW own-spread"):
            off = max([r["neg"][s] for r in R if not r["empty"]], default=0.0)
            cells.append(f"{off:.2f}; {sum(1 for p in P if p[s] >= FLOOR and p[s] > max(off, best[s]))}")
        L.append(f"| {nm} | " + " | ".join(cells) + " |")
    L += ["", "## Per empty frame: the best window (OLD, NEW, NEW k0)", "", "| frame | clean | OLD | NEW | NEW k0 | NEW own-spread |", "|---|---|---|---|---|---|"]
    for r in sorted((r for r in rows if r["empty"]), key=lambda r: r["stem"]):
        L.append(f"| {r['stem']} | {r['clean']} | {r['neg']['OLD']:.2f} | {r['neg']['NEW']:.2f} | {r['neg']['NEW k0']:.2f} | {r['neg']['NEW own-spread']:.2f} |")
    L += ["", "## Per true stripe in the three sets (E under OLD, NEW, NEW k0, NEW o0, NEW black)", "", "| frame | color | box | OLD | NEW | k0 | o0 | black |", "|---|---|---|---|---|---|---|---|"]
    for nm in SETS:
        for r in sorted(by.get(nm, []), key=lambda r: r["stem"]):
            for p in r["pos"]:
                L.append(f"| {r['stem']} | {'orange' if p['color'] == ORANGE else 'blue'} | {p['bbox']} | {p['OLD']:.2f} | {p['NEW']:.2f} | {p['NEW k0']:.2f} | {p['NEW o0']:.2f} | {p['NEW black']:.2f} |")
    L += ["", "## The black level, per set (median over frames)", "", "| set | 0.1th pct R G B | darkest 1 % mean R G B | share of pixels with V < 25 |", "|---|---|---|---|"]
    for nm in names:
        R = by.get(nm, [])
        if R:
            p = np.median([r["black"]["p01"] for r in R], 0)
            d = np.median([r["black"]["darkest1"] for r in R], 0)
            v = np.median([r["black"]["v_under25"] for r in R])
            L.append(f"| {nm} | {p[0]:.1f} {p[1]:.1f} {p[2]:.1f} | {d[0]:.1f} {d[1]:.1f} {d[2]:.1f} | {v:.2f} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    sys.exit(main())
