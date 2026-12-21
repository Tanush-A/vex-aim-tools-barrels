#!/usr/bin/env python3
"""M2: compare.md from the stage-1 runs of ``run_clean.sh`` (no detector runs here; label files are read).

Per version against its base on the clean train photos: found as the judge counts it (219 placements, brightness 1
averaged in) and over the 231 in-scope frames (brightness 1 out; ``counting.tally``, as the gallery's summary does),
barrels gained and lost, boxes off a barrel, boxes on clean and on cluttered empty frames, the dark places apart, the
entry rule of the finalists' plan, the frames every change is on, the noise look on the empty frames, and whether each
base drew the boxes its own experiment stored.

    python compare.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-20_m2_dark_bands"

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

D = "dark-band-channel"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
RUNS = [  # (version, base, folder of the run against the base)
    (f"Current+{D}", "Current", "clean_vs_Current"),
    (f"No-correction+{D}", "No-correction", "clean_vs_No-correction"),
    (f"With-correction+{D}", "With-correction", "clean_vs_With-correction"),
    (f"No-correction+{D}-offset8", "No-correction", "clean_vs_No-correction"),
    (f"No-correction+{D}-no-ratio", "No-correction", "clean_vs_No-correction"),
]
STORED = {"Current": "results/versions/today/boxes.json", "No-correction": "results/2026-12-13_c2/clean_vs_today/C2/boxes.json",
          "With-correction": "results/2026-12-13_c2/clean_vs_today/N2/boxes.json"}
REFERENCE = {f"No-correction+{D}-offset8": "reference: the offset left at 8", f"No-correction+{D}-no-ratio": "reference: no band-ratio condition"}


def group_of(stem: str) -> str:
    c = ct.condition_of(stem)
    p = ct.place_of(stem)
    if p == "home_ottoman":
        return "ottoman"
    if p == "home_black":
        return "black table"
    if re.match(r"lamp[a-z]+3_", c):
        return "lamp 3"
    return "elsewhere"


def load_boxes(path: Path) -> dict:
    return {s: [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in v] for s, v in json.loads(path.read_text()).items()}


def sig(boxes: list) -> list:
    return sorted((int(b.color), tuple(int(v) for v in b.bbox)) for b in boxes)


def main() -> int:
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    truth = jg.load_truth(stems)
    scope = [s for s in stems if ct.condition_of(s) not in DIM1]
    boxes = {}
    for v, base, folder in RUNS:
        boxes[v] = load_boxes(OUT / folder / v / "boxes.json")
        if base not in boxes:
            boxes[base] = load_boxes(OUT / ("clean_vs_Current" if base == "Current" else folder) / base / "boxes.json")
    counts = {v: {s: ct.classify_frame(s, bx.get(s, []), truth.gts[s], truth.clean[s]) for s in stems} for v, bx in boxes.items()}

    def tally(v, sel):
        return ct.tally(counts[v], sel, truth.placements)
    L = ["# M2, the dark-band reading: the clean train photos", "",
         "Made by `experiments/2026-12-20_m2_dark_bands/compare.py` from the runs of `run_clean.sh`. Train frames only. "
         "\"Judge\" = `check.py`'s count over all 261 train frames (219 placements, brightness 1 averaged in). \"In scope\" = the 231 frames "
         "without brightness 1, each placement once (`counting.tally`). A box off a barrel = on no barrel, a second box, or the wrong color; weighted per arrangement.", "",
         "## The one table", "",
         "| version | found, judge (base -> version) | found, in scope | gained / lost (in scope, barrels per frame) | boxes off a barrel, in scope | clean-empty boxes | cluttered-empty boxes | ottoman | black table | lamp 3 elsewhere | entry rule |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    changes = {}
    for v, base, folder in RUNS:
        j = json.loads((OUT / folder / v / f"judge_vs_{'today' if base == 'Current' else base}.json").read_text())["clean"]
        tb, tv = tally(base, scope), tally(v, scope)
        gained = [(s, i) for s in scope for i, (a, b) in enumerate(zip(counts[base][s].gt, counts[v][s].gt)) if a != ct.FOUND and b == ct.FOUND]
        lost = [(s, i) for s in scope for i, (a, b) in enumerate(zip(counts[base][s].gt, counts[v][s].gt)) if a == ct.FOUND and b != ct.FOUND]
        newbox = [(s, sorted(set(sig(boxes[v].get(s, []))) - set(sig(boxes[base].get(s, []))))) for s in scope]
        changes[v] = (gained, lost, [(s, b) for s, b in newbox if b], [s for s in scope if sig(boxes[v].get(s, [])) != sig(boxes[base].get(s, []))])
        cells = []
        for gname in ("ottoman", "black table", "lamp 3"):
            sel = [s for s in scope if group_of(s) == gname]
            a, b = tally(base, sel), tally(v, sel)
            cells.append(f"{a.found_w:.2f} -> {b.found_w:.2f} of {b.placements}")
        d_found, d_extra = tv.found_w - tb.found_w, tv.extra_w - tb.extra_w
        ok = d_found >= 0.5 - 1e-9 and len(gained) >= 3 * len(lost) and tv.clean_empty == 0 and d_extra <= 0.5 + 1e-9 and tv.cluttered_empty_w <= tb.cluttered_empty_w + 1e-9
        rule = REFERENCE.get(v) or ("ENTERS" if ok else "does not enter")
        L.append(f"| `{v}` | {j['base_found']:.2f} -> {j['found']:.2f} ({j['d_found']:+.2f}), {j['verdict']} | {tb.found_w:.2f} -> {tv.found_w:.2f} ({d_found:+.2f}) of {tv.placements} | "
                 f"{len(gained)} / {len(lost)} | {tb.extra_w:.2f} -> {tv.extra_w:.2f} ({d_extra:+.2f}) | {tb.clean_empty} -> {tv.clean_empty} | "
                 f"{tb.cluttered_empty_w:.2f} -> {tv.cluttered_empty_w:.2f} | " + " | ".join(cells) + f" | {rule} |")
    L += ["", "The entry rule (finalists' plan, 2026-12-20), in scope against the own base: found up by at least 0.5 placements; gained at least three times lost; "
          "no box on a clean empty frame; boxes off a barrel up by at most 0.5; boxes on cluttered empty frames not up.", ""]
    if (OUT / "clean_vs_Current" / f"No-correction+{D}" / "judge_vs_today.json").exists():
        L += ["Against Current (the judge's count): " + "; ".join(
            f"`{v}` {j['found']:.2f} ({j['d_found']:+.2f}, {j['verdict']}, {j['gained']} gained / {j['lost']} lost, boxes off a barrel {j['base_extra']} -> {j['extra']})"
            for v in (f"No-correction+{D}", f"With-correction+{D}")
            for j in [json.loads((OUT / "clean_vs_Current" / v / "judge_vs_today.json").read_text())["clean"]]) + ".", ""]

    L += ["## Every frame that changes", ""]
    for v, base, _ in RUNS:
        gained, lost, newbox, differ = changes[v]
        L += [f"### `{v}` against {base}: {len(differ)} of {len(scope)} in-scope frames draw other boxes", "",
              "| frame | barrels gained | barrels lost | states (base -> version) | boxes the version draws and the base does not |", "|---|---|---|---|---|"]
        for s in differ:
            g = [i for ss, i in gained if ss == s]
            lo = [i for ss, i in lost if ss == s]
            nb = dict(newbox).get(s, [])
            src = {(int(b.color), tuple(int(x) for x in b.bbox)): b.source for b in boxes[v].get(s, [])}
            st = lambda fc: f"{fc.n_gt(ct.FOUND)} found, {fc.n_gt(ct.OFF)} loose, {fc.n_gt(ct.MISSED)} missed, {fc.extra} off a barrel"  # noqa: E731
            L.append(f"| {s.replace('4A8B_', '')} | {len(g)} | {len(lo)} | {st(counts[base][s])} -> {st(counts[v][s])} | "
                     + "; ".join(f"{'orange' if c == 1 else 'blue'} {list(b)} ({src[(c, b)]})" for c, b in nb) + " |")
        L.append("")

    L += ["## The noise look: boxes on the empty train frames under the camera-matched noise (`seed_empty.py`, seeds 1 to 3)", "",
          "Raw boxes on the 30 in-scope empty frames plus the brightness-1 ones the script also reads (33 in all); \"clean\" = on a clean empty frame.", "",
          "| seed | " + " | ".join(n for n in ("Current", f"Current+{D}", "No-correction", f"No-correction+{D}", "With-correction", f"With-correction+{D}")) + " |",
          "|---|---|---|---|---|---|---|"]
    for seed in (1, 2, 3):
        p = OUT / f"seed_empty_cal_{seed}.txt"
        if not p.exists():
            L.append(f"| {seed} | not run | | | | | |")
            continue
        text = p.read_text()
        if "raw count:" not in text:
            L.append(f"| {seed} | not finished | | | | | |")
            continue
        tot = eval(text.strip().splitlines()[-1].split("raw count:")[1])        # the script's own dict of totals
        clean = {n: 0 for n in tot}
        for line in text.splitlines():
            m = re.match(r"\s+(\S+) \((clean|cluttered)\): (.*)$", line)
            if m and m.group(2) == "clean":
                for n, bx in eval(m.group(3)).items():
                    clean[n] += len(bx)
        L.append(f"| {seed} | " + " | ".join(f"{tot[n]} ({clean[n]} clean)" for n in ("Current", f"Current+{D}", "No-correction", f"No-correction+{D}", "With-correction", f"With-correction+{D}")) + " |")
    L += ["", "The frames and boxes behind each number: `seed_empty_cal_<seed>.txt`.", ""]

    L += ["## The switch off changes nothing", "", "| base | frames whose boxes in this run differ from the boxes its experiment stored |", "|---|---|"]
    for base, p in STORED.items():
        st = load_boxes(ROOT / p)
        if base in boxes:
            L.append(f"| {base} | {sum(1 for s in stems if sig(boxes[base].get(s, [])) != sig(st.get(s, [])))} of {len(stems)} (`{p}`) |")
    (OUT / "compare.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
