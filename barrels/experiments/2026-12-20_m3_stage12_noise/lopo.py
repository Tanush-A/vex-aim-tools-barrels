#!/usr/bin/env python3
"""The stop bar of PREREG.md on the what-if scan, with all places and with each place left out in turn (reads what
``whatif.py`` kept; no detector run).

    python lopo.py No-correction --noise cal --cache DIR

The bar (PREREG.md): a rule keeps at least 95 % of the distinct barrels only stage 12 finds, and removes at least a
third of stage 12's stray boxes that come and go. The pick, if one must be made among the rules of the family
``background k``: of those that meet the bar, the one that removes the most strays (a tie: the smaller k).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import whatif as W  # noqa: E402

from barrels import counting as ct  # noqa: E402

KEEP, REMOVE = 0.95, 1.0 / 3.0


def bar(res: dict) -> dict:
    none = res["none"]
    out = {}
    for lab, s in res.items():
        if lab == "none":
            continue
        nb, ns = len(none["barrel_keys"]), none["s12_stray_blinking"]
        kept = len(set(s["barrel_keys"]) & set(none["barrel_keys"]))
        rem = ns - s["s12_stray_blinking"]
        out[lab] = {"kept": kept, "of": nb, "removed": rem, "strays": ns, "meets": (nb == 0 or kept >= KEEP * nb) and ns > 0 and rem >= REMOVE * ns}
    return out


def pick(b: dict, rules: dict) -> str | None:
    fam = [(-(v["removed"]), float(rules[lab]["noise"]["background"]), lab) for lab, v in b.items() if v["meets"] and set(rules[lab].get("noise", {})) == {"background"}]
    return min(fam)[2] if fam else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    js = json.loads((Path(a.cache) / f"{a.name}_{a.noise}_flicker" / f"_whatif{a.tag}.json").read_text())
    rules, recs = js["rules"], js["frames"]
    stems = list(recs)
    gts, clean = ct.load_gts(stems)
    n_gt = {s: len(gts[s]) for s in stems}
    places = sorted({ct.place_of(s) for s in stems})
    L = [f"# The stop bar on the what-if scan, {a.name}, noise {a.noise}: all places, then each place left out", "",
         f"The bar: at least {KEEP:.0%} of the barrels only stage 12 finds kept, and at least a third of stage 12's stray boxes that come and go removed. "
         "A cell: barrels kept of the version's / strays removed of the version's; **bold** = meets the bar.", "",
         "| frames | " + " | ".join(lab for lab in rules if lab != "none") + " | the pick among `background k` |", "|---|" + "---|" * len(rules)]
    for fold in ["all places"] + places:
        sub = {s: r for s, r in recs.items() if ct.place_of(s) != fold}
        res = {lab: W.summarize(sub, lab, n_gt, clean) for lab in rules}
        b = bar(res)
        cells = [(f"**{v['kept']} of {v['of']} / {v['removed']} of {v['strays']}**" if v["meets"] else f"{v['kept']} of {v['of']} / {v['removed']} of {v['strays']}") for v in b.values()]
        L.append(f"| {fold if fold == 'all places' else 'without ' + fold} | " + " | ".join(cells) + f" | {pick(b, rules) or 'none meets the bar'} |")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
