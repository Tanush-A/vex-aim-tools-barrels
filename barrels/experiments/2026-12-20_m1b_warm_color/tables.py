#!/usr/bin/env python3
"""M1b step 1: the measuring tables, from the pixel table of ``pixels.py`` (and ``fit.json`` for the fitted numbers).
MEASURING ONLY: nothing is judged, no detector runs. Train frames only, brightness 1 out.

    python tables.py      -> results/2026-12-20_m1b_warm_color/measure.md
"""
from __future__ import annotations

import json
from collections import defaultdict

import cv2
import numpy as np

import common as C

from barrels import warmcolor as wc  # noqa: E402

LAMP_ORDER = {"warm": 0, "mid": 1, "cool": 2, "other": 3}
PART = {10: "orange barrel, lid (orange)", 11: "orange barrel, upper body (orange)", 12: "orange barrel, stripe (blue)", 13: "orange barrel, lower body (orange)",
        20: "blue barrel, lid (blue)", 21: "blue barrel, upper body (blue)", 22: "blue barrel, stripe (orange)", 23: "blue barrel, lower body (blue)"}
WANT = {10: 1, 11: 1, 12: 2, 13: 1, 20: 2, 21: 2, 22: 1, 23: 2}
BINS = [(-1, 0.02), (0.02, 0.06), (0.06, 0.10), (0.10, 0.15), (0.15, 0.20), (0.20, 0.30), (0.30, 1)]


