# N10S1: why a barrel flickers over the 11 runs of a still photo

Barrels ever found 441 (433 in scope). Flickering (found in some runs, not in others): 67 (60 in scope); of them 39 have no box on them in some run, 28 always have a box that moves across the scoring rule. Boxes with an edge moving over 10 % of the height: 99 (98 in scope).

One line per cause (the name in DETECTOR-MAP.md). A barrel's cause is the most common one over its pairs of runs. "mask px" = the median number of color-mask pixels that differ between the two runs in the barrel's label box grown 15 % (and as a share of that area). "move" = the median of the largest edge move when both runs have a box.

| cause | family | flickering barrels | of them: box gone / box moved | in scope | edge over 10 % | drawn in | mask px (share) | move px (of H) | example |
|---|---|---|---|---|---|---|---|---|---|
| 3.2.1 slice_not_full (a thin stripe with a predicted edge) | a pass/fail check | 9 | 7 / 2 | 9 | 4 | stages 1-10 on the color mask: 8, stage 12: 5 | 188 (3.6 %) | 10 (15 %) | lampmid3_wood_occl_02 ----F------ |
| 2.1 stripe: area (min_area_px 20) | a pass/fail check | 9 | 8 / 1 | 3 | 2 | stages 1-10 on the color mask: 11 | 334 (5.6 %) | 23 (17 %) | both_abpgray_core_01 FFoFFFoFoFo |
| 2 join of stripe pieces (_join_pieces) | a switch between two answers | 8 | 3 / 5 | 8 | 13 | stages 1-10 on the color mask: 20, stage 12: 1 | 430 (6.1 %) | 20 (29 %) | lampcool3_wood_touch_02 FFFFFFFFFoo |
| 2.3 stripe: height (0.45 to 1.6 stripe heights, 10th-90th percentile rows) | a pass/fail check | 6 | 4 / 2 | 6 | 8 | stages 1-10 on the color mask: 13, stage 11: 1 | 436 (5.4 %) | 16 (20 %) | lampcool3_wood_clutter_01 FFFFFFFoFFF |
| 11.3 no candidate (strength_min 1.15, width_share 0.5) | the paint (color step, stage 11, stage 12) | 5 | 5 / 0 | 5 | 2 | stage 11: 7 | 180 (2.6 %) | 9 (14 %) | lampcool3_wood_clutter_01 -FFFFFFFFFF |
| 3.2.1 seen bottom moved (_body_extent: the body walked from the stripe) | a measured extent moved | 4 | 0 / 4 | 4 | 1 | stages 1-10 on the color mask: 4, the frame-edge rule: 1 | 291 (3.0 %) | 3 (5 %) | lampcool6_glass_edge_01 FFFFFFoFFFF |
| 2.4 stripe: width (under 0.45 stripe heights wide) | a pass/fail check | 3 | 1 / 2 | 3 | 3 | stages 1-10 on the color mask: 6 | 301 (4.2 %) | 14 (19 %) | lampcool3_wood_core_01 FooooFFoFoF |
| 3.2.1 bottom: seen <-> predicted (read_edges, edge tolerance 15 % H) | a switch between two answers | 3 | 0 / 3 | 3 | 3 | stages 1-10 on the color mask: 6 | 824 (4.5 %) | 8 (10 %) | lampcool3_wood_core_01 oFFFFFFFFFF |
| 3.2.2 side_unexplained (no reason for a hidden side, no outline, stripe under 0.4 W) | a pass/fail check | 2 | 1 / 1 | 2 | 5 | stages 1-10 on the color mask: 6, stage 12: 1 | 195 (4.0 %) | 16 (22 %) | lampwarm3_wood_occl_02 -------F--- |
| 11.4 found_already (the stripe point is inside a box of stages 1-10) | the paint (color step, stage 11, stage 12) | 2 | 2 / 0 | 2 | 1 | stage 11: 3 | 303 (3.4 %) | 56 (68 %) | lampwarm6_wood_cluster_01 FFF--FFFFFF |
| 3.2.1 predicted bottom moved (the stripe's row) | a measured extent moved | 2 | 0 / 2 | 2 | 1 | stages 1-10 on the color mask: 2, stage 12: 1 | 1656 (10.7 %) | 11 (12 %) | lampmid6_ottoman_clutter_01 FFFFFFFoFFF |
| 12.1 no found barrel in the frame (no reference colors) | the paint (color step, stage 11, stage 12) | 2 | 2 / 0 | 1 | 0 | stage 12: 2 | 445 (4.3 %) | gone | lampcool1_wood_cluster_01 -----F----- |
| 3.2.2 side measure, one rule (whole_stripe) | a measured extent moved | 1 | 0 / 1 | 1 | 12 | stages 1-10 on the color mask: 12, stage 11: 1 | 120 (3.2 %) | 7 (17 %) | lampwarm6_ottoman_clutter_01 FFFoFFoFFFF |
| 3.2.2 side measure, one rule (body_span) | a measured extent moved | 1 | 0 / 1 | 1 | 8 | stages 1-10 on the color mask: 8, stage 11: 1 | 170 (3.9 %) | 7 (15 %) | window_black_occl_03 ooooooooFoo |
| 3.2.2 side rule: whole_stripe <-> body_span | a switch between two answers | 1 | 1 / 0 | 1 | 4 | stages 1-10 on the color mask: 5 | 385 (5.6 %) | 19 (28 %) | lampmid3_wood_touch_02 FFo-FoFoFFo |
| 3.2.1 top: seen <-> predicted (read_edges, edge tolerance 15 % H) | a switch between two answers | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 920 (7.0 %) | 8 (10 %) | lampwarm3_wood_touch_02 FFoFFFoFFFF |
| 3.2.3 body_min (holds_body) | a pass/fail check | 1 | 1 / 0 | 1 | 1 | stage 12: 1, stages 1-10 on the color mask: 1 | 428 (3.3 %) | 23 (24 %) | window_black_far_01 FF-FFFFFFoF |
| 6 cap box bottom (the cap piece's extent, steps 4 to 7) | a measured extent moved | 1 | 0 / 1 | 1 | 1 | stage 12: 2 | 78 (1.5 %) | 6 (10 %) | window_black_occl_02 oFoooFFFFoF |
| 8 not a half stripe (body on both sides, or on neither) | a pass/fail check | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 154 (2.7 %) | 8 (13 %) | window_abpwhite_occlx_06 oFoooooFooo |
| 11.9 its box is on a box of stages 1-10: not added (counting.is_on) | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 11: 1 | 381 (5.2 %) | gone | lampmid6_ottoman_touch_01 -Fo-F--F-FF |
| 12.5 guard: extent_bottom | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 12: 1 | 197 (5.7 %) | gone | lampwarm6_wood_clutter_01 FF-FFFFFFFF |
| 2 no stripe in the sandwich (no stripe pixel with body above and below: the paint) | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 989 (30.4 %) | gone | window_black_far_01 FF-FF-FFFFF |
| 4.2 close-up: stripeless (the close-up row: box to the frame bottom, or top at row 241 or lower) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 1833 (2.0 %) | gone | lampmid6_ottoman_close_01 -FF-F--F--F |
| 6.2 cap: width | a pass/fail check | 1 | 0 / 1 | 1 | 0 | stages 1-10 on the color mask: 1 | 122 (2.9 %) | 18 (35 %) | lampwarm6_wood_cluster_01 FFoFFFFFFFo |
| 2.5 a wide stripe cut into two barrels or not (stripe_merge 1.4 W, body_width 1.2 W2) | a switch between two answers | 0 | 0 / 0 | 0 | 4 | stages 1-10 on the color mask: 3, stage 11: 1 | 152 (3.4 %) | 16 (30 %) | campus_light_clutter_02 FFFFFFFFFFF |
| 3.2.2 side measure, one rule (hidden_side) | a measured extent moved | 0 | 0 / 0 | 0 | 4 | stages 1-10 on the color mask: 4 | 228 (6.0 %) | 10 (15 %) | lampcool6_bathtile_occl_02 FFFFFFFFFFF |
| 3.2.2 side rule: body_span <-> hidden_side | a switch between two answers | 0 | 0 / 0 | 0 | 4 | stages 1-10 on the color mask: 4 | 244 (5.7 %) | 11 (19 %) | lampcool1_wood_cluster_01 -F-Foo--FoF |
| 3.2.2 outline_unknown (thin stripe, no side placed) | a pass/fail check | 0 | 0 / 0 | 0 | 3 | stages 1-10 on the color mask: 3 | 167 (4.5 %) | 12 (23 %) | lampcool6_ottoman_occl_02 -F-FFFF---- |
| 10 verify: readings (a guessed side, both edges predicted, seen span under 0.8 W) | a pass/fail check | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 136 (6.6 %) | 5 (12 %) | lampcool6_wood_clutter_01 FFFFFFFFFFF |
| 2.6 thin or not (narrower than a stripe height, or taller than wide) | a switch between two answers | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 128 (2.6 %) | 10 (18 %) | lampcool6_wood_cluster_01 FFFFFFFFFFF |
| 3.2.2 side rule: body_span <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 92 (4.8 %) | 6 (16 %) | lampmid6_wood_clutter_01 FFFFFFFFFFF |
| 3.2.2 side rule: hidden_side <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 60 (3.1 %) | 4 (11 %) | lampmid3_wood_core_01 FFFFFFFFFFF |
| 3.2.2 side rule: outline <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 107 (3.0 %) | 12 (26 %) | lampcool6_ottoman_clutter_01 FFFFFFFFFFF |
| 12.5 min_new_px (under 20 newly painted pixels in the box) | the paint (color step, stage 11, stage 12) | 0 | 0 / 0 | 0 | 1 | stage 12: 1 | 175 (2.6 %) | 18 (29 %) | window_black_held_01 FFooFFFFFFo |
| 3.2.1 seen top moved (_body_extent: the body walked from the stripe) | a measured extent moved | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 33 (2.5 %) | 3 (10 %) | lampcool6_glass_clutter_01 FFFFFFFFFFF |
| 8 half stripe: far_edge | a pass/fail check | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 99 (3.0 %) | 7 (16 %) | window_black_far_01 FF-FFoFFFFF |

## By family

| family | flickering barrels | in scope | edge over 10 % |
|---|---|---|---|
| a switch between two answers | 13 | 13 | 37 |
| a measured extent moved | 9 | 9 | 28 |
| a pass/fail check | 33 | 27 | 30 |
| the paint (color step, stage 11, stage 12) | 12 | 11 | 4 |
