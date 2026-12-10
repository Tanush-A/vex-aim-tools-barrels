#!/usr/bin/env python3
"""The flicker clause on today and on the judged versions, as one table (PREREG.md section 4). Measuring only.

It reads what ``experiments/versions/check.py`` wrote for each version (``results/versions/<name>/flicker.json``: the
version's flicker run; ``gate.md``: the counts of the never-regress gate) and compares each run with the stored flicker
run of today (``results/baseline/flicker.json``) under the stored margins, by ``flicker.compare``: the same call
``report.py --gate`` makes. Run first:

    python barrels/tools/report.py --save-baseline                       # stores today's flicker run (and the counts)
    python barrels/experiments/versions/check.py R1 S3F N10S1 R1_live N10S1_live --skip judge --jobs 4
    python barrels/experiments/2026-12-09_flicker_gate/validate.py R1 S3F N10S1 R1_live N10S1_live

Writes results/2026-12-09_flicker_gate/validation.md and gate_<name>.md (the clause's full text for each version).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

BARRELS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BARRELS / "src"))
from barrels import counting as ct, flicker as fk  # noqa: E402

OUT = BARRELS / "results" / "2026-12-09_flicker_gate"
VERSIONS = BARRELS / "results" / "versions"


def value(row, now: bool = True) -> str:
    x, counts = (row.now, row.now_counts) if now else (row.base, row.base_counts)
    return f"{100 * x:.1f} % ({counts[0]} of {counts[1]})" if row.measure.is_share else f"{x:.0f}"


def main() -> int:
    names = sys.argv[1:] or ["R1", "S3F", "N10S1"]
    base, margins = fk.load_baseline(), fk.load_margins()
    results = {"today": fk.compare(base, base, margins)}
    counts = {"today": "the stored run itself"}
    for n in names:
        snap = json.loads((VERSIONS / n / "flicker.json").read_text())["snapshot"]
        results[n] = fk.compare(base, snap, margins)
        gate = VERSIONS / n / "gate.md"
        line = next((l for l in gate.read_text().splitlines() if l.startswith("RESULT")), "") if gate.exists() else ""
        counts[n] = line.split(".")[0].replace("RESULT: ", "") if line else "not run"
        (OUT / f"gate_{n}.md").write_text(f"# The flicker clause, version {n}\n\n```\n{fk.format_flicker(results[n])}\n```\n")
    today = results["today"]
    L = ["# The flicker clause on today and on the judged versions", "",
         f"`python barrels/experiments/2026-12-09_flicker_gate/validate.py {' '.join(names)}`. Baseline: today's stored flicker run "
         f"(saved {base.get('made')} at git {base.get('git')}). Margins: {margins.source}. The clause decides on {today.gated[1]['frames']} frames "
         f"(not gated: {', '.join(margins.not_gated)}). A share is given with its two counts. In brackets: the verdict of that number.", "",
         "| number | today | margin | " + " | ".join(names) + " |", "|---|---|---|" + "---|" * len(names)]
    for i, r in enumerate(today.rows):
        m = r.measure
        margin = f"{100 * r.margin:.2f} points" if m.is_share else f"{r.margin:g}"
        L.append(f"| {m.kind}: {m.name} | {value(r, now=False)} | {margin} | "
                 + " | ".join(f"{value(results[n].rows[i])} [{results[n].rows[i].status}]" for n in names) + " |")
    L.append("| **the flicker clause** | PASS (itself) | | " + " | ".join(f"**{'PASS' if results[n].passed else 'FAIL'}**" for n in names) + " |")
    L.append("| the counts of the gate (`--gate --no-flicker`) | PASS | | " + " | ".join(counts[n] for n in names) + " |")
    L += ["", "For information (gated frames):", "", "| | today | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
    info = (("ever_found", "barrels ever found"), ("flickering", "flickering barrels"), ("box_comes_and_goes", "barrels whose box itself comes and goes"),
            ("found_mean", "found per run, mean (per frame)"), ("extra_mean", "boxes not on their barrel per run, mean"), ("strays", "distinct stray boxes"),
            ("shown_changes", "shown on/off changes"), ("shown_jumps", "shown jumps"), ("shown_strays", "stray boxes ever shown"),
            ("clean_empty", "boxes on clean empty frames, all runs"))
    for k, nm in info:
        f = (lambda v: f"{v:.1f}" if isinstance(v, float) else str(v))
        L.append(f"| {nm} | {f(today.gated[0][k])} | " + " | ".join(f(results[n].gated[1][k]) for n in names) + " |")
    L.append("| barrels steady today and not steady in the version / the other way | | "
             + " | ".join(f"{len(results[n].lost_steady)} / {results[n].gained_steady}" for n in names) + " |")
    L.append("| the replay took (s, wall, on a shared laptop) | " + str(base.get("seconds")) + " | "
             + " | ".join(str(results[n].current.get("seconds")) for n in names) + " |")
    L += ["", "Every train frame, the not-gated conditions included (information only):", "", "| | today | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
    for k, nm in (("steady", "steady barrels"), ("flickering", "flickering"), ("ever_found", "ever found"), ("strays_blinking", "stray boxes that come and go"),
                  ("shown_unsteady", "shown box goes on or off"), ("shown_jumpy", "shown box jumps")):
        L.append(f"| {nm} | {today.everything[0][k]} | " + " | ".join(str(results[n].everything[1][k]) for n in names) + " |")
    # where the stray boxes that come and go are (gated frames): per place, and the frames with the most
    def strays(snap):
        out = {}
        for r in fk.gated(snap["frames"], margins.not_gated):
            k = sum(1 for x in r["strays"] if x < r["runs"])
            if k:
                out[r["stem"]] = k
        return out
    snaps = {"today": base} | {n: json.loads((VERSIONS / n / "flicker.json").read_text())["snapshot"] for n in names}
    S = {n: strays(s) for n, s in snaps.items()}
    places = sorted({ct.place_of(s) for v in S.values() for s in v})
    L += ["", "Stray boxes that come and go, by place (gated frames):", "", "| place | today | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
    for p in places:
        L.append(f"| {p} | " + " | ".join(str(sum(k for s, k in S[n].items() if ct.place_of(s) == p)) for n in ["today"] + names) + " |")
    for n in names:
        new = sorted(((k - S["today"].get(s, 0), s) for s, k in S[n].items() if k > S["today"].get(s, 0)), reverse=True)
        L.append(f"- {n}: more than today on {len(new)} frames: " + ", ".join(f"{s} +{d}" for d, s in new[:8]) + (" ..." if len(new) > 8 else ""))
    notes = [f"- {n}: {x}" for n in names for x in results[n].notes]
    if notes:
        L += ["", "Notes:"] + notes
    (OUT / "validation.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
