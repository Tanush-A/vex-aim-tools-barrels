#!/usr/bin/env python3
"""The tables of the ENTRY: old against calibrated margins (counts, flicker), the identity check of the noise floor,
today's flicker numbers under both noises, and every candidate's verdicts under both; the "hold" rules of PREREG.md.

    python compare.py   -> results/2026-12-09_noise_calib/compare.md, compare.json
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

BARRELS = Path(__file__).resolve().parents[2]
R = BARRELS / "results" / "2026-12-09_noise_calib"
BASE = BARRELS / "results" / "baseline"
CANDS = ("C1", "C1s", "R1", "R1_live", "S3F", "N10S1", "N10S1_live", "R1A", "R1AP", "R1_HP", "today_HP")
PRE_MERGE = ("R1", "R1_live", "S3F", "N10S1", "N10S1_live", "R1A", "R1AP", "R1_HP", "today_HP")   # their calibrated run predates the merge of wip/exp-c1


def same_boxes() -> str:
    """The 9 candidates judged under the calibrated noise before wip/exp-c1 was merged: their boxes on the photos
    (no noise) against those of the old-noise run made after the merge. Equal = the merge did not change them."""
    diff = []
    for n in PRE_MERGE:
        a, b = R / "versions_cal" / n / "boxes.json", R / "versions_old" / n / "boxes.json"
        if not (a.exists() and b.exists()):
            diff.append(f"{n}: missing")
        elif load(a) != load(b):
            diff.append(n)
    return "the same boxes on every photo for all 9" if not diff else f"DIFFERENT: {diff}"
FL = (("steady", "steady barrels", False), ("share", "flickering share", True), ("edge_share", "edge moves share", True),
      ("strays_blinking", "stray boxes that come and go", False), ("shown_onoff_share", "shown on/off share", True),
      ("shown_jump_share", "shown jumps share", True))


def load(p):
    return json.loads(Path(p).read_text())


def bound_count(old: float, key: str) -> float:
    return max(1.0, 0.2 * old) if key in ("found_gain", "found_loss", "extra_rise") else 1.0


def identity() -> tuple[bool, str]:
    a = load(BARRELS / "results" / "2026-12-01_noise_contrast" / "noise.json")
    b = load(R / "noise_floor_cal" / "noise.json")
    names = [n for n, v in a["neighbours"].items() if v.get("noise") is None and n != "fixed"]
    bad = []
    for n in names:
        if n not in b["changes"]:
            bad.append(f"{n} missing"); continue
        for lv, units in a["changes"][n].items():
            for u, d in units.items():
                for m, x in d.items():
                    y = b["changes"][n].get(lv, {}).get(u, {}).get(m)
                    if y is None or abs(float(x) - float(y)) > 1e-9:
                        bad.append(f"{n} {lv} {u} {m}: {x} -> {y}")
    return (not bad), (f"{len(names)} noise-free neighbours (A, D, the 12 joint moves): " +
                       ("every change equal to the stored 2026-12-01 run" if not bad else f"{len(bad)} differences, first: {bad[:3]}"))


def verdicts(folder: Path, n: str) -> dict:
    j = load(folder / n / "judge_vs_today.json")
    seeds = [r["verdict"] for r in j["noise"]]
    text = (folder / n / "summary_vs_today.md").read_text()
    line = next((l for l in text.splitlines() if l.startswith("exit code")), "")
    counts = "PASS" if "RESULT: PASS" in line else ("FAIL" if "RESULT: FAIL" in line else "?")
    m = re.search(r"FLICKER: (PASS|FAIL)", line)
    gate_md = (folder / n / "gate.md").read_text() if (folder / n / "gate.md").exists() else ""
    worse = [re.split(r"\s{2,}", l.strip(), maxsplit=2)[:2] for l in gate_md.splitlines()
             if l.strip().startswith(("raw ", "shown ")) and "WORSE" in l]
    worse = [("", w[1]) for w in worse]
    wl = [l.strip() for l in gate_md.splitlines() if l.strip().startswith(("raw ", "shown ")) and "WORSE" in l]
    worse = [("", re.split(r"\s{2,}", l)[1] + " " + re.split(r"\s{2,}", l)[2].split(";")[0]) for l in wl]
    maj = max(set(seeds), key=seeds.count)
    return {"clean": j["clean"]["verdict"], "d_found": j["clean"]["d_found"], "seeds": seeds, "seeds_pass": seeds.count("PASS"),
            "seed_majority": maj, "seed_d": [r["d_found"] for r in j["noise"]], "gate_counts": counts, "flicker": m.group(1) if m else "?",
            "flicker_worse": [w[1].strip() for w in worse]}


def main() -> int:
    out: dict = {}
    L = ["# Old against calibrated photo noise: the margins and the verdicts", ""]
    ok, why = identity()
    out["identity"] = [ok, why]
    L += [f"**Identity check (PREREG step 2):** {'held' if ok else 'FAILED'}: {why}.", ""]
    sb = same_boxes()
    out["merge_check"] = sb
    L += [f"**The merge of wip/exp-c1 (after the 9 calibrated runs):** clean-photo boxes before against after: {sb}.", ""]
    mo, mn = load(BASE / "margins.json"), load(R / "baseline_cal" / "margins.json")
    L += ["## The judge's margins (`margins.json`)", "", "| margin | old | calibrated | change | bound | holds |", "|---|---:|---:|---:|---:|---|"]
    held = True
    rows = []
    for k in ("found_gain", "found_loss", "extra_rise", "extra_fall", "cluttered_empty"):
        o, c = mo["judge"][k], mn["judge"][k]
        b = bound_count(o, k)
        h = abs(c - o) < b
        held &= h
        rows.append((k, o, c, h))
        L.append(f"| {k} | {o:.2f} | {c:.2f} | {c - o:+.2f} | {b:.2f} | {'yes' if h else 'NO'} |")
    for p, o in mo["judge"]["place"].items():
        c = mn["judge"]["place"].get(p, mn["judge"]["place_default"])
        h = abs(c - o) < 1.0
        held &= h
        if c != o:
            L.append(f"| place {p} | {o:.2f} | {c:.2f} | {c - o:+.2f} | 1.00 | {'yes' if h else 'NO'} |")
    L.append(f"| every other place | 1.00 | 1.00 | 0 | 1.00 | yes |" if all(mn["judge"]["place"].get(p) == o for p, o in mo["judge"]["place"].items() if o == 1.0) else "")
    for g, o in mo["gate"]["groups"].items():
        c = mn["gate"]["groups"][g]
        for k in ("found", "extra"):
            h = abs(c[k] - o[k]) < 1.0
            held &= h
            if c[k] != o[k]:
                L.append(f"| gate {g} {k} | {o[k]:.2f} | {c[k]:.2f} | {c[k] - o[k]:+.2f} | 1.00 | {'yes' if h else 'NO'} |")
    L += ["", "(Gate and place margins not listed are the same under both noises.)", ""]
    nfo, nfc = load(BARRELS / "results" / "2026-12-01_noise_contrast" / "noise.json"), load(R / "noise_floor_cal" / "noise.json")

    def eset(nf, names):
        xs = [nf["changes"][n]["overall"]["ordinary"]["found_w"] for n in names]
        es = [nf["changes"][n]["overall"]["ordinary"]["extra_w"] for n in names]
        return f"{min(xs):+.2f} / {max(xs):+.2f}", f"{min(es):+.2f} / {max(es):+.2f}"
    L += ["How far re-shooting moves today (found over the ordinary conditions, fall / rise; boxes not on a barrel, fall / rise):", "",
          "| photo noise seeds | old found | calibrated found | old boxes | calibrated boxes |", "|---|---|---|---|---|"]
    for tag, names in (("E: seeds 1..6", [f"photo{k}" for k in range(1, 7)]), ("C: seeds 7..10", [f"photo{k}" for k in range(7, 11)])):
        fo, eo = eset(nfo, names); fc, ec = eset(nfc, names)
        L.append(f"| {tag} | {fo} | {fc} | {eo} | {ec} |")
    L += ["", f"Rule 2 (widened with set C): old {nfo['widened_with_c']}, calibrated {nfc['widened_with_c']}.", ""]
    out["counts_held"] = held
    fo, fc = load(BASE / "flicker_margins.json"), load(R / "baseline_cal" / "flicker_margins.json")
    L += ["## The flicker margins (`flicker_margins.json`) and today's flicker (gated frames)", "",
          "| number | old margin | calibrated margin | change | bound | holds | today, old noise | today, calibrated noise |", "|---|---:|---:|---:|---:|---|---:|---:|"]
    fheld = True
    for k, nm, share in FL:
        o, c = fo["margins"][k], fc["margins"][k]
        b = max(0.005, 0.2 * o) if share else 2.0
        h = abs(c - o) < b - 1e-12
        fheld &= h
        f = (lambda x: f"{100 * x:.2f} pts") if share else (lambda x: f"{x:g}")
        g = (lambda x: f"{100 * x:.2f} %") if share else (lambda x: f"{x:g}")
        L.append(f"| {nm} | {f(o)} | {f(c)} | {f(c - o)} | {f(b)} | {'yes' if h else 'NO'} | {g(fo['today_gated'][k])} | {g(fc['today_gated'][k])} |")
    L += ["", f"Rule 2 (widened with set C): old {fo['widened_with_check_set']}, calibrated {fc['widened_with_check_set']}.", ""]
    out["flicker_held"] = fheld
    V = {}
    L += ["## The candidates against today: old noise -> calibrated noise", "",
          "| candidate | clean verdict | clean change | seeds PASS of 6 (majority) | seed changes | gate counts | flicker clause | flicker numbers WORSE | a verdict changed |",
          "|---|---|---|---|---|---|---|---|---|"]
    changed_any = []
    for n in CANDS:
        try:
            a, b = verdicts(R / "versions_old", n), verdicts(R / "versions_cal", n)
        except FileNotFoundError as e:
            L.append(f"| {n} | missing: {e} | | | | | | | |")
            continue
        V[n] = {"old": a, "cal": b}
        ch = [k for k in ("clean", "seed_majority", "gate_counts", "flicker") if a[k] != b[k]]
        if ch:
            changed_any.append(f"{n}: {', '.join(ch)}")
        rng = lambda x: f"{min(x['seed_d']):+.2f}..{max(x['seed_d']):+.2f}"  # noqa: E731
        L.append(f"| {n} | {a['clean']} -> {b['clean']} | {a['d_found']:+.2f} | {a['seeds_pass']} ({a['seed_majority']}) -> {b['seeds_pass']} ({b['seed_majority']}) | "
                 f"{rng(a)} -> {rng(b)} | {a['gate_counts']} -> {b['gate_counts']} | {a['flicker']} -> {b['flicker']} | "
                 f"{', '.join(a['flicker_worse']) or '-'} -> {', '.join(b['flicker_worse']) or '-'} | {', '.join(ch) or 'no'} |")
    out["verdicts"] = V
    out["changed"] = changed_any
    hold = held and fheld and not changed_any
    out["margins_hold"] = hold
    L += ["", f"**Counts margins hold:** {'yes' if held else 'no'}. **Flicker margins hold:** {'yes' if fheld else 'no'}. "
          f"**Verdicts changed:** {'; '.join(changed_any) or 'none'}. **The margins hold (PREREG):** {'YES' if hold else 'NO'}.", ""]
    (R / "compare.md").write_text("\n".join(x for x in L if x is not None) + "\n")
    (R / "compare.json").write_text(json.dumps(out, indent=1, default=str))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
