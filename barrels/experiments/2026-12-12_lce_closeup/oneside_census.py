#!/usr/bin/env python3
"""L-c, measuring step 3: what the one-sided stripe reading would do on every in-scope train frame. Measuring only.

Three regimes, by the row of the candidate's stripe point:

- ``cut``: rows stage 11 cannot read because the frame's bottom edge cuts the lower body band (the rule's own place);
- ``tall``: rows stage 11 can read, where the barrel the row predicts is at least 40 % of the frame's height
  (a close-up by geometry, both body bands in the frame);
- ``far``: every other row stage 11 can read.

In ``tall`` and ``far`` only NEW candidates count: the two-sided stage 11 has no candidate whose predicted box holds
the stripe point (there the one-sided reading would add nothing or would only repeat stage 11).

Each candidate is counted as: on a labelled close-up barrel of its color, on another labelled barrel of its color, on
a barrel of the other color, or on nothing; and by frame kind (clean empty, cluttered empty, with barrels). "passes"
= stage 11's own two checks (``contrast.measure``) pass. "free" = the stripe point is in no stored box of the version
(C1s, N10S1): only those could become a new box.

    python oneside_census.py --jobs 3 [--out results/2026-12-12_lce_closeup/oneside_census.json]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import closeups as cu  # noqa: E402
import oneside_measure as om  # noqa: E402

from barrels import bodytable as bt, conditions as cnd, contrast as cn, counting as ct, flicker as fk, geometry as geo, judge as jg  # noqa: E402
from barrels.detect_types import COLOR_NAMES  # noqa: E402

CAM = geo.AIM_4A8B6118_BOXFIT
CFG = cn.ContrastConfig()
VERSIONS = ("C1s", "N10S1")
_BOX: dict = {}


def _init():
    import cv2
    cv2.setNumThreads(1)
    for v in VERSIONS:
        _BOX[v] = cu.stored(v, ROOT / "results" / "versions")


def _in(box, x, y) -> bool:
    return box[0] <= x < box[2] and box[1] <= y < box[3]


def work(stem: str) -> list[dict]:
    frame = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    kind = "barrels" if gts else ("clean empty" if clean else "cluttered empty")
    states = {v: ct.classify_frame(stem, _BOX[v][stem], gts, clean).gt for v in VERSIONS}
    rgb = frame.rgb
    two = cn.find(rgb, CAM, CFG)
    rows = []
    S = bt.Pixels(rgb)
    for which in ("cut", "all"):
        cands, resp = om.read(rgb, CAM, CFG, which)
        for c in cands:
            run = cn.stripe_run(c, resp, CFG)                   # the run of agreeing columns the candidate stands on
            body = bt.read_box(S, c.box, c.stripe).score(c.color)   # the body against the table beside it (None: no side to read)
            if which == "all":
                if any(cn._inside(k.box, c.x, c.row) for k in two):
                    continue                                    # stage 11's own candidate stands here already
                regime = "tall" if c.box[3] - c.box[1] >= cu.TALL * cu.H else "far"
            else:
                regime = "cut"
            hit = [i for i, g in enumerate(gts) if _in(g.bbox, c.x, c.row)]
            same = [i for i in hit if gts[i].color == c.color]
            if same:
                i = same[0]
                on = "close-up barrel" if cu.is_closeup(gts[i].bbox) else "other barrel"
            elif hit:
                i, on = hit[0], "barrel of the other color"
            else:
                i, on = None, "nothing"
            rows.append({"stem": stem, "kind": kind, "regime": regime, "color": COLOR_NAMES[c.color], "row": c.row, "x": c.x,
                         "strength": round(c.strength, 3), "share": round(c.share, 3), "reasons": list(c.info.get("reasons", [])),
                         "run_w": round((run["b"] - run["a"]) / c.width, 2), "run_ends": [int(run["a"]), int(run["b"])],
                         "body": None if body is None else round(body, 3), "W": round(c.width, 1),
                         "on": on, "gt": i, "gt_box": list(gts[i].bbox) if i is not None else None,
                         **{f"state_{v}": (states[v][i] if i is not None else None) for v in VERSIONS},
                         **{f"free_{v}": not any(_in(b.bbox, c.x, c.row) for b in _BOX[v][stem]) for v in VERSIONS}})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--out", default=str(ROOT / "results" / "2026-12-12_lce_closeup" / "oneside_census.json"))
    ap.add_argument("--only", choices=("all", "empty"), default="all", help="empty: the frames without a barrel only (a quick first look)")
    a = ap.parse_args()
    stems = sorted(s for s in jg.train_frames()[cnd.ORDINARY] if fk.is_gated(s))
    truth = jg.load_truth(stems)
    if a.only == "empty":
        stems = [s for s in stems if not truth.gts[s]]
    kinds = Counter("barrels" if truth.gts[s] else ("clean empty" if truth.clean[s] else "cluttered empty") for s in stems)
    with Pool(a.jobs, initializer=_init) as pool:
        rows = [r for rs in pool.imap(work, stems, chunksize=4) for r in rs]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps({"frames": dict(kinds), "rows": rows}, indent=1))
    L = [f"# The one-sided reading on {len(stems)} in-scope train frames ({dict(kinds)}); stage 11's numbers, nothing new", ""]
    for regime in ("cut", "tall", "far"):
        sel = [r for r in rows if r["regime"] == regime]
        L += [f"## regime `{regime}`: {len(sel)} candidates, {sum(not r['reasons'] for r in sel)} pass the two checks", "",
              "| frame kind | on | candidates | pass | pass, in no C1s box | pass, in no N10S1 box |", "|---|---|---|---|---|---|"]
        for kind in ("clean empty", "cluttered empty", "barrels"):
            for on in ("close-up barrel", "other barrel", "barrel of the other color", "nothing"):
                s2 = [r for r in sel if r["kind"] == kind and r["on"] == on]
                if not s2:
                    continue
                p = [r for r in s2 if not r["reasons"]]
                L.append(f"| {kind} | {on} | {len(s2)} | {len(p)} | {sum(r['free_C1s'] for r in p)} | {sum(r['free_N10S1'] for r in p)} |")
        L.append("")
    cut = [r for r in rows if r["regime"] == "cut" and not r["reasons"]]
    L += ["## regime `cut`, every passing candidate", "", "| frame | kind | color | row, x | strength | stripe run, x W | body against table | on | C1s | N10S1 |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in cut:
        L.append(f"| {r['stem'][5:]} | {r['kind']} | {r['color']} | {r['row']}, {r['x']} | {r['strength']} | {r['run_w']} | {r['body']} | {r['on']} | {r['state_C1s'] or ('free' if r['free_C1s'] else 'in a box')} | {r['state_N10S1'] or ('free' if r['free_N10S1'] else 'in a box')} |")
    for v in VERSIONS:
        got = {(r["stem"], r["gt"]) for r in cut if r["on"] == "close-up barrel" and r[f"state_{v}"] == "missed"}
        L.append("")
        L.append(f"Close-up barrels {v} misses that the one-sided reading reads (regime `cut`, passing, right color): {len(got)}: {sorted(s[5:] for s, _ in got)}")
    bad = [r for r in cut if r["kind"] == "clean empty"]
    L.append("")
    L.append(f"Passing candidates on clean empty frames, regime `cut`: {len(bad)}.")
    text = "\n".join(L) + "\n"
    Path(a.out).with_suffix(".md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
