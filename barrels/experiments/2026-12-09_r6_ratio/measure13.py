#!/usr/bin/env python3
"""R6 ranks 1 and 3, part 0: the shared measuring step (plan: PREREG.md, committed before this script read a frame).

MEASURING ONLY: nothing is judged, nothing in the detector changes, no pixel is changed. Train frames only.

    python measure13.py collect [--jobs 3]     # read every train frame once: barrels.csv, candidates.csv, pixels.npz
    python measure13.py crops                  # a sheet of the off-barrel candidates on the trap frames (to name the traps)
    python measure13.py tables                 # the rank 1 and rank 3 tables from the CSVs + traps.json -> TABLES.md

What is read (PREREG.md, "Shared definitions"):
- per boxed barrel: the stripe band and the two body bands its row predicts (``contrast.row_bands``), over the middle
  60 % of the predicted width; per band the mean R, G, B of the usable pixels; the ratio vector
  v = log stripe - (log upper + log lower) / 2, mean removed, as (a, b) = (v.(1,0,-1)/sqrt2, v.(1,-2,1)/sqrt6);
- per stage 11 candidate (``contrast.find`` with the floor at 0.6): the same at its own row and column, and today's
  guards (``contrast.measure``);
- per frame: the bare table's median R, G, B (rows 240-479, outside every label box grown by 15 %, usable pixels);
- pixel samples for rank 3 (c): orange paint and table pixels as (log R/G, log B/G) with the offset 8 of
  ``contrast.features``.
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import json
import math
import zlib
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-09_r6_ratio"

from barrels import conditions as cnd, contrast as cn, counting as ct, geometry as geo, io, judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
FLOOR = 0.6
CFG = cn.ContrastConfig()
CFG06 = dataclasses.replace(CFG, strength_min=FLOOR)
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
E1 = np.array([1.0, 0.0, -1.0]) / math.sqrt(2)
E2 = np.array([1.0, -2.0, 1.0]) / math.sqrt(6)
CNAME = {ORANGE: "orange", BLUE: "blue"}
TABLE_ROW0 = 240
TABLE_GROW = 0.15


# ---------------------------------------------------------------- the reading

def band_rgb(rgb, good, r0, r1, c0, c1):
    """(mean R, G, B over the usable pixels, share usable) of rows [r0, r1), columns [c0, c1)."""
    h, w = good.shape
    r0, r1, c0, c1 = max(0, int(r0)), min(h, int(r1)), max(0, int(round(c0))), min(w, int(round(c1)))
    if r1 <= r0 or c1 <= c0:
        return None, 0.0
    g = good[r0:r1, c0:c1]
    n = int(g.sum())
    share = n / g.size
    if n == 0:
        return None, share
    px = rgb[r0:r1, c0:c1][g].astype(np.float64)
    return px.mean(0), share


def ratio(S, U, L):
    """The ratio vector of stripe means S against the body means U (upper) and L (lower): (a, b, length, angle)."""
    v = np.log(S) - (np.log(U) + np.log(L)) / 2
    v = v - v.mean()
    a, b = float(v @ E1), float(v @ E2)
    return a, b, math.hypot(a, b), math.degrees(math.atan2(b, a))


def read_at(rgb, good, rb, y, xc, w):
    """Every band reading of a barrel whose stripe's middle is on row y, centred on column xc, width w."""
    c0, c1 = xc - 0.3 * w, xc + 0.3 * w
    out = {}
    for k, (a, b) in (("s", (rb.s0[y], rb.s1[y])), ("u", (rb.u0[y], rb.u1[y])), ("l", (rb.l0[y], rb.l1[y]))):
        m, sh = band_rgb(rgb, good, a, b, c0, c1)
        out[k] = m
        out[k + "_share"] = sh
    out["readable"] = all(out[k] is not None and out[k + "_share"] >= CFG.band_valid for k in "sul")
    if out["readable"] and all(np.all(out[k] > 0) for k in "sul"):
        out["a"], out["b"], out["len"], out["ang"] = ratio(out["s"], out["u"], out["l"])
    else:
        out["readable"] = False
    return out


def match_row(rb, box, occluded):
    """The row whose predicted barrel best fits a label box (top and bottom; the top alone for an occluded box)."""
    x0, y0, x1, y1 = box
    ok = np.flatnonzero(rb.ok)
    if ok.size == 0:
        return None, None
    err = np.abs(rb.top[ok] - y0) + (0 if occluded else np.abs(rb.bottom[ok] - y1))
    i = int(np.argmin(err))
    y = int(ok[i])
    e = float(abs(rb.top[y] - y0) + abs(rb.bottom[y] - y1))
    return y, e


def pix_feat(px):
    x = px.astype(np.float64) + 8.0
    return np.stack([np.log(x[:, 0] / x[:, 1]), np.log(x[:, 2] / x[:, 1])], 1)


