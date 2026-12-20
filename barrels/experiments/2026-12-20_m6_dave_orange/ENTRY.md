# ENTRY: M6, Dave's orange barrel (2026-12-20). Diagnose only

Branch `wip/exp-m6-dave-orange` (from `wip/versions`). **Looking only.** No detector change, no new version, no
number chosen from Dave's frames. Dave's two frames (`~/Downloads/robot_snap0.png`, `robot_snap2.png`) were read;
train frames were read for step 3 only; no test frame was opened; brightness 1 is out. Nothing under `src/` changed.

## The question

`robot_snap2`: a blue barrel on the left, an orange barrel on the right under a hand, warm indoor light. No version
boxes the orange barrel. Which routes could, where does each stop, what would a fix need, and do the train frames
hold the case?

## Scripts

| file | what it does | run |
|---|---|---|
| `look.py` | Row and column profiles of Dave's frames, the three versions' boxes, what the geometry says of a row. The by-eye rows and rectangles in `routes.py` were typed from its print-out | `python look.py` |
| `routes.py` | The read-out. Per part, what each color rule paints. Each version run as it is, with taps on its own functions (every pass of stages 1 to 10 with its reason log, stage 11's candidates, stage 12, the proposer, the patch rule). Stage 11 band by band. The what-ifs | `python routes.py` writes `results/2026-12-20_m6_dave_orange/dave_readout.md` |
| `train_like.py collect` | The blob of the fixed colors each labelled train barrel sits in, 231 in-scope frames (run in a heavy slot) | writes `merge.json` |
| `train_like.py near` | Where the picture has the stripe on near whole train barrels, against the geometry (about 20 frames) | writes `near.json` |
| `train_like.py tables` | The search for Dave's signatures in the train labels | writes `train_like.md` |

Run as `PYTHONPATH=barrels/src ~/Desktop/Celeste/env/bin/python barrels/experiments/2026-12-20_m6_dave_orange/<script>`.

`train_like.py` reuses L-f's stored measurements (`results/2026-12-12_lf_warm/measure.json`) and the stored clean
boxes of the three versions (`results/versions/today/boxes.json`, `results/2026-12-13_c2/clean_vs_today/{C2,N2}/boxes.json`).
No detector was run over the train frames here.

## Results

`results/2026-12-20_m6_dave_orange/routes.md` (the table of routes), `train_like.md` (step 3), `dave_readout.md`
(everything behind the table).

**The barrel.** Lit lid at hue 15 (limit 13), upper body painted 96 %, a stripe that is gray (R, G, B 40, 40, 40,
saturation 0), a dim lower body at saturation 124 (floor 140, 28 % painted), skin right above (95 % painted orange).

**Where each route stops.**

- Fixed colors, stripe: no hue in the stripe, nothing to paint blue.
- Close-up: the body is one blob with the hand (3.5 barrels wide, joined through about 8 px), and the barrel is not
  a close-up (top at row 198, a close-up starts at 232 to 241).
- Stage 11: upper side 1.43, lower side 0.48, floor 1.15. Misses on the lower side only, by 0.67. The bands sit on
  the right parts; a smaller offset (0.56) and a fitted camera tilt (0.46) do not change it.
- One-sided stripe, frame-edge rule, yield, two-color close-up: not asked on this barrel.
- Stage 12: learns orange from a wrong box (No-correction) and paints nothing on this barrel; in With-correction
  both learned colors flood (the hand, the dark table) and are dropped.
- Body against the table: the body passes (1.44 against 0.5); its stripe floor of 0.9 does not (0.48).
- Correction and patches: the corrected picture paints less orange; the gray stripe turns bluish together with the
  whole dark table, one patch 640 px wide.

**What would give a box (what-ifs, by hand).**

1. Stage 11's candidate let through (floor at 0.47, or the asymmetric sandwich with the lower bar at 0.4 or
   under): both checks pass, the paint fills the stripe and half the lower body, stages 1 to 10 draw a box with
   overlap 0.75.
2. On the mask: the stripe painted as a stripe, plus either the lower body's paint or the hand taken off. Without
   the stripe's paint no combination gives a box.

**Do the train frames hold the case? No.** Of 243 labelled orange barrels (231 frames, brightness 1 out):

- a gray stripe (saturation 40 or less): 36, at three lamp-lit places, 30 of them with both sides of stage 11 over
  the floor; found by 24 / 30 / 29 (Current / No-correction / With-correction);
- a shadowed lower body under a lit upper body: 14, of which 13 are hidden from below or cut by the frame;
- stage 11 lopsided (upper 1.15 or more, lower under 0.65): 13, every one a barrel hidden from below;
- one blob with a thing that is no barrel: 15 (a wooden door or a table that paints orange, reflections in the
  black table, clutter beside a barrel), none a hand; in the one `hand` frame the hand is partly painted and joined
  to the barrel, but it is daylight with a plain blue stripe and every version finds the barrel;
- near and whole (120 px or wider): 7 on 7 frames at two places, none with a gray stripe over a shadowed body;
- gray stripe and shadowed body and lopsided reading together: 1, a barrel hidden from below. With "near and
  whole" added: 0.
- the geometry placing the stripe from the top row: median +1 row on 19 near whole train barrels (Dave's: 22 rows
  high). All train frames come from one robot.

## Cautions

- One frame, one barrel. The parts are by-eye rectangles; rows are good to about 3.
- A what-if changes an input by hand. It shows what the rest of the chain would do, not that a rule exists that
  makes the change safely. L-f already found that a lower bar of 0.65 or less puts a candidate on a clean empty
  train frame; this barrel needs 0.4.
- The cut-offs in `train_like.py` are round numbers for a search. The lists in `train_like.md` show the readings.
- The part readings of the train barrels are L-f's: parts laid from the label box by the camera geometry.
- The versions' train states come from stored clean boxes (made 2026-12-13 and before), not from a fresh run.
- The fitted tilt (24.0 degrees, f and height kept) fits the rows to 20 rows summed but puts the width at 201 px
  against 180 seen. One number does not describe Dave's camera.

## Not run

No noise copies, no gate, no judge: nothing was changed, so there is nothing to judge.
