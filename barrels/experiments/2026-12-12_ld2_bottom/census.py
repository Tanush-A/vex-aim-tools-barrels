#!/usr/bin/env python3
"""L-d2 step 2 (2026-12-12): the census of the risk. MEASURING ONLY: no detector change, train frames only, labels read
and never written.

    python census.py [--versions today,C1s,N10S1] [--jobs 3]      # runs the tracer on every train frame: census.json
    python census.py --tables                                      # census.md from census.json (no detector run)

Per version and train frame it runs the L-d tracer (``steptrace.run``) with a spy on ``detector.box_from_stripe`` and
keeps, for every final box, the reading that set its top and bottom: the stripe, the row it was read at, the rows that
row predicts, the rows the body was seen to end at, what was drawn. It also keeps three other readings of the same
stripe, for measuring only: the distance from the stripe's lowest row (its bottom seam, 9 mm up), from its highest row
(its top seam, 15 mm up) and from the seen top row.

The tables: barrels the frame bottom cuts; boxes that reach the frame bottom though their barrel does not; barrels a
frame side cuts; how far the predicted bottom is from the label, by how much of the stripe is in view; which reading
set each bottom and whether the box then counts.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "2026-12-12_ld_census"))
sys.path.insert(0, str(ROOT / "experiments" / "versions"))

OUT = ROOT / "results" / "2026-12-12_ld2_bottom"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
NAMES = {1: "orange", 2: "blue"}
LAST_ROWS = 2            # "the label reaches the last rows": its bottom is within this many rows of the frame bottom


# ---------------------------------------------------------------- the run

def _init():
    import cv2
    cv2.setNumThreads(1)


def one(task: tuple) -> dict:
    import steptrace as T
    import versions as V
    from barrels import counting as ct, detector as det, geometry as geo, judge as jg
    name, stem = task
    frame = jg.load_frame(stem)                                 # refuses anything that is not a train frame
    cam = geo.AIM_4A8B6118_BOXFIT
    calls: list = []
    real = det.box_from_stripe

    def spy(s, mask, cam_, cfg=det.DetConfig(), *a, **k):
        f, why = real(s, mask, cam_, cfg, *a, **k)
        if f is not None:
            at = det._at(s, cam_)
            x0, y0, x1, y1 = s.bbox
            ts, bs = det._body_extent(mask, s.body, x0, x1, y0, y1, share=cfg.x_robust)
            e = det.read_edges(s, at, mask, cfg)
            lo = det.BarrelAt.from_seam_row(cam_, float(y1), 9.0)        # the stripe's lowest row as its bottom seam at the near side
            hi = det.BarrelAt.from_seam_row(cam_, float(y0), 15.0)       # its highest row as its top seam at the near side
            tb = cam_.bottom_row_from_top_row(float(ts))
            calls.append({"box": [int(v) for v in f.barrel.bbox], "color": int(f.barrel.color), "rule": f.rule, "flags": sorted(f.barrel.flags),
                          "stripe": [int(v) for v in s.bbox], "center_row": round(float(s.center_row), 1), "thin": bool(s.thin),
                          "cut_from": bool(s.cut_from is not None), "pred_top": round(float(at.top), 1), "pred_bottom": round(float(at.bottom), 1),
                          "H": round(float(at.H), 1), "W": round(float(at.W), 1), "tol": round(float(at.tol(cfg)), 1),
                          "seen_top": int(ts), "seen_bottom": int(bs), "drawn_top": int(e.top), "drawn_bottom": int(e.bottom),
                          "inferred": sorted(e.inferred), "edge_mix": float(cfg.edge_mix),
                          "low_seam_bottom": None if lo is None else round(float(lo.bottom), 1),
                          "low_seam_top": None if lo is None else round(float(lo.top), 1),
                          "high_seam_bottom": None if hi is None else round(float(hi.bottom), 1),
                          "top_row_bottom": round(float(tb), 1) if math.isfinite(tb) else None})
        return f, why
    det.box_from_stripe = spy
    try:
        tr = T.run(V.spec(name), frame)
    finally:
        det.box_from_stripe = real
    gts, clean = ct.load_gts([stem])
    gts = gts[stem]
    boxes = list(tr.boxes)
    fc = ct.classify_frame(stem, boxes, gts, clean[stem])
    h, w = tr.rgb.shape[:2]
    bx = []
    for b, st in zip(boxes, fc.boxes):
        mine = [c for c in calls if c["color"] == int(b.color) and tuple(c["box"]) == tuple(int(v) for v in b.bbox)]
        bx.append({"color": int(b.color), "bbox": [int(v) for v in b.bbox], "source": b.source, "flags": sorted(b.flags), "state": st,
                   "reading": mine[-1] if mine else None})
    return {"version": name, "stem": stem, "h": int(h), "w": int(w), "condition": ct.condition_of(stem), "place": ct.place_of(stem),
            "labels": [{"color": int(g.color), "bbox": [int(v) for v in g.bbox], "flags": sorted(g.flags), "state": st} for g, st in zip(gts, fc.gt)],
            "boxes": bx}


def run(names: list[str], jobs: int) -> None:
    from barrels import conditions as cnd, judge as jg
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    truth = jg.load_truth(stems)
    res = []
    with Pool(jobs, initializer=_init) as pool:
        for r in pool.imap_unordered(one, [(n, s) for n in names for s in stems], chunksize=2):
            r["placements"] = [list(truth.placements.key[(r["stem"], i)]) for i in range(len(r["labels"]))]
            res.append(r)
    res.sort(key=lambda r: (names.index(r["version"]), r["stem"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "census.json").write_text(json.dumps(res))
    print(f"{len(res)} frame runs -> {OUT / 'census.json'}")


# ---------------------------------------------------------------- the tables

def on_share(a, b) -> float:
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0])); ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    small = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
    return iw * ih / small if small > 0 else 0.0


def iou(a, b) -> float:
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0])); ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - iw * ih
    return iw * ih / u if u else 0.0


def own_box(g: dict, boxes: list) -> dict | None:
    """The version's box on this barrel in its color: the strict hit, else the one that overlaps most."""
    own = [b for b in boxes if b["color"] == g["color"] and on_share(b["bbox"], g["bbox"]) >= 0.5 and b["state"] in ("found", "off")]
    return max(own, key=lambda b: iou(b["bbox"], g["bbox"])) if own else None


