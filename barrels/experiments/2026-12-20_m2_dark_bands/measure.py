#!/usr/bin/env python3
"""M2 step 1: MEASURING ONLY. Nothing is judged, no detector is changed, no pixel is changed. Train frames only;
brightness 1 is never opened.

    python measure.py collect [--jobs 3] [--limit N]   # every in-scope train frame once -> results/2026-12-20_m2_dark_bands/measure.json
    python measure.py noise [--jobs 3]                  # the noise formula against re-shot copies -> noise.json
    python tables.py                                    # measure.md from the two files (no frame is opened)

Two readings of stage 11's three bands (stripe, body above, body below):

- TODAY: ``contrast.respond`` as it runs (per pixel log((R + 8) / (B + 8)), pixels darker than 25 left out).
- SUMS at offset o (``contrast_dark``): R and B averaged over the band and the counting window first, then
  log((mean R + o) / (mean B + o)); dark pixels are read. o = 8, 4, 2, 1, 0. With each side's spread under the
  camera-matched noise model.

Per labelled barrel: both readings at its stripe (the best point of its stripe zone: the middle 70 % of its box's
columns, rows 0.35 to 0.80 of its height), each side on its own, the bands' brightness, each side's spread; and whether
Current, No-correction and With-correction found it (their stored clean boxes).

Per frame and offset: every place that would be a candidate under a loose setting of the new reading (width share at
least 0.5, the smaller side at least 0.6, each side at least 3 (and 5) times its own spread), with stage 11's own two
checks, marked on a barrel / on a barrel of the other color / off every barrel, and whether stage 11 already has a
candidate there or a version already has a box there. The tables read stricter floors from these.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import replace
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m2_dark_bands"

from barrels import conditions as cnd, contrast as cn, contrast_asym as ca, contrast_dark as cd, counting as ct, flicker as fk, geometry as geo  # noqa: E402
from barrels import judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
CNAME = {ORANGE: "orange", BLUE: "blue"}
OFFSETS = (8.0, 4.0, 2.0, 1.0, 0.0)
KS = (3.0, 5.0)                 # candidates are collected with each side at least this many times its own spread
F_LOW = 0.6                     # ... and the smaller side at least this; the tables read floors from here up
LIMIT = 60                      # at most this many candidates a frame and setting, the strongest first
BASES = {"Current": "results/versions/today/boxes.json",
         "No-correction": "results/2026-12-13_c2/clean_vs_today/C2/boxes.json",
         "With-correction": "results/2026-12-13_c2/clean_vs_today/N2/boxes.json"}
SEEDS = tuple(range(1, 11))     # the noise check: ten re-shot copies
_S: dict = {}


def in_scope() -> list[str]:
    stems = [s for s in sorted(jg.train_frames()[cnd.ORDINARY]) if ct.condition_of(s) not in DIM1]     # brightness 1 is never opened
    jg.require_train(stems)
    return stems


def zone(bbox, h: int, w: int) -> tuple[int, int, int, int]:
    x0, y0, x1, y1 = bbox
    bw, bh = x1 - x0, y1 - y0
    return int(max(0, x0 + 0.15 * bw)), int(min(w, x1 - 0.15 * bw)), int(max(0, y0 + 0.35 * bh)), int(min(h, y0 + 0.80 * bh + 1))


def best_point(strength: np.ndarray, share: np.ndarray, z: tuple) -> tuple[int, int, bool] | None:
    """The point of the zone with the largest strength among those whose width share passes; without one, the largest
    strength of the zone (third value False)."""
    xa, xb, ya, yb = z
    if xb <= xa or yb <= ya:
        return None
    st, sh = strength[ya:yb, xa:xb], share[ya:yb, xa:xb]
    e = np.where(sh >= CFG.width_share, st, 0.0)
    ok = bool(e.max() > 0)
    i, j = np.unravel_index(int(np.argmax(e if ok else st)), st.shape)
    return ya + int(i), xa + int(j), ok


def cell_means(rgb: np.ndarray, kp: np.ndarray, c: cn.Candidate, rb: cn.RowBands) -> dict:
    """Mean R and mean B of the not-clipped pixels of a candidate's three cells (the middle 60 % of the predicted width,
    the band's rows): what ``contrast.measure`` reads its own colors from."""
    h, w = kp.shape
    y = c.row
    xa, xb = max(0, int(round(c.x + 0.5 - 0.3 * c.width))), min(w, int(round(c.x + 0.5 + 0.3 * c.width)))
    out = {}
    for name, (a, b) in (("stripe", (rb.s0[y], rb.s1[y])), ("upper", (rb.u0[y], rb.u1[y])), ("lower", (rb.l0[y], rb.l1[y]))):
        g = kp[a:b, xa:xb]
        if xb <= xa or int(g.sum()) < 4:
            out[name] = None
            continue
        px = rgb[a:b, xa:xb][g].astype(np.float64)
        out[name] = (float(px[:, 0].mean()), float(px[:, 2].mean()))
    return out


