# Shape checks after the color step: outline support (rank 2) and what is around and inside the box (rank 3)

**Plan, written 2026-12-09 before the census script read any frame.** Branch `wip/exp-shape-checks` (from
`wip/versions`, with `wip/exp-r4-half` merged). Spec: `docs/reports/RESEARCH-2026-12-09-shape.md` section 7, ranks 2
and 3. Asked by Tanush (2026-12-09): "Apply them first to the boxes that looser proposers add: stage 11 on
half-hidden barrels (R4) and the wider windows in patches. The goal is to keep their barrels and drop the tins and
the cluttered-empty boxes."

**Rules of this experiment.** Train frames only (the judge's frame lists). No test frame, no `~/Downloads/robot_snap*`,
no new data, no learned model. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is measured but
never used for a number, a stop condition or a choice; its rows are shown apart. Decision only: no pixel is changed,
the checks only remove boxes. New code: `src/barrels/shape_checks.py`; one spec key `shape` in
`experiments/2026-12-04_color/arms.py`, off unless a spec names it (`today` stays 168.08; tests pass).

## 1. What is measured (the census, `census.py`; nothing decided yet)

Every number below is in `shape_checks.measure`; the numbers of `ShapeConfig` are fixed now and not fitted.

**Where the barrel of a box stands.** The box's bottom row gives the distance (its top row when the frame cuts the
bottom); the axis column is the box centre (from the uncut side when the frame cuts a side and the box is narrower than
0.9 W). The outline is drawn from the real profile: 18 mm across at the lid and base, 25.5 mm at the bulge, a
parabola between (the curve itself is not measured: an assumption). Six parts: the two bulged sides (each in three
segments, above, beside and below the stripe, since the gray contrast may change sign at the stripe), the top edge (the
far half of the lid), the base arc (the near half of the base), the two stripe borders (near halves of the circles at
15 mm and 9 mm).

**Rank 2, outline support.** Gradients: Sobel 3 x 3 / 8 on the gray picture (0.299 R + 0.587 G + 0.114 B) and on stage
11's channel `log((R + 8) / (B + 8))`. A pixel under a noise floor counts as 0 (gray 2.0 per px: camera noise of sigma
2 per channel gives about 0.6, and 2.0 is above its 99.9 %; channel 0.03 per px, and unusable pixels of stage 11, dark
or clipped, count as 0). Per part: the mean over its points of (unit gradient . outline normal); outer parts (sides,
top, base) on gray, as the absolute value of each segment's sum (the table may be lighter or darker than the barrel);
stripe borders on the channel, signed, so that the color order of the barrel's kind reads positive. Each part is read
at offsets of -1, 0, +1 px along its normals; the best is kept. A part with under 30 % of its points in the frame is
not read. **Decoys:** the same outline scaled 0.7 and 1.4 x about its middle, and shifted 0.5 W left and right; a
part's decoy level is the highest of the four. Margin of a part = its support minus its decoy level. `m2` = the largest
margin of left side, right side and base. (A horizontal border's decoys are the border itself, scaled or shifted, so
for the stripe borders the signed support is used, not a margin.)

