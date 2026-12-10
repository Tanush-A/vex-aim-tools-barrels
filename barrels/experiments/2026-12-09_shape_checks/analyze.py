#!/usr/bin/env python3
"""The census tables and the stop conditions (PREREG.md sections 1 to 3), from results/2026-12-09_shape_checks/census.jsonl.
Brightness 1 rows are shown apart and never enter a number that decides anything. MEASURING ONLY.

    python analyze.py            -> results/2026-12-09_shape_checks/census.md, stops.json
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from barrels import shape_checks as sc  # noqa: E402

OUT = ROOT / "results" / "2026-12-09_shape_checks"
CFG = sc.ShapeConfig()
CHECKS = ("s2", "s3", "s23")
LIGHTS = ("window / overhead / mixed", "lamp 6", "lamp 3", "overhead dim", "brightness 1 (out of scope)")
BANDS = ("under 20", "20-30", "30-45", "over 45")
OCCL = ("alone", "half-hidden", "touching", "cut")


def load(path=OUT / "census.jsonl"):
    rows = [json.loads(l) for l in path.open()]
    today_boxes = defaultdict(list)
    for r in rows:
        if r["kind"] == "today":
            today_boxes[r["stem"]].append(r["bbox"])
    for r in rows:
        others = r.get("others")
        if others is None:                         # half-pass and logged boxes: the other boxes of the frame are not
            others = [b for b in today_boxes[r["stem"]] if b != r["bbox"]]   # stored; today's boxes stand in (3a only)
        r["why"] = {c: sc.decide(r["m"], c, CFG, tuple(r["bbox"]), [tuple(o) for o in others]) for c in CHECKS}
        m = r["m"] or {}
        r["layout"] = sc.layout_score(m) if r["m"] else None
        r["soft"] = sc.soft_score(m) if r["m"] else None
    return rows


def med(v):
    v = [x for x in v if x is not None]
    return f"{np.median(v):.2f}" if v else "-"


def share(v):
    v = list(v)
    return f"{np.mean(v) * 100:.0f} %" if v else "-"


def g(r, k):
    return (r["m"] or {}).get(k)


PART_HEAD = "| group | n | left | right | top | base | stripe up | stripe low | decoys: left / right / base | m2 > 0 |"


def part_row(name, rs) -> str:
    return (f"| {name} | {len(rs)} | " + " | ".join(med(g(r, 's_' + k) for r in rs) for k in sc.PARTS)
            + f" | {med(g(r, 'dec_left') for r in rs)} / {med(g(r, 'dec_right') for r in rs)} / {med(g(r, 'dec_base') for r in rs)}"
            + f" | {share((g(r, 'm2') or 0) > 0 for r in rs if g(r, 'm2') is not None)} |")


def removed(rs, c):
    return sum(1 for r in rs if r["why"][c])


def main() -> int:
    rows = load()
    gt = [r for r in rows if r["kind"] == "gt" and r["m"] is not None]
    gts = [r for r in gt if not r["dim1"]]
    L = ["# The census (shape checks, ranks 2 and 3)", "",
         f"Rows: {len(rows)}. Labelled barrels measured: {len(gt)} ({len(gts)} in scope; brightness 1 shown apart). "
         "Support = mean agreement of the photo's gradient direction with the outline's normal (0 none, 1 all); outer parts on gray, "
         "|sum|; stripe borders on the red-against-blue channel, signed. Decoy level = the best of four decoy outlines. "
         "m2 = the largest margin of left, right and base over their decoys. Medians.", ""]
    nofit = [r for r in rows if r["kind"] == "gt" and r["m"] is None]
    L += [f"Labelled barrels with no distance from their box (not measured): {len(nofit)}.", ""]

    # ---------------- rank 2 census on the labelled barrels
    L += ["## Rank 2: outline support on the labelled barrels (hand boxes)", "", "### By light", "", PART_HEAD, "|" + "---|" * 10]
    for k in LIGHTS:
        rs = [r for r in gt if r["light"] == k]
        if rs:
            L.append(part_row(k, rs))
    L += ["", "### By distance band (predicted width, px; in scope)", "", PART_HEAD, "|" + "---|" * 10]
    for k in BANDS:
        L.append(part_row(k, [r for r in gts if r["band"] == k]))
    L += ["", "### By occlusion (in scope)", "", PART_HEAD, "|" + "---|" * 10]
    for k in OCCL:
        L.append(part_row(k, [r for r in gts if r["occl"] == k]))
    L += ["", "### Light x occlusion (in scope; share with m2 > 0, n)", "", "| light | " + " | ".join(OCCL) + " |", "|" + "---|" * 5]
    for lk in LIGHTS[:-1]:
        cells = []
        for ok in OCCL:
            rs = [r for r in gts if r["light"] == lk and r["occl"] == ok and g(r, "m2") is not None]
            cells.append(f"{share(g(r, 'm2') > 0 for r in rs)} ({len(rs)})" if rs else "-")
        L.append(f"| {lk} | " + " | ".join(cells) + " |")
    L += ["", "### By what today and the color step do with the barrel (in scope)", "", PART_HEAD, "|" + "---|" * 10]
    for k, f in (("found by the color step (stages 1-10)", lambda r: r["state_fixed"] != "missed"),
                 ("missed by the color step", lambda r: r["state_fixed"] == "missed"),
                 ("missed by the color step, found by today", lambda r: r["state_fixed"] == "missed" and r["state_today"] != "missed"),
                 ("missed by today", lambda r: r["state_today"] == "missed")):
        L.append(part_row(k, [r for r in gts if f(r)]))

    # ---------------- the stop conditions
    stops = {}
    miss = [r for r in gts if r["state_fixed"] == "missed"]
    low = [all((g(r, "s_" + k) is None) or g(r, "s_" + k) < 0.40 for k in sc.PARTS) for r in miss]
    fnd = [r for r in gts if r["state_fixed"] != "missed"]
    lowf = [all((g(r, "s_" + k) is None) or g(r, "s_" + k) < 0.40 for k in sc.PARTS) for r in fnd]
    stops["S2a"] = {"value": float(np.mean(low)) if low else None, "n": len(miss), "limit": ">= 0.50", "fired": bool(low) and float(np.mean(low)) >= 0.5,
                    "reference_found": float(np.mean(lowf)) if lowf else None}
    small = [g(r, "m2") for r in gts if r["band"] == "under 20" and g(r, "m2") is not None]
    stops["S2b"] = {"value": float(np.median(small)) if small else None, "n": len(small), "limit": "<= 0", "fired": bool(small) and float(np.median(small)) <= 0}
    for k, key in (("half-hidden", "S2c_half"), ("touching", "S2c_touch")):
        rs = [r for r in gts if r["occl"] == k]
        v = removed(rs, "s2") / max(1, len(rs))
        stops[key] = {"value": v, "n": len(rs), "limit": "> 0.05", "fired": v > 0.05}
    row_b = [r for r in gts if r["row"]]
    for c in ("s3", "s23"):
        v = removed(row_b, c) / max(1, len(row_b))
        stops[f"S3a_{c}"] = {"value": v, "n": len(row_b), "limit": "> 0.02", "fired": v > 0.02}
    t24 = [r for r in rows if r["kind"] == "trap24"]

    def mask_removes(r):
        sol, sh, bf = r.get("solid"), r.get("stripe_h_ratio"), r.get("body_fill")
        return (sol is not None and sol < 0.40) or (sh is not None and bf is not None and sh > 1.25 and bf < 0.6)
    r3 = [i for i, r in enumerate(t24) if r["why"]["s3"]]
    only = [i for i in r3 if not mask_removes(t24[i])]
    stops["S3b"] = {"value": f"rank 3 removes {len(r3)} of {len(t24)}; {len(only)} of them the mask checks keep", "n": len(t24),
                    "limit": "every rank 3 removal also a mask-check removal", "fired": len(only) == 0}
    L += ["", "## The stop conditions (PREREG section 2)", "", "| condition | value | n | fires when | fired |", "|---|---|---|---|---|"]
    names = {"S2a": "share of the barrels the color step loses under 0.40 on every part",
             "S2b": "median m2 of barrels under 20 px wide",
             "S2c_half": "share of half-hidden barrels s2 removes", "S2c_touch": "share of touching barrels s2 removes",
             "S3a_s3": "share of barrels in a row s3 removes", "S3a_s23": "share of barrels in a row s23 removes",
             "S3b": "logged traps rank 3 removes beyond the mask checks"}
    for k, v in stops.items():
        val = v["value"] if isinstance(v["value"], str) else ("-" if v["value"] is None else f"{v['value']:.3f}")
        L.append(f"| {k}: {names[k]} | {val} | {v['n']} | {v['limit']} | **{'YES' if v['fired'] else 'no'}** |")
    L += ["", f"Reference for S2a: the same share among barrels the color step finds: {stops['S2a']['reference_found']:.3f}." if stops['S2a']['reference_found'] is not None else ""]

    # ---------------- what each check removes, every population
    L += ["", "## What each rule removes", "", "| population | n | s2 | s3 | s23 | median m2 | median layout | median soft |", "|---|---|---|---|---|---|---|---|"]

    def pop(name, rs):
        L.append(f"| {name} | {len(rs)} | {removed(rs, 's2')} | {removed(rs, 's3')} | {removed(rs, 's23')} | {med(g(r, 'm2') for r in rs)} | "
                 f"{med(r['layout'] for r in rs)} | {med(r['soft'] for r in rs)} |")
    for k in OCCL:
        pop(f"labelled barrels, {k} (in scope)", [r for r in gts if r["occl"] == k])
    pop("labelled barrels in a row (in scope)", row_b)
    pop("labelled barrels, brightness 1 (out of scope)", [r for r in gt if r["dim1"]])
    for kind, title in (("half", "half pass, no check"), ("patch", "N10S1's patch boxes")):
        bases = sorted({r.get("base", "N10S1") for r in rows if r["kind"] == kind})
        for b in bases:
            for clean in (True, False):
                rs = [r for r in rows if r["kind"] == kind and r.get("base", "N10S1") == b and (r["seed"] == 0) == clean and not r["dim1"] and r["m"]]
                on = [r for r in rs if r["state"] in ("found", "off")]
                off = [r for r in rs if r["state"] not in ("found", "off")]
                tag = "clean" if clean else "seeds 1-6"
                pop(f"{title} ({b}), on a barrel, {tag}", on)
                pop(f"{title} ({b}), not on a barrel, {tag}", off)
                for t in sorted({r.get("trap") or "other" for r in off}):
                    pop(f"... of which {t}", [r for r in off if (r.get("trap") or "other") == t])
                pop(f"... of which on an empty frame", [r for r in off if r.get("empty")])
    pop("the 24 logged traps (2026-11-27)", [r for r in t24 if r["m"]])
    tb = [r for r in rows if r["kind"] == "today" and not r["dim1"] and r["m"]]
    pop("today's boxes on a barrel (second question)", [r for r in tb if r["state"] in ("found", "off")])
    pop("today's boxes not on a barrel", [r for r in tb if r["state"] not in ("found", "off")])

    # ---------------- the logged traps one by one
    L += ["", "## The 24 logged traps, one by one", "", "| frame | state | box | m2 | layout | s2 | s3 | s23 | mask checks |", "|---|---|---|---|---|---|---|---|---|"]
    for r in t24:
        m2, lay = g(r, "m2"), r["layout"]
        L.append(f"| {r['stem'][5:]} | {r['state']} | {r['bbox']} | {'-' if m2 is None else f'{m2:.2f}'} | "
                 f"{'-' if lay is None else f'{lay:.2f}'} | {','.join(r['why']['s2']) or 'kept'} | "
                 f"{','.join(r['why']['s3']) or 'kept'} | {','.join(r['why']['s23']) or 'kept'} | {'removes' if mask_removes(r) else 'keeps'} |")

    # ---------------- rank 3 numbers by group
    L += ["", "## Rank 3: around and inside (medians)", "",
          "| group | n | sides above top (min L, R) | sides below base | top margin | ring left / right / above / below | crossing | stripe borders (min) | hw | agree | reach (max L, R) | layout |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]

    def r3row(name, rs):
        def mn(r, a, b):
            x, y = g(r, a), g(r, b)
            return None if x is None or y is None else min(x, y)

        def mx(r, a, b):
            x = [v for v in (g(r, a), g(r, b)) if v is not None]
            return max(x) if x else None
        L.append(f"| {name} | {len(rs)} | {med(mn(r, 'above_L', 'above_R') for r in rs)} | {med(mn(r, 'below_L', 'below_R') for r in rs)} | "
                 f"{med(g(r, 'm_top') for r in rs)} | {med(g(r, 'ring_left') for r in rs)} / {med(g(r, 'ring_right') for r in rs)} / "
                 f"{med(g(r, 'ring_above') for r in rs)} / {med(g(r, 'ring_below') for r in rs)} | {med(mx(r, 'cross_L', 'cross_R') for r in rs)} | "
                 f"{med(mn(r, 's_su', 's_sl') for r in rs)} | {med(g(r, 'hw') for r in rs)} | {med(g(r, 'agree') for r in rs)} | "
                 f"{med(mx(r, 'reach_L', 'reach_R') for r in rs)} | {med(r['layout'] for r in rs)} |")
    r3row("barrels alone", [r for r in gts if r["occl"] == "alone"])
    r3row("barrels in front of or beside barrels", row_b)
    r3row("barrels half-hidden", [r for r in gts if r["occl"] == "half-hidden"])
    r3row("the 24 logged traps", [r for r in t24 if r["m"]])
    hp = [r for r in rows if r["kind"] in ("half", "patch") and r["state"] not in ("found", "off") and not r["dim1"] and r["m"]]
    for t in sorted({r.get("trap") or "other" for r in hp}):
        r3row(f"proposer false boxes: {t}", [r for r in hp if (r.get("trap") or "other") == t])
    r3row("proposer boxes on a barrel", [r for r in rows if r["kind"] in ("half", "patch") and r["state"] in ("found", "off") and not r["dim1"] and r["m"]])

    # ---------------- flips under the noise seeds (proposer boxes seen in two runs or more)
    L += ["", "## Flips under the six noise seeds", "",
          "A proposer box is followed over the clean run and seeds 1-6 (same base, frame, color, IoU over 0.5). It flips when a check keeps it "
          "in some runs and removes it in others.", "", "| boxes | followed in 2 runs or more | s2 flips | s3 flips | s23 flips |", "|---|---|---|---|---|"]
    for kind in ("half", "patch"):
        tracks = []
        for r in sorted([r for r in rows if r["kind"] == kind and not r["dim1"] and r["m"]], key=lambda r: r["seed"]):
            key = (r.get("base", "N10S1"), r["stem"], r["color"])
            for t in tracks:
                if t["key"] == key and _iou(t["box"], r["bbox"]) > 0.5 and r["seed"] not in t["seeds"]:
                    t["seeds"].add(r["seed"])
                    t["dec"].append({c: bool(r["why"][c]) for c in CHECKS})
                    break
            else:
                tracks.append({"key": key, "box": r["bbox"], "seeds": {r["seed"]}, "dec": [{c: bool(r["why"][c]) for c in CHECKS}]})
        many = [t for t in tracks if len(t["seeds"]) > 1]
        fl = {c: sum(1 for t in many if len({d[c] for d in t["dec"]}) > 1) for c in CHECKS}
        L.append(f"| {kind} | {len(many)} | {fl['s2']} | {fl['s3']} | {fl['s23']} |")

    # ---------------- second question: today's boxes on a barrel that a rule removes
    L += ["", "## Second question: the checks on every box of today (clean, in scope)", ""]
    for c in CHECKS:
        lost = [r for r in tb if r["state"] in ("found", "off") and r["why"][c]]
        L.append(f"- **{c}** removes {len(lost)} of {sum(1 for r in tb if r['state'] in ('found', 'off'))} boxes on a barrel "
                 f"({sum(1 for r in lost if r['state'] == 'found')} strict hits), and {removed([r for r in tb if r['state'] not in ('found', 'off')], c)} "
                 f"of {sum(1 for r in tb if r['state'] not in ('found', 'off'))} boxes off a barrel. By source: "
                 + ", ".join(f"{s} {n}" for s, n in sorted(_count(r.get('source', '') for r in lost).items())))
    (OUT / "census.md").write_text("\n".join(L) + "\n")
    (OUT / "stops.json").write_text(json.dumps(stops, indent=1))
    print("\n".join(L))
    return 0


def _count(it):
    d = defaultdict(int)
    for x in it:
        d[x] += 1
    return d


def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


if __name__ == "__main__":
    sys.exit(main())
