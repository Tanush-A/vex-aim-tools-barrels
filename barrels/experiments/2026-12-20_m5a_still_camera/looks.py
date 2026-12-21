#!/usr/bin/env python3
"""M5a, cheap looks at box level: which barrels does a version find or lose on given noise copies, beside a base?

    looks.py --base No-correction --cand 'No-correction+{"memory": "touch"}' --seeds 4 --places home_white --noise cal
             [--cand ...] [--stems a,b] [--jobs 1] [--quiet] [--json FILE]

A candidate is a registered version name, or NAME+JSON: the version NAME with ``still_gentle`` = JSON (a quick try
without a spec file). Replays check.py's own noise copies (seed s = the copies 2000 + s, 1000 + s, s; the newest is the
copy a version without the still camera reads). Always shown too: ``alone`` = the base reading the newest copy alone,
so the still camera does nothing.

Prints per place the barrels found (the strict rule, per frame, summed over the seeds) and the boxes that are not the
one box on their barrel, then every barrel whose reading differs from the base's. More than about 40 frames: run it
through the slot wrapper with --jobs 3. EXPERIMENT ONLY; train frames only."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

import cv2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "versions"))
import versions as V  # noqa: E402

from barrels import conditions as cnd, counting as ct, flicker as fk, judge as jg  # noqa: E402

_D: dict = {}
_CFG: dict = {}


def make(name: str):
    if "+" in name and name.split("+", 1)[1].lstrip().startswith("{"):
        base, rule = name.split("+", 1)
        return V.make(dict(V.spec(base), still_gentle=json.loads(rule)))
    return V.make(name)


def _init(names, seeds, noise):
    cv2.setNumThreads(1)
    _D.update({n: make(n) for n in names})
    _CFG.update(seeds=seeds, noise=noise, base=names[0])


def one(stem: str):
    f0 = jg.load_frame(stem)
    gts, clean = ct.load_gts([stem], None)
    rows = []
    for s in _CFG["seeds"]:
        new = fk.reshot(f0, s, stem, _CFG["noise"])
        row = {}
        for n, d in _D.items():
            if getattr(d, "still", None):
                out = list(d.still([fk.reshot(f0, 1000 * j + s, stem, _CFG["noise"]) for j in range(d.k - 1, 0, -1)] + [new]))
            else:
                out = list(d(new))
            row[n] = out
            if n == _CFG["base"]:
                row["alone"] = list(d.still([new])) if getattr(d, "still", None) else out
        rec = {}
        for n, out in row.items():
            fc = ct.classify_frame(stem, out, gts[stem], clean[stem])
            rec[n] = {"gt": list(fc.gt), "extra": fc.extra, "boxes": [(int(b.color), [int(v) for v in b.bbox], b.source) for b in out]}
        rows.append((s, rec))
    return stem, [(int(g.color), [int(v) for v in g.bbox]) for g in gts[stem]], rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="No-correction")
    ap.add_argument("--cand", action="append", default=[])
    ap.add_argument("--seeds", default="4")
    ap.add_argument("--places", default="home_white", help="comma list of places, or all")
    ap.add_argument("--stems", default="", help="only these frames (comma list, with or without 4A8B_)")
    ap.add_argument("--noise", default="cal")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--quiet", action="store_true", help="the tables only, not every barrel that differs")
    ap.add_argument("--json", default="", help="also write every reading to this file")
    a = ap.parse_args()
    seeds = [int(s) for s in a.seeds.split(",")]
    stems = sorted(jg.train_frames()[cnd.ORDINARY])
    place = {s: cnd.info(ct.condition_of(s)).place for s in stems}
    if a.places != "all":
        stems = [s for s in stems if place[s] in a.places.split(",")]
    if a.stems:
        want = {(x if x.startswith("4A8B_") else "4A8B_" + x) for x in a.stems.split(",")}
        stems = [s for s in stems if s in want]
    jg.require_train(stems)
    names = [a.base] + a.cand
    cols = [a.base, "alone"] + a.cand
    if a.jobs > 1:
        with Pool(a.jobs, initializer=_init, initargs=(names, seeds, a.noise)) as pool:
            res = list(pool.imap_unordered(one, stems, chunksize=1))
    else:
        _init(names, seeds, a.noise)
        res = [one(s) for s in stems]
    res.sort()
    found: dict = defaultdict(int)
    extra: dict = defaultdict(int)
    diff = []
    for stem, gts, rows in res:
        for s, rec in rows:
            for n in cols:
                found[place[stem], s, n] += sum(1 for x in rec[n]["gt"] if x == ct.FOUND)
                extra[place[stem], s, n] += rec[n]["extra"]
                if n != a.base:
                    for i, (x, y) in enumerate(zip(rec[a.base]["gt"], rec[n]["gt"])):
                        if x != y:
                            diff.append((stem, s, i, n, x, y, gts[i], rec[a.base]["boxes"], rec[n]["boxes"]))
    print(f"noise {a.noise}, seeds {seeds}, {len(stems)} frames; base {a.base}; alone = the base on the newest copy alone")
    print("\nbarrels found (strict rule, per frame) / boxes not the one box on their barrel\n")
    print("| place | seed | " + " | ".join(cols) + " |")
    print("|---|---|" + "---|" * len(cols))
    places = sorted({place[s] for s in stems})
    for p in places:
        for s in seeds:
            print(f"| {p} | {s} | " + " | ".join(f"{found[p, s, n]} / {extra[p, s, n]}" for n in cols) + " |")
    if len(places) > 1 or len(seeds) > 1:
        for s in seeds:
            print(f"| all | {s} | " + " | ".join(f"{sum(found[p, s, n] for p in places)} / {sum(extra[p, s, n] for p in places)}" for n in cols) + " |")
        print("| all | all | " + " | ".join(f"{sum(found[p, s, n] for p in places for s in seeds)} / {sum(extra[p, s, n] for p in places for s in seeds)}" for n in cols) + " |")
    print("\nbarrels that read differently from the base (gained = found here and not by the base; lost = the reverse)\n")
    print("| version | gained | lost | other changes |")
    print("|---|---|---|---|")
    for n in cols[1:]:
        g = sum(1 for d in diff if d[3] == n and d[5] == ct.FOUND)
        lo = sum(1 for d in diff if d[3] == n and d[4] == ct.FOUND)
        print(f"| {n} | {g} | {lo} | {sum(1 for d in diff if d[3] == n) - g - lo} |")
    if not a.quiet:
        print()
        for stem, s, i, n, x, y, g, bb, cb in diff:
            print(f"  {stem.replace('4A8B_', '')} seed {s} barrel #{i} (color {g[0]}, box {tuple(g[1])}): {a.base} {x} -> {n} {y}")
            print(f"      {a.base}: {[(c, tuple(b), src) for c, b, src in bb]}")
            print(f"      {n}: {[(c, tuple(b), src) for c, b, src in cb]}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps({"noise": a.noise, "seeds": seeds, "base": a.base, "cols": cols,
                                            "frames": [{"stem": st, "place": place[st], "gts": g, "rows": r} for st, g, r in res]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
