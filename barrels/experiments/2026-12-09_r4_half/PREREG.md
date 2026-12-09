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

## Part 1b, what the counting showed (2026-12-09, written before any judged run)

The half pass with no check only adds: on all 261 frames x 7 runs x 3 bases its boxes without the half boxes are the
base's boxes. Clean frames: today +20 found (of `x_pass_mean`'s 24; the other 4 were not half candidates, they came
from the re-ranking, as did its 4 lost), R1 +14, N10S1 +8. No barrel lost.

What its boxes that are not on a barrel sit on, all runs, all three bases (`whatif.py --list`, `kinds.json`, by eye):

| thing | frames | run width, W | in how many of 7 runs |
|---|---|---|---|
| the jar (accepted) | 5 glass-table frames | 0.29 to 0.53 | 1 to 6 |
| red lozenges in a blister pack | `both_abpgray_neg_02` | 1.13 | 7 |
| orange sticky note between a blue marker and a blue tin | `window_glass_occlx_16` | 0.89 | 6 or 7 |
| blue tin on orange things on a blue book | `window_abpwhite_occlx_15` | 0.80 | 1 to 3 (noise only) |
| a purple marker pin beside a found blue barrel | `campus_light_clutter_02` | 0.35 | 2 (noise only) |

The run widths of the boxes ON a barrel fall in two groups with nothing between: 0.27 to 0.59 W (a stripe seen in
part: 16 of today's 20 clean) and 0.76 to 0.83 W (a whole stripe whose strength is 1 to 14 % under stage 11's floor:
4 of 20, all on the wood desk). The tins and the lozenges are all in the second group or above it.

The four checks of the brief, counted on these boxes (`whatif.py`; today, clean / noise sums):

| check | found kept | lozenges | tins | jar | pin |
|---|---|---|---|---|---|
| none | 20 of 20 / 106 of 106 | 1 / 6 | 1 / 8 | 4 / 13 | 0 / 2 |
| one unbroken run | 18 / 94 | 1 / 6 | 1 / 6 | 0 / 3 | 0 / 0 |
| run at most 1.0 W | 20 / 106 | 0 / 0 | 1 / 8 | 4 / 13 | 0 / 2 |
| the color step sees the body (0.1) | 12 / 60 | 0 / 0 | 0 / 3 | 0 / 3 | 0 / 2 |
| a reason at one end | 17 / 90 | 1 / 6 | 1 / 8 | 1 / 4 | 0 / 2 |
| **run under 0.7 W (seen in part)** | **16 / 87** | **0 / 0** | **0 / 0** | 4 / 13 | 0 / 2 |

Read against the brief's list:

- *One unbroken run that starts at one end of the window:* "starts at one end" is contradicted (stage 11 moves a
  candidate to the middle of its run, so a true half-hidden stripe sits in the middle of its window). "One
  unbroken run" holds for all but the black-table barrels in glare (2 of 20) and drops the jar; it does not touch
  the tins or the lozenges, whose run is one piece.
- *The hidden part has a reason:* contradicted. The barrel behind the Vaseline tin has no reason this check can read
  (the tin's pale side reads like the floor), and dark or glaring columns are a reason almost everywhere. It drops
  3 barrels and only jar boxes. Not judged.
- *The body bands hold the fixed body color:* drops every false box on the clean frames, and 8 of 20 barrels: under
  a lamp a blue barrel's body is not the fixed blue (0 % in both bands), only its orange stripe is seen. And it does
  not hold the tin on the white table (13 to 15 % of the blue book is fixed blue).
- *After painting, the rule and the outline:* contradicted by Part 1. True and false boxes come from the same rules
  (`body_span`, `whole_stripe`, `hidden_side`, `centred`), and the edge of the body at the box's sides reads 0.01 to
  0.47 d on barrels and 0.03 to 0.47 d on false boxes (an orange barrel on the wood desk has no edge to speak of).
  Not built. What IS kept from it: a half-pass box must hold its candidate's stripe point, and one box per candidate.

**The tins:** no check of the list separates them from the whole-width barrels. They are whole stripes (0.80,
0.89 W; barrels 0.76 to 0.83), one unbroken run, with a reason not needed, and one of them has fixed body color.
What separates them is not a property of tins: it is that the half pass was never meant for a whole stripe. A
whole stripe that fails stage 11's floor is stage 11's question (the floor, 1.15, was set on 2026-11-27 against the
jar at 1.09; the lozenges read 1.13). So the new check is "seen in part": the run is narrower than 0.7 W.

## Part 2: the judged arms

Versions `<base>_<arm>` for base in today, R1, N10S1 (`arms_r4.json`, `mkspecs.py`). All have `x_half` on; stage 11
is unchanged in all of them.

| arm | checks | why judged |
|---|---|---|
| `H0` | none | the reference |
| `HW` | run at most 1.0 W | the one check of the list that costs no barrel: shows the tins stay |
| **`HP`** | run under 0.7 W | **the candidate** |
| `HPR` | run under 0.7 W, one unbroken run | stricter: also drops most jar boxes and the pin |
| `HPB` | run under 0.7 W, the color step sees the body (0.1) | strictest: a stripe added to a body that is seen |

**Numbers and where they come from.** 0.7: chosen by me in the empty gap 0.59 to 0.76 of the run widths, in-sample.
So `HP` is also judged leaving one place out (`lopo.py`): for each held-out place the number is the middle of the
widest gap between 0.3 and 1.0 W in the run widths of ALL half-pass boxes of the other places (no labels used).
1.0 (one unbroken run; a stripe not wider than its barrel): not fitted. 0.1: `DetConfig.body_min`, not fitted.
Everything else is stage 11's own (window 0.8, share 0.5, margin 0.5, floor 1.15, its two checks, its paint).

**Hypothesis.** `HP` keeps the 16 half-hidden barrels of today's 20 (R1: 10 of 14, N10S1: 6 of 8), loses none, and
its only boxes off a barrel on the clean frames are on the jar. Found goes up by about 5 placements on today, which
is at the margin (+5.70): PASS or NO CLEAR DIFFERENCE. Less on R1 (its frame-edge rule already finds the barrels cut
by the frame) and on N10S1. Under noise the half-pass barrels come and go (15 to 19 of 20 with no check), so the
share of flickering barrels may go up.

**Measured with** `experiments/versions/check.py <base>_<arm> ... --base <base>` (the pass rule on the clean frames
and six noise seeds, flicker on still frames), `check.py <name> --base today --skip judge,flicker` for the gate, and
`collect_half.py --suffix <arm>` for the boxes by kind.

**`HP` is "safe to show Tanush as a candidate" on a base when all of these hold against that base:**

1. clean frames: not FAIL; no barrel lost; no box on a clean empty frame;
2. six noise seeds: none FAIL; no box on a clean empty frame in any run;
3. the gate: PASS;
4. clean frames: every half-pass box that is not on a barrel is on the jar. None on a tin, the lozenges, or
   anything else;
5. noise seeds: the same, reported by kind; a box on something else than the jar in any seed is named;
6. flicker, brightness 1 left out: shown on/off and shown jumps not above the base's. The share of flickering
   barrels is reported, with how much of a rise is the half-pass barrels themselves.

It is "worth adopting on found alone" only if clean is PASS; a NO CLEAR DIFFERENCE is reported as such.
`HPR` and `HPB` are fallbacks: they are only recommended if `HP` fails 4 or 5.
