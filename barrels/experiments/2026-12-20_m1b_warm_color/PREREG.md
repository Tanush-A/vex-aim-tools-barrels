# M1b: warm-light color by ways other than "far from the table" (plan, 2026-12-20)

Written after the measuring steps (pixels only: no detector was changed and no version with a new rule was run on any
frame) and before any judged run. Branch `wip/exp-m1b-warm-color` from `wip/versions` (b5d1dbbc). Train frames only. No
test frame was opened and `results/2026-12-20_test_look/` was not read. No new data, no learned part. Brightness 1
(`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out of every fitted number and was never opened by the
measuring scripts; brightness 3 is in. Dave's two frames were looked at as pictures before this was written (no number
was read from them); they choose nothing below. The other worker's item (M1a, a pixel far from the table's own
colors) is not built here.

## What was measured (`misses.py`, `cache.py`, `pixels.py`, `fit.py`; tables in `results/2026-12-20_m1b_warm_color/`)

231 in-scope train frames, 474 labelled barrels. Stored clean boxes: Current 172.47, No-correction 192.50,
With-correction 198.50 of 219 (brightness 1 out).

1. **What the bases still miss under the lamps is mostly not plain barrels.** Under the warm lamps No-correction
   misses 12 barrels per frame, 11 of them hidden, cut by the frame or held at the lens. The ones that are a paint
   problem are blue: the lid held at the lens on the wood desk (5 lamp settings, found by With-correction, never by
   No-correction), a blue barrel behind a bag (5 settings; With-correction finds 2), a hidden blue barrel on the
   ottoman, one blue close-up. The orange ones (a barrel cut by the left edge, hidden ones) have their paint already.
2. **Blue paint by lamp.** Cool lamp: hue 102 to 104, saturation 96 to 206. Mid lamp: hue still 100 to 105,
   saturation 50 to 124 (the fixed floor is 113; the hue limit 103 also cuts: the held lid reads hue 99 to 102). Warm
   lamp on wood and bath tile: no blue hue left (hue 55 to 83, saturation 22 to 34).
3. **The light can be read.** (R - B) / (R + G + B) of the brightest pixels above row 50 follows the lamp and not the
   table: 0.00 at every window and overhead place (pale wood and the warm-looking gray table included), 0.03 to 0.07
   under the cool lamp, 0.12 to 0.22 under the mid lamp, 0.17 to 0.34 under the warm lamp. The picture correction's own
   reading (log mean red / mean blue) follows the table instead (0.73 on the wood desk under the COOL lamp). The glass
   table under the lamp reads as daylight (window light leaks in), and its barrels need nothing.
4. **Under lamp light the blue hue range is nearly empty off the barrels.** New blue pixels off every label box, per
   frame, with the blue limits at hue 80 and saturation 25: at most 400 in every frame with a light reading of 0.12
   or more (65 frames; median 48). In daylight the same limits paint 100,000 to 235,000 pixels a frame (walls, white
   tables, the glass table). So the light reading separates the frames where low blue limits are safe.
5. **Orange cannot follow the light.** Lit orange (lid hue 16 to 21, saturation 145 to 205) is the color of the wood
   desk (hue 17 to 23, saturation 139 to 207) and of the bath tile (hue 21 to 22). Raising the orange hue limit to 16
   paints 17,000 to 50,000 pixels of table a frame on the lamp-lit wood desk; in stage 11's channel the lid and the
   wood read the same (1.15 to 1.46 against 1.26 to 1.52). No per-pixel rule and no rule relative to the surroundings
   separates them. **No orange rule is built.**
6. **A saturation floor that depends on brightness has nothing to work with.** In daylight blue paint keeps its
   saturation in shade (10th percentile 158 at brightness 40 to 60). Under the lamps it loses it at every
   brightness, and off the barrels the blue hue range holds 120 to 300 pixels a frame at any brightness. The loss
   comes from the lamp's color, which rule 1 reads directly. **No brightness rule is built.**
7. **Bluer than both sides, per pixel,** reaches the warm-lamp blue that has no hue (the only way that does), but
   paints far more off the barrels than the light-following limits: over 400 new pixels in 18 to 35 of 53 to 74 lamp
   frames at a step of 0.4 to 0.5 before any guard.

## Hypothesis

Under lamp light the fixed blue limits are too strict by an amount the light reading predicts, and lowering them only
there paints barrels and nothing else. Stage 11 already paints every barrel whose stripe it can read, so the gain is
where no stripe is readable: a lid held at the lens, a close-up cut by the frame, a hidden barrel. Expected: a few
barrels on No-correction (the held lid alone is 1.0 placement), less on With-correction (its corrected picture
already holds most of that blue). Under the warm lamp on wood and tile only rule 2 can add anything.

## The rules (at most three; each default-off, in `src/barrels/warmcolor.py`, spec key `warm`)

**Rule 1, blue follows the light (`"light": true`).** The light reading w is the smaller of two readings of
`lightcolor.light_warmth`: the brightest 20 % of rows 0 to 49, and the brightest 5 % of the whole picture (both
readings exist since 2026-11-25/26; the smaller one, so that a yellow thing above the table alone is not a lamp).
Up to `w0` the fixed limits stay. From `w0` to `w0 + 0.05` the low end of the blue hue range goes from 103 to `h1` and
the blue saturation floor from 113 to `s1` on a straight line. Only blue, only downward. The ramp width 0.05 is fixed
here, not fitted (a ramp so that a small change of the reading is a small change of the limits).

**Rule 2, bluer than both sides (`"relative": true`).** Where w is at least `w_rel = w0 + 0.05` (rule 1 fully on): a
pixel is blue paint when the mean of q = log((R + 8) / (B + 8)) over its neighbourhood (+- 0.15 W) is lower than the
mean over the box one W wide that starts 0.75 W to its left, and lower than the same box to its right, each by
`delta`, on the rows +- 0.25 W; and q of the pixel is under 0.8 (stage 11's `orange_min`: it does not read reddish).
W is the width of a barrel whose stripe is at the pixel's row. Both side boxes must be inside the frame by at least
half. The box sizes are `bodytable`'s (side box one W wide, a quarter W off the barrel's edge); nothing but `delta`
is fitted.

**Rule 3, the size guard (`"patch": true`, the default).** The new paint and the blue the version already has are
joined into patches (patches within 10 px are one). A patch keeps its new paint when it is at most 1.3 barrel-widths
wide and 1.5 tall for its row and fills 0.4 of its box: `colorx.sized`'s rule with the numbers N10S1 uses. Its
"nothing below the lowest fixed-color pixel" option is left out (decided here: under a lamp the shaded lower body is
the part that needs the paint).

**How the paint is used.** `"where": "pass"` (the default): an add-only pass, last, after the version's whole answer
(the body proposer included). The paint goes into the version's color mask where it is "other", stages 1 to 10 run,
and a box that is on no box of the version (`overlap.blocked`, the add test every later step uses) is added. No box
of the version is moved or removed. `"where": "color"`: the paint goes into the color step's mask before everything
else (judged once per base, for comparison). The picture read is the photo itself, under picture correction too.

## The numbers and how they are chosen (`fit.py`; pixels only)

Budget: **400 px** of new blue paint off every label box in any one training frame (fixed here; under half of the
smallest plain barrel's label box, 812 px).

- Rule 1: grid w0 in 0.04 to 0.16 (step 0.02), h1 in 80, 85, 90, 95, s1 in 25, 35, 45, 60. A setting is allowed when
  no training frame goes over the budget (before the guard). The allowed setting that paints the most target blue
  paint wins; ties to the larger w0, then s1, then h1. **Result: w0 = 0.10, h1 = 80, s1 = 25, in the fit on all ten
  places and in every one of the ten leave-one-place-out fits.** Held out, no frame of the place left out goes over
  the budget (worst 392 px). So for rule 1 the held-out versions ARE the named versions.
- Rule 2: delta in 0.5, 0.6, 0.8, 1.0, 1.2, judged with the guard. Allowed when no training frame where it is on
  goes over the budget; the allowed delta that paints the most target paint that rule 1 leaves wins; ties to the
  larger. **Result: delta = 0.8 on all ten places and in nine folds; 0.6 when the wood desk is left out.** So the
  held-out result of a rule 2 version is its run with the wood desk's frames taken from the delta 0.6 run.
- Stop condition for rule 2 at measuring (written in `fit.py` before it ran): no delta allowed, or under 10 % of the
  target paint rule 1 leaves. **Not fired** (delta 0.8: worst frame 130 px, 23 %).

## Versions to be judged (named by what they add; `make_specs.py` writes the spec files)

On each of No-correction and With-correction:

| name | warm key |
|---|---|
| `<base>+light-following-blue` | rule 1, guard on, add-only pass (the primary) |
| `<base>+light-following-blue-no-size-guard` | rule 1, guard off, add-only pass |
| `<base>+light-following-blue-in-color-step` | rule 1, guard on, in the color step |
| `<base>+light-following-blue+bluer-than-sides` | rules 1 and 2, guard on, add-only pass |
| `<base>+light-following-blue+bluer-than-sides-fit-without-wooddesk` | the same with delta 0.6: only its wood-desk frames are used, for the held-out result |

## How they are judged

Stage 1 only (the coordinator's triage): `experiments/versions/check.py <names> --base <base> --clean` on the clean
train photos, against No-correction, against With-correction, and once against Current. Found is given as the judge
counts it (brightness 1 averaged in) and over the 231 in-scope frames (`counting.tally`). No noise copies, no gate, no
flicker run from this item.

**A version is a candidate for the finalists** by the rule fixed in
`wip/exp-color-block-finalists:barrels/experiments/2026-12-20_color_block_finalists/PREREG.md`: against its own base,
brightness 1 out: found up by at least 0.5 placements; barrels gained at least three times barrels lost; no box on a
clean empty frame; boxes off a barrel up by at most 0.5; boxes on cluttered empty frames not up. For rule 2 the
held-out composition is what counts.

**Stop conditions.**
- A version that puts a box on a clean empty frame is stopped and is not a candidate.
- If the primary (`+light-following-blue`) is not a candidate on a base, no variant of rule 1 is proposed for that
  base; the variants are still reported.
- If `+bluer-than-sides` does not find more than the primary on a base (held out), or adds a box off a barrel that the
  primary does not, rule 2 is stopped for that base.
- If every existing version does not give identical boxes with the new key absent (`Current` 168.08 and equal to
  `pipeline.detect_frame`, the stored boxes of No-correction and With-correction, `python -m pytest`), nothing is
  judged until that is fixed.

## Decided here, not fitted

The reading is the smaller of the two; the ramp is 0.05 wide; the budget is 400 px; the guard's numbers are N10S1's
with "nodown" off; q under 0.8 is stage 11's own number; rule 2 starts where rule 1 is fully on; the pass runs last
and uses the detector's own add test; the pass does not run stage 11 again on its paint.

## Known before the judged runs

- The in-sample winner of rule 1 sits at the edge of the budget: `lampmid6_ottoman_neg_02` reads 0.107 and gets 392 px
  at limits (100, 101). w0 = 0.12 would be the next cautious value.
- Three places carry all of the lamp light (wood desk, bath tile, ottoman); the glass table under the lamp reads as
  daylight. Leaving one of the three out still gives the same rule 1 numbers.
- The light reading can be fooled by a yellow thing that is also the brightest thing in the whole picture.
