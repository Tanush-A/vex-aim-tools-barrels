#!/usr/bin/env python3
"""M4 (2026-12-20): what the occluder-edge rule says on every stripe it is asked about (``sidecut.RECORD``). Diagnostics
after the judged run; train frames only; it changes no box and picks nothing.

    python rule_look.py [VERSION ...]        # default: the two No-correction versions; writes rule_look.md

The frames: every in-scope train frame on which the version's base had a stripe with no reason for a hidden side in the
census (``census.json``). Per stripe (once per frame; a later pass's repeat is left out): each end's two bands (above the
barrel, below it) with the share of rows on the line (asks 0.6), the lean (at most 0.5 px a row), the share of barrel
rows crossed (at most 0.1) and the gap to the seen part (at most max(3 px, 0.15 W)); whether the end is cut; and the box
it places, judged against the labels and the BASE's answer (``census.judge_box``).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import census as C  # noqa: E402
import find as F  # noqa: E402

from barrels import counting as ct, detector as det, judge as jg, sidecut  # noqa: E402

OUT = F.OUT


def band_words(m: dict | None, W: float) -> str:
    if m is None or m.get("lean") is None:
        return "no line" if m is None or not m.get("n") else f"no line ({int(m['n'])} rows)"
    touch = "none" if m["touch"] is None else f"{m['touch']:.1f}"
    return f"rows on the line {m['frac']:.2f}, lean {m['lean']:+.2f}, crossed {m['cross']:.2f}, gap {touch} px"


def main() -> int:
    names = sys.argv[1:] or ["No-correction+occluder-edge", "No-correction+occluder-edge-slack"]
    cen = json.loads((OUT / "census.json").read_text())
    L = ["# M4: what the occluder-edge rule said on every stripe it was asked about", "",
         "Made by `experiments/2026-12-20_m4_hidden/rule_look.py` (diagnostics after the judged run). An end is cut when one of its two bands",
         "has at least 0.6 of its rows on a straight line, leaning at most 0.5 px a row, crossed by barrel color in at most 0.1 of the barrel's",
         "rows, and within max(3 px, 0.15 W) of the seen part. The rule places a box only when exactly one end is cut.", ""]
    for name in names:
        base = name.split("+")[0]
        stems = [s for s in cen["stems"] if ct.condition_of(s) not in F.DIM1
                 and any(r["check"] in ("side_unexplained", "outline_unknown") for r in cen["frames"][s]["v"][base]["recs"])]
        d, d0 = F._detector(name), F._detector(base)
        L += [f"## `{name}` ({len(stems)} frames)", "",
              "| frame | stripe | left end: above; below | right end: above; below | cut (left, right) | the box it places |", "|---|---|---|---|---|---|"]
        tally: dict = {}
        for s in stems:
            frame = jg.load_frame(s)
            gts, clean = ct.load_gts([s])
            fc0 = ct.classify_frame(s, F.clean_boxes(d0, frame), gts[s], clean[s])
            sidecut.RECORD = []
            try:
                F.clean_boxes(d, frame)
                recs = list(sidecut.RECORD)
            finally:
                sidecut.RECORD = None
            seen: list = []
            for r in recs:
                if any(o["body"] == r["body"] and det.box_iou(o["stripe"], r["stripe"]) > 0.5 for o in seen):
                    continue
                seen.append(r)
                b = r["bands"] or {}
                if r["sides"] is None:
                    kind = "none"
                else:
                    j = C.judge_box(r["body"], (r["sides"][0], r["rows"][0], r["sides"][1], r["rows"][1]), gts[s], fc0.gt)
                    kind = j["kind"]
                tally[kind] = tally.get(kind, 0) + 1
                L.append(f"| `{s[5:]}` | {F.NAMES[r['body']]} {list(r['stripe'])}{' thin' if r['thin'] else ''} | {band_words(b.get('L up'), r['W'])}; {band_words(b.get('L down'), r['W'])} | "
                         f"{band_words(b.get('R up'), r['W'])}; {band_words(b.get('R down'), r['W'])} | {r['cut']} | {kind} |")
        L += ["", "Boxes placed, by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(tally.items())) + ".", ""]
    (OUT / "rule_look.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
