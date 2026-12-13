#!/usr/bin/env python3
"""L-d2 (2026-12-12): one page from the judged runs. Reads what ``experiments/versions/check.py`` wrote; runs no detector.

    python compare.py

Reads results/2026-12-12_ld2_bottom/versions_{old,cal}/ (each ``_low`` version against today: the pass rule, six seeds,
the count gate, the flicker run) and vs_{C1s,N10S1}_{old,cal}/ (against its own base), plus the stored runs of the
bases. Writes results/2026-12-12_ld2_bottom/compare.md: the table, the barrels gained and lost against each base, the
four side-cut barrels, and the items of PREREG.md's pass rule.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_ld2_bottom"
STORED = {"old": ROOT / "results" / "versions", "cal": ROOT / "results" / "2026-12-09_noise_calib" / "versions_cal"}
BASELINE = {"old": ROOT / "results" / "baseline", "cal": ROOT / "results" / "2026-12-09_noise_calib" / "baseline_cal"}
EDGE_MARGIN = {"old": 0.0225, "cal": 0.016}            # the stored margins of edge_share (flicker_margins.json), as in PREREG.md
VERSIONS = (("today_low", "today"), ("C1s_low", "C1s"), ("N10S1_low", "N10S1"))
NOISES = ("old", "cal")
COL = {1: "orange", 2: "blue", "orange": "orange", "blue": "blue"}
TARGETS = [("4A8B_both_abpgray_edge_01", "blue", (588, 150, 640, 260)), ("4A8B_window_black_clutter_02", "orange", (530, 144, 640, 247)),
           ("4A8B_lampcool6_wood_core_01", "orange", (0, 168, 78, 309)), ("4A8B_lampwarm3_wood_core_01", "orange", (0, 168, 78, 309))]


def load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def on_share(a, b) -> float:
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0])); ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    small = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
    return iw * ih / small if small > 0 else 0.0


def iou(a, b) -> float:
    iw = max(0, min(a[2], b[2]) - max(a[0], b[0])); ih = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - iw * ih
    return iw * ih / u if u else 0.0


def edge(summary: dict | None):
    """(edge moves, boxes compared) of a flicker summary's gated part, in either stored format."""
    if not summary:
        return None
    s = summary.get("in_scope", summary)
    m = s.get("edge_moves", s.get("edge_moves_over_10"))
    return (m, s.get("boxes_compared")) if m is not None else None


def baseline_edge(noise: str):
    j = load(BASELINE[noise] / "flicker.json")
    if j is None:
        return None
    sys.path.insert(0, str(ROOT / "src"))
    from barrels import flicker as fk
    fr = j["frames"]
    fr = list(fr.values()) if isinstance(fr, dict) else fr
    s = fk.summarize(fk.gated(fr, fk.load_margins(BASELINE[noise] / "flicker_margins.json").not_gated))
    return s["edge_moves"], s["boxes_compared"]


def gate_lines(p: Path) -> tuple[str, str]:
    """(the counts' RESULT, the flicker clause's last line) of a gate.md."""
    if not p.exists():
        return "not run", "not run"
    text = p.read_text().splitlines()
    res = next((l for l in text if l.startswith("RESULT")), "?")
    fl = [l.strip() for l in text if l.strip().startswith("FLICKER: ")]
    return res, (fl[-1] if fl else "not checked")


def failed_measures(line: str) -> set[str]:
    m = re.search(r"FLICKER: FAIL\..*?\((.*)\)", line)
    return {x.strip() for x in m.group(1).split(",")} if m else set()


def verdict_word(s: str) -> str:
    return "PASS" if "PASS" in s.split(".")[0] else "FAIL" if "FAIL" in s.split(".")[0] else s[:20]


def own(boxes, color: str, label) -> list | None:
    c = [b for b in boxes if COL.get(b[0], b[0]) == color and on_share(tuple(b[1]), label) >= 0.5]
    return max(c, key=lambda b: iou(tuple(b[1]), label)) if c else None


