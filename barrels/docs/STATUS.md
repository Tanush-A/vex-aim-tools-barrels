# STATUS.md — where we are

**Updated:** 2026-12-09 (logic block: R1, R3, R4, R5 done; the noise warning). One screen. The plan is `TODO.md`; the week's story for Dave is `meetings/MEETING-2026-11-27.md`; the history before today is `archive/STATUS-before-2026-11-30.md`.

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

- **Logic block running since 2026-12-09 (this line is replaced when it ends). State by R-number:** every branch below is merged into `wip/versions`, where each judged version runs by name; nothing is merged into `barrels`. Log: `EXPERIMENTS.md`, entry of 2026-12-09.
  - **Warning first (R6 shape 1, burst audit):** the simulated photo noise behind every margin has the right size but the wrong structure (real noise is blocky and brightness-dependent; its whole-frame jitter is smaller). Verdicts below are on the old margins. A calibrated model and re-measured margins are running (`wip/exp-noise-calib`).
  - **R1 done:** 177.7 of 219 (+9.6), weak noise PASS (5 of 6), gate PASS; R1_live meets every clause of its plan. The new flicker gate fails it on stray boxes that come and go.
  - **R2:** flicker gate built (`report.py --gate`; today PASS; R1, S3F, N10S1 fail on blinking stray boxes only). Switches traced: the blends in R1 already made them gradual; nothing new adopted. Why noise flips the mask: 72 % of flips at two hue limits (orange 13, blue 103) on weakly colored lamp-lit paint; the median of the last 3 frames plus sticky pixels cuts R1's flickering barrels 45 → 28 with no seed FAIL (`wip/exp-r2-mask`). The guarded mean of four frames removes 25 to 33 % of flickering barrels on every version but not what the viewer sees switch on and off; the real still recordings (daylight only) show no flicker to remove (`wip/exp-r2-average`).
  - **R3 done:** part b (a stripe marks where a barrel ends) keeps every barrel and helps touching frames a little; no clear difference. Part a dropped.
  - **R4 done:** the half pass with a stripe-width rule drops tins and lozenges; no clear difference on any base; not recommended now. Shape checks (outline from edge directions, surround) on its added boxes stopped at the measuring step: they cost half-hidden barrels.
  - **R5 done:** add-only correction R1A finds 183.4 (+5.7 over R1, PASS), keeps every R1 barrel, more stray boxes; no light rule.
  - **Combined, 2026-12-10 (`wip/exp-c1`):** C1s = R1 + body proposer + touching boundary + still camera (median of 3, sticky pixels): 184.8 of 219 (+16.7), six seeds PASS, count gate PASS, **flicker clause PASS** (flickering 60 → 27), no clean-empty box. The first version to pass everything, on the old noise; the camera-matched re-check runs.
  - **R6 color:** ranks 1, 3, 4 and 5 stopped at their measuring steps; rank 2 (body against the table): the add-only proposer finds +6.7 on R1 with nothing lost and no new stray box, clean PASS, seeds no clear difference. Shape 2 and 3 stopped at measuring; shape 1 (frame averaging) running under R2.

- **Plan from 2026-12-09 (`TODO.md`, R1–R8):** the liked package without correction; flicker structurally and in the gate; stripe cut-out; stage 11 half-hidden made safe; correction add-only; research chat; test look before any merge; speed last. No new data for now; brightness 1 out for now, brightness 3 in. Every detector version stays runnable side by side.

- **Research, done 2026-12-09 (R6; `reports/RESEARCH-2026-12-09.md`, reading only, nothing run on frames):** color constancy, local thresholding, robot-vision pipelines and light-proof color features, with sources. Shortlist, none changes a pixel: (1) the stripe test as a matched three-channel ratio, (2) the body against the table beside it, (3) the light's line measured from the lamp ladder, (4) weighted evidence in place of the hard brightness and saturation gates, (5) a contrast that glare cannot fake. **Waiting for Tanush and the navigator:** which become logic experiments.
- **Research, second round, done 2026-12-09 (R6; `reports/RESEARCH-2026-12-09-shape.md`, reading only, nothing run on frames, no robot connected):** edges and outlines, HOG-type and cascade detectors, shape as a verifier, the camera lock, frame averaging, with sources. **The camera cannot be locked by any public call** (vendor library and VEX pages read; open: whether white balance is set once at power-on). The lid is too flat to fit an ellipse beyond close-ups; this OpenCV build has no HOG or cascade classes. Shortlist: (1) a burst audit on the recordings we own, then a guarded mean of four frames (feeds R2), (2) outline support per part from the photo's edge directions, as a verifier for looser proposers (feeds R4), (3) what is around and inside the box, for the jar and the tin, (4) one short robot session (white balance at power-on, settle time, LEDs), a settle gate, four questions for VEX through Dave, (5) a linear template verifier with learning curves by place; it needs Tanush's and Dave's yes first, being a learned part. **Waiting for Tanush and the navigator:** which become logic experiments.
- **Tanush, at the robot:** the live rate (`camview.measure_rate(robot)`); a glance that `b` hides the vendor's boxes; frames of the backlit black table (TODO F2).
- **Shoot:** the gray wood table under a warm lamp; side cuts, close-ups, touching pairs at every place.
- **Dave:** approve the viewer's `b` key; the questions in `TODO.md`, "Ask Dave".
- **Logic, done 2026-12-02 (the experiment block, `reports/OVERNIGHT-2026-12-02.md`):** the stack S4 on `wip/exp-stack` (image correction + frame edge + stage 12) finds 180.4 of 219 against 168.1, above the noise on every re-shot photo, gate PASS, no box on a clean empty frame; 3.5× slower, a few new wrong boxes. **Waiting for Tanush:** adopt S4, the cautious S3, or neither; a test look first. Later: F1 part two, P4.
- **Logic, done 2026-12-03 (overnight; report in chat):** flicker part (b) on `wip/exp-flicker` (edge blend + live hysteresis; flickering barrels 60 → 39, black-table recording gaps 7 → 0, gate PASS). The stack with the edge blend, S3F on `wip/exp-stack-flicker`: 182.9 of 219, worst noise seed +8.17, stray boxes 2.53 (today 3.02), gate PASS, 191 ms a frame. **Waiting for Tanush:** pick (S3F recommended), a planned test look, then a walkthrough.
- **Logic, done 2026-12-04 (report in chat; `experiments/2026-12-04_color/ENTRY.md` on `wip/exp-color`):** the color windows widened only in barrel-sized patches, on top of S3F, with the side blend: candidate N10S1 finds 189.2 of 219 (S3F 182.9, today 168.1), six noise seeds PASS (worst +9.14), stray boxes 2.72, gate PASS, black table 21 of 26, normal light unchanged. Flicker with the live setup (hints in three stages, tracker hold 3): shown jumps under noise 89 → 29, recordings gaps 12 → 3, shown on/off 38 → 23; a flicker gate exists as an experiment. About 3.5 × slower. **Waiting for Tanush:** look at the gallery, pick, a planned test look, then a walkthrough.
- **The venv** broke when Homebrew upgraded Python (3.13.9 → 3.13.15); re-pointed 2026-12-02 to Homebrew's stable path, tests pass.

## Measuring

`tools/judge.py` (the one pass rule), `tools/report.py --places` (each barrel once), `--vendor`, `--gate` (never-regress, all ten places protected, margins from color, contrast and photo-noise changes in `results/baseline/margins.json`: found +5.70 / −4.75, boxes off a barrel +6.17, a box on a clean empty frame always fails). Test frames only in a pre-registered planned look.
