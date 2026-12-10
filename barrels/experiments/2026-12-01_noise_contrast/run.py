#!/usr/bin/env python3
"""The noise floor of the counts with the stripe by contrast (2026-12-01; plan: PREREG.md in this folder). Same
measure as experiments/2026-11-26_noise_floor (whose helpers this reuses), with two new sources of changes that mean
nothing: the contrast stage's numbers moved one step (set D) and the photo re-shot (camera-like noise, set E).

    python barrels/experiments/2026-12-01_noise_contrast/run.py [--jobs 8] [--write]

--write stores the margins in results/baseline/margins.json. Train frames only.

Option (2026-12-09, experiments/2026-12-09_noise_calib): ``--noise cal`` re-shoots the photo with the calibrated camera
noise (``barrels.camnoise``) instead of the old one, in sets E and C; ``--out DIR`` writes summary.md and noise.json there;
``--margins-out PATH`` writes the margins file there. With ``--noise cal`` the stored results/baseline/margins.json and
the results of 2026-12-01 are never written. Without the options everything is as it was.
"""
from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import importlib.util
import json
import random
import sys
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

BARRELS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BARRELS / "src"))
from barrels import conditions as cnd  # noqa: E402
from barrels import contrast as cn  # noqa: E402
from barrels import counting as ct  # noqa: E402
from barrels import cv as bcv  # noqa: E402
from barrels import detector as det  # noqa: E402
from barrels import gate as gt  # noqa: E402
from barrels import geometry as geo  # noqa: E402
from barrels import hslabel as hl  # noqa: E402
from barrels import hsrange as hx  # noqa: E402
from barrels import judge as jg  # noqa: E402
from barrels import pipeline as pl  # noqa: E402
from barrels import report as rp  # noqa: E402

_spec = importlib.util.spec_from_file_location("nf1", BARRELS / "experiments" / "2026-11-26_noise_floor" / "run.py")
nf1 = importlib.util.module_from_spec(_spec)
sys.modules["nf1"] = nf1
_spec.loader.exec_module(nf1)

OUT = BARRELS / "results" / "2026-12-01_noise_contrast"
COLOR = nf1.NUMBERS                                     # seven numbers of the color step
CSTEP = {"margin": 0.05, "width_share": 0.05, "window": 0.05, "strength_min": 0.05, "orange_min": 0.05,
         "extent": 0.025, "match": 0.05, "distinct": 0.05, "v_min": 2, "offset": 1.0}
ALL = tuple(f"color:{n}" for n in COLOR) + tuple(f"contrast:{n}" for n in CSTEP)
SEEDS_E, SEEDS_CHECK, SEED_JOINT, N_JOINT = (1, 2, 3, 4, 5, 6), (7, 8, 9, 10), 20261201, 12
GAIN, SIGMA = 0.03, 2.0
NOISE = "old"                                           # "cal": barrels.camnoise (option, 2026-12-09); set in each worker by _set_noise


def neighbours() -> dict[str, dict]:
    """name -> {"set": A/D/E/C, "color": seven moves in steps, "contrast": {field: value}, "noise": seed or None}."""
    zero = {"color": (0,) * len(COLOR), "contrast": {}, "noise": None}
    out = {"fixed": {"set": "-", **zero}}
    for i, n in enumerate(COLOR):
        for s in (-1, 1):
            out[f"{n}{'+' if s > 0 else '-'}{nf1.STEP[n]}"] = {"set": "A", **zero, "color": tuple(s if j == i else 0 for j in range(len(COLOR)))}
    base = cn.ContrastConfig()
    for n, st in CSTEP.items():
        for s in (-1, 1):
            v = getattr(base, n) + s * st
            out[f"c.{n}{'+' if s > 0 else '-'}{st:g}"] = {"set": "D", **zero, "contrast": {n: type(getattr(base, n))(round(v, 4))}}
    for k in SEEDS_E:
        out[f"photo{k}"] = {"set": "E", **zero, "noise": k}
    rng, seen = random.Random(SEED_JOINT), set()
    while sum(v["set"] == "C" for v in out.values()) < N_JOINT:
        d = tuple(rng.choice((-1, 0, 1)) for _ in ALL)
        if sum(x != 0 for x in d) < 2 or d in seen:
            continue
        seen.add(d)
        cc = {n: type(getattr(base, n))(round(getattr(base, n) + m * CSTEP[n], 4)) for n, m in zip(CSTEP, d[len(COLOR):]) if m}
        out[f"check{len(seen):02d}"] = {"set": "C", **zero, "color": d[:len(COLOR)], "contrast": cc}
    for k in SEEDS_CHECK:
        out[f"photo{k}"] = {"set": "C", **zero, "noise": k}
    return out


