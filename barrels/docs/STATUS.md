# STATUS.md — where we are

**Updated:** 2026-12-03. One screen. The plan is `TODO.md`; the week's story for Dave is `meetings/MEETING-2026-11-27.md`; the history before today is `archive/STATUS-before-2026-11-30.md`.

## What runs

`pipeline.detect_frame(frame)`: the fixed hs colors `eb863d84` (orange hue 3–13, S ≥ 140; blue hue 103–119, S ≥ 113), then the detector (ten stages, 18 numbers, no switches, with the slack rule), then stage 11, the stripe by contrast (default since 2026-11-27). Camera `AIM_4A8B6118_BOXFIT`. Stage by stage, what is OpenCV and what is our code: `HOW-IT-WORKS-SHORT.md`. Every check: `DETECTOR-MAP.md`.

## Numbers

| what | ours | vendor |
|---|---|---|
| train frames, every condition judged since 2026-12-01: 219 placements at 10 places (each barrel once) | 168.1 (140.6 without contrast) | — |
| weakest places | black table 5.0 of 26, wood desk 8.8 of 21 | — |
| 6 measured places, 108 placements (train) | 92.3 | 83.3 |
| test look 2026-11-27: frames with vendor files, barrels found | 18 of 32 | 23 of 32 |
| test look: home / campus | 9 of 9 / 22 of 24 | assumed perfect |
| boxes on an empty frame (train and test) | none | — |
| time per frame, laptop (154 frames) | 81 ms mean since the speed-up (was 105), about 12 a second | — |

## Live

`BarrelViewer` and `BarrelTracker` in their own windows; the `b` key in Dave's camera viewer (checked on the robot 2026-12-02; it now hides the vendor's boxes, not yet seen live). Seen live: boxes flicker under very small changes (TODO F1); `camview.measure_rate(robot)` for the live rate (**not yet run**). Commands: `RUNBOOK.md`.

## Open

- **Tanush, at the robot:** the live rate (`camview.measure_rate(robot)`); a glance that `b` hides the vendor's boxes; frames of the backlit black table (TODO F2).
- **Shoot:** the gray wood table under a warm lamp; side cuts, close-ups, touching pairs at every place.
- **Dave:** approve the viewer's `b` key; the questions in `TODO.md`, "Ask Dave".
- **Logic, done 2026-12-02 (the experiment block, `reports/OVERNIGHT-2026-12-02.md`):** the stack S4 on `wip/exp-stack` (image correction + frame edge + stage 12) finds 180.4 of 219 against 168.1, above the noise on every re-shot photo, gate PASS, no box on a clean empty frame; 3.5× slower, a few new wrong boxes. **Waiting for Tanush:** adopt S4, the cautious S3, or neither; a test look first. Later: F1 part two, P4.
- **Logic, done 2026-12-03 (overnight; report in chat):** flicker part (b) on `wip/exp-flicker` (edge blend + live hysteresis; flickering barrels 60 → 39, black-table recording gaps 7 → 0, gate PASS). The stack with the edge blend, S3F on `wip/exp-stack-flicker`: 182.9 of 219, worst noise seed +8.17, stray boxes 2.53 (today 3.02), gate PASS, 191 ms a frame. **Waiting for Tanush:** pick (S3F recommended), a planned test look, then a walkthrough.
- **The venv** broke when Homebrew upgraded Python (3.13.9 → 3.13.15); re-pointed 2026-12-02 to Homebrew's stable path, tests pass.

## Measuring

`tools/judge.py` (the one pass rule), `tools/report.py --places` (each barrel once), `--vendor`, `--gate` (never-regress, all ten places protected, margins from color, contrast and photo-noise changes in `results/baseline/margins.json`: found +5.70 / −4.75, boxes off a barrel +6.17, a box on a clean empty frame always fails). Test frames only in a pre-registered planned look.