def set_by(b: dict) -> str:
    r = b["reading"]
    if r is None:
        return {"det1": "close-up (stage 4)", "det3": "cap (stage 6)"}.get(b["source"], "half stripe or cap" if "bottom_inferred" in b["flags"] or "top_inferred" in b["flags"] else "other")
    if "bottom_inferred" in r["inferred"]:
        return "predicted"
    return "seen" if r["drawn_bottom"] == r["seen_bottom"] else "blend"


def tol_of(g: dict) -> float:
    return max(3.0, 0.10 * (g["bbox"][3] - g["bbox"][1]))


def tables() -> None:
    res = json.loads((OUT / "census.json").read_text())
    versions = list(dict.fromkeys(r["version"] for r in res))
    lights: Counter = Counter()
    for r in res:
        if r["version"] == versions[0] and r["condition"] not in DIM1:
            lights.update(tuple(k) for k in r["placements"])
    md = ["# L-d2 step 2: the census of the risk (2026-12-12)", "",
          "Train frames only, the clean photo, brightness 1 out. Measuring only. A cell `p (n)` = p placements (each barrel once, by the share of its",
          "lights), n barrels per frame. `census.py --tables` writes this file from `census.json`.", ""]

    def weight(r, i) -> float:
        return 1.0 / lights[tuple(r["placements"][i])]

    scope = [r for r in res if r["condition"] not in DIM1]

    # ---- 1. barrels the frame bottom cuts
    md += ["## 1. Barrels the bottom of the frame cuts", "", f"A label whose bottom is within {LAST_ROWS} rows of the frame's last row.", "",
           "| version | barrels (placements) | found | own box, off | no box of its color | box bottom at the frame bottom | box bottom above it (how far) |", "|---|---|---|---|---|---|---|"]
    detail1 = []
    for v in versions:
        n = wsum = 0
        st: Counter = Counter()
        at_bottom, above = 0, []
        for r in scope:
            if r["version"] != v:
                continue
            for i, g in enumerate(r["labels"]):
                if g["bbox"][3] < r["h"] - LAST_ROWS:
                    continue
                n += 1; wsum += weight(r, i)
                b = own_box(g, r["boxes"])
                st["found" if g["state"] == "found" else "off" if b is not None else "none"] += 1
                if b is not None:
                    gap = r["h"] - b["bbox"][3]
                    if gap <= 0:
                        at_bottom += 1
                    else:
                        above.append(gap)
                    detail1.append((v, r["stem"], NAMES[g["color"]], g["bbox"], g["flags"], g["state"], b["bbox"], b["source"], set_by(b), gap))
                else:
                    detail1.append((v, r["stem"], NAMES[g["color"]], g["bbox"], g["flags"], g["state"], None, "", "", None))
        md.append(f"| {v} | {n} ({wsum:.2f}) | {st['found']} | {st['off']} | {st['none']} | {at_bottom} | {len(above)} ({', '.join(str(a) for a in sorted(above)) or 'none'}) |")
    md += ["", "Every such barrel:", "", "| version | frame | color | label | label flags | state | its box | drawn by | bottom set by | rows above the frame bottom |", "|---|---|---|---|---|---|---|---|---|---|"]
    md += [f"| {v} | {s} | {c} | {g} | {', '.join(fl)} | {stt} | {bb} | {src} | {sb} | {gap} |" for v, s, c, g, fl, stt, bb, src, sb, gap in detail1]

    # ---- 2. boxes at the frame bottom whose barrel is not
    md += ["", "## 2. Boxes that reach the bottom of the frame though their barrel does not", "",
           "A box whose bottom is the frame's last row, on a barrel whose label ends above the last rows, or on no barrel.", "",
           "| version | frame | box | color | drawn by | flags | on the barrel (label) | state of the box |", "|---|---|---|---|---|---|---|---|"]
    n2: Counter = Counter()
    for v in versions:
        for r in scope:
            if r["version"] != v:
                continue
            for b in r["boxes"]:
                if b["bbox"][3] < r["h"]:
                    continue
                on = [g for g in r["labels"] if on_share(b["bbox"], g["bbox"]) >= 0.5]
                g = max(on, key=lambda g: iou(b["bbox"], g["bbox"])) if on else None
                if g is not None and g["bbox"][3] >= r["h"] - LAST_ROWS:
                    n2[(v, "ok")] += 1
                    continue
                n2[(v, "bad")] += 1
                md.append(f"| {v} | {r['stem']} | {b['bbox']} | {NAMES[b['color']]} | {b['source']} | {', '.join(b['flags'])} | "
                          f"{'no barrel' if g is None else NAMES[g['color']] + ' ' + str(g['bbox'])} | {b['state']} |")
    md += ["", "Boxes at the frame bottom, per version: " + "; ".join(f"{v}: {n2[(v, 'ok')]} on a barrel the frame bottom cuts, {n2[(v, 'bad')]} not" for v in versions) + "."]

    # ---- 3. barrels a frame side cuts
    md += ["", "## 3. Barrels a side of the frame cuts (and the bottom does not)", "", "A label that touches the left or the right side of the frame.", "",
           "| version | frame | color | label | state | its box | drawn by | rule | bottom set by | stripe | read at row | predicted bottom | seen bottom | drawn | label bottom | error | allowed |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    sums = defaultdict(lambda: [0, 0.0, 0, 0.0])
    for v in versions:
        for r in scope:
            if r["version"] != v:
                continue
            for i, g in enumerate(r["labels"]):
                x0, y0, x1, y1 = g["bbox"]
                if not (x0 <= 0 or x1 >= r["w"]) or y1 >= r["h"] - LAST_ROWS:
                    continue
                b = own_box(g, r["boxes"])
                s = sums[v]
                s[0] += 1; s[1] += weight(r, i)
                if g["state"] == "found":
                    s[2] += 1; s[3] += weight(r, i)
                if b is None:
                    md.append(f"| {v} | {r['stem']} | {NAMES[g['color']]} | {g['bbox']} | {g['state']} | none | | | | | | | | | {y1} | | {tol_of(g):.1f} |")
                    continue
                rd = b["reading"] or {}
                md.append(f"| {v} | {r['stem']} | {NAMES[g['color']]} | {g['bbox']} | {g['state']} | {b['bbox']} | {b['source']} | {rd.get('rule', '')} | {set_by(b)} | "
                          f"{rd.get('stripe', '')} | {rd.get('center_row', '')} | {rd.get('pred_bottom', '')} | {rd.get('seen_bottom', '')} | {b['bbox'][3]} | {y1} | "
                          f"{b['bbox'][3] - y1:+d} | {tol_of(g):.1f} |")
    md += ["", "| version | side-cut barrels (placements) | found (placements) |", "|---|---|---|"]
    md += [f"| {v} | {sums[v][0]} ({sums[v][1]:.2f}) | {sums[v][2]} ({sums[v][3]:.2f}) |" for v in versions]

    # ---- 4. the predicted bottom against the label, by how the stripe is seen
    md += ["", "## 4. The predicted bottom against the label, for every box drawn from a stripe", "",
           "Every box of the stripe step that is the own box of a barrel whose label has a seen bottom (not `bottom_estimated`, not `occluded`, not cut",
           "by the frame bottom). Error = the row minus the label's bottom row, as a share of the label's height (negative = too high). The scorer allows 10 %.",
           "Three readings of the same stripe: the row the detector uses (the median row of the stripe's pixels), the stripe's lowest row read as its",
           "bottom seam, and the seen bottom of the body.", "",
           "| version | how the stripe is seen | boxes | predicted bottom: median error | share of boxes beyond 10 % | lowest-row reading: median error | beyond 10 % | seen bottom: median error | beyond 10 % | the nearer of the two readings: median error | beyond 10 % | boxes where the lowest row reads nearer |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]

    def med(v):
        v = sorted(v)
        return float("nan") if not v else (v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2)

    rows4 = []
    for v in versions:
        groups = defaultdict(list)
        for r in scope:
            if r["version"] != v:
                continue
            for g in r["labels"]:
                if {"bottom_estimated", "occluded"} & set(g["flags"]) or g["bbox"][3] >= r["h"] - LAST_ROWS:
                    continue
                b = own_box(g, r["boxes"])
                if b is None or b["reading"] is None:
                    continue
                rd = b["reading"]
                H = g["bbox"][3] - g["bbox"][1]
                sx0, _, sx1, _ = rd["stripe"]
                share = (sx1 - sx0) / rd["W"]
                side = sx0 <= 0 or sx1 >= r["w"]
                grp = "the frame side cuts the stripe" if side else ("whole (at least 0.8 of a barrel wide)" if share >= 0.8 else "partly, inside the frame (under 0.8 wide)")
                near = "near (label 85 px tall or more)" if H >= 85 else "farther"
                e = {"pred": (rd["pred_bottom"] - g["bbox"][3]) / H, "low": None if rd["low_seam_bottom"] is None else (rd["low_seam_bottom"] - g["bbox"][3]) / H,
                     "seen": (rd["seen_bottom"] - g["bbox"][3]) / H}
                lower = rd["low_seam_bottom"] is not None and rd["low_seam_bottom"] > rd["pred_bottom"]     # the lowest row reads the barrel nearer
                e["near2"] = e["low"] if lower else e["pred"]
                e["lower"] = int(lower)
                groups[(grp, near)].append(e)
                rows4.append({"version": v, "stem": r["stem"], "label": g["bbox"], "H": H, "group": grp, "near": near, **{k: (None if x is None else round(x, 3)) for k, x in e.items()},
                              "set_by": set_by(b), "state": g["state"]})
        for k in sorted(groups):
            es = groups[k]

            def cell(key):
                vals = [e[key] for e in es if e[key] is not None]
                return f"{100 * med(vals):+.1f} % | {sum(abs(x) > 0.10 for x in vals)} of {len(vals)}"
            md.append(f"| {v} | {k[0]}, {k[1]} | {len(es)} | {cell('pred')} | {cell('low')} | {cell('seen')} | {cell('near2')} | {sum(e['lower'] for e in es)} |")
    (OUT / "census_rows4.json").write_text(json.dumps(rows4, indent=0))

    # ---- 5. which reading set the bottom, and does the box count
    md += ["", "## 5. Which reading set the bottom of a stripe box, and does the bottom pass", "",
           "The same boxes as in 4 (labels with a seen bottom). 'Passes' = the bottom is within the scorer's tenth of the label's height.", "",
           "| version | bottom set by | boxes | drawn bottom passes | the seen bottom would pass | the predicted bottom would pass |", "|---|---|---|---|---|---|"]
    for v in versions:
        c = defaultdict(lambda: [0, 0, 0, 0])
        for r in scope:
            if r["version"] != v:
                continue
            for g in r["labels"]:
                if {"bottom_estimated", "occluded"} & set(g["flags"]) or g["bbox"][3] >= r["h"] - LAST_ROWS:
                    continue
                b = own_box(g, r["boxes"])
                if b is None or b["reading"] is None:
                    continue
                rd, t, y1 = b["reading"], tol_of(g), g["bbox"][3]
                k = c[set_by(b)]
                k[0] += 1
                k[1] += abs(b["bbox"][3] - y1) <= t
                k[2] += abs(rd["seen_bottom"] - y1) <= t
                k[3] += abs(round(rd["pred_bottom"]) - y1) <= t
        for sb in ("seen", "blend", "predicted"):
            if sb in c:
                k = c[sb]
                md.append(f"| {v} | {sb} | {k[0]} | {k[1]} | {k[2]} | {k[3]} |")
    # ---- 6. the stop check of PREREG.md: does the nearer of the two readings move more predicted bottoms in than out
    md += ["", "## 6. The nearer of the two readings against the middle-row reading (the stop check of PREREG.md)", "",
           "The same boxes as in 4, measured with no rule on. A predicted bottom is 'in' when it is within the scorer's tolerance of the label's bottom (a tenth",
           "of the label's height, at least 3 px). Moved in = out with the middle-row reading and in with the nearer of the two. Moved out = the reverse.", "",
           "| version | how the stripe is seen | boxes | the reading changes | moved in | moved out |", "|---|---|---|---|---|---|"]
    tot = [0, 0]
    for v in versions:
        by = defaultdict(lambda: [0, 0, 0, 0])
        for r4 in rows4:
            if r4["version"] != v:
                continue
            k = by[f"{r4['group']}, {r4['near']}"]
            t = max(0.10, 3.0 / r4["H"])
            a, b = abs(r4["pred"]) <= t, abs(r4["near2"]) <= t
            k[0] += 1; k[1] += r4["lower"]; k[2] += int((not a) and b); k[3] += int(a and (not b))
        for name in sorted(by):
            k = by[name]
            md.append(f"| {v} | {name} | {k[0]} | {k[1]} | {k[2]} | {k[3]} |")
        mi, mo = sum(k[2] for k in by.values()), sum(k[3] for k in by.values())
        tot[0] += mi; tot[1] += mo
        md.append(f"| {v} | **all** | {sum(k[0] for k in by.values())} | {sum(k[1] for k in by.values())} | **{mi}** | **{mo}** |")
    md += ["", f"Over the three versions: moved in {tot[0]}, moved out {tot[1]}."]
    (OUT / "census.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--versions", default="today,C1s,N10S1")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--tables", action="store_true")
    a = ap.parse_args()
    if not a.tables:
        run([n for n in a.versions.split(",") if n], a.jobs)
    tables()
    return 0


if __name__ == "__main__":
    sys.exit(main())
