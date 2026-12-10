# ENTRY: R2, part "switches" (2026-12-09), branch `wip/exp-r2-switch`

Tanush's question: "why, when the segmentation does change slightly, do our bounding boxes change a lot?" This
experiment looks at stages 1 to 12 given a mask. Train frames only. No test frame was opened. Brightness 1 is left
out of every flicker number in scope. Dave's two frames were looked at once, after the runs, and no number was
chosen on them. Plan and addenda: `PREREG.md` (each committed before its judged run). Nothing is merged.

## The short answer

1. **The hard switches were the main cause in today's detector, and the two blends we already have fix them.** In
   `today`, 12 flickering barrels and 48 boxes with a moving edge come from a switch between two answers (seen or
   predicted top and bottom; which side rule draws the box; the join of stripe pieces). In `R1` (edge blend + side
   blend) that falls to 4 and 21. The seen-or-predicted switch is gone in R1 (25 boxes to 0).
2. **What is left is not "one pixel moves the box a lot".** Between two noise runs that change a barrel's outcome,
   the mask differs in about **200 pixels** in the barrel's area (median; 3.4 % of it; 10th to 90th percentile 54 to
   829 pixels). Without camera noise, a one- or two-pixel edit moves an edge over 10 % of the height or removes the
   box in only **0.67 %** of edits in `today` and **0.26 %** in `R1`.
3. **In R1, two thirds of the flickering barrels lose their box in some runs (30 of 45).** The causes are pass/fail
   checks on the stripe's evidence (its area 20 px, its height 0.45 stripe heights, a thin slice with a predicted
   edge, a thin piece with no side) and stage 11's strength threshold (1.149 against 1.15, for example). These are
   evidence checks that sit at the edge on lamp-lit barrels whose stripe is painted in specks. A box cannot be half
   drawn, so the answer is either a steadier mask (frame averaging, another agent) or the live hysteresis that exists.
4. **I tried one general mechanism for the measured extents ("robust extents") and a narrower form of it. Both
   failed.** They make the detector much less sensitive to single pixels and lower flicker, but they lose barrels
   at the black table and fail the noise seeds. Not recommended.

## Step 1: the tracer (`switch_trace.py`, `cause_table.py`)

