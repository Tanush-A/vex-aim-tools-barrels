# today: why a barrel flickers over the 11 runs of a still photo

Barrels ever found 391 (391 in scope). Flickering (found in some runs, not in others): 60 (60 in scope); of them 25 have no box on them in some run, 35 always have a box that moves across the scoring rule. Boxes with an edge moving over 10 % of the height: 103 (103 in scope).

One line per cause (the name in DETECTOR-MAP.md). A barrel's cause is the most common one over its pairs of runs. "mask px" = the median number of color-mask pixels that differ between the two runs in the barrel's label box grown 15 % (and as a share of that area). "move" = the median of the largest edge move when both runs have a box.

| cause | family | flickering barrels | of them: box gone / box moved | in scope | edge over 10 % | drawn in | mask px (share) | move px (of H) | example |
|---|---|---|---|---|---|---|---|---|---|
| 3.2.1 seen bottom moved (_body_extent: the body walked from the stripe) | a measured extent moved | 11 | 0 / 11 | 11 | 3 | stage 11: 11, stages 1-10 on the color mask: 3 | 162 (3.8 %) | 4 (8 %) | lampcool3_wood_touch_02 FFoFFFFFFFF |
| 11.3 no candidate (strength_min 1.15, width_share 0.5) | the paint (color step, stage 11, stage 12) | 7 | 7 / 0 | 7 | 0 | stage 11: 7 | 144 (3.7 %) | gone | lampcool3_wood_clutter_01 -F-F--FFF-F |
| 3.2.1 bottom: seen <-> predicted (read_edges, edge tolerance 15 % H) | a switch between two answers | 6 | 0 / 6 | 6 | 16 | stage 11: 18, stages 1-10 on the color mask: 4 | 274 (4.9 %) | 9 (13 %) | lampcool3_wood_occl_04 FFFFFFFFooF |
| 11.4 found_already (the stripe point is inside a box of stages 1-10) | the paint (color step, stage 11, stage 12) | 4 | 4 / 0 | 4 | 0 | stage 11: 4 | 206 (3.6 %) | gone | lampcool6_wood_cluster_01 ----F------ |
| 3.2.2 side measure, one rule (whole_stripe) | a measured extent moved | 3 | 0 / 3 | 3 | 16 | stage 11: 12, stages 1-10 on the color mask: 7 | 172 (3.3 %) | 7 (12 %) | lampcool6_ottoman_touch_01 FFFFFFFFoFo |
| 3.2.1 seen top moved (_body_extent: the body walked from the stripe) | a measured extent moved | 3 | 0 / 3 | 3 | 9 | stages 1-10 on the color mask: 8, stage 11: 4 | 67 (2.2 %) | 5 (13 %) | lampcool3_wood_cluster_01 FFFFFFFoFFF |
| 2.1 stripe: area (min_area_px 20) | a pass/fail check | 3 | 2 / 1 | 3 | 4 | stages 1-10 on the color mask: 7 | 251 (5.2 %) | 14 (30 %) | lampcool6_wood_touch_02 oFo-ooFoo-o |
| 3.2.2 outline_unknown (thin stripe, no side placed) | a pass/fail check | 3 | 3 / 0 | 3 | 1 | stages 1-10 on the color mask: 4 | 262 (2.1 %) | 12 (18 %) | window_black_cluster_01 -FFFFFFFFFF |
| 3.2.1 top: seen <-> predicted (read_edges, edge tolerance 15 % H) | a switch between two answers | 2 | 0 / 2 | 2 | 9 | stage 11: 10, stages 1-10 on the color mask: 1 | 217 (3.1 %) | 10 (15 %) | lampmid6_wood_touch_02 oFFFFFFFFFF |
| 3.2.2 side rule: body_span <-> hidden_side | a switch between two answers | 2 | 0 / 2 | 2 | 5 | stages 1-10 on the color mask: 7 | 67 (4.6 %) | 8 (20 %) | campus_light_cluster_02 FoooFoFFFFF |
| 3.2.1 slice_not_full (a thin stripe with a predicted edge) | a pass/fail check | 2 | 0 / 2 | 2 | 3 | stages 1-10 on the color mask: 5 | 213 (3.0 %) | 13 (19 %) | both_abpgray_core_01 FFFFFFFoFFF |
| 2.3 stripe: height (0.45 to 1.6 stripe heights, 10th-90th percentile rows) | a pass/fail check | 2 | 2 / 0 | 2 | 2 | stages 1-10 on the color mask: 3, stage 11: 1 | 378 (4.2 %) | 11 (16 %) | lampmid3_wood_cluster_01 FFFFFFFFF-F |
| 2.4 stripe: width (under 0.45 stripe heights wide) | a pass/fail check | 2 | 1 / 1 | 2 | 0 | stages 1-10 on the color mask: 2 | 278 (2.9 %) | 25 (34 %) | lampcool6_ottoman_clutter_01 FoFFFFFFFFF |
| 2 join of stripe pieces (_join_pieces) | a switch between two answers | 1 | 0 / 1 | 1 | 10 | stages 1-10 on the color mask: 8, stage 11: 3 | 338 (4.0 %) | 10 (17 %) | window_black_touch_02 FoFF-o-oo-- |
| 10 verify: readings (a guessed side, both edges predicted, seen span under 0.8 W) | a pass/fail check | 1 | 0 / 1 | 1 | 2 | stages 1-10 on the color mask: 3 | 557 (3.5 %) | 22 (21 %) | window_black_clutter_02 oooooooFoFo |
| 8 half stripe: far_edge | a pass/fail check | 1 | 0 / 1 | 1 | 2 | stages 1-10 on the color mask: 3 | 258 (4.1 %) | 11 (18 %) | lampcool3_wood_core_01 FFoFFoFoFFF |
| 3.2.2 side rule: whole_stripe <-> centred | a switch between two answers | 1 | 0 / 1 | 1 | 1 | stages 1-10 on the color mask: 2 | 254 (3.7 %) | 22 (34 %) | lampcool6_wood_touch_02 oFoFooFFooo |
| 1.3 piece: width (0.4 to 1.6 W) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 5964 (6.6 %) | gone | lampcool3_wood_held_01 -F-F-F--F-- |
| 11.6 orange_min (0.8) | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 11: 1 | 259 (3.2 %) | gone | window_black_clutter_02 -FF---F-F-F |
| 11.9 its box is on a box of stages 1-10: not added (counting.is_on) | the paint (color step, stage 11, stage 12) | 1 | 1 / 0 | 1 | 0 | stage 11: 1 | 490 (6.7 %) | 18 (26 %) | lampcool6_ottoman_touch_01 -FFFFFFFFFo |
| 4.1 close-up: covered (a box shares over 0.3 of its width and rows) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 5000 (5.6 %) | gone | lampwarm6_wood_close_01 -FFFFFFFFFF |
| 4.2 close-up: stripeless (the close-up row: box to the frame bottom, or top at row 241 or lower) | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 760 (0.8 %) | gone | overheaddim_palewood_close_01 FFFFF-F-F-F |
| 6.2 cap: width | a pass/fail check | 1 | 1 / 0 | 1 | 0 | stages 1-10 on the color mask: 1 | 27 (0.8 %) | gone | window_light_occl_02 FF-FFFFFFFF |
| 3.2.2 side measure, one rule (body_span) | a measured extent moved | 0 | 0 / 0 | 0 | 8 | stage 11: 7, stages 1-10 on the color mask: 1 | 69 (2.7 %) | 6 (17 %) | both_abpgray_touch_01 FFFFFFFFFFF |
| 1 piece right (the blob's min/max; the waist cut) | a measured extent moved | 0 | 0 / 0 | 0 | 3 | stages 1-10 on the color mask: 3 | 6940 (7.1 %) | 64 (42 %) | lampcool3_wood_held_01 -F-F-F--F-- |
| 2.5 a wide stripe cut into two barrels or not (stripe_merge 1.4 W, body_width 1.2 W2) | a switch between two answers | 0 | 0 / 0 | 0 | 2 | stages 1-10 on the color mask: 2 | 120 (2.5 %) | 22 (44 %) | lampmid6_glass_clutter_01 FFFFFFFFFFF |
| 3.1 stripe_piece (a second piece of a found barrel's stripe) | a pass/fail check | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 57 (3.8 %) | 7 (22 %) | lampcool6_bathtile_core_01 FFFFFFFFFFF |
| 3.2.2 side rule: body_span <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 88 (1.8 %) | 7 (14 %) | lampwarm6_glass_clutter_01 FFFFFFFFFFF |
| 3.2.2 side rule: hidden_side <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 138 (3.4 %) | 13 (25 %) | campus_light_clutter_02 FFFFFFFFFFF |
| 3.2.2 side rule: outline <-> centred | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 106 (2.7 %) | 8 (16 %) | lampcool6_bathtile_core_01 FFFFFFFFFFF |
| 3.2.2 side rule: whole_stripe <-> body_span | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 503 (10.3 %) | 10 (18 %) | lampcool6_bathtile_touch_01 FFFFFFFFFFF |
| 3.2.2 side rule: whole_stripe <-> hidden_side | a switch between two answers | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 621 (8.5 %) | 39 (56 %) | lampmid6_ottoman_touch_01 -FoFFoFF-FF |
| 8 half stripe: width | a pass/fail check | 0 | 0 / 0 | 0 | 1 | stages 1-10 on the color mask: 1 | 188 (2.9 %) | 10 (16 %) | lampcool6_wood_clutter_01 F-Fo-Foo-FF |

## By family

| family | flickering barrels | in scope | edge over 10 % |
|---|---|---|---|
| a switch between two answers | 12 | 12 | 48 |
| a measured extent moved | 17 | 17 | 39 |
| a pass/fail check | 18 | 18 | 16 |
| the paint (color step, stage 11, stage 12) | 13 | 13 | 0 |