def orange_part(cells: dict, color: int, offset: float) -> float | None:
    """The channel of the part that should be orange (an orange barrel's body, a blue barrel's stripe), from cell means
    at this offset."""
    def ch(v):
        return float(np.log(max(v[0] + offset, cd.MEAN_FLOOR) / max(v[1] + offset, cd.MEAN_FLOOR)))
    if color == BLUE:
        return None if cells["stripe"] is None else ch(cells["stripe"])
    if cells["upper"] is None or cells["lower"] is None:
        return None
    return (ch(cells["upper"]) + ch(cells["lower"])) / 2


def at(rd: cd.Reading, color: int, y: int, x: int) -> dict:
    sgn = 1.0 if color == ORANGE else -1.0
    return {"A": round(float(sgn * rd.du[y, x]), 3), "B": round(float(sgn * rd.dl[y, x]), 3), "sA": round(float(rd.su[y, x]), 4),
            "sB": round(float(rd.sl[y, x]), 4), "share": round(float(rd.share[color][y, x]), 3)}


def bands_at(sm: cd.Sums, y: int, x: int) -> dict:
    return {"Vm": [round(float(b[y, x]), 1) for b in sm.bright], "Rm": [round(float(w[0][y, x]), 1) for w in sm.win],
            "Bm": [round(float(w[1][y, x]), 1) for w in sm.win]}


