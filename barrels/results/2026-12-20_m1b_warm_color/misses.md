# M1b step 1a: what the base versions miss, by set (stored clean boxes; brightness 1 out)

231 train frames in scope. `found` = each barrel once (`counting.tally`); per frame = barrels with a box that counts.

| version | found, in scope (of placements) | per frame | boxes off a barrel |
|---|---|---|---|
| Current | 172.47 of 219 | 362 of 474 | 3.35 |
| No-correction | 192.50 of 219 | 410 of 474 | 3.80 |
| With-correction | 198.50 of 219 | 425 of 474 | 2.83 |

## Barrels with no box that counts, per frame, by set

| set | frames | barrels | Current | No-correction | With-correction |
|---|---|---|---|---|---|
| lampcool3_wood | 10 | 21 | 6 | 2 | 1 |
| lampcool6_bathtile | 7 | 15 | 0 | 0 | 0 |
| lampcool6_glass | 7 | 15 | 0 | 0 | 0 |
| lampcool6_ottoman | 7 | 15 | 3 | 0 | 0 |
| lampcool6_wood | 10 | 21 | 7 | 3 | 1 |
| lampmid3_bathtile | 7 | 15 | 2 | 1 | 1 |
| lampmid3_glass | 7 | 15 | 0 | 0 | 0 |
| lampmid3_ottoman | 7 | 15 | 13 | 13 | 12 |
| lampmid3_wood | 10 | 21 | 8 | 4 | 3 |
| lampmid6_bathtile | 7 | 15 | 2 | 1 | 0 |
| lampmid6_glass | 7 | 15 | 0 | 0 | 0 |
| lampmid6_ottoman | 7 | 15 | 4 | 1 | 0 |
| lampmid6_wood | 10 | 21 | 3 | 3 | 1 |
| both_abpgray | 8 | 16 | 0 | 0 | 0 |
| campus_light | 21 | 35 | 0 | 0 | 0 |
| overheaddim_palewood | 7 | 15 | 2 | 2 | 2 |
| window_abpwhite | 17 | 32 | 4 | 4 | 4 |
| window_black | 10 | 26 | 19 | 7 | 2 |
| window_glass | 8 | 15 | 0 | 0 | 0 |
| window_light | 16 | 29 | 1 | 1 | 1 |
| lampwarm3_wood | 10 | 21 | 8 | 4 | 4 |
| lampwarm6_bathtile | 7 | 15 | 2 | 1 | 1 |
| lampwarm6_glass | 7 | 15 | 0 | 0 | 0 |
| lampwarm6_ottoman | 7 | 15 | 6 | 2 | 2 |
| lampwarm6_wood | 10 | 21 | 5 | 5 | 4 |

## Every barrel No-correction or With-correction misses (state per version: F found, O a box that is off, M missed)

