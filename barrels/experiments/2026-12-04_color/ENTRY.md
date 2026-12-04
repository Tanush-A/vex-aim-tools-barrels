# The color + logic block, then flicker (2026-12-04), branch `wip/exp-color`

Tanush, 2026-12-04, after looking at the gallery of today against S3F: fix the color windows and the logic that the
frames showed wrong, then flicker; measure everything, try combinations, report what works, make another gallery.
Dave's two frames (`robot_snap0`, `robot_snap2`) are a test: they show what is wrong, no number is chosen on them.
The three dimmest wood sets (lamp brightness 1) are not a target for now. Train frames only; no test frame opened.
Nothing is merged. Every switch added to main code is off by default (1010 tests pass, `detect_frame` unchanged).

Tools in this folder: `arms.py` (every arm), `quick.py` (the pass rule on the clean frames, counts by group),
`diff.py`, `by_scene.py`, `look.py` (picture + color mask by eye), `sized_log.py`, `feat.py`, `cand_p.py`,
`closeups2.py`, `flick_cause.py`, `gallery.py`. Noise seeds, gate and the flicker yardstick: the scripts of
`experiments/2026-12-03_flicker` (they read this folder's arms through a bridge in its `arms.py`).

## What the frames showed (by eye, then by number)

The color step's windows were fit on home daylight: orange hue 3 to 13, blue hue 103 to 119 with S at least 113.
Under a lamp the lit orange reads hue 16 to 20, the blue lid hue 98 to 100, and blue under warm light S about 55.
The correction of S3F (brighten, half gray world) does not move hue. So the barrel is half painted, and the rules
after the color step (close-up, hidden side, stripe join) are fed specks.

## Color: wider windows, only in a patch the size of a barrel (`colorx.sized`)

Plain wider windows fail: orange to hue 20 paints the wood desk and the bathroom floor (stray boxes 3.0 to 9.7); a
blue S floor of 70 paints the home wall and loses 7 barrels at home.

The rule that works. Today's windows are the core. Wider windows (orange hue to 20, blue hue from 95, blue S from 60)
are the extension. Core and extension pixels of one color are joined into patches; patches within 10 px of each other
count as one (a speckled table is one big patch). A patch keeps its extension pixels only when it is at most 1.3 barrel
widths wide and 1.5 tall for its row, fills at least 0.4 of its box, and the pixel is not below the patch's lowest
core pixel (reflections). Core pixels are never removed.

| arm (on the corrected picture, with S3F's other pieces) | found of 219 | gained / lost | stray | verdict |
|---|---|---|---|---|
| today | 168.08 | | 3.02 | |
| S3F | 182.89 | 47 / 10 | 2.53 | PASS |
| + patches by size only | 190.56 | 72 / 8 | 7.71 | PASS, too many stray |
| + link 3 px, fill 0.4 | 190.00 | 66 / 7 | 7.33 | PASS, too many stray |
| + link 6 px, fill 0.4 | 189.31 | 58 / 7 | 3.67 | PASS |
| **+ link 10 px, fill 0.4 (C10)** | **189.17** | **57 / 6** | **2.47** | **PASS** |
| + link 10, fill 0.3 | 189.14 | 58 / 6 | 2.87 | PASS |
| + link 15, fill 0.4 | 188.94 | 56 / 7 | 2.42 | PASS |
| C10, patches up to 2.4 wide | 189.39 | 58 / 5 | 2.47 | PASS |

C10 is the pick: the most cautious of the arms that keep the gain. Caution: link and fill were chosen among these
arms on the train frames.

Without the correction the same rule gives +2.4 (C10, NO CLEAR DIFFERENCE) to +6.2 (no link, no fill: PASS, stray 5.1):
the correction is still worth having. The patch rule refuses a barrel that touches a big thing of its color (two
touching barrels of one color, a barrel against a hand, an orange barrel on the wood desk): about 135 000 extension
pixels on barrels are refused for size (`sized_log.py`, measured with link 6).

## Logic

| change | what happened on train | kept in the candidate |
|---|---|---|
| Pixels above the horizon are cleared, instead of the whole piece being refused (`x_horizon_clip`; Tanush) | no box changes | yes (the fact is right; unproven) |
| A close-up box gives way when stage 11 paints a stripe of the other color inside it (`yield`) | no box changes; on Dave's two-barrel frame the wrong orange box becomes a blue box on the blue barrel | yes (came from Dave's frame; unproven on train) |
| A close-up whose stripe runs out of the frame bottom (`x_closeup_two`) | no box changes once the color is fixed | yes, harmless |
| **The side blend** (`x_side_mix` 0.1): near the two switches at 0.8 W both side answers are computed and mixed | found unchanged, one more stray box (2.47 to 2.72); shown jumps under noise 81 to 57 | **yes** |
| The waist rule (`x_join_cut`): stripe pieces on either side of a blob's waist are not joined | fixes `lampmid3_wood_touch_02` by eye; breaks `lampmid6_ottoman_touch_01` and `window_black_touch_02`; 189.17 to 187.92 | no |
| A sparse stripe draws no box, stage 11 reads it (`x_stripe_fill` 0.3) | found -2.2, stray -0.7 | no |
| Stage 11 overrules a box it disagrees with (`yield` occl / all) | found -1.5 to -3.9, stray +3 | no |
| Stage 11 for a half-hidden barrel: strength over the passing columns only (`x_pass_mean`) | +24 barrels on today's detector, but 5 boxes on the jar and the tins, 2 on cluttered empty frames: FAIL | no |
| Stage 11 with the lower body cut by the frame (`x_low_keep`) | no box changes | no |
| A gray stripe by structure, stage 11b (`gray.py`) | no barrel gained, one stray box | no |
| Smoothing the picture before the color step (median 3) | found -3.3, stray +2.8; flickering barrels under noise 68 to 46 | no (see flicker) |

Not fixable by a number measured here: the jar (red-brown glass, a blue label; `feat.py`: no brightness, saturation,
fill or darkness value separates it from a barrel); the lid peeking over a nearer barrel (`lampcool3_wood_occl_04`:
12 px tall where the cap rule asks 16); the barrel behind the eraser on the ottoman (its orange top joins nothing of
barrel size).

## The candidate: N10S1

S3F's pieces (correction for the color step, frame edge, stage 12, edge blend 0.25) + C10 + the side blend 0.1 +
horizon clip + close-up yields. Live it adds: hints in stage 11 (F2), in the color patches and in stage 12
(`hints: 2`), and the tracker holds a shown barrel through 3 missed frames (`TrackConfig.hold`).

Per frame, by place (found, wrong boxes in brackets):

| place / light | barrels | today | S3F | candidate |
|---|---|---|---|---|
| home white, daylight | 29 | 28 (0) | 28 (0) | 28 (0) |
| campus white | 35 | 35 (0) | 35 (0) | 35 (0) |
| campus white, occlusion set | 32 | 27 (0) | 27 (0) | 27 (0) |
| campus gray | 16 | 15 (0) | 15 (0) | 15 (0) |
| glass, daylight | 15 | 14 (0) | 15 (1) | 15 (1) |
| black table, daylight | 26 | 5 (0) | 16 (0) | 21 (0) |
| pale wood, dim | 15 | 13 (1) | 13 (0) | 13 (0) |
| lamp, wood desk (not the dimmest) | 126 | 79 (6) | 97 (3) | 104 (2) |
| lamp, bathroom tile | 60 | 54 (2) | 57 (3) | 57 (4) |
| lamp, glass table | 60 | 60 (3) | 60 (5) | 60 (4) |
| lamp, black ottoman | 60 | 32 (1) | 35 (1) | 37 (1) |
| lamp, wood desk, dimmest | 63 | 0 | 1 | 1 |

Normal light: 120 of 127 (today 119), one wrong box (the jar on the glass table). One box at the gray table is
4 px shorter with the edge blend and falls outside the scoring tolerance; nothing else changes there.
Harsh light without the dimmest: 292 of 347 (today 243, S3F 278).

Dave's frames (a test, never tuned on): the single orange barrel is found by every version. The two-barrel frame:
today and S3F draw an orange box on the blue barrel; the candidate draws a blue box on the blue barrel and still
misses the orange one (its stripe reads gray, and the hand joins its orange into one big patch).

Speed, laptop, other jobs running: today 89 ms, S3F 300 ms, candidate 311 ms a frame (about 3.5 x). Where it goes:
stage 12 40 %, stages 1-10 (run 1.7 times) 24 %, the contrast response (computed twice) 15 %, the color patches 12 %.

Judge (`judge_arms.py N10S1`): PASS on the clean frames (+21.09, 57 gained / 6 lost, stray 3.02 to 2.72, no box on a
clean empty frame, 0.45 on cluttered empty frames against 0) and on each of six photo-noise seeds (+9.14 to +20.07,
mean +13.45; margin +5.70). Under noise its stray boxes are above today's in 5 of 6 seeds (4.0 to 7.4 against 4.2 to
6.2). Gate (`gate_check.py N10S1`): PASS; lower inside the margin: glass, bathroom, ottoman, cluttered empty frames.

