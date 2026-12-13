#!/usr/bin/env python3
"""The tables of the ENTRY: each judged version against today and against its own base, under both noises (reads
check.py's outputs and the census; runs no detector).

    python compare.py C1s_solid:C1s N10S1_solid:N10S1 [...]  > results/2026-12-12_lb_specks/compare.md

A version's results are in results/2026-12-12_lb_specks/versions_<noise>/<name>/ (against today, gate, flicker) and
vs_<base>_<noise>/<name>/ (against its base). The bases' own checks are the stored ones: results/versions/<base>/ (old
noise) and results/2026-12-09_noise_calib/versions_cal/<base>/. Stage 12's share of the stray boxes that come and go:
census_<noise>/<name>.json here (``census_run.py``), for C1s the census of 2026-12-10_c1s_strays.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
from barrels import counting as ct, flicker as fk  # noqa: E402

R = ROOT / "results" / "2026-12-12_lb_specks"
NC = ROOT / "results" / "2026-12-09_noise_calib"
STRAYS = ROOT / "results" / "2026-12-10_c1s_strays"
SCENES = json.loads((NC / "scenes.json").read_text())
STORED = ("C1s", "N10S1")


def vdir(name: str, noise: str) -> Path:
    mine = R / f"versions_{noise}" / name
    if name in STORED and not (mine / "judge_vs_today.json").exists():      # a base run again here (same code) is read first
        if noise == "cal":
            return NC / "versions_cal" / name
        old = NC / "versions_old" / name        # the old-noise runs of 2026-12-09 (with the flicker gate's measures)
        return old if (old / "judge_vs_today.json").exists() else ROOT / "results" / "versions" / name
    return mine


def census_path(name: str, noise: str) -> Path | None:
    for p in (R / f"census_{noise}" / f"{name}.json", STRAYS / f"census_{noise}" / f"{name}.json"):
        if p.exists():
            return p
    return None


class _B:
    def __init__(self, color, bb, source):
        self.color, self.bbox, self.source = color, tuple(bb), source


def _from_clumps(name: str, noise: str) -> str:
    """The same count from the measuring step's record (clumps.py keeps every box of every run with its step and
    state): the grouping of ``flicker.stray_runs`` (same color, on the first box seen)."""
    p = R / f"clumps_{noise}" / f"{name}.json"
    if not p.exists():
        return "?" if name in STORED else "not measured"
    n12 = 0
    for rec in json.loads(p.read_text())["frames"].values():
        groups: list = []
        for r, run in enumerate(rec["runs"]):
            for color, bb, source, state in run["boxes"]:
                if state != "N":
                    continue
                b = _B(color, bb, source)
                for g in groups:
                    if g[0].color == b.color and ct.is_on(g[0], b):
                        g[1].add(r)
                        g[2].add(source)
                        break
                else:
                    groups.append((b, {r}, {source}))
        n12 += sum(1 for _, runs, src in groups if len(runs) < rec["n"] and "stage12" in src)
    return str(n12)


def s12_blinking(name: str, noise: str) -> str:
    """Of the version's stray boxes that come and go (gated frames), those stage 12 drew in at least one run."""
    p = census_path(name, noise)
    if p is None:
        return _from_clumps(name, noise)
    fr = json.loads(p.read_text())["frames"]
    return str(sum(1 for r in fr.values() for g in r["strays"] if len(g["runs"]) < r["n"] and any(b[2] == "stage12" for b in g["boxes"])))


def boxes_differ(name: str, base: str, noise: str) -> str:
    pa, pb = vdir(base, noise) / "boxes.json", vdir(name, noise) / "boxes.json"
    if not (pa.exists() and pb.exists()):
        return "?"
    a, b = json.loads(pa.read_text()), json.loads(pb.read_text())
    key = lambda v: sorted((x[0], tuple(x[1])) for x in v)      # noqa: E731
    diff = [s for s in a if key(a[s]) != key(b.get(s, []))]
    return "identical" if not diff else f"{len(diff)} frames differ"


def gate_line(name: str, noise: str) -> tuple[str, str]:
    p = vdir(name, noise) / "gate.md"
    if not p.exists():
        return "?", "?"
    t = p.read_text()
    counts = "PASS" if "RESULT: PASS" in t else ("FAIL" if "RESULT: FAIL" in t else "?")
    fl = [l.strip()[len("FLICKER: "):] for l in t.splitlines() if l.strip().startswith("FLICKER:")]
    return counts, (fl[-1].split(".")[0] + (" (" + fl[-1].split("(")[-1] if "(" in fl[-1] else "") if fl else "?")


def flick(name: str, noise: str) -> dict | None:
    if name == "today":
        p = (NC / "baseline_cal" / "flicker.json") if noise == "cal" else fk.FLICKER_PATH
        frames = fk.load_baseline(p)["frames"]
    else:
        p = vdir(name, noise) / "flicker.json"
        if not p.exists():
            return None
        js = json.loads(p.read_text())
        if "snapshot" not in js:        # a run stored before the flicker gate (2026-12-04): other measures, not comparable
            return None
        frames = js["snapshot"]["frames"]
    fr = [r for r in frames if fk.is_gated(r["stem"])]
    s = fk.summarize(fr)
    s["split"] = {k: fk.summarize([r for r in fr if SCENES[r["stem"]]["scene"] == k])["strays_blinking"] for k in ("bright", "dim")}
    return s


def fmt(v: float) -> str:
    return f"{v:g}"