def noisy(frame, seed: int, stem: str):
    if NOISE != "old":
        from barrels import camnoise
        return camnoise.noisy(frame, seed, stem, NOISE)
    rng = np.random.default_rng([seed, zlib.crc32(stem.encode())])
    x = frame.bgr.astype(np.float32) * rng.uniform(1 - GAIN, 1 + GAIN) + rng.normal(0, SIGMA, frame.bgr.shape)
    return pl.Frame.from_image(np.clip(np.rint(x), 0, 255).astype(np.uint8))


def detector_for(nb: dict, name: str):
    base = hl.adopted_model()
    v = nf1.values(nb["color"], nf1.fixed_numbers())
    model = hl.model_from_thresholds(base, hx.nested({k: v[k] for k in hx.THRESHOLDS}), gates={"v_min": int(v["v_min"])})
    ccfg = dataclasses.replace(cn.ContrastConfig(), **nb["contrast"])
    dcfg, cam = det.DetConfig(), geo.AIM_4A8B6118_BOXFIT

    def detect_frame(stem: str, frame) -> list:
        if nb["noise"] is not None:
            frame = noisy(frame, nb["noise"], stem)
        mask = pl.segment(frame, model)[0]
        return cn.add_boxes(frame.rgb, mask, det.detect(mask, dcfg, cam), cam, dcfg, cfg=ccfg)
    detect_frame.describe = name
    return detect_frame


_D = None


def _set_noise(noise: str) -> None:
    global NOISE
    NOISE = noise


