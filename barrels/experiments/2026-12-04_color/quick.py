"""Quick judge of arms on the clean train frames (no noise seeds): the standard pass rule against today
(``judge.compare``), plus per-frame counts by group: normal light, harsh light, the three dimmest wood sets (not a
target, 2026-12-04). Saves every arm's boxes for galleries.

    python barrels/experiments/2026-12-04_color/quick.py O16 O20 B95 [--jobs 9] [--tag name]
Writes results/2026-12-04_color/quick_<arm>.json and boxes_<arm>.json. Measuring only."""
from __future__ import annotations

import argparse, json, sys, time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import arms as A  # noqa: E402

from barrels import conditions as cnd, counting as ct, judge as jg  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "results" / "2026-12-04_color"
NORMAL = {"window_light", "campus_light", "window_abpwhite", "both_abpgray", "window_glass"}
DIM1 = {"lampcool1_wood", "lampmid1_wood", "lampwarm1_wood"}
_D: dict = {}
_T: dict = {}


def group(stem):
    c = next(iter(ct.group_stems([stem], "condition")))
    return "normal" if c in NORMAL else "dim1" if c in DIM1 else "harsh"


def _init(names):
    global _D
    _D = {n: A.make(n) for n in names}


def _one(stem):
    f = jg.load_frame(stem)
    out, tm = {}, {}
    for n, d in _D.items():
        t = time.perf_counter()
        out[n] = list(d(f))
        tm[n] = time.perf_counter() - t
    return stem, out, tm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arms", nargs="+")
    ap.add_argument("--jobs", type=int, default=9)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    frames = jg.train_frames()
    stems = frames[cnd.ORDINARY]
    truth = jg.load_truth(stems)
    names = ["base"] + [x for x in a.arms if x != "base"]
    runs = {n: jg.Run(n) for n in names}
    times = {n: [] for n in names}
    with Pool(a.jobs, initializer=_init, initargs=(names,)) as pool:
        for stem, out, tm in pool.imap_unordered(_one, stems, chunksize=2):
            for n, preds in out.items():
                runs[n].boxes[stem] = preds
                runs[n].counts[stem] = ct.classify_frame(stem, preds, truth.gts[stem], truth.clean[stem])
                times[n].append(tm[n])
    print(f"{'arm':10s} {'verdict':8s} {'found':>7s} {'d':>6s} {'g/l':>6s} {'stray':>6s} | normal f/n wrong | harsh f/n wrong | dim1 f/n | ms")
    for n in names:
        j = jg.compare(runs["base"], runs[n], frames, truth)
        b, c = j.total
        g = sum(1 for x in j.changes if x.judged and x.kind == "gained"); l = sum(1 for x in j.changes if x.judged and x.kind == "lost")
        grp = {}
        for s in stems:
            fc = runs[n].counts[s]; k = grp.setdefault(group(s), [0, 0, 0])
            k[0] += fc.n_gt("found"); k[1] += len(fc.gt); k[2] += fc.extra
        ms = 1000 * sum(times[n]) / len(times[n])
        print(f"{n:10s} {j.result:8s} {c.found_w:7.2f} {c.found_w - b.found_w:+6.2f} {g:>3d}/{l:<2d} {c.extra_w:6.2f} | {grp['normal'][0]:3d}/{grp['normal'][1]} {grp['normal'][2]:2d} | {grp['harsh'][0]:3d}/{grp['harsh'][1]} {grp['harsh'][2]:2d} | {grp['dim1'][0]:2d}/{grp['dim1'][1]} | {ms:.0f}"
              + ("" if j.result != "FAIL" else f"   ({j.verdict.reason[:120]})"))
        (OUT / f"quick_{n}.json").write_text(json.dumps({"verdict": j.result, "found": c.found_w, "d": c.found_w - b.found_w, "gained": g, "lost": l,
                                                          "extra": c.extra_w, "groups": grp, "ms": ms, "reason": j.verdict.reason,
                                                          "places": {p: round(cc.found_w - bb.found_w, 2) for p, (bb, cc) in j.places.items()}}, indent=1))
        (OUT / f"boxes_{n}.json").write_text(json.dumps({s: [[bx.color, list(bx.bbox), getattr(bx, "source", "")] for bx in runs[n].boxes[s]] for s in stems}))


if __name__ == "__main__":
    main()
