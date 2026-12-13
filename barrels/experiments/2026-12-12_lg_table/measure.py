#!/usr/bin/env python3
"""Steps 2a, 2b and 2d of L-g (PREREG.md): is the table reader right, the table's color by place, and the bottom rows
against the table beside a barrel. Measuring only: nothing is judged and no detector behaviour changes.

    python experiments/2026-12-12_lg_table/measure.py [--jobs 3] [--limit N] [--no-check]

Writes results/2026-12-12_lg_table/measure.json (one row per train frame), measure.md and table_by_place.md.
Train frames only (``judge.train_frames``, ``judge.load_frame``). Brightness 1 is shown apart and is in no total.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lg  # noqa: E402
from lg import CAM, OUT, V  # noqa: E402

from barrels import bodytable as bt, conditions as cnd, counting as ct, detector as det, judge as jg, pipeline as pl, tablerow as tr  # noqa: E402
from barrels.io import ORANGE  # noqa: E402

SOURCES = ("none", "b10", "today", "C1s", "N10S1", "b10c")
STORED = ("today", "C1s", "N10S1")
PIC = {"b10c": "corr"}                  # every other source reads the original picture
D_AB, D_S = 0.10, 15.0                  # PREREG 2a: a reading is wrong beyond these
STOP_WRONG, STOP_OK = 0.05, 0.5         # PREREG 2a: the reader's stop condition
_G: dict = {}


def _init(gts, stored):
    import cv2
    cv2.setNumThreads(1)
    _G["gts"], _G["stored"] = gts, stored


def cause(r: tr.TableRead, gts, shape) -> str:
    top = shape[0] - lg.CFG.band_rows
    for g in gts:
        if tr.is_closeup(g, shape, CAM):
            x0, _, x1, _ = g.bbox
            if r.mask[top:, x0:x1].any(0).mean() >= 0.5:
                return "closeup_missed"
    lab = np.zeros(shape[:2], bool)
    for g in gts:
        x0, y0, x1, y1 = g.bbox
        lab[y0:y1, x0:x1] = True
    if r.n and (r.mask & lab).sum() >= 0.02 * r.n:
        return "barrel_part"
    return "other"


def one(stem: str) -> dict:
    fr = jg.load_frame(stem)
    gts = _G["gts"][stem]
    shape = fr.shape
    pics = {"orig": fr, "corr": lg.corrected(fr)}
    m, mw = lg.core_model(), lg.wide_model()
    core = {k: pl.segment(p, m)[0] for k, p in pics.items()}
    wide = {k: pl.segment(p, mw)[0] for k, p in pics.items()}
    boxes = {"none": [], "b10": det.detect(core["orig"], det.DetConfig(), CAM), "b10c": det.detect(core["corr"], det.DetConfig(), CAM)}
    for n in STORED:
        boxes[n] = _G["stored"][n][stem]
    row = {"stem": stem, "n_gt": len(gts), "closeup_gt": sum(bool(tr.is_closeup(g, shape, CAM)) for g in gts), "truth": {}, "src": {}}
    truth = {}
    for k, p in pics.items():
        truth[k] = tr.read(p.rgb, gts, CAM)
        row["truth"][k] = lg.pack(truth[k]) | lg.shares(truth[k], core[k], wide[k])
    reads = {}
    for n in SOURCES:
        k = PIC.get(n, "orig")
        t0 = time.perf_counter()
        r = tr.read(pics[k].rgb, boxes[n], CAM)
        ms = 1000 * (time.perf_counter() - t0)
        reads[n] = r
        t = truth[k]
        d = lg.pack(r) | lg.shares(r, core[k], wide[k]) | {"ms": round(ms, 2), "n_boxes": len(boxes[n])}
        if r.rgb is not None and t.rgb is not None:
            (a1, b1, _), (a2, b2, _) = r.chans, t.chans
            d |= {"d_ab": round(math.hypot(a1 - a2, b1 - b2), 4), "dS": round(abs(r.hsv[1] - t.hsv[1]), 1),
                  "dV": round(abs(r.hsv[2] - t.hsv[2]), 1), "dH": round(lg.circ(r.hsv[0], t.hsv[0]), 1)}
        d["wrong"] = bool(r.ok and (not t.ok or d.get("d_ab", 9.0) > D_AB or d.get("dS", 99.0) > D_S))
        d["lost"] = bool(t.ok and not r.ok)
        if d["wrong"]:
            d["cause"] = cause(r, gts, shape)
        row["src"][n] = d
    bar = []                                    # 2d: per labelled barrel, the side boxes against the bottom rows
    if gts:
        S = bt.Pixels(fr.rgb)
        bx = [tuple(float(v) for v in g.bbox) for g in gts]
        rt = reads["today"]
        for i, g in enumerate(gts):
            x0, y0, x1, y1 = bx[i]
            bottom_seen = not ("truncated" in g.flags and y1 >= shape[0] - 2)
            rd = bt.read_box(S, bx[i], bt.stripe_rows(CAM, y0, y1, bottom_seen), others=[b for j, b in enumerate(bx) if j != i])
            sg = 1.0 if g.color == ORANGE else -1.0
            qb = None if rd.body is None else rd.body[2]
            sc = rd.score(g.color)
            bar.append({"color": int(g.color), "flags": sorted(g.flags), "closeup": bool(tr.is_closeup(g, shape, CAM)),
                        "q_body": None if qb is None else round(qb, 3), "q_sides": {k: round(v[2], 3) for k, v in rd.sides.items()},
                        "score_side": None if sc is None else round(sc, 3), "q_bottom": round(rt.q, 3) if rt.ok else None,
                        "score_bottom": None if (qb is None or not rt.ok) else round(sg * (qb - rt.q), 3)})
    row["barrels"] = bar
    return row


def fresh_check(stems, stored) -> dict:
    """The stored clean boxes against a fresh run of the version on six frames."""
    pick = stems[:: max(1, len(stems) // 6)][:6]
    out = {}
    for n in STORED:
        d = V.make(n)
        same = True
        for s in pick:
            f = jg.load_frame(s)
            got = d.still([f]) if getattr(d, "still", None) else d(f)
            same &= [tuple(int(v) for v in b.bbox) for b in got] == list(stored[n][s])
        out[n] = same
        print(f"stored boxes of {n} equal a fresh run on {len(pick)} frames: {same}", flush=True)
    return out


def _f(v, k=2):
    return "-" if v is None else (f"{v:.{k}f}" if isinstance(v, float) else str(v))


def _tag(c: str) -> str:
    return " (brightness 1: out)" if c in lg.DIM1 else ""


def tables(rows: list[dict], check: dict) -> tuple[str, str]:
    sc = [r for r in rows if lg.in_scope(r["stem"])]
    place, cond = (lambda r: ct.place_of(r["stem"])), (lambda r: ct.condition_of(r["stem"]))
    L = ["# L-g step 2: the table reader, measured (nothing judged)", "",
         f"Train frames only: {len(rows)} frames, {len(sc)} with brightness 1 left out (every total below is on those {len(sc)}).",
         "The reader: `tablerow.read`, the bottom 96 rows with every box masked out and a close-up's columns taken out of the",
         "whole band; ok when a quarter of the band is left. Truth (for measuring only): the same rules with the label boxes.",
         f"Stored boxes checked against a fresh run on six frames: {check}.", "",
         "## 2a. Is the reader right?", "",
         "WRONG = the reader says ok and the truth is not ok, or the two colors differ by more than 0.10 in (log R/G, log B/G),",
         "or by more than 15 in saturation. LOST = the truth is ok and the reader is not.", "",
         "| boxes from | frames | reader ok | truth ok | WRONG | WRONG of ok | LOST | color distance median / 90th / max | saturation diff median / max | brightness diff median / max | causes of WRONG | ms per read |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    verdict = {}
    for n in SOURCES:
        k = PIC.get(n, "orig")
        S = [r["src"][n] for r in sc]
        T = [r["truth"][k] for r in sc]
        ok, tok = sum(s["ok"] for s in S), sum(t["ok"] for t in T)
        wrong = [s for s in S if s["wrong"]]
        both = [s for s, t in zip(S, T) if s["ok"] and t["ok"]]
        cz = Counter(s["cause"] for s in wrong)
        verdict[n] = {"ok": ok, "frames": len(S), "wrong": len(wrong)}
        L.append(f"| {n} | {len(S)} | {ok} | {tok} | {len(wrong)} | {100 * len(wrong) / max(1, ok):.1f} % | {sum(s['lost'] for s in S)} | "
                 f"{_f(lg.med([s['d_ab'] for s in both], 3), 3)} / {_f(lg.pct([s['d_ab'] for s in both], 90, 3), 3)} / {_f(lg.mx([s['d_ab'] for s in both], 3), 3)} | "
                 f"{_f(lg.med([s['dS'] for s in both], 1), 1)} / {_f(lg.mx([s['dS'] for s in both], 1), 1)} | "
                 f"{_f(lg.med([s['dV'] for s in both], 1), 1)} / {_f(lg.mx([s['dV'] for s in both], 1), 1)} | "
                 f"{', '.join(f'{c} {v}' for c, v in cz.most_common()) or '-'} | {_f(lg.med([s['ms'] for s in S], 2), 2)} |")
    L += ["", "`none` = no boxes at all (the v1 prior's reading). `b10` = stages 1 to 10 on the fixed colors. `b10c` = the same on the",
          "corrected picture, read on the corrected picture (what a switch inside N10S1's color step has).", "",
          "**The stop condition (PREREG 2a):** WRONG on more than 5 % of the frames where the reader says ok, or (use 1) ok on under half of the frames.", ""]
    for n, use in (("b10", "use 1, family C"), ("b10c", "use 1, family N"), ("C1s", "use 2 on C1s"), ("N10S1", "use 2 on N10S1")):
        v = verdict[n]
        w, o = v["wrong"] / max(1, v["ok"]), v["ok"] / max(1, v["frames"])
        stop = w > STOP_WRONG or (n.startswith("b10") and o < STOP_OK)
        L.append(f"- `{n}` ({use}): wrong {100 * w:.1f} % of ok, ok on {100 * o:.0f} % of frames: **{'STOP' if stop else 'go on'}**.")
    L += ["", "### By place (frames / reader ok / WRONG / LOST)", "",
          "| place | frames | frames with a close-up label | truth ok | " + " | ".join(SOURCES) + " |", "|" + "---|" * (4 + len(SOURCES))]
    byp = defaultdict(list)
    for r in sc:
        byp[place(r)].append(r)
    for p in sorted(byp):
        rs = byp[p]
        cells = [f"{sum(r['src'][n]['ok'] for r in rs)} / {sum(r['src'][n]['wrong'] for r in rs)} / {sum(r['src'][n]['lost'] for r in rs)}" for n in SOURCES]
        L.append(f"| {p} | {len(rs)} | {sum(r['closeup_gt'] > 0 for r in rs)} | {sum(r['truth']['orig']['ok'] for r in rs)} | " + " | ".join(cells) + " |")
    L += ["", "### Every WRONG reading", "", "| frame | boxes from | cause | band left: reader / truth | close-ups: reader / labels | color distance | saturation: reader / truth | brightness: reader / truth |",
          "|---|---|---|---|---|---|---|---|"]
    for r in sc:
        for n in SOURCES:
            s, t = r["src"][n], r["truth"][PIC.get(n, "orig")]
            if s["wrong"]:
                hs, ht = s["hsv"] or [None] * 3, t["hsv"] or [None] * 3
                L.append(f"| {r['stem']} | {n} | {s['cause']} | {s['share']} / {t['share']} | {s['closeups']} / {r['closeup_gt']} | {_f(s.get('d_ab'), 3)} | "
                         f"{_f(hs[1], 0)} / {_f(ht[1], 0)} | {_f(hs[2], 0)} / {_f(ht[2], 0)} |")
    L += ["", "### Every LOST reading (the truth is ok, the reader is not), boxes of b10, today, C1s, N10S1", "",
          "| frame | boxes from | band left: reader / truth | close-ups: reader / labels | boxes |", "|---|---|---|---|---|"]
    for r in sc:
        for n in ("b10", "today", "C1s", "N10S1", "b10c"):
            s, t = r["src"][n], r["truth"][PIC.get(n, "orig")]
            if s["lost"]:
                L.append(f"| {r['stem']} | {n} | {s['share']} / {t['share']} | {s['closeups']} / {r['closeup_gt']} | {s['n_boxes']} |")
    # ---- 2d
    L += ["", "## 2d. The bottom rows against the table beside a barrel (for use 2)", "",
          "Per labelled barrel: `q` = log((R+8)/(B+8)). Side boxes: `bodytable.read_box` on the label box. Bottom rows: the reader",
          "with `today`'s boxes. 'side minus bottom' pools every side box that could be read. The score is the body against the",
          "table (0.5 is the proposer's floor); with the side boxes it is the smaller over the sides, with the bottom rows there is one table.", "",
          "| place | condition | barrels | no side box | no bottom reading | side minus bottom: median / 10th / 90th | median distance | score, sides: median / share >= 0.5 | score, bottom: median / share >= 0.5 | no side box but a bottom reading |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    byc = defaultdict(list)
    for r in rows:
        for b in r["barrels"]:
            byc[(place(r), cond(r))].append(b)
    allb = [b for r in sc for b in r["barrels"]]

    def line(name, c, bs):
        diff = [q - b["q_bottom"] for b in bs if b["q_bottom"] is not None for q in b["q_sides"].values()]
        ss, sb = [b["score_side"] for b in bs], [b["score_bottom"] for b in bs]
        sh = lambda a: _f(float(np.mean(np.asarray(lg.vals(a)) >= 0.5)) if lg.vals(a) else None, 2)
        return (f"| {name} | {c}{_tag(c)} | {len(bs)} | {sum(b['score_side'] is None for b in bs)} | {sum(b['q_bottom'] is None for b in bs)} | "
                f"{_f(lg.med(diff))} / {_f(lg.pct(diff, 10))} / {_f(lg.pct(diff, 90))} | {_f(lg.med([abs(d) for d in diff]))} | "
                f"{_f(lg.med(ss))} / {sh(ss)} | {_f(lg.med(sb))} / {sh(sb)} | {sum(b['score_side'] is None and b['score_bottom'] is not None for b in bs)} |")
    for (p, c) in sorted(byc):
        L.append(line(p, c, byc[(p, c)]))
    L.append(line("**all, brightness 1 out**", "", allb))
    both = [(b["score_side"], b["score_bottom"]) for b in allb if b["score_side"] is not None and b["score_bottom"] is not None]
    L += ["", f"Barrels with both scores: {len(both)}. Rank correlation of the two scores: {lg.spearman([a for a, _ in both], [b for _, b in both])}. "
          f"Sides >= 0.5 and bottom < 0.5: {sum(a >= 0.5 and b < 0.5 for a, b in both)}; sides < 0.5 and bottom >= 0.5: {sum(a < 0.5 and b >= 0.5 for a, b in both)}.", ""]

    # ---- 2b: table_by_place.md
    P = ["# L-g step 2b: the table's color by place (bottom rows; measuring only)", "",
         "Hue, saturation and brightness in OpenCV units (hue 0-180, the others 0-255). The barrel colors' windows: fixed orange hue",
         "3 to 13, S at least 140; fixed blue hue 103 to 119, S at least 113; wide (N10S1's patches) orange hue 3 to 20, S at least",
         "140; wide blue hue 95 to 119, S at least 60. Both need brightness at least 40. 'True table' = the bottom 96 rows without",
         "the label boxes. 'Reader' = `tablerow.read` with the boxes of `today`. 'In the wide windows' = the share of the true",
         "table's pixels the wide windows paint (orange / blue apart), on the original picture and on the corrected picture",
         "(what N10S1's color step reads). 'Hue gap' = the distance from the table's hue to the nearer wide window (0 = inside one).",
         "'Uneven' = the largest difference between an eighth of the band and the whole, in log color ratios.", "",
         "| place | condition | frames | truth ok | true table hue | S: median (min to max) | V: median (min to max) | S spread inside a frame | hue gap | reader ok | reader hue / S / V | in the wide windows, original: median / max (orange / blue median) | corrected picture: S median, in the wide windows median / max | in the fixed windows, max | uneven, median |",
         "|" + "---|" * 15]
    byc2 = defaultdict(list)
    for r in rows:
        byc2[(place(r), cond(r))].append(r)
    for (p, c) in sorted(byc2):
        rs = byc2[(p, c)]
        T = [r["truth"]["orig"] for r in rs if r["truth"]["orig"]["hsv"]]
        Tc = [r["truth"]["corr"] for r in rs if r["truth"]["corr"]["hsv"]]
        R = [r["src"]["today"] for r in rs if r["src"]["today"]["ok"]]
        h = lambda xs, i, k=0: lg.med([x["hsv"][i] for x in xs], k)
        P.append(f"| {p} | {c}{_tag(c)} | {len(rs)} | {sum(r['truth']['orig']['ok'] for r in rs)} | {_f(h(T, 0), 0)} | "
                 f"{_f(h(T, 1), 0)} ({_f(lg.mn([x['hsv'][1] for x in T], 0), 0)} to {_f(lg.mx([x['hsv'][1] for x in T], 0), 0)}) | "
                 f"{_f(h(T, 2), 0)} ({_f(lg.mn([x['hsv'][2] for x in T], 0), 0)} to {_f(lg.mx([x['hsv'][2] for x in T], 0), 0)}) | "
                 f"{_f(lg.med([x['sp_hsv'][1] for x in T], 0), 0)} | {_f(lg.med([x['hue_gap'] for x in T], 0), 0)} | {len(R)} | "
                 f"{_f(h(R, 0), 0)} / {_f(h(R, 1), 0)} / {_f(h(R, 2), 0)} | "
                 f"{_f(lg.med([x['in_wide'] for x in T], 3), 3)} / {_f(lg.mx([x['in_wide'] for x in T], 3), 3)} ({_f(lg.med([x['in_wide_o'] for x in T], 3), 3)} / {_f(lg.med([x['in_wide_b'] for x in T], 3), 3)}) | "
                 f"{_f(h(Tc, 1), 0)}, {_f(lg.med([x['in_wide'] for x in Tc], 3), 3)} / {_f(lg.mx([x['in_wide'] for x in Tc], 3), 3)} | "
                 f"{_f(lg.mx([x['in_fixed'] for x in T], 3), 3)} | {_f(lg.med([x['uneven'] for x in T], 2), 2)} |")
    P.append("")
    return "\n".join(L), "\n".join(P)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames, written to _smoke")
    ap.add_argument("--no-check", action="store_true")
    a = ap.parse_args()
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    if a.limit:
        stems = stems[:: max(1, len(stems) // a.limit)]
    out = OUT / "_smoke" if a.limit else OUT
    out.mkdir(parents=True, exist_ok=True)
    truth = jg.load_truth(stems)
    stored = {n: lg.stored_boxes(n) for n in STORED}
    check = {} if a.no_check else fresh_check(stems, stored)
    assert all(check.values()), f"stored boxes are stale: {check}"
    with Pool(a.jobs, initializer=_init, initargs=(truth.gts, stored)) as pool:
        rows = sorted(pool.imap_unordered(one, stems, chunksize=2), key=lambda r: r["stem"])
    (out / "measure.json").write_text(json.dumps({"check": check, "rows": rows}))
    md, pmd = tables(rows, check)
    (out / "measure.md").write_text(md)
    (out / "table_by_place.md").write_text(pmd)
    print(md)
    print()
    print(pmd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
