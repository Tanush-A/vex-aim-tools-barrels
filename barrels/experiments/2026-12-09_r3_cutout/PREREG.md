# R3: cut a barrel out of a bigger blob by its stripe (plan, written before the first judged run; 2026-12-09)

**Asked by:** Tanush, `docs/TODO.md` R3: "stripe position and width → the barrel's outline → check it fits. Meant to
fix touching same-color pairs and the patch rule refusing barrels that touch their own color." In his words: "even if
something below the horizon adds to the blob, we should probably be able to 'cut out' a barrel from a blob if stripe
and body exists, and stripe matches properly".

Branch `wip/exp-r3-cutout` (from `wip/versions`). Train frames only. No test frame is opened. Dave's two frames were
looked at for diagnosis only; no number is chosen on them. Brightness 1 is not a target.

## What was looked at before this plan (no judged run yet)

Tools: `look.py` (zoomed pictures: photo, color step with the wide windows, mask after stage 11, the contrast score),
`refused.py`, `ceiling.py`. Pictures in `results/2026-12-09_r3_cutout/look1`, `look2`, `look3`, `dave`.

1. **The four named touching frames.**

| frame | what is there | what a stripe-first cut would need to see | is it there? |
|---|---|---|---|
| `lampmid3_ottoman_touch_01` (0 of 3) | almost black; a few orange specks | a stripe | no. No stripe in the colors (even wide), none by contrast (the pixels are too dark). Out of reach of any stripe rule |
| `lampwarm6_ottoman_touch_01` (1 of 3) | the two blue barrels: blue lids in specks, orange stripes half painted, lower body not painted | a stripe with body above and below | no for the two blue barrels: the contrast score shows a red band on each, but under stage 11's strength floor (no candidate). The orange barrel has a candidate and is found today |
| `lampmid6_ottoman_touch_01` (2 of 3) | the stripes of the two blue barrels are specks; stage 2 joins specks of both into one stripe 248..318 across the true boundary at 262 | a stripe per barrel | yes: stage 11 sees all three stripes (strength 1.27 to 1.76). The left barrel's candidate is painted, but the second run joins the same specks again |
| `lampmid3_wood_touch_02` (boxes wrong by eye on N10S1) | N10S1 paints the two blue stripes in specks; the patch rule refuses the rest (the two stripes together are 2 barrels wide); specks of both are joined into one stripe 1.16 W wide; boxes 179..258 and 206..284 for barrels at 170..232 and 230..289 | the two stripes apart | yes: two contrast candidates, well centred. They are "found already" (their points lie inside the wrong boxes), so stage 11 cannot help |

2. **The patch rule** (`refused.py N10S1`, brightness 1 left out): 182 of 474 true barrels have refused wider-color
pixels on at least a tenth of their box (wood desk 100, ottoman 36, black table 14, bathroom 25, the rest 7). Most of
them are found anyway (by stage 11 or stage 12).

3. **The ceiling** (`ceiling.py`): a stage-11 candidate that passes `contrast.measure` is "a stripe seen in the photo".
Of the 474 barrels, per version: not found although such a candidate sits on them: today 22 (10 missed, 12 box off),
R1 12, N10S1 8. Not found with no candidate at all: today 85, R1 75, N10S1 53. So **a cut anchored on the photo stripe
can reach at most 22 / 12 / 8 barrels counted per frame**, which is less in placements. Of 351 passing candidates, 347
sit on a true barrel of their color (3 on a barrel of the other color, 1 on the glass table); none on a clean empty
frame. Their predicted boxes sit well: |centre error| median 0.02 W, 90th percentile 0.14 W; 57 of 58 on touching
frames would score as found by themselves.

4. **Dave's two-barrel frame (diagnosis only).** The orange barrel has a contrast candidate by eye (a blue band in the
score picture), weaker than the blue barrel's; it is dropped inside stage 11's candidate list. Nothing here was shaped
on it.

