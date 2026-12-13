#!/usr/bin/env python3
"""L-a step 2b (2026-12-12): the ceiling and the risk of the rule as it is pre-registered, read off ``census.json``.
Measuring only; no detector runs.

The rule (PREREG.md): at the add test, an earlier box of the OTHER color does not block a new box when the two stand
at least one barrel width (25.5 mm) apart on the table AND are staggered (candidate rule D of the census); at stage
11's ``found_already`` test, an earlier box of the OTHER color does not block a candidate whose predicted box stands
in front of it (its top edge and its bottom edge both lower in the picture). A same-color box always blocks.

    python ceiling.py [census.json]
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from barrels import conditions as cnd, judge as jg

ROOT = Path(__file__).resolve().parents[2]
CN = {1: "orange", 2: "blue"}


def in_front(new, old) -> bool:
    return new[1] > old[1] and new[3] > old[3]


def let_in(d) -> bool:
    if d["group"] != "other":
        return False
    if d["site"] == "found_already":
        return all(in_front(d["bbox"], b["bbox"]) for b in d["blockers"])
    return bool(d["let_in"]["D"])


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results" / "2026-12-12_la_overlap" / "census.json"
    J = json.loads(path.read_text())
    stems = jg.train_frames()[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    lights = Counter(truth.placements.key[k] for k in truth.placements.key)       # frames (lights) per placement, all 261
    L = ["# L-a: the ceiling and the risk of the pre-registered rule, from the census", "",
         "Each labelled barrel once per frame. weight = 1 / the lights its placement was shot under (the judge counts a placement once).", "",
         "| version | barrels the rule could find (frames) | in placements | boxes it could let in that are not on a missed barrel | same-color losses it leaves |", "|---|---:|---:|---:|---:|"]
    detail = []
    for n in J["versions"]:
        gain, risk, left = {}, {}, set()
        for d in J["records"][n]:
            key = (d["stem"], d["color"], d["label"] if d["label"] is not None else tuple(v // 8 for v in d["bbox"]))
            if let_in(d):
                (gain if d["kind"] == "loss" else risk).setdefault(key, []).append(d)
            elif d["kind"] == "loss":
                left.add(key)
        left -= set(gain)
        w = sum(1.0 / lights[truth.placements.key[(s, gi)]] for s, _, gi in gain)
        L.append(f"| {n} | {len(gain)} | {w:.2f} | {len(risk)} | {len(left)} |")
        for (s, c, gi), ds in sorted(gain.items()):
            detail.append(f"| {n} | {s} | {CN[c]} #{gi} | {', '.join(dict.fromkeys(x['site'] for x in ds))} | 1/{lights[truth.placements.key[(s, gi)]]} |")
        for (s, c, _), ds in sorted(risk.items()):
            detail.append(f"| {n} | {s} | {CN[c]} {ds[0]['kind']} (RISK) | {', '.join(dict.fromkeys(x['site'] for x in ds))} | |")
    L += ["", "| version | frame | barrel | where it is let in | weight |", "|---|---|---|---|---|"] + detail
    out = path.parent / "ceiling.md"
    out.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
