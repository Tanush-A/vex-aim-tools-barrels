#!/usr/bin/env python3
"""Step 1 of R6 rank 2 (PREREG.md): the body against the table beside it, measured on the train frames. Nothing judged.

    python experiments/2026-12-09_r6_body/measure.py [--jobs 3] [--limit N]

Every labelled barrel of every ordinary train frame, and barrel-sized boxes on a grid over every empty train frame
(``bodytable.grid``). Writes results/2026-12-09_r6_body/measure.json (one row per barrel, the grid scores per empty
frame) and measure.md (the tables and the stop condition). Train frames only (``judge.train_frames``, ``judge.load_frame``).
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from barrels import bodytable as bt, conditions as cnd, counting as ct, geometry as geo, judge as jg  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
OUT = ROOT / "results" / "2026-12-09_r6_body"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
STOP_SHARE = 0.05          # PREREG: a place fires when more than 5 % of its empty grid boxes score like a barrel
STOP_PLACES = 2            # ... STOP when this many places fire
MIN_PER_COLOR = 3
CNAME = {ORANGE: "orange", BLUE: "blue"}


def _r(v, k=3):
    return None if v is None else round(float(v), k)


def one(args):
    stem, gts = args
    fr = jg.load_frame(stem)
    rgb = fr.rgb
    h = rgb.shape[0]
    rows = []
    if gts:
        S = bt.Pixels(rgb)
        boxes = [tuple(float(v) for v in g.bbox) for g in gts]
        for i, g in enumerate(gts):
            x0, y0, x1, y1 = boxes[i]
            bottom_seen = not ("truncated" in g.flags and y1 >= h - 2)
            st = bt.stripe_rows(CAM, y0, y1, bottom_seen)
            rd = bt.read_box(S, (x0, y0, x1, y1), st, others=[b for j, b in enumerate(boxes) if j != i])
            part = rd.body if g.color == ORANGE else rd.stripe
            rows.append({"stem": stem, "color": int(g.color), "bbox": [int(v) for v in g.bbox], "flags": sorted(g.flags),
                         "width": int(x1 - x0), "score": _r(rd.score(g.color)), "delta": [_r(v) for v in (rd.delta(g.color) or (None, None))],
                         "ovt": _r(rd.orange_vs_table(g.color)), "orange_abs": _r(None if part is None else part[2]),
                         "sides": sorted(rd.sides), "dropped": rd.dropped})
        return stem, rows, None
    S = bt.sums(rgb)
    so, sb = [], []
    for box, st in bt.grid(CAM, rgb.shape[1], h):
        rd = bt.read_box(S, box, st)
        o, b = rd.score(ORANGE), rd.score(BLUE)
        if o is None:
            continue
        so.append(round(o, 3))
        sb.append(round(b, 3))
    return stem, rows, {"orange": so, "blue": sb}


def pct(a, p):
    return round(float(np.percentile(a, p)), 2) if len(a) else None


def med(a):
    return round(float(np.median(a)), 2) if len(a) else None


def share(a, t):
    return round(float(np.mean(np.asarray(a) >= t)), 3) if len(a) else None


def tables(B: list[dict], E: dict, clean: dict) -> str:
    place = lambda s: ct.place_of(s)
    cond = lambda s: ct.condition_of(s)
    dim = lambda s: any(d in s for d in DIM1)
    L = ["# R6 rank 2, step 1: the body against the table beside it (measured; nothing judged)", "",
         "Train frames only. Score = how much more orange (orange barrel) or more blue (blue barrel) the body box reads",
         "than the table beside it, in q = log((R+8)/(B+8)), the smaller over the two sides kept (PREREG.md). 1.0 in q is a",
         "factor e = 2.7 in R/B. 'ovt' = the orange part minus the less red side (the guard's number). 'abs' = the orange",
         "part's own q (today's check: at least 0.8). The floors of step 2 (not picked here): score 0.5, ovt 0.5.", ""]
    # ---- 1. per place and light
    L += ["## 1. Barrels, per place and light", "",
          "| place | light (condition) | barrels o/b | no table | score median o / b | score 10th pct o / b | score >= 0.5 | ovt median | ovt >= 0.5 | abs >= 0.8 |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for r in B:
        by[(place(r["stem"]), cond(r["stem"]))].append(r)
    for (p, c) in sorted(by):
        rs = by[(p, c)]
        sc = {k: [r["score"] for r in rs if r["color"] == k and r["score"] is not None] for k in (ORANGE, BLUE)}
        allsc = sc[ORANGE] + sc[BLUE]
        ov = [r["ovt"] for r in rs if r["ovt"] is not None]
        ab = [r["orange_abs"] for r in rs if r["orange_abs"] is not None]
        no = sum(1 for r in rs if r["score"] is None)
        tag = " (brightness 1: out)" if c in DIM1 else ""
        L.append(f"| {p} | {c}{tag} | {sum(r['color'] == ORANGE for r in rs)}/{sum(r['color'] == BLUE for r in rs)} | {no} | "
                 f"{med(sc[ORANGE])} / {med(sc[BLUE])} | {pct(sc[ORANGE], 10)} / {pct(sc[BLUE], 10)} | {share(allsc, 0.5)} | "
                 f"{med(ov)} | {share(ov, 0.5)} | {share(ab, 0.8)} |")
    # ---- 2. empty frames, and the stop condition (brightness 1 out)
    L += ["", "## 2. Empty frames and the stop condition (brightness 1 left out)", "",
          "A grid box 'scores like a barrel' when its orange score >= the place's orange median or its blue score >= the blue",
          f"median (colors with at least {MIN_PER_COLOR} scored barrels there). A place fires above {STOP_SHARE:.0%}. STOP at {STOP_PLACES} places.", "",
          "| place | barrel median o / b | empty frames (clean) | grid boxes | 99th pct o / b | like a barrel | ... clean frames only | like a 10th-pct barrel | fires |",
          "|---|---|---|---|---|---|---|---|---|"]
    fired = []
    for p in sorted({place(s) for s in E} | {place(r["stem"]) for r in B}):
        rs = [r for r in B if place(r["stem"]) == p and not dim(r["stem"]) and r["score"] is not None]
        m = {k: (med([r["score"] for r in rs if r["color"] == k]) if sum(r["color"] == k for r in rs) >= MIN_PER_COLOR else None) for k in (ORANGE, BLUE)}
        q10 = {k: (pct([r["score"] for r in rs if r["color"] == k], 10) if sum(r["color"] == k for r in rs) >= MIN_PER_COLOR else None) for k in (ORANGE, BLUE)}
        fs = [s for s in E if place(s) == p and not dim(s)]
        o = np.concatenate([np.asarray(E[s]["orange"]) for s in fs]) if fs else np.zeros(0)
        b = np.concatenate([np.asarray(E[s]["blue"]) for s in fs]) if fs else np.zeros(0)

        def like(o, b, t):
            hit = np.zeros(len(o), bool)
            if t[ORANGE] is not None:
                hit |= o >= t[ORANGE]
            if t[BLUE] is not None:
                hit |= b >= t[BLUE]
            return float(hit.mean()) if len(o) else None
        sh = like(o, b, m)
        cs = [s for s in fs if clean[s]]
        oc = np.concatenate([np.asarray(E[s]["orange"]) for s in cs]) if cs else np.zeros(0)
        bc = np.concatenate([np.asarray(E[s]["blue"]) for s in cs]) if cs else np.zeros(0)
        shc = like(oc, bc, m)
        sh10 = like(o, b, q10)
        fire = sh is not None and sh > STOP_SHARE
        if fire:
            fired.append(p)
        f = lambda v: "n/a" if v is None else f"{v:.1%}"
        L.append(f"| {p} | {m[ORANGE]} / {m[BLUE]} | {len(fs)} ({len(cs)}) | {len(o)} | {pct(o, 99)} / {pct(b, 99)} | {f(sh)} | {f(shc)} | {f(sh10)} | {'YES' if fire else 'no'} |")
    stop = len(fired) >= STOP_PLACES
    L += ["", f"**Places that fire: {len(fired)} ({', '.join(fired) or 'none'}). Stop condition: {'FIRED: stop' if stop else 'not fired: step 2 may run'}.**", ""]
    # ---- 3. by how the barrel is seen, and by size (brightness 1 out)
    L += ["## 3. By how the barrel is seen and by its width (brightness 1 left out)", "",
          "| group | barrels | no table | score median | 10th pct | score >= 0.5 | ovt median | ovt >= 0.5 |", "|---|---|---|---|---|---|---|---|"]
    ins = [r for r in B if not dim(r["stem"])]
    groups = [("plain (no flag)", lambda r: not r["flags"]), ("occluded", lambda r: "occluded" in r["flags"]),
              ("truncated", lambda r: "truncated" in r["flags"]), ("width < 25 px (far)", lambda r: r["width"] < 25),
              ("width 25-40 px", lambda r: 25 <= r["width"] < 40), ("width >= 40 px (near)", lambda r: r["width"] >= 40),
              ("orange barrels", lambda r: r["color"] == ORANGE), ("blue barrels", lambda r: r["color"] == BLUE)]
    for name, fn in groups:
        rs = [r for r in ins if fn(r)]
        sc = [r["score"] for r in rs if r["score"] is not None]
        ov = [r["ovt"] for r in rs if r["ovt"] is not None]
        L.append(f"| {name} | {len(rs)} | {sum(r['score'] is None for r in rs)} | {med(sc)} | {pct(sc, 10)} | {share(sc, 0.5)} | {med(ov)} | {share(ov, 0.5)} |")
    # ---- 4. the two channels
    L += ["", "## 4. The two channels: body minus table, median (da = log R/G, db = log B/G), per place (brightness 1 left out)", "",
          "| place | orange barrels da / db | blue barrels da / db |", "|---|---|---|"]
    for p in sorted({place(r["stem"]) for r in B}):
        cells = []
        for k in (ORANGE, BLUE):
            ds = [r["delta"] for r in ins if place(r["stem"]) == p and r["color"] == k and r["delta"][0] is not None]
            cells.append(f"{med([d[0] for d in ds])} / {med([d[1] for d in ds])} (n {len(ds)})" if ds else "-")
        L.append(f"| {p} | {cells[0]} | {cells[1]} |")
    # ---- 5. how sides were dropped
    drops = defaultdict(int)
    for r in B:
        for k, v in r["dropped"].items():
            drops[v] += 1
    L += ["", f"Side boxes dropped (all barrels): {dict(drops)}. A barrel with both dropped has no score ('no table').", ""]
    return "\n".join(L), stop, fired


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="smoke test only: about this many frames, output not written")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    gts, clean = ct.load_gts(stems)
    B, E = [], {}
    with Pool(a.jobs) as pool:
        for stem, rows, grid in pool.imap_unordered(one, [(s, gts[s]) for s in stems], chunksize=2):
            B += rows
            if grid is not None:
                E[stem] = grid
    text, stop, fired = tables(B, E, clean)
    print(text)
    if not a.limit:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "measure.json").write_text(json.dumps({"barrels": B, "empty": E, "clean": {s: clean[s] for s in E}, "stop": stop, "fired": fired}))
        (OUT / "measure.md").write_text(text)
        print("written to", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