For every flickering barrel (found in some of the 11 runs and not others: "F"; or a box whose edge moves over 10 % of
the barrel's height: "J"), two runs with different outcomes are compared and the first decision that differs is
named. Full tables: `results/2026-12-09_r2_switch/trace_<version>.md` and `causes.md`.

| cause (name in DETECTOR-MAP.md) | today F | today J | R1 F | R1 J | N10S1 F | N10S1 J |
|---|---|---|---|---|---|---|
| barrels ever found | 391 | | 406 | | 433 | |
| **all causes** | **60** (25 box gone) | **103** | **45** (30 box gone) | **70** | **60** (32 box gone) | **98** |
| **a switch between two answers** | **12** | **48** | **4** | **21** | **13** | **36** |
| 2 join of stripe pieces | 1 | 10 | 1 | 10 | 8 | 13 |
| 3.2.1 bottom: seen or predicted | 6 | 16 | 2 | 0 | 3 | 3 |
| 3.2.1 top: seen or predicted | 2 | 9 | 0 | 0 | 1 | 1 |
| 3.2.2 side rule changes (body_span, hidden_side, centred, outline, whole_stripe) | 3 | 11 | 1 | 8 | 1 | 13 |
| 2.5 / 2.6 a wide stripe cut in two or not; thin or not | 0 | 2 | 0 | 3 | 0 | 6 |
| **a measured extent moved** | **17** | **39** | **6** | **32** | **9** | **28** |
| 3.2.2 side measure, one rule (whole_stripe, body_span, hidden_side) | 3 | 24 | 1 | 26 | 2 | 24 |
| 3.2.1 seen top or bottom moved (the body walked from the stripe) | 14 | 12 | 3 | 2 | 4 | 2 |
| 3.2.1 predicted bottom moved (the stripe's row) | 0 | 0 | 2 | 1 | 2 | 1 |
| 1 piece side (the blob's min/max); 6 cap bottom | 0 | 3 | 0 | 3 | 1 | 1 |
| **a pass/fail check** | **18** | **16** | **19** | **12** | **27** | **30** |
| 3.2.1 slice_not_full (thin stripe, a predicted edge) | 2 | 3 | 3 | 1 | 9 | 4 |
| 2.3 stripe height (0.45 to 1.6 stripe heights) | 2 | 2 | 2 | 0 | 6 | 8 |
| 2.1 stripe area (20 px) | 3 | 4 | 3 | 3 | 3 | 2 |
| 2.4 stripe width | 2 | 0 | 1 | 1 | 3 | 3 |
| 3.2.2 outline_unknown / side_unexplained | 3 | 1 | 2 | 1 | 2 | 8 |
| others (verify, half stripe, cap width, close-up covered or stripeless, body_min) | 6 | 6 | 8 | 6 | 4 | 5 |
| **the paint (stage 11, stage 12)** | **13** | **0** | **16** | **5** | **11** | **4** |
| 11.3 no candidate (strength 1.15, share 0.5) | 7 | 0 | 6 | 2 | 5 | 2 |
| 11.4 found_already (stripe point inside a wrong box) | 4 | 0 | 4 | 1 | 2 | 1 |
| stage 12 (no reference, guard, min_new_px, on an existing box) | 0 | 0 | 4 | 2 | 2 | 1 |
| others (11.9 on a box of 1-10, 11.6 orange_min, no stripe in the sandwich) | 2 | 0 | 2 | 0 | 2 | 0 |

How much the mask changes between the two runs of a pair (in the barrel's label box grown 15 %): today median 213
pixels (3.7 %), R1 198 (3.4 %), N10S1 244 (4.0 %). When both runs have a box, it moves by a median of 8 to 10 px
(14 to 17 % of the height). So a change of a few hundred pixels moves a box by 15 % of its height. This is not a
single pixel: it is a lamp-lit barrel whose paint comes and goes in specks.

Cautions on the tracer: a barrel's cause is the most common one over its pairs of runs; the "first decision that
differs" is read from the reason log and the stripe numbers. It names the check, not why the mask changed.

## Step 2: brittleness without camera noise (`perturb.py`)

On today's clean masks (fixed colors + stage 11's paint, brightness 1 left out, about 390 boxes, 21 000 edits), one
edit at a time near each box. Full tables: `results/2026-12-09_r2_switch/perturb_<name>.md`.

| detector numbers | 1-2 px edits that change the box at all | ... that move an edge over 10 % of H or remove the box | boxes removed | cliffs (1-2 px: gone, or an edge moved 4 px and 10 %) |
|---|---|---|---|---|
| today | 17.7 % | 0.67 % | 9 | 134 |
| R1 | 16.1 % | 0.26 % | 16 | 62 |
| R1 + robust extents q 0.25 | 1.5 % | 0.08 % | 6 | 16 |
| R1 + robust extents q 0.5 | 1.9 % | 0.13 % | 1 | 25 |
| R1 + robust side columns q 0.25 | 10.7 % | 0.14 % | 11 | 28 |

By edit, in today: one stray body pixel 1 to 3 rows above or below the body moves the box in 61 to 75 % of edits
(1.5 to 1.9 px of move per pixel; the body walk counts a row with one pixel). Two stray pixels beside the body move
it in 44 to 46 % (a column counts with two pixels). One pixel removed from the stripe or the body almost never
matters (0.4 to 0.6 %). Shrinking the body by one pixel all round removes 11 % of the boxes.

The cliffs (one or two pixels, a big change), by rule: the side rules switching (hidden_side to body_span,
body_span to centred, outline to centred) from two stray pixels beside the body, 4 to 14 px each; a cap lost or
moved by one stray pixel above it; a partly seen stripe's box removed by one pixel added to its stripe. R1's two
blends remove the seen-or-predicted cliffs (stray pixel above or below: over 10 % in 2.5 % of edits today, 0 to 0.7 %
in R1).

## Step 3: what I tried

### Idea A: robust extents (`DetConfig.x_robust` = q, one number, four measures)

Today a row of the body counts with 1 pixel and a column with 2. A piece's and a cap's box are the min and max of
the blob. Idea A: a row or a column counts only when it holds at least q of the typical (median) row or column of
that barrel. Applied the same way to four measures: the rows of the body walked from a stripe, the columns of the
body joined to a stripe, a stage-1 piece's box, a cap piece's box. Arms q = 0.25 and 0.5, fixed before the run.

### Idea A2: robust side columns only (`DetConfig.x_robust_cols` = 0.25)

The side measure is the top cause of a moving edge in step 1 (24 to 26 boxes per version). The ablation of idea A
(`ablate.py`, clean frames, base today) showed that the rows measure trades 4 found barrels for 4 others, the columns
1 for 1. So A2 keeps only the columns. **Chosen in-sample**, from that ablation.

### Results

Pass rule against the base on the clean frames, six noise seeds, gate (against today, only for the base today), and
flicker in scope.

| version (base) | clean: verdict, found change | gained / lost | boxes off a barrel | noise seeds: min / mean, verdicts | gate | clean-empty boxes | flickering (share) | edge over 10 % | shown on/off | shown jumps |
|---|---|---|---|---|---|---|---|---|---|---|
| today (base) | 168.08 | | 3.02 | | | 0 | 60 / 391 (15.4 %) | 103 | 17 | 89 |
| today_rb25 | NO CLEAR, -3.53 | 6 / 7 | 5.11 | -5.67 / -4.03, 6 FAIL | PASS | 0 | 43 / 385 (11.2 %) | 71 | 20 | 58 |
| today_rb50 | FAIL, -9.30 | 7 / 17 | 8.81 | -12.36 / -8.62, 6 FAIL | not run | 0 | not run | | | |
| today_rc25 | NO CLEAR, -0.75 | 1 / 1 | 3.91 | -5.00 / -2.88, 5 FAIL | PASS | 0 | 59 / 388 (15.2 %) | 102 | 21 | 84 |
| R1 (base) | 177.67 | | 3.72 | | | 0 | 45 / 406 (11.1 %) | 70 | 23 | 51 |
| R1_rb25 | FAIL, -2.78 (black table 12 to 10) | 3 / 4 | 3.31 | -5.44 / -3.75, 5 FAIL | not run | 0 | 40 / 403 (9.9 %) | 61 | 23 | 38 |
| R1_rb50 | FAIL, -5.56 | 5 / 10 | 7.07 | -7.72 / -6.08, 6 FAIL | not run | 0 | 42 / 399 (10.5 %) | 67 | 23 | 50 |
| R1_rc25 | FAIL, -1.75 (black table) | 1 / 2 | 3.47 | -5.25 / -3.39, 5 FAIL | not run | 0 | 44 / 403 (10.9 %) | 69 | 26 | 49 |
| N10S1 (base) | 189.17 | | 2.72 | | | 0 | 60 / 433 (13.9 %) | 98 | 31 | 57 |
| N10S1_rc25 | NO CLEAR, -0.67 | 3 / 1 | 4.72 (cluttered-empty 0.45 to 1.45) | -2.25 / -0.99, 2 FAIL | not run | 0 | 58 / 433 (13.4 %) | 88 | 33 | 60 |

Every arm fails the pass condition of the plan: noise seeds FAIL on every base, and shown on/off rises with A2 on all
three bases. The gate was not run on the R1 and N10S1 arms (`check.py` runs it only against today); they had already
failed. `N10S1_rb25` was not run: idea A had failed on the two simpler bases. Since no q passed, the
leave-one-place-out run was not needed.

**Why they lose barrels.** The losses sit at the black table (`home_black`), the white home table and the pale wood:
barrels whose body is painted sparsely. There a thin column or a thin row is the barrel's own dark edge, not a stray
pixel, and the robust rule cuts it. The box comes out narrower or shorter, and the strict scoring (IoU 0.5, bottom
edge within 10 % of the height) drops it. Measured (`box_shift.py`, clean frames, matched boxes): with q = 0.25 the
left, top and right edges move in by 1.0 to 1.6 px on average, the median box is 2 % narrower, and 25 % of boxes are
over 5 % narrower (2 % wider); with q = 0.5, 54 % are over 5 % narrower; columns only, 22 %. So the 1- and 2-pixel rules
are not wrong in themselves: the mask is ragged at a barrel's edge, and any rule that ignores raggedness also ignores
some real edge.

## What I recommend

- **Keep the two blends that R1 already has** (`edge_mix` 0.25, `x_side_mix` 0.1). They are the mechanism that turned
  the hard switches into gradual ones, and the tracer shows they work: switch-caused flicker 12 to 4 barrels, 48 to 21
  boxes; seen-or-predicted 25 boxes to 0. No new number.
- **Do not adopt `x_robust` or `x_robust_cols`.** Both are off by default and stay on the branch as a record.
- **The rest of the flicker is a box that comes and goes**, on stripe-evidence checks and stage 11's strength. That
  needs a steadier mask (frame averaging, `wip/exp-r2-average`) or the live hysteresis, not another gradual rule
  inside stages 1 to 10. After averaging, run the tracer again: it shows whether the pass/fail and paint causes fall.
- **Still open, from the table:** the join of stripe pieces (`_join_pieces`) causes 8 flickering barrels and 13 moving
  boxes in N10S1 (its wider colors make more stripe pieces). Joined or not is two answers a whole barrel apart, so a
  blend cannot fix it; R3 (cutting a barrel out of a blob by its stripe) is the place for it.

## In plain words, the two blends Tanush must be able to explain (already in R1)

- **Edge blend.** The detector has two guesses for a barrel's top (and bottom): where it sees the body end, and where
  the stripe's row says it must be. Today it takes the seen edge when the two agree within 15 % of the height, else
  the predicted one, so a seen edge right at 15 % makes the box jump between the two. The blend draws a weighted mean:
  three quarters seen and one quarter predicted when they agree well, sliding to all predicted as they drift to the
  15 % limit. No jump anywhere.
- **Side blend.** A stripe at least 0.8 of a barrel wide is "seen whole" (the box is the body's width); a narrower one
  is "partly seen" (another rule places a box one barrel wide). Near 0.8 (within 0.1 of a barrel's width either side)
  both boxes are computed and mixed, from all of one to all of the other across that band.
- **Room for another score.** Both blends are "two answers and a weight between 0 and 1 from how far the measure is
  from the switch". A further score (the shape research's soft outline score, say) can be one more weight multiplied
  in, or a third answer mixed by its own weight, without changing the structure.

## Numbers chosen in-sample

- Idea A2's "columns only" was chosen after seeing idea A's ablation on the clean train frames.
- q = 0.25 and 0.5 were fixed before any run, with reasons (the outline's side curve, half maximum). Neither passed.
- Nothing in the recommendation is new: the blends' numbers were set in their own experiments (2026-12-03,
  2026-12-04; there, 0.25 and 0.1 were the first values tried).

## Files

- Scripts: `switch_trace.py` (the tracer), `cause_table.py`, `perturb.py`, `ablate.py`, `box_shift.py`, `lopo_fit.py`
  (ready for a leave-one-place-out run; not needed).
- Code: `src/barrels/detector.py`: `x_robust`, `x_robust_cols`, `_body_extent_robust`, `_walk_rows`, `_robust_box`,
  `_cap_stat`, `_col_share`; all off by default. `pipeline.detect_frame` unchanged (`check.py`: "today identical").
  `tests/test_report.py`: DetConfig counts 27 fields. `experiments/versions/check.py`: the gate no longer recurses for
  a version without a stack.
- Versions: `today_rb25`, `today_rb50`, `R1_rb25`, `R1_rb50`, `N10S1_rb25`, `N10S1_rb50`, `today_rc25`, `R1_rc25`,
  `N10S1_rc25` (`experiments/versions/specs/`).
- Results: `results/2026-12-09_r2_switch/`, `results/versions/<name>/`.
