#!/usr/bin/env python3
"""L-f, the tables of steps 1 and 2 from ``measure.json`` (``measure.py collect``). MEASURING ONLY.

    python tables.py            # writes results/2026-12-12_lf_warm/parts.md, sides.md, parts.csv

``admitted`` (which asymmetric candidates count for a base version) is also what ``fit.py`` reads.
"""
from __future__ import annotations

import csv
import json
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_lf_warm"
BASES = ("today", "C1s", "N10S1")
PARTS = ("lid", "upper", "stripe", "lower")
WARM = ["lampwarm6_wood", "lampwarm3_wood", "lampwarm6_ottoman", "lampwarm6_glass", "lampwarm6_bathtile"]
MID = ["lampmid6_wood", "lampmid3_wood", "lampmid6_ottoman", "lampmid3_ottoman", "lampmid6_glass", "lampmid3_glass", "lampmid6_bathtile", "lampmid3_bathtile"]
COOL = ["lampcool6_wood", "lampcool3_wood", "lampcool6_ottoman", "lampcool6_glass", "lampcool6_bathtile"]
BAR = 1.15                      # stage 11's strength floor
FIT_ERR = 0.25                  # a label box the geometry fits worse than this share of its height: no part reading
RULES = (("fixed", "fixed colors"), ("dark", "left: too dark"), ("hue_only", "left: hue"), ("sat_only", "left: sat"), ("hue_sat", "left: hue + sat"),
         ("s11", "+ stage 11"), ("r1_final", "R1 final"), ("s12_new", "of it stage 12"), ("n_corr", "corrected, fixed"), ("n_sized", "+ wide patches"),
         ("n_final", "N10S1 final"), ("wide_px", "wide, every pixel"))


def load() -> dict:
    return json.loads((OUT / "measure.json").read_text())


def group_of(cond: str) -> str:
    return "warm lamp" if cond in WARM else "mid lamp" if cond in MID else "cool lamp" if cond in COOL else "window, overhead"


# ---------------------------------------------------------------- step 1: part by rule by set

def part_rows(barrels: list) -> list[dict]:
    """One row per (barrel color, part): pixel sums over the plain, well-fitted barrels."""
    out = []
    for color in ("orange", "blue"):
        bs = [b for b in barrels if b["color"] == color and b["plain"] and b["err"] <= FIT_ERR]
        for part in PARTS:
            ps = [b["parts"][part] for b in bs if b["parts"][part]["n"] > 0]
            n = sum(p["n"] for p in ps)
            row = {"color": color, "part": part, "paint": ps[0]["want"] if ps else "", "barrels": len(ps), "pixels": n}
            for k, _ in RULES:
                row[k] = (sum(p[k] for p in ps) / n) if n else None
            for k in ("hue_med", "sat_med", "val_med"):
                row[k] = st.median(p[k] for p in ps) if ps else None
            out.append(row)
    return out


def side_row(barrels: list, color: str) -> dict:
    bs = [b for b in barrels if b["color"] == color and b["plain"] and b["err"] <= FIT_ERR and not b["sides"].get("cut")]
    if not bs:
        return {"n": 0}
    up, low = [b["sides"]["up"] for b in bs], [b["sides"]["low"] for b in bs]
    return {"n": len(bs), "up": st.median(up), "low": st.median(low), "lower_weaker": sum(1 for u, l in zip(up, low) if l < u),
            "strength": st.median(b["sides"]["strength"] for b in bs), "under": sum(1 for b in bs if b["sides"]["s11_max"] < BAR)}


def pct(v) -> str:
    return "" if v is None else f"{100 * v:.0f}"


def part_table(rows: list[dict]) -> list[str]:
    L = ["| barrel | part (paint) | barrels | pixels | hue / sat / value | " + " | ".join(t for _, t in RULES) + " |", "|---|---|---|---|---|" + "---|" * len(RULES)]
    for r in rows:
        if not r["barrels"]:
            continue
        L.append(f"| {r['color']} | {r['part']} ({r['paint']}) | {r['barrels']} | {r['pixels']} | {r['hue_med']:.0f} / {r['sat_med']:.0f} / {r['val_med']:.0f} | "
                 + " | ".join(pct(r[k]) for k, _ in RULES) + " |")
    return L


