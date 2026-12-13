# STATUS.md — where we are

**Updated:** 2026-12-12 (logic block L-a to L-g started; before it: 2026-12-10, block R1 to R6 done, C1s lead candidate). One screen. The plan is `TODO.md`; the week's story for Dave is `meetings/MEETING-2026-11-27.md`; the history before today is `archive/STATUS-before-2026-11-30.md`.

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

- **Logic block L-a to L-g running since 2026-12-12 (this bullet is replaced when it ends).** Exploration: no test look, no merge. Each item on its own `wip/exp-l…` branch, merged into `wip/versions`; bases C1s and N10S1. **Compute triage since 2026-12-13:** a full check costs hours of a job slot per version, so every candidate is screened on the clean photos (`check.py --clean`) and only one finalist per item gets the seeds, the gate, the flicker run and the camera-matched noise. State by L-number:
  - **L-d done:** most misses are color problems. Brightness 1 out, C1s misses 28.9 of 219: 19.8 not painted by any step (black table, ottoman, lamp 3), 4.5 logic, 4.6 a box that does not count. today 37.7 / 1.7 / 7.2, N10S1 12.8 / 6.0 / 5.3. Largest logic rule: the add-only rule against a box of the other color (1.5, L-a). Tables: `results/2026-12-12_ld_census/census.md` on `wip/versions`.
  - **L-d2 done, not adopted:** the four barrels are cut by the frame's side; only the stripe's flank shows, so the barrel reads farther and the bottom 12 to 20 px high. Reading the stripe's lowest row as the seam fixes them but breaks more whole stripes (C1s 7 gained, 9 lost; N10S1 FAIL at the glass table). Clean photos only.
  - **C2 and N2 planned** (`wip/exp-c2`, `experiments/2026-12-13_c2/PREREG.md`): the pieces that pass on the clean photos combined on C1s and on N10S1 + C1s's pieces; these two get the full check under both noises.
  - **L-a done, enters C2 and N2:** cause confirmed from the reason log; a box of the other color no longer blocks a new box when the two stand like one barrel in front of another. Clean photos: C1s +1.44 (5 gained, 0 lost), N10S1 +1.00 (1 / 0), today +0.33 (3 / 0); nothing else moves. Five frames, four of one wood-desk scene. No noise check yet.
  - **L-b** (stage 12 specks): running.
  - **L-c + L-e** (close-up path; the combinations never run): running.
  - **L-f done:** the asymmetric sandwich is not a finalist (today +1.4 on 7 lamp frames, C1s +0.1, N10S1 +0.9, two new boxes on cluttered empty frames; the Dave-like form puts a candidate on a clean empty frame). The per-part tables are the result: under a warm lamp the fixed colors paint almost no blue (saturation about 40 against 113) and lose lit orange over hue 13; stage 11 paints most of the rest. Old noise only.
  - **L-g** (the table from the bottom rows): running.

