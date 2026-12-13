#!/usr/bin/env python3
"""L-d: the tables, from what ``run.py`` wrote (misses.json, states.json, check.json). No detector runs here.

    python tables.py

Writes results/2026-12-12_ld_census/census.md (every table) and cells.json (the frames behind each cell).

Counting (PREREG.md): a placement counts once. In a table row, a miss weighs 1 / (the frames of that row that show its
placement). "2.33 (7)" = 2.33 placements, 7 barrels counted per frame. In scope = every condition but brightness 1.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from barrels import conditions as cnd, counting as ct

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "2026-12-12_ld_census"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
PLACES = [("home_white", "home, white table"), ("campus_study", "campus study room"), ("abp_white", "ABP white table"),
          ("abp_gray", "ABP gray table"), ("uc_palewood", "pale wood (UC)"), ("home_glass", "glass table"), ("home_bathtile", "bathroom tile"),
          ("home_ottoman", "ottoman"), ("home_wooddesk", "wood desk"), ("home_black", "black table")]
LIGHTS = ["window", "overhead", "window + ceiling", "lamp 6", "lamp 3"]
CLS = ("A", "B", "C", "D")
WORDS = {"A": "A color", "B": "B never proposed", "C": "C proposed, dropped", "D": "D box not counted"}


def light_of(cond: str) -> str:
    tag = cond.split("_")[0]
    if tag.startswith("lamp") and tag[-1].isdigit():
        return f"lamp {tag[-1]}"
    kind = cnd.info(cond).light
    return "window + ceiling" if kind == "mixed" else kind


def fmt(w: float, n: int) -> str:
    return f"{w:.2f} ({n})" if n else "0"


class Census:
    def __init__(self):
        self.misses = json.loads((OUT / "misses.json").read_text())
        st = json.loads((OUT / "states.json").read_text())
        self.check = json.loads((OUT / "check.json").read_text())
        self.stems, self.states = st["stems"], st["states"]
        self.plc = {s: [tuple(k) for k in v] for s, v in st["placements"].items()}
        self.versions = list(self.states)
        self.cond = {s: ct.condition_of(s) for s in self.stems}
        self.place = {s: ct.place_of(s) for s in self.stems}
        self.scope = [s for s in self.stems if self.cond[s] not in DIM1]
        self.dim1 = [s for s in self.stems if self.cond[s] in DIM1]
        self.by = defaultdict(list)
        self.at = {}
        for m in self.misses:
            self.by[m["version"]].append(m)
            self.at[(m["version"], m["stem"], m["gi"])] = m

    def lights(self, stems) -> Counter:
        c: Counter = Counter()
        for s in stems:
            c.update(self.plc[s])
        return c

    def cells(self, v: str, stems, key="class") -> tuple[dict, int, float]:
        """({class: [weighted, raw, [misses]]}, placements, found) of one group of frames."""
        c, S = self.lights(stems), set(stems)
        out = {k: [0.0, 0, []] for k in CLS + ("not traced",)}
        for m in self.by[v]:
            if m["stem"] in S:
                k = m.get(key, m["class"]) if m["class"] != "not traced" else "not traced"
                out[k][0] += 1.0 / c[tuple(m["placement"])]
                out[k][1] += 1
                out[k][2].append(m)
        return out, len(c), len(c) - sum(x[0] for x in out.values())

    def table(self, v: str, groups: list, first: str, total=None, extra=None) -> list[str]:
        L = [f"| {first} | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]

        def line(label, stems, bold=False):
            c, n, found = self.cells(v, stems)
            lo, st = self.cells(v, stems, "class_loose")[0], self.cells(v, stems, "class_strict")[0]
            nf = sum(c[k][0] for k in c)
            cells = [label, str(n), f"{found:.2f}"] + [fmt(c[k][0], c[k][1]) for k in CLS] + [fmt(nf, sum(c[k][1] for k in c))] + \
                    [f"{lo['A'][0]:.2f} / {lo['B'][0]:.2f}", f"{st['A'][0]:.2f} / {st['B'][0]:.2f}"]
            if c["not traced"][1]:
                cells[0] += f" (not traced: {c['not traced'][1]})"
            return "| " + " | ".join(f"**{x}**" if bold else x for x in cells) + " |"
        for label, stems in groups:
            if stems:
                L.append(line(label, stems))
        if total:
            L.append(line(*total, bold=True))
        for label, stems in extra or []:
            if stems:
                L.append(line(label, stems))
        return L

    def reasons(self, v: str, cls: str, what, head: str, top: int = 14) -> list[str]:
        c = self.lights(self.scope)
        S = set(self.scope)
        agg: dict = defaultdict(lambda: [0.0, 0, Counter()])
        for m in self.by[v]:
            if m["stem"] in S and m["class"] == cls:
                a = agg[what(m)]
                a[0] += 1.0 / c[tuple(m["placement"])]
                a[1] += 1
                a[2][m["place"]] += 1
        if not agg:
            return ["None.", ""]
        names = dict(PLACES)
        L = [f"| {head} | placements | per frame | where (per frame) |", "|---|---:|---:|---|"]
        rows = sorted(agg.items(), key=lambda kv: (-kv[1][0], kv[0]))
        for k, (w, n, pl) in rows[:top]:
            L.append(f"| {k} | {w:.2f} | {n} | {', '.join(f'{names.get(p, p)} {q}' for p, q in pl.most_common())} |")
        if len(rows) > top:
            L.append(f"| ({len(rows) - top} more) | {sum(r[1][0] for r in rows[top:]):.2f} | {sum(r[1][1] for r in rows[top:])} | |")
        return L + [""]

    def klass(self, v: str, s: str, gi: int) -> str:
        return "found" if self.states[v][s][gi] == "F" else self.at[(v, s, gi)]["class"]

    def moves(self, a: str, b: str) -> list[str]:
        c = self.lights(self.scope)
        keys = ("found",) + CLS
        M = {i: {j: [0.0, 0] for j in keys} for i in keys}
        for s in self.scope:
            for gi, k in enumerate(self.plc[s]):
                i, j = self.klass(a, s, gi), self.klass(b, s, gi)
                if i in M and j in M[i]:
                    M[i][j][0] += 1.0 / c[k]
                    M[i][j][1] += 1
        L = [f"| in {a} \\ in {b} | found | A | B | C | D | all |", "|---|---:|---:|---:|---:|---:|---:|"]
        for i in keys:
            L.append(f"| {i if i == 'found' else WORDS[i]} | " + " | ".join(fmt(*M[i][j]) for j in keys) + f" | {fmt(sum(M[i][j][0] for j in keys), sum(M[i][j][1] for j in keys))} |")
        L.append("| **all** | " + " | ".join(f"**{fmt(sum(M[i][j][0] for i in keys), sum(M[i][j][1] for i in keys))}**" for j in keys) + " | |")
        return L + [""]


def c1_note() -> str:
    a, b = ROOT / "results" / "versions" / "C1" / "boxes.json", ROOT / "results" / "versions" / "C1s" / "boxes.json"
    if not (a.exists() and b.exists()):
        return "C1: no stored boxes to compare with C1s."
    A, B = json.loads(a.read_text()), json.loads(b.read_text())
    same = sum(1 for s in A if s in B and sorted(map(str, A[s])) == sorted(map(str, B[s])))
    return (f"C1 was not run again: on one clean photo C1s is C1 (the still camera needs more than one frame). The stored clean boxes of the two "
            f"(`results/versions/C1/boxes.json`, `C1s/boxes.json`, from `check.py`) are the same on {same} of {len(A)} frames, so C1's tables are C1s's.")


def main() -> int:
    C = Census()
    names = dict(PLACES)
    md = ["# L-d census: for every miss, was the barrel painted? (2026-12-12)", "",
          "Made by `experiments/2026-12-12_ld_census/tables.py` from `misses.json`. Plan and definitions: `PREREG.md` (committed before the first run).",
          "Train frames only, the clean photo, the clean judge's boxes. **In scope:** every condition but brightness 1.", "",
          "- **A, a color problem:** no step painted it (under a quarter of its body, or of its stripe, in every mask a pass of stages 1 to 10 read).",
          "- **B, logic, never proposed:** painted, and no pass made a box of its color on it.",
          "- **C, logic, proposed then dropped:** a pass made a box of its color on it, and a rule removed it.",
          "- **D, a box is there but does not count:** its own box is loose, or a box of the other color or a neighbour's sits on it.", "",
          "A cell reads `placements (barrels per frame)`: each physical barrel once, weighted by the share of the row's frames in which it has that class.",
          "The last two columns recount A and B with the loose (0.10) and the strict (0.50) threshold; C and D do not move.", "",
          "## Checks", "", "| version | found, this run | stored | frames | traced boxes differ on | misses (per frame) | classes add up to 219 minus found |", "|---|---:|---:|---:|---:|---:|---|"]
    for v in C.versions:
        ck = C.check[v]
        c, n, found = C.cells(v, C.stems)
        tot = sum(x[0] for x in c.values())
        md.append(f"| {v} | {ck['found']} | {ck['expected']} | {ck['frames']} | {len(ck['trace_differs'])} | {ck['misses']} | {tot:.2f} = {n} - {found:.2f} |")
    md += ["", c1_note(), ""]
    cells: dict = {}
    for v in C.versions:
        if v == "C1" and "C1s" in C.versions and all(C.states["C1"][s] == C.states["C1s"][s] for s in C.stems):
            md += ["## C1", "", "The same states on every frame as C1s: see C1s.", ""]
            continue
        c, n, found = C.cells(v, C.scope)
        a, b, cc, d = (c[k][0] for k in CLS)
        md += [f"## {v}", "",
               f"In scope: {n} placements, {found:.2f} found, {n - found:.2f} not found. **Color (A) {a:.2f}. Logic (B + C) {b + cc:.2f}: never proposed {b:.2f}, "
               f"dropped {cc:.2f}. A box that does not count (D) {d:.2f}.**", "",
               "### By place", ""]
        md += C.table(v, [(names[p], [s for s in C.scope if C.place[s] == p]) for p, _ in PLACES], "place", ("all, in scope", C.scope),
                      [("wood desk at brightness 1 (out of scope)", C.dim1), ("every train frame (the judge's 219)", C.stems)])
        md += ["", "### By light", "", "A placement shot under several lights counts once in each light's row, so the rows do not add up to the total.", ""]
        md += C.table(v, [(l, [s for s in C.scope if light_of(C.cond[s]) == l]) for l in LIGHTS], "light", ("all, in scope", C.scope),
                      [("lamp 1 (out of scope)", C.dim1)])
        md += ["", "The glass table's lamp sets (a lamp with some window light) are in the lamp rows.", "",
               "### Inside B: the stage that refused (the reason log of the pass that saw the barrel painted best)", ""]
        md += C.reasons(v, "B", lambda m: m["reason"], "stage/why")
        md += ["B by the step that first painted the barrel:", ""]
        md += C.reasons(v, "B", lambda m: str(m["first_painted_by"]), "first painted by")
        md += ["### Inside C: the rule that dropped the box", ""]
        md += C.reasons(v, "C", lambda m: f"{m['reason']} (box made on the mask of: {m['dropped_in']}; it {m['kind']})", "rule")
        md += ["### Inside D: the box that does not count", ""]
        md += C.reasons(v, "D", lambda m: m["kind"] + (": " + " and ".join(m["loose_box"]["fails"]) + f", drawn by {m['loose_box']['source']}" if m.get("loose_box") else
                                                       f", drawn by {m['other_box'][0]['source']}" if m.get("other_box") else ""), "kind")
        md += ["### Inside A: which color is missing, and what stage 11 said there", ""]
        md += C.reasons(v, "A", lambda m: m["kind"], "missing")
        md += C.reasons(v, "A", lambda m: m["reason"], "stage 11 at the barrel")
        md += ["### A miss with two causes (per frame, in scope)", ""]
        S = set(C.scope)
        sec = Counter((m["class"], ", ".join(m["second"]) or "-") for m in C.by[v] if m["stem"] in S and m["class"] in CLS)
        md += ["| class | second answer | per frame |", "|---|---|---:|"] + [f"| {k[0]} | {k[1]} | {n_} |" for k, n_ in sorted(sec.items())] + [""]
        md += ["### By kind of scene (per frame, in scope)", ""]
        sc = defaultdict(Counter)
        for m in C.by[v]:
            if m["stem"] in S and m["class"] in CLS:
                sc[m["scene"]][m["class"]] += 1
        md += ["| scene | A | B | C | D |", "|---|---:|---:|---:|---:|"] + [f"| {k} | " + " | ".join(str(x[q]) for q in CLS) + " |" for k, x in sorted(sc.items(), key=lambda kv: -sum(kv[1].values()))] + [""]
        cells[v] = {"by_place": {}, "by_light": {}, "brightness_1": {}}
        for p, _ in PLACES:
            cc_ = C.cells(v, [s for s in C.scope if C.place[s] == p])[0]
            cells[v]["by_place"][p] = {k: [[m["stem"], m["gi"], m.get("kind", ""), m.get("reason", "")] for m in cc_[k][2]] for k in cc_ if cc_[k][1]}
        for l in LIGHTS:
            cc_ = C.cells(v, [s for s in C.scope if light_of(C.cond[s]) == l])[0]
            cells[v]["by_light"][l] = {k: [[m["stem"], m["gi"], m.get("kind", ""), m.get("reason", "")] for m in cc_[k][2]] for k in cc_ if cc_[k][1]}
        cc_ = C.cells(v, C.dim1)[0]
        cells[v]["brightness_1"] = {k: [[m["stem"], m["gi"], m.get("kind", ""), m.get("reason", "")] for m in cc_[k][2]] for k in cc_ if cc_[k][1]}
    order = [v for v in ("today", "C1s", "N10S1") if v in C.versions]
    if len(order) > 1:
        md += ["## How the classes move (in scope)", "", "Rows: the barrel's class in the first version. Columns: its class in the second.", ""]
        for a, b in list(zip(order, order[1:])) + ([(order[0], order[-1])] if len(order) > 2 else []):
            md += [f"### {a} to {b}", ""] + C.moves(a, b)
            c = C.lights(C.scope)
            gained, lost = defaultdict(lambda: [0.0, 0]), defaultdict(lambda: [0.0, 0])
            for s in C.scope:
                for gi, k in enumerate(C.plc[s]):
                    i, j = C.klass(a, s, gi), C.klass(b, s, gi)
                    if i != "found" and j == "found":
                        gained[(names[C.place[s]], i)][0] += 1.0 / c[k]; gained[(names[C.place[s]], i)][1] += 1
                    if i == "found" and j != "found":
                        lost[(names[C.place[s]], j)][0] += 1.0 / c[k]; lost[(names[C.place[s]], j)][1] += 1
            md += [f"Fixed by {b} (a miss of {a}, found by {b}), by place and by its class in {a}: "
                   + ("; ".join(f"{p} {k} {fmt(*x)}" for (p, k), x in sorted(gained.items(), key=lambda kv: -kv[1][0])) or "none") + ".", "",
                   f"New misses of {b} (found by {a}), by place and by their class in {b}: "
                   + ("; ".join(f"{p} {k} {fmt(*x)}" for (p, k), x in sorted(lost.items(), key=lambda kv: -kv[1][0])) or "none") + ".", ""]
    (OUT / "census.md").write_text("\n".join(md) + "\n")
    (OUT / "cells.json").write_text(json.dumps(cells, indent=0))
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