def read_frame(rgb: np.ndarray, gts: list, stored: dict) -> dict:
    h, w = rgb.shape[:2]
    rb = cn.row_bands(CAM, h, CFG)
    resp = cn.respond(rgb, CAM, CFG, rb)
    own = cn.find(rgb, CAM, CFG, resp=resp)
    feat = cn.features(rgb, CFG.feat_offset, CFG.bright)
    for c in own:
        cn.measure(c, resp, feat, CFG)
    du, dl = ca.side_differences(resp, CFG)
    _, _, _, valid_today = cn.band_means(resp.chan, resp.good, rb, CFG)
    readable = cn._hmean(valid_today.astype(np.float64), rb.half)
    side = {color: (cn._hmean(np.maximum(sgn * du, 0.0), rb.half), cn._hmean(np.maximum(sgn * dl, 0.0), rb.half)) for color, sgn in ((ORANGE, 1.0), (BLUE, -1.0))}
    sm = cd.sums(rgb, CAM, CFG, rb, bright=True)
    rds = {o: cd.read(sm, CAM, CFG, o) for o in OFFSETS}
    states = {v: ct.classify_frame("", stored[v], gts, True).gt for v in stored}
    barrels = []
    for i, g in enumerate(gts):
        z = zone(g.bbox, h, w)
        row = {"i": i, "color": CNAME[g.color], "bbox": [int(v) for v in g.bbox], "flags": sorted(g.flags),
               "states": {v: states[v][i] for v in states}, "searchable": bool(z[1] > z[0] and z[3] > z[2] and rb.ok[z[2]:z[3]].any())}
        p = best_point(resp.strength[g.color], resp.share[g.color], z)
        if p is not None:
            y, x, ok = p
            row["today"] = {"p": [y, x], "share_ok": ok, "strength": round(float(resp.strength[g.color][y, x]), 3), "share": round(float(resp.share[g.color][y, x]), 3),
                            "up": round(float(side[g.color][0][y, x]), 3), "low": round(float(side[g.color][1][y, x]), 3), "readable": round(float(readable[y, x]), 3)}
        row["sums"] = {}
        for o, rd in rds.items():
            p = best_point(cd.strength(rd)[g.color], rd.share[g.color], z)
            if p is None:
                continue
            y, x, ok = p
            row["sums"][f"{o:g}"] = {"p": [y, x], "share_ok": ok, **at(rd, g.color, y, x), **bands_at(sm, y, x)}
        if "8" in row["sums"]:                  # one common point (the best point at offset 8) read at every offset: the arithmetic check
            y, x = row["sums"]["8"]["p"]
            row["common"] = {f"{o:g}": at(rd, g.color, y, x) for o, rd in rds.items()}
        barrels.append(row)
    cands = {}
    cfg_low = replace(CFG, strength_min=F_LOW)
    for o, rd in rds.items():
        for k in KS:
            r = cn.Response(resp.chan, sm.keep, rd.score, rd.share, cd.strength(rd, k), rb, None, None, None, None, rgb)
            rows = []
            for c in cn.find(rgb, CAM, cfg_low, resp=r, limit=LIMIT):
                info = cn.measure(c, r, feat, CFG)
                mine = [i for i, g in enumerate(gts) if cn._inside(g.bbox, c.x, c.row) and g.color == c.color]
                oth = [i for i, g in enumerate(gts) if cn._inside(g.bbox, c.x, c.row) and g.color != c.color]
                op = orange_part(cell_means(rgb, sm.keep, c, rb), c.color, o)
                rows.append({"color": CNAME[c.color], "row": c.row, "x": c.x, **at(rd, c.color, c.row, c.x), **bands_at(sm, c.row, c.x),
                             "kind": "on" if mine else ("wrong" if oth else "off"), "gt": (mine or oth or [-1])[0],
                             "reasons": list(info.get("reasons", [])), "orange8": None if info.get("orange_part") is None else round(float(info["orange_part"]), 3),
                             "orange_o": None if op is None else round(op, 3),
                             "s11_point": bool(resp.strength[c.color][c.row, c.x] >= CFG.strength_min and resp.share[c.color][c.row, c.x] >= CFG.width_share),
                             "in_s11": bool(any(cn._inside(q.box, c.x, c.row) for q in own)),
                             "in_box": {v: bool(any(cn._inside(b.bbox, c.x, c.row) for b in stored[v])) for v in stored},
                             "box": [round(float(v), 1) for v in c.box]})
            cands[f"{o:g}|{k:g}"] = rows
    s11 = [{"color": CNAME[c.color], "row": c.row, "x": c.x, "strength": round(c.strength, 3), "reasons": list(c.info.get("reasons", []))} for c in own]
    return {"kind": sm.kind, "barrels": barrels, "cands": cands, "s11": s11}


def setup():
    import cv2
    cv2.setNumThreads(1)
    _S["stored"] = {v: json.loads((ROOT / p).read_text()) for v, p in BASES.items()}


def _one(stem):
    frame = jg.load_frame(stem)
    truth = jg.load_truth([stem])
    gts = truth.gts[stem]
    stored = {v: [Barrel(color=c, bbox=tuple(b), source=s) for c, b, s in _S["stored"][v].get(stem, [])] for v in BASES}
    cond = ct.condition_of(stem)
    out = read_frame(frame.rgb, gts, stored)
    out.update(stem=stem, condition=cond, place=cnd.info(cond).place, negative=not gts, clean=bool(truth.clean[stem]))
    return out


