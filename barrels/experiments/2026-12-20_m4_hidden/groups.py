#!/usr/bin/env python3
"""M4 (2026-12-20): the tables of ``find.py``'s output. Reads results/2026-12-20_m4_hidden/find.json (or ``--in``), opens no
image and runs no detector.

    python groups.py [--in find.json] [--explore] [--misses No-correction] [--md]

- the count of hidden barrels found, per version, in normal and in harsh light, under each definition of "hidden";
- ``--misses V``: every hidden barrel in normal light that version V does not find, with what each pass painted, the log
  entries on it, the boxes made on it and stage 11's candidates;
- ``--explore``: label counts by scene tag and by flag (how a count such as "52" may have been made).
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-20_m4_hidden"


def covered(b: dict, others: list[dict]) -> float:
    """The share of this label's box that labels standing nearer (a lower bottom edge) cover: by the labels alone."""
    x0, y0, x1, y1 = b["bbox"]
    if x1 <= x0 or y1 <= y0:
        return 0.0
    cells = set()
    for o in others:
        if o is b or o["bbox"][3] <= y1:
            continue
        a0, b0, a1, b1 = max(x0, o["bbox"][0]), max(y0, o["bbox"][1]), min(x1, o["bbox"][2]), min(y1, o["bbox"][3])
        for yy in range(b0, b1):
            for xx in range(a0, a1):
                cells.add((xx, yy))
    return len(cells) / ((x1 - x0) * (y1 - y0))


def touches(b: dict, others: list[dict]) -> bool:
    """A label of another barrel overlaps this one or stands within 3 px of it sideways, at shared rows."""
    x0, y0, x1, y1 = b["bbox"]
    for o in others:
        if o is b:
            continue
        ox0, oy0, ox1, oy1 = o["bbox"]
        if min(y1, oy1) - max(y0, oy0) > 0 and min(x1, ox1) - max(x0, ox0) > -3:
            return True
    return False


DEFS = {
    "flag occluded": lambda b, fr: "occluded" in b["flags"],
    "flag occluded, or a nearer label covers a tenth": lambda b, fr: "occluded" in b["flags"] or covered(b, fr) >= 0.10,
    "scene occl or occlx (every barrel in it)": lambda b, fr: b["scene"] in ("occl", "occlx"),
    "any label flag (occluded, truncated, held, no_stripe)": lambda b, fr: bool(set(b["flags"]) - {"bottom_estimated"}),
    "touching: another label overlaps or is within 3 px": lambda b, fr: touches(b, fr),
    "close-up: flag truncated": lambda b, fr: "truncated" in b["flags"],
}


def weight(bs: list[dict]) -> dict:
    """Per barrel its placement weight inside a group of frames: 1 / the lights of its placement that are in the group."""
    n = Counter(tuple(b["placement"]) for b in bs)
    return {id(b): 1.0 / n[tuple(b["placement"])] for b in bs}


def table(d: dict, md: bool) -> None:
    vs = d["versions"]
    frames = defaultdict(list)
    for b in d["barrels"]:
        frames[b["stem"]].append(b)
    for light in ("normal", "harsh"):
        print(f"\n## {light} light: hidden barrels found (per frame; in brackets each barrel once, by placement)\n")
        print("| definition | barrels | " + " | ".join(vs) + " |")
        print("|---|---:|" + "---:|" * len(vs))
        for name, fn in DEFS.items():
            bs = [b for b in d["barrels"] if b["light"] == light and fn(b, frames[b["stem"]])]
            w = weight(bs)
            cells = []
            for v in vs:
                f = sum(b["state"][v] == "found" for b in bs)
                fw = sum(w[id(b)] for b in bs if b["state"][v] == "found")
                o = sum(b["state"][v] == "off" for b in bs)
                cells.append(f"{f} ({fw:.2f}); box off {o}")
            print(f"| {name} | {len(bs)} ({sum(w.values()):.2f}) | " + " | ".join(cells) + " |")


def explore(d: dict) -> None:
    vs = d["versions"]
    for light in ("normal", "harsh"):
        bs = [b for b in d["barrels"] if b["light"] == light]
        print(f"\n{light}: {len(bs)} labels on {len({b['stem'] for b in bs})} frames")
        for keyname, keyfn in (("scene", lambda b: [b["scene"]]), ("flag", lambda b: b["flags"] or ["(none)"]), ("condition", lambda b: [b["condition"]])):
            c = defaultdict(list)
            for b in bs:
                for k in keyfn(b):
                    c[k].append(b)
            print(f"  by {keyname}: " + "; ".join(f"{k} {len(v)} (not found: " + ", ".join(f"{sum(b['state'][x] != 'found' for b in v)}" for x in vs) + ")" for k, v in sorted(c.items())))


def one_miss(b: dict, v: str) -> None:
    det = b["detail"].get(v)
    print(f"\n### {b['stem']} #{b['gi']} {b['color']} {b['bbox']} flags {b['flags']}  states " + ", ".join(f"{k} {s}" for k, s in b["state"].items()))
    if det is None:
        print("   found by this version")
        return
    print(f"   labels standing nearer cover {det['hidden_by_labels']:.0%} of its box; in view: body {det['body_px_in_view']} px, stripe {det['stripe_px_in_view']} px (rows {det['stripe_rows']})")
    for f in det["final"]:
        print(f"   FINAL {f['state']}: {f['color']} {f['box']} {f['source']} {f['flags']} iou {f['iou']} on {f['on']} bottom {f['bottom_error_px']:+d} (tol {f['bottom_tol_px']}) strict {f['strict']}")
    for p in det["passes"]:
        print(f"   pass {p['i']}: body {p['body']:.0%} stripe {p['stripe']:.0%}")
        for bx in p["boxes"]:
            print(f"      box {bx['color']} {bx['box']} {bx['source']} {bx['flags']} iou {bx['iou']} bottom {bx['bottom_error_px']:+d} (tol {bx['bottom_tol_px']}) strict {bx['strict']}")
        for e in p["log"]:
            rest = {k: x for k, x in e.items() if k not in ("stage", "why", "bbox")}
            print(f"      log {e['stage']}/{e['why']} {e['bbox']} {rest}")
    for c in det["cands"]:
        print(f"   stage 11 call {c['call']}: {c['color']} at ({c['x']}, {c['row']}) strength {c['strength']} share {c['share']} painted {c['painted']} {c['reasons']} box {c['box']}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", default="find.json")
    ap.add_argument("--explore", action="store_true")
    ap.add_argument("--misses", default="")
    ap.add_argument("--light", default="normal")
    ap.add_argument("--all-kinds", action="store_true", help="--misses: every barrel not found, not only those flagged occluded")
    ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    d = json.loads((OUT / a.inp).read_text())
    print(json.dumps(d["check"], indent=1))
    table(d, a.md)
    if a.explore:
        explore(d)
    if a.misses:
        for b in d["barrels"]:
            if b["light"] == a.light and b["state"][a.misses] != "found" and (a.all_kinds or "occluded" in b["flags"]):
                for v in d["versions"]:
                    if v == a.misses:
                        one_miss(b, v)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
