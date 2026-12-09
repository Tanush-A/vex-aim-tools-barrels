#!/usr/bin/env python3
"""ONE TABLE: what is better where (TODO step 6). Rows = data set x scenario; columns = found / missed / false /
width ratio / bottom error for a candidate and a baseline side by side, and the difference.

    python barrels/tools/report.py                                   # what runs today vs today without the contrast stage
    python barrels/tools/report.py --base-model default --base-det body_width=1.0    # today vs today with boxes at most one barrel wide
    python barrels/tools/report.py --cand-det stripe_merge=1.68 --base-model default # a detector number vs today
    python barrels/tools/report.py --cand-model results/<x>/config.json --base-model default   # a new color model vs today
    python barrels/tools/report.py --sets CAMPUS,DAVE --out          # fewer sets; also write results/<date>_eval_report/

    python barrels/tools/report.py --vendor                          # today vs the robot's built-in (vendor) detector
    python barrels/tools/report.py --places --base-model default     # also: the run per placement and by place (a misplaced box once)
    python barrels/tools/report.py --gate                            # the never-regress check on today's defaults
    python barrels/tools/report.py --gate --cand-det stripe_merge=1.68  # ... on a candidate, before it becomes the default
    python barrels/tools/report.py --save-baseline                   # store today's numbers as the baseline the check compares with

An arm is a color-model file plus DetConfig overrides. --cand-model / --base-model take a results config.json,
or the words ``default`` (worldmap_bridge.DEFAULT_MODEL, what runs today), ``previous`` (the default model without the
contrast stage: the default until 2026-11-27), ``v1`` (V1_MODEL) or ``vendor``.
--cand-det / --base-det take DetConfig fields as field=value (repeat the flag or separate with commas). DetConfig holds the
detector's 18 numbers; its on/off switches were removed on 2026-11-26 (naming one stops with a message; the detector with
switches is at the git tag pre-collapse-2026-11-26).
Every detector arm runs pipeline.detect_frame: the color step, the detector, then the stripe by contrast (since
2026-11-27). --cand-no-contrast / --base-no-contrast stop before the contrast stage (the default until 2026-11-27):
    python barrels/tools/report.py --base-model default --base-no-contrast --places   # today vs the default until 2026-11-27
Defaults: candidate = default model + DetConfig(); baseline = ``previous`` (since 2026-12-01; until then the v1 model).

The vendor arm (``--vendor`` = ``--base-model vendor``) runs nothing: it reads the boxes the robot's own detector
reported for each frame (data/vendor/<stem>_vendor.json, saved by ``tm save``) and scores them by the same rule
against the same labels. Both arms are then scored only on the frames that have a vendor file; the footer says
how many of each set do. Under the table it prints two looser counts (found by overlap alone, found by position),
because the vendor may not draw its boxes the way our labels are drawn. ``--loose`` prints them for any two arms.

By place (``--places``; always on with a vendor arm): under the table, the same run counted per placement. One barrel
in one arrangement is one placement, however many lamp settings it was shot under; it counts the share of its lights
in which it is found. Rows are places (table and room, data/conditions.json), with the placements each number rests
on. Next to the strict count: found with the box off (a same-color box is on the barrel but fails the strict rule),
missed, and the boxes that are not on their barrel (wrong color, a second box, on nothing). In a vendor comparison the
white tables without vendor files get a row marked ASSUMED: the vendor counts as finding every barrel there (Tanush,
2026-11-26), which is an assumption and never part of a measured total. Code: src/barrels/counting.py.

The never-regress check (``--gate``; with a margin since 2026-11-26) runs the candidate and compares it with the
stored baseline (results/baseline/baseline.json, one line per frame). It exits 1 when a protected set
(results/baseline/protected.json: HOME, CAMPUS, the glass table, pale wood, the ABP white occlusion set, the bathroom
under the cool lamp) is worse than the baseline BY MORE THAN ITS MARGIN: found (strict rule, every placement once)
lower, or boxes that are not on their barrel higher. The margins are the largest change that a change which means
nothing produced in that set (results/baseline/margins.json, measured by experiments/2026-11-26_noise_floor/run.py).
A new box on a clean empty frame fails in any set. Every barrel and box that changed is listed, pass or fail. Other
sets are listed for information; a set that is not in the baseline is "new" and cannot fail. Exit 0 = pass, 2 = no
usable baseline. ``--save-baseline`` stores the candidate's run (normally today's defaults, right after a merge); it
refuses to replace a baseline with a run that is lower anywhere, even inside a margin, unless ``--force`` is given.
Code: src/barrels/gate.py.

The flicker clause of the check (2026-12-09): after the counts, the candidate is run on every train frame played as 11
frames (the photo, then the photo re-shot 10 times with camera-like noise) and six flicker numbers are compared with
the stored flicker run (results/baseline/flicker.json): steady barrels, the share of barrels that flicker, the share
whose box edges move, stray boxes that come and go, and what the live tracker would show (boxes going on or off,
boxes jumping). A number that is worse than the baseline by more than its margin (results/baseline/flicker_margins.json,
measured by experiments/2026-12-09_flicker_gate/margins.py) fails the check. It takes one to five minutes
(``--jobs N`` worker processes, default 4). ``--no-flicker`` skips it for a quick run; the output then says NOT
CHECKED. ``--save-baseline`` also stores the flicker run. Code: src/barrels/flicker.py.
    python barrels/tools/report.py --gate --no-flicker               # the counts alone: quick, not the full check

Data sets are found by themselves: every ``{robot}_{light}_{surface}`` group that has box labels
(data/labels/*_boxes.json) is a block of rows — HOME (4A8B_window_light), CAMPUS (4A8B_campus_light), DAVE*
(indicative), and any new session. Train frames only: test frames are refused unless ``--split test`` is given
(a planned look, EVAL.md rule 5). The metrics are eval_det's v2 rule, unchanged; this is presentation.
Code: src/barrels/report.py.
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from barrels import cv, flicker as fk, gate as gt, io, report as rp, worldmap_bridge as wb  # noqa: E402

PREVIOUS_WORD = "previous"     # the default model without the contrast stage (the default until 2026-11-27)
MODEL_WORDS = {"default": wb.DEFAULT_MODEL, "v1": wb.V1_MODEL}
VENDOR_WORD = "vendor"


def model_path(text: str) -> Path:
    if text in MODEL_WORDS:
        return MODEL_WORDS[text]
    p = Path(text)
    if not p.exists() and (io.PKG_ROOT / text).exists():
        p = io.PKG_ROOT / text
    if not p.exists():
        raise SystemExit(f"no such model file: {text} (a results config.json, or one of: {', '.join(MODEL_WORDS)}, {VENDOR_WORD})")
    return p


def make_arm(name: str, model: str, det_items: list[str], contrast: bool = True) -> rp.Arm:
    """A detector arm from a model word / file and DetConfig overrides, or the vendor arm for the word ``vendor``.
    ``contrast=False``: without the contrast stage (the default until 2026-11-27)."""
    if model == VENDOR_WORD:
        if det_items or not contrast:
            raise SystemExit(f"the vendor arm reads saved boxes and has no DetConfig or contrast stage: drop the --{name[:4]}-det / --{name[:4]}-no-contrast option")
        return rp.vendor_arm(name)
    if model == PREVIOUS_WORD:                       # the default model, without the contrast stage
        return rp.Arm(name, model_path("default"), rp.parse_det_overrides(det_items), contrast=False)
    return rp.Arm(name, model_path(model), rp.parse_det_overrides(det_items), contrast=contrast)


def flicker_run(args, cand: rp.Arm, git: str) -> dict:
    """The candidate arm on every train frame played as 11 frames (``flicker.measure_snapshot``), in ``--jobs`` worker
    processes. When ``pipeline.detect_frame`` was replaced in this process (an experiment trying a detector that is not
    an arm), the workers would not see that and would run today's detector: the replay then runs here, on one core."""
    here = fk.detect_frame_replaced()
    print(f"flicker: every train frame played as {1 + len(fk.SEEDS)} frames, "
          + ("in this process (pipeline.detect_frame was replaced here; worker processes would not see that)" if here else f"{args.jobs} processes")
          + " ...", file=sys.stderr, flush=True)
    return fk.measure_snapshot(fk.ArmDetect(cand), arm=cand.describe(), git=git, made=dt.date.today().isoformat(), jobs=1 if here else args.jobs)


