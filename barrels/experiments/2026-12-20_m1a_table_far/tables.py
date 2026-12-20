#!/usr/bin/env python3
"""M1a, step 1: the tables of the measuring step, from measure.json.gz (``measure.py``). Measuring only.

    python tables.py            # writes results/2026-12-20_m1a_table_far/measure.md
"""
from __future__ import annotations

import gzip
import json
import math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m1a_table_far"
WARM = ["lampwarm6_wood", "lampwarm3_wood", "lampwarm6_ottoman", "lampwarm6_glass", "lampwarm6_bathtile"]   # L-f's five warm-lamp sets
CATS = ("right", "wrong", "rim", "band", "mid", "far")
GRID = {"hs": (2, 4, 6, 8, 12), "ab": (0.04, 0.08, 0.12, 0.2, 0.3), "med_ab": (0.1, 0.2, 0.3, 0.4, 0.6), "med_abz": (2, 4, 6, 10, 15)}
FAMS = {"C": "the original picture (No-correction's color step)", "N": "the corrected picture (With-correction's color step)"}
WIN_WORDS = {"w60": "orange hue to 20, blue hue from 95, blue S from 60", "w35": "the same with the blue floor at 35",
             "xl": "orange hue to 24 and S from 120, blue hue 80 to 125 and S from 25"}


def load() -> dict:
    return json.load(gzip.open(OUT / "measure.json.gz"))


class H:
    """A pooled histogram of one distance measure."""

    def __init__(self, edges):
        self.e0, self.step, self.nb = edges
        self.h = [0] * self.nb
        self.n = 0

    def add(self, cell: dict, key: str, ok: bool = True):
        """``ok`` False: the reader gave no answer on this frame; its pixels count as near (the rule paints nothing)."""
        n = cell.get("n", 0)
        self.n += n
        if not ok:
            self.h[0] += n
            return
        for i, v in enumerate(cell.get(key, [])):
            self.h[i] += v

    def ge(self, t: float) -> int:
        """Pixels at distance >= t."""
        i = max(0, int(math.ceil((t - self.e0) / self.step - 1e-9)))
        return sum(self.h[i:])

    def share(self, t: float) -> float | None:
        return None if not self.n else self.ge(t) / self.n


def auc(pos: H, neg: H) -> float | None:
    """The chance that a pixel of ``pos`` is farther than a pixel of ``neg`` (ties count a half)."""
    if not pos.n or not neg.n:
        return None
    below = 0.0
    s = 0.0
    for p, q in zip(pos.h, neg.h):
        s += p * (below + 0.5 * q)
        below += q
    return s / (pos.n * neg.n)


def pct(x) -> str:
    return "-" if x is None else f"{100 * x:.0f} %"


def num(x) -> str:
    return "-" if x is None else (f"{x:,.0f}" if abs(x) >= 100 else f"{x:.1f}")


def pool(frames, fam, win, color, key, edges, cats=CATS, barrel_filter=None) -> dict[str, H]:
    """category -> pooled histogram; plus ``missed`` (right-colored added pixels on barrels the base does not find)."""
    out = {c: H(edges[key]) for c in cats}
    out["missed"] = H(edges[key])
    out["found"] = H(edges[key])
    for r in frames:
        F = r["fam"][fam]
        for c in cats:
            out[c].add(F["win"][win][color][c], key, F["ok"])
        for b in F["barrels"]:
            # the barrel's right-colored added pixels of this class: its body color, or the other color for its stripe;
            # the per-barrel histogram pools both, so it is asked for the barrel's own body color only
            if b["color"] != color:
                continue
            out["missed" if b["state"] != "found" else "found"].add(b["win"][win], key, F["ok"])
    return out


def by(frames, f):
    d = defaultdict(list)
    for r in frames:
        d[f(r)].append(r)
    return d


