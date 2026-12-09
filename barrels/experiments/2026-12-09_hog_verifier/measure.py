#!/usr/bin/env python3
"""Step 1 (no learning): per place and version, clean train photos, brightness 1 out: true boxes, boxes not on their
barrel (on nothing / second / wrong color), boxes on empty frames. Boxes on nothing = the most a verifier can remove.

    python measure.py      -> results/2026-12-09_hog_verifier/measure.md, measure.json
"""
from __future__ import annotations

import json

import numpy as np

import common as C
import data as D


def table(stems) -> dict:
    out = {}
    for vi, v in enumerate(C.VERSIONS):
        rows = {}
        for place, ss in sorted(D.places(stems).items()) + [("ALL", stems)]:
            r = {"frames": len(ss), "barrels": 0, "true": 0, "nothing": 0, "second": 0, "wrong": 0, "on_empty": 0, "on_clean_empty": 0}
            for s in ss:
                d = D.load(s)
                st = D.props(s, 0, vi)["state"]
                n_gt = len(d["gt_bb"])
                r["barrels"] += n_gt
                r["true"] += int(np.isin(st, C.TRUE_STATES).sum())
                r["nothing"] += int((st == C.ct.NOTHING).sum())
                r["second"] += int((st == C.ct.SECOND).sum())
                r["wrong"] += int((st == C.ct.WRONG).sum())
                if n_gt == 0:
                    r["on_empty"] += len(st)
            rows[place] = r
        out[v] = rows
    return out


def md(t: dict, title: str) -> list[str]:
    L = [f"## {title}", ""]
    for v, rows in t.items():
        L += [f"### {v}", "", "| place | frames | barrels (label boxes) | true boxes | on nothing | second box | wrong color | boxes on empty frames |", "|---|---|---|---|---|---|---|---|"]
        for p, r in rows.items():
            L.append(f"| {p} | {r['frames']} | {r['barrels']} | {r['true']} | {r['nothing']} | {r['second']} | {r['wrong']} | {r['on_empty']} |")
        L.append("")
    return L


def main() -> int:
    st = C.ordinary_stems()
    a = table(C.in_scope(st))
    b = table(st)
    (C.OUT / "measure.json").write_text(json.dumps({"in_scope": a, "all": b}, indent=1))
    L = ["# Step 1: what there is to remove (clean train photos, no learning)", "",
         "Counts are per frame (a barrel shot under 3 lights counts 3 times). 'True boxes' = found or found with the box off.",
         "'On nothing' boxes are what a shape verifier can remove; a second box or a wrong-color box sits on a barrel.", ""]
    L += md(a, "Brightness 1 out (in scope)")
    L += md(b, "All 261 ordinary train frames")
    (C.OUT / "measure.md").write_text("\n".join(L))
    for v, rows in a.items():
        r = rows["ALL"]
        print(f"{v:10s} true {r['true']:4d}  nothing {r['nothing']:3d}  second {r['second']:3d}  wrong {r['wrong']:3d}  on empty {r['on_empty']}  "
              + " ".join(f"{p}:{x['nothing']}" for p, x in rows.items() if p != "ALL" and x["nothing"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