## Flicker

Why the candidate flickers (`flick_cause.py`, 11 runs a frame, no tracker): 68 of 441 barrels ever found (today 60 of
391: the same share). 28 always have a box that moves across the tolerance (the right edge most often); 40 have no
box in some runs (drawn by stages 1-10: 22, stage 12: 12, contrast: 5). Traced: under lamp light the stripe is painted
in specks, so the stripe that stage 2 finds changes from run to run, and with it the side rule.

| | today | today + hold | F1b + F2 + hold, no stack | candidate, raw | candidate + F2 + hold | candidate, full live |
|---|---|---|---|---|---|---|
| noise: barrels that flicker / ever found | 60 / 391 (15.3 %) | same | 39 / 393 (9.9 %) | 67 / 441 (15.2 %) | 68 / 442 | **60 / 444 (13.5 %)** |
| noise: shown on/off | 17 | 10 | 8 | 34 | 16 | **16** |
| noise: shown jumps | 89 | 88 | 58 | 57 | 68 | **29** |
| recordings: gaps | 12 | 12 | 5 | 3 | 3 | **3** |
| recordings: one-frame boxes | 19 | 19 | 17 | 8 | 8 | **10** |
| recordings: shown on/off | 38 | 25 | 25 | 25 | 23 | **23** |
| recordings: shown jumps (camera motion) | 67 | 71 | 66 | 76 | 77 | 85 |