def parts_md(D: dict) -> str:
    by_cond, by_group = defaultdict(list), defaultdict(list)
    for f in D["frames"]:
        for b in f["barrels"]:
            by_cond[f["condition"]].append(b)
            by_group[group_of(f["condition"])].append(b)
    n_all = sum(len(v) for v in by_cond.values())
    n_use = sum(1 for v in by_cond.values() for b in v if b["plain"] and b["err"] <= FIT_ERR)
    L = ["# L-f step 1: what each rule paints, per barrel part (train frames, brightness 1 out; measuring only)", "",
         f"Made by `experiments/2026-12-12_lf_warm/tables.py` from `measure.json`. {n_all} labelled barrels in scope; the part table reads the {n_use} that are "
         "plain (not hidden, not cut by the frame, not held, stripe visible) and whose label box the camera geometry fits (top and bottom within a quarter of the height).",
         "", "**How to read.** A part is the middle 60 % of the box's width over the part's rows (lid, body above the stripe, stripe, body below it; rows from "
         "the label box and the camera geometry). Every number is a share (%) of the part's pixels, pooled over the barrels of the set, painted in the part's OWN "
         "color (the body color; for the stripe the other color).", "",
         "- **fixed colors**: the color step of today (orange hue 3 to 13, S at least 140; blue hue 103 to 119, S at least 113; brightness at least 40).",
         "- **left: ...**: of the pixels the fixed colors do not paint, which gate refuses them (too dark = brightness under 40; hue; saturation; both). Shares of all the part's pixels.",
         "- **+ stage 11**: today's final mask (fixed colors plus the paint of the stripe by contrast).",
         "- **R1 final**: the mask of version R1 (today + frame-edge rule + stage 12; C1s is built on it); **of it stage 12**: the pixels stage 12 added.",
         "- **corrected, fixed**: the fixed colors on the corrected picture (N10S1's first step); **+ wide patches**: after N10S1's wider windows in barrel-sized "
         "patches (orange hue to 20, blue hue from 95, blue S from 60); **N10S1 final**: its final mask.",
         "- **wide, every pixel**: the same wider windows on the original picture with no patch rule (what the window itself holds).",
         "- hue / sat / value: the median over the barrels of each part's median (OpenCV units; hue 178 is written -2).", "",
         "## The lamps pooled", ""]
    for g in ("warm lamp", "mid lamp", "cool lamp", "window, overhead"):
        L += [f"### {g}", ""] + part_table(part_rows(by_group[g])) + [""]
    L += ["## Stage 11 at the stripe, each side on its own (plain barrels)", "",
          "The mean over stage 11's window of (body above - stripe) and of (body below - stripe), signed so that a barrel's own stripe is positive; "
          "stage 11's score is the smaller of the two and its floor is 1.15.", "",
          "| set | barrel | barrels | against above (median) | against below (median) | lower side the weaker | stage 11 strength (median) | under the floor |", "|---|---|---|---|---|---|---|---|"]
    for cond in WARM + MID + COOL + sorted(c for c in by_cond if group_of(c) == "window, overhead"):
        for color in ("orange", "blue"):
            r = side_row(by_cond[cond], color)
            if r["n"]:
                L.append(f"| {cond} | {color} | {r['n']} | {r['up']:.2f} | {r['low']:.2f} | {r['lower_weaker']} of {r['n']} | {r['strength']:.2f} | {r['under']} |")
    L += ["", "## Every lamp set on its own", ""]
    for title, conds in (("Warm lamp", WARM), ("Mid lamp", MID), ("Cool lamp", COOL)):
        for cond in conds:
            L += [f"### {title}: `{cond}`", ""] + part_table(part_rows(by_cond[cond])) + [""]
    return "\n".join(L)


