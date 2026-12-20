#!/usr/bin/env python3
"""M2 step 1: the tables of ``measure.py`` (measure.json, noise.json -> measure.md). No frame is opened; label files are
read once (which barrel is which placement). Nothing is judged here: a "candidate" is a place the new reading would
propose, not a box."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m2_dark_bands"
VERSIONS = ("Current", "No-correction", "With-correction")
OFFS = ("8", "4", "2", "1", "0")
FLOORS = (0.6, 0.8, 0.95, 1.15, 1.3, 1.5)
FLOOR = 1.15                        # stage 11's own
ORANGE_MIN = 0.8                    # stage 11's own
BINS = ((0, 25, "under 25"), (25, 50, "25 to 50"), (50, 100, "50 to 100"), (100, 1e9, "100 and up"))
PLAIN_BAD = ("occluded", "truncated", "held", "no_stripe")


def group_of(fr: dict) -> str:
    """The dark places apart: the ottoman, the black table, lamp at brightness 3 (wood desk, glass, bath tile), the rest."""
    if fr["place"] == "home_ottoman":
        return "ottoman"
    if fr["place"] == "home_black":
        return "black table"
    if re.match(r"lamp[a-z]+3_", fr["condition"]):
        return "lamp 3"
    return "elsewhere"


GROUPS = ("ottoman", "black table", "lamp 3", "elsewhere")


def bin_of(v: float) -> str:
    for lo, hi, name in BINS:
        if lo <= v < hi:
            return name
    return BINS[-1][2]


def med(v, nd=2) -> str:
    v = [x for x in v if x is not None]
    return "" if not v else f"{float(np.median(v)):.{nd}f}"


def passes(c: dict, floor: float, k: float, orange: str = "o") -> bool:
    """A collected candidate under a setting: the smaller side at least ``floor``, each side at least ``k`` times its
    own spread, stage 11's extent checks, and the orange part reddish (0.8) read at the candidate's own offset
    (``orange`` "o") or as stage 11 reads it (per pixel, offset 8: "8")."""
    if min(c["A"], c["B"]) < floor or c["A"] < k * c["sA"] or c["B"] < k * c["sB"]:
        return False
    if set(c["reasons"]) - {"orange_min"}:
        return False
    op = c["orange_o"] if orange == "o" else c["orange8"]
    return op is not None and op >= ORANGE_MIN


V_MIN = 25                          # stage 11's own brightness floor: a band whose mean is under it is "dark"


def band_ratio(x: dict) -> float:
    """The brightest of the three bands over the darkest, brightness = the mean of the band's R and B means."""
    m = [(r + b) / 2 for r, b in zip(x["Rm"], x["Bm"])]
    return max(m) / max(min(m), 0.5)


def found_ratio(frames: list, without: str | None = None) -> float:
    """The largest band ratio among the plain barrels Current finds (read at the best point of the sums reading at
    offset 8), optionally without one place: what a barrel's three bands look like where nothing is in doubt."""
    return max(band_ratio(b["sums"]["8"]) for fr in frames for b in fr["barrels"]
               if fr["place"] != without and b["states"]["Current"] == "found" and not b["flags"] and "8" in b["sums"] and b["sums"]["8"]["share_ok"])


def new_for(c: dict, v: str) -> bool:
    """Not stage 11's own (no stage 11 candidate's predicted box holds it) and in no box the version already draws."""
    return not c["in_s11"] and not c["in_box"][v]


def grid(frames: list, v: str, k: float, orange: str = "o", only=None) -> dict:
    """{(offset, floor): {"gain": set of (stem, barrel), "clean": [...], "clutter": [...], "off": [...]}} for one version."""
    out = {}
    klist = "5" if k >= 5 else "3"
    for o in OFFS:
        for fl in FLOORS:
            cell = {"gain": set(), "clean": [], "clutter": [], "off": []}
            for fr in frames:
                if only is not None and not only(fr):
                    continue
                for c in fr["cands"][f"{o}|{klist}"]:
                    if not new_for(c, v) or not passes(c, fl, k, orange):
                        continue
                    if c["kind"] == "on":
                        if fr["barrels"][c["gt"]]["states"][v] != "found":
                            cell["gain"].add((fr["stem"], c["gt"]))
                        else:
                            cell["off"].append((fr["stem"], c))        # a second candidate on a found barrel, outside its box
                    elif fr["negative"]:
                        cell["clean" if fr["clean"] else "clutter"].append((fr["stem"], c))
                    else:
                        cell["off"].append((fr["stem"], c))
            out[(o, fl)] = cell
    return out