def run_gate(args, cand: rp.Arm) -> int:
    """--gate and --save-baseline: the candidate arm alone, on every data set, against the stored baseline; then the
    flicker clause against the stored flicker run, unless --no-flicker."""
    if args.gate and args.save_baseline:
        raise SystemExit("--gate checks against the stored baseline, --save-baseline replaces it: give one of the two")
    if args.sets or args.split != "train" or args.home_protocol != "loso" or cand.is_vendor:
        raise SystemExit("--gate and --save-baseline always use every data set, the train frames, the leave-one-scene-out home "
                         "protocol and a detector arm: drop --sets / --split / --home-protocol / the vendor arm")
    path = Path(args.baseline) if args.baseline else gt.BASELINE_PATH
    fpath = path.parent / fk.FLICKER_PATH.name          # the stored flicker run and its margins live next to the baseline
    protected = gt.load_protected(path.parent / gt.PROTECTED_PATH.name)
    margins = gt.load_margins(path.parent / gt.MARGINS_PATH.name)
    fmargins = fk.load_margins(path.parent / fk.MARGINS_PATH.name)
    old = None
    if path.exists():
        try:
            old = gt.load_baseline(path)
        except ValueError as e:                 # a baseline of the first version (row counts): nothing to compare per barrel
            if args.gate:
                print(f"the stored baseline at {path} cannot be used: {e}")
                return 2
            print(f"note: the stored baseline cannot be compared with ({e}); it is replaced.\n")
    if args.gate and old is None:
        print(f"no stored baseline at {path}: save one first with  python barrels/tools/report.py --save-baseline")
        return 2
    fold = None                                 # the stored flicker run
    if not args.no_flicker and fpath.exists():
        try:
            fold = fk.load_baseline(fpath)
        except ValueError as e:
            if args.gate:
                print(f"the stored flicker baseline at {fpath} cannot be used: {e}")
                return 2
            print(f"note: the stored flicker baseline cannot be compared with ({e}); it is replaced.\n")
    if args.gate and not args.no_flicker and fold is None:
        print(f"no stored flicker baseline at {fpath}: save one first with  python barrels/tools/report.py --save-baseline  "
              "(or pass --no-flicker for the counts alone: a quick run, not the full check)")
        return 2
    rep = rp.make_report(cand, cand)            # the same arm twice = it runs once
    if not rep.rows:
        print("no labeled frames to check"); return 2
    try:
        now = gt.snapshot(rep, made=dt.date.today().isoformat())
    except ValueError as e:
        print(f"cannot check: {e}"); return 2
    fnow, fres = None, None                     # this run's flicker, and it against the stored one
    clause = fk.skipped("--no-flicker") if args.no_flicker else None
    if not args.no_flicker:
        fnow = flicker_run(args, cand, now["git"])
        if fold is not None:
            fres = fk.compare(fold, fnow, fmargins)
            clause = fres.clause()
    if args.gate:
        res = gt.compare(old, now, protected, margins)
        print(gt.format_gate(res, flicker=clause))
        return 0 if gt.all_passed(res, clause) else 1
    res = gt.compare(old, now, protected, margins) if old is not None else None
    if res is not None:
        print(gt.format_gate(res, title="NEW BASELINE against the one it replaces", flicker=clause))
    elif fres is not None:
        print(clause.text)
    lower = (res.lower if res is not None else []) + (fres.lower if fres is not None else [])
    failed = (res is not None and not res.passed) or (fres is not None and not fres.passed)
    if (failed or lower) and not args.force:
        print(f"\nNOT SAVED: the new run is lower than the stored baseline in: {', '.join(lower) or 'see RESULT'}. {path} "
              + (f"and {fpath.name} are" if fres is not None else "is") + " unchanged. "
              "A run that is lower inside its margin passes the check, but storing it would move the reference down. "
              "If this is intended (frames or labels changed, or the loss is accepted, and the lists above were read), repeat with --force.")
        return 1
    if res is not None or fres is not None:
        print()
    gt.save_baseline(now, path)
    print(f"baseline saved to {path} (git {now['git']}, {now['made']}; {len(now['frames'])} frames). Commit it.")
    if fnow is not None:
        fk.save_baseline(fnow, fpath)
        print(f"flicker baseline saved to {fpath} ({len(fnow['frames'])} frames x {fnow['runs']} runs). Commit it.")
    else:
        print(f"the flicker baseline was NOT saved (--no-flicker): {fpath} is {'unchanged' if fpath.exists() else 'still missing'}.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cand-model", default="default", help="candidate color model: config.json path, 'default', 'v1', or 'vendor' (default: default)")
    ap.add_argument("--base-model", default="previous", help="baseline color model: config.json path, 'default', 'previous' (default without contrast), 'v1', or 'vendor' (default: previous)")
    ap.add_argument("--cand-det", action="append", default=[], metavar="FIELD=VALUE", help="DetConfig override(s) for the candidate")
    ap.add_argument("--base-det", action="append", default=[], metavar="FIELD=VALUE", help="DetConfig override(s) for the baseline")
    ap.add_argument("--vendor", action="store_true",
                    help="compare the candidate with the robot's built-in detector: the same as --base-model vendor (frames with a vendor file only)")
    ap.add_argument("--places", action="store_true",
                    help="also print the run counted per placement and by place (each physical barrel once; a box on a barrel that fails the "
                         "strict rule counted once, not as a miss plus a false box); always on with a vendor arm, where the white tables "
                         "without vendor files get an ASSUMED row")
    ap.add_argument("--loose", action="store_true",
                    help="also print the two looser counts (found by overlap alone; found by position) for any two arms; always on with a vendor arm")
    ap.add_argument("--sets", default="", help="only these data sets, comma-separated (HOME, CAMPUS, DAVE or a {robot}_{light}_{surface} key)")
    ap.add_argument("--split", choices=("train", "test"), default="train", help="train (default). 'test' opens the held-out frames: only for a planned look")
    ap.add_argument("--home-protocol", choices=("loso", "fixed"), default="loso",
                    help="HOME frames: loso = leave-one-scene-out re-fit of the color model (the published home number; default); fixed = the model file as it is")
    ap.add_argument("--out", nargs="?", const="eval_report", default=None, metavar="NAME",
                    help="also write report.md / .csv / .json to results/<today>_<NAME>/ (NAME defaults to eval_report; an absolute path is used as it is)")
    ap.add_argument("--gate", action="store_true",
                    help="the never-regress check: run the candidate and compare it with the stored baseline; exit 1 when a protected set is worse by more than its margin")
    ap.add_argument("--save-baseline", action="store_true", help="store the candidate's run (normally today's defaults) as the baseline --gate compares with")
    ap.add_argument("--cand-no-contrast", action="store_true", help="the candidate without the contrast stage (the default until 2026-11-27)")
    ap.add_argument("--base-no-contrast", action="store_true", help="the baseline without the contrast stage (the default until 2026-11-27)")
    ap.add_argument("--force", action="store_true", help="with --save-baseline: replace the stored baseline even when the new run is lower somewhere")
    ap.add_argument("--baseline", default=None, metavar="PATH", help=f"the baseline file for --gate / --save-baseline (default: {gt.BASELINE_PATH})")
    ap.add_argument("--no-flicker", action="store_true",
                    help="with --gate / --save-baseline: skip the flicker clause (every train frame played as 11 frames; one to five minutes). "
                         "A quick run: the output says NOT CHECKED, and --save-baseline leaves the stored flicker run as it is")
    ap.add_argument("--jobs", type=int, default=4, help="worker processes for the flicker clause (default 4)")
    args = ap.parse_args(argv)
    try:
        cand = make_arm("candidate", args.cand_model, args.cand_det, contrast=not args.cand_no_contrast)
        if args.gate or args.save_baseline:
            return run_gate(args, cand)
        base = make_arm("baseline", VENDOR_WORD if args.vendor else args.base_model, args.base_det, contrast=not args.base_no_contrast)
    except ValueError as e:
        raise SystemExit(str(e))
    rep = rp.make_report(cand, base, split=args.split, only_sets=[x for x in args.sets.split(",") if x] or None,
                         home_protocol=args.home_protocol, loose=args.loose)
    if not rep.rows:
        if rep.vendor is not None:
            print(f"no frame to compare: none of the {sum(rep.vendor.total.values())} selected frames has a usable vendor file in {io.VENDOR_DIR}")
            for line in rp.vendor_lines(rep)[:2]:
                print(line)
        else:
            print("no labeled frames to report on")
        return 1
    print(rp.format_text(rep))
    places = args.places or rep.vendor is not None
    if places:
        print()
        print(rp.format_places(rep))
    if args.out is not None:
        out = Path(args.out) if Path(args.out).is_absolute() else cv.fresh_dir(io.PKG_ROOT / "results" / f"{dt.date.today().isoformat()}_{args.out}")
        rp.write_all(rep, out, title=f"Eval report: {cand.describe()}  vs  {base.describe()}", places=places and rep.placements is not None)
        print("written to", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