def main() -> int:
    md = ["# L-d2: the nearer of two readings of a stripe (`x_low_seam`), judged (2026-12-12)", "",
          "Made by `experiments/2026-12-12_ld2_bottom/compare.py` from the runs of `experiments/versions/check.py`. Train frames, brightness 1 out of the",
          "flicker numbers and the gate. The plan and the pass rule: `PREREG.md`.", "",
          "## The table", "",
          "| version | noise | found, clean (against today 168.08) | change against its base | seeds PASS against today | seeds against its base | count gate | flicker clause | edge moves (base) |",
          "|---|---|---|---|---|---|---|---|---|"]
    items: list[str] = []
    lists: list[str] = []
    for noise in NOISES:
        for name, base in VERSIONS:
            jt = load(OUT / f"versions_{noise}" / name / "judge_vs_today.json")
            jb = jt if base == "today" else load(OUT / f"vs_{base}_{noise}" / name / f"judge_vs_{base}.json")
            res, fl = gate_lines(OUT / f"versions_{noise}" / name / "gate.md")
            fj = load(OUT / f"versions_{noise}" / name / "flicker.json")
            e = edge(fj["summary"] if fj else None)
            if base == "today":
                eb = baseline_edge(noise)
                bres, bfl, bjt = "PASS (it is the baseline)", "FLICKER: PASS (it is the baseline)", None
            else:
                bj = load(STORED[noise] / base / "flicker.json")
                eb = edge(bj["summary"] if bj else None)
                bres, bfl = gate_lines(STORED[noise] / base / "gate.md")
                bjt = load(STORED[noise] / base / "judge_vs_today.json")
            if jt is None:
                md.append(f"| {name} | {noise} | not run | | | | | | |")
                continue
            seeds_t = [r["verdict"] for r in jt["noise"]]
            seeds_b = [r["verdict"] for r in jb["noise"]] if jb else []
            d = jb["clean"]["d_found"] if jb else float("nan")
            dn = [r["d_found"] for r in jb["noise"]] if jb else []
            es = f"{e[0]} of {e[1]} ({e[0] / e[1]:.3f})" if e else "not run"
            ebs = f"{eb[0]} of {eb[1]} ({eb[0] / eb[1]:.3f})" if eb else "?"
            md.append(f"| {name} | {noise} | {jt['clean']['found']:.2f} ({jt['clean']['verdict']}) | {d:+.2f} on clean; seeds {min(dn):+.2f} to {max(dn):+.2f} | "
                      f"{seeds_t.count('PASS')} of 6 | {', '.join(f'{seeds_b.count(v)} {v}' for v in dict.fromkeys(seeds_b))} | {verdict_word(res.replace('RESULT: ', ''))} | "
                      f"{verdict_word(fl.replace('FLICKER: ', ''))} | {es} (base {ebs}) |")
            # ---- the pass rule of PREREG.md
            ok1 = jb is not None and d >= -1e-9 and jb["clean"]["verdict"] != "FAIL"
            ok2 = jb is not None and "FAIL" not in seeds_b
            base_fail = [r["verdict"] for r in bjt["noise"]].count("FAIL") if bjt else 0
            ok3 = seeds_t.count("FAIL") <= base_fail and verdict_word(res.replace("RESULT: ", "")) == "PASS" and jt["clean"]["clean_empty"] == 0
            ok4a = bool(e and eb) and e[0] / e[1] <= eb[0] / eb[1] + EDGE_MARGIN[noise]
            new_fail = failed_measures(fl) - failed_measures(bfl)
            ok4 = ok4a and not new_fail
            items.append(f"| {name} | {noise} | {'yes' if ok1 else 'NO'} ({d:+.2f}, {jb['clean']['verdict'] if jb else '?'}) | {'yes' if ok2 else 'NO'} | "
                         f"{'yes' if ok3 else 'NO'} ({seeds_t.count('FAIL')} FAIL seeds, base {base_fail}; boxes on clean empty frames {jt['clean']['clean_empty']}) | "
                         f"{'yes' if ok4 else 'NO'} (edge share {'within' if ok4a else 'OVER'} the margin; newly failing: {', '.join(sorted(new_fail)) or 'none'}) | "
                         f"{'works' if ok1 and ok2 and ok3 and ok4 else 'does not'} |")
            # ---- gained and lost against the base, clean photos
            jj = load((OUT / f"versions_{noise}" / name / "judge_vs_today" / "judge.json") if base == "today" else (OUT / f"vs_{base}_{noise}" / name / f"judge_vs_{base}" / "judge.json"))
            if jj and noise == "old":                   # the clean photo is the same under both noises
                ch = [c for c in jj["changes"] if c.get("judged")]
                lists += ["", f"### {name} against {base}, clean photos", "",
                          f"Gained {sum(c['kind'] == 'gained' for c in ch)}, lost {sum(c['kind'] == 'lost' for c in ch)} (barrels per frame); every change of a barrel's state:", ""]
                lists += [f"- {c['kind']}: `{c['stem']}` {c['color']} {c['bbox']}: {c['before']} -> {c['after']}" for c in ch] or ["- none"]
                bc = [c for c in jj.get("box_changes", []) if c.get("judged")]
                if bc:
                    lists += ["", "Frames where the boxes that are not the one box on a barrel changed:", ""]
                    lists += [f"- `{c['stem']}`: {c['before']} -> {c['after']}" for c in bc]
    md += ["", "\"Edge moves\" = barrels whose box edge moves over 10 % of the height across the eleven re-shot copies, of those with a box in two or more.",
           "", "## The pass rule of PREREG.md, item by item", "",
           "| version | noise | 1. clean against its base: found not lower, not FAIL | 2. no FAIL seed against its base | 3. against today: FAIL seeds, gate, clean empty frames | 4. flicker | all four |",
           "|---|---|---|---|---|---|---|"] + items
    # ---- the four side-cut barrels
    md += ["", "## The four side-cut barrels (clean photos)", "", "| frame, barrel | label bottom | allowed | version | base: box, bottom error | with the rule: box, bottom error | counts now |", "|---|---|---|---|---|---|---|"]
    fixed = {}
    for name, base in VERSIONS:
        nb = load(OUT / "versions_old" / name / "boxes.json")
        bb = load(STORED["old"] / base / "boxes.json")
        for stem, color, lab in TARGETS:
            tol = max(3.0, 0.1 * (lab[3] - lab[1]))

            def cell(boxes):
                if boxes is None:
                    return "not run", False
                b = own(boxes.get(stem, []), color, lab)
                if b is None:
                    return "no box", False
                err = b[1][3] - lab[3]
                good = abs(err) <= tol and iou(tuple(b[1]), lab) >= 0.5
                return f"{list(b[1])} {b[2]}, {err:+d}", good
            a, _ = cell(bb)
            c, good = cell(nb)
            fixed[(name, stem)] = good
            md.append(f"| `{stem}`, {color} | {lab[3]} | {tol:.1f} | {name} | {a} | {c} | {'yes' if good else 'no'} |")
    md += ["", "C1s_low: " + str(sum(fixed.get(("C1s_low", t[0]), False) for t in TARGETS)) + " of the four count with the rule (the pass rule asks for at least two)."]
    md += ["", "## Barrels gained and lost"] + lists
    (OUT / "compare.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
