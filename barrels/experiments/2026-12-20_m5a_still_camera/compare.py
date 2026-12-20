#!/usr/bin/env python3
"""M5a: the judged versions beside their stored bases. Reads what ``check.py`` wrote and writes
results/2026-12-20_m5a_still_camera/compare.md. Nothing is run here.

Mine: results/2026-12-20_m5a_still_camera/versions_cal/<name>/ and versions_old/<name>/ (``check.py --out``).
Bases: results/2026-12-13_c2/versions_cal/ and versions_old/ (C2 = No-correction, N2 = With-correction), the same
noise copies and the same flicker run, so the rows can be read side by side."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MINE = ROOT / "results" / "2026-12-20_m5a_still_camera"
BASE = ROOT / "results" / "2026-12-13_c2"
BASES = {"No-correction": "C2", "With-correction": "N2"}
NOISE = {"cal": "camera-matched", "old": "the judge's"}


def load(d: Path) -> dict | None:
    if not (d / "judge_vs_today.json").exists():
        return None
    out = {"judge": json.loads((d / "judge_vs_today.json").read_text())}
    if (d / "flicker.json").exists():
        out["flicker"] = json.loads((d / "flicker.json").read_text())["summary"]["in_scope"]
    if (d / "gate.md").exists():
        lines = (d / "gate.md").read_text().splitlines()
        res = [l for l in lines if l.startswith("RESULT")]
        fl = [l.strip() for l in lines if l.strip().startswith("FLICKER: ")]
        out["gate"] = res[0].split(".")[0].replace("RESULT: ", "") if res else "?"
        out["clause"] = fl[-1].split(".")[0].replace("FLICKER: ", "") if fl else "not checked"
        out["clause_text"] = fl[-1] if fl else ""
    return out


def cells(r: dict) -> list[str]:
    j = r["judge"]
    fails = [str(x["seed"]) for x in j["noise"] if x["verdict"] == "FAIL"]
    ncd = [str(x["seed"]) for x in j["noise"] if x["verdict"] not in ("PASS", "FAIL")]
    seeds = f"{sum(1 for x in j['noise'] if x['verdict'] == 'PASS')} of {len(j['noise'])}" + (f" (FAIL: seed {', '.join(fails)})" if fails else "") \
        + (f" (no clear difference: seed {', '.join(ncd)})" if ncd else "")
    f = r.get("flicker")
    fl = [str(f["steady"]), f"{f['flickering']} of {f['ever_found']}", f"{f['edge_moves']} of {f['boxes_compared']}", str(f["strays_blinking"]),
          f"{f['shown_unsteady']} of {f['shown_barrels']}", f"{f['shown_jumpy']} of {f['shown_twice']}"] if f else ["not run"] * 6
    return [f"{j['clean']['found']}", seeds, r.get("gate", "not run"), r.get("clause", "not run")] + fl


def main() -> int:
    L = ["# M5a: the gentler still camera beside its bases", "",
         "Every row is one full check (`experiments/versions/check.py`): the clean photos, six noise copies against Current, the count gate, the flicker run "
         "(brightness 1 left out). The base rows are the stored runs of 2026-12-13 on the same noise copies.", "",
         "| version | noise | found, clean photos | noise copies PASS | count gate | flicker clause | steady barrels | flickering | edge moves | stray boxes that come and go | shown on/off | shown jumps |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    detail = []
    for noise in ("cal", "old"):
        d = MINE / f"versions_{noise}"
        for name in sorted(p.name for p in d.iterdir()) if d.exists() else []:
            mine = load(d / name)
            base_name = next((b for b in BASES if name.startswith(b)), None)
            if mine is None or base_name is None:
                continue
            base = load(BASE / f"versions_{noise}" / BASES[base_name])
            L.append(f"| {base_name} (the base, stored) | {NOISE[noise]} | " + " | ".join(cells(base)) + " |")
            L.append(f"| **{name}** | {NOISE[noise]} | " + " | ".join(cells(mine)) + " |")
            detail += ["", f"## {name}, {NOISE[noise]} noise: each noise copy beside the base", "",
                       "| noise copy | base: verdict, found, boxes off a barrel, cluttered-empty | this version: verdict, found, boxes off a barrel, cluttered-empty | places where found differs (base -> this version) |", "|---|---|---|---|"]
            for b, m in zip(base["judge"]["noise"], mine["judge"]["noise"]):
                pl = [f"{p} {bv[1]} -> {m['places'][p][1]}" for p, bv in b["places"].items() if bv[1] != m["places"][p][1]]
                detail.append(f"| {m['seed']} | {b['verdict']}, {b['found']}, {b['extra']}, {b['cluttered_empty']} | {m['verdict']}, {m['found']}, {m['extra']}, {m['cluttered_empty']} | {'; '.join(pl) or 'none'} |")
                if m["verdict"] == "FAIL":
                    detail.append(f"| | | reason: {m['reason']} | |")
            bc, mc = base["judge"]["clean"], mine["judge"]["clean"]
            detail += ["", f"Clean photos: base found {bc['found']}, boxes off a barrel {bc['extra']}, clean-empty {bc['clean_empty']}, cluttered-empty {bc['cluttered_empty']}; "
                       f"this version {mc['found']}, {mc['extra']}, {mc['clean_empty']}, {mc['cluttered_empty']}."]
            if mine.get("clause_text"):
                detail.append(f"Flicker clause, this version: {mine['clause_text']} Base: {base.get('clause_text', '')}")
    text = "\n".join(L + detail) + "\n"
    extra = MINE / "compare_notes.md"
    if extra.exists():
        text += "\n" + extra.read_text()
    (MINE / "compare.md").write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
