# R1: the liked package, without image correction (result, 2026-12-09)

Plan: `PREREG.md` in this folder, committed before the run (6ba3947). Command:
`python experiments/versions/check.py R1 R1_live S3F N10S1 N10S1_live --jobs 5`. Train frames only; no test frame, no
frame of Dave's. Results: `results/versions/<name>/summary_vs_today.md`.

**Harness check.** S3F gives 182.89 and N10S1 189.17, the numbers of their own experiments. The new check command
reproduces them.

## The pass rule against today (219 placements)

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 177.67 | +9.59 | 23 / 1 | 3.02 -> 3.72 | 0 | 0.0 -> 0.0 |
| seed 1 | PASS | 172.79 -> 178.89 | +6.09 | 17 / 2 | 4.24 -> 4.94 | 0 | 0.2 -> 0.2 |
| seed 2 | PASS | 171.80 -> 177.56 | +5.76 | 18 / 1 | 6.01 -> 7.37 | 0 | 0.4 -> 0.4 |
| seed 3 | PASS | 172.43 -> 183.03 | +10.59 | 22 / 1 | 4.19 -> 5.14 | 0 | 0.4 -> 0.4 |
| seed 4 | PASS | 172.27 -> 179.53 | +7.26 | 21 / 1 | 5.44 -> 6.76 | 0 | 0.4 -> 0.6 |
| seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 173.31 | +5.07 | 17 / 2 | 4.98 -> 5.23 | 0 | 0.4 -> 0.4 |
| seed 6 | PASS | 173.41 -> 180.03 | +6.62 | 19 / 1 | 6.16 -> 7.82 | 0 | 1.4 -> 2.4 |

Gate: PASS (lower inside the margin: glass, bathroom). No box on a clean empty frame in any run.

Gained (clean): black table by the window 7, lamp-lit wood desk 9 (brightness 3 and 6), bathroom tile under lamps 3,
ottoman under lamps 3, glass by the window 1, gray table with clutter 1. Lost: 1 (a blue barrel cut by the frame edge,
gray table). Normal light: unchanged.

## Flicker on still frames (each frame played 11 times; brightness 1 left out; the same with it)

| version | flickering / ever found | share | edge moves > 10 % | shown on/off | shown jumps | found, mean | boxes off a barrel, mean |
|---|---|---|---|---|---|---|---|
| today | 60 / 391 | 15.3 % | 103 | 17 | 89 | 367.9 | 16.7 |
| R1 | 45 / 406 | 11.1 % | 70 | **23** | 51 | 386.1 | 21.3 |
| R1_live | 45 / 406 | 11.1 % | 72 | 8 | 56 | 387.3 | 21.9 |
| S3F | 63 / 425 | 14.8 % | 117 | 20 | 86 | 404.4 | 17.6 |
| N10S1 | 60 / 433 | 13.9 % | 98 | 31 | 57 | 411.1 | 17.6 |
| N10S1_live | 53 / 436 | 12.2 % | 101 | 15 | 28 | 416.9 | 16.7 |

## Verdict against the plan

| condition | R1 | R1_live |
|---|---|---|
| clean PASS | yes | yes |
| no noise seed FAIL | yes, weak (5 PASS, 1 NO CLEAR DIFFERENCE) | the same |
| gate PASS, no clean-empty box | yes | yes |
| flicker share not above today | yes (11.1 against 15.3 %) | yes |
| shown on/off not above today | **no (23 against 17)** | yes (8) |
| shown jumps not above today | yes (51 against 89) | yes (56) |

**R1 alone misses one pre-registered condition:** through today's tracker, a shown barrel switches on or off 23 times
against 17. **R1_live meets every condition.** It is R1 with the live pieces (hints from the last frame in stage 11
and stage 12, the tracker holds a shown barrel 3 frames), which change no single-frame answer. So the candidate for a
test look is R1_live, with a weak noise result.

Hypothesis (+7) came out at +9.59. R1 has the fewest flickering barrels and edge moves of every version, but under
noise it puts about 27 % more boxes off a barrel than today (21.3 against 16.7 per 11 runs); on the clean frames 3.72
against 3.02, inside the margin of +6.17.

Not judged here, as planned: the close-up yield and the two-color close-up (Tanush decides later).

## Addendum: the same versions through the new flicker gate (merged `wip/versions`, 2026-12-09)

`check.py R1 R1_live R1A R1AP --fresh` after every branch of the block was merged. Found, seeds and the count gate
reproduce exactly (R1 177.67, R1A 183.39, R1AP 186.64); today is still identical to `pipeline.detect_frame`.
The flicker clause (margins from `results/baseline/flicker_margins.json`) fails all four on one number only:

| version | steady barrels | flickering share | stray boxes that come and go (raw; margin 6) | the same, as shown through the tracker | shown on/off | shown jumps |
|---|---|---|---|---|---|---|
| today | 331 | 15.4 % | 22 | 9 | 11 of 390 | 45 of 388 |
| R1 | 361 | 11.1 % | **38** | 16 | 13 of 406 | 25 of 405 |
| R1_live | 361 | 11.1 % | **42** | 13 | 6 of 406 | 29 of 406 |
| R1A | 377 | 11.1 % | **54** | 20 | 11 of 422 | 30 of 421 |
| R1AP | 378 | 11.5 % | **56** | 20 | 14 of 428 | 30 of 424 |

The gate counts stray boxes in the detector's raw output. What a viewer sees is the tracker's output, where R1_live
blinks 13 stray boxes against today's 9. Which of the two the gate should judge is Tanush's decision.