def main():
    P = np.load(C.CACHE / "pixels.npz")
    F = json.loads((C.CACHE / "frames.json").read_text())
    B = json.loads((C.CACHE / "barrels.json").read_text())
    fit = json.loads((C.OUT / "fit.json").read_text())
    r1 = fit["rule1"]["all"]
    cfg = wc.WarmConfig(light=True, w0=r1["w0"], h1=r1["h1"], s1=r1["s1"])
    f, code, bi = P["f"], P["code"], P["bi"]
    rgb = np.ascontiguousarray(P["rgb"]).astype(np.uint8)
    hsv = cv2.cvtColor(rgb.reshape(-1, 1, 3), cv2.COLOR_RGB2HSV).reshape(-1, 3).astype(np.int32)
    H, S, V = hsv[:, 0], hsv[:, 1], hsv[:, 2]
    Hs = np.where(H > 150, H - 180, H)                  # orange's wrap undone: 178 reads -2
    q = np.log((rgb[:, 0].astype(np.float32) + 8) / (rgb[:, 2].astype(np.float32) + 8))
    nF = len(F)
    conds = [x["cond"] for x in F]
    order = sorted(set(conds), key=lambda c: (LAMP_ORDER[C.lamp_of(c)], c))
    nfr = {c: conds.count(c) for c in order}
    cond = np.array(conds)[f]
    lamp = np.array([x["lamp"] for x in F])
    w = np.array([x["w"] for x in F])
    ok = V >= 40
    off, off_a, off_b = code <= 1, code == 0, code == 1
    m_fixed, m_nc, m_wcc, m_wc = P["m_fixed"], P["m_nc"], P["m_wcc"], P["m_wc"]
    rel_bl = P["rel_bl"].astype(np.float32)
    lid = np.zeros(len(f), bool)                        # the middle of blue barrels that are cut or held, not hidden
    for b in B:
        if b["color"] == 2 and not b["plain"] and "occluded" not in b["flags"]:
            lid |= bi == b["gid"]
    target = np.isin(code, (20, 21, 23, 12)) | lid
    free_b = m_fixed == 0
    # rule 1 per pixel: the limits of the pixel's frame
    lim = np.array([wc.blue_limits(x, cfg, 103, 113) for x in w])
    rule1 = ok & (H >= lim[f, 0]) & (H <= 119) & (S >= lim[f, 1])
    pct = lambda v, p: float(np.percentile(v, p)) if len(v) else float("nan")

    L = ["# M1b step 1: where barrel paint and everything else sit in color, and how well each way separates them", "",
         "Made by `experiments/2026-12-20_m1b_warm_color/tables.py` from the pixel table of `pixels.py`. Measuring only: no detector was changed, nothing was judged.",
         f"{nF} in-scope train frames (brightness 1 out), {len(B)} labelled barrels. Hue 0 to 180 (orange's wrap undone: 178 reads -2), saturation and brightness 0 to 255, q = log((R + 8) / (B + 8)).",
         "Barrel parts are the middle 60 % of a PLAIN barrel's box, rows from the label box and the camera geometry. \"Off the barrels\" = below row 50 and off every label box",
         "(each grown a quarter width at the sides and above, half a height below), read on every fourth pixel both ways (counts are times 16): above the bottom 96 rows (walls, jars, tiles, far table) and inside them (the table).", "",
         "## 1. The light, read from the frame, by set (median over the set's frames)", "",
         "`above row 50` = (R - B) / (R + G + B) of the brightest 20 % of rows 0 to 49; `whole picture` = of the brightest 5 % of the picture; `reading` = the smaller of the two (what rule 1 uses);",
         "`correction's own` = log(mean red / mean blue) of the readable pixels, what the picture correction K removes half of.", "",
         "| set | frames | above row 50 | whole picture | reading: min / median / max | correction's own | table from the bottom rows, hue / S / V |", "|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for x in F:
        by[x["cond"]].append(x)
    for c in order:
        xs = by[c]
        md = lambda k: np.median([x[k] for x in xs])
        th = [x["table_hsv"] for x in xs if x["table_hsv"]]
        ws = [x["w"] for x in xs]
        L.append(f"| {c} | {len(xs)} | {md('w_top'):.2f} | {md('w_all'):.2f} | {min(ws):.2f} / {np.median(ws):.2f} / {max(ws):.2f} | {md('warm'):.2f} | "
                 f"{' / '.join(str(int(v)) for v in np.median(th, 0)) if th else '-'} |")

    L += ["", "## 2. Where the barrel paint sits, by set and part (plain barrels)", "",
          "Hue and saturation: 10th percentile / median / 90th. Painted = share of the part's pixels in the part's own color: by the fixed colors, in No-correction's final mask, after With-correction's color step (corrected picture, wider windows in patches), in With-correction's final mask.", "",
          "| set | part (its paint) | pixels | hue | saturation | brightness | q | fixed colors | No-correction final | With-correction color step | With-correction final |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in order:
        for k in PART:
            sel = (cond == c) & (code == k)
            if sel.sum() < 30:
                continue
            hh = Hs[sel] if WANT[k] == 1 else H[sel]
            p = lambda m: f"{100 * (m[sel] == WANT[k]).mean():.0f} %"
            L.append(f"| {c} | {PART[k]} | {sel.sum()} | {pct(hh, 10):.0f} / {np.median(hh):.0f} / {pct(hh, 90):.0f} | {pct(S[sel], 10):.0f} / {np.median(S[sel]):.0f} / {pct(S[sel], 90):.0f} | "
                     f"{np.median(V[sel]):.0f} | {np.median(q[sel]):.2f} | {p(m_fixed)} | {p(m_nc)} | {p(m_wcc)} | {p(m_wc)} |")

    def sep(title, note, rules, paint, zones=(("above the table band", off_a), ("in the table band", off_b))):
        out = ["", title, "", note, "", "| set | " + " | ".join(n for n, _ in rules) + " |", "|---|" + "---|" * len(rules)]
        for c in order:
            sc = cond == c
            cells = []
            for _, r in rules:
                bp = sc & paint
                cells.append((f"{100 * r[bp].mean():.0f} %" if bp.sum() else "-") + " / " + " + ".join(f"{16 * (r & sc & z).sum() / nfr[c]:.0f}" for _, z in zones))
            out.append(f"| {c} | " + " | ".join(cells) + " |")
        return out

    blue_paint = np.isin(code, (20, 21, 23, 12))
    hb = (H >= 95) & (H <= 119)
    L += ["", "## 3. How well each way separates paint from everything else, before any detector runs", "",
          "Every cell: share of the paint painted / pixels painted off the barrels per frame (above the table band + in the table band). Blue paint = the lid, upper and lower body of plain blue barrels and the stripe of plain orange ones."]
    L += sep("### 3a. What is painted blue today, and by the bases", "", [("fixed colors", m_fixed == 2), ("No-correction final", m_nc == 2), ("With-correction color step", m_wcc == 2), ("With-correction final", m_wc == 2)], blue_paint)
    L += sep("### 3b. A lower blue saturation floor everywhere (hue 95 to 119, brightness at least 40): plain wider ranges",
             "The floor that holds lamp-lit blue (25 to 45) paints tens of thousands of pixels of wall, white table and glass table in daylight; under the mid and warm lamps it paints almost nothing off the barrels.",
             [(f"S >= {s}", ok & hb & (S >= s)) for s in (25, 35, 45, 60, 80, 113)], blue_paint)
    L += sep(f"### 3c. Rule 1, blue follows the light (w0 {cfg.w0}, limits down to hue {cfg.h1}, saturation {cfg.s1}; before the size guard)", "",
             [("fixed colors", m_fixed == 2), ("fixed colors + rule 1", (m_fixed == 2) | (rule1 & free_b)), ("rule 1's new paint alone", rule1 & free_b)], blue_paint)
    L += ["", "### 3d. The same blue windows by the light reading (all frames of a bin pooled): new pixels off the barrels per frame, 90th percentile / largest frame (share of the target blue paint inside the window)", "",
          "Target blue paint = the plain parts above and the middle of blue barrels that are cut or held, not hidden. New = not painted blue by the fixed colors.", "",
          "| light reading | frames | places | " + " | ".join(f"hue {h}, S {s}" for h, s in ((95, 60), (95, 35), (95, 25), (80, 35), (80, 25))) + " |", "|---|---|---|" + "---|" * 5]
    place = np.array([x["place"] for x in F])
    for lo, hi in BINS:
        fs = np.nonzero((w >= lo) & (w < hi))[0]
        if not len(fs):
            continue
        infr = np.isin(f, fs)
        cells = []
        for h0, s0 in ((95, 60), (95, 35), (95, 25), (80, 35), (80, 25)):
            r = ok & (H >= h0) & (H <= 119) & (S >= s0)
            add = 16 * np.bincount(f[r & off & free_b & infr], minlength=nF)[fs]
            t = target & infr
            cells.append(f"{pct(add, 90):.0f} / {add.max()} ({100 * r[t].mean():.0f} %)")
        L.append(f"| {max(lo, -0.4):.2f} to {min(hi, 0.4):.2f} | {len(fs)} | {', '.join(sorted(set(place[fs])))} | " + " | ".join(cells) + " |")
    L += ["", "### 3e. Bluer than both sides, per pixel, before the size guard (and not reddish: q under 0.8), by the light reading", "",
          "New pixels off the barrels per frame: median / 90th percentile / largest frame; frames over 400 px; share of the target blue paint painted (of the target paint No-correction's final mask does not have).", "",
          "| light reading at least | frames | " + " | ".join(f"step {d}" for d in (0.5, 0.6, 0.8, 1.0)) + " |", "|---|---|" + "---|" * 4]
    for wlo in (0.10, 0.15, 0.20, 0.30):
        fs = np.nonzero(w >= wlo)[0]
        infr = np.isin(f, fs)
        cells = []
        for d in (0.5, 0.6, 0.8, 1.0):
            r = ok & (rel_bl >= d) & (q < 0.8)
            add = 16 * np.bincount(f[r & off & free_b & infr], minlength=nF)[fs]
            t = target & infr
            t2 = t & (m_nc != 2)
            cells.append(f"{np.median(add):.0f} / {pct(add, 90):.0f} / {add.max()}; {(add > 400).sum()} over; {100 * r[t].mean():.0f} % ({100 * r[t2].mean():.0f} %)")
        L.append(f"| {wlo:.2f} | {len(fs)} | " + " | ".join(cells) + " |")
    r = ok & (H >= cfg.h1) & (H <= 119) & (S >= cfg.s1)
    fs = np.nonzero(w >= cfg.w0 + cfg.ramp)[0]
    infr = np.isin(f, fs)
    add = 16 * np.bincount(f[r & off & free_b & infr], minlength=nF)[fs]
    t = target & infr
    L += ["", f"For comparison, rule 1's full limits (hue {cfg.h1}, saturation {cfg.s1}) in the {len(fs)} frames reading {cfg.w0 + cfg.ramp:.2f} or more: {np.median(add):.0f} / {pct(add, 90):.0f} / {add.max()}; "
          f"{(add > 400).sum()} over; {100 * r[t].mean():.0f} % ({100 * r[t & (m_nc != 2)].mean():.0f} %)."]

    lit = np.isin(code, (10, 11))
    L += sep("### 3f. Orange: a higher hue limit (hue 3 up to the limit, saturation at least 140): lit orange is the color of the wood and the tile",
             "Cell: share of the lid / of the upper body of plain orange barrels painted, then pixels painted off the barrels per frame (above the band + in the band).",
             [(f"hue <= {h}", ok & (Hs >= 3) & (Hs <= h) & (S >= 140)) for h in (13, 16, 18, 20)], code == 10)
    L += ["", "Lit orange against the table in stage 11's channel (median q): " + "; ".join(
        f"{c}: lid {np.median(q[(cond == c) & (code == 10)]):.2f}, upper body {np.median(q[(cond == c) & (code == 11)]):.2f}, table {np.median([x['table_q'] for x in by[c] if x['table_q'] is not None]):.2f}"
        for c in order if C.lamp_of(c) != "other" and ((cond == c) & (code == 10)).sum() > 30) + "."]

    L += ["", "### 3g. A saturation floor that depends on brightness: saturation of pixels with a blue hue (95 to 119), by brightness", "",
          "Blue paint (plain parts): saturation 10th percentile / median / 90th. Off the barrels: pixels per frame in that brightness range, and their saturation median / 90th / 99th.", "",
          "| light | brightness | blue paint pixels | blue paint saturation | off the barrels, px per frame | off the barrels, saturation |", "|---|---|---|---|---|---|"]
    pl_lamp = lamp[f]
    for g, name in (("warm", "warm lamp"), ("mid", "mid lamp"), ("cool", "cool lamp"), ("other", "window, overhead")):
        for lo, hi in ((40, 60), (60, 90), (90, 130), (130, 256)):
            inb = (pl_lamp == g) & hb & (V >= lo) & (V < hi)
            bp, ob = inb & blue_paint, inb & off
            if bp.sum() < 50:
                continue
            L.append(f"| {name} | {lo} to {hi - 1} | {bp.sum()} | {pct(S[bp], 10):.0f} / {np.median(S[bp]):.0f} / {pct(S[bp], 90):.0f} | {16 * ob.sum() / (lamp == g).sum():.0f} | "
                     f"{pct(S[ob], 50):.0f} / {pct(S[ob], 90):.0f} / {pct(S[ob], 99):.0f} |")

    L += ["", "## 4. The barrels the best versions miss that are hidden, cut or held: their colors and what would paint them", "",
          "The middle of the label box (60 % of the width, rows 15 % to 90 %); a hidden barrel's box also holds what hides it. State: Current / No-correction / With-correction (f found, o a box that is off, m missed).",
          "Hue and saturation: quartiles. Own color painted: fixed colors / No-correction final / With-correction color step / With-correction final.", "",
          "| frame | barrel | flags | state | light reading | hue | saturation | brightness | own color painted | rule 1 would paint blue | bluer than both sides by 0.8 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for b in B:
        st = b["state"]
        if b["plain"] or (st["No-correction"] == "found" and st["With-correction"] == "found"):
            continue
        sel = bi == b["gid"]
        if sel.sum() < 20:
            continue
        c = b["color"]
        hh = Hs[sel] if c == 1 else H[sel]
        L.append(f"| {b['stem'][5:]} | {'orange' if c == 1 else 'blue'} | {' '.join(b['flags'])} | {st['Current'][0]}{st['No-correction'][0]}{st['With-correction'][0]} | {w[b['f']]:.2f} | "
                 f"{pct(hh, 25):.0f} / {np.median(hh):.0f} / {pct(hh, 75):.0f} | {pct(S[sel], 25):.0f} / {np.median(S[sel]):.0f} / {pct(S[sel], 75):.0f} | {np.median(V[sel]):.0f} | "
                 f"{100 * (m_fixed[sel] == c).mean():.0f} / {100 * (m_nc[sel] == c).mean():.0f} / {100 * (m_wcc[sel] == c).mean():.0f} / {100 * (m_wc[sel] == c).mean():.0f} % | "
                 f"{100 * (rule1[sel] | (m_fixed[sel] == 2)).mean():.0f} % | {100 * (ok[sel] & (rel_bl[sel] >= 0.8) & (q[sel] < 0.8)).mean():.0f} % |")
    C.OUT.mkdir(parents=True, exist_ok=True)
    (C.OUT / "measure.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:60]))
    print("...", len(L), "lines ->", C.OUT / "measure.md")


if __name__ == "__main__":
    main()
