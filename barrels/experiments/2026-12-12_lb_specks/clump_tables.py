#!/usr/bin/env python3
"""Step 1 tables (reads clumps.py's output; measuring only): stage 12's boxes and clumps by what they end as.

    python clump_tables.py C1s [--noise cal]  > results/2026-12-12_lb_specks/clumps_<noise>/<name>.md

A stage 12 box's MAIN CLUMP is the clump with the most pixels inside the box. Measures of a clump:

- ``core``: the side of the largest square painted in full by stage 12 (``core_u``: with the paint already there);
- ``S``, ``W``, ``H``: stripe height, width and height of the smallest barrel that can hold the clump (base at the
  clump's bottom row);
- ``core / S``; the clump's width against ``Wmax`` and height against ``Hmax``, the LARGEST barrel that can hold it
  (lid at the clump's top row); ``area / (W x H)``; painted share of its own box (``extent``) and of its convex hull.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from barrels import counting as ct, geometry as geo  # noqa: E402

R = ROOT / "results" / "2026-12-12_lb_specks"
CAM = geo.AIM_4A8B6118_BOXFIT
SCENES = json.loads((ROOT / "results" / "2026-12-09_noise_calib" / "scenes.json").read_text())
NAMES = {"A": "on a barrel only stage 12 finds", "B": "in a stray box", "C": "second / wrong color on a barrel", "R": "in a box the guard refused",
         "G": "no box, on a barrel found anyway", "M": "no box, on a missed barrel", "X": "no box, on nothing"}


class B:
    def __init__(self, bb):
        self.bbox = tuple(bb)


def largest_barrel(y0: float) -> tuple[float, float]:
    """(width, height) of the barrel whose lid's far edge is at row ``y0``: the largest barrel that can hold a clump
    whose top row is y0. Zeros at or above the horizon."""
    try:
        br = CAM.bottom_row_from_top_row(float(y0))
    except ValueError:                      # a lid that low: the barrel is nearer than the camera can stand; no bound
        return float("inf"), float("inf")
    if not np.isfinite(br):
        return 0.0, 0.0
    return CAM.expected_barrel_width_px(bottom_row=br), CAM.expected_barrel_height_px(bottom_row=br)


def clump(row, ix) -> dict:
    c = {k: row[i] for k, i in ix.items()}
    c["id"], c["fate"], c["ref"] = row[0], row[1], row[2]
    c["w"], c["h"] = c["x1"] - c["x0"], c["y1"] - c["y0"]
    c["Wmax"], c["Hmax"] = largest_barrel(c["y0"])
    return c


def q(v, ps=(10, 25, 50, 75, 90)) -> str:
    if not len(v):
        return "-"
    return " / ".join(f"{x:.2f}" for x in np.percentile(np.asarray(v, float), ps, method="nearest"))   # nearest: inf stays inf (top at the horizon)


def ratio(a, b) -> float:
    return a / b if b > 0 else float("inf")


SUFFIX = ""


def load(name, noise):
    J = json.loads((R / f"clumps_{noise}{SUFFIX}" / f"{name}.json").read_text())
    return J, {c: i + 3 for i, c in enumerate(J["cols"])}


def boxes_of(J, ix):
    """Every stage 12 box (added or refused) of every run, with its main clump and where it is."""
    out = []
    for stem, rec in J["frames"].items():
        for r, run in enumerate(rec["runs"]):
            if "s12" not in run:
                continue
            cl = {row[0]: clump(row, ix) for row in run["clumps"]}
            for b in run["s12"]:
                main = max(b["clumps"], key=lambda t: t[1], default=None)
                m = cl.get(main[0]) if main else None
                gt = None
                if b["fate"] == "A":
                    on = [(ct.on_share(tuple(b["bbox"]), tuple(g[1])), gi) for gi, g in enumerate(run["gt"]) if g[0] == b["color"]]
                    gt = max(on)[1] if on else None
                out.append({"stem": stem, "run": r, "n": rec["n"], "box": b, "main": m, "main_in": main[1] if main else 0, "gt": gt,
                            "clumps": [(cl.get(j), n_in) for j, n_in in b["clumps"]]})
    return out


def distinct(rows, key):
    """Group boxes over the runs of a frame: strays as ``flicker.stray_runs`` (same color, on the first seen), barrels
    by label index. Returns groups: list of (stem, n_runs_total, [rows])."""
    groups = []
    by = defaultdict(list)
    for x in rows:
        by[x["stem"]].append(x)
    for stem, xs in by.items():
        g: list = []
        for x in sorted(xs, key=lambda t: t["run"]):
            if key == "gt":
                for first, lst in g:
                    if first["gt"] == x["gt"]:
                        lst.append(x)
                        break
                else:
                    g.append((x, [x]))
            else:
                for first, lst in g:
                    if first["box"].get("color") == x["box"].get("color") and ct.is_on(B(first["box"]["bbox"]), B(x["box"]["bbox"])):
                        lst.append(x)
                        break
                else:
                    g.append((x, [x]))
        groups += [(stem, x["n"], lst) for x, lst in g]
    return groups


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--suffix", default="", help="read clumps_<noise><suffix>/ (a smoke run)")
    ap.add_argument("--md", action="store_true", help="also write clumps_<noise>/<name>.md")
    a = ap.parse_args()
    global SUFFIX
    SUFFIX = a.suffix
    J, ix = load(a.name, a.noise)
    bx = boxes_of(J, ix)
    L = [f"# Stage 12's clumps and boxes, {a.name}, noise {a.noise} (gated train frames; run 0 = the clean photo, runs 1-10 re-shots)", "",
         f"Stray counts equal the stored flicker run: {J['same_as_stored']}.", ""]
    add = [x for x in bx if x["box"]["kind"] == "added"]
    L += ["## Boxes stage 12 added, by what they end as", "", "| | clean photo (run 0) | re-shots (runs 1-10), boxes | distinct over the 11 runs | of them not in every run |", "|---|---:|---:|---:|---:|"]
    for f, key in (("A", "gt"), ("B", "box"), ("C", "box")):
        rows = [x for x in add if x["box"]["fate"] == f]
        g = distinct(rows, key)
        blink = sum(1 for _, n, lst in g if len({x["run"] for x in lst}) < n)
        L.append(f"| {NAMES[f]} | {sum(1 for x in rows if x['run'] == 0)} | {sum(1 for x in rows if x['run'] > 0)} | {len(g)} | {blink} |")
    L += ["", "By place (boxes over all 11 runs / distinct):", "", "| place | scene | barrel only stage 12 finds | stray |", "|---|---|---:|---:|"]
    pa = Counter(); pd = Counter()
    for f, key in (("A", "gt"), ("B", "box")):
        rows = [x for x in add if x["box"]["fate"] == f]
        for x in rows:
            pa[(ct.place_of(x["stem"]), SCENES[x["stem"]]["scene"], f)] += 1
        for stem, n, lst in distinct(rows, key):
            pd[(ct.place_of(stem), SCENES[stem]["scene"], f)] += 1
    for p, sc in sorted({k[:2] for k in pa}):
        L.append(f"| {p} | {sc} | {pa[(p, sc, 'A')]} / {pd[(p, sc, 'A')]} | {pa[(p, sc, 'B')]} / {pd[(p, sc, 'B')]} |")
    L += ["", "## The main clump of each added box (percentiles 10 / 25 / 50 / 75 / 90 over boxes)", "",
          "| what it ends as | boxes | core, px | core / S | core_u / S | new paint share of the box | paint share of the box | clump width / Wmax | clump height / Hmax | clump area / (W x H) | extent | area / hull | clumps in the box |",
          "|---|---:|---|---|---|---|---|---|---|---|---|---|---|"]
    for f in ("A", "B", "C"):
        rows = [x for x in add if x["box"]["fate"] == f and x["main"] is not None]
        m = [x["main"] for x in rows]
        L.append(f"| {NAMES[f]} | {len(rows)} | {q([c['core'] for c in m])} | {q([ratio(c['core'], c['S']) for c in m])} | {q([ratio(c['core_u'], c['S']) for c in m])} | "
                 f"{q([x['box']['fill_new'] for x in rows])} | {q([x['box']['fill_all'] for x in rows])} | {q([ratio(c['w'], c['Wmax']) for c in m])} | "
                 f"{q([ratio(c['h'], c['Hmax']) for c in m])} | {q([ratio(c['area'], c['W'] * c['H']) for c in m])} | {q([c['area'] / (c['w'] * c['h']) for c in m])} | "
                 f"{q([c['area'] / c['hull'] for c in m])} | {q([len(x['clumps']) for x in rows])} |")
    L += ["", "## Every clump of stage 12's paint, by what it ends as", "",
          "| what it ends as | clumps | pixels | core 1 | core 2 | core 3 | core 4-5 | core 6+ | core / S under 0.5 | 0.5 to 1 | 1 and over |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    tall = defaultdict(lambda: Counter())
    for rec in J["frames"].values():
        for run in rec["runs"]:
            for row in run.get("clumps", []):
                c = clump(row, ix)
                t = tall[c["fate"]]
                t["n"] += 1
                t["px"] += c["area"]
                co = c["core"]
                t["c1" if co <= 1 else "c2" if co == 2 else "c3" if co == 3 else "c45" if co <= 5 else "c6"] += 1
                rs = ratio(co, c["S"])
                t["r0" if rs < 0.5 else "r1" if rs < 1 else "r2"] += 1
            for k, n in run.get("small", {}).items():
                t = tall["X"]
                t["n"] += n
                t["px"] += n * int(k)
                t["c1"] += n            # fewer than 4 pixels: no 2 x 2 square
                t["small"] += n
    for f in "ABCRGMX":
        t = tall[f]
        if not t["n"]:
            continue
        rs = (f"{t['r0']} | {t['r1']} | {t['r2']}" if f != "X" else f"{t['r0']} (+{t['small']} under 4 px) | {t['r1']} | {t['r2']}")
        L.append(f"| {NAMES[f]} | {t['n']} | {int(t['px'])} | {t['c1']} | {t['c2']} | {t['c3']} | {t['c45']} | {t['c6']} | {rs} |")
    head = "core / S per run | core_u / S, min / median / max | width / Wmax | height / Hmax | new paint share of the box | paint share of the box |"
    for title, f, key in (("Every distinct barrel only stage 12 finds (main clump of its box, per run)", "A", "gt"), ("Every distinct stray box of stage 12", "B", "box")):
        L += ["", f"## {title}", "", "| frame | scene | runs | box (first) | " + head, "|---|---|---|---|---|---|---|---|---|---|"]
        for stem, n, lst in sorted(distinct([x for x in add if x["box"]["fate"] == f], key), key=lambda t: t[0]):
            m = [x for x in lst if x["main"] is not None]
            L.append(f"| {stem} | {SCENES[stem]['scene']} | {sorted({x['run'] for x in lst})} | {lst[0]['box']['bbox']} | "
                     f"{' '.join(f'{ratio(x['main']['core'], x['main']['S']):.1f}' for x in m)} | {q([ratio(x['main']['core_u'], x['main']['S']) for x in m], (0, 50, 100))} | "
                     f"{q([ratio(x['main']['w'], x['main']['Wmax']) for x in m], (0, 50, 100))} | "
                     f"{q([ratio(x['main']['h'], x['main']['Hmax']) for x in m], (0, 50, 100))} | {q([x['box']['fill_new'] for x in lst], (0, 50, 100))} | "
                     f"{q([x['box']['fill_all'] for x in lst], (0, 50, 100))} |")
    print("\n".join(L))
    if a.md:
        (R / f"clumps_{a.noise}{SUFFIX}" / f"{a.name}.md").write_text("\n".join(L) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