def row(name: str, base: str | None, noise: str) -> str | None:
    d = vdir(name, noise)
    if not (d / "judge_vs_today.json").exists():
        return None
    j = json.loads((d / "judge_vs_today.json").read_text())
    seeds = j["noise"]
    ok = sum(1 for s in seeds if s["verdict"] == "PASS")
    fail = sum(1 for s in seeds if s["verdict"] == "FAIL")
    dd = [s["d_found"] for s in seeds]
    black = f"{fmt(j['clean']['places']['home_black'][1])} / {' '.join(fmt(s['places']['home_black'][1]) for s in seeds)}"
    vb = "-"
    if base:
        p = R / f"vs_{base}_{noise}" / name / f"judge_vs_{base}.json"
        if p.exists():
            jb = json.loads(p.read_text())
            v = [s["verdict"] for s in jb["noise"]]
            db = [s["d_found"] for s in jb["noise"]]
            vb = (f"clean {jb['clean']['verdict']} ({jb['clean']['d_found']:+.2f}); seeds {v.count('PASS')} PASS, {v.count('NO CLEAR DIFFERENCE')} no clear difference, "
                  f"{v.count('FAIL')} FAIL ({min(db):+.2f} .. {max(db):+.2f})")
        else:
            # the compute triage of 2026-12-13: the seed runs against the base were not made. The clean-photo judge
            # against the base (check.py --clean) and, side by side, the two runs against today on the same re-shots.
            parts = []
            pc = R / f"clean_vs_{base}" / name / f"judge_vs_{base}.json"
            if pc.exists():
                jc = json.loads(pc.read_text())["clean"]
                parts.append(f"clean {jc['verdict']} ({jc['d_found']:+.2f}; gained / lost {jc['gained']} / {jc['lost']})")
            pb = vdir(base, noise) / "judge_vs_today.json"
            if pb.exists():
                sb = {x["seed"]: x for x in json.loads(pb.read_text())["noise"]}
                df, worst = [], (0.0, "")
                for x in seeds:
                    y = sb.get(x["seed"])
                    if y is None:
                        continue
                    df.append(x["found"] - y["found"])
                    for pl_, (_, v) in x["places"].items():
                        dp = v - y["places"][pl_][1]
                        if dp < worst[0]:
                            worst = (dp, f"{pl_}, seed {x['seed']}")
                if df:
                    parts.append(f"seeds side by side (no verdict): found {min(df):+.2f} .. {max(df):+.2f}; worst place {worst[0]:+.2f}" + (f" ({worst[1]})" if worst[1] else ""))
            vb = "; ".join(parts) if parts else "?"
    s = flick(name, noise)
    g = gate_line(name, noise)
    empty = max([j["clean"]["clean_empty"]] + [x["clean_empty"] for x in seeds] + ([s["clean_empty"]] if s else []))
    fl = (f"{s['strays_blinking']} ({s['split']['bright']} / {s['split']['dim']}) | {s12_blinking(name, noise)} | {s['shown_unsteady']} of {s['shown_barrels']} | "
          f"{s['steady']} | {s['flickering']} of {s['ever_found']} ({100 * s['share']:.1f} %)") if s else "? | ? | ? | ? | ?"
    same = boxes_differ(name, base, noise) if base else "-"
    return (f"| {name} | {noise} | {j['clean']['found']} ({j['clean']['verdict']}) | {black} | {ok} PASS, {fail} FAIL ({min(dd):+.2f} .. {max(dd):+.2f}) | {vb} | "
            f"{g[0]} | {g[1]} | {fl} | {empty} | {same} |")


def today_row(noise: str) -> str:
    s = flick("today", noise)
    j = json.loads((vdir("C1s", noise) / "judge_vs_today.json").read_text())
    black = f"{fmt(j['clean']['places']['home_black'][0])} / {' '.join(fmt(x['places']['home_black'][0]) for x in j['noise'])}"
    return (f"| today | {noise} | {j['clean']['base_found']} | {black} | | | | | {s['strays_blinking']} ({s['split']['bright']} / {s['split']['dim']}) | 0 | "
            f"{s['shown_unsteady']} of {s['shown_barrels']} | {s['steady']} | {s['flickering']} of {s['ever_found']} ({100 * s['share']:.1f} %) | {s['clean_empty']} | - |")


def main() -> int:
    out = [a[len("--out="):] for a in sys.argv[1:] if a.startswith("--out=")]      # --out=PATH: also write the table there
    pairs = [a.split(":") for a in sys.argv[1:] if not a.startswith("--")]
    L = ["# L-b: stage 12's specks. Every judged version against today and against its own base, both noises", "",
         "Found = placements of 219 on the clean train photos. Black table = found of 26 there: the clean photo / each of the six noise seeds.",
         "Stray boxes that come and go: on the gated train frames, 11 runs each (bright / dim scenes); margin against today +6 (old noise), +11 (camera-matched).", ""]
    for noise in ("old", "cal"):
        L += [f"## noise {noise}" + (" (camera-matched)" if noise == "cal" else " (the judge's)"), "",
              "| version | noise | found, clean (verdict vs today) | black table: clean / seeds | seeds vs today | against its own base | count gate | flicker clause | "
              "stray boxes that come and go (bright / dim) | of them stage 12's | shown box goes on or off | steady | flickering | boxes on a clean empty frame, any run | clean boxes vs its base |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|", today_row(noise)]
        seen = set()
        for name, base in pairs:
            for n, b in ((base, None), (name, base)):
                if n in seen:
                    continue
                seen.add(n)
                r = row(n, b, noise)
                if r:
                    while "| ? |" in r:             # a check that was not run (the compute triage of 2026-12-13)
                        r = r.replace("| ? |", "| not run |")
                    L.append(r)
        L.append("")
    print("\n".join(L))
    for p in out:
        Path(p).write_text("\n".join(L) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
