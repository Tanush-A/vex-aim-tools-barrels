# R6 rank 5: a HOG template as a verifier, with learning curves (2026-12-09)

Branch `wip/exp-r6-hog` (from `barrels`; nothing merged). Plan: `PREREG.md` (committed before any judged run; one
wording fix afterwards: gray is taken from the BGR photo, same weights, because `Frame.rgb` is int16). Outputs:
`results/2026-12-09_hog_verifier/` (`measure.md`, `analyze.json`, `judged.json`, `listing.md`, `gate_*.md`,
`judge_*/`, `judgetool_*/`, `template.png`, `curves.png`; the per-frame cache is not committed).

**Verdict: do not adopt. The verifier works as a shape score, but there is almost nothing for it to remove, and the
barrels it drops are real.** Stop condition 2 fired for N10S1 and N10S1_H0 (the wood desk loses one placement).

## What was run

The versions `today`, `today_H0` (stage 11 on half-hidden barrels, no check), `N10S1` (wider color windows in
barrel-sized patches) and `N10S1_H0`, from `wip/exp-r4-half` @ 6339508 (a detached worktree; `collect.py`), on the
261 ordinary train frames, clean and on noise seeds 1 to 6. `today` matched `pipeline.detect_frame` on every frame.
The verifier: the box plus 20 % on each side, gray, 40 x 40, HOG (4-px cells, 9 unsigned bins, 2 x 2 blocks, L2-Hys,
2916 numbers), the closed-form template of Hariharan, Malik and Ramanan (2012), removal under the 1st percentile of
the training true boxes' scores. numpy only. Fitted on 474 labelled barrels + mirrors against 2337 negatives (boxes on
nothing plus 10 random boxes a frame) when all places are used.

## Step 1: what there was to remove (clean, brightness 1 out, 231 frames)

| version | true boxes | on nothing | second box | wrong color |
|---|---|---|---|---|
| today | 379 | 6 | 1 | 6 |
| today_H0 | 401 | 12 | 1 | 6 |
| N10S1 | 422 | 10 | 2 | 1 |
| N10S1_H0 | 431 | 16 | 2 | 1 |

The boxes on nothing are mostly the jar on the glass table (an orange-and-blue label) and, for N10S1, the same jar on
the bathroom tile.

## What the verifier removes (leave one place out, clean, brightness 1 out)

| version | true boxes lost | on nothing removed | wrong color / second removed |
|---|---|---|---|
| today | 3 of 379 | 3 of 6 | 2 / 0 |
| today_H0 | 6 of 401 | 5 of 12 | 2 / 0 |
| N10S1 | 8 of 422 | 2 of 10 | 1 / 1 |
| N10S1_H0 | 8 of 431 | 2 of 16 | 1 / 1 |

It loses about as many true boxes as it removes wrong ones. The true boxes it loses are all shapes the 40 x 40 template
has seen too rarely: the barrel held up to the camera and cut by the bottom of the frame (`*_held_01`, all five lamps
at the wood desk and on campus), close-ups (`lampmid3_ottoman_close_01`), barrels cut by the left edge
(`*_wood_core_01`, today_H0). The wrong boxes it cannot remove are the jar on the bathroom tile: it scores +46 to +96,
far above most barrels (threshold about −64). To edges in gray, a jar with an orange-and-blue label is a barrel. Moving
the threshold does not help (0.5th percentile: 2 lost / 2 removed for today; 2nd: 9 lost / 5 removed).

## Judged

| version | LOPO, all 261 (`tools/judge.py`) | LOPO in scope | leave one light out | seeds 1–6 in scope | gate (verified / plain) |
|---|---|---|---|---|---|
| today | NO CLEAR DIFFERENCE | NO CLEAR, found −1.25, boxes off 3.35 → 1.65 | NO CLEAR, −1.25 | all NO CLEAR (−1.25 to −1.92) | PASS / PASS |
| today_H0 | NO CLEAR DIFFERENCE | NO CLEAR, −1.75, 6.15 → 4.05 | NO CLEAR, −1.58 | all NO CLEAR (−1.58 to −2.25) | PASS / PASS |
| N10S1 | NO CLEAR DIFFERENCE | **FAIL** (wood desk 17.33 → 16.17), −2.17 | NO CLEAR, −1.67 | 4 of 7 runs FAIL (same place) | PASS / PASS |
| N10S1_H0 | NO CLEAR DIFFERENCE | **FAIL** (wood desk), −2.17, 5.63 → 4.82 | NO CLEAR, −1.67 | 4 of 7 runs FAIL | PASS / **FAIL (glass)** |

No box on a clean empty frame anywhere (a verifier only removes). Every version's found count goes down; boxes off a
barrel go down by 0.8 to 2.1, inside the +6.17 margin. The one thing the verifier wins: N10S1_H0's own gate fails on
the glass table (the jar) and passes with the verifier. The gate includes Dave's indicative frames as it always does
(the verifier there used the all-places template; nothing was fitted on them).

## Over-fitting to places, and the learning curves

- **Held-out place against within place (stop condition 1): no gap.** AUC 0.954 to 1.000 per place, mean gap −0.0006
  (within minus held-out). Leave one light out: AUC 0.968 to 0.989; with the arrangements also held out 0.965 to 0.989.
- **Instances (50, 100, 200, 400):** AUC 0.9849, 0.9847, 0.9848, 0.9849. Flat from 50.
- **Places (3, 5, 7, 9):** 0.9858, 0.9803, 0.9817, 0.9850 (and the same with positives fixed at 100). Flat inside its
  own noise (± 0.003 between draws); 7 → 9 gains 0.003, under the 0.01 of "still rises".
- **Neither curve still rises.** The honest reading: the template is not over-fitted to our places; it is limited by
  what a linear gray-edge template can see. Its AUC is carried by the easy random boxes; the hard test (true boxes
  against boxes on nothing) has enough boxes at one place only (the glass table, 17: AUC-hard 0.99), so the curves
  say little about the jar-like traps that matter. More frames or more places will not fix the close-ups and the jar.

## Time

0.12 ms a box for crop + HOG + dot product measured alone; 2.7 ms mean (15 ms at the 95th percentile) inside the
judged run on a machine at load average about 200. About 6 ms a frame in that run.

## The template

`results/2026-12-09_hog_verifier/template.png`: the mean barrel shows the two sides, the top, the two stripe borders
and the base as clean lines; the template's weights want the sides and the top corners and count horizontal edges in
the lower body and around the box against it. It is readable, but noisy.

## Recommendation

Do not take it forward as a verifier for any version. If a shape verifier is wanted for the looser proposers, rank 2
(outline support per part, with decoy outlines) and rank 3 (surround: the jar's neck, the run-on sides) address the
jar directly; this template cannot, and its losses are the close-ups and frame-cut barrels a fixed 40 x 40 window
handles worst. If anyone retries a template, exclude boxes cut by the frame or taller than about 120 px from
verification, and add color (the jar's label colors are in the wrong proportions), which gray HOG throws away.