**Rank 3, around and inside.** (a) Side edges in strips above the predicted top and below the base (0.5 H tall, at the
lid's and base's half width; gray, |sum|). (b) A top edge at the predicted row: the top's margin over its decoys.
(c) The ring against the inside, in the channel: cells left, right (0.25 W wide), above and below (0.25 H tall) the
box, each as |median - the body's median| / |body - stripe|. (d) Long edges across the left and right borders: per row
the share of strong, sideways-running edge pixels (|unit gy| >= 0.9) just inside and just outside the border; the
largest over rows of the smaller of the two. **Stripe layout:** (e) the two borders' signed support; (f) the stripe's
height (the steepest falls of the channel's row profile, sign by kind) over the side pair's width (the strongest gray
x gradient within 0.25 W of each predicted side), divided by what the row predicts (`hw`, 1 = right); (g) body above
and below alike: |U - L| / min(|U - S|, |L - S|) in the channel (`agree`, 0 = alike); (h) the stripe reaches each
side: in the outer quarter of the predicted width at each side, the share of columns whose stripe band differs from both
body bands by more than stage 11's margin 0.5, right sign (`reach_L`, `reach_R`).

**What it is measured on** (all train frames; clean photos unless a seed is named):

1. every labelled train barrel, on its hand box; with today's state for it and the state under the fixed colors alone
   (`pipeline.detect_frame(contrast=False)`, "the color step");
2. every box of `today` (clean), with its state: for the second question;
3. every box the half pass adds with no check (`results/2026-12-09_r4_half/half_H0.json`: bases today, R1, N10S1;
   clean and noise seeds 1 to 6, re-made with `metric.noisy`), with its state and, for a false box, its kind from
   `experiments/2026-12-09_r4_half/kinds.json`;
4. every box N10S1 has that is on no same-colored box of N10S1 without its `sized` color step (the boxes the patches
   add), clean and seeds 1 to 6, with its state;
5. the 24 boxes not on their barrel logged on 2026-11-27 (`traps24.json`, copied from `wip/exp-bluer-geom`), with the
   two mask checks' numbers of that day.

**Groups.** Light: window / overhead / mixed; lamp 6; lamp 3; overhead dim; brightness 1 (out of scope, shown apart).
Distance band by predicted width: under 20 px, 20 to 30, 30 to 45, over 45. Occlusion: alone (no flag, no barrel
touching); half-hidden (label flag `occluded`); touching or in a row (another labelled barrel's box overlaps or is
within 0.15 W at the side, sharing half the height); cut by the frame (`truncated`).

**Tables** (`analyze.py`): per group, for barrels, the median support of each part and of its decoy level, and the
share with `m2 > 0`; the same for each trap kind and for the proposers' boxes by state; the rank 3 numbers split by
barrels alone, barrels in front of or beside barrels, traps.

## 2. Stop conditions (numbers fixed now)

Rank 2 stops when any of these holds (in-scope barrels, on their hand boxes):

- **S2a** at least 50 % of the barrels the color step loses (missed by `detect_frame(contrast=False)`) read under
  0.40 on every one of the six parts;
- **S2b** the barrels under 20 px wide have a median `m2` of 0 or less (no better than the decoys);
- **S2c** the rank 2 rule (below) would remove more than 5 % of the half-hidden barrels or more than 5 % of the touching
  barrels.

Rank 3 stops when any of these holds:

- **S3a** the rank 3 rules (below) would remove more than 2 % of the barrels touching or in a row (in front of or beside
  barrels). Barrels against furniture are not labelled; every barrel a judged run loses is listed and looked at;
- **S3b** every one of the 24 logged traps that rank 3 removes is also removed by the two mask checks of 2026-11-27 at
  their strongest setting (speckle: solid under 0.40; label: stripe over 1.25 x the row's and body fill under 0.6).

A stopped rank is reported with its census and not judged. The combined score is built only if neither rank stops.

## 3. The rules (fixed now; no number is read from the census)

- **s2 (rank 2):** remove a box when its left side, right side and base are each at most 0 above their best decoy
  (`m2 <= 0`; `tau2 = 0`). A box whose three parts cannot be read is kept.
- **s3 (rank 3):** remove a box when (3a) both sides are seen on the barrel (above their decoys) and both go on above the
  top at least half as strongly (`run_on = 0.5`), no top edge is found (the top at or below its decoys), and no other box
  sits on top of it (its bottom within [top - 0.5 H, top + 0.25 H], covering half the width); or (3b) its layout score is
  under 0.25. The layout score is the mean of four parts in [0, 1]: the smaller stripe border's signed support / 0.5,
  clipped; 1 - |log2 hw|, clipped; 1 - agree, clipped; the larger of reach_L and reach_R.
- **s23 (combined):** remove a box by (3a), or when its soft score is under 0.4. Soft score = the mean of the rank 2 part
  (`m2` clipped to [-0.2, 0.2] and mapped to [0, 1]: 0.5 at the decoy level) and the layout score.

The numbers 0, 0.5, 0.25, 0.4 and the clips are set by reasoning, before the census, not fitted. So the judged runs are
in-sample with nothing fitted and need no leave-one-place-out run. If a later round reads a number from the census,
it is judged leaving one place out (`tools/judge.py --cand-fit`). At most one round 2, with its reason written here
before it runs.

## 4. The judged versions and the pass conditions

Versions (`experiments/versions/specs/`), each with a `note`:

- on the half pass with no check (R4's `x_half`, boxes of source `contrast_half` only): `today_H0_s2`, `today_H0_s3`,
  `today_H0_s23`, `R1_H0_s2`, `R1_H0_s3`, `R1_H0_s23`, each judged against its base (`today_H0`, `R1_H0`);
- on N10S1's patch boxes: `N10S1_s2`, `N10S1_s3`, `N10S1_s23`, judged against `N10S1`;
- second question, all boxes: the census count on today's own boxes (barrels whose box a rule removes), and one judged
  version `today_all_<check>` for the check that did best on `today_H0`, against `today`.

Measured with `experiments/versions/check.py <names> --base <base> --jobs 3` (the pass rule on the clean train frames and
six photo-noise seeds; flicker on still frames) and `check.py <name> --base today --skip judge,flicker` (the gate).

**A version passes when all hold:**

1. clean, against its base: PASS; or, since the checks only remove boxes, NO CLEAR DIFFERENCE with fewer boxes off a
   barrel, cluttered-empty boxes not higher, and found not lower than the base by more than the margin (4.75; no place
   by more than 1.00);
2. none of the six noise seeds FAIL;
3. the gate PASS;
4. no box on a clean empty frame in any run;
5. flicker on still frames, brightness 1 left out: share of flickering barrels, shown on/off and shown jumps not above
   the base version's.

**What I expect, and why.** The half pass on today adds 20 barrels and draws 2.8 more boxes off a barrel than today;
outline support should keep the half-hidden barrels (one side and the stripe are seen) and drop the lozenges and bands
with no barrel around them; the tins should pass rank 2 (they have sides) and fall, if at all, to rank 3's layout. So:
on `today_H0`, NO CLEAR DIFFERENCE with fewer boxes off a barrel, or PASS by the boxes clause (it needs a fall of more
than 1.60 with found not lower, so a single lost barrel turns it into NO CLEAR DIFFERENCE). On N10S1 the patch boxes
off a barrel are few (cluttered-empty 0.45 clean): NO CLEAR DIFFERENCE. The jar is accepted as a false box; it is not a
target. A remover cannot raise found, so a clean PASS by found is not expected anywhere.

**Thin evidence, said now.** The logged traps are 24 boxes, 12 of them one jar at one place; the R4 traps are one
blister pack, two tins and a pin. Any statement about "removes the tins" rests on a handful of boxes.

## Outcome of section 2 (added 2026-12-09 after the census, before any judged run; the plan itself is unchanged)

The census ran once (`census.py`, 1421 measured boxes; `results/2026-12-09_shape_checks/census.md`, `stops.json`).
**S2c fired** (s2 would remove 12 of 90 half-hidden barrels, 13 %, limit 5 %) and **S3a fired** (s3 would remove 19 of
175 barrels in a row, 11 %; s23 14, 8 %; limit 2 %). S2a, S2b and S3b did not fire (S2b has no barrel under 20 px wide
in the train frames to test it). So, as written in section 2, both ranks stop, the combined score is not built as a
candidate, and no version is judged. **No round 2:** the census shows that a different threshold cannot help, not only
that this one is wrong: the lozenges sit at m2 0.00 to 0.06, inside the spread of the half pass's real barrels
(several at -0.25 to 0.02), and the tins score 0.91 on the layout, as high as whole barrels (median 0.89). A round 2 would
only be tuning, which the rules forbid. The version specs written by `mkspecs.py` were deleted unjudged.