5. **One thing seen while building** (pictures `look2`, no judged run): on `window_black_touch_02` the one candidate
sits across the two barrels (0.35 W off). Accepting colors inside that outline split the left barrel's stripe. This is
why the fit has its third question (below). It was part of the idea as given to me ("the outline's sides are not deep
inside more body ... unless a second stripe explains a neighbour"); I say plainly that I wrote it after seeing this
frame.

## The mechanism (frozen here; code `cutout.py`)

Before stages 1 to 10, on every frame:

1. **Outlines.** Every stage-11 candidate (`contrast.find`) that passes `contrast.measure`, none skipped. Its row
   gives the distance; the distance gives the barrel: W wide, H tall, stripe at its known height. That box with the
   rounded corners of `detector.Outline` is the outline.
2. **Does it fit?** The wide color windows (orange hue to 20, blue hue from 95, blue S from 60; no patch rule) are laid
   over the outline's layout (`detector.outline_layout`): body color in the body rows, either color within half a
   stripe height of the stripe's edges. It fits when
   (i) more barrel-colored pixels agree with the layout than clash with it;
   (ii) the body-only rows hold body color on at least `body_min` (0.1) of their pixels;
   (iii) the stripe is one barrel wide: where the stripe that runs through the outline (stripe color with body color
   above and below, gaps of 2 columns) is wider than `body_width` (1.2) x W and goes on past a side of the outline by
   more than the edge tolerance (15 % of W, at least 4 px), an outline of the same color at the same rows must begin
   there. Else the outline sits across two barrels and is not used.
3. **Part a, the colors.** Inside a fitting outline, a pixel the color step left unpainted takes its wide-window
   color where the layout says that color belongs. Nothing painted is changed. The size of the patch around it does
   not matter.
4. **Part b, the boundaries.** Between two neighbouring fitting outlines of the same body color at the same rows, the
   middle column between their stripe points is a boundary. `_join_pieces` does not join pieces of stripe across it
   (`DetConfig.x_cuts`, used by every run of stages 1 to 10 on that frame).

Then the version runs as before.

**Numbers.** None is new and none is fitted here. Reused as they are: stage 11's `ContrastConfig`; the wide windows of
N10S1 (chosen on train frames on 2026-12-04, in-sample then); `body_min`, `body_width`, the edge tolerance, the
2-column gap of `_body_columns`; "more agree than clash" is a majority. Because nothing is fitted, leaving one place
out would run the same detector on every fold and give the same numbers; it is not run.

**Code.** Off by default: a version has the cutout only with `"cutout"` in its spec. `DetConfig.x_cuts` is `()` by
default. `pipeline.detect_frame` is unchanged (`check.py` asserts it).

## Hypotheses

- H1. The touching frames whose barrels stage 11 sees get their boxes: `lampmid6_ottoman_touch_01` 2 → 3 of 3 on
  every base, `lampmid3_wood_touch_02` correct boxes on N10S1. `lampmid3_ottoman_touch_01` and the two blue barrels of
  `lampwarm6_ottoman_touch_01` stay missed (no stripe is seen).
- H2. Found rises by a few barrels at most (the ceiling: 22 / 12 / 8 per frame). I expect NO CLEAR DIFFERENCE by the
  standard rule on R1 and N10S1, and at best a weak PASS on today.
- H3. Stray boxes do not rise: the outlines are stage 11's own candidates, already checked against the tins and the
  jar; the cutout adds no new kind of evidence.
- H4. Unknown, to be measured: flicker. Part a changes the mask of nearly every barrel stage 11 sees.

## The arms (each a version in `experiments/versions/specs/`)

| version | what |
|---|---|
| `R3_today`, `R3_R1`, `R3_N10S1` | the base + the cutout (parts a and b) |
| `R3c_today`, `R3c_R1`, `R3c_N10S1` | part a only (colors) |
| `R3j_today`, `R3j_R1`, `R3j_N10S1` | part b only (boundaries) |

## Measured with

`run_check.py`: `experiments/versions/check.py`'s own functions (`_one`, `row`, `gate`, `flicker`, `summary`,
`judge.compare`), with all versions run in one pass over the frames, so that a version is compared with its own base
and with today without running anything twice. Same frames, same six noise seeds, same margins.

1. the pass rule on the clean train frames, each version against its own base (and R3_R1, R3_N10S1 against today);
2. the same on photo-noise seeds 1 to 6;
3. the never-regress gate (`report.py --gate`, against the stored baseline of today) for the three `R3_` versions;
4. flicker on still frames (11 runs a frame) for the three `R3_` versions and their bases;
5. `by_scene.py` and `touch.py`: found by scene kind, and the touching frames one by one.

The part-a-only and part-b-only arms get 1 and 2 only.

## What counts as what

On each base, the cutout is **kept as a candidate** when all of these hold:

- clean frames: not FAIL, and found not below its base;
- noise seeds: none FAIL, and the mean change in found not below zero;
- boxes off a barrel: not above its base on the clean frames, and not above its base in the mean over the six seeds
  (reported per place too);
- no box on a clean empty frame in any run;
- the gate: PASS;
- touching frames (scene `touch`, brightness 1 left out): found up, and no touching frame loses a barrel;
- flicker, brightness 1 left out: the share of flickering barrels, shown on/off and shown jumps not above its base.

**Addendum, 2026-12-09, written after the three `R3_` results on the clean frames and seeds were seen, and before any
result of the part-only arms was seen.** The three `R3_` versions do not hold the lines above (found is a little under
the base on the clean frames on all three). Six frames that lost a barrel were looked at with each part alone
(`look4_losses`): on all six the loss comes with part a, and part b alone leaves the boxes as they were. So the gate
and the flicker yardstick are run for the three part-b-only versions `R3j_` as well, and the same lines decide whether
part b alone is kept as a candidate on a base. Nothing in the mechanism is changed.

**Second addendum, 2026-12-09, after all results of `R3_`, `R3c_` and `R3j_` were seen (clean, seeds, gate, flicker).**
Part b alone (`R3j_`) gains 1 to 4 barrels, loses none, on every base, but adds a few boxes off a barrel under noise.
Reading those frames showed a BUG, not a number to tune: the code draws a boundary between two blue barrels that have
an orange barrel between them (the plan says "neighbouring"; the code only asked for no third outline of the SAME
color between), and the boundary cut the stripes of both body colors, so the orange barrel's own stripe was cut in
two (`lampmid3_wood_cluster_01`, `lampmid6_wood_cluster_01` under noise: a second box). The fix, as the plan meant
it: a boundary only between two outlines with no fitting outline of ANY color between them, and it holds only for
stripes on that body color. Versions `R3k_today`, `R3k_R1`, `R3k_N10S1` (part b only, fixed; `make_specs_k.py`).
`R3j_` stays reported as it ran. Judged exactly as above (clean, six seeds, gate, flicker; the same lines). No number
is involved. This is the last change: whatever `R3k_` gives is the result.

A PASS by the standard rule would be a strong result. NO CLEAR DIFFERENCE with every line above holding is "a
structural fix that does no harm"; I will say it in those words. Any line failing is a negative result on that base,
and I will not change the mechanism to make it pass. If I try a second idea after seeing these results, it gets its
own section here, written and committed before its first judged run.
