# barrels — a barrel detector for the VEX AIM robot

One 640×480 camera image in, the same image out with one box around every barrel, yellow for an orange barrel and green for a blue one. The bottom edge of each box is the number the robot's world map will eventually use, so it is the edge that has to be right. Research project: Tanush Aggarwal (CMU SCS) with Prof. David Touretzky, fall 2026. The spec is `docs/PROBLEM.md`.

Where it stands (2026-11-09): the color front end is the **hs model** (a hue range and an HSV-saturation floor per barrel color, read once off labeled frames; nothing estimated from the image), the detector is the **stripe-anchored** one with this weekend's hardening. On the 21 campus training frames it scores **0.99** mean F1 under the strict rule (overlap ≥ ½ and bottom edge within a tenth of the height) against 0.41 for the previous front end, home 0.93 unchanged, nothing drawn on any empty frame. First live run with Dave on 2026-11-09 found two detector bugs (thin boxes; a close-up hidden by a far barrel), both fixed the same day. This week: generalize to many lights, tables (wood included) and clutter, and look at hue/saturation histograms as the ground for an adaptive front end. Current state and the task list: `docs/STATUS.md`, `docs/TODO.md`.

Since 2026-11-27 the default path is **three steps in one call, `pipeline.detect_frame(frame)`**: the color step, the detector, and **the stripe by contrast** (`src/barrels/contrast.py`), which finds a barrel the fixed colors missed from a stripe that is bluer (or redder) than the body above and below it, paints that barrel in its own colors and adds its box. On the ordinary train frames: 135.4 → 156.6 of 172 placements, no barrel lost, no box on an empty frame. Everything that detects a frame (the photo tool, the live programs, the eval table, the gate, the judge) goes through it.

## Setup

```zsh
source ~/Desktop/Celeste/setup.zsh        # the venv (Python 3.13, numpy, OpenCV, pytest) + aim_fsm on the path
pip install -e barrels                     # once, from the repo root; the package is `barrels`
```

## The commands

```zsh
cd barrels && python -m pytest                                              # 1. the tests (infrastructure only); a full run ends with the eval report table (≈ 15 s; BARRELS_NO_REPORT=1 skips it)
python barrels/tools/detect_image.py barrels/data/raw/4A8B_window_light_touch_02.png   # 2. the detector on a photo (pipeline.detect_frame: colors, detector, contrast) → results/detect_image/<stem>_boxes.png
python barrels/tools/segment_image.py barrels/data/raw/4A8B_window_light_touch_02.png  # 3. the color segmentation alone → results/segment_image/
python barrels/experiments/2026-11-08_seg_hs_v2/run.py                      # 4. reproduce the headline numbers (v1 front end vs hs, home + campus, ≈ 1 min)
cd barrels/live && simple_cli BarrelViewer                                  # 5. live on the robot, per frame (robot on, setup.zsh sourced; docs/RUNBOOK.md)
cd barrels/live && simple_cli BarrelTracker                                 # 5b. live, boxes that persist (shown after 3 of the last 4 frames agree)
cd barrels/live && simple_cli BarrelCam                                     # 5c. our boxes in the normal camera viewer (tm on / tm off)
python barrels/tools/box_tool.py --filter window                            # 6. draw the ground-truth boxes on new frames (--proposed: only frames with Claude's proposal; a accepts, r rejects)
python barrels/tools/box_look.py <stem> --out /tmp/look.png [--zoom x0,y0,x1,y1] [--boxes draft.json [--save]]   # 6a. for a Claude session: the frame with a pixel grid, to propose boxes by looking (train frames only)
python barrels/tools/hs_slider.py --filter window_light                     # 6b. set the color thresholds by hand on a frame (six sliders, live segmentation + boxes) → data/labels/<stem>_hs.json
python barrels/tools/report.py                                              # 7. ONE TABLE: data set × scenario, candidate vs baseline + delta (train frames; ≈ 10 s; --help for the arms)
python barrels/tools/report.py --vendor                                     # 7b. the same table against the robot's built-in (vendor) detector, on the frames that have a vendor file
python barrels/tools/report.py --places                                     # 7b'. the same run counted per placement and by place (each physical barrel once; a misplaced box once); always printed with --vendor
python barrels/tools/report.py --gate                                       # 7c. the never-regress check, with a margin: PASS / FAIL against results/baseline/baseline.json (run before every merge; --save-baseline after one)
python barrels/tools/judge.py --cand-det stripe_merge=1.68                 # 7c'. THE STANDARD PASS RULE: a candidate (DetConfig fields, a model file, --cand-callable file.py:fn, or --cand-fit file.py:fn for leave one place out) against today -> PASS / FAIL / NO CLEAR DIFFERENCE (≈ 25 s; --base-previous = against the default before the contrast stage)
python barrels/experiments/2026-11-24_vendor/run.py                        # 7d. ours vs the vendor per condition on the real vendor files, with a check of the files; summary.md in results/<today>_vendor/
python barrels/experiments/run_all.py                                       # 7e. the nightly run: tests, gate, eval table, vendor, adaptive rule (if present) -> ONE page results/<today>_run_all/summary.md
```

In the live programs, type `tm seg`, `tm boxes` or `tm both` at the `C>` prompt to switch between the segmentation (non-barrel pixels dimmed, plus a second window with only the segmented pixels) and the boxes; `tm save` / `tm rec` write raw frames to `barrels/live/snapshots/` for importing (`docs/RUNBOOK.md`); `tm save` also writes what the robot's built-in detector reported for the frame (`robot_snapN_vendor.json`), which `tools/import_snaps.py` moves to `data/vendor/`.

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
| the robot: setup, wifi, the live feed | `docs/RUNBOOK.md` |
| the working rules for Claude Code | `CLAUDE.md` |

Older write-ups (meeting briefs, overnight summaries, the v1 summary) are in `docs/archive/`.

## Layout

`src/barrels/` the package · `tools/` one CLI per job · `live/` the robot programs · `experiments/<date>_<name>/` one script per experiment · `results/<date>_<name>/` what it wrote · `data/` frames, labels, splits · `tests/` · `docs/`. Details and a module table: `docs/ARCHITECTURE.md`.
