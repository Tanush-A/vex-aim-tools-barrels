# R1: why a barrel flickers over the 11 runs of a still photo

Barrels ever found 406 (406 in scope). Flickering (found in some runs, not in others): 45 (45 in scope); of them 30 have no box on them in some run, 15 always have a box that moves across the scoring rule. Boxes with an edge moving over 10 % of the height: 70 (70 in scope).

One line per cause (the name in DETECTOR-MAP.md). A barrel's cause is the most common one over its pairs of runs. "mask px" = the median number of color-mask pixels that differ between the two runs in the barrel's label box grown 15 % (and as a share of that area). "move" = the median of the largest edge move when both runs have a box.

| cause | family | flickering barrels | of them: box gone / box moved | in scope | edge over 10 % | drawn in | mask px (share) | move px (of H) | example |
|---|---|---|---|---|---|---|---|---|---|
| 11.3 no candidate (strength_min 1.15, width_share 0.5) | the paint (color step, stage 11, stage 12) | 6 | 6 / 0 | 6 | 2 | stage 11: 8 | 136 (3.7 %) | 7 (16 %) | lampcool3_wood_clutter_01 -F-F--FFF-F |
| 11.4 found_already (the stripe point is inside a box of stages 1-10) | the paint (color step, stage 11, stage 12) | 4 | 4 / 0 | 4 | 1 | stage 11: 5 | 172 (3.5 %) | 52 (63 %) | lampcool6_wood_cluster_01 ----F------ |
| 2.1 stripe: area (min_area_px 20) | a pass/fail check | 3 | 2 / 1 | 3 | 3 | stages 1-10 on the color mask: 5, stage 12: 1 | 198 (4.4 %) | 14 (30 %) | lampcool6_wood_touch_02 oFo-ooFFo-o |
| 3.2.1 slice_not_full (a thin stripe with a predicted edge) | a pass/fail check | 3 | 2 / 1 | 3 | 1 | stage 12: 2, stages 1-10 on the color mask: 2 | 48 (1.2 %) | 6 (14 %) | overheaddim_palewood_edge_01 -------FF-- |
| 3.2.1 seen bottom moved (_body_extent: the body walked from the stripe) | a measured extent moved | 3 | 1 / 2 | 3 | 0 | the frame-edge rule: 1, stages 1-10 on the color mask: 1, stage 11: 1 | 190 (3.9 %) | 4 (4 %) | lampcool3_wood_core_01 FoFFFoFFFFo |
| 3.2.1 predicted bottom moved (the stripe's row) | a measured extent moved | 2 | 0 / 2 | 2 | 1 | stages 1-10 on the color mask: 2, stage 12: 1 | 198 (2.4 %) | 9 (12 %) | lampwarm6_ottoman_core_01 FoFoFooFFFo |
| 3.2.2 outline_unknown (thin stripe, no side placed) | a pass/fail check | 2 | 2 / 0 | 2 | 1 | stages 1-10 on the color mask: 3 | 340 (2.1 %) | 12 (18 %) | window_black_occl_02 --FF---F-F- |
| 12.1 no found barrel in the frame (no reference colors) | the paint (color step, stage 11, stage 12) | 2 | 2 / 0 | 2 | 0 | stage 12: 2 | 126 (2.4 %) | gone | window_black_occl_02 --FF---F-F- |
| 2.3 stripe: height (0.45 to 1.6 stripe heights, 10th-90th percentile rows) | a pass/fail check | 2 | 2 / 0 | 2 | 0 | stage 11: 1, stages 1-10 on the color mask: 1 | 343 (5.4 %) | 14 (20 %) | lampmid3_wood_cluster_01 FFFFFFFFF-F |
| 3.2.1 bottom: seen <-> predicted (read_edges, edge tolerance 15 % H) | a switch between two answers | 2 | 0 / 2 | 2 | 0 | stages 1-10 on the color mask: 1, the frame-edge rule: 1 | 477 (4.5 %) | 5 (5 %) | lampcool3_wood_occl_04 FFFFFFFFooF |
| 3.2.3 body_min (holds_body) | a pass/fail check | 2 | 2 / 0 | 2 | 0 | stage 12: 2 | 121 (3.8 %) | 3 (7 %) | lampcool3_wood_occl_02 F---F--oFF- |
| 3.2.2 side measure, one rule (whole_stripe) | a measured extent moved | 1 | 0 / 1 | 1 | 19 | stage 11: 12, stages 1-10 on the color mask: 8 | 161 (3.3 %) | 7 (12 %) | lampwarm6_ottoman_clutter_01 FFFoFFoFFFF |
| 2 join of stripe pieces (_join_pieces) | a switch between two answers | 1 | 0 / 1 | 1 | 10 | stages 1-10 on the color mask: 6, stage 11: 4, stage 12: 1 | 338 (4.7 %) | 10 (14 %) | window_black_touch_02 FoFF-oFooF- |
| 8 half stripe: far_edge | a pass/fail check | 1 | 0 / 1 | 1 | 2 | stages 1-10 on the color mask: 3 | 258 (4.1 %) | 9 (15 %) | lampcool3_wood_core_01 FFoFFoFoFFF |
| 10 verify: readings (a guessed side, both edges predicted, seen span under 0.8 W) | a pass/fail check | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 570 (3.4 %) | 20 (20 %) | window_black_clutter_02 oooooooFoFo |
| 2.4 stripe: width (under 0.45 stripe heights wide) | a pass/fail check | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 364 (4.3 %) | 31 (42 %) | lampcool6_ottoman_clutter_01 FoFFFFFFFFF |
| 3.2.2 side rule: whole_stripe <-> centred | a switch between two answers | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 238 (3.4 %) | 18 (27 %) | lampcool6_wood_touch_02 oFoFooFFooo |
| 6.2 cap: width | a pass/fail check | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 27 (0.8 %) | 9 (20 %) | window_light_occl_02 FFoFFFFFFFF |
| 1.3 piece: width (0.4 to 1.6 W) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 5964 (6.6 %) | gone | lampcool3_wood_held_01 -F-F-F--F-- |
| 11.9 its box is on a box of stages 1-10: not added (counting.is_on) | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 11: 1 | 490 (6.7 %) | 18 (26 %) | lampcool6_ottoman_touch_01 -FFFFFFFFFo |
| 12.5 guard: extent_top | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 12: 1 | 115 (3.3 %) | gone | lampcool6_wood_clutter_01 -----F-FFF- |
| 12.5 its box is on an existing box: not added | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 12: 1 | 302 (2.7 %) | gone | window_black_touch_02 F-FFoooooF- |
| 2 no stripe in the sandwich (no stripe pixel with body above and below: the paint) | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 12: 1 | 80 (2.4 %) | gone | window_black_far_01 FF-FF-FFFFF |
| 4.1 close-up: covered (a box shares over 0.3 of its width and rows) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 5000 (5.6 %) | gone | lampwarm6_wood_close_01 -FFFFFFFFFF |
| 4.2 close-up: stripeless (the close-up row: box to the frame bottom, or top at row 241 or lower) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 760 (0.8 %) | gone | overheaddim_palewood_close_01 FFFFF-F-F-F |
| 3.2.2 side measure, one rule (body_span) | a measured extent moved | 0 | 0 / 0 | 0 | 7 | stage 11: 5, stages 1-10 on the color mask: 2 | 47 (2.2 %) | 6 (17 %) | both_abpgray_touch_01 FFFFFFFFFFF |
| 1 piece right (the blob's min/max; the waist cut) | a measured extent moved | 0 | 0 / 0 | 0 | 3 | stages 1-10 on the color mask: 3 | 6940 (7.1 %) | 64 (42 %) | lampcool3_wood_held_01 -F-F-F--F-- |
| 3.2.2 side rule: body_span <-> hidden_side | a switch between two answers | 0 | 0 / 0 | 0 | 3 | stages 1-10 on the color mask: 3 | 128 (5.0 %) | 11 (21 %) | lampcool6_bathtile_clutter_01 FFFFFFFFFFF |
| 12.5 min_new_px (under 20 newly painted pixels in the box) | the paint (color step, stage 11, stage 12) | 0 | 0 / 0 | 0 | 2 | stage 12: 2 | 732 (4.7 %) | 16 (18 %) | lampcool3_wood_occl_02 F---F--oFF- |
| 2.5 a wide stripe cut into two barrels or not (stripe_merge 1.4 W, body_width 1.2 W2) | a switch between two answers | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 144 (3.0 %) | 20 (38 %) | lampmid6_glass_clutter_01 FFFFFFFFFFF |
| 3.2.1 seen top moved (_body_extent: the body walked from the stripe) | a measured extent moved | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 54 (3.8 %) | 4 (12 %) | lampcool6_bathtile_occl_02 FFFFFFFFFFF |
| 2.6 thin or not (narrower than a stripe height, or taller than wide) | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stage 12: 1 | 95 (2.9 %) | 5 (11 %) | window_black_far_01 FF-FF-FFFFF |
| 3.1 stripe_piece (a second piece of a found barrel's stripe) | a pass/fail check | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 57 (3.8 %) | 8 (25 %) | lampcool6_bathtile_core_01 FFFFFFFFFFF |
| 3.2.2 side rule: hidden_side <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 138 (3.4 %) | 13 (25 %) | campus_light_clutter_02 FFFFFFFFFFF |
| 3.2.2 side rule: outline <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 106 (2.7 %) | 8 (16 %) | lampcool6_bathtile_core_01 FFFFFFFFFFF |
| 3.2.2 side rule: whole_stripe <-> body_span | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stage 11: 1 | 137 (2.8 %) | 11 (19 %) | lampcool3_wood_cluster_01 FFFFFFFFFFF |
| 3.2.2 side rule: whole_stripe <-> hidden_side | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 621 (8.5 %) | 39 (56 %) | lampmid6_ottoman_touch_01 FFoFFoFF-FF |
| 8 half stripe: width | a pass/fail check | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 188 (2.9 %) | 10 (16 %) | lampcool6_wood_clutter_01 F-Fo-Foo-FF |

## By family

| family | flickering barrels | in scope | edge over 10 % |
|---|---|---|---|
| a switch between two answers | 4 | 4 | 21 |
| a measured extent moved | 6 | 6 | 32 |
| a pass/fail check | 19 | 19 | 12 |
| the paint (color step, stage 11, stage 12) | 16 | 16 | 5 |
