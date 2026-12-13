#!/usr/bin/env python3
"""L-f: one page from the judged runs (PREREG.md, "Runs"). Reads the files ``check.py`` wrote; runs no detector.

    python compare.py           # writes results/2026-12-12_lf_warm/compare.md

Per version and noise model: found against its base, the leave-one-place-out composition (the wood desk from the
``_asymW`` fold), the warm-lamp sets, the seeds, the count gate, the flicker clause, the boxes off a barrel, the clean and
the cluttered empty frames, and every box the pass added on clean photos with what it is on. A run that is not there
yet is written "not run"; the clean-photo numbers need only the run against today and the base's stored run.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import tables as T  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402
from barrels.detect_types import Barrel  # noqa: E402

OUT = T.OUT
BASES = ("today", "C1s", "N10S1")
STORED = {"old": ROOT / "results" / "versions", "cal": ROOT / "results" / "2026-12-09_noise_calib" / "versions_cal"}
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
WOOD = "home_wooddesk"
CN = {1: "orange", 2: "blue"}


def jload(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def vs_dir(base: str, noise: str) -> Path:
    return OUT / (f"versions_{noise}" if base == "today" else f"vs_{base}_{noise}")


def fold_dir(base: str, noise: str) -> Path:
    return OUT / (f"lopo_{noise}" if base == "today" else f"vs_{base}_{noise}")


def seeds(j: dict | None) -> str:
    if j is None:
        return "not run"
    c = Counter(r["verdict"] for r in j["noise"])
    d = [r["d_found"] for r in j["noise"]]
    return f"{c.get('PASS', 0)} PASS, {c.get('NO CLEAR DIFFERENCE', 0)} no clear, {c.get('FAIL', 0)} FAIL ({min(d):+.2f} to {max(d):+.2f})"


def gate_of(p: Path) -> tuple[str, str]:
    """(count gate, flicker clause) from a summary_vs_today.md of check.py; "?" where the file does not say."""
    if not p.exists():
        return "not run", "not run"
    line = next((l for l in p.read_text().splitlines() if l.startswith("exit code")), "")
    count = "PASS" if "RESULT: PASS" in line else "FAIL" if "RESULT: FAIL" in line else "?"
    if "FLICKER:" not in line:
        return count, "? (stored before the flicker gate)"
    fl = line.split("FLICKER:")[-1].strip()
    short = "PASS" if fl.startswith("PASS") else "FAIL" if fl.startswith("FAIL") else fl
    inside = fl.split("(")[-1].rstrip(").") if short == "FAIL" and "(" in fl else ""
    return count, short + (f" ({inside})" if inside else "")


def scope_summary(j: dict | None) -> dict | None:
    """The in-scope flicker numbers of a stored flicker file. A file written before the flicker gate has fewer numbers:
    they are computed again from its stored records when those hold what ``flicker.summarize`` reads, else left out."""
    if j is None:
        return None
    s = (j.get("summary") or {}).get("in_scope") or {}
    if "steady" in s:
        return s
    try:
        from barrels import flicker as fk
        return fk.summarize(fk.gated(j["snapshot"]["frames"], fk.load_margins().not_gated))
    except Exception:
        return s or None


def boxes_of(p: Path) -> dict:
    j = jload(p)
    return {} if j is None else {s: [Barrel(color=c, bbox=tuple(b), source=src) for c, b, src in v] for s, v in j.items()}


def frame_counts(boxes: dict, truth, stems) -> dict:
    return {s: ct.classify_frame(s, boxes.get(s, []), truth.gts[s], truth.clean[s]) for s in stems}


def n_found(counts: dict) -> int:
    return sum(x.n_gt(ct.FOUND) for x in counts.values())


def changes(b0: dict, b1: dict, truth, stems) -> tuple[int, int]:
    """(barrels found by the version and not by the base, the other way round), per frame, strict rule."""
    g = lo = 0
    for s in stems:
        a = ct.classify_frame(s, b0.get(s, []), truth.gts[s], truth.clean[s]).gt
        b = ct.classify_frame(s, b1.get(s, []), truth.gts[s], truth.clean[s]).gt
        g += sum(1 for x, y in zip(a, b) if x != ct.FOUND and y == ct.FOUND)
        lo += sum(1 for x, y in zip(a, b) if x == ct.FOUND and y != ct.FOUND)
    return g, lo


def lopo(j_all: dict | None, j_fold: dict | None, row) -> float | None:
    """found of the composition: the all-places version everywhere but at the wood desk, the fold version there."""
    if j_all is None or j_fold is None:
        return None
    a = j_all["clean"] if row == "clean" else j_all["noise"][row]
    f = j_fold["clean"] if row == "clean" else j_fold["noise"][row]
    return a["found"] - a["places"][WOOD][1] + f["places"][WOOD][1]


def main():
    frames = jg.train_frames()
    stems = list(frames[cnd.ORDINARY])
    truth = jg.load_truth(stems)
    scope = [s for s in stems if ct.condition_of(s) not in DIM1]
    warm = [s for s in scope if ct.condition_of(s) in T.WARM]
    empties = {"clean": [s for s in scope if not truth.gts[s] and truth.clean[s]], "cluttered": [s for s in scope if not truth.gts[s] and not truth.clean[s]]}
    L = ["# L-f: the asymmetric sandwich, judged (one round; plan: `experiments/2026-12-12_lf_warm/PREREG.md`)", "",
         "Made by `experiments/2026-12-12_lf_warm/compare.py` from the files `check.py` wrote. `_asym` = upper side 1.15, lower side 0.95 (the all-places pick). "
         "Leave one place out = the same at nine places, the fold version `_asymW` (1.3, 0.8) at the wood desk. Found is in placements (of 219, the standard "
         "judge: every train frame); the margins are +5.70 / -4.75 found and +6.17 boxes off a barrel. \"Per frame\" numbers leave brightness 1 out.", "",
         "**Only the old-noise run against today was done** (PREREG.md, \"Amendment, 2026-12-13\": the rest was cancelled as compute triage). \"not run\" below = "
         "the camera-matched noise, the seeds against the own base, and the wood desk fold (so no leave-one-place-out composition). The clean comparison "
         "with a base is read from the base's stored run.", ""]
    L += ["## The one table", "",
          "| version | noise | found: base -> version | verdict against its base | leave one place out | gained / lost (barrels per frame) | warm-lamp sets, found per frame | "
          "seeds against today | seeds against its base | count gate | flicker clause: base -> version | boxes off a barrel: base -> version |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    detail = []
    for base in BASES:
        name = f"{base}_asym"
        b0 = boxes_of(STORED["old"] / base / "boxes.json")
        for noise in ("old", "cal"):
            d = OUT / f"versions_{noise}" / name
            jt = jload(d / "judge_vs_today.json")
            if jt is None:
                L.append(f"| `{name}` | {noise} | not run | | | | | | | | | |")
                continue
            jbase = jload(STORED[noise] / base / "judge_vs_today.json")
            jb = jt if base == "today" else jload(vs_dir(base, noise) / name / f"judge_vs_{base}.json")
            jf = jload(fold_dir(base, noise) / f"{base}_asymW" / f"judge_vs_{base}.json")
            c = jt["clean"]
            f0, e0 = (c["base_found"], c["base_extra"]) if base == "today" else (jbase["clean"]["found"], jbase["clean"]["extra"])
            b1 = boxes_of(d / "boxes.json")
            g, lo = changes(b0, b1, truth, scope)
            nb = sum(len(truth.gts[s]) for s in warm)
            wf = f"{n_found(frame_counts(b0, truth, warm))} -> {n_found(frame_counts(b1, truth, warm))} of {nb}"
            lp = lopo(jb, jf, "clean")
            count, fl = gate_of(d / "summary_vs_today.md")
            _, fl0 = ("", "PASS (it is the baseline)") if base == "today" else gate_of(STORED[noise] / base / "summary_vs_today.md")
            L.append(f"| `{name}` | {noise} | {f0} -> {c['found']} ({c['found'] - f0:+.2f}) | {jb['clean']['verdict'] if jb else 'not run'} | "
                     f"{'not run' if lp is None else f'{lp:.2f} ({lp - f0:+.2f})'} | {g} / {lo} | {wf} | {seeds(jt)} | {seeds(jb)} | {count} | {fl0} -> {fl} | {e0} -> {c['extra']} |")
            if noise == "old":
                detail.append((base, name, b0, b1, jt, jbase, jf))
    L.append("")
    # ---- the warm-lamp sets, each on its own (clean photos; per frame, not per placement)
    L += ["## The warm-lamp sets, each on its own (clean photos; barrels found per frame, strict rule): base -> `_asym`", "",
          "| set | barrels | " + " | ".join(f"`{d[0]}`" for d in detail) + " |", "|---|---|" + "---|" * len(detail)]
    for cond in T.WARM + ["all mid-lamp sets", "all cool-lamp sets", "window and overhead light"]:
        group = T.MID if cond.startswith("all mid") else T.COOL if cond.startswith("all cool") else [cond]
        ss = [s for s in scope if (ct.condition_of(s) in group if not cond.startswith("window") else T.group_of(ct.condition_of(s)) == "window, overhead")]
        cells = [f"{n_found(frame_counts(b0, truth, ss))} -> {n_found(frame_counts(b1, truth, ss))}" for _, _, b0, b1, *_ in detail]
        L.append(f"| {cond} | {sum(len(truth.gts[s]) for s in ss)} | " + " | ".join(cells) + " |")
    L.append("")
    # ---- empty frames, the added boxes
    L += ["## The empty frames (clean photos, brightness 1 out)", "",
          f"{len(empties['clean'])} clean empty frames, {len(empties['cluttered'])} cluttered empty frames.", "",
          "| version | boxes on clean empty frames: base -> version | boxes on cluttered empty frames: base -> version | which |", "|---|---|---|---|"]
    for base, name, b0, b1, *_ in detail:
        cells = [f"{sum(len(b0.get(s, [])) for s in empties[k])} -> {sum(len(b1.get(s, [])) for s in empties[k])}" for k in ("clean", "cluttered")]
        which = "; ".join(f"{s[5:]} ({CN[b.color]}: {T.name_of(s, CN[b.color], (b.bbox[0] + b.bbox[2]) // 2, (b.bbox[1] + b.bbox[3]) // 2)})"
                          for k in ("clean", "cluttered") for s in empties[k] for b in b1.get(s, []) if b.source == "contrast_asym")
        L.append(f"| `{name}` | {cells[0]} | {cells[1]} | {which or 'none new'} |")
    L += ["", "## Every box the pass added on clean photos, and what it is on", "",
          "State by the counting rule: found (strict), off (on its barrel, fails the strict rule), second (a second box on a barrel), wrong color, nothing (on no barrel).", ""]
    for base, name, b0, b1, *_ in detail:
        rows, tally = [], Counter()
        for s in scope:
            fc = ct.classify_frame(s, b1.get(s, []), truth.gts[s], truth.clean[s])
            for b, st in zip(b1.get(s, []), fc.boxes):
                if b.source != "contrast_asym":
                    continue
                tally[st] += 1
                what = "" if st in (ct.FOUND, ct.OFF) else T.name_of(s, CN[b.color], (b.bbox[0] + b.bbox[2]) // 2, (b.bbox[1] + b.bbox[3]) // 2,
                                                                      "wrong" if st in (ct.WRONG, ct.SECOND) else "off")
                rows.append(f"| {s[5:]} | {ct.condition_of(s)} | {CN[b.color]} | {tuple(b.bbox)} | {st} | {what} |")
        g, lo = changes(b0, b1, truth, scope)
        L += [f"### `{name}`: {sum(tally.values())} boxes added ({', '.join(f'{v} {k}' for k, v in tally.most_common())}); "
              f"barrels newly found {g}; barrels found by `{base}` and not by `{name}`: {lo}", "",
              "| frame | set | color | box | state | what it is on |", "|---|---|---|---|---|---|"] + rows + [""]
    # ---- places
    L += ["## By place, clean photos (found, placements): base -> `_asym`; the wood desk fold in brackets", "",
          "| place | " + " | ".join(f"`{d[0]}`" for d in detail) + " |", "|---|" + "---|" * len(detail)]
    places = list(detail[0][4]["clean"]["places"]) if detail else []
    for p in places:
        cells = []
        for base, name, b0, b1, jt, jbase, jf in detail:
            v = jt["clean"]["places"][p]
            a0 = v[0] if base == "today" else jbase["clean"]["places"][p][1]
            cells.append(f"{a0} -> {v[1]}" + (f" [{jf['clean']['places'][p][1]}]" if jf and p == WOOD else ""))
        L.append(f"| {p} | " + " | ".join(cells) + " |")
    L += ["", "## Leave one place out, per run (found of the composition minus the base's found on the same photos)", "",
          "| version | noise | clean | seed 1 | seed 2 | seed 3 | seed 4 | seed 5 | seed 6 |", "|---|---|---|---|---|---|---|---|---|"]
    for base in BASES:
        for noise in ("old", "cal"):
            jb = jload(vs_dir(base, noise) / f"{base}_asym" / f"judge_vs_{base}.json")
            jf = jload(fold_dir(base, noise) / f"{base}_asymW" / f"judge_vs_{base}.json")
            if jb is None or jf is None:
                L.append(f"| `{base}_asym` | {noise} | not run | | | | | | |")
                continue
            cells = [f"{lopo(jb, jf, 'clean') - jb['clean']['base_found']:+.2f}"] + [f"{lopo(jb, jf, i) - jb['noise'][i]['base_found']:+.2f}" for i in range(len(jb["noise"]))]
            L.append(f"| `{base}_asym` | {noise} | " + " | ".join(cells) + " |")
    # ---- flicker numbers
    L += ["", "## Flicker on still frames (brightness 1 out): base -> `_asym`", "",
          "| version | noise | steady barrels | flickering share | stray boxes that come and go | shown box goes on or off | shown box jumps | boxes on clean empty frames, 11 runs |", "|---|---|---|---|---|---|---|---|"]
    for base in BASES:
        for noise in ("old", "cal"):
            f1 = jload(OUT / f"versions_{noise}" / f"{base}_asym" / "flicker.json")
            if f1 is None:
                continue
            a = f1["summary"]["in_scope"]
            f0 = jload((OUT / f"versions_{noise}" / "today" if base == "today" else STORED[noise] / base) / "flicker.json")
            b = scope_summary(f0)
            g = lambda k: f"{b.get(k, '?') if b else '?'} -> {a[k]}"  # noqa: E731
            L.append(f"| `{base}_asym` | {noise} | {g('steady')} | {g('share')} | {g('strays_blinking')} | {g('shown_unsteady')} | {g('shown_jumpy')} | {g('clean_empty')} |")
    (OUT / "compare.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