def one(stem):
    rng = np.random.default_rng(zlib.crc32(stem.encode()))
    frame = jg.load_frame(stem)
    rgb = np.asarray(frame.rgb)
    h, w = rgb.shape[:2]
    good = cn.usable(rgb, CFG)
    rb = cn.row_bands(CAM, h, CFG)
    label = io.load_boxes(stem, check_image=False)
    cond = ct.condition_of(stem)
    ci = cnd.info(cond)
    base = {"stem": stem, "condition": cond, "place": ci.place, "light": ci.light, "dim1": cond in DIM1,
            "negative": bool(label.get("negative", False)), "clean_frame": bool(label.get("clean", True))}
    barrels, pix = [], {"orange": [], "blue": [], "table": []}
    gts = label.get("barrels", [])
    for i, g in enumerate(gts):
        box = [float(v) for v in g["bbox"]]
        flags = list(g.get("flags", []))
        occ = "occluded" in flags
        color = g["color"]
        y, err = match_row(rb, box, occ)
        row = dict(base, barrel=i, color=color, bbox=" ".join(str(int(v)) for v in box), flags="|".join(flags), occluded=occ,
                   at_edge=box[0] <= 1 or box[2] >= w - 1)
        if y is None:
            barrels.append(dict(row, row=-1, readable=False, clean=False))
            continue
        hgt = rb.bottom[y] - rb.top[y]
        r = read_at(rgb, good, rb, y, (box[0] + box[2]) / 2, rb.width[y])
        row.update(row=y, match_err=round(err, 2), match_rel=round(err / max(hgt, 1), 3), pred_width=round(float(rb.width[y]), 1),
                   box_width=box[2] - box[0], readable=r["readable"],
                   s_share=round(r["s_share"], 3), u_share=round(r["u_share"], 3), l_share=round(r["l_share"], 3))
        row["clean"] = bool(r["readable"] and not occ and not row["at_edge"] and err <= 0.25 * hgt)
        for k in "sul":
            if r[k] is not None:
                row.update({f"{k}_R": round(float(r[k][0]), 2), f"{k}_G": round(float(r[k][1]), 2), f"{k}_B": round(float(r[k][2]), 2)})
        if r["readable"]:
            row.update(a=round(r["a"], 5), b=round(r["b"], 5), len=round(r["len"], 5), ang=round(r["ang"], 3))
        barrels.append(row)
        if row["clean"]:                 # pixel samples for rank 3 (c): paint pixels of the body bands / stripe band
            xc, ww = (box[0] + box[2]) / 2, rb.width[y]
            c0, c1 = max(0, int(round(xc - 0.3 * ww))), min(w, int(round(xc + 0.3 * ww)))
            body = [(rb.u0[y], rb.u1[y]), (rb.l0[y], rb.l1[y])]
            stripe = [(rb.s0[y], rb.s1[y])]
            for paint, bands in (("orange", body if color == "orange" else stripe), ("blue", stripe if color == "orange" else body)):
                for a, b in bands:
                    px = rgb[a:b, c0:c1][good[a:b, c0:c1]]
                    if len(px):
                        px = px[rng.choice(len(px), min(150, len(px)), replace=False)]
                        pix[paint].append(pix_feat(px))
    # the bare table: rows 240-479, outside every label box grown by 15 %
    free = np.zeros((h, w), bool)
    free[TABLE_ROW0:, :] = True
    for g in gts:
        x0, y0, x1, y1 = g["bbox"]
        gx, gy = TABLE_GROW * (x1 - x0), TABLE_GROW * (y1 - y0)
        free[max(0, int(y0 - gy)):int(y1 + gy) + 1, max(0, int(x0 - gx)):int(x1 + gx) + 1] = False
    sel = free & good
    tab = dict(base, n_px=int(sel.sum()))
    if sel.sum() >= 200:
        px = rgb[sel]
        med = np.median(px.astype(np.float64), 0)
        tab.update(R=float(med[0]), G=float(med[1]), B=float(med[2]))
        pix["table"].append(pix_feat(px[rng.choice(len(px), min(1500, len(px)), replace=False)]))
    # stage 11 candidates at the floor 0.6 (limit 60: every one is listed; the pipeline keeps the strongest 20)
    resp = cn.respond(rgb, CAM, CFG06)
    cands = cn.find(rgb, CAM, CFG06, resp=resp, limit=60)
    feat = cn.features(rgb, CFG.feat_offset, CFG.bright)
    crows = []
    for k, c in enumerate(cands):
        own = [i for i, g in enumerate(gts) if cn._inside(g["bbox"], c.x, c.row) and g["color"] == CNAME[c.color]]
        oth = [i for i, g in enumerate(gts) if cn._inside(g["bbox"], c.x, c.row) and g["color"] != CNAME[c.color]]
        kind = "on" if own else ("wrong" if oth else "off")
        r = read_at(rgb, good, rb, c.row, c.x + 0.5, c.width)
        info = cn.measure(c, resp, feat, CFG)
        crow = dict(base, cand=k, rank=k, color=CNAME[c.color], row=c.row, x=c.x, strength=round(c.strength, 4), share=round(c.share, 3),
                    strong=c.strength >= CFG.strength_min, kind=kind, barrel=(own or oth or [-1])[0],
                    box=" ".join(str(int(round(v))) for v in c.box), reasons="|".join(info.get("reasons", [])), readable=r["readable"])
        if r["readable"]:
            crow.update(a=round(r["a"], 5), b=round(r["b"], 5), len=round(r["len"], 5), ang=round(r["ang"], 3))
        crows.append(crow)
    return stem, barrels, tab, crows, {k: (np.concatenate(v) if v else np.zeros((0, 2))) for k, v in pix.items()}


