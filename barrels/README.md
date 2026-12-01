# barrels — a barrel detector for the VEX AIM robot

One 640×480 camera image in, the same image out with one box around every barrel, yellow for an orange barrel and green for a blue one. The bottom edge of each box is the number the robot's world map will eventually use, so it is the edge that has to be right. Research project: Tanush Aggarwal (CMU SCS) with Prof. David Touretzky, fall 2026. The spec is `docs/PROBLEM.md`.

**Now (2026-11-30).** Photo in, boxes out is one call, `pipeline.detect_frame(frame)`: (1) the color step, the **hs model** `eb863d84` (a hue range and an HSV-saturation floor per barrel color, fit once; nothing estimated from the image, no pixel corrected); (2) the **detector**, ten named stages anchored on the barrel's stripe, 18 numbers, no switches; (3) **the stripe by contrast** (`src/barrels/contrast.py`), which finds a barrel the fixed colors missed from a stripe bluer (or redder) than the body above and below it, and adds its box. Everything that detects a frame goes through it: the photo tool, the live programs, the `b` key in Dave's camera viewer, the eval table, the gate, the judge. On the train frames: campus 35 of 35, home 28 of 29, ordinary conditions 156.6 of 172 placements (vendor comparison on six places: ours 92.3, vendor 83.3 of 108), no box on any empty frame. Current state and tasks: `docs/STATUS.md`, `docs/TODO.md`.

## Setup

```zsh
source ~/Desktop/Celeste/setup.zsh        # the venv (Python 3.13, numpy, OpenCV, pytest) + aim_fsm on the path
pip install -e barrels                     # once, from the repo root; the package is `barrels`
```

## The commands

```zsh
cd barrels && python -m pytest                                              # 1. the tests (infrastructure only); a full run ends with the eval report table (≈ 15 s; BARRELS_NO_REPORT=1 skips it)
python barrels/tools/detect_image.py barrels/data/raw/4A8B_window_light_touch_02.png   # 2. the detector on a photo (pipeline.detect_frame: colors, detector, contrast) → results/detect_image/<stem>_boxes.png
python barrels/tools/segment_image.py barrels/data/raw/4A8B_window_light_touch_02.png  # 3. the color step alone → results/segment_image/
cd barrels/live && simple_cli BarrelViewer                                  # 4. live on the robot, per frame (robot on, setup.zsh sourced; docs/RUNBOOK.md)
cd barrels/live && simple_cli BarrelTracker                                 # 4b. live, boxes that persist (shown after 3 of the last 4 frames agree)
simple_cli                                                                  # 4c. from vex-aim-tools/: Dave's camera viewer; press b in it for our boxes (not yet checked live)
python barrels/tools/box_tool.py --filter window                            # 6. draw the ground-truth boxes on new frames (--proposed: only frames with Claude's proposal; a accepts, r rejects)
python barrels/tools/box_look.py <stem> --out /tmp/look.png [--zoom x0,y0,x1,y1] [--boxes draft.json [--save]]   # 6a. for a Claude session: the frame with a pixel grid, to propose boxes by looking (train frames only)
python barrels/tools/hs_slider.py --filter window_light                     # 6b. set the color thresholds by hand on a frame (six sliders, live segmentation + boxes) → data/labels/<stem>_hs.json
python barrels/tools/report.py                                              # 7. ONE TABLE: data set × scenario, today vs the v1 front end + delta (train frames; --sets HOME,CAMPUS ≈ 20 s; --help for the arms)
python barrels/tools/report.py --vendor                                     # 7b. the same table against the robot's built-in (vendor) detector, on the frames that have a vendor file
python barrels/tools/report.py --places                                     # 7b'. the same run counted per placement and by place (each physical barrel once; a misplaced box once); always printed with --vendor
python barrels/tools/report.py --gate                                       # 7c. the never-regress check, with a margin: PASS / FAIL against results/baseline/baseline.json (run before every merge; --save-baseline after one)
python barrels/tools/judge.py --cand-det stripe_merge=1.68                 # 7c'. THE STANDARD PASS RULE: a candidate (DetConfig fields, a model file, --cand-callable file.py:fn, or --cand-fit file.py:fn for leave one place out) against today -> PASS / FAIL / NO CLEAR DIFFERENCE (≈ 50 s; --base-previous = against the default before the contrast stage)
python barrels/experiments/2026-11-24_vendor/run.py                        # 7d. ours vs the vendor per condition on the real vendor files, with a check of the files; summary.md in results/<today>_vendor/
python barrels/tools/vs_vendor.py --all                                     # 7d'. ours vs the vendor as pictures, a chart and an index page (train frames)
python barrels/experiments/run_all.py                                       # 7e. the nightly run: tests, gate, eval table, vendor, adaptive rule (if present) -> ONE page results/<today>_run_all/summary.md
```

In Dave's camera viewer, `b` turns our boxes on and off (`src/barrels/camview.py`); at the `C>` prompt `from barrels import camview; camview.measure_rate(robot)` measures the live rate. In the live programs, type `tm seg`, `tm boxes` or `tm both` at the `C>` prompt to switch between the segmentation (non-barrel pixels dimmed, plus a second window with only the segmented pixels) and the boxes; `tm save` / `tm rec` write raw frames to `barrels/live/snapshots/` for importing (`docs/RUNBOOK.md`); `tm save` also writes what the robot's built-in detector reported for the frame (`robot_snapN_vendor.json`), which `tools/import_snaps.py` moves to `data/vendor/`.

## Where to read

| want | read |
|---|---|
| the one-page explanation of how it works | `docs/HOW-IT-WORKS-SHORT.md` |
| the same with worked numbers, per module | `docs/HOW-IT-WORKS.md` |
| the detector check by check: every stage, every number, and why (no on/off switches since 2026-11-26; the stripe by contrast is stage 11 since 2026-11-27) | `docs/DETECTOR-MAP.md` |
| how the files fit together (diagrams) | `docs/ARCHITECTURE.md` |
| what we are building, exactly | `docs/PROBLEM.md` (the spec), `docs/constraints.md` (the physical facts), `docs/EVAL.md` (how it is scored) |
| what happened and why | `docs/EXPERIMENTS.md` (every experiment, newest first), `docs/DECISIONS.md` (every decision, with alternatives) |
| the data: naming, labels, splits, what to shoot | `docs/DATA.md` |
| the robot: setup, wifi, the live feed, the `b` key | `docs/RUNBOOK.md` |
| meetings with Dave | `docs/meetings/` (`MEETING-<date>.md`) |
| overnight notes, reports, the 2026-11-26 review, histograms | `docs/reports/` |
| the working rules for Claude Code | `CLAUDE.md` |

Superseded docs (the detector before the collapse, the v1 summary, the old handoff) are in `docs/archive/`, never edited.

## Layout

`src/barrels/` the package · `tools/` one CLI per job · `live/` the robot programs · `experiments/<date>_<name>/` one script per experiment · `results/<date>_<name>/` what it wrote · `data/` frames, labels, splits · `tests/` · `docs/`. Details and a module table: `docs/ARCHITECTURE.md`.
