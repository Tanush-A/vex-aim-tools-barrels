# PREREG: R2, part "switches" (2026-12-09)

Branch `wip/exp-r2-switch` from `wip/versions` (1200a9e). Folder `experiments/2026-12-09_r2_switch/`; outputs
`results/2026-12-09_r2_switch/` and `results/versions/<name>/`. Written before any run. Train frames only. No test
frame is opened. No new data. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is not a target.
Dave's two frames are for looking only: no number is chosen on them. Nothing is merged.

## The question

Tanush: "why, when the segmentation does change slightly, do our bounding boxes change a lot. It points to a general
structural issue in our logic. It shouldn't be this brittle." The yardstick replays every train photo 11 times (clean
+ photo-noise seeds 1 to 10). Today 60 of 391 barrels ever found flicker. This experiment owns stages 1 to 12 **given
a mask**. Why the noise changes the mask (the color step) is another agent's.

## Part 1: the tracer (measuring only, no pass condition)

`switch_trace.py`. For the versions `today`, `R1`, `N10S1`, every train frame, the same 11 runs as `check.py`.

- A barrel is traced when (F) it is found in some runs and not in others, or (J) a box on it has an edge that moves
  over 10 % of the barrel's height across the runs. These are the two counts of `check.py`.
- For an F barrel: the reference run is the first run of the majority outcome. Every run of the minority outcome is
  compared with it. For a J barrel: the two runs with the extreme positions of the edge that moves most.
- For each pair, the cause is named by its effect, then one step up:
  1. Which stage drew the box in each run (stages 1 to 10 on the color mask, stage 11, the frame-edge rule, stage 12)
     and by which rule (the "kept" entry of the reason log).
  2. Drawn by different stages or by rules of different kinds: the earlier one in the chain is taken, and the reason
     the other run did not draw it there is read from that run's reason log (the check's name in DETECTOR-MAP.md).
  3. Drawn by the same stage and kind: the edge that moved most. Top or bottom: seen against predicted (did the
     flag flip, did the seen end move, did the predicted row move). Left or right: did the side rule change, or did
     the same rule measure another extent.
  4. No box in one run: the first refusal on the path the other run took.
- Per pair it also records how many mask pixels differ in the barrel's area and how far the box moved.
- Output: one ranked table per version: the check, how many flickering barrels it explains (the most common cause
  over a barrel's pairs), mask pixels that differed, box movement. The table is the deliverable. It is written
  down as it comes out, whatever it says.

## Part 2: brittleness without camera noise (measuring only)

`perturb.py`. On the clean train frames' masks, for every box the detector draws, small deterministic edits of the
mask near that barrel, one at a time; `detect` is run again and the box compared:

- one boundary pixel of the stripe removed; one pixel added next to the stripe (a sample spread along the boundary);
- the stripe grown by one pixel; shrunk by one pixel; the same for the body;
- one stray body pixel 1, 2 and 3 pixels beyond the body's top row, bottom row, left column and right column (the
  measures that are a minimum or maximum of a piece).

Recorded per edit: pixels changed, the largest edge move in pixels and as a share of the height, the box gone or
not, the rule before and after. Reported by rule and by edit: the share of edits that move an edge over 10 % of the
height or remove the box, the move per pixel changed, and the list of cliffs (one pixel, a large move or no box).
The same run is repeated for every DetConfig that is judged in part 3, so "less brittle" has a number that does not
depend on the noise seeds.

## Part 3: making the top switches gradual

The mechanisms are chosen from the table of part 1, with as few mechanisms and numbers as possible. **Before the
first judged run of each idea an addendum to this file is committed** with: the hypothesis, the exact arms, every
number and where it comes from, and the pass condition. The frame for every idea, fixed now:

- Each idea is a switch in `DetConfig` (prefix `x_`) or in the experiment's own code. Off by default.
  `pipeline.detect_frame` stays identical (`check.py` asserts it; the test suite passes).
- Each idea is tried on `today`, on `R1`, and on `N10S1` where it applies. Each judged version gets
  `experiments/versions/specs/<name>.json`.
- Judged by `experiments/versions/check.py NAME --base BASE --jobs 4` and, against today, with the gate.
- **Pass condition for an idea on a base:** (a) the pass rule on the clean frames is not FAIL; (b) none of the six
  noise seeds is FAIL; (c) the gate passes (judged against today); (d) no box on a clean empty frame in any run;
  (e) flicker in scope (brightness 1 left out) is lower than the base's: the flickering share lower, and none of
  "boxes with an edge moving over 10 %", "shown on/off", "shown jumps" higher. An idea that lowers flicker but
  fails (a) to (d) is reported as failed. An idea that passes (a) to (d) and does not lower flicker is reported as
  "no effect".