def write_csv(path, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, "w", newline="") as f:
        wr = csv.DictWriter(f, keys)
        wr.writeheader()
        wr.writerows(rows)


def collect(jobs: int):
    frames = jg.train_frames()
    stems = sorted({s for v in frames.values() for s in v})
    jg.require_train(stems)
    OUT.mkdir(parents=True, exist_ok=True)
    B, T, C, P = [], [], [], {}
    with Pool(jobs) as pool:
        for n, (stem, barrels, tab, crows, pix) in enumerate(pool.imap_unordered(one, stems, chunksize=2)):
            B += barrels; T.append(tab); C += crows
            for k, v in pix.items():
                P[f"{stem}|{k}"] = v.astype(np.float32)
            if n % 40 == 0:
                print(n, "of", len(stems), flush=True)
    B.sort(key=lambda r: (r["stem"], r["barrel"])); T.sort(key=lambda r: r["stem"]); C.sort(key=lambda r: (r["stem"], r["cand"]))
    write_csv(HERE / "barrels.csv", B)
    write_csv(HERE / "candidates.csv", C)
    write_csv(HERE / "tables_px.csv", T)
    np.savez_compressed(OUT / "pixels.npz", **P)
    print(len(stems), "frames;", len(B), "barrels;", len(C), "candidates")


# ---------------------------------------------------------------- naming the traps (by looking, before any angle)

TRAP_FRAMES = ["4A8B_campus_light_neg_04", "4A8B_lampmid3_bathtile_clutter_01", "4A8B_lampmid3_bathtile_occl_02",
               "4A8B_lampmid6_bathtile_occl_02", "4A8B_lampwarm3_wood_occl_01", "4A8B_window_abpwhite_occlx_15",
               "4A8B_lampwarm6_glass_occl_02"]


def crops():
    """A sheet per frame group of every off-barrel candidate (strength, color, index) on the trap frames and on every
    glass and bathroom frame: the picture only, no angle. Written to results/2026-12-09_r6_ratio/crops/."""
    import cv2
    C = list(csv.DictReader(open(HERE / "candidates.csv")))
    want = [r for r in C if r["kind"] != "on" and (r["stem"] in TRAP_FRAMES or r["place"] in ("home_glass", "home_bathtile")
                                                   or r["negative"] == "True")]
    d = OUT / "crops"
    d.mkdir(parents=True, exist_ok=True)
    tiles = []
    for r in want:
        img = io.load_image(io.find_image(r["stem"]))
        x0, y0, x1, y1 = [float(v) for v in r["box"].split()]
        gx, gy = 0.6 * (x1 - x0), 0.4 * (y1 - y0)
        X0, Y0, X1, Y1 = int(max(0, x0 - gx)), int(max(0, y0 - gy)), int(min(img.shape[1], x1 + gx)), int(min(img.shape[0], y1 + gy))
        crop = img[Y0:Y1, X0:X1].copy()
        cv2.rectangle(crop, (int(x0 - X0), int(y0 - Y0)), (int(x1 - X0), int(y1 - Y0)), (0, 255, 0) if r["color"] == "orange" else (255, 0, 255), 1)
        sy = int(float(r["row"]) - Y0)
        cv2.line(crop, (0, sy), (6, sy), (0, 0, 255), 2)
        crop = cv2.resize(crop, (200, int(200 * crop.shape[0] / max(1, crop.shape[1]))))
        crop = cv2.resize(crop, (200, 200)) if crop.shape[0] > 200 else np.pad(crop, ((0, 200 - crop.shape[0]), (0, 0), (0, 0)))
        lab = np.full((36, 200, 3), 255, np.uint8)
        cv2.putText(lab, r["stem"][5:][:30], (2, 13), cv2.FONT_HERSHEY_SIMPLEX, 0.36, (0, 0, 0), 1)
        cv2.putText(lab, f"#{r['cand']} {r['color']} s={float(r['strength']):.2f} {r['kind']}", (2, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 0, 0), 1)
        tiles.append(np.vstack([lab, crop]))
    per = 24
    for p in range(0, len(tiles), per):
        part = tiles[p:p + per]
        while len(part) % 6:
            part.append(np.full_like(tiles[0], 255))
        rows = [np.hstack(part[i:i + 6]) for i in range(0, len(part), 6)]
        cv2.imwrite(str(d / f"sheet_{p // per:02d}.png"), np.vstack(rows))
    print(len(tiles), "crops ->", d)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["collect", "crops", "tables"])
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    if a.what == "collect":
        collect(a.jobs)
    elif a.what == "crops":
        crops()
    else:
        import tables13
        tables13.main("prereg")
        tables13.main("fixed")