def collect(jobs: int, limit: int = 0):
    stems = in_scope()
    if limit:
        stems = stems[::max(1, len(stems) // limit)]
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    with Pool(jobs, initializer=setup) as pool:
        for n, r in enumerate(pool.imap_unordered(_one, stems, chunksize=2)):
            rows.append(r)
            if n % 30 == 0:
                print(n, "of", len(stems), flush=True)
    rows.sort(key=lambda r: r["stem"])
    name = "measure.json" if not limit else "measure_smoke.json"
    (OUT / name).write_text(json.dumps({"offsets": OFFSETS, "ks": KS, "f_low": F_LOW, "frames": rows}))
    print(len(rows), "frames ->", OUT / name)


# ---------------------------------------------------------------- the noise formula against re-shot copies

def _noise_one(stem):
    """Per point (each labelled barrel's best point at offset 8, and a fixed grid of other stripe points) and offset:
    the model's spread of each side on the clean photo, and the spread actually seen over ten copies of the photo
    re-shot with the camera-matched noise (``flicker.reshot(..., "cal")``, the copies ``check.py --noise cal`` reads)."""
    import cv2
    cv2.setNumThreads(1)
    frame = jg.load_frame(stem)
    gts = jg.load_truth([stem]).gts[stem]
    rgb = frame.rgb
    h, w = rgb.shape[:2]
    rb = cn.row_bands(CAM, h, CFG)
    sm = cd.sums(rgb, CAM, CFG, rb, bright=True)
    rds = {o: cd.read(sm, CAM, CFG, o) for o in OFFSETS}
    pts = []
    for g in gts:
        p = best_point(cd.strength(rds[8.0])[g.color], rds[8.0].share[g.color], zone(g.bbox, h, w))
        if p is not None and rb.ok[p[0]]:
            pts.append((p[0], p[1], "barrel"))
    for y in (110, 150, 200, 260, 330):
        for x in (80, 240, 400, 560):
            if rb.ok[y] and sm.valid[y, x]:
                pts.append((y, x, "grid"))
    seen = {o: [] for o in OFFSETS}
    for seed in SEEDS:
        fn = fk.reshot(frame, seed, stem, "cal")
        smn = cd.sums(fn.rgb, CAM, CFG, rb, kind=sm.kind)
        for o in OFFSETS:
            rd = cd.read(smn, CAM, CFG, o)
            seen[o].append([(float(rd.du[y, x]), float(rd.dl[y, x])) for y, x, _ in pts])
    rows = []
    for n, (y, x, what) in enumerate(pts):
        row = {"p": [y, x], "what": what, **bands_at(sm, y, x), "o": {}}
        for o in OFFSETS:
            a = np.array(seen[o])[:, n, :]
            row["o"][f"{o:g}"] = {"model": [round(float(rds[o].su[y, x]), 4), round(float(rds[o].sl[y, x]), 4)], "seen": [round(float(v), 4) for v in a.std(0, ddof=1)],
                                  "clean": [round(float(rds[o].du[y, x]), 3), round(float(rds[o].dl[y, x]), 3)], "mean": [round(float(v), 3) for v in a.mean(0)]}
        rows.append(row)
    return {"stem": stem, "condition": ct.condition_of(stem), "kind": sm.kind, "points": rows}


def noise(jobs: int, every: int = 4):
    stems = in_scope()[::every]
    OUT.mkdir(parents=True, exist_ok=True)
    with Pool(jobs) as pool:
        rows = list(pool.imap_unordered(_noise_one, stems, chunksize=1))
    rows.sort(key=lambda r: r["stem"])
    (OUT / "noise.json").write_text(json.dumps({"seeds": SEEDS, "every": every, "frames": rows}))
    print(len(rows), "frames ->", OUT / "noise.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("collect", "noise", "all"))
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if a.cmd in ("collect", "all"):
        collect(a.jobs, a.limit)
    if a.cmd in ("noise", "all"):
        noise(a.jobs)
    sys.exit(0)
