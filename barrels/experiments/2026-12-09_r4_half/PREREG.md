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

## Part 1, what the clean frames showed (2026-12-09, written before Part 1b)

Reproduced: `today_P` gains 24 barrels and loses 4; `R1_P` gains 18 and loses 1.

1. **`x_pass_mean` as one switch does three things, and only one was asked for.**
   - It takes stripes seen in part (share 0.5 to 0.75 of the window). This is the idea.
   - It re-ranks ALL of stage 11's candidates (the strongest first decides which of two overlapping candidates
     lives). That is where the 4 lost barrels and the wrong-color box come from.
   - It lets whole-width candidates just under the strength floor through (1.12 to 1.15).
2. **On R1 the damage is mostly stage 12.** Stage 12 reads the colors of every found barrel. A new stage 11 box, right
   or wrong, makes it paint the bathroom scene: 4 and 5 boxes on nothing on two frames. 16 of R1_P's 26 new false
   boxes are stage 12's.
3. **The false boxes of stage 11 itself, clean frames:** the jar (7 boxes on 4 frames, accepted), red lozenges in a
   blister pack on the cluttered empty gray table (2 boxes), an orange sticky note between a blue marker and a blue
   tin (1 box), one wrong-color box on a blue barrel between an orange carton and the wood desk.
4. **The gained barrels are four kinds:** cut by the frame side (8), hidden at one side by a thing (6), a stripe that
   passes in part because the rest is too dark or glares (6), whole-width just under the floor (4).

## The design that follows: the half pass (`contrast.half_pass`, switch `x_half`)

Stage 11 is left exactly as it is. After it (and, in a stack, after the frame-edge rule and stage 12) one more pass:

1. candidates found with the strength over their passing columns, which stage 11 did not take (its own strength
   there is under 1.15), outside every found box and outside every stage 11 candidate's predicted box;
2. the structure checks (Part 2);
3. stage 11's own two checks and its paint, into a copy of the mask;
4. stages 1 to 10 once more; per candidate at most ONE box is added: its color, holds its stripe point, on no box
   found so far, the one that agrees best with the candidate's predicted box.

So nothing of stage 11 is re-ranked, no box is moved or lost, and stage 12 never learns from a half-pass box.
The promise "it only adds" is checked on every frame by `collect_half.py`.

## Part 1b: measure the half pass with no structure check (no verdict)

Versions `today_H0`, `R1_H0`, `N10S1_H0`: the half pass, every check off. `collect_half.py` runs them on the clean
frames and noise seeds 1 to 6 and writes down, per added box, the numbers `contrast.half_checks` reads:

- `main`: the share of the window's passing columns that lie in one unbroken run;
- `width`: that run followed to its ends, in barrel widths;
- `body_up`, `body_low`: the share of the color step's own body color in the two body bands, in the run's columns;
- `left`, `right`: a reason for a hidden part at that end of the run (the frame edge within the edge tolerance, a
  found box beside it, or unreadable columns beside it).

`whatif.py` then counts, for each check alone and together, how many gained barrels it keeps and which false boxes
it drops. This is counting on the listed boxes, not a judged run.

## Part 2: the checks (to be written here and committed BEFORE the first judged run)

Filled in after Part 1b, with the exact arms and the pass condition.
