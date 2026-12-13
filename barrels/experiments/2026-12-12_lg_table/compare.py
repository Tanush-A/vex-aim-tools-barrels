#!/usr/bin/env python3
"""The judged runs of L-g in one table (PREREG.md, Amendment 3: staged). Reads what ``check.py`` wrote; runs nothing.

    python experiments/2026-12-12_lg_table/compare.py

Stage 1: results/2026-12-12_lg_table/clean_vs_C1s, clean_vs_N10S1 (clean photos only, against the base).
Stage 2 and 3, the finalist only, when they exist: stage2_today, stage2_base (old noise), stage3_today, stage3_base
(camera-matched noise, seeds only). The bases' own full checks are read from the stored runs (results/versions and
results/2026-12-09_noise_calib/versions_cal). Writes compare.md.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-12_lg_table"
STORED = {"old": ROOT / "results" / "versions", "cal": ROOT / "results" / "2026-12-09_noise_calib" / "versions_cal"}
TODAY_FOUND, TODAY_EXTRA = 168.08, 3.02
VERS = {  # name -> (base, use, what it is, its reference without the table or None)
    "C1s_tr": ("C1s", "2", "the proposer's table = the bottom rows, in place of the side boxes", None),
    "C1s_ta": ("C1s", "2", "the proposer's body must stand out from the side boxes AND the bottom rows", None),
    "N10S1_q2p": ("N10S1", "(ref)", "N10S1 + the proposer as it is (side boxes)", None),
    "N10S1b_tr": ("N10S1", "2", "N10S1 + the proposer, table = the bottom rows", "N10S1_q2p"),
    "N10S1b_ta": ("N10S1", "2", "N10S1 + the proposer, side boxes AND bottom rows", "N10S1_q2p"),
    "N10S1_tg": ("N10S1", "1 (stopped)", "N10S1's patches only when the table reads safe (in_wide at most 0.62265)", None),
    "C1s_p": ("C1s", "(ref)", "C1s + N10S1's patches, no switch", None),
    "C1s_tg": ("C1s", "1 (stopped)", "C1s + N10S1's patches when the table reader says ok", "C1s_p"),
}
NOISE = {"old": "old", "cal": "camera-matched"}
SHORT = {"PASS": "PASS", "FAIL": "FAIL", "NO CLEAR DIFFERENCE": "NCD"}
UP_MAX = 1.0                # Amendment 3: boxes off a barrel "not clearly up" = not up by more than this


def load(d: Path, base: str) -> dict | None:
    p = d / f"judge_vs_{base}.json"
    return json.loads(p.read_text()) if p.exists() else None


def clean(name: str) -> dict | None:
    j = load(OUT / f"clean_vs_{VERS[name][0]}" / name, VERS[name][0])
    return None if j is None else j["clean"]


def gate(d: Path) -> tuple[str, str]:
    p = d / "gate.md"
    if not p.exists():
        return "-", "-"
    t = p.read_text()
    c = re.search(r"^RESULT: (PASS|FAIL)", t, re.M)
    f = re.search(r"FLICKER: (PASS|FAIL)", t)
    return (c.group(1) if c else "?"), (f.group(1) if f else "not in the stored file")


def flick(d: Path) -> dict | None:
    p = d / "flicker.json"
    return json.loads(p.read_text())["summary"]["in_scope"] if p.exists() else None


def seeds(j: dict) -> str:
    v = [SHORT[r["verdict"]] for r in j["noise"]]
    return ", ".join(f"{v.count(k)} {k}" for k in ("PASS", "NCD", "FAIL") if v.count(k)) or "not run"


def rng(j: dict, key: str, sign: bool = False) -> str:
    a = [r[key] for r in j["noise"]]
    if not a:
        return "-"
    return f"{min(a):+.2f} to {max(a):+.2f}" if sign else f"{min(a):.2f} to {max(a):.2f}"


def eligible(name: str) -> tuple[bool, str]:
    """The finalist rule of Amendment 3, on the clean photos against the version's own base."""
    c = clean(name)
    base, use, _, ref = VERS[name]
    if c is None:
        return False, "not run"
    if use == "(ref)":
        return False, "a reference, not a candidate"
    why = []
    if c["gained"] <= c["lost"]:
        why.append(f"gains {c['gained']}, loses {c['lost']}")
    if c["clean_empty"]:
        why.append("a box on a clean empty frame")
    if c["extra"] - c["base_extra"] > UP_MAX:
        why.append(f"boxes off a barrel up {c['extra'] - c['base_extra']:+.2f}")
    if use.startswith("1"):
        r = clean(ref)["found"] if ref else c["base_found"]
        if c["found"] <= r:
            why.append(f"finds no more than its reference without the switch ({c['found']:.2f} against {r:.2f})")
    return (not why), "; ".join(why)