| set | frame | barrel | color | flags | box | Current | No-correction | With-correction |
|---|---|---|---|---|---|---|---|---|
| both_abpgray | 4A8B_both_abpgray_edge_01 | 1 | blue | truncated | [588, 150, 640, 260] | F | O | O |
| lampcool3_wood | 4A8B_lampcool3_wood_core_01 | 3 | blue |  | [334, 109, 368, 144] | F | F | O |
| lampcool3_wood | 4A8B_lampcool3_wood_held_01 | 0 | blue | held no_stripe truncated | [97, 335, 514, 480] | M | M | F |
| lampcool3_wood | 4A8B_lampcool3_wood_occl_01 | 0 | blue | bottom_estimated occluded | [212, 121, 256, 166] | M | M | F |
| lampcool3_wood | 4A8B_lampcool3_wood_occl_04 | 0 | orange | bottom_estimated no_stripe occluded | [181, 128, 238, 186] | F | F | M |
| lampcool6_wood | 4A8B_lampcool6_wood_clutter_01 | 1 | orange | occluded | [236, 118, 280, 166] | M | M | F |
| lampcool6_wood | 4A8B_lampcool6_wood_core_01 | 0 | orange | truncated | [0, 168, 78, 309] | O | O | O |
| lampcool6_wood | 4A8B_lampcool6_wood_held_01 | 0 | blue | held no_stripe truncated | [97, 335, 514, 480] | M | M | F |
| lampcool6_wood | 4A8B_lampcool6_wood_occl_01 | 0 | blue | bottom_estimated occluded | [212, 121, 256, 166] | M | M | F |
| lampcool6_wood | 4A8B_lampcool6_wood_occl_04 | 0 | orange | bottom_estimated no_stripe occluded | [182, 130, 241, 186] | O | O | M |
| lampmid3_bathtile | 4A8B_lampmid3_bathtile_clutter_01 | 0 | blue |  | [73, 133, 152, 209] | F | F | O |
| lampmid3_bathtile | 4A8B_lampmid3_bathtile_occl_02 | 0 | orange | occluded | [346, 107, 376, 137] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_clutter_01 | 0 | blue |  | [79, 146, 177, 241] | O | O | F |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_clutter_01 | 1 | blue | occluded | [288, 116, 333, 163] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_clutter_01 | 2 | orange |  | [313, 141, 401, 236] | M | M | O |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_clutter_01 | 3 | orange | bottom_estimated occluded | [541, 129, 613, 202] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_core_01 | 0 | blue |  | [77, 133, 155, 208] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_core_01 | 1 | orange |  | [155, 166, 280, 311] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_core_01 | 2 | blue |  | [273, 113, 316, 160] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_core_01 | 3 | orange |  | [413, 126, 479, 190] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_edge_01 | 0 | blue | truncated | [0, 141, 43, 229] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_edge_01 | 1 | orange |  | [267, 139, 351, 231] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_occl_02 | 0 | orange | occluded | [225, 125, 286, 192] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_touch_01 | 0 | blue |  | [198, 129, 262, 198] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_touch_01 | 1 | blue |  | [262, 129, 325, 198] | M | M | M |
| lampmid3_ottoman | 4A8B_lampmid3_ottoman_touch_01 | 2 | orange |  | [324, 128, 389, 199] | M | M | M |
| lampmid3_wood | 4A8B_lampmid3_wood_clutter_01 | 1 | orange | occluded | [236, 118, 280, 166] | M | M | F |
| lampmid3_wood | 4A8B_lampmid3_wood_held_01 | 0 | blue | held no_stripe truncated | [97, 335, 514, 480] | M | M | F |
| lampmid3_wood | 4A8B_lampmid3_wood_occl_01 | 0 | blue | bottom_estimated occluded | [212, 121, 256, 166] | M | M | M |
| lampmid3_wood | 4A8B_lampmid3_wood_occl_02 | 0 | orange | bottom_estimated occluded | [175, 117, 218, 162] | F | F | M |
| lampmid3_wood | 4A8B_lampmid3_wood_occl_04 | 0 | orange | bottom_estimated no_stripe occluded | [178, 128, 238, 186] | M | M | M |
| lampmid6_bathtile | 4A8B_lampmid6_bathtile_occl_02 | 0 | orange | occluded | [346, 107, 376, 137] | M | M | F |
| lampmid6_ottoman | 4A8B_lampmid6_ottoman_clutter_01 | 1 | blue | occluded | [288, 116, 333, 163] | M | M | F |
| lampmid6_wood | 4A8B_lampmid6_wood_core_01 | 0 | orange | truncated | [0, 168, 78, 309] | M | M | M |
| lampmid6_wood | 4A8B_lampmid6_wood_held_01 | 0 | blue | held no_stripe truncated | [97, 335, 514, 480] | M | M | F |
| lampmid6_wood | 4A8B_lampmid6_wood_occl_01 | 0 | blue | bottom_estimated occluded | [212, 121, 256, 166] | M | M | F |
| lampmid6_wood | 4A8B_lampmid6_wood_occl_04 | 0 | orange | bottom_estimated no_stripe occluded | [178, 128, 238, 186] | O | O | O |
| lampwarm3_wood | 4A8B_lampwarm3_wood_cluster_01 | 1 | orange |  | [151, 129, 213, 194] | M | M | M |
| lampwarm3_wood | 4A8B_lampwarm3_wood_core_01 | 0 | orange | truncated | [0, 168, 78, 309] | M | O | O |
| lampwarm3_wood | 4A8B_lampwarm3_wood_held_01 | 0 | blue | held no_stripe truncated | [97, 335, 514, 480] | M | M | F |
| lampwarm3_wood | 4A8B_lampwarm3_wood_occl_01 | 0 | blue | bottom_estimated occluded | [212, 121, 256, 166] | M | M | M |
| lampwarm3_wood | 4A8B_lampwarm3_wood_occl_02 | 0 | orange | bottom_estimated occluded | [175, 117, 218, 162] | M | M | M |
| lampwarm3_wood | 4A8B_lampwarm3_wood_occl_04 | 0 | orange | bottom_estimated no_stripe occluded | [178, 128, 238, 186] | M | O | M |
| lampwarm6_bathtile | 4A8B_lampwarm6_bathtile_occl_02 | 0 | orange | occluded | [346, 107, 376, 137] | M | M | M |
| lampwarm6_ottoman | 4A8B_lampwarm6_ottoman_clutter_01 | 1 | blue | occluded | [288, 116, 333, 163] | M | M | M |
| lampwarm6_ottoman | 4A8B_lampwarm6_ottoman_touch_01 | 0 | blue |  | [198, 129, 262, 198] | M | M | M |
| lampwarm6_wood | 4A8B_lampwarm6_wood_close_01 | 0 | blue | truncated | [109, 239, 358, 480] | M | M | F |
| lampwarm6_wood | 4A8B_lampwarm6_wood_cluster_01 | 3 | orange |  | [270, 125, 322, 183] | O | F | M |
| lampwarm6_wood | 4A8B_lampwarm6_wood_clutter_01 | 1 | orange | occluded | [236, 118, 280, 166] | M | M | F |
| lampwarm6_wood | 4A8B_lampwarm6_wood_core_01 | 0 | orange | truncated | [0, 168, 78, 309] | M | M | M |
| lampwarm6_wood | 4A8B_lampwarm6_wood_held_01 | 0 | blue | held no_stripe truncated | [97, 335, 514, 480] | M | M | F |
| lampwarm6_wood | 4A8B_lampwarm6_wood_occl_01 | 0 | blue | bottom_estimated occluded | [212, 121, 256, 166] | M | M | M |
| lampwarm6_wood | 4A8B_lampwarm6_wood_occl_04 | 0 | orange | bottom_estimated no_stripe occluded | [178, 128, 238, 186] | O | O | M |
| overheaddim_palewood | 4A8B_overheaddim_palewood_edge_01 | 0 | blue | truncated | [0, 131, 35, 199] | M | M | M |
| overheaddim_palewood | 4A8B_overheaddim_palewood_occl_02 | 0 | orange | occluded | [344, 115, 388, 162] | M | M | M |
| window_abpwhite | 4A8B_window_abpwhite_occlx_02 | 0 | orange | occluded | [92, 119, 143, 170] | M | M | M |
| window_abpwhite | 4A8B_window_abpwhite_occlx_03 | 0 | orange | occluded | [99, 120, 152, 172] | M | M | M |
| window_abpwhite | 4A8B_window_abpwhite_occlx_06 | 0 | orange | bottom_estimated occluded | [133, 115, 181, 160] | O | O | O |
| window_abpwhite | 4A8B_window_abpwhite_occlx_10 | 0 | orange | bottom_estimated occluded | [99, 118, 148, 168] | M | M | M |
| window_abpwhite | 4A8B_window_abpwhite_occlx_19 | 1 | orange | bottom_estimated occluded | [232, 121, 288, 181] | M | M | M |
| window_black | 4A8B_window_black_cluster_01 | 0 | blue |  | [206, 122, 263, 182] | M | M | F |
| window_black | 4A8B_window_black_cluster_01 | 1 | orange | occluded | [256, 119, 305, 173] | M | M | F |
| window_black | 4A8B_window_black_clutter_02 | 1 | orange |  | [246, 108, 276, 140] | M | M | M |
| window_black | 4A8B_window_black_clutter_02 | 3 | orange | truncated | [530, 144, 640, 247] | O | O | F |
| window_black | 4A8B_window_black_held_01 | 0 | orange | truncated | [0, 132, 48, 208] | M | F | M |
| window_black | 4A8B_window_black_occl_02 | 0 | blue |  | [269, 156, 378, 273] | M | M | F |
| window_black | 4A8B_window_black_occl_02 | 1 | orange | bottom_estimated occluded | [271, 122, 327, 178] | M | M | O |
| window_black | 4A8B_window_black_occl_03 | 0 | blue |  | [270, 157, 376, 275] | M | M | O |
| window_black | 4A8B_window_black_occl_03 | 1 | orange | bottom_estimated occluded | [283, 121, 338, 178] | M | M | F |
| window_light | 4A8B_window_light_cluster_01 | 2 | orange | bottom_estimated occluded | [361, 117, 400, 163] | M | M | M |