- A number chosen by looking at train results is said to be chosen in-sample, and the idea is then also judged
  leaving one place out (`tools/judge.py --cand-fit`). Numbers that are taken from the existing code (the edge
  tolerance, the 0.8 W, the two blends' widths) are not re-chosen.
- No tuning until something passes. At most three values of any new number are tried, listed in the addendum
  before the run. A stuck idea is stopped and reported.

## Addendum 1 (2026-12-09, after parts 1 and 2, before any judged run): idea A, robust extents (`x_robust`)

**What parts 1 and 2 showed** (`results/2026-12-09_r2_switch/trace_*.md`, `perturb_*.md`). With the two blends on
(R1), the seen-or-predicted switch no longer moves boxes (today 16 + 9 boxes with an edge over 10 %, R1 0 + 0). What
is left when a box moves: one side rule measuring another extent (`whole_stripe` 19 and `body_span` 7 of R1's 70
boxes with an edge over 10 %), the join of stripe pieces (10), side-rule switches (8). The column profiles of those
pairs show the cause: a column counts as body with 2 pixels (of 35 to 45 rows), so a run of 2- and 3-pixel columns
beside a barrel carries the walk 5 to 12 px on, until the 1.2 W cap. Rows count with 1 pixel. A stage-1 piece and a
cap piece are measured by the min and max of their blob. Without noise: 2 stray pixels beside the body change the
box in 44 % of the edits, 1 stray pixel above or below it in 54 to 62 %.

**Hypothesis.** If a row or column only counts when it holds a real share of what the barrel's typical row or
column holds, stray pixels and thin leaks stop moving edges and flipping side rules: fewer boxes with an edge over
10 %, fewer flickering barrels, no loss of found barrels (a barrel's own side columns are full: the outline's side
curve puts the quarter-full column 0.9 % of W inside the edge, the half-full column 3.7 %).

**The mechanism, one number** (`DetConfig.x_robust` = the share q; 0 = today), applied the same way at four
measures:

1. Rows of the body walked from a stripe (`_body_extent`): today's walk first; the typical row = the median pixel
   count of the walked rows (above and below the stripe apart); then the walk again, a row counting only with at
   least q of the typical row. Gap rule unchanged (3 rows).
2. Columns of the body joined to a stripe (`_body_cols`, so `_body_columns` and `_body_span`): a column counts with
   at least q of the median count over the stripe's own columns (and at least 2 pixels, as today). Gap rule and the
   1.2 W cap unchanged.
3. A stage-1 piece's box (`find_pieces`): from the first to the last column holding at least q of the piece's
   median column, the same for rows (`_robust_box`), in place of the blob's min and max.
4. A cap piece's box (`_cap_pieces`): the same.

Not touched: the stripe's own box (its height is already a 10th-to-90th percentile span), the join of stripe pieces,
every threshold. No other number is added.

**Arms.** q = 0.25 (a quarter: the value at which the outline's own curve costs under 1 px) and q = 0.5 (half
maximum, the usual robust width). Both fixed now, both judged in full, no third value. Versions: `today_rb25`,
`today_rb50` (against `today`); `R1_rb25`, `R1_rb50` (against `R1`); `N10S1_rb25`, `N10S1_rb50` (against `N10S1`).
Each is its base with `x_robust` added to the detector numbers; stages 11, the frame-edge rule and stage 12 run
stages 1 to 10 with the same numbers, so they get it too.

**Measured.** `perturb.py` for each (no noise); `check.py NAME NAME --base BASE --jobs 4`; the gate for each against
today's stored baseline (`check.py NAME --skip judge,flicker`).

**Pass condition.** As fixed above, (a) to (e), per base. **If one q is recommended over the other, that choice is
in-sample.** Then it is also judged leaving one place out: for each place the q with the higher found count on the
other places' clean frames is taken (tie: fewer boxes off a barrel, then 0.25) and run on the held-out place
(`tools/judge.py --cand-fit`).

## Result of idea A, and addendum 2 (2026-12-09, before any judged run of A2): columns only (`x_robust_cols`)

**Idea A failed its pass condition on both bases it was judged on** (`results/versions/<name>/`). `today_rb25`: clean
NO CLEAR DIFFERENCE (-3.53, 6 gained / 7 lost, boxes off a barrel 3.02 to 5.11), all six noise seeds FAIL; gate PASS.
`R1_rb25`: clean FAIL (-2.78, home_black 12 to 10), five of six seeds FAIL. q = 0.5 is worse on both (-9.3, -5.6).
Flicker did fall (today 60 to 43 flickering barrels, R1 45 to 40; shown jumps 89 to 58, 51 to 38), and the
no-noise cliffs fell (R1: one- or two-pixel edits that change the box 16.1 % to 1.5 %). N10S1 was not run: idea A
already failed on the two simpler bases. Since no q passed, the leave-one-place-out run is not needed.

**The ablation** (`ablate.py today 0.25`, clean frames, a diagnosis): the four measures one at a time. The rows
measure alone trades 4 found barrels for 4 others and adds 2 boxes off a barrel; the columns measure alone trades 1
for 1 and adds none; the piece box 1 for 1; the cap box loses 1.

**A2, hypothesis.** The top cause of a moving box in step 1 is the side measure (one rule, another extent: R1 26 of
70 boxes with an edge over 10 %; today 24 of 103; N10S1 24 of 98), and the columns' 2-pixel rule is its mechanism.
The columns measure alone keeps most of idea A's stability on that cause without the rows' trades.

**Arm, one number.** `x_robust_cols` = 0.25 (the same q as idea A; no other value). Versions `today_rc25`, `R1_rc25`,
`N10S1_rc25`, each against its base, plus the gate. **In-sample:** "columns only" was chosen after seeing idea A's
ablation on the clean train frames. Pass condition as before, (a) to (e).
