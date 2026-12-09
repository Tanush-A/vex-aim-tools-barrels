# R4: stage 11 on half-hidden barrels, made safe (plan; 2026-12-09)

**Asked by:** Tanush, `docs/TODO.md` R4: keep the 24 barrels that `x_pass_mean` gained on 2026-12-04, drop the tins
and the boxes on cluttered empty frames with geometry and stripe checks. The jar on the glass table is accepted.

**Rules of this experiment.** Train frames only. No test frame is opened. Brightness 1 is not a target. Dave's two
frames are looked at, never used to choose a number. No learned model. Every new behaviour is a switch that is off by
default. `pipeline.detect_frame` stays identical.

## Part 0: the reference (already judged on 2026-12-04; nothing new is decided here)

`x_pass_mean` alone, on three bases. Versions `today_P`, `R1_P`, `N10S1_P`
(`experiments/versions/specs/`). They are run only to list what they gain and what they draw wrongly.

## Part 1: look first (no verdict, no number chosen)

`collect.py` runs each base and its `_P` version on the 261 train frames, clean and on photo-noise seeds 1 to 6. It
lists every barrel gained or lost and every new box that is not on its barrel. For each new box it finds the stage 11
candidate that made it and writes down structure numbers (below). `sheet.py` draws each case: the photo, the color
mask before stage 11, the mask after, the candidate's window and which columns pass.

Structure numbers written down per candidate (measured, not yet used):

- the passing columns of its window: how many runs, the share of them in the longest run, whether that run starts at
  an end of the window, how wide the run is in barrel widths;
- the failing columns: outside the frame, inside a found box, unreadable (dark or glare), or readable and not a
  sandwich;
- what is beside each end of the run: the frame edge, a found barrel standing nearer, or a thing whose color is
  neither the body nor the table;
- the share of the fixed color step's own body color in the two body bands, and of its stripe color in the stripe band;
- the rule that drew the box on the painted mask, its flags, and how strong the body's edge is at each side of the box.

## Part 2: the checks (to be written here and committed BEFORE the first judged run)

Filled in after Part 1, with the exact arms and the pass condition.