def main() -> int:
    d = load()
    frames, E = d["frames"], d["edges"]
    warm = [r for r in frames if r["cond"] in WARM]
    places = sorted({r["place"] for r in frames})
    L = ["# M1a step 1: is a barrel's color far from the table's own colors, and is everything else near? (measured; nothing judged)", "",
         f"Made by `experiments/2026-12-20_m1a_table_far/tables.py` from `measure.json.gz`. Train frames only, brightness 1 out: {len(frames)} frames, "
         f"{len(warm)} of them in the five warm-lamp sets ({', '.join(WARM)}).", "",
         "**How to read.** A wider window ADDS the pixels inside it that the fixed colors do not paint. Each added pixel is one of: **right** (inside a part of a labelled "
         "barrel and of that part's own color: wanted), **wrong** (inside a part, the other color), **rim** (inside a label box grown by a quarter, in no part: the "
         "barrel's edge and shadow), or off every barrel: **band** (the bottom 96 rows, where the table is read), **mid** (below the horizon, above the band: farther "
         "table and whatever stands on it), **far** (rows 50 to 75, above the horizon: walls, cabinets). **missed** = the right pixels on barrels the family's base "
         "version (No-correction / With-correction, stored clean boxes) does not find; it counts a barrel's body-colored pixels and its stripe's together.", "",
         "The distance of a pixel to the table's colors (`src/barrels/tablefar.py`): `hs` = to the nearest cell of the table's hue-saturation map, in hue steps (4 "
         "saturation steps = 1 hue step); `ab` = the same in (log R/G, log B/G); `med_ab` = to the table's median color; `med_abz` = that over the table's own spread. "
         "On a frame where the reader gives no answer every pixel counts as near.", "",
         "Windows: " + "; ".join(f"`{k}` = {v}" for k, v in WIN_WORDS.items()) + ".", ""]

    # ------------------------------------------------ 0. the reader
    L += ["## 0. The table reader and the cloud, by place", "",
          "| place | frames | reader answers (C / N) | table hue / S / V, median (C) | table cells in the hs map, median (C / N) | share of the read pixels bright enough (C) |", "|---|---|---|---|---|---|"]
    med = lambda v: sorted(v)[len(v) // 2] if v else None
    for p, fs in sorted(by(frames, lambda r: r["place"]).items()):
        hsv = [r["fam"]["C"]["hsv"] for r in fs if r["fam"]["C"]["hsv"]]
        L.append(f"| {p} | {len(fs)} | {sum(r['fam']['C']['ok'] for r in fs)} / {sum(r['fam']['N']['ok'] for r in fs)} | "
                 f"{med([h[0] for h in hsv]):.0f} / {med([h[1] for h in hsv]):.0f} / {med([h[2] for h in hsv]):.0f} | "
                 f"{med([r['fam']['C']['cells_hs'] for r in fs])} / {med([r['fam']['N']['cells_hs'] for r in fs])} | "
                 f"{pct(med([r['fam']['C']['n_bright'] / max(1, round(r['fam']['C']['share'] * 61440)) for r in fs]))} |")
    L.append("")

    # ------------------------------------------------ 1. what the windows add
    for fam in FAMS:
        L += [f"## 1{fam}. What the wider windows add, pixels per frame: {FAMS[fam]}", ""]
        for title, fs in (("the five warm-lamp sets", warm), ("all in scope", frames)):
            L += [f"### {title} ({len(fs)} frames)", "", "| window | class | right | of it on missed barrels | wrong | rim | band | mid | far |", "|---|---|---|---|---|---|---|---|---|"]
            for win in ("w60", "w35", "xl"):
                for color in ("orange", "blue"):
                    P = pool(fs, fam, win, color, "hs", E)
                    L.append(f"| {win} | {color} | " + " | ".join(num(P[c].n / len(fs)) for c in ("right", "missed", "wrong", "rim", "band", "mid", "far")) + " |")
            L.append("")

    # ------------------------------------------------ 2. which distance separates
    L += ["## 2. Which distance tells wanted pixels from the rest", "",
          "The chance that a **right** pixel is farther from the table than a pixel of the other kind (0.5 = no better than a coin; 1 = always farther). "
          "Window `w35`, all in scope, pooled over frames.", "",
          "| family | class | distance | against band | against mid | against far | against mid + far |", "|---|---|---|---|---|---|---|"]
    for fam in FAMS:
        for color in ("orange", "blue"):
            for key in GRID:
                P = pool(frames, fam, "w35", color, key, E)
                both = H(E[key])
                both.h = [a + b for a, b in zip(P["mid"].h, P["far"].h)]
                both.n = P["mid"].n + P["far"].n
                f = lambda x: "-" if x is None else f"{x:.2f}"
                L.append(f"| {fam} | {color} | {key} | {f(auc(P['right'], P['band']))} | {f(auc(P['right'], P['mid']))} | {f(auc(P['right'], P['far']))} | {f(auc(P['right'], both))} |")
    L.append("")

    # ------------------------------------------------ 3. kept shares at thresholds
    for key in ("hs", "ab"):
        L += [f"## 3 ({key}). Share of the added pixels at distance at least T (`{key}`), window `w35`", ""]
        for fam in FAMS:
            for title, fs in (("warm-lamp sets", warm), ("all in scope", frames)):
                L += [f"### family {fam}, {title}", "", "| class | kind | pixels per frame | " + " | ".join(f"T = {t}" for t in GRID[key]) + " |", "|---|---|---|" + "---|" * len(GRID[key])]
                for color in ("orange", "blue"):
                    P = pool(fs, fam, "w35", color, key, E)
                    for c in ("right", "missed", "wrong", "rim", "band", "mid", "far"):
                        L.append(f"| {color} | {c} | {num(P[c].n / len(fs))} | " + " | ".join(pct(P[c].share(t)) for t in GRID[key]) + " |")
                L.append("")

    # ------------------------------------------------ 4. by place and by warm set, at one threshold per distance
    for key, t in (("hs", 4), ("ab", 0.08)):
        for win in ("w60", "w35"):
            L += [f"## 4 ({key} >= {t}, `{win}`). By place: what the rule keeps of the wanted pixels and what survives of everything else", "",
                  "Pixels per frame before the rule, and the share that is far from the table (kept). `everything else` = mid + far.", ""]
            for fam in FAMS:
                L += [f"### family {fam}", "", "| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |", "|---|---|---|---|---|---|---|---|---|"]
                groups = [(c, [r for r in frames if r["cond"] == c]) for c in WARM] + [("**warm sets**", warm)] + sorted(by(frames, lambda r: r["place"]).items()) + [("**all**", frames)]
                for name, fs in groups:
                    if not fs:
                        continue
                    for color in ("orange", "blue"):
                        P = pool(fs, fam, win, color, key, E)
                        other_n = P["mid"].n + P["far"].n
                        other_k = P["mid"].ge(t) + P["far"].ge(t)
                        cell = lambda h: f"{num(h.n / len(fs))}, {pct(h.share(t))}"
                        L.append(f"| {name} | {len(fs)} | {color} | {cell(P['right'])} | {cell(P['missed'])} | {cell(P['rim'])} | {cell(P['band'])} | "
                                 f"{num(other_n / len(fs))}, {pct(other_k / other_n if other_n else None)} | {num(other_k / len(fs))} |")
                L.append("")

    # ------------------------------------------------ 5. the barrels the bases miss
    L += ["## 5. The barrels the base versions miss (in scope), by set: is there paint to be had, and does the rule keep it?", "",
          "Per barrel the four parts pooled, each in its own color. `fixed` = painted by the fixed colors; `+ w60`, `+ w35`, `+ xl` = painted with the wider window, "
          "every pixel; `far` = with the wider window only on pixels at `hs` >= 4 from the table. Shares of the parts' pixels, pooled over the set's missed barrels.", ""]
    for fam, base in (("C", "No-correction"), ("N", "With-correction")):
        L += [f"### family {fam}: barrels {base} does not find", "", "| set | missed barrels | part pixels | fixed | + w60 | + w60 far | + w35 | + w35 far | + xl | + xl far |", "|---|---|---|---|---|---|---|---|---|---|"]
        tot = defaultdict(float)
        for cond, fs in sorted(by(frames, lambda r: r["cond"]).items()):
            acc = defaultdict(float)
            for r in fs:
                F = r["fam"][fam]
                for b in F["barrels"]:
                    if b["state"] == "found":
                        continue
                    acc["n"] += 1
                    acc["px"] += sum(p["n"] for p in b["parts"].values())
                    acc["fixed"] += sum(p["fixed"] for p in b["parts"].values())
                    for win in ("w60", "w35", "xl"):
                        acc[win] += b["win"][win]["n"]
                        h = H(E["hs"])
                        h.add(b["win"][win], "hs", F["ok"])
                        acc[win + "_far"] += h.ge(4)
            if not acc["n"]:
                continue
            for k, v in acc.items():
                tot[k] += v
            sh = lambda k: pct((acc["fixed"] + acc[k]) / acc["px"]) if acc["px"] else "-"
            L.append(f"| {cond}{' (warm)' if cond in WARM else ''} | {acc['n']:.0f} | {acc['px']:.0f} | {pct(acc['fixed'] / acc['px']) if acc['px'] else '-'} | "
                     + " | ".join(f"{sh(w)} | {sh(w + '_far')}" for w in ("w60", "w35", "xl")) + " |")
        sh = lambda k: pct((tot["fixed"] + tot[k]) / tot["px"]) if tot["px"] else "-"
        L.append(f"| **all** | {tot['n']:.0f} | {tot['px']:.0f} | {pct(tot['fixed'] / tot['px']) if tot['px'] else '-'} | " + " | ".join(f"{sh(w)} | {sh(w + '_far')}" for w in ("w60", "w35", "xl")) + " |")
        L.append("")
    (OUT / "measure.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
