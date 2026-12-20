#!/usr/bin/env python3
"""The planned look at the test frames of 2026-12-20 (plan: PREREG.md in this folder, committed and pushed before this ran).

    python barrels/experiments/2026-12-20_test_look/run.py [--jobs 3]                  # ONCE
    python barrels/experiments/2026-12-20_test_look/run.py --rehearse OUTDIR [--every N] # the same code on TRAIN frames

``--rehearse`` runs every line on the train split instead (no test frame is opened) and writes into OUTDIR; ``--every N``
takes every Nth train frame. Without it the test frames are opened, only to run the detectors on them: no picture is
written or shown. Arms, by their plain names (DECISIONS 2026-12-19; ``experiments/versions``):

- ``Current``: today's detector, ``pipeline.detect_frame``.
- ``No-correction``: C2.        - ``With-correction``: N2.
- ``vendor``: the robot's own detector, its boxes as saved with each frame, on the frames with a usable vendor file.

Each arm reads the photo itself and, under each of the two photo-noise models (``old``: the judge's; ``cal``: the
camera-matched one), six re-shot copies of it, exactly as ``experiments/versions/check.py`` plays a noise seed (a
version with the still camera reads three re-shot copies as one picture). The vendor has no noise copies.

Every frame is scored by ``counting.classify_frame`` (the strict v2 rule; a box on its barrel that fails it = "off")
and pooled per placement (``counting.build_placements``, ``counting.tally``). On the photo itself every true barrel
also gets a tightness class: right on / counts but slightly off / on the barrel but too far off / wrong color / missed.
Writes boxes.json (every run's raw boxes, saved before any scoring), numbers.json and frames.json (boxes and states, no pictures). ``tables.py`` makes the tables from numbers.json.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

BARRELS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BARRELS / "src"))
sys.path.insert(0, str(BARRELS / "experiments" / "versions"))
import versions as V  # noqa: E402
from barrels import conditions as cnd, counting as ct, cv as bcv, eval_det as ed, flicker as fk, io, pipeline as pl, report as rp, splits as sp  # noqa: E402
from barrels.detect_types import COLOR_NAMES  # noqa: E402

OUT = BARRELS / "results" / "2026-12-20_test_look"
assert str(Path(pl.__file__).resolve()).startswith(str(BARRELS)), f"barrels is imported from {pl.__file__}, not from this checkout"
OURS = ("Current", "No-correction", "With-correction")
ARMS = OURS + ("vendor",)
NOISES = ("old", "cal")
SEEDS = (1, 2, 3, 4, 5, 6)
NORMAL = ("window_light", "campus_light", "window_abpwhite", "both_abpgray", "window_glass")     # the gallery's "normal light"
DIM1 = ("lampcool1_wood", "lampmid1_wood", "lampwarm1_wood")                                     # brightness 1: out of scope
RIGHT_IOU, RIGHT_FRAC, RIGHT_MIN_PX = 0.8, 0.05, 2.0        # "right on": overlap >= 0.8 and the bottom within 5 % of the height
TIGHT = ("right_on", "slightly_off", "too_far_off", "wrong_color", "missed")
_D: dict = {}


def light_of(stem: str) -> str:
    c = ct.condition_of(stem)
    return "brightness 1" if c in DIM1 else "normal" if c in NORMAL else "harsh"


def _init() -> None:
    import cv2
    cv2.setNumThreads(1)                       # one core per worker: the workers are the parallelism
    _D.update({a: V.make(a) for a in OURS})


def _one(stem: str):
    """One frame through the three versions: the photo, then six re-shot copies under each noise model."""
    f0 = pl.Frame.from_image(io.load_image(io.find_image(stem)))
    for a in (f0.bgr, f0.rgb, f0.sat, f0.val):
        a.setflags(write=False)
    out = {}
    for noise, seed in [("clean", 0)] + [(n, s) for n in NOISES for s in SEEDS]:
        f = f0 if seed == 0 else fk.reshot(f0, seed, stem, noise)
        for arm, d in _D.items():
            if getattr(d, "still", None):       # the still camera: the photo alone, or k re-shot copies read as one picture
                frames = [f0] if seed == 0 else [fk.reshot(f0, 1000 * j + seed, stem, noise) for j in range(d.k - 1, 0, -1)] + [f]
                out[(arm, noise, seed)] = list(d.still(frames))
            else:
                if hasattr(d, "reset"):
                    d.reset()
                out[(arm, noise, seed)] = list(d(f))
    return stem, out


def tightness(preds: list, gts: list, fc: ct.FrameCount) -> list[str]:
    """A class per true barrel, from the same matching as the strict rule."""
    def iou(p, g) -> float:
        return ed.box_iou(p.bbox, g.bbox)
    cls: list[str | None] = [None] * len(gts)
    for pi, gi, v in ed.match_best_first(preds, gts, iou, ed.IOU_THR, same_class=True, eligible=ed.bottom_within_tol):
        p, g = preds[pi], gts[gi]
        right = v >= RIGHT_IOU and abs(p.bottom_row - g.bottom_row) <= max(RIGHT_MIN_PX, RIGHT_FRAC * g.height)
        cls[gi] = "right_on" if right else "slightly_off"
    wrong_on = set()                            # barrels that a box of the other color sits on (classify_frame's "wrong color" boxes)
    for i, p in enumerate(preds):
        if fc.boxes[i] == ct.WRONG:
            sits = [(iou(p, g), g.color == p.color, -gi) for gi, g in enumerate(gts) if ct.is_on(p, g)]
            wrong_on.add(-max(sits)[2])
    for gi in range(len(gts)):
        if cls[gi] is None:
            cls[gi] = "too_far_off" if fc.gt[gi] == ct.OFF else "wrong_color" if gi in wrong_on else "missed"
    assert all((c in ("right_on", "slightly_off")) == (s == ct.FOUND) for c, s in zip(cls, fc.gt)), (fc.stem, cls, fc.gt)
    return cls


def cells(t: ct.Tally | None) -> dict | None:
    if t is None or t.frames == 0:
        return None
    return {"frames": t.frames, "placements": t.placements, "barrels": t.barrels, "found_w": round(t.found_w, 2), "found": t.found, "off": t.off,
            "missed": t.missed, "extra": t.extra, "extra_w": round(t.extra_w, 2), "wrong": t.wrong, "second": t.second, "nothing": t.nothing,
            "empty_frames": t.empty_frames, "clean_empty": t.clean_empty, "cluttered_empty_w": round(t.cluttered_empty_w, 2), "empty": t.empty}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rehearse", default=None, metavar="OUTDIR", help="run on the train split into OUTDIR (no test frame opened)")
    ap.add_argument("--every", type=int, default=1, help="with --rehearse: every Nth train frame")
    ap.add_argument("--jobs", type=int, default=3)
    args = ap.parse_args()
    split = "train" if args.rehearse else "test"
    assert args.every == 1 or args.rehearse, "--every is for the rehearsal only"
    out = Path(args.rehearse) if args.rehearse else OUT
    splits = sp.load_splits()
    sel = rp.select_frames(rp.labeled_stems(), splits, split=split)
    sel = rp.Selection({k: v for k, v in sel.sets.items() if not rp.is_indicative(k)}, sel.skipped, sel.split)
    if args.every > 1:
        keep = set(sorted(s for v in sel.sets.values() for s in v)[::args.every])
        sel = rp.Selection({k: [s for s in v if s in keep] for k, v in sel.sets.items() if any(s in keep for s in v)}, sel.skipped, sel.split)
    stems = [s for v in sel.sets.values() for s in v]
    rp.refuse_test_frames(stems, splits, allow_test=split == "test")
    vendor = rp.vendor_coverage(sel, splits)
    gts, clean = ct.load_gts(stems)
    t0 = time.time()
    boxes: dict = {}                            # (arm, noise, seed) -> stem -> boxes
    with Pool(args.jobs, initializer=_init) as pool:
        for stem, res in pool.imap_unordered(_one, stems, chunksize=1):
            for k, p in res.items():
                boxes.setdefault(k, {})[stem] = p
    boxes[("vendor", "clean", 0)] = {s: vendor.barrels[s] for s in stems if s in vendor.barrels}
    out.mkdir(parents=True, exist_ok=True)      # the raw boxes first, so that nothing after this line can cost a second run
    (out / "boxes.json").write_text(json.dumps({"|".join(map(str, k)): {s: [(int(b.color), [int(v) for v in b.bbox], getattr(b, "source", ""),
                                                 sorted(getattr(b, "flags", ())), float(getattr(b, "confidence", 0.0))) for b in p] for s, p in v.items()}
                                                for k, v in boxes.items()}) + "\n")
    counts = {k: {s: ct.classify_frame(s, p, gts[s], clean[s]) for s, p in b.items()} for k, b in boxes.items()}
    tight = {a: {s: tightness(boxes[(a, "clean", 0)][s], gts[s], counts[(a, "clean", 0)][s]) for s in boxes[(a, "clean", 0)]} for a in ARMS}
    try:
        placements, why = ct.build_placements(gts), ""
    except ct.ArrangementMismatch as e:         # then per frame only, and said
        placements, why = None, str(e)

    def tal(key, group):
        g = [s for s in group if s in counts[key]]
        return cells(ct.tally(counts[key], g, placements)) if g and placements is not None else None

    def arm_block(arm: str, group: list[str]) -> dict | None:
        c = tal((arm, "clean", 0), group)
        if c is None:
            return None
        g = [s for s in group if s in tight[arm]]
        b = {"clean": c, "tight": {t: sum(x == t for s in g for x in tight[arm][s]) for t in TIGHT}}
        if arm in OURS:
            b["noise"] = {n: [tal((arm, n, s), group) for s in SEEDS] for n in NOISES}
        return b

    scope = [s for s in stems if light_of(s) != "brightness 1"]
    vstems = [s for s in stems if s in vendor.barrels]
    groups: dict[str, dict[str, list[str]]] = {
        "total": {"in scope (brightness 1 out)": scope, "normal light": [s for s in scope if light_of(s) == "normal"],
                  "harsh light": [s for s in scope if light_of(s) == "harsh"], "brightness 1 (out of scope)": [s for s in stems if light_of(s) == "brightness 1"]},
        "place_light": {f"{p}, {lt}": [s for s in g if light_of(s) == lt] for p, g in ct.group_stems(scope, "place").items() for lt in ("normal", "harsh")
                        if any(light_of(s) == lt for s in g)},
        "place": ct.group_stems(scope, "place"),
        "condition": ct.group_stems(stems, "condition"),
    }
    numbers: dict = {"git": bcv.git_hash(), "split": split, "frames": len(stems), "in_scope": len(scope), "vendor_frames": len(vstems),
                     "vendor_in_scope": len([s for s in vstems if s in scope]), "placements_error": why, "seconds": round(time.time() - t0),
                     "vendor_no_file": len(vendor.no_file), "vendor_not_measured": len(vendor.not_measured),
                     "right_on": {"iou": RIGHT_IOU, "bottom_frac": RIGHT_FRAC, "bottom_min_px": RIGHT_MIN_PX}, "groups": {}}
    for level, gs in groups.items():
        numbers["groups"][level] = {}
        for name, g in gs.items():
            gv = [s for s in g if s in vendor.barrels]
            numbers["groups"][level][name] = {"all": {a: arm_block(a, g) for a in OURS}, "vendor_frames": {a: arm_block(a, gv) for a in ARMS} if gv else None}
    frames = {s: {"set": rp.set_label(rp.set_key(s), list(sel.sets)), "condition": ct.condition_of(s), "place": ct.place_of(s), "light": light_of(s),
                  "clean": clean[s], "truth": [(COLOR_NAMES[g.color], list(g.bbox)) for g in gts[s]],
                  **{a: {"boxes": [(COLOR_NAMES[b.color], [int(v) for v in b.bbox], getattr(b, "source", "")) for b in boxes[(a, "clean", 0)][s]],
                         "gt": list(counts[(a, "clean", 0)][s].gt), "box_states": list(counts[(a, "clean", 0)][s].boxes), "tight": tight[a][s],
                         **({"noise": {n: [counts[(a, n, sd)][s].to_dict() | {"stem": None} for sd in SEEDS] for n in NOISES}} if a in OURS else {})}
                     for a in ARMS if s in boxes[(a, "clean", 0)]}} for s in stems}
    out.mkdir(parents=True, exist_ok=True)
    (out / "numbers.json").write_text(json.dumps(numbers, indent=1) + "\n")
    (out / "frames.json").write_text(json.dumps(frames) + "\n")
    tot = numbers["groups"]["total"]["in scope (brightness 1 out)"]["all"]
    print({a: (tot[a]["clean"]["found_w"], tot[a]["clean"]["placements"]) for a in OURS}, f"| {len(stems)} frames, {numbers['seconds']} s -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