"Full live" = the side blend, hints in stage 11, in the color patches and in stage 12, and the tracker hold of 3
frames (arm `N10S1H2T`). On the two recordings where nothing should change (black table, wood) shown on/off goes
9 + 8 to 2 + 4. The jumps on the recordings are the camera moving in four of the six: for no arm does a shown box
come back after a jump, except 3 times on the black table with the full live setup (`rec_jumps.py`).

A flicker gate as an experiment (`flick_gate.py`; not in `report.py --gate`): FAIL when an arm is above today in the
share of flickering barrels, shown on/off or shown jumps under noise, or gaps, one-frame boxes or shown on/off on the
recordings. The candidate raw: FAIL (shown on/off under noise 34 against 17). With F2 and hold: FAIL by 0.1 point of
share. Full live: PASS.

Tried for flicker and not kept:
- the shown box moving half way to the new box each frame (`TrackConfig.ema` 0.5): frames of the pan where the shown
  box trails by over 10 % go 14 % to 45 %;
- a detection keeping its track when half inside it (`match_on`): no change;
- smoothing before the color step (median 3): under noise 68 to 46 flickering barrels, but on the recordings no better
  (shown on/off 27, jumps 80), and -3.3 found, +2.8 stray boxes;
- a check for close-up boxes on wood grain (`closeups2.py`): with the candidate's colors only 3 close-up boxes off a
  barrel in 1044 runs, and no solidity number separates them from held lids.

## Cautions

- The link (10 px) and the fill (0.4) of the color patches were chosen among arms on the train frames.
- The close-up yield came from Dave's two-barrel frame and changes no train frame.
- The side blend 0.1 and the hold of 3 frames were the first values tried; 0.2 gives the same count.
- Everything was shaped on the train frames: a pre-registered test look is the honest check before adopting.
- Main code changes (detector, contrast, tracker, stage 12, a new color step) need a walkthrough and Tanush's
  "understood".