def parts_csv(D: dict):
    by_cond = defaultdict(list)
    for f in D["frames"]:
        by_cond[f["condition"]] += f["barrels"]
    with open(OUT / "parts.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["set", "group", "barrel", "part", "paint", "barrels", "pixels", "hue_med", "sat_med", "val_med"] + [k for k, _ in RULES])
        for cond in sorted(by_cond):
            for r in part_rows(by_cond[cond]):
                if r["barrels"]:
                    w.writerow([cond, group_of(cond), r["color"], r["part"], r["paint"], r["barrels"], r["pixels"], r["hue_med"], r["sat_med"], r["val_med"]]
                               + [round(r[k], 4) for k, _ in RULES])


# ---------------------------------------------------------------- step 2: how asymmetric

def pattern(b: dict) -> str:
    """One barrel's two sides against stage 11's floor: 'cut' (not read), 'both' (both sides at the floor), 'lower weak'
    / 'upper weak' (one side at the floor, the other under it and above 0), 'one side only' (the other reads 0: the other
    sign, or unreadable), 'neither'."""
    s = b["sides"]
    if s.get("cut"):
        return "cut"
    u, l = s["up"], s["low"]
    if u >= BAR and l >= BAR:
        return "both"
    if max(u, l) >= BAR:
        if min(u, l) <= 0:
            return "one side only"
        return "lower weak" if l < u else "upper weak"
    return "neither"


PATTERNS = ("both", "lower weak", "upper weak", "one side only", "neither", "cut")


def admitted(frame: dict, key: str, base: str, guards: bool = True):
    """The asymmetric candidates of one frame at grid setting ``key`` that would go on to be painted for base version
    ``base``: not inside a stage 11 candidate's predicted box, not inside a box the base already has, and (``guards``)
    passing stage 11's own checks. Yields (kind, barrel index, row of measure.py)."""
    bi = BASES.index(base)
    for r in frame["cands"].get(key, []):
        if r[8] or r[9][bi] or (guards and r[7]):
            continue
        yield r[5], r[6], r


def name_of(stem: str, color: str, x: int, row: int, kind: str = "off") -> str:
    """What stands at an off-barrel candidate, NAMED BY LOOKING at the crop sheets of ``look.py`` (train frames)."""
    if kind == "wrong":
        return "a barrel, read in the other color (half hidden, or cut by the frame)"
    if "abpgray" in stem:
        return "pill blister pack"
    if "campus_light" in stem:
        return "small tube with an orange base and a blue-white label"
    if "glass" in stem and x >= 560:
        return "the red jar with the teal label"
    if "window_glass_occlx_16" in stem:
        return "dark tin with a yellow thing on it"
    if "bathtile" in stem and x >= 500:
        return "the red jar with the teal label"
    if "bathtile" in stem:
        return "the dark cabinet base above a barrel"
    if "_wood_" in stem and color == "orange" and row >= 180:
        return "the dark pouch lying on the warm wood desk (wood above and below it)"
    if "_wood_" in stem and color == "orange" and row <= 125:
        return "the far edge of the wood desk (dark gap, wood below)"
    if "_wood_" in stem and color == "blue" and x <= 200:
        return "the orange-brown box with the barcode label, above the striped pouch"
    if "_wood_" in stem:
        return "small bottle at the back of the wood desk"
    if "palewood" in stem:
        return "a red thing above an orange barrel"
    if "abpwhite" in stem:
        return "cardboard above two orange barrels"
    return "not named"


def frame_kind(f: dict) -> str:
    return ("clean empty" if f["clean"] else "cluttered empty") if f["negative"] else "barrel frame"


def tally(frames: list, key: str, base: str, guards: bool = True) -> dict:
    """gain: distinct missed barrels (state 'missed' under ``base``) with an admitted candidate of their own color;
    found: distinct barrels the base has already; off: admitted candidates on no barrel or of the wrong color, by frame kind."""
    out = {"gain": [], "found": [], "clean empty": [], "cluttered empty": [], "barrel frame": []}
    for f in frames:
        seen = set()
        for kind, bi, r in admitted(f, key, base, guards):
            if kind == "on":
                if bi in seen:
                    continue
                seen.add(bi)
                missed = f["barrels"][bi]["states"][base] == "missed"
                out["gain" if missed else "found"].append((f["stem"], bi))
            else:
                out[frame_kind(f)].append((f["stem"], r[0], r[2], r[1], kind))
    return out


def sides_md(D: dict) -> str:
    frames = D["frames"]
    L = ["# L-f step 2: how asymmetric are real barrels (train frames, brightness 1 out; measuring only)", "",
         "Made by `experiments/2026-12-12_lf_warm/tables.py` from `measure.json`. Per labelled barrel, stage 11's two differences at its stripe, each side on its own "
         "(the mean over stage 11's window of body above - stripe and of body below - stripe, signed for the barrel's color). The bar is stage 11's floor, 1.15.", "",
         "- **both**: both sides at the bar (stage 11's own case). **lower weak / upper weak**: one side at the bar, the other under it but above 0 (the asymmetric pattern).",
         "- **one side only**: one side at the bar, the other reads 0 (the other sign, or a band too dark or clipped to read). **neither**: no side at the bar. "
         "**cut**: the frame cuts one of the three bands, nothing is read (close-ups).", ""]
    for base in BASES:
        L += [f"## Barrels by pattern, found or missed by `{base}`", "", "| light | state | barrels | " + " | ".join(PATTERNS) + " |", "|---|---|---|" + "---|" * len(PATTERNS)]
        for g in ("warm lamp", "mid lamp", "cool lamp", "window, overhead", "all"):
            for state in ("found or box off", "missed"):
                bs = [b for f in frames for b in f["barrels"] if (g == "all" or group_of(f["condition"]) == g)
                      and ((b["states"][base] == "missed") == (state == "missed"))]
                c = Counter(pattern(b) for b in bs)
                L.append(f"| {g} | {state} | {len(bs)} | " + " | ".join(str(c[p]) for p in PATTERNS) + " |")
        L.append("")
    L += ["## The missed barrels with the asymmetric pattern (missed by at least one of the three)", "",
          "| frame | barrel | flags | against above | against below | stage 11 strength | missed by |", "|---|---|---|---|---|---|---|"]
    for f in frames:
        for b in f["barrels"]:
            miss = [v for v in BASES if b["states"][v] == "missed"]
            if miss and pattern(b) in ("lower weak", "upper weak"):
                s = b["sides"]
                L.append(f"| {f['stem'][5:]} | {b['color']} | {', '.join(b['flags']) or 'plain'} | {s['up']:.2f} | {s['low']:.2f} | {s['s11_max']:.2f} | {', '.join(miss)} |")
    L += ["", "## The promise and the risk, per setting of the asymmetric sandwich", "",
          "A candidate of the asymmetric sandwich: `contrast.find` on the score `1.15 x min(strong side / S, weak side / W)` (both sides of one sign), that is not "
          "stage 11's own point, not inside a stage 11 candidate's box and not inside a box the version already has. **Each cell: missed barrels that get such a "
          "candidate of their own color, for today / C1s / N10S1, then after the bar the candidates on NO barrel or of the wrong color (for today): on clean empty "
          "frames / on cluttered empty frames / on frames with barrels.** Rows: S (the strong side's bar). Columns: W (the weak side's).", ""]
    for guards, gt in ((True, "passing stage 11's two checks (reddish at all; the barrel ends where its row says)"), (False, "before stage 11's two checks")):
        for var, vt in (("any", "either side may be the weak one"), ("low", "the weak side must be the lower one")):
            L += [f"### {vt}; candidates {gt}", "", "| S \\ W | " + " | ".join(str(w) for w in D["grid"]["weak"]) + " |", "|---|" + "---|" * len(D["grid"]["weak"])]
            for s in D["grid"]["strong"]:
                cells = []
                for w in D["grid"]["weak"]:
                    key = f"{s}|{w}|{var}"
                    t = {v: tally(frames, key, v, guards) for v in BASES}
                    cells.append(" / ".join(str(len(t[v]["gain"])) for v in BASES) + " ▏ "
                                 + " / ".join(str(len(t["today"][k])) for k in ("clean empty", "cluttered empty", "barrel frame")))
                L.append(f"| {s} | " + " | ".join(cells) + " |")
            L.append("")
    loose = f"{D['grid']['strong'][0]}|{D['grid']['weak'][0]}|any"
    L += [f"## Every place off a barrel at the loosest setting ({loose.replace('|', ', ')}), passing the two checks, for today", "",
          "What stands there was named by looking at the crops (`look.py`).", "",
          "| frame | kind | what | color | x, row | strength | upper - stripe | lower - stripe | the largest S and W that still admit it (either side) |", "|---|---|---|---|---|---|---|---|---|"]
    for f in frames:
        for kind, bi, r in admitted(f, loose, "today"):
            if kind == "on":
                continue
            best = ""
            for s in D["grid"]["strong"]:
                for w in D["grid"]["weak"]:
                    if any(k != "on" and abs(q[2] - r[2]) <= 12 and abs(q[1] - r[1]) <= 8 and q[0] == r[0] for k, _, q in admitted(f, f"{s}|{w}|any", "today")):
                        best = f"S {s}, W {w}"
            L.append(f"| {f['stem'][5:]} | {frame_kind(f)} | {name_of(f['stem'], r[0], r[2], r[1], kind)} | {r[0]} | {r[2]}, {r[1]} | {r[3]:.2f} | "
                     f"{'' if r[10] is None else f'{r[10]:+.2f}'} | {'' if r[11] is None else f'{r[11]:+.2f}'} | {best} |")
    return "\n".join(L)


if __name__ == "__main__":
    D = load()
    (OUT / "parts.md").write_text(parts_md(D) + "\n")
    (OUT / "sides.md").write_text(sides_md(D) + "\n")
    parts_csv(D)
    print("wrote", OUT / "parts.md", OUT / "sides.md", OUT / "parts.csv")
