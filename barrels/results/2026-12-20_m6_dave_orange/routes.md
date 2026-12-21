# M6: every route to a box on Dave's orange barrel, and where each one stops

`robot_snap2.png`, the orange barrel on the right under the hand. **Looking only.** Every number here is read off
Dave's frame. It is a description, never a setting. Nothing was fitted, no detector changed, no version made.
The full read-out is `dave_readout.md` (made by `experiments/2026-12-20_m6_dave_orange/routes.py`).

Versions: **Current** (`pipeline.detect_frame`), **No-correction** (C2), **With-correction** (N2). None boxes it.

## The barrel, part by part

By eye: columns 228 to 408 (180 px wide), top row 198, the lid's near edge 256, stripe rows 331 to 368, base row 410.
Colors in OpenCV units. q is stage 11's channel, log((R + 8) / (B + 8)).

| part | R, G, B | hue, saturation, brightness | q | the fixed colors paint | what stops the rest |
|---|---|---|---|---|---|
| the hand right above | 161, 89, 56 | 10, 165, 161 | 0.95 | 95 % orange | nothing: skin is inside the orange range (hue 3 to 13, saturation 140 or more) |
| lid | 222, 136, 45 | 15, 203, 222 | 1.45 | 7 % | hue 15 against a limit of 13 |
| upper body | 165, 78, 30 | 11, 209, 165 | 1.51 | 96 % | |
| stripe | 40, 40, 40 | no hue, 0, 40 | 0.00 | 0 % blue | it is gray: saturation 0 against 113 |
| lower body | 71, 44, 36 | 7, 124, 71 | 0.57 | 28 % | saturation 124 against 140 |
| the table below | 21, 21, 21 | no hue, 0, 21 | 0.00 | 0 % | 73 % of it is under stage 11's brightness floor of 25 |

So the picture has a lit orange top, a gray band, a dim brownish bottom, and skin above. The stripe and the table
differ only in brightness (40 against 21 to 35).

## The routes

| # | route | in which version | what it needs | what it gets on this barrel | the gap |
|---|---|---|---|---|---|
| 1 | The fixed colors, then the stripe (stages 2 and 3) | all three | The stripe painted blue (hue 103 to 119, saturation 113 or more), with orange right above and right below it | Stripe: no hue, saturation 0, 0 % painted. Lower body 28 % painted | No stripe exists for stage 2. Saturation is short by 113. A gray band has no hue, so no wider blue window reaches it |
| 2 | A piece, then the close-up rule (stages 1 and 4) | all three | A blob 0.4 to 1.6 barrels wide with its top under the horizon. Then its top at row 232 or lower (box to the frame bottom) or 241 or lower (stripe below the frame) | The upper body is one blob with the hand: 508 px wide, 3.5 barrels. Stage 1 cuts it in four. The piece with the body has its top at row 50: `above_horizon` (Current). With the horizon rows cleared its top is row 77: `too_far`, a barrel 0.8 px wide (No-correction). On the corrected picture the hand is mostly unpainted and the piece is refused `stripeless` (With-correction) | Two gaps. The hand: joined to the body through a bridge about 8 px wide at the lid's rim. And this is not a close-up: its top is at row 198, 34 to 43 rows above where a close-up starts. Its stripe and its base are in view. Stage 4 is right to refuse it |
| 3 | Caps, pairs, half stripes (stages 6, 7, 8) | all three | A found nearer barrel under a cap; two thin slices; a painted band of the other color with body on one side | No painted band, nothing in front | Not routes for this barrel (`cap/width`, `cap/not_hidden` in the log) |
| 4 | **Stage 11, the stripe by contrast** | all three | Half of the window passes 0.5, and the mean of the SMALLER side is 1.15 or more | Share 0.52: passes. Upper side 1.43: passes. **Lower side 0.48** | **The lower side misses by 0.67.** The bands sit on the right parts (upper band rows 279 to 315, stripe band 332 to 356, lower band 373 to 393). Laid on the parts by eye: 1.51 and 0.57. With offset 1 in place of 8: 0.56. With a camera tilt fitted to this barrel: 0.46. So it is the dim lower body, not the geometry and not the offset |
| 5 | The one-sided stripe (L-c) | No-correction, With-correction | A stripe row whose lower body band the frame cuts (stripe middle in the last rows) | Stripe middle at row 349, the lower band is in the frame | Not asked. 0 candidates |
| 6 | The frame-edge rule | No-correction, With-correction | A window the frame's side cuts | The barrel is mid-frame | Not asked |
| 7 | Stage 12, colors from this frame | No-correction | A found box to learn colors from, then pixels nearer a learned color than the table | It learns orange from the wrong orange box on the blue barrel. It paints 2,051 px (1,746 after the clump rule): 0 % of this barrel's lid, stripe and lower body. No blue is learned | The stripe is gray like the table. No color learned from another barrel can tell them apart |
| 7b | Stage 12 | With-correction | The same; a color that would paint more than 3 % of the frame is dropped | It learns both colors from the blue barrel's box. Orange would paint 4.6 % (the hand), blue 34 % (the dark table) | Both dropped as floods. 0 px |
| 8 | The body against the table | No-correction, With-correction | A stage 11 candidate at 0.9, and the body redder than the table beside it by 0.5 | Stripe strength 0.48. Body against table 1.44 | The first test misses by 0.42. The second passes easily |
| 9 | Picture correction, then wider colors in barrel-sized patches | With-correction | The corrected picture brings the parts into the fixed windows; a wider window counts only in a patch at most 1.3 barrels wide and 0.4 full | Corrected picture: upper body 62 % (was 96), lid 0, lower body 0, stripe 0, hand 20. After correction the stripe reads hue 105, saturation 74, inside the wide blue window. So does the whole dark table: one blue patch 640 px wide, 53,905 px, refused `size`. The orange patch (hand, lid, body) is 507 px wide against 187 allowed: `size`. The lower-body patch has 56 px: `fill` | Correction takes orange paint away here. The stripe cannot be told from the table |
| 10 | The two-color close-up, the yield | With-correction | Blue running to the frame bottom under the piece; a close-up box that stage 11 contradicts | No blue below. No box here to give way | Not asked |
| 11 | Touching boundary, overlap rule, clump rule, still camera, horizon clip | No-correction, With-correction | A stage 11 candidate that passes; another box nearby; more than one photo | None of these | They change nothing here. The clip only renames the refusal in row 2 |

