#!/usr/bin/env python3
"""The margins of the flicker clause (plan: PREREG.md in this folder, written before the run).

How far do today's own flicker numbers move under changes that mean nothing? Each such change ("neighbour") is run as
a full replay (every train frame played as 11 frames, ``barrels.flicker``) and compared with today on seeds 1..10.

The plan that was run (``--plan reduced``, PREREG amendment 1: the full plan is about four hours on the shared laptop):

- S  today's detector on other seeds (11..20, 21..30, 31..40);
- J  the joint moves ``check01..08`` of experiments/2026-12-01_noise_contrast: several of the 24 color and contrast
     numbers moved one step at once;
- C  check only: the joint moves ``check09..12``, and seeds 41..50, 51..60.

The plan as first registered (``--plan full``): S; A the color model one number one step (14); D the contrast stage one
number one step (20); C check only: the 12 joint moves and the two seed sets.

A margin = the largest change in the bad direction among the margin sets (S and J, or S, A and D) on the gated frames,
never less than one barrel (rule 1); widened with C when more of its neighbours fail under those margins than allowed
(rule 2: 1 of 6, or 2 of 14). Rule 3: the detector rebuilt from the default numbers gives exactly
``pipeline.detect_frame``'s records, and today is 60 flickering of 391 ever found on all frames (the old yardstick).

    python barrels/experiments/2026-12-09_flicker_gate/margins.py [--plan reduced|full] [--jobs 4] [--write] [--limit N]

Writes results/2026-12-09_flicker_gate/summary.md and noise.json (``_full`` added for the full plan); --write stores
results/baseline/flicker_margins.json. Each frame's records are cached in results/2026-12-09_flicker_gate/cache/ (not
committed), so a stopped run goes on where it was. --limit N: a smoke test on about N frames (results under _smoke,
nothing stored). Train frames only.

Option (2026-12-09, experiments/2026-12-09_noise_calib): ``--noise cal`` re-shoots with the calibrated camera noise
(``barrels.camnoise``) on every seed set; it needs ``--out DIR`` (results, cache) and, with ``--write``,
``--margins-out PATH``; ``--today-out PATH`` stores today's run under that noise as a flicker baseline file. Rule 3's
check against the old yardstick (60 of 391) is made only with the old noise. Without the options everything is as it was.
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import math
import sys
import time
from multiprocessing import Pool
from pathlib import Path

BARRELS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BARRELS / "src"))
from barrels import counting as ct  # noqa: E402
from barrels import cv as bcv  # noqa: E402
from barrels import flicker as fk  # noqa: E402
from barrels import judge as jg  # noqa: E402
from barrels import report as rp  # noqa: E402

OUT = BARRELS / "results" / "2026-12-09_flicker_gate"
SEED_SETS = {"seeds11-20": tuple(range(11, 21)), "seeds21-30": tuple(range(21, 31)), "seeds31-40": tuple(range(31, 41))}      # set S
CHECK_SEEDS = {"seeds41-50": tuple(range(41, 51)), "seeds51-60": tuple(range(51, 61))}                                        # in set C
SETS = {"S": "today's detector, other seeds", "A": "color, one step", "D": "contrast, one step", "J": "joint moves check01..08",
        "C": "check only: joint moves, 2 seed sets"}
# plan -> (the sets a margin is taken from, how many check neighbours may fail before rule 2 widens, the rebuilt default on every k-th frame)
PLANS = {"reduced": (("S", "J"), 1, 4), "full": (("S", "A", "D"), 2, 1)}
N_JOINT_MARGIN = 8      # reduced plan: check01..08 give margins, check09..12 are the check
EPS = 1e-9


def noise_contrast():
    """experiments/2026-12-01_noise_contrast/run.py as a module: its neighbours and the detector of each."""
    if "nc_run" not in sys.modules:
        sp = importlib.util.spec_from_file_location("nc_run", BARRELS / "experiments" / "2026-12-01_noise_contrast" / "run.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["nc_run"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["nc_run"]


def variants(plan: str) -> dict[str, dict]:
    """name -> {"set": "-" / S / A / D / J / C, "nb": the neighbour of 2026-12-01 (None = pipeline.detect_frame), "seeds"}.
    ``today`` is pipeline.detect_frame on seeds 1..10; ``fixed`` is the same detector rebuilt from its numbers (rule 3)."""
    nb = noise_contrast().neighbours()
    joint = [n for n, v in nb.items() if v["set"] == "C" and v["noise"] is None]         # check01..check12, in order
    out = {"today": {"set": "-", "nb": None, "seeds": fk.SEEDS}, "fixed": {"set": "-", "nb": nb["fixed"], "seeds": fk.SEEDS}}
    for name, seeds in SEED_SETS.items():
        out[name] = {"set": "S", "nb": None, "seeds": seeds}
    if plan == "full":
        for name, v in nb.items():
            if v["set"] in ("A", "D"):
                out[name] = {"set": v["set"], "nb": v, "seeds": fk.SEEDS}
    for i, name in enumerate(joint):
        out[name] = {"set": "J" if plan == "reduced" and i < N_JOINT_MARGIN else "C", "nb": nb[name], "seeds": fk.SEEDS}
    for name, seeds in CHECK_SEEDS.items():
        out[name] = {"set": "C", "nb": None, "seeds": seeds}
    return out


_D: dict | None = None


def work(task: tuple) -> tuple[str, dict]:
    """One frame, every neighbour: name -> its record (``flicker.frame_flicker``). The frame and its ten re-shots of
    seeds 1..10 are made once and shared by every neighbour that uses those seeds; today's boxes on the photo itself
    are computed once and reused by the other seed sets."""
    import cv2
    cv2.setNumThreads(1)
    global _D
    stem, plan, with_fixed, cache, noise = task
    V = {n: v for n, v in variants(plan).items() if n != "fixed" or with_fixed}
    path = Path(cache) / f"{stem}.json"
    if path.exists():
        got = json.loads(path.read_text())
        if set(got) == set(V):
            return stem, got
    if _D is None:
        nc = noise_contrast()
        today = fk.ArmDetect(rp.default_arms()[0])()
        _D = {n: (today if v["nb"] is None else nc.detector_for(v["nb"], n)) for n, v in variants(plan).items()}
    frame = jg.load_frame(stem)                     # refuses anything but a train frame
    gts, clean = ct.load_gts([stem])
    shots = {fk.SEEDS: [frame] + [fk.reshot(frame, s, stem, noise) for s in fk.SEEDS]}
    on_photo: dict = {}

    def today_once(f):
        if f is not frame:
            return _D["today"](f)
        if "boxes" not in on_photo:
            on_photo["boxes"] = _D["today"](f)
        return on_photo["boxes"]
    out = {}
    for n, v in V.items():
        if v["seeds"] not in shots:
            shots[v["seeds"]] = [frame] + [fk.reshot(frame, s, stem, noise) for s in v["seeds"]]
        d = _D[n]
        detect = today_once if v["nb"] is None else (lambda f, d=d: d(stem, f))      # a 2026-12-01 neighbour is detect_frame(stem, frame)
        raw, shown = fk.replay(detect, shots[v["seeds"]])
        out[n] = fk.frame_flicker(stem, raw, shown, gts[stem], clean[stem])
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(out))
    tmp.replace(path)
    return stem, out


def bad(m: fk.Measure, base: dict, now: dict) -> float:
    """How much worse ``now`` is than ``base`` in this measure (negative = better)."""
    return (base[m.key] - now[m.key]) if m.higher_is_better else (now[m.key] - base[m.key])


def up(m: fk.Measure, x: float) -> float:
    """Rounded up: a count to a whole barrel, a share to 0.01 of a point (a margin must not fall below the change it came from)."""
    return float(math.ceil(x - EPS)) if not m.is_share else math.ceil(x * 1e4 - EPS) / 1e4


def make_margins(changes: dict, names, base: dict) -> dict:
    return {m.key: max(up(m, fk.floor(m, base)), up(m, max([0.0] + [changes[n][m.key] for n in names]))) for m in fk.MEASURES}


def fails(change: dict, margins: dict) -> list[str]:
    return [m.short for m in fk.MEASURES if change[m.key] > margins[m.key] + EPS]


def show(m: fk.Measure, x: float) -> str:
    return f"{100 * x:+.2f}" if m.is_share else f"{x:+.0f}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", choices=tuple(PLANS), default="reduced")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--write", action="store_true", help="store the margins in results/baseline/flicker_margins.json")
    ap.add_argument("--limit", type=int, default=0, help="SMOKE TEST ONLY: about this many frames; results under _smoke; nothing is stored")
    ap.add_argument("--noise", choices=("old", "cal"), default="old", help="the photo noise of every re-shot run (default old: the gate's)")
    ap.add_argument("--out", default=None, help="results folder (default results/2026-12-09_flicker_gate; required with --noise cal)")
    ap.add_argument("--margins-out", default=None, help="with --write: the margins file (default results/baseline/flicker_margins.json; required with --noise cal)")
    ap.add_argument("--today-out", default=None, help="store today's run (seeds 1..10, this noise) as a flicker baseline file here")
    a = ap.parse_args()
    if a.noise != "old" and (a.out is None or (a.write and a.margins_out is None)):
        raise SystemExit("--noise cal needs --out (and --margins-out with --write): the stored flicker margins are never overwritten")
    margins_path = Path(a.margins_out) if a.margins_out else fk.MARGINS_PATH
    margin_sets, max_broken, fixed_every = PLANS[a.plan]
    tag = "" if a.plan == "reduced" else f"_{a.plan}"
    out_dir = (Path(a.out) if a.out else OUT) / ("_smoke" if a.limit else "")
    cache = out_dir / "cache" / a.plan
    cache.mkdir(parents=True, exist_ok=True)
    stems = fk.gate_stems()
    if a.limit:
        stems = stems[::max(1, len(stems) // a.limit)]
    V = variants(a.plan)
    sets = {k: [n for n, v in V.items() if v["set"] == k] for k in SETS}
    with_fixed = {s for i, s in enumerate(stems) if i % fixed_every == 0}
    print(f"plan {a.plan}: {len(stems)} train frames x {len(V) - 1} detectors x {1 + len(fk.SEEDS)} runs; "
          + ", ".join(f"{k}: {len(v)}" for k, v in sets.items() if v) + f"; {a.jobs} processes; photo noise {a.noise}", flush=True)
    R: dict[str, dict] = {n: {} for n in V}
    t0 = time.time()
    with Pool(a.jobs) as pool:
        for i, (stem, part) in enumerate(pool.imap_unordered(work, [(s, a.plan, s in with_fixed, str(cache), a.noise) for s in stems])):
            for n, rec in part.items():
                R[n][stem] = rec
            if (i + 1) % 10 == 0:
                print(f"  {i + 1} frames, {time.time() - t0:.0f} s", flush=True)
    # rule 3: the rebuilt default is pipeline.detect_frame; and the old yardstick's number for today
    assert R["fixed"] and all(R["today"][s] == r for s, r in R["fixed"].items()), "rule 3: the rebuilt default does not give detect_frame's records"
    not_gated = fk.NOT_GATED
    scopes = {"gated": [s for s in stems if fk.is_gated(s, not_gated)], "all": stems}
    names = [n for n in V if V[n]["set"] != "-"]
    S = {n: {sc: fk.summarize(R[n][s] for s in ss) for sc, ss in scopes.items()} for n in ["today"] + names}
    today = S["today"]
    if not a.limit and a.noise == "old":
        assert (today["all"]["flickering"], today["all"]["ever_found"]) == (60, 391), \
            f"rule 3: today is {today['all']['flickering']} flickering of {today['all']['ever_found']} ever found, the old yardstick said 60 of 391"
    CH = {sc: {n: {m.key: bad(m, today[sc], S[n][sc]) for m in fk.MEASURES} for n in names} for sc in scopes}
    basis = [n for k in margin_sets for n in sets[k]]
    m1 = make_margins(CH["gated"], basis, today["gated"])
    broke = {n: fails(CH["gated"][n], m1) for n in sets["C"]}
    broke = {n: w for n, w in broke.items() if w}
    widened = len(broke) > max_broken
    margins = make_margins(CH["gated"], basis + sets["C"], today["gated"]) if widened else m1
    margins_all = make_margins(CH["all"], basis + (sets["C"] if widened else []), today["all"])
    final = {n: fails(CH["gated"][n], margins) for n in names}

    g = today["gated"]
    from_sets = "+".join(margin_sets)
    L = [f"# The margins of the flicker clause ({dt.date.today()}, git {bcv.git_hash()}, plan {a.plan}, photo noise {a.noise})", "",
         f"`python barrels/experiments/2026-12-09_flicker_gate/margins.py --plan {a.plan}` (plan: `PREREG.md`). {len(stems)} train frames, each played as "
         f"{1 + len(fk.SEEDS)} frames. The clause decides on {len(scopes['gated'])} frames (not gated: {', '.join(not_gated)}). Rule 3 held: the rebuilt "
         f"default gave `pipeline.detect_frame`'s records on {len(R['fixed'])} frames.", "",
         "## Today (`pipeline.detect_frame`, seeds 1..10)", "", "| | gated frames | every train frame |", "|---|---|---|"]
    for m in fk.MEASURES:
        def cell(s, m=m):
            return f"{100 * s[m.key]:.2f} % ({s[m.num]} of {s[m.den]})" if m.is_share else f"{s[m.key]}"
        L.append(f"| {m.kind}: {m.name} | {cell(g)} | {cell(today['all'])} |")
    for k, nm in (("found_mean", "found per run, mean (per frame)"), ("box_comes_and_goes", "barrels whose box itself comes and goes"), ("flips", "flips"),
                  ("strays", "distinct stray boxes"), ("shown_changes", "shown on/off changes"), ("shown_jumps", "shown jumps"),
                  ("shown_strays", "stray boxes ever shown"), ("clean_empty", "boxes on clean empty frames, all runs")):
        L.append(f"| for information: {nm} | {g[k]:.1f} | {today['all'][k]:.1f} |" if isinstance(g[k], float) else f"| for information: {nm} | {g[k]} | {today['all'][k]} |")
    L += ["", "## How far each number moves in the bad direction, per set (gated frames; a share in points; the largest of the set)", "",
          "| set | neighbours | " + " | ".join(m.short for m in fk.MEASURES) + " |", "|---|---:|" + "---:|" * len(fk.MEASURES)]
    for k, nm in SETS.items():
        if sets[k]:
            L.append(f"| {k} {nm} | {len(sets[k])} | " + " | ".join(show(m, max(CH["gated"][n][m.key] for n in sets[k])) for m in fk.MEASURES) + " |")
    L += ["", f"**Rule 2:** {len(broke)} of {len(sets['C'])} check neighbours fail under the {from_sets} margins"
          + (" (" + "; ".join(f"{n}: {', '.join(w)}" for n, w in broke.items()) + ")" if broke else "")
          + (f", more than the {max_broken} allowed: **margins widened with set C**." if widened else f" ({max_broken} allowed): margins from {from_sets}."), "",
          "## The margins (a number fails when it is worse than the baseline by more than this)", "",
          f"| number | margin, gated frames (the clause) | from {from_sets} alone | one barrel (the floor) | every train frame (information) |", "|---|---:|---:|---:|---:|"]
    for m in fk.MEASURES:
        f = (lambda x, m=m: f"{100 * x:.2f} points" if m.is_share else f"{x:g}")
        L.append(f"| {m.kind}: {m.name} | **{f(margins[m.key])}** | {f(m1[m.key])} | {f(fk.floor(m, g))} | {f(margins_all[m.key])} |")
    L += ["", "## Every neighbour (neighbour minus today in the bad direction, gated frames; + = worse; a share in points)", "",
          "| set | neighbour | " + " | ".join(m.short for m in fk.MEASURES) + " | under the final margins |", "|---|---|" + "---:|" * len(fk.MEASURES) + "---|"]
    for n in names:
        L.append(f"| {V[n]['set']} | {n} | " + " | ".join(show(m, CH["gated"][n][m.key]) for m in fk.MEASURES) + f" | {'FAIL: ' + ', '.join(final[n]) if final[n] else 'pass'} |")
    (out_dir / f"summary{tag}.md").write_text("\n".join(L) + "\n")
    (out_dir / f"noise{tag}.json").write_text(json.dumps({
        "plan": a.plan, "frames": len(stems), "not_gated": list(not_gated), "sets": sets, "summaries": S, "changes": CH, "margins": margins,
        "margins_before_rule_2": m1, "margins_all_frames": margins_all, "broke": broke, "widened_with_c": widened, "seconds": round(time.time() - t0)}, indent=1) + "\n")
    if a.write and not a.limit:
        what = ("today's detector on other seeds (3 sets of 10) and 8 joint moves of the color and contrast numbers (check01..08 of 2026-12-01)" if a.plan == "reduced"
                else "today's detector on other seeds (3 sets of 10), the fixed color model one step (14), the contrast stage's ten deciding numbers one step (20)")
        margins_path.parent.mkdir(parents=True, exist_ok=True)
        margins_path.write_text(json.dumps({
            "version": 1, "made": dt.date.today().isoformat(), "git": bcv.git_hash(),
            "source": (f"python barrels/experiments/2026-12-09_flicker_gate/margins.py --plan {a.plan} --write (results/2026-12-09_flicker_gate/summary{tag}.md)"
                       if a.noise == "old" else f"python barrels/experiments/2026-12-09_flicker_gate/margins.py --plan {a.plan} --noise {a.noise} --write ({out_dir}/summary{tag}.md)"),
            **({"noise": fk.noise_description(a.noise)} if a.noise != "old" else {}),
            "rule": "each margin = the largest change in the bad direction that a change which means nothing produced on the gated frames, never less than one "
                    f"barrel. The changes: {what}" + (f", and the {len(sets['C'])} check neighbours, included because more than {max_broken} of them failed under "
                                                     "the margins" if widened else "") + ".",
            "units": "steady: barrels. strays_blinking: boxes. The shares: a fraction (0.01 = one point).",
            "not_gated": list(not_gated), "widened_with_check_set": widened, "margins": margins,
            "today_gated": {m.key: g[m.key] for m in fk.MEASURES}}, indent=1) + "\n")
        print(f"margins written to {margins_path}")
    if a.today_out and not a.limit:
        from barrels import report as rp_
        snap = fk.snapshot(R["today"], made=dt.date.today().isoformat(), git=bcv.git_hash(), arm=rp_.default_arms()[0].describe(), noise=a.noise)
        fk.save_baseline(snap, a.today_out)
        print(f"today's flicker run ({a.noise} noise) written to {a.today_out}")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