def enters(name: str) -> tuple[bool, str]:
    """The coordinator's rule (PREREG Amendment 4; registered on wip/exp-c2) for a piece that adds barrels to enter a
    combination, against its own base on the clean photos: found +0.5 or more, gained at least three times lost, no
    clean-empty box, boxes off a barrel up by at most 0.5, cluttered-empty boxes not up."""
    c = clean(name)
    if c is None:
        return False, "not run"
    why = []
    if c["d_found"] < 0.5:
        why.append(f"found {c['d_found']:+.2f}")
    if c["gained"] < 3 * c["lost"] or c["gained"] == 0:
        why.append(f"gained {c['gained']}, lost {c['lost']}")
    if c["clean_empty"]:
        why.append("a clean-empty box")
    if c["extra"] - c["base_extra"] > 0.5:
        why.append(f"boxes off a barrel {c['extra'] - c['base_extra']:+.2f}")
    if c["cluttered_empty"] > c["base_cluttered_empty"]:
        why.append("cluttered-empty boxes up")
    return (not why), "; ".join(why)


def flick_row(name: str, noise: str, fl: dict) -> str:
    g = lambda *ks: next((fl[k] for k in ks if k in fl), None)      # a stored run of 2026-12-09 has older names
    shown = lambda a, b: f"{fl[a]} of {fl[b]}" if a in fl else "- (older run)"
    return (f"| {name} | {NOISE[noise]} | {g('steady') if 'steady' in fl else fl['ever_found'] - fl['flickering']} | {fl['flickering']} ({fl['share']:.3f}) | "
            f"{g('edge_moves', 'edge_moves_over_10')} of {fl['boxes_compared']} | {g('strays_blinking', 'stray_blinking')} | "
            f"{shown('shown_unsteady', 'shown_barrels')} | {shown('shown_jumpy', 'shown_twice')} | {g('extra_mean', 'stray_mean'):.1f} |")


def full_row(name: str, noise: str, d: Path, dbase: Path | None, base: str | None) -> str:
    j = load(d, "today")
    if j is None:
        return f"| {name} | {NOISE[noise]} | not run | | | | | | | | |"
    c, (g, f), fl = j["clean"], gate(d), flick(d)
    ce = c["clean_empty"] + sum(r["clean_empty"] for r in j["noise"]) + (fl["clean_empty"] if fl else 0)
    jb = load(dbase, base) if dbase is not None else None
    b1 = "(a base)" if base is None else "not run" if jb is None else f"{SHORT[jb['clean']['verdict']]} {jb['clean']['d_found']:+.2f} ({jb['clean']['gained']} / {jb['clean']['lost']})"
    b2 = "(a base)" if base is None else "not run" if jb is None else f"{seeds(jb)} ({rng(jb, 'd_found', True)})"
    return (f"| {name} | {NOISE[noise]} | {c['found']:.2f} | {SHORT[c['verdict']]} {c['d_found']:+.2f} ({c['gained']} / {c['lost']}) | {seeds(j)} ({rng(j, 'd_found', True)}) | "
            f"{g} | {f} | {c['extra']:.2f}, {rng(j, 'extra')} | {ce} | {b1} | {b2} |")


