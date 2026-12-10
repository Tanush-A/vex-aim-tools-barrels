#!/usr/bin/env python3
"""Where does the add pass help? A DIAGNOSIS, no verdict (PREREG.md, part 2).

For a base version X and an add-only version built on it (for example ``R1`` and ``R1A``), on every train frame,
clean and on the six photo-noise seeds of the judge:

- the light numbers of the picture (``addonly.light``: exposure gain, color cast, warmth);
- the boxes the add passes added, and what each one is (the one box on a barrel = good; a second box, the wrong color,
  on nothing = stray);
- barrels found by X + A and not by X (strict rule), and the other way round (must be none);
- the test of part 1: every box of X is in the output unchanged, every other box is on no box of X.

    python where.py R1 R1A [--seeds 0-6] [--jobs 4]

Writes results/2026-12-09_r5_addonly/where_<added>.json (per frame and run) and where_<added>.md (by condition, by
place, by scene kind, and what a rule "correct only when the gain is at least G" would keep). Per frame counts, not
placements: the judge (check.py) gives the placement-weighted verdicts.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "results" / "2026-12-09_r5_addonly"
os.environ.setdefault("R5_MEMO", str(OUT / "_memo"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "versions"))
sys.path.insert(0, str(HERE.parent / "2026-12-03_flicker"))
import addonly as ao  # noqa: E402
import versions as V  # noqa: E402
import metric as M  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402

DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")
GOOD = (ct.FOUND, ct.OFF)
_D: dict = {}
_A: tuple = ()


def _init(base, added, seeds):
    global _D, _A
    _D = {"base": V.make(base), "added": V.make(added)}
    _A = (base, added, tuple(seeds))


def _one(stem):
    f0 = jg.load_frame(stem)
    t = jg.load_truth([stem])
    gts, clean = t.gts[stem], t.clean[stem]
    runs = []
    for s in _A[2]:
        f = f0 if s == 0 else M.noisy(f0, s, stem)
        bx, out = _D["base"](f), _D["added"](f)
        kept_ok = all(b in out for b in bx)
        rest = [o for o in out if o not in bx]
        free_ok = not any(ct.is_on(o, b) for o in rest for b in bx) and all(o.source.startswith("add:") for o in rest)
        cb = ct.classify_frame(stem, bx, gts, clean)
        ca = ct.classify_frame(stem, out, gts, clean)
        added = [{"color": o.color, "bbox": list(o.bbox), "source": o.source, "state": st} for o, st in zip(out, ca.boxes) if o in rest]
        runs.append({"seed": s, "light": ao.light(f.bgr), "kept_ok": kept_ok, "free_ok": free_ok,
                     "base_found": cb.n_gt(ct.FOUND), "found": ca.n_gt(ct.FOUND), "base_extra": cb.extra, "extra": ca.extra,
                     "gained": sum(1 for x, y in zip(cb.gt, ca.gt) if x != ct.FOUND and y == ct.FOUND),
                     "lost": sum(1 for x, y in zip(cb.gt, ca.gt) if x == ct.FOUND and y != ct.FOUND),
                     "newly_on": sum(1 for x, y in zip(cb.gt, ca.gt) if x == ct.MISSED and y != ct.MISSED),
                     "added": added})
    return {"stem": stem, "n_gt": len(gts), "empty": not gts, "clean": bool(clean), "condition": ct.condition_of(stem),
            "place": ct.place_of(stem), "scene": stem.split("_")[3], "runs": runs}


def scene_kind(s: str) -> str:
    return "occl" if s.startswith("occl") else s


def agg(rows: list, key, seeds_all: bool) -> dict:
    """Per group: frames, barrels, light, and per RUN means of gained / stray added (clean run, and mean of the noise seeds)."""
    out: dict = defaultdict(lambda: defaultdict(float))
    for r in rows:
        g = out[key(r)]
        g["frames"] += 1
        g["barrels"] += r["n_gt"]
        c = r["runs"][0]
        g["gain"] += c["light"]["gain"]; g["cast"] += c["light"]["cast"]; g["warm"] += c["light"]["warm"]
        g["base_found"] += c["base_found"]; g["found"] += c["found"]
        g["gained"] += c["gained"]; g["lost"] += c["lost"]; g["newly_on"] += c["newly_on"]
        g["stray"] += sum(1 for a in c["added"] if a["state"] not in GOOD)
        g["stray_empty"] += sum(1 for a in c["added"] if a["state"] not in GOOD) if r["empty"] else 0
        g["added"] += len(c["added"])
        noise = r["runs"][1:]
        if noise:
            g["n_gained"] += np.mean([x["gained"] for x in noise]); g["n_lost"] += np.mean([x["lost"] for x in noise])
            g["n_stray"] += np.mean([sum(1 for a in x["added"] if a["state"] not in GOOD) for x in noise])
            g["n_base_extra"] += np.mean([x["base_extra"] for x in noise])
        g["base_extra"] += c["base_extra"]
    return out


def table(title: str, groups: dict, order=None) -> list[str]:
    L = [f"### {title}", "",
         "| group | frames | barrels | gain | cast | warm | base found | gained (clean) | gained (noise mean) | stray added (clean) | stray added (noise mean) | of them on empty frames | base stray (clean) |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    keys = order or sorted(groups, key=lambda k: -groups[k]["gain"] / max(1, groups[k]["frames"]))
    for k in keys:
        g = groups[k]; n = max(1, g["frames"])
        L.append(f"| {k} | {int(g['frames'])} | {int(g['barrels'])} | {g['gain'] / n:.2f} | {g['cast'] / n:.2f} | {g['warm'] / n:+.2f} | {int(g['base_found'])} | "
                 f"{int(g['gained'])} | {g['n_gained']:.1f} | {int(g['stray'])} | {g['n_stray']:.1f} | {int(g['stray_empty'])} | {int(g['base_extra'])} |")
    L.append("")
    return L


def rule_table(rows: list, name: str, grid: list[float], lo_side: bool = True, scope=None) -> list[str]:
    """What "run the add pass only when <name> >= t" keeps: every run decides on its own picture's number."""
    rows = [r for r in rows if scope is None or scope(r)]
    L = [f"| rule | frames corrected (clean) | gained (clean) | stray added (clean) | gained (noise mean) | stray added (noise mean) |", "|---|---|---|---|---|---|"]
    for t in grid:
        on = lambda x: (x["light"][name] >= t) if lo_side else (x["light"][name] <= t)
        nfr = sum(1 for r in rows if on(r["runs"][0]))
        g0 = sum(r["runs"][0]["gained"] for r in rows if on(r["runs"][0]))
        s0 = sum(sum(1 for a in r["runs"][0]["added"] if a["state"] not in GOOD) for r in rows if on(r["runs"][0]))
        ns = max(1, len(rows[0]["runs"]) - 1)
        gn = sum(x["gained"] for r in rows for x in r["runs"][1:] if on(x)) / ns
        sn = sum(sum(1 for a in x["added"] if a["state"] not in GOOD) for r in rows for x in r["runs"][1:] if on(x)) / ns
        L.append(f"| {name} {'>=' if lo_side else '<='} {t:g} | {nfr} of {len(rows)} | {g0} | {s0} | {gn:.1f} | {sn:.1f} |")
    L.append("")
    return L


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("added")
    ap.add_argument("--seeds", default="0-6")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    lo, _, hi = a.seeds.partition("-")
    seeds = list(range(int(lo), int(hi or lo) + 1))
    assert seeds[0] == 0, "the clean run (seed 0) comes first"
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    with Pool(a.jobs, initializer=_init, initargs=(a.base, a.added, seeds)) as pool:
        rows = sorted(pool.imap_unordered(_one, stems, chunksize=4), key=lambda r: r["stem"])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"where_{a.added}.json").write_text(json.dumps({"base": a.base, "added": a.added, "seeds": seeds, "frames": rows}, default=float))
    n_runs = sum(len(r["runs"]) for r in rows)
    kept = sum(x["kept_ok"] for r in rows for x in r["runs"]); free = sum(x["free_ok"] for r in rows for x in r["runs"])
    lost = sum(x["lost"] for r in rows for x in r["runs"])
    L = [f"# Where the add pass helps: {a.added} against {a.base}", "", V.load()[a.added].get("note", ""), "",
         f"Diagnosis only. {len(rows)} train frames, runs: clean + noise seeds {seeds[1:]}. Counts are per frame (a barrel once per light), not placements.", "",
         f"**The test of part 1:** every box of {a.base} is in the output unchanged in {kept} of {n_runs} runs; every added box is on no box of {a.base} in {free} of {n_runs} runs; "
         f"barrels found by {a.base} and not by {a.added}: {lost}.", ""]
    scope = [r for r in rows if not any(d in r["stem"] for d in DIM1)]
    for title, rr in (("every train frame", rows), ("brightness 1 left out", scope)):
        g = agg(rr, lambda r: "all", True)["all"]
        L += [f"**Totals, {title}:** {int(g['frames'])} frames, {int(g['barrels'])} barrels; found {int(g['base_found'])} -> {int(g['found'])} (clean); gained {int(g['gained'])} clean, "
              f"{g['n_gained']:.1f} mean of the noise seeds; boxes added {int(g['added'])} (clean), stray among them {int(g['stray'])} clean, {g['n_stray']:.1f} noise mean, "
              f"{int(g['stray_empty'])} on empty frames (clean); the base's own stray boxes {int(g['base_extra'])} clean, {g['n_base_extra']:.1f} noise mean.", ""]
    L += table("By condition (light and table), darkest first", agg(rows, lambda r: r["condition"], True))
    L += table("By place", agg(rows, lambda r: r["place"], True))
    L += table("By scene kind", agg(rows, lambda r: scene_kind(r["scene"]), True))
    L += ["### What a rule would keep (every train frame)", ""]
    L += rule_table(rows, "gain", [1.0, 1.05, 1.1, 1.2, 1.3, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0])
    L += rule_table(rows, "gain", [4.0, 3.9, 3.5, 3.0, 2.5, 2.0, 1.5], lo_side=False)
    L += rule_table(rows, "cast", [1.0, 1.02, 1.05, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5])
    L += ["### What a rule would keep (brightness 1 left out)", ""]
    L += rule_table(scope, "gain", [1.0, 1.05, 1.1, 1.2, 1.3, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0])
    L += rule_table(scope, "cast", [1.0, 1.02, 1.05, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5])
    L += ["### Every stray box the add pass adds on the clean frames", "", "| frame | gain | cast | color | box | what it is | from |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        c = r["runs"][0]
        for x in c["added"]:
            if x["state"] not in GOOD:
                L.append(f"| {r['stem']}{' (empty, clean)' if r['empty'] and r['clean'] else ' (empty, clutter)' if r['empty'] else ''} | {c['light']['gain']:.2f} | {c['light']['cast']:.2f} | "
                         f"{'orange' if x['color'] == 1 else 'blue'} | {x['bbox']} | {x['state']} | {x['source']} |")
    L += ["", "### Per frame, the frames where the add pass changes anything (clean run; noise: mean of the seeds)", "",
          "| frame | barrels | gain | cast | warm | base found | gained | stray added | gained (noise) | stray added (noise) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        c = r["runs"][0]
        s0 = sum(1 for x in c["added"] if x["state"] not in GOOD)
        gn = float(np.mean([x["gained"] for x in r["runs"][1:]])) if len(r["runs"]) > 1 else 0.0
        sn = float(np.mean([sum(1 for q in x["added"] if q["state"] not in GOOD) for x in r["runs"][1:]])) if len(r["runs"]) > 1 else 0.0
        if c["gained"] or s0 or gn or sn:
            L.append(f"| {r['stem']} | {r['n_gt']} | {c['light']['gain']:.2f} | {c['light']['cast']:.2f} | {c['light']['warm']:+.2f} | {c['base_found']} | {c['gained']} | {s0} | {gn:.1f} | {sn:.1f} |")
    (OUT / f"where_{a.added}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:14]))
    print(f"... written to {OUT / f'where_{a.added}.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