def main() -> int:
    d = json.loads((OUT / "measure.json").read_text())
    frames = d["frames"]
    L = ["# M2 step 1: stage 11's two sides on dark bands, measured (no detector change)", "",
         f"{len(frames)} in-scope train frames (brightness 1 never opened), {sum(len(f['barrels']) for f in frames)} labelled barrels, "
         f"{sum(f['negative'] for f in frames)} empty frames ({sum(f['negative'] and f['clean'] for f in frames)} clean). "
         f"Noise scene class of the camera-matched model: {dict(Counter(f['kind'] for f in frames))}.", "",
         "TODAY = stage 11 as it runs: per pixel log((R + 8) / (B + 8)), pixels darker than 25 left out, the mean of the logs. "
         "SUMS at offset o = the band's R and B averaged first (dark pixels read), then log((mean R + o) / (mean B + o)). "
         "A side = body band minus stripe band, signed for the barrel's color; the reading is the smaller of the two sides. "
         "Brightness = the mean of the pixels' brightest channel over a band; a barrel's or a candidate's brightness is its darkest band's.", ""]

    # ------------------------------------------------ 1. the arithmetic on real stripes
    L += ["## 1. Does the + 8 squeeze dark stripes? The same point read at every offset", "",
          "Plain barrels (no occluded, truncated, held, no-stripe flag) whose stripe zone can be searched, read at one point "
          "(the best point of the sums reading at offset 8), by the brightness of their darkest band. Medians.", "",
          "| darkest band | barrels | today | sums o 8 | o 4 | o 2 | o 1 | o 0 | o 8 as a share of o 0 | spread of a side, o 8 | spread, o 0 | o 0 reading in spreads |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    rows = defaultdict(list)
    for fr in frames:
        for b in fr["barrels"]:
            if "common" not in b or any(f in b["flags"] for f in PLAIN_BAD) or not b["searchable"]:
                continue
            rows[bin_of(min(b["sums"]["8"]["Vm"]))].append((fr, b))
    for _, _, name in BINS:
        R = rows.get(name, [])
        if not R:
            continue
        m = {o: [min(b["common"][o]["A"], b["common"][o]["B"]) for _, b in R] for o in OFFS}
        share = [min(b["common"]["8"]["A"], b["common"]["8"]["B"]) / max(1e-6, min(b["common"]["0"]["A"], b["common"]["0"]["B"])) for _, b in R
                 if min(b["common"]["0"]["A"], b["common"]["0"]["B"]) > 0.2]
        s8 = [max(b["common"]["8"]["sA"], b["common"]["8"]["sB"]) for _, b in R]
        s0 = [max(b["common"]["0"]["sA"], b["common"]["0"]["sB"]) for _, b in R]
        z0 = [min(b["common"]["0"]["A"] / max(b["common"]["0"]["sA"], 1e-6), b["common"]["0"]["B"] / max(b["common"]["0"]["sB"], 1e-6)) for _, b in R]
        L.append(f"| {name} | {len(R)} | {med([b['today']['strength'] if b['today']['share_ok'] else 0.0 for _, b in R])} | " + " | ".join(med(m[o]) for o in OFFS)
                 + f" | {med(share)} | {med(s8, 3)} | {med(s0, 3)} | {med(z0, 1)} |")
    L += ["", "The same, by place group (plain barrels):", "",
          "| group | barrels | darkest band, median | today | sums o 8 | o 2 | o 0 | today reads nothing (under half the window readable) |", "|---|---|---|---|---|---|---|---|"]
    byg = defaultdict(list)
    for fr in frames:
        for b in fr["barrels"]:
            if "common" in b and not any(f in b["flags"] for f in PLAIN_BAD) and b["searchable"]:
                byg[group_of(fr) + (" at brightness 3" if fr["condition"] == "lampmid3_ottoman" else "")].append(b)
    for gname in sorted(byg):
        R = byg[gname]
        L.append(f"| {gname} | {len(R)} | {med([min(b['sums']['8']['Vm']) for b in R], 0)} | {med([b['today']['strength'] if b['today']['share_ok'] else 0.0 for b in R])} | "
                 + " | ".join(med([min(b["common"][o]["A"], b["common"][o]["B"]) for b in R]) for o in ("8", "2", "0"))
                 + f" | {sum(1 for b in R if b['today']['readable'] < 0.5)} |")
    L.append("")

    # ------------------------------------------------ 2. the barrels each version misses
    L += ["## 2. The barrels each version misses: what each reading says at the stripe", "",
          "A missed barrel = not a strict hit in the version's stored clean boxes. \"Passes\" = at the best point of its stripe zone the width share is at least 0.5 "
          f"and the smaller side is at least {FLOOR}; for the sums also each side at least 5 times its own spread. (No check, no paint, no box yet: section 3.)", "",
          "| version | group | missed (per frame) | today passes | today: under half the window readable | sums o 8 passes | o 4 | o 2 | o 1 | o 0 |", "|---|---|---|---|---|---|---|---|---|---|"]

    def spass(b, o, fl=FLOOR, k=5.0):
        s = b["sums"].get(o)
        return bool(s and s["share_ok"] and min(s["A"], s["B"]) >= fl and s["A"] >= k * s["sA"] and s["B"] >= k * s["sB"])
    for v in VERSIONS:
        for gname in GROUPS + ("all",):
            R = [b for fr in frames for b in fr["barrels"] if b["states"][v] != "found" and (gname == "all" or group_of(fr) == gname)]
            L.append(f"| {v} | {gname} | {len(R)} | {sum(1 for b in R if 'today' in b and b['today']['share_ok'] and b['today']['strength'] >= FLOOR)} | "
                     f"{sum(1 for b in R if 'today' in b and b['today']['readable'] < 0.5)} | " + " | ".join(str(sum(1 for b in R if spass(b, o))) for o in OFFS) + " |")
    L.append("")

    # ------------------------------------------------ 3. candidates: missed barrels against places that are not barrels
    L += ["## 3. New candidates under each offset and floor: missed barrels against places that are not barrels", "",
          "A candidate = the strongest point of its neighbourhood (stage 11's own search) where the width share is at least 0.5, both sides have the color's sign, "
          "the smaller side is at least the floor, each side is at least k times its own spread, stage 11's two extent checks pass, and the orange part reads "
          "at least 0.8 at the candidate's own offset. NEW = no stage 11 candidate's predicted box holds it and the version has no box there. "
          "Each cell: **missed barrels that get a candidate** / candidates on clean empty frames / on cluttered empty frames / off a barrel (or on a barrel of "
          "the other color, or a second one on a found barrel) in frames with barrels. Floor 1.15 is stage 11's own.", ""]
    grids = {}
    for v in VERSIONS:
        for k in (5.0, 3.0):
            g = grids[(v, k)] = grid(frames, v, k)
            L += [f"### {v}, each side at least {k:g} spreads", "", "| offset | " + " | ".join(f"floor {fl:g}" for fl in FLOORS) + " |", "|---|" + "---|" * len(FLOORS)]
            for o in OFFS:
                L.append(f"| {o} | " + " | ".join(f"**{len(g[(o, fl)]['gain'])}** / {len(g[(o, fl)]['clean'])} / {len(g[(o, fl)]['clutter'])} / {len(g[(o, fl)]['off'])}" for fl in FLOORS) + " |")
            L.append("")
    L += ["### The same at floor 1.15 and 5 spreads, by place group (missed barrels with a candidate; candidates not on a missed barrel)", "",
          "| version | offset | " + " | ".join(GROUPS) + " |", "|---|---|" + "---|" * len(GROUPS)]
    stem_group = {fr["stem"]: group_of(fr) for fr in frames}
    for v in VERSIONS:
        g = grids[(v, 5.0)]
        for o in OFFS:
            cell = g[(o, FLOOR)]
            gg = Counter(stem_group[s] for s, _ in cell["gain"])
            bad = Counter(stem_group[s] for s, _ in cell["clean"] + cell["clutter"] + cell["off"])
            L.append(f"| {v} | {o} | " + " | ".join(f"**{gg.get(x, 0)}**; {bad.get(x, 0)}" for x in GROUPS) + " |")
    L.append("")
    L += ["### By the brightness of the candidate's darkest band (No-correction, floor 1.15, 5 spreads)", "",
          "| offset | " + " | ".join(name for _, _, name in BINS) + " |", "|---|" + "---|" * len(BINS)]
    g = grids[("No-correction", 5.0)]
    fmap = {fr["stem"]: fr for fr in frames}
    for o in OFFS:
        cell = g[(o, FLOOR)]
        gain_bins = Counter()
        for s, gi in cell["gain"]:
            cs = [c for c in fmap[s]["cands"][f"{o}|5"] if c["kind"] == "on" and c["gt"] == gi and new_for(c, "No-correction") and passes(c, FLOOR, 5.0)]
            gain_bins[bin_of(min(cs[0]["Vm"]))] += 1
        bad_bins = Counter(bin_of(min(c["Vm"])) for _, c in cell["clean"] + cell["clutter"] + cell["off"])
        L.append(f"| {o} | " + " | ".join(f"**{gain_bins.get(n, 0)}**; {bad_bins.get(n, 0)}" for _, _, n in BINS) + " |")
    L.append("")
    L += ["### The orange check read stage 11's way (per pixel, offset 8) in place of at the candidate's offset (No-correction, 5 spreads)", "",
          "| offset | " + " | ".join(f"floor {fl:g}" for fl in FLOORS) + " |", "|---|" + "---|" * len(FLOORS)]
    g8 = grid(frames, "No-correction", 5.0, orange="8")
    for o in OFFS:
        L.append(f"| {o} | " + " | ".join(f"**{len(g8[(o, fl)]['gain'])}** / {len(g8[(o, fl)]['clean'])} / {len(g8[(o, fl)]['clutter'])} / {len(g8[(o, fl)]['off'])}" for fl in FLOORS) + " |")
    L.append("")

    # ------------------------------------------------ 3b. where the new reading is used: dark windows, and no black band beside bright ones
    r_all = found_ratio(frames)
    places = sorted({fr["place"] for fr in frames})
    L += ["### Where the new reading is used: a dark window, and no band far darker than the others", "",
          f"Two more conditions, read off the tables above. DARK: the candidate's darkest band is under {V_MIN} (stage 11's own brightness floor: the windows stage 11 "
          "mostly cannot read; elsewhere stage 11's own reading stands). RATIO: the brightest band is at most r times the darkest, brightness = the mean of the band's "
          f"R and B means; r = the largest such ratio among the plain barrels Current finds = **{r_all:.2f}** "
          f"(without each place in turn: {', '.join(f'{p} {found_ratio(frames, p):.2f}' for p in places)}). "
          "Cells as above, at floor 1.15 and 5 spreads: **missed barrels** / clean empty / cluttered empty / off a barrel.", "",
          "| version | offset | no condition | DARK | DARK and RATIO | RATIO alone |", "|---|---|---|---|---|---|"]

    def cell_for(v, o, cond):
        gain, bad = set(), Counter()
        for fr in frames:
            for c in fr["cands"][f"{o}|5"]:
                if not new_for(c, v) or not passes(c, FLOOR, 5.0) or not cond(c):
                    continue
                if c["kind"] == "on" and fr["barrels"][c["gt"]]["states"][v] != "found":
                    gain.add((fr["stem"], c["gt"]))
                elif c["kind"] != "on" and fr["negative"]:
                    bad["clean" if fr["clean"] else "clutter"] += 1
                else:
                    bad["off"] += 1
        return gain, bad
    conds = (lambda c: True, lambda c: min(c["Vm"]) < V_MIN, lambda c: min(c["Vm"]) < V_MIN and band_ratio(c) <= r_all, lambda c: band_ratio(c) <= r_all)
    for v in VERSIONS:
        for o in OFFS:
            cells = []
            for cond in conds:
                gain, bad = cell_for(v, o, cond)
                cells.append(f"**{len(gain)}** / {bad['clean']} / {bad['clutter']} / {bad['off']}")
            L.append(f"| {v} | {o} | " + " | ".join(cells) + " |")
    L += ["", "The missed barrels with a candidate under DARK and RATIO, offset 2 (the frames a gain would rest on):", "",
          "| version | frame | barrel | band ratio | sides (above / below) | in spreads | darkest band |", "|---|---|---|---|---|---|---|"]
    for v in VERSIONS:
        gain, _ = cell_for(v, "2", conds[2])
        for s, gi in sorted(gain):
            fr = next(f for f in frames if f["stem"] == s)
            c = [c for c in fr["cands"]["2|5"] if c["kind"] == "on" and c["gt"] == gi and new_for(c, v) and passes(c, FLOOR, 5.0) and conds[2](c)][0]
            L.append(f"| {v} | {s.replace('4A8B_', '')} | #{gi} {c['color']} | {band_ratio(c):.2f} | {c['A']:.2f} / {c['B']:.2f} | {c['A'] / c['sA']:.1f} / {c['B'] / c['sB']:.1f} | {min(c['Vm']):.0f} |")
    L += ["", "The band ratio of every DARK candidate at offset 2 (floor 1.15, 5 spreads, new for No-correction): on a missed barrel "
          + ", ".join(f"{x:.2f}" for x in sorted(band_ratio(c) for fr in frames for c in fr["cands"]["2|5"] if new_for(c, "No-correction") and passes(c, FLOOR, 5.0)
                                                and min(c["Vm"]) < V_MIN and c["kind"] == "on" and fr["barrels"][c["gt"]]["states"]["No-correction"] != "found"))
          + "; not on a barrel "
          + ", ".join(f"{x:.2f}" for x in sorted(band_ratio(c) for fr in frames for c in fr["cands"]["2|5"] if new_for(c, "No-correction") and passes(c, FLOOR, 5.0)
                                                and min(c["Vm"]) < V_MIN and not (c["kind"] == "on" and fr["barrels"][c["gt"]]["states"]["No-correction"] != "found"))) + ".", ""]

    def vratio(x):
        return max(x["Vm"]) / max(min(x["Vm"]), 0.5)
    vfound = max(vratio(b["sums"]["8"]) for fr in frames for b in fr["barrels"]
                 if b["states"]["Current"] == "found" and not b["flags"] and "8" in b["sums"] and b["sums"]["8"]["share_ok"])
    dark_nc = [(fr, c) for fr in frames for c in fr["cands"]["2|5"] if new_for(c, "No-correction") and passes(c, FLOOR, 5.0) and min(c["Vm"]) < V_MIN]
    L += [f"The same list with brightness = the band's brightest channel (the measure NOT used; found plain barrels reach {vfound:.2f}): on a missed barrel "
          + ", ".join(f"{x:.2f}" for x in sorted(vratio(c) for fr, c in dark_nc if c["kind"] == "on" and fr["barrels"][c["gt"]]["states"]["No-correction"] != "found"))
          + "; not on a barrel "
          + ", ".join(f"{x:.2f}" for x in sorted(vratio(c) for fr, c in dark_nc if not (c["kind"] == "on" and fr["barrels"][c["gt"]]["states"]["No-correction"] != "found"))) + ".", "",
          "Noise scene class of the frames with a DARK candidate (offset 2): on a missed barrel "
          + str(dict(Counter(fr["kind"] for fr, c in dark_nc if c["kind"] == "on" and fr["barrels"][c["gt"]]["states"]["No-correction"] != "found")))
          + "; not on a barrel " + str(dict(Counter(fr["kind"] for fr, c in dark_nc if not (c["kind"] == "on" and fr["barrels"][c["gt"]]["states"]["No-correction"] != "found")))) + ".", ""]

    # ------------------------------------------------ 4. the places that are not barrels, by name
    L += ["## 4. The places that are not barrels (No-correction, 5 spreads, floor 1.15), by frame", "",
          "| offset | frame | kind of frame | color | stripe point (row, x) | sides (above / below) | spreads | darkest band | orange part |", "|---|---|---|---|---|---|---|---|---|"]
    for o in OFFS:
        cell = grids[("No-correction", 5.0)][(o, FLOOR)]
        for kind in ("clean", "clutter", "off"):
            for s, c in sorted(cell[kind], key=lambda t: t[0]):
                what = {"clean": "clean empty", "clutter": "cluttered empty", "off": "has barrels"}[kind] + ("" if c["kind"] == "off" or kind != "off" else f" ({c['kind']} a barrel)")
                L.append(f"| {o} | {s.replace('4A8B_', '')} | {what} | {c['color']} | {c['row']}, {c['x']} | {c['A']:.2f} / {c['B']:.2f} | {c['sA']:.2f} / {c['sB']:.2f} | {min(c['Vm']):.0f} | {c['orange_o']} |")
    L.append("")
    L += ["## 5. The missed barrels that get a candidate (No-correction, 5 spreads, floor 1.15), by frame", "",
          "| offset | frame | barrel | flags | sides (above / below) | spreads | darkest band | today's reading there |", "|---|---|---|---|---|---|---|---|"]
    for o in OFFS:
        cell = grids[("No-correction", 5.0)][(o, FLOOR)]
        for s, gi in sorted(cell["gain"]):
            fr = fmap[s]
            b = fr["barrels"][gi]
            c = [c for c in fr["cands"][f"{o}|5"] if c["kind"] == "on" and c["gt"] == gi and new_for(c, "No-correction") and passes(c, FLOOR, 5.0)][0]
            t = b.get("today", {})
            L.append(f"| {o} | {s.replace('4A8B_', '')} | #{gi} {b['color']} | {' '.join(b['flags'])} | {c['A']:.2f} / {c['B']:.2f} | {c['sA']:.2f} / {c['sB']:.2f} | {min(c['Vm']):.0f} | "
                     f"{t.get('strength', '')} (share {t.get('share', '')}, readable {t.get('readable', '')}) |")
    L.append("")

    # ------------------------------------------------ 6. the noise formula
    p = OUT / "noise.json"
    if p.exists():
        nz = json.loads(p.read_text())
        L += ["## 6. The noise of a side: the formula against re-shot copies", "",
              f"{len(nz['frames'])} frames (every {nz['every']}th), {len(nz['seeds'])} copies each re-shot with the camera-matched noise. Per point (a labelled barrel's stripe, or a fixed grid "
              "point) and side: the spread seen over the copies divided by the spread the formula gives on the clean photo. 1 = the formula is right; over 1 = it says too little noise.", "",
              "| scene class | darkest band | points x sides | offset 8: median (10th to 90th pct) | offset 2 | offset 0 | spread of a side at offset 8, median | at offset 0 |", "|---|---|---|---|---|---|---|---|"]
        acc = defaultdict(lambda: defaultdict(list))
        sz = defaultdict(lambda: defaultdict(list))
        for fr in nz["frames"]:
            for pt in fr["points"]:
                key = (fr["kind"], bin_of(min(pt["Vm"])))
                for o in ("8", "2", "0"):
                    for m, s in zip(pt["o"][o]["model"], pt["o"][o]["seen"]):
                        if m > 0:
                            acc[key][o].append(s / m)
                            sz[key][o].append(m)
        for kind in ("bright", "dim"):
            for _, _, name in BINS:
                a = acc.get((kind, name))
                if not a:
                    continue

                def cell(o):
                    v = np.array(a[o])
                    return f"{np.median(v):.2f} ({np.percentile(v, 10):.2f} to {np.percentile(v, 90):.2f})"
                L.append(f"| {kind} | {name} | {len(a['8'])} | {cell('8')} | {cell('2')} | {cell('0')} | {np.median(sz[(kind, name)]['8']):.3f} | {np.median(sz[(kind, name)]['0']):.3f} |")
        L.append("")
    (OUT / "measure.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