def main() -> int:
    L = ["# L-g, judged: the table read from the bottom rows, in the proposer (use 2) and as a switch for wider colors (use 1)", "",
         "Train frames only, 219 placements. Staged for compute (PREREG Amendment 3): every version on the CLEAN PHOTOS ONLY against",
         "its base; one finalist gets the full check. Not run for the others: the six noise seeds, the count gate, the flicker",
         "clause, the camera-matched noise, and the judge against `today` (found is set beside today's 168.08 instead).",
         "Margins of the judge: found +5.70 / -4.75, boxes off a barrel +6.17.", "",
         "## Stage 1: clean photos only, each version against its own base", "",
         "| version | use | what it is | base | found: base -> version | change (gained / lost, per frame) | judge against its base | boxes off a barrel: base -> version | boxes on clean empty frames | boxes on cluttered empty frames: base -> version | found against today's 168.08 | finalist rule (Amendment 3) | enters a combination (coordinator's rule, Amendment 4) |",
         "|" + "---|" * 13]
    best = None
    for name, (base, use, what, _) in VERS.items():
        c = clean(name)
        if c is None:
            L.append(f"| {name} | {use} | {what} | {base} | not run | | | | | | | | |")
            continue
        ok, why = eligible(name)
        en, why2 = enters(name)
        if ok and (best is None or c["d_found"] > best[1]):
            best = (name, c["d_found"])
        L.append(f"| {name} | {use} | {what} | {base} | {c['base_found']:.2f} -> {c['found']:.2f} | {c['d_found']:+.2f} ({c['gained']} / {c['lost']}) | {SHORT[c['verdict']]} | "
                 f"{c['base_extra']:.2f} -> {c['extra']:.2f} | {c['clean_empty']} | {c['base_cluttered_empty']:.2f} -> {c['cluttered_empty']:.2f} | {c['found'] - TODAY_FOUND:+.2f} | "
                 f"{'eligible' if ok else 'not eligible: ' + why} | {'yes' if en else 'no: ' + why2} |")
    L += ["", f"**Finalist by the rule of Amendment 3 (computed, not run: Amendment 4): {best[0] + f' ({best[1]:+.2f} against its base)' if best else 'none, no version is eligible'}.**", "",
          "Eligible (Amendment 3) = against its own base it gains more barrels than it loses, no box on a clean empty frame, boxes off a",
          "barrel not up by more than 1.0; a use 1 version must also find more than its reference without the switch.",
          "Enters a combination (the coordinator's rule) = found up by 0.5 or more, gained at least three times lost, no clean-empty box,",
          "boxes off a barrel up by at most 0.5, cluttered-empty boxes not up. `(ref)` rows are references, not candidates of this item.", "",
          "### Found per place, clean photos", ""]
    for base in ("C1s", "N10S1"):
        names = [n for n, v in VERS.items() if v[0] == base and clean(n)]
        if not names:
            continue
        L += [f"| place | {base} | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
        for p in clean(names[0])["places"]:
            L.append(f"| {p} | {clean(names[0])['places'][p][0]} | " + " | ".join(str(clean(n)["places"][p][1]) for n in names) + " |")
        L.append("")
    # ---- stage 2 and 3: the finalist, and the bases' stored full checks
    fin = sorted(p.name for p in (OUT / "stage2_today").iterdir()) if (OUT / "stage2_today").exists() else []
    L += ["## Stage 2 and 3: the full check (the finalist only), beside the bases' stored full checks", "",
          "| version | noise | found (clean) | against today: clean (gained / lost) | seeds against today (found change) | count gate | flicker clause | boxes off a barrel: clean, seeds | boxes on clean empty frames, every run | against its base: clean (gained / lost) | seeds against its base (found change) |",
          "|" + "---|" * 11]
    for base in ("C1s", "N10S1"):
        for noise in NOISE:
            L.append(full_row(base, noise, STORED[noise] / base, None, None))
    for name in fin:
        base = VERS[name][0]
        L.append(full_row(name, "old", OUT / "stage2_today" / name, OUT / "stage2_base" / name, base))
        if (OUT / "stage3_today" / name).exists() or (OUT / "stage3_base" / name).exists():
            L.append(full_row(name, "cal", OUT / "stage3_today" / name, OUT / "stage3_base" / name, base))
    if not fin:
        L += ["", "**No version of this item went through stage 2 or 3** (PREREG Amendment 4: the coordinator runs the one full check on two",
              "combined finalists). Not run for any version here: noise seeds, count gate, flicker clause, camera-matched noise."]
    L += ["", "The bases' rows are the stored runs of 2026-12-09 and 2026-12-10. 'Seeds': six re-shot photos, both sides on the same photo.", "",
          "### Flicker on still frames (brightness 1 out; 11 runs a frame)", "",
          "| version | noise | steady barrels | flickering (share of ever found) | barrels with an edge moving over 10 % | stray boxes that come and go | shown box goes on or off | shown box jumps | boxes off a barrel, mean of 11 runs |",
          "|" + "---|" * 9]
    for base in ("C1s", "N10S1"):
        for noise in NOISE:
            fl = flick(STORED[noise] / base)
            if fl:
                L.append(flick_row(base, noise, fl))
    for name in fin:
        fl = flick(OUT / "stage2_today" / name)
        if fl:
            L.append(flick_row(name, "old", fl))
    L.append("")
    (OUT / "compare.md").write_text("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
