# R6 step 1: true stripes against empty-frame windows

Black level used by 'NEW black' (median over the dim sets of each frame's 0.1th percentile, R G B): {'R': 7.0, 'G': 7.199000000000012, 'B': 7.0}

E = the strength stage 11 ranks by, where the window's share passes (0 elsewhere). A true stripe CLEARS when its E is >= 1.15 (the floor) and above the best empty-frame window. 'set' = against that set's own empty frames; 'pooled' = against every empty frame in scope.

## Primary: OLD against NEW

| set | true stripes (searchable) | empty frames | best empty OLD | best empty NEW | clears OLD (set / pooled) | clears NEW (set / pooled) | at floor OLD | at floor NEW |
|---|---|---|---|---|---|---|---|---|
| ottoman mid 3 | 15 (15) | 1 (0 clean) | 0.65 | 0.68 | 0 / 0 | 2 / 0 | 0 | 2 |
| black table | 26 (26) | 1 (1 clean) | 0.00 | 0.00 | 7 / 1 | 7 / 0 | 7 | 7 |
| brightness 3 | 93 (93) | 5 (0 clean) | 1.10 | 1.18 | 64 / 19 | 60 / 11 | 64 | 63 |
| control (other places, not brightness 1) | 340 (340) | 23 (6 clean) | 1.69 | 2.00 | 204 / 204 | 164 / 164 | 278 | 286 |

Pooled best empty-frame window: OLD 1.69, NEW 2.00.

**Stop condition (PREREG): NEW clears 69 of the three sets' true stripes against their own empty frames, OLD 71; gain -2; the plan needs +5 or more. STOP: not better.**

## Every statistic (report only except OLD and NEW): clears against the set's own empty frames / pooled; best empty-frame window

| set | OLD | NEW | NEW k0 | NEW o0 | NEW o2 | NEW o16 | NEW black | NEW own-spread |
|---|---|---|---|---|---|---|---|---|
| ottoman mid 3 (15) | 0 / 0; 0.65 | 2 / 0; 0.68 | 2 / 0; 0.68 | 5 / 0; 0.84 | 5 / 0; 0.79 | 0 / 0; 0.57 | 9 / 0; 0.98 | 2 / 0; 0.68 |
| black table (26) | 7 / 1; 0.00 | 7 / 0; 0.00 | 7 / 0; 0.00 | 10 / 0; 0.00 | 7 / 0; 0.00 | 6 / 0; 0.00 | 10 / 0; 0.00 | 7 / 0; 0.00 |
| brightness 3 (93) | 64 / 19; 1.10 | 60 / 11; 1.18 | 60 / 11; 1.18 | 56 / 9; 1.40 | 60 / 11; 1.31 | 56 / 14; 1.04 | 36 / 11; 1.72 | 60 / 11; 1.18 |
| control (other places, not brightness 1) (340) | 204 / 204; 1.69 | 164 / 164; 2.00 | 164 / 164; 2.00 | 103 / 103; 3.29 | 130 / 130; 2.69 | 189 / 189; 1.61 | 134 / 134; 3.03 | 164 / 164; 2.00 |

Pooled best empty-frame window: OLD 1.69, NEW 2.00, NEW k0 2.00, NEW o0 3.29, NEW o2 2.69, NEW o16 1.61, NEW black 3.03, NEW own-spread 2.00

## Secondary negatives: the best off-barrel window in frames WITH barrels (stripe points outside every labelled box grown by half a width)

| set | OLD: best off-barrel; clears | NEW: best off-barrel; clears | NEW k0: best off-barrel; clears | NEW own-spread: best off-barrel; clears |
|---|---|---|---|---|
| ottoman mid 3 | 0.00; 0 | 0.71; 2 | 0.71; 2 | 0.71; 2 |
| black table | 0.00; 7 | 0.00; 7 | 0.00; 7 | 0.00; 7 |
| brightness 3 | 1.03; 64 | 1.30; 54 | 1.30; 54 | 1.30; 54 |
| control (other places, not brightness 1) | 1.38; 204 | 1.36; 164 | 1.36; 164 | 1.36; 164 |

## Per empty frame: the best window (OLD, NEW, NEW k0)

| frame | clean | OLD | NEW | NEW k0 | NEW own-spread |
|---|---|---|---|---|---|
| 4A8B_both_abpgray_neg_02 | False | 1.14 | 1.17 | 1.17 | 1.17 |
| 4A8B_campus_light_neg_02 | True | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_campus_light_neg_03 | True | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_campus_light_neg_04 | True | 0.81 | 0.78 | 0.78 | 0.78 |
| 4A8B_campus_light_neg_05 | True | 1.13 | 1.13 | 1.13 | 1.13 |
| 4A8B_lampcool3_wood_neg_02 | False | 0.75 | 0.75 | 0.75 | 0.75 |
| 4A8B_lampcool6_bathtile_neg_02 | False | 0.91 | 0.89 | 0.89 | 0.89 |
| 4A8B_lampcool6_glass_neg_02 | False | 1.10 | 1.10 | 1.10 | 1.10 |
| 4A8B_lampcool6_ottoman_neg_02 | False | 0.60 | 0.60 | 0.60 | 0.60 |
| 4A8B_lampcool6_wood_neg_02 | False | 1.00 | 1.09 | 1.09 | 1.09 |
| 4A8B_lampmid3_bathtile_neg_02 | False | 1.10 | 1.08 | 1.08 | 1.08 |
| 4A8B_lampmid3_glass_neg_02 | False | 0.99 | 1.18 | 1.18 | 1.18 |
| 4A8B_lampmid3_ottoman_neg_02 | False | 0.65 | 0.68 | 0.68 | 0.68 |
| 4A8B_lampmid3_wood_neg_02 | False | 0.51 | 0.53 | 0.53 | 0.53 |
| 4A8B_lampmid6_bathtile_neg_02 | False | 0.78 | 0.77 | 0.77 | 0.77 |
| 4A8B_lampmid6_glass_neg_02 | False | 0.96 | 1.24 | 1.24 | 1.24 |
| 4A8B_lampmid6_ottoman_neg_02 | False | 0.70 | 0.71 | 0.71 | 0.71 |
| 4A8B_lampmid6_wood_neg_02 | False | 0.70 | 0.73 | 0.73 | 0.73 |
| 4A8B_lampwarm3_wood_neg_02 | False | 0.71 | 0.70 | 0.70 | 0.70 |
| 4A8B_lampwarm6_bathtile_neg_02 | False | 0.73 | 0.71 | 0.71 | 0.71 |
| 4A8B_lampwarm6_glass_neg_02 | False | 0.94 | 1.39 | 1.39 | 1.39 |
| 4A8B_lampwarm6_ottoman_neg_02 | False | 0.71 | 0.73 | 0.73 | 0.73 |
| 4A8B_lampwarm6_wood_neg_02 | False | 0.77 | 0.75 | 0.75 | 0.75 |
| 4A8B_overheaddim_palewood_neg_02 | False | 1.69 | 1.59 | 1.59 | 1.59 |
| 4A8B_window_abpwhite_occlx_15 | False | 1.06 | 1.00 | 1.00 | 1.00 |
| 4A8B_window_black_neg_01 | True | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_glass_neg_02 | False | 1.22 | 1.11 | 1.11 | 1.11 |
| 4A8B_window_glass_occlx_16 | False | 1.42 | 2.00 | 2.00 | 2.00 |
| 4A8B_window_light_neg_01 | True | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_light_neg_02 | True | 0.00 | 0.00 | 0.00 | 0.00 |

## Per true stripe in the three sets (E under OLD, NEW, NEW k0, NEW o0, NEW black)

| frame | color | box | OLD | NEW | k0 | o0 | black |
|---|---|---|---|---|---|---|---|
| 4A8B_lampmid3_ottoman_close_01 | orange | [218, 232, 470, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_ottoman_clutter_01 | blue | [79, 146, 177, 241] | 0.00 | 1.30 | 1.30 | 1.75 | 2.31 |
| 4A8B_lampmid3_ottoman_clutter_01 | blue | [288, 116, 333, 163] | 0.00 | 0.67 | 0.67 | 0.93 | 1.17 |
| 4A8B_lampmid3_ottoman_clutter_01 | orange | [313, 141, 401, 236] | 0.66 | 0.79 | 0.79 | 1.02 | 1.27 |
| 4A8B_lampmid3_ottoman_clutter_01 | orange | [541, 129, 613, 202] | 0.00 | 0.58 | 0.58 | 0.73 | 0.87 |
| 4A8B_lampmid3_ottoman_core_01 | blue | [77, 133, 155, 208] | 0.00 | 1.26 | 1.26 | 1.72 | 2.27 |
| 4A8B_lampmid3_ottoman_core_01 | orange | [155, 166, 280, 311] | 0.00 | 0.82 | 0.82 | 1.13 | 1.48 |
| 4A8B_lampmid3_ottoman_core_01 | blue | [273, 113, 316, 160] | 0.00 | 1.02 | 1.02 | 1.41 | 1.76 |
| 4A8B_lampmid3_ottoman_core_01 | orange | [413, 126, 479, 190] | 0.00 | 0.00 | 0.00 | 0.67 | 0.85 |
| 4A8B_lampmid3_ottoman_edge_01 | blue | [0, 141, 43, 229] | 0.00 | 0.76 | 0.76 | 1.06 | 1.46 |
| 4A8B_lampmid3_ottoman_edge_01 | orange | [267, 139, 351, 231] | 0.00 | 0.62 | 0.62 | 0.86 | 1.15 |
| 4A8B_lampmid3_ottoman_occl_02 | orange | [225, 125, 286, 192] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_ottoman_touch_01 | blue | [198, 129, 262, 198] | 0.00 | 1.01 | 1.01 | 1.48 | 1.95 |
| 4A8B_lampmid3_ottoman_touch_01 | blue | [262, 129, 325, 198] | 0.00 | 1.00 | 1.00 | 1.46 | 1.93 |
| 4A8B_lampmid3_ottoman_touch_01 | orange | [324, 128, 389, 199] | 0.00 | 0.00 | 0.00 | 0.61 | 0.83 |
| 4A8B_window_black_close_02 | orange | [0, 132, 51, 207] | 1.00 | 0.99 | 0.99 | 1.04 | 1.07 |
| 4A8B_window_black_close_02 | blue | [5, 127, 74, 186] | 0.96 | 0.95 | 0.95 | 1.00 | 1.04 |
| 4A8B_window_black_close_02 | orange | [154, 245, 426, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_black_cluster_01 | blue | [206, 122, 263, 182] | 1.10 | 1.10 | 1.10 | 1.15 | 1.19 |
| 4A8B_window_black_cluster_01 | orange | [256, 119, 305, 173] | 0.62 | 0.62 | 0.62 | 0.65 | 0.67 |
| 4A8B_window_black_cluster_01 | orange | [350, 128, 418, 199] | 1.08 | 1.08 | 1.08 | 1.15 | 1.20 |
| 4A8B_window_black_cluster_01 | blue | [418, 129, 485, 203] | 1.11 | 1.11 | 1.11 | 1.16 | 1.20 |
| 4A8B_window_black_clutter_02 | blue | [0, 135, 73, 212] | 1.54 | 1.52 | 1.52 | 1.61 | 1.66 |
| 4A8B_window_black_clutter_02 | orange | [246, 108, 276, 140] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_black_clutter_02 | blue | [476, 126, 547, 188] | 0.91 | 0.90 | 0.90 | 0.96 | 0.99 |
| 4A8B_window_black_clutter_02 | orange | [530, 144, 640, 247] | 1.44 | 1.42 | 1.42 | 1.52 | 1.60 |
| 4A8B_window_black_far_01 | blue | [194, 115, 239, 160] | 0.97 | 0.95 | 0.95 | 1.00 | 1.03 |
| 4A8B_window_black_far_01 | orange | [279, 112, 323, 157] | 0.86 | 0.85 | 0.85 | 0.90 | 0.93 |
| 4A8B_window_black_far_01 | orange | [366, 114, 412, 158] | 1.26 | 1.25 | 1.25 | 1.32 | 1.37 |
| 4A8B_window_black_far_01 | blue | [508, 116, 565, 166] | 1.37 | 1.37 | 1.37 | 1.45 | 1.51 |
| 4A8B_window_black_held_01 | orange | [0, 132, 48, 208] | 0.97 | 0.95 | 0.95 | 1.00 | 1.03 |
| 4A8B_window_black_held_01 | blue | [3, 127, 73, 189] | 0.92 | 0.91 | 0.91 | 0.96 | 1.00 |
| 4A8B_window_black_held_01 | orange | [90, 327, 521, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_black_occl_02 | blue | [269, 156, 378, 273] | 1.01 | 1.00 | 1.00 | 1.07 | 1.12 |
| 4A8B_window_black_occl_02 | orange | [271, 122, 327, 178] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_black_occl_03 | blue | [270, 157, 376, 275] | 1.03 | 1.01 | 1.01 | 1.09 | 1.14 |
| 4A8B_window_black_occl_03 | orange | [283, 121, 338, 178] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_black_occl_04 | orange | [267, 129, 334, 193] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_window_black_occl_04 | blue | [269, 156, 377, 273] | 1.72 | 1.71 | 1.71 | 1.83 | 1.91 |
| 4A8B_window_black_touch_02 | orange | [237, 135, 307, 213] | 1.19 | 1.19 | 1.19 | 1.26 | 1.31 |
| 4A8B_window_black_touch_02 | orange | [304, 136, 384, 219] | 1.46 | 1.45 | 1.45 | 1.54 | 1.61 |
| 4A8B_lampcool3_wood_close_01 | blue | [109, 239, 358, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampcool3_wood_cluster_01 | blue | [93, 125, 145, 176] | 1.35 | 1.32 | 1.32 | 1.48 | 1.61 |
| 4A8B_lampcool3_wood_cluster_01 | orange | [151, 129, 213, 194] | 1.51 | 1.50 | 1.50 | 1.67 | 1.80 |
| 4A8B_lampcool3_wood_cluster_01 | blue | [218, 125, 271, 182] | 1.35 | 1.34 | 1.34 | 1.57 | 1.77 |
| 4A8B_lampcool3_wood_cluster_01 | orange | [270, 125, 322, 183] | 1.43 | 1.43 | 1.43 | 1.58 | 1.69 |
| 4A8B_lampcool3_wood_clutter_01 | orange | [35, 154, 144, 259] | 1.45 | 1.44 | 1.44 | 1.66 | 1.84 |
| 4A8B_lampcool3_wood_clutter_01 | orange | [236, 118, 280, 166] | 1.17 | 1.14 | 1.14 | 1.29 | 1.39 |
| 4A8B_lampcool3_wood_clutter_01 | blue | [377, 111, 410, 146] | 1.15 | 1.14 | 1.14 | 1.29 | 1.42 |
| 4A8B_lampcool3_wood_clutter_01 | blue | [529, 123, 594, 184] | 1.16 | 1.16 | 1.16 | 1.31 | 1.44 |
| 4A8B_lampcool3_wood_core_01 | orange | [0, 168, 78, 309] | 0.88 | 0.87 | 0.87 | 1.01 | 1.11 |
| 4A8B_lampcool3_wood_core_01 | blue | [180, 130, 239, 195] | 1.47 | 1.45 | 1.45 | 1.68 | 1.87 |
| 4A8B_lampcool3_wood_core_01 | orange | [237, 130, 295, 192] | 1.41 | 1.40 | 1.40 | 1.57 | 1.69 |
| 4A8B_lampcool3_wood_core_01 | blue | [334, 109, 368, 144] | 1.39 | 1.38 | 1.38 | 1.56 | 1.70 |
| 4A8B_lampcool3_wood_held_01 | blue | [97, 335, 514, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampcool3_wood_occl_01 | blue | [212, 121, 256, 166] | 0.82 | 0.80 | 0.80 | 0.93 | 1.05 |
| 4A8B_lampcool3_wood_occl_02 | orange | [175, 117, 218, 162] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampcool3_wood_occl_02 | blue | [182, 148, 267, 244] | 1.58 | 1.57 | 1.57 | 1.84 | 2.09 |
| 4A8B_lampcool3_wood_occl_04 | orange | [181, 128, 238, 186] | 0.65 | 0.65 | 0.65 | 0.73 | 0.79 |
| 4A8B_lampcool3_wood_occl_04 | blue | [186, 150, 272, 243] | 1.62 | 1.61 | 1.61 | 1.89 | 2.15 |
| 4A8B_lampcool3_wood_touch_02 | orange | [170, 129, 232, 196] | 1.40 | 1.37 | 1.37 | 1.54 | 1.67 |
| 4A8B_lampcool3_wood_touch_02 | orange | [230, 129, 289, 194] | 1.53 | 1.52 | 1.52 | 1.69 | 1.83 |
| 4A8B_lampmid3_bathtile_close_01 | orange | [122, 242, 395, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_bathtile_clutter_01 | blue | [73, 133, 152, 209] | 1.78 | 1.77 | 1.77 | 2.02 | 2.22 |
| 4A8B_lampmid3_bathtile_clutter_01 | blue | [292, 111, 330, 152] | 1.61 | 1.59 | 1.59 | 1.82 | 2.02 |
| 4A8B_lampmid3_bathtile_clutter_01 | orange | [410, 108, 442, 141] | 1.54 | 1.52 | 1.52 | 1.72 | 1.89 |
| 4A8B_lampmid3_bathtile_clutter_01 | orange | [495, 128, 565, 191] | 1.66 | 1.65 | 1.65 | 1.86 | 2.04 |
| 4A8B_lampmid3_bathtile_core_01 | orange | [223, 115, 270, 165] | 1.83 | 1.82 | 1.82 | 2.08 | 2.28 |
| 4A8B_lampmid3_bathtile_core_01 | orange | [328, 106, 358, 138] | 1.59 | 1.58 | 1.58 | 1.80 | 1.99 |
| 4A8B_lampmid3_bathtile_core_01 | blue | [374, 140, 457, 226] | 1.74 | 1.73 | 1.73 | 2.01 | 2.26 |
| 4A8B_lampmid3_bathtile_core_01 | blue | [475, 110, 513, 147] | 1.62 | 1.62 | 1.62 | 1.87 | 2.11 |
| 4A8B_lampmid3_bathtile_edge_01 | blue | [0, 127, 31, 196] | 0.98 | 0.97 | 0.97 | 1.10 | 1.21 |
| 4A8B_lampmid3_bathtile_edge_01 | orange | [279, 122, 331, 178] | 1.82 | 1.82 | 1.82 | 2.08 | 2.30 |
| 4A8B_lampmid3_bathtile_occl_02 | orange | [346, 107, 376, 137] | 0.90 | 0.89 | 0.89 | 0.99 | 1.07 |
| 4A8B_lampmid3_bathtile_touch_01 | orange | [285, 121, 337, 177] | 1.76 | 1.76 | 1.76 | 2.02 | 2.22 |
| 4A8B_lampmid3_bathtile_touch_01 | blue | [337, 123, 390, 180] | 1.71 | 1.70 | 1.70 | 1.98 | 2.24 |
| 4A8B_lampmid3_bathtile_touch_01 | blue | [390, 124, 446, 183] | 1.71 | 1.71 | 1.71 | 1.97 | 2.20 |
| 4A8B_lampmid3_glass_close_01 | orange | [164, 249, 438, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_glass_clutter_01 | blue | [160, 141, 243, 233] | 3.29 | 3.26 | 3.26 | 3.76 | 4.23 |
| 4A8B_lampmid3_glass_clutter_01 | blue | [254, 114, 300, 163] | 1.69 | 1.66 | 1.66 | 1.84 | 1.98 |
| 4A8B_lampmid3_glass_clutter_01 | orange | [359, 104, 387, 133] | 2.99 | 2.86 | 2.86 | 3.26 | 3.58 |
| 4A8B_lampmid3_glass_clutter_01 | orange | [520, 118, 579, 169] | 3.15 | 3.13 | 3.13 | 3.82 | 4.50 |
| 4A8B_lampmid3_glass_core_01 | orange | [143, 112, 182, 152] | 2.73 | 2.65 | 2.65 | 2.99 | 3.25 |
| 4A8B_lampmid3_glass_core_01 | blue | [176, 123, 233, 185] | 3.16 | 3.13 | 3.13 | 3.56 | 3.92 |
| 4A8B_lampmid3_glass_core_01 | orange | [298, 132, 369, 210] | 3.21 | 3.18 | 3.18 | 3.74 | 4.27 |
| 4A8B_lampmid3_glass_core_01 | blue | [371, 111, 412, 151] | 3.14 | 3.10 | 3.10 | 3.59 | 4.05 |
| 4A8B_lampmid3_glass_edge_01 | blue | [0, 145, 40, 237] | 1.65 | 1.62 | 1.62 | 1.85 | 2.05 |
| 4A8B_lampmid3_glass_edge_01 | orange | [405, 123, 464, 184] | 3.19 | 3.17 | 3.17 | 3.76 | 4.38 |
| 4A8B_lampmid3_glass_occl_02 | blue | [254, 114, 300, 163] | 1.83 | 1.79 | 1.79 | 2.01 | 2.19 |
| 4A8B_lampmid3_glass_touch_01 | blue | [224, 124, 280, 185] | 3.39 | 3.34 | 3.34 | 3.89 | 4.39 |
| 4A8B_lampmid3_glass_touch_01 | orange | [280, 122, 335, 185] | 3.36 | 3.32 | 3.32 | 3.98 | 4.67 |
| 4A8B_lampmid3_glass_touch_01 | orange | [335, 122, 390, 184] | 3.41 | 3.37 | 3.37 | 4.07 | 4.69 |
| 4A8B_lampmid3_wood_close_01 | blue | [109, 239, 358, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_wood_cluster_01 | blue | [93, 125, 145, 176] | 1.23 | 1.21 | 1.21 | 1.35 | 1.46 |
| 4A8B_lampmid3_wood_cluster_01 | orange | [151, 129, 213, 194] | 1.34 | 1.33 | 1.33 | 1.47 | 1.57 |
| 4A8B_lampmid3_wood_cluster_01 | blue | [218, 125, 271, 182] | 1.18 | 1.18 | 1.18 | 1.34 | 1.47 |
| 4A8B_lampmid3_wood_cluster_01 | orange | [270, 125, 322, 183] | 1.28 | 1.27 | 1.27 | 1.40 | 1.48 |
| 4A8B_lampmid3_wood_clutter_01 | orange | [35, 154, 144, 259] | 1.35 | 1.34 | 1.34 | 1.51 | 1.64 |
| 4A8B_lampmid3_wood_clutter_01 | orange | [236, 118, 280, 166] | 1.15 | 1.12 | 1.12 | 1.24 | 1.34 |
| 4A8B_lampmid3_wood_clutter_01 | blue | [377, 111, 410, 146] | 0.98 | 0.98 | 0.98 | 1.08 | 1.16 |
| 4A8B_lampmid3_wood_clutter_01 | blue | [529, 123, 594, 184] | 1.04 | 1.04 | 1.04 | 1.15 | 1.24 |
| 4A8B_lampmid3_wood_core_01 | orange | [0, 168, 78, 309] | 0.86 | 0.85 | 0.85 | 0.97 | 1.06 |
| 4A8B_lampmid3_wood_core_01 | blue | [180, 130, 239, 195] | 1.33 | 1.32 | 1.32 | 1.48 | 1.61 |
| 4A8B_lampmid3_wood_core_01 | orange | [237, 130, 295, 192] | 1.28 | 1.27 | 1.27 | 1.40 | 1.50 |
| 4A8B_lampmid3_wood_core_01 | blue | [334, 109, 368, 144] | 1.12 | 1.12 | 1.12 | 1.23 | 1.32 |
| 4A8B_lampmid3_wood_held_01 | blue | [97, 335, 514, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_wood_occl_01 | blue | [212, 121, 256, 166] | 0.74 | 0.71 | 0.71 | 0.83 | 0.93 |
| 4A8B_lampmid3_wood_occl_02 | orange | [175, 117, 218, 162] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampmid3_wood_occl_02 | blue | [182, 148, 267, 244] | 1.35 | 1.34 | 1.34 | 1.52 | 1.66 |
| 4A8B_lampmid3_wood_occl_04 | orange | [178, 128, 238, 186] | 0.00 | 0.00 | 0.00 | 0.56 | 0.59 |
| 4A8B_lampmid3_wood_occl_04 | blue | [180, 150, 267, 243] | 1.39 | 1.38 | 1.38 | 1.57 | 1.72 |
| 4A8B_lampmid3_wood_touch_02 | orange | [170, 129, 232, 196] | 1.25 | 1.24 | 1.24 | 1.38 | 1.50 |
| 4A8B_lampmid3_wood_touch_02 | orange | [230, 129, 289, 194] | 1.32 | 1.31 | 1.31 | 1.44 | 1.54 |
| 4A8B_lampwarm3_wood_close_01 | blue | [109, 239, 358, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampwarm3_wood_cluster_01 | blue | [93, 125, 145, 176] | 1.28 | 1.27 | 1.27 | 1.42 | 1.54 |
| 4A8B_lampwarm3_wood_cluster_01 | orange | [151, 129, 213, 194] | 1.36 | 1.35 | 1.35 | 1.52 | 1.65 |
| 4A8B_lampwarm3_wood_cluster_01 | blue | [218, 125, 271, 182] | 1.24 | 1.23 | 1.23 | 1.41 | 1.56 |
| 4A8B_lampwarm3_wood_cluster_01 | orange | [270, 125, 322, 183] | 1.36 | 1.36 | 1.36 | 1.50 | 1.61 |
| 4A8B_lampwarm3_wood_clutter_01 | orange | [35, 154, 144, 259] | 1.37 | 1.36 | 1.36 | 1.54 | 1.68 |
| 4A8B_lampwarm3_wood_clutter_01 | orange | [236, 118, 280, 166] | 1.21 | 1.18 | 1.18 | 1.30 | 1.39 |
| 4A8B_lampwarm3_wood_clutter_01 | blue | [377, 111, 410, 146] | 1.08 | 1.07 | 1.07 | 1.19 | 1.29 |
| 4A8B_lampwarm3_wood_clutter_01 | blue | [529, 123, 594, 184] | 1.02 | 1.02 | 1.02 | 1.13 | 1.21 |
| 4A8B_lampwarm3_wood_core_01 | orange | [0, 168, 78, 309] | 0.96 | 0.95 | 0.95 | 1.10 | 1.20 |
| 4A8B_lampwarm3_wood_core_01 | blue | [180, 130, 239, 195] | 1.48 | 1.47 | 1.47 | 1.68 | 1.86 |
| 4A8B_lampwarm3_wood_core_01 | orange | [237, 130, 295, 192] | 1.41 | 1.40 | 1.40 | 1.55 | 1.67 |
| 4A8B_lampwarm3_wood_core_01 | blue | [334, 109, 368, 144] | 1.32 | 1.32 | 1.32 | 1.48 | 1.61 |
| 4A8B_lampwarm3_wood_held_01 | blue | [97, 335, 514, 480] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampwarm3_wood_occl_01 | blue | [212, 121, 256, 166] | 0.72 | 0.69 | 0.69 | 0.82 | 0.93 |
| 4A8B_lampwarm3_wood_occl_02 | orange | [175, 117, 218, 162] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4A8B_lampwarm3_wood_occl_02 | blue | [182, 148, 267, 244] | 1.47 | 1.46 | 1.46 | 1.68 | 1.86 |
| 4A8B_lampwarm3_wood_occl_04 | orange | [178, 128, 238, 186] | 0.61 | 0.58 | 0.58 | 0.64 | 0.68 |
| 4A8B_lampwarm3_wood_occl_04 | blue | [180, 150, 267, 243] | 1.48 | 1.47 | 1.47 | 1.69 | 1.88 |
| 4A8B_lampwarm3_wood_touch_02 | orange | [170, 129, 232, 196] | 1.32 | 1.31 | 1.31 | 1.47 | 1.60 |
| 4A8B_lampwarm3_wood_touch_02 | orange | [230, 129, 289, 194] | 1.40 | 1.39 | 1.39 | 1.55 | 1.67 |

## The black level, per set (median over frames)

| set | 0.1th pct R G B | darkest 1 % mean R G B | share of pixels with V < 25 |
|---|---|---|---|
| ottoman mid 3 | 1.0 1.0 1.0 | 2.3 2.3 2.3 | 0.87 |
| black table | 1.5 1.5 1.5 | 4.4 4.4 4.4 | 0.18 |
| brightness 3 | 15.0 15.0 13.0 | 25.5 25.4 24.1 | 0.00 |
| control (other places, not brightness 1) | 1.0 2.0 2.0 | 12.1 10.2 10.5 | 0.01 |
