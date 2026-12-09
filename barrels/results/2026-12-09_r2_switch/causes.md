# Why boxes flicker on a still photo: the causes, by version (brightness 1 left out)

F = flickering barrels (found in some of the 11 runs, not in others) this cause explains. J = boxes with an edge moving over 10 % of the barrel's height that it explains. A barrel's cause = the most common one over its pairs of runs (`switch_trace.py`).

| | today F | today J | R1 F | R1 J | N10S1 F | N10S1 J |
|---|---|---|---|---|---|---|
| barrels ever found | 391 |  | 406 |  | 433 |  |
| **all causes** | **60** (25 box gone, 35 box moved) | **103** | **45** (30 box gone, 15 box moved) | **70** | **60** (32 box gone, 28 box moved) | **98** |
| **a switch between two answers** | **12** | **48** | **4** | **21** | **13** | **36** |
| 2 join of stripe pieces (_join_pieces) | 1 | 10 | 1 | 10 | 8 | 13 |
| 3.2.1 bottom: seen <-> predicted (read_edges, edge tolerance 15 % H) | 6 | 16 | 2 |  | 3 | 3 |
| 3.2.1 top: seen <-> predicted (read_edges, edge tolerance 15 % H) | 2 | 9 |  |  | 1 | 1 |
| 3.2.2 side rule: body_span <-> hidden_side | 2 | 5 |  | 3 |  | 3 |
| 2.5 a wide stripe cut into two barrels or not (stripe_merge 1.4 W, body_width 1.2 W2) |  | 2 |  | 2 |  | 4 |
| 3.2.2 side rule: whole_stripe <-> body_span |  | 1 |  | 1 | 1 | 4 |
| 3.2.2 side rule: whole_stripe <-> centred | 1 | 1 | 1 | 1 |  |  |
| 3.2.2 side rule: outline <-> centred |  | 1 |  | 1 |  | 2 |
| 3.2.2 side rule: hidden_side <-> centred |  | 1 |  | 1 |  | 2 |
| 2.6 thin or not (narrower than a stripe height, or taller than wide) |  |  |  | 1 |  | 2 |
| 3.2.2 side rule: body_span <-> centred |  | 1 |  |  |  | 2 |
| 3.2.2 side rule: whole_stripe <-> hidden_side |  | 1 |  | 1 |  |  |
| **a measured extent moved** | **17** | **39** | **6** | **32** | **9** | **28** |
| 3.2.2 side measure, one rule (whole_stripe) | 3 | 16 | 1 | 19 | 1 | 12 |
| 3.2.1 seen bottom moved (_body_extent: the body walked from the stripe) | 11 | 3 | 3 |  | 4 | 1 |
| 3.2.2 side measure, one rule (body_span) |  | 8 |  | 7 | 1 | 8 |
| 3.2.1 seen top moved (_body_extent: the body walked from the stripe) | 3 | 9 |  | 2 |  | 1 |
| 3.2.1 predicted bottom moved (the stripe's row) |  |  | 2 | 1 | 2 | 1 |
| 1 piece right (the blob's min/max; the waist cut) |  | 3 |  | 3 |  |  |
| 3.2.2 side measure, one rule (hidden_side) |  |  |  |  |  | 4 |
| 6 cap box bottom (the cap piece's extent, steps 4 to 7) |  |  |  |  | 1 | 1 |
| **a pass/fail check** | **18** | **16** | **19** | **12** | **27** | **30** |
| 3.2.1 slice_not_full (a thin stripe with a predicted edge) | 2 | 3 | 3 | 1 | 9 | 4 |
| 2.3 stripe: height (0.45 to 1.6 stripe heights, 10th-90th percentile rows) | 2 | 2 | 2 |  | 6 | 8 |
| 2.1 stripe: area (min_area_px 20) | 3 | 4 | 3 | 3 | 3 | 2 |
| 2.4 stripe: width (under 0.45 stripe heights wide) | 2 |  | 1 | 1 | 3 | 3 |
| 3.2.2 outline_unknown (thin stripe, no side placed) | 3 | 1 | 2 | 1 |  | 3 |
| 10 verify: readings (a guessed side, both edges predicted, seen span under 0.8 W) | 1 | 2 | 1 | 1 |  | 2 |
| 8 half stripe: far_edge | 1 | 2 | 1 | 2 |  | 1 |
| 3.2.2 side_unexplained (no reason for a hidden side, no outline, stripe under 0.4 W) |  |  |  |  | 2 | 5 |
| 3.2.3 body_min (holds_body) |  |  | 2 |  | 1 | 1 |
| 6.2 cap: width | 1 |  | 1 | 1 | 1 |  |
| 4.2 close-up: stripeless (the close-up row: box to the frame bottom, or top at row 241 or lower) | 1 |  | 1 |  | 1 |  |
| 1.3 piece: width (0.4 to 1.6 W) | 1 |  | 1 |  |  |  |
| 4.1 close-up: covered (a box shares over 0.3 of its width and rows) | 1 |  | 1 |  |  |  |
| 8 not a half stripe (body on both sides, or on neither) |  |  |  |  | 1 | 1 |
| 8 half stripe: width |  | 1 |  | 1 |  |  |
| 3.1 stripe_piece (a second piece of a found barrel's stripe) |  | 1 |  | 1 |  |  |
| **the paint (color step, stage 11, stage 12)** | **13** | **0** | **16** | **5** | **11** | **4** |
| 11.3 no candidate (strength_min 1.15, width_share 0.5) | 7 |  | 6 | 2 | 5 | 2 |
| 11.4 found_already (the stripe point is inside a box of stages 1-10) | 4 |  | 4 | 1 | 2 | 1 |
| 11.9 its box is on a box of stages 1-10: not added (counting.is_on) | 1 |  | 1 |  | 1 |  |
| 12.1 no found barrel in the frame (no reference colors) |  |  | 2 |  | 1 |  |
| 2 no stripe in the sandwich (no stripe pixel with body above and below: the paint) |  |  | 1 |  | 1 |  |
| 12.5 min_new_px (under 20 newly painted pixels in the box) |  |  |  | 2 |  | 1 |
| 11.6 orange_min (0.8) | 1 |  |  |  |  |  |
| 12.5 its box is on an existing box: not added |  |  | 1 |  |  |  |
| 12.5 guard: extent_top |  |  | 1 |  |  |  |
| 12.5 guard: extent_bottom |  |  |  |  | 1 |  |

## How different are the two masks of a pair?

The color mask of the two runs, inside the barrel's label box grown 15 %: the number of pixels that differ, and as a share of that area.

| version | pairs | pixels that differ: 10th pct | median | 90th pct | share of the area: median | box move when both have a box: median px | share of H |
|---|---|---|---|---|---|---|---|
| today | 254 | 48 | 213 | 620 | 3.7 % | 8 | 14 % |
| R1 | 188 | 54 | 198 | 829 | 3.4 % | 9 | 16 % |
| N10S1 | 254 | 69 | 244 | 1378 | 4.0 % | 10 | 17 % |
