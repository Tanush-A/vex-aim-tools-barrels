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