One sentence: the only route built for a barrel whose colors fail is stage 11, and stage 11 stops on one number, the
lower side (0.48 against 1.15). Every other route waits for paint that no color rule can give a gray stripe.

## What-ifs: which input each route is waiting for

Each line changes ONE input by hand on Dave's frame, to see what the rest of the chain would do. They are not
proposals and not settings.

**On the mask (stages 1 to 10, default numbers), 16 combinations:**

| stripe painted blue | lower body painted orange | hand taken off | result |
|---|---|---|---|
| no | any | any | no box, in all 8 combinations (lid painted or not) |
| yes | no | no | no box (`side_unexplained`, `slice_not_full`: the stripe has body below it in a few columns only) |
| yes | yes | no | a box, 227 px wide (the hand's paint widens it), overlap with the by-eye box 0.78 |
| yes | no | yes | a box, bottom 18 rows short, overlap 0.92 |
| yes | yes | yes | the by-eye box, overlap 1.00 |

Painting the lid changes nothing. So stages 1 to 10 need **the stripe as a stripe, plus either the lower body's paint
or the hand off**. The hand alone, or the lower body alone, gives nothing.

**On stage 11:**

| what is changed | result |
|---|---|
| (a) The floor lowered to this barrel's own strength (0.47) | The candidate passes both checks (orange part 1.07 against 0.8; above the top 0.27 d against 0.15). The paint gives the stripe 99 % and the lower body 55 %. Stages 1 to 10 then draw orange (210, 204, 435, 400), overlap 0.75. The frame has 3 candidates at that floor against 1 at 1.15 |
| (b) The stripe against the upper body alone, on every row | Strength 1.45, the checks pass. But the paint knows only the upper body's color: the lower body comes out 28 % orange and 27 % blue, and stages 1 to 10 draw no box |
| (c) The asymmetric sandwich of L-f (upper side 1.15, lower side at a weaker bar) | No candidate at a lower bar of 0.45 or more. At 0.4 and under: the same box as (a), overlap 0.75 |
| (d) A smaller offset in the channel (M2) | Lower side 0.48, 0.53, 0.56 at offsets 8, 4, 1. Not enough |
| (e) The stripe by structure (stage 11b of 2026-12-04, in no version) | Needs the body color in 0.6 of both body bands. Upper band 0.99, lower band 0.27. No candidate |
| A camera tilt fitted to this barrel (24.0 degrees against our 22.25) | Strength 0.46. No change |

**On the colors (every pixel, no patch rule):** the lid needs the orange hue limit at 16 (98 % painted). The lower
body needs the orange saturation floor near 100 (88 % painted; 54 % at 120). In this frame that raises orange paint
from 66,808 px to 112,291 px.

## The geometry on this barrel

The brief says the geometry puts the stripe 15 to 30 rows too high. That holds when the stripe is placed from the
box: from the top row (198) the geometry puts the stripe at rows 311 to 349 and the base at 381, 22 rows and 29 rows
too high. From the width (180 px): stripe 316 to 354.

It does not hold for stage 11, which starts from the stripe's own row. From row 349 the geometry gives top 205,
stripe 329 to 369, base 401, width 190. That is within 9 rows and 10 px of what is seen. So the geometry costs this
barrel a tight box (the what-if boxes are 225 px wide and end at row 400), but not the box.

## The blue barrel of the same frame

Its lid and upper body read hue 104 to 108 with saturation 44 to 50 (floor 113). Its lower body is gray (37, 37, 37).
The fixed colors paint only its orange stripe (84 %).

- **Current, No-correction:** stage 4 turns the painted stripe into an orange close-up box (30, 269, 205, 480), a
  wrong-color box (overlap 0.43). Stage 11 has the right candidate (blue, strength 1.21, sides 1.35 and 1.23) but
  its stripe point lies in that box: `found_already`. The overlap rule of L-a leaves it, by design.
- **With-correction:** the close-up box gives way (the yield), stage 11 paints 25,698 px, stages 1 to 10 draw blue
  (0, 197, 200, 382), overlap 0.83.

## `robot_snap0`, the single orange close-up

The same colors: gray stripe (38, 38, 38), lid at hue 15, lower body at saturation 107. Stage 11 reads 1.34 above
and 0.33 below at the stripe's middle. Every version boxes it by the close-up rule: the painted upper body is a
piece with its top at row 248, and a top at row 241 or lower is a close-up. Box (211, 248, 439, 480), overlap 0.91.
No-correction's one-sided stripe also reads it (1.21) and is told `found_already`.

So the two orange barrels look alike. The near one is boxed because it is near enough to be a close-up. The one in
`robot_snap2` is 43 rows too far for that and has no hand-free body, so it needs its stripe, and the stripe is gray
with a dim body under it.