def work(chunk: list[str]) -> dict:
    import cv2
    cv2.setNumThreads(1)
    global _D
    if _D is None:
        _D = {n: detector_for(nb, n) for n, nb in neighbours().items()}
        _D["default"] = jg.fixed_detector()
    gts, clean = ct.load_gts(chunk)
    runs = jg.run_many(_D, chunk, jg.Truth(gts, clean, ct.Placements()))
    return {n: r.counts for n, r in runs.items()}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--noise", choices=("old", "cal"), default="old", help="the photo noise of sets E and C (default old: the judge's)")
    ap.add_argument("--out", default=None, help="folder for summary.md and noise.json (default results/2026-12-01_noise_contrast)")
    ap.add_argument("--margins-out", default=None, help="with --write: the margins file (default results/baseline/margins.json; required with --noise cal)")
    a = ap.parse_args()
    global OUT
    if a.noise != "old" and (a.out is None or (a.write and a.margins_out is None)):
        raise SystemExit("--noise cal needs --out (and --margins-out with --write): the stored margins and the 2026-12-01 results are never overwritten")
    _set_noise(a.noise)
    if a.out:
        OUT = Path(a.out)
    margins_path = Path(a.margins_out) if a.margins_out else gt.MARGINS_PATH
    frames = jg.train_frames()
    ordinary = frames[cnd.ORDINARY]
    stems = sorted(s for v in frames.values() for s in v)
    truth = jg.load_truth(stems)
    NB = neighbours()
    sets = {k: [n for n, v in NB.items() if v["set"] == k] for k in "ADEC"}
    print(f"{len(stems)} train frames ({len(ordinary)} ordinary); " + ", ".join(f"{k}: {len(v)}" for k, v in sets.items()), flush=True)
    counts: dict = {}
    with Pool(a.jobs, initializer=_set_noise, initargs=(a.noise,)) as pool:
        for i, part in enumerate(pool.imap_unordered(work, [stems[i:i + 4] for i in range(0, len(stems), 4)])):
            for n, c in part.items():
                counts.setdefault(n, {}).update(c)
            if (i + 1) % 20 == 0:
                print(f"  {i + 1} chunks", flush=True)
    assert counts["default"] == counts["fixed"], "rule 3: the rebuilt default does not give detect_frame's boxes"
    del counts["default"]
    protected = gt.load_protected()
    levels = {"condition": ct.group_stems(stems, "condition"), "place": ct.group_stems(ordinary, "place"),
              "protected": {g.name: [s for s in stems if rp.set_key(s) in g.sets] for g in protected},
              "overall": {"ordinary": ordinary, "all train": stems}}
    T = {n: {lv: {u: ct.tally(c, ss, truth.placements) for u, ss in units.items()} for lv, units in levels.items()} for n, c in counts.items()}
    base = T["fixed"]
    D = {n: {lv: {u: nf1.delta(base[lv][u], t[lv][u]) for u in levels[lv]} for lv in levels} for n, t in T.items() if n != "fixed"}

    def check(names, jm, gm):
        m = jg.margins_from_dict(jm)
        out = {}
        for n in names:
            places = {p: (base["place"][p], T[n]["place"][p]) for p in levels["place"]}
            v = jg.decide(base["overall"]["ordinary"], T[n]["overall"]["ordinary"], places, m)
            out[n] = {"verdict": v.result, "why": v.reason if v.result != jg.NO_CLEAR else "", "gate": nf1.gate_fails(D[n]["protected"], D[n]["overall"]["all train"], gm)}
        return out
    ade = sets["A"] + sets["D"] + sets["E"]
    jm1, gm1 = nf1.make_margins(D, ade, levels, signed=True)
    chk = check(sets["C"], jm1, gm1)
    broke = [n for n, c in chk.items() if c["verdict"] != jg.NO_CLEAR or c["gate"]]
    widened = len(broke) > 2
    jm, gm = nf1.make_margins(D, ade + (sets["C"] if widened else []), levels, signed=True) if widened else (jm1, gm1)
    clean_hits = [n for n in D if D[n]["overall"]["all train"]["clean_empty"] > 0]
    jm["clean_empty"] = gm["clean_empty"] = 0.0          # the hard line (decision 2026-11-26): a new box on a clean empty frame always fails
    final = check(list(D), jm, gm)

    def worst(names, lv="overall", u="ordinary", m="found_w"):
        xs = [D[n][lv][u][m] for n in names]
        return (min(xs), max(xs)) if xs else (0, 0)
    o = base["overall"]["ordinary"]
    L = [f"# Noise floor with the stripe by contrast ({dt.date.today()}, git {bcv.git_hash()}, photo noise {a.noise})", "",
         f"`python barrels/experiments/2026-12-01_noise_contrast/run.py` (plan: `PREREG.md`). {len(stems)} train frames, all ordinary since 2026-12-01: "
         f"{o.placements} placements at {len(levels['place'])} places. Today's default: found {o.found_w:.1f}, boxes not on their barrel {o.extra_w:.1f}.", "",
         "## How far found (over the ordinary conditions) moves, per set: largest fall / largest rise", "",
         "| set | neighbours | found: fall / rise | boxes not on a barrel: fall / rise |", "|---|---:|---|---|"]
    for k, nm in (("A", "color, one step"), ("D", "contrast, one step"), ("E", "photo re-shot (noise)"), ("C", "check: joint moves + 4 noise seeds")):
        f0, f1 = worst(sets[k]); e0, e1 = worst(sets[k], m="extra_w")
        L.append(f"| {k} {nm} | {len(sets[k])} | {f0:+.2f} / {f1:+.2f} | {e0:+.2f} / {e1:+.2f} |")
    L += ["", f"**Rule 2:** {len(broke)} of {len(sets['C'])} check neighbours broke the A+D+E margins" + (f" ({', '.join(broke)})" if broke else "")
          + (": **margins widened with set C**." if widened else ": margins from A, D and E."), "",
          "## The margins", "",
          f"- Pass rule, found over the ordinary conditions: better above **+{jm['found_gain']:.2f}**, worse below **-{jm['found_loss']:.2f}** placements.",
          f"- Pass rule, boxes not on their barrel: worse above **+{jm['extra_rise']:.2f}**, better below -{jm['extra_fall']:.2f}.",
          f"- Boxes on empty frames with clutter: +{jm['cluttered_empty']:.2f}; clean: {jm['clean_empty']:g} (the hard line of 2026-11-26, kept although "
          f"{', '.join(clean_hits) or 'no neighbour'} put a box on a clean empty frame: a deviation from PREREG rule 1, decided after the first run).",
          "- Each place (drop in found larger than): " + ", ".join(f"{p} {v:.2f}" for p, v in jm["place"].items()) + ".",
          "- Never-regress, each protected set (found drop / boxes rise): " + ", ".join(f"{g} {v['found']:.2f} / {v['extra']:.2f}" for g, v in gm["groups"].items()) + ".", "",
          "## Every neighbour (neighbour minus today, ordinary conditions together)", "",
          "| set | neighbour | found | boxes not on a barrel | clean empty | worst place | pass rule | never-regress |", "|---|---|---:|---:|---:|---|---|---|"]
    for n in D:
        d = D[n]["overall"]["ordinary"]
        wp = min(levels["place"], key=lambda p: D[n]["place"][p]["found_w"])
        L.append(f"| {NB[n]['set']} | {n} | {d['found_w']:+.2f} | {d['extra_w']:+.2f} | {D[n]['overall']['all train']['clean_empty']:+.0f} | "
                 f"{wp} {D[n]['place'][wp]['found_w']:+.2f} | {final[n]['verdict']} | {'FAIL: ' + '; '.join(final[n]['gate']) if final[n]['gate'] else 'pass'} |")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.md").write_text("\n".join(L) + "\n")
    (OUT / "noise.json").write_text(json.dumps({"neighbours": {n: {**v, "color": list(v["color"])} for n, v in NB.items()}, "changes": D,
                                                 "margins": {"judge": jm, "gate": gm}, "margins_ade": {"judge": jm1, "gate": gm1},
                                                 "check": chk, "widened_with_c": widened}, indent=1, default=str) + "\n")
    if a.write:
        margins_path.parent.mkdir(parents=True, exist_ok=True)
        margins_path.write_text(json.dumps({
            "version": 1, "made": dt.date.today().isoformat(), "git": bcv.git_hash(), "model_config_hash": hl.adopted_model().cfg.short_hash(),
            "source": ("python barrels/experiments/2026-12-01_noise_contrast/run.py --write (results/2026-12-01_noise_contrast/summary.md)" if a.noise == "old"
                       else f"python barrels/experiments/2026-12-01_noise_contrast/run.py --noise {a.noise} --write ({OUT}/summary.md)"),
            **({"noise": a.noise} if a.noise != "old" else {}),
            "rule": "each margin = the largest change, in that direction, that a change which means nothing produced at that level, never less than one whole unit. "
                    "The changes: the fixed color model one step (14), the contrast stage's ten deciding numbers one step (20), the photo re-shot with camera-like "
                    "noise (6 seeds)" + (", and 16 check neighbours (joint moves, more seeds), included because more than 2 of them broke the margins" if widened else "") + ".",
            "units": "found: placements (each physical barrel once, by the share of its lights). extra / cluttered_empty: boxes, each once per arrangement. clean_empty: boxes.",
            "widened_with_check_set": widened, "judge": jm, "gate": gm,
            "previous": "2026-11-27: color one-step and joint moves only (found +1.00 / -2.79, boxes +2.10)"}, indent=1) + "\n")
    print("\n".join(L[:20]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
