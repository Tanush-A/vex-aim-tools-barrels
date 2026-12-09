#!/usr/bin/env python3
"""Brittleness without camera noise (R2 "switches", part 2; plan: PREREG.md). Measuring only.

The mask of every clean train frame (the fixed colors plus what stage 11 paints: the mask stages 1-10 see last today)
is edited a little near each box the detector draws, one edit at a time, and ``detector.detect`` runs again. What is
recorded: how many pixels the edit changed, how far the box's edges moved, whether the box is gone, the rule before and
after. So "one pixel moves an edge by many pixels" has a count that does not depend on noise seeds.

The edits, per box (all deterministic; ``K`` = 8 spread evenly along a boundary):

- ``stripe -1px`` / ``stripe +1px``: one boundary pixel of the stripe cleared / one free pixel next to it painted;
- ``body -1px`` / ``body +1px``: the same for the body color in the box;
- ``stripe shrunk`` / ``stripe grown`` / ``body shrunk`` / ``body grown``: the whole piece eroded / dilated by one pixel;
- ``stray top d`` / ``stray bottom d``: ONE body pixel d = 1..4 rows beyond the body's first / last row, in the stripe's
  middle column (the body walk allows 3 empty rows, so d = 4 is the control that must do nothing);
- ``stray left d`` / ``stray right d``: one body pixel d columns beyond the body's first / last column; and
  ``stray2 left d`` / ``stray2 right d``: two pixels, one above the other (a column counts with 2 body pixels).

A version name picks the DetConfig (its spec's ``det`` part); the mask is always the same.

    python perturb.py today R1 [--jobs 4] [--limit 20]
Writes results/2026-12-09_r2_switch/perturb_<name>.json and .md.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, contrast as cn, counting as ct, detector as det, geometry as geo, judge as jg, pipeline as pl  # noqa: E402
from barrels.io import BLUE, ORANGE  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_r2_switch"
CAM = geo.AIM_4A8B6118_BOXFIT
K = 8
K3 = np.ones((3, 3), np.uint8)
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")


def cfg_of(name: str) -> det.DetConfig:
    return dataclasses.replace(det.DetConfig(), **V.spec(name).get("det", {}))


def the_mask(frame) -> np.ndarray:
    """The fixed colors' mask plus stage 11's paint (today's numbers): what stages 1-10 are run on last."""
    m = pl.default_model()
    mask0 = pl.segment(frame, m)[0]
    boxes = det.detect(mask0, det.DetConfig(), CAM)
    painted, _ = cn.contrast_mask(frame.rgb, mask0, CAM, cn.ContrastConfig(), skip_boxes=tuple(b.bbox for b in boxes))
    return painted


def rule_of(box, log) -> tuple[str, str, tuple]:
    """(kind, rule, what it was read from) of a box, from the reason log."""
    e = next((e for e in reversed(log) if e.get("why") == "kept" and tuple(e.get("box", ())) == tuple(box.bbox)), None)
    if e is None:
        return "closeup", "closeup", tuple(box.bbox)
    kind = {"barrel": "stripe", "cap": "cap", "pair": "pair", "half": "half"}[e["stage"]]
    return kind, e.get("rule", kind), tuple(e["bbox"])


def _spread(ys, xs, k: int = K):
    """k points spread evenly along a set of pixels, in the order of their angle around the set's middle."""
    if len(ys) == 0:
        return []
    ang = np.arctan2(ys - ys.mean(), xs - xs.mean())
    order = np.argsort(ang, kind="stable")
    pick = np.unique(np.linspace(0, len(order) - 1, min(k, len(order))).astype(int))
    return [(int(ys[order[i]]), int(xs[order[i]])) for i in pick]


def edits_for(mask: np.ndarray, box, kind: str, ev: tuple) -> list[tuple[str, list]]:
    """The edits near one box: (name, [(row, column, new value), ...])."""
    h, w = mask.shape
    c = box.color
    o = det._other(c)
    bx0, by0, bx1, by1 = box.bbox
    g = 4
    ra, rb, ca, cb = max(0, by0 - g), min(h, by1 + g), max(0, bx0 - g), min(w, bx1 + g)
    sub = mask[ra:rb, ca:cb]
    out: list[tuple[str, list]] = []

    def piece_edits(name: str, sel: np.ndarray, r0: int, c0: int, value: int):
        s8 = sel.astype(np.uint8)
        if not s8.any():
            return
        inner = cv2.erode(s8, K3, borderValue=0).astype(bool)
        edge = sel & ~inner
        free = mask[r0:r0 + sel.shape[0], c0:c0 + sel.shape[1]] == 0
        ring = cv2.dilate(s8, K3).astype(bool) & ~sel & free
        ys, xs = np.nonzero(edge)
        for y, x in _spread(ys, xs):
            out.append((f"{name} -1px", [(r0 + y, c0 + x, 0)]))
        yr, xr = np.nonzero(ring)
        for y, x in _spread(yr, xr):
            out.append((f"{name} +1px", [(r0 + y, c0 + x, value)]))
        out.append((f"{name} shrunk", [(r0 + int(y), c0 + int(x), 0) for y, x in zip(ys, xs)]))
        out.append((f"{name} grown", [(r0 + int(y), c0 + int(x), value) for y, x in zip(yr, xr)]))

    body = sub == c
    piece_edits("body", body, ra, ca, c)
    xm = (bx0 + bx1) // 2
    if kind == "stripe":
        sx0, sy0, sx1, sy1 = ev
        sa, sb, sc, sd = max(0, sy0 - 1), min(h, sy1 + 1), max(0, sx0 - 1), min(w, sx1 + 1)
        piece_edits("stripe", mask[sa:sb, sc:sd] == o, sa, sc, o)
        xm = (sx0 + sx1) // 2
    if not body.any():
        return out
    cols = body[:, max(0, xm - 2 - ca):xm + 3 - ca].any(axis=1)          # the body's rows in the middle columns
    rows = np.flatnonzero(cols if cols.any() else body.any(axis=1))
    ymin, ymax = ra + int(rows.min()), ra + int(rows.max())
    xs_b = np.flatnonzero(body.any(axis=0))
    xmin, xmax = ca + int(xs_b.min()), ca + int(xs_b.max())
    ym = (ymin + (ev[1] if kind == "stripe" else (ymin + ymax) // 2)) // 2      # a row of the upper body
    for d in (1, 2, 3, 4):
        for name, y, x in ((f"stray top {d}", ymin - d, xm), (f"stray bottom {d}", ymax + d, xm), (f"stray left {d}", ym, xmin - d), (f"stray right {d}", ym, xmax + d)):
            if 0 <= y < h and 0 <= x < w and mask[y, x] == 0:
                out.append((name, [(y, x, c)]))
        for name, x in ((f"stray2 left {d}", xmin - d), (f"stray2 right {d}", xmax + d)):
            if 0 <= x < w and 0 <= ym < h - 1 and mask[ym, x] == 0 and mask[ym + 1, x] == 0:
                out.append((name, [(ym, x, c), (ym + 1, x, c)]))
    return out


def work(args):
    name, stem = args
    cfg = cfg_of(name)
    mask = the_mask(jg.load_frame(stem))
    log: list = []
    base = det.detect(mask, cfg, CAM, log)
    rows = []
    for b in base:
        kind, rule, ev = rule_of(b, log)
        H = b.bbox[3] - b.bbox[1]
        for ename, px in edits_for(mask, b, kind, ev):
            if not px:
                continue
            m2 = mask.copy()
            for y, x, v in px:
                m2[y, x] = v
            lg: list = []
            after = det.detect(m2, cfg, CAM, lg)
            on = [a for a in after if a.color == b.color and ct.on_share(a.bbox, b.bbox) >= ct.ON_SHARE]
            row = {"stem": stem, "box": [int(v) for v in b.bbox], "kind": kind, "rule": rule, "edit": ename, "n_px": len(px), "H": int(H)}
            if not on:
                row |= {"gone": True, "move_px": None, "rule_after": None}
            else:
                a = max(on, key=lambda a: ct.on_share(a.bbox, b.bbox))
                d = np.array(a.bbox) - np.array(b.bbox)
                row |= {"gone": False, "move_px": int(np.abs(d).max()), "delta": [int(v) for v in d], "rule_after": rule_of(a, lg)[1]}
            keep = {tuple(x.bbox) for x in base if x is not b}
            row["others"] = len(keep ^ {tuple(x.bbox) for x in after if not (on and x is a)})
            rows.append(row)
    return name, stem, len(base), rows


def _fam(edit: str) -> str:
    return edit.rsplit(" ", 1)[0] if edit.startswith("stray") else edit


def summarize(name: str, rows: list, n_boxes: int) -> str:
    def stats(rs):
        n = len(rs)
        mv = np.array([r["move_px"] if not r["gone"] else 0 for r in rs], float)
        big = np.array([r["gone"] or r["move_px"] > 0.1 * r["H"] for r in rs])
        gone = np.array([r["gone"] for r in rs])
        chg = np.array([r["gone"] or r["move_px"] > 0 for r in rs])
        per = np.array([r["move_px"] / r["n_px"] for r in rs if not r["gone"]], float)
        return (n, float(np.median([r["n_px"] for r in rs])), 100 * chg.mean(), 100 * big.mean(), 100 * gone.mean(), float(per.mean()) if len(per) else 0.0, int(mv.max()))

    small = [r for r in rows if r["n_px"] <= 2]
    cliff = [r for r in small if r["gone"] or r["move_px"] >= max(4, 0.1 * r["H"])]
    L = [f"# Brittleness without camera noise: the detector numbers of `{name}`", "",
         f"{n_boxes} boxes on the clean train frames (today's mask: fixed colors + stage 11's paint), {len(rows)} edits, {len(small)} of them one or two pixels.", "",
         f"**One or two pixels changed: the box changes in {100 * np.mean([r['gone'] or r['move_px'] > 0 for r in small]):.1f} % of the edits; an edge moves over 10 % of the height or the box is gone "
         f"in {100 * np.mean([r['gone'] or r['move_px'] > 0.1 * r['H'] for r in small]):.2f} % ({sum(r['gone'] for r in small)} boxes gone, {len(cliff)} cliffs: gone, or an edge moved at least 4 px and 10 %).**", "",
         "## By edit", "", "| edit | edits | pixels changed (median) | box changed at all | edge over 10 % of H, or gone | gone | px moved per px changed (mean) | largest move px |", "|---|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for r in rows:
        by[_fam(r["edit"])].append(r)
    for k in sorted(by):
        n, npx, chg, big, gone, per, mx = stats(by[k])
        L.append(f"| {k} | {n} | {npx:.0f} | {chg:.1f} % | {big:.2f} % | {gone:.2f} % | {per:.3f} | {mx} |")
    L += ["", "## By the rule that drew the box (one- and two-pixel edits; then the grow / shrink edits)", "",
          "| rule | boxes | 1-2 px edits | edge over 10 % or gone | gone | grow / shrink edits | edge over 10 % or gone | gone |", "|---|---|---|---|---|---|---|---|"]
    rules = defaultdict(list)
    for r in rows:
        rules[r["rule"]].append(r)
    for k in sorted(rules, key=lambda k: -len(rules[k])):
        rs = rules[k]
        s1 = [r for r in rs if r["n_px"] <= 2]
        s2 = [r for r in rs if r["edit"].endswith(("shrunk", "grown"))]
        nb = len({(r["stem"], tuple(r["box"])) for r in rs})
        a = stats(s1) if s1 else (0, 0, 0, 0, 0, 0, 0)
        b = stats(s2) if s2 else (0, 0, 0, 0, 0, 0, 0)
        L.append(f"| {k} | {nb} | {a[0]} | {a[3]:.2f} % | {a[4]:.2f} % | {b[0]} | {b[3]:.1f} % | {b[4]:.1f} % |")
    L += ["", "## What the cliffs are (one or two pixels; gone, or an edge moved at least 4 px and 10 % of H)", "",
          "| rule before -> after | edit | count | median move px | example |", "|---|---|---|---|---|"]
    cl = defaultdict(list)
    for r in cliff:
        cl[(r["rule"], r["rule_after"] or "gone", _fam(r["edit"]))].append(r)
    for (ra, rb_, ed), rs in sorted(cl.items(), key=lambda kv: -len(kv[1])):
        mv = [r["move_px"] for r in rs if not r["gone"]]
        L.append(f"| {ra} -> {rb_} | {ed} | {len(rs)} | {(f'{np.median(mv):.0f}' if mv else 'gone')} | {rs[0]['stem'][5:]} {rs[0]['box']} |")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="+")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--all-light", action="store_true", help="keep the brightness-1 frames (left out by default: not a target)")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if not a.all_light:
        stems = [s for s in stems if not any(d in s for d in DIM1)]
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    OUT.mkdir(parents=True, exist_ok=True)
    res: dict = {n: [[], 0] for n in a.names}
    with Pool(a.jobs) as pool:
        for name, stem, nb, rows in pool.imap_unordered(work, [(n, s) for n in a.names for s in stems], chunksize=1):
            res[name][0] += rows
            res[name][1] += nb
    for n in a.names:
        rows, nb = res[n]
        rows.sort(key=lambda r: (r["stem"], r["box"], r["edit"]))
        text = summarize(n, rows, nb)
        tag = f"_limit{a.limit}" if a.limit else ""
        (OUT / f"perturb_{n}{tag}.md").write_text(text)
        if not a.limit:
            slim = [r for r in rows if r["gone"] or r["move_px"] > 0]
            (OUT / f"perturb_{n}.json").write_text(json.dumps({"boxes": nb, "edits": len(rows), "changed": slim}))
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