- **Logic block done 2026-12-10 (R1 to R6; `reports/OVERNIGHT-2026-12-10.md`; tables in `EXPERIMENTS.md`).** Every branch is merged into `wip/versions`, where each judged version runs by name; nothing is merged into `barrels`.
  - **Lead candidate C1s** (R1 + body-against-table proposer + touching boundary + still camera, median of 3 with sticky pixels): 184.8 of 219 (+16.7), count gate PASS under both noises. Flicker clause: PASS on the old noise, **FAIL on the camera-matched noise** on stray boxes that come and go (54 against today's 36, margin 11; 42 of them in dim scenes). Every barrel flicker number is still far better than today.
  - **The judge's photo noise had the wrong structure** (R6 shape 1): a calibrated model (`--noise cal`, off by default) leaves the count margins and verdicts unchanged and moves five of six flicker margins. Its dim part rests on 13 recorded frames.
  - **Follow-ups, 2026-12-10:** C1s's dim-scene strays come from stage 12 (31 of 54: specks on the dark cabinet at the bathroom tile, joined into boxes). C1s_bx (a stage-12 box must be there in the 2 frames before) passes the flicker clause under both noises with the same clean boxes, but loses 1 to 2 black-table barrels per noisy picture against C1s. R8 measured: C1s 298 ms a frame against today's 79. The gallery shows C1s and paints the new steps.
  - R1 PASS (177.7); flicker gate built; R2 cause found (hue limits); median of 3 + sticky pixels works; mean of four helps less; R3 part b small; R4 no clear difference; R5 R1A +5.7 over R1 with more strays; R6 color 2 in C1s, color 1, 3, 4, 5 and shape 2, 3 stopped at measuring.
  - **Waiting for Tanush** (report, "Decisions"): a still lamp recording (30 to 60 frames at the wood desk and the bathroom tile, `tm rec`); which noise the gate uses; strays as a count or a share, raw or shown; the C1s test look after the recording (`experiments/2026-12-10_test_look/PLAN-DRAFT.md`, not run); walkthroughs of the flicker gate, the calibrated noise and C1s; brightness 1 in `data/conditions.json`; add-only correction yes or no; C1s or C1s_bx (or a stage 12 that measures distance in noise units).

- **Plan from 2026-12-09 (`TODO.md`, R1–R8):** the liked package without correction; flicker structurally and in the gate; stripe cut-out; stage 11 half-hidden made safe; correction add-only; research chat; test look before any merge; speed last. No new data for now; brightness 1 out for now, brightness 3 in. Every detector version stays runnable side by side.

- **Research, done 2026-12-09 (R6; `reports/RESEARCH-2026-12-09.md`, reading only, nothing run on frames):** color constancy, local thresholding, robot-vision pipelines and light-proof color features, with sources. Shortlist, none changes a pixel: (1) the stripe test as a matched three-channel ratio, (2) the body against the table beside it, (3) the light's line measured from the lamp ladder, (4) weighted evidence in place of the hard brightness and saturation gates, (5) a contrast that glare cannot fake. **Waiting for Tanush and the navigator:** which become logic experiments.
- **Research, second round, done 2026-12-09 (R6; `reports/RESEARCH-2026-12-09-shape.md`, reading only, nothing run on frames, no robot connected):** edges and outlines, HOG-type and cascade detectors, shape as a verifier, the camera lock, frame averaging, with sources. **The camera cannot be locked by any public call** (vendor library and VEX pages read; open: whether white balance is set once at power-on). The lid is too flat to fit an ellipse beyond close-ups; this OpenCV build has no HOG or cascade classes. Shortlist: (1) a burst audit on the recordings we own, then a guarded mean of four frames (feeds R2), (2) outline support per part from the photo's edge directions, as a verifier for looser proposers (feeds R4), (3) what is around and inside the box, for the jar and the tin, (4) one short robot session (white balance at power-on, settle time, LEDs), a settle gate, four questions for VEX through Dave, (5) a linear template verifier with learning curves by place; it needs Tanush's and Dave's yes first, being a learned part. **Waiting for Tanush and the navigator:** which become logic experiments.
- **Research, short round, done 2026-12-12 (`reports/RESEARCH-2026-12-12.md`, reading only):** for L-f, L-g and Dave's adaptation idea. (1) Shading: the asymmetric sandwich has support; part of the lopsided stripe reading comes from the `+ 8` in the channel; measure that first, then judge strong side + same sign + a shadow check on the body bands. (2) The table from the bottom rows: histogram peaks of the masked band with a "no table" answer; a safe-range test from the share of clean table inside the added range and the peaks' distance to its edge. (3) Numbers from whole-photo statistics: the published systems switched among 2 to 5 settings on one field and were never tested at a new place; audit whether a statistic follows the light or the place first; a noise-tied strength floor is the candidate with a reason. **For the logic chat and the navigator** to pick up with L-f and L-g.
- **Tanush, at the robot:** the live rate (`camview.measure_rate(robot)`); a glance that `b` hides the vendor's boxes; frames of the backlit black table (TODO F2).
- **Shoot:** the gray wood table under a warm lamp; side cuts, close-ups, touching pairs at every place.
- **Dave:** approve the viewer's `b` key; the questions in `TODO.md`, "Ask Dave".
- **Logic, done 2026-12-02 (the experiment block, `reports/OVERNIGHT-2026-12-02.md`):** the stack S4 on `wip/exp-stack` (image correction + frame edge + stage 12) finds 180.4 of 219 against 168.1, above the noise on every re-shot photo, gate PASS, no box on a clean empty frame; 3.5× slower, a few new wrong boxes. **Waiting for Tanush:** adopt S4, the cautious S3, or neither; a test look first. Later: F1 part two, P4.
- **Logic, done 2026-12-03 (overnight; report in chat):** flicker part (b) on `wip/exp-flicker` (edge blend + live hysteresis; flickering barrels 60 → 39, black-table recording gaps 7 → 0, gate PASS). The stack with the edge blend, S3F on `wip/exp-stack-flicker`: 182.9 of 219, worst noise seed +8.17, stray boxes 2.53 (today 3.02), gate PASS, 191 ms a frame. **Waiting for Tanush:** pick (S3F recommended), a planned test look, then a walkthrough.
- **Logic, done 2026-12-04 (report in chat; `experiments/2026-12-04_color/ENTRY.md` on `wip/exp-color`):** the color windows widened only in barrel-sized patches, on top of S3F, with the side blend: candidate N10S1 finds 189.2 of 219 (S3F 182.9, today 168.1), six noise seeds PASS (worst +9.14), stray boxes 2.72, gate PASS, black table 21 of 26, normal light unchanged. Flicker with the live setup (hints in three stages, tracker hold 3): shown jumps under noise 89 → 29, recordings gaps 12 → 3, shown on/off 38 → 23; a flicker gate exists as an experiment. About 3.5 × slower. **Waiting for Tanush:** look at the gallery, pick, a planned test look, then a walkthrough.
- **The venv** broke when Homebrew upgraded Python (3.13.9 → 3.13.15); re-pointed 2026-12-02 to Homebrew's stable path, tests pass.

## Measuring

`tools/judge.py` (the one pass rule), `tools/report.py --places` (each barrel once), `--vendor`, `--gate` (never-regress, all ten places protected, margins from color, contrast and photo-noise changes in `results/baseline/margins.json`: found +5.70 / −4.75, boxes off a barrel +6.17, a box on a clean empty frame always fails). Test frames only in a pre-registered planned look.
