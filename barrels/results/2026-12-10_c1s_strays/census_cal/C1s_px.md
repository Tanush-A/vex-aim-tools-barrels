# Blinking stray boxes, C1s_px against C1s, noise cal (gated train frames, 11 runs each)

C1s_px: 44; C1s: 54.

## C1s_px: by scene kind and source

| scene | source | count | also a stray of the other version there |
|---|---|---:|---:|
| bright | contrast | 1 | 1 |
| bright | det2 | 3 | 3 |
| bright | det2+stage12 | 1 | 1 |
| bright | det3 | 2 | 2 |
| bright | stage12 | 3 | 2 |
| dim | body | 2 | 2 |
| dim | body+contrast | 1 | 1 |
| dim | contrast | 8 | 8 |
| dim | det1 | 5 | 5 |
| dim | det2 | 1 | 1 |
| dim | det2+stage12 | 1 | 1 |
| dim | stage12 | 16 | 15 |

| place | bright | dim |
|---|---:|---:|
| abp_gray | 0 | 4 |
| home_bathtile | 0 | 19 |
| home_glass | 10 | 0 |
| home_ottoman | 0 | 1 |
| home_wooddesk | 0 | 6 |
| uc_palewood | 0 | 4 |

| runs pattern | count |
|---|---:|
| scattered | 30 |
| from run 10 on | 4 |
| from run 9 on | 2 |
| runs 0-0 only | 2 |
| from run 3 on | 1 |
| runs 0-1 only | 1 |
| from run 2 on | 1 |
| runs 0-7 only | 1 |
| from run 1 on | 1 |
| from run 8 on | 1 |

## C1s: by scene kind and source

| scene | source | count | also a stray of the other version there |
|---|---|---:|---:|
| bright | contrast | 1 | 1 |
| bright | det2 | 3 | 3 |
| bright | det2+stage12 | 1 | 1 |
| bright | det3 | 2 | 2 |
| bright | stage12 | 5 | 2 |
| dim | body | 2 | 2 |
| dim | body+contrast | 1 | 1 |
| dim | contrast | 8 | 8 |
| dim | det1 | 5 | 5 |
| dim | det2 | 1 | 1 |
| dim | det2+stage12 | 1 | 1 |
| dim | stage12 | 24 | 16 |

| place | bright | dim |
|---|---:|---:|
| abp_gray | 0 | 4 |
| home_bathtile | 0 | 27 |
| home_glass | 12 | 0 |
| home_ottoman | 0 | 1 |
| home_wooddesk | 0 | 6 |
| uc_palewood | 0 | 4 |

| runs pattern | count |
|---|---:|
| scattered | 37 |
| from run 10 on | 5 |
| from run 8 on | 3 |
| from run 1 on | 2 |
| from run 9 on | 2 |
| from run 6 on | 1 |
| runs 0-1 only | 1 |
| from run 2 on | 1 |
| runs 0-0 only | 1 |
| runs 0-7 only | 1 |

## Every blinking stray of C1s_px

| frame | scene | color | box (first) | w x h | runs | source per run | stray of C1s here |
|---|---|---|---|---|---|---|---|
| 4A8B_lampcool6_glass_neg_02 | bright | 1 | [562, 117, 610, 166] | 48 x 49 | [4, 5, 6, 10] | det2,det2,det2,det2 | yes |
| 4A8B_lampmid3_glass_clutter_01 | bright | 2 | [541, 102, 569, 133] | 28 x 31 | [9] | det3 | yes |
| 4A8B_lampmid3_glass_neg_02 | bright | 1 | [556, 117, 605, 170] | 49 x 53 | [1, 2, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid3_glass_neg_02 | bright | 1 | [573, 99, 604, 133] | 31 x 34 | [9, 10] | stage12,stage12 | no |
| 4A8B_lampmid6_glass_neg_02 | bright | 1 | [561, 118, 612, 170] | 51 x 52 | [2, 3, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_glass_occl_02 | bright | 1 | [560, 120, 610, 172] | 50 x 52 | [0, 1, 2, 3, 4, 5, 6, 9, 10] | stage12,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [352, 91, 369, 112] | 17 x 21 | [1, 2] | det3,det3 | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [338, 103, 376, 138] | 38 x 35 | [8, 9, 10] | contrast,contrast,contrast | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [387, 106, 430, 145] | 43 x 39 | [10] | stage12 | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [450, 107, 492, 146] | 42 x 39 | [10] | stage12 | yes |
| 4A8B_both_abpgray_clutter_01 | dim | 2 | [442, 102, 479, 139] | 37 x 37 | [8] | contrast | yes |
| 4A8B_both_abpgray_clutter_01 | dim | 1 | [444, 113, 482, 154] | 38 x 41 | [8] | contrast | yes |
| 4A8B_both_abpgray_neg_02 | dim | 1 | [440, 113, 478, 156] | 38 x 43 | [5, 8, 10] | contrast,body,contrast | yes |
| 4A8B_both_abpgray_neg_02 | dim | 2 | [441, 102, 478, 139] | 37 x 37 | [5, 10] | contrast,contrast | yes |
| 4A8B_lampcool6_bathtile_clutter_01 | dim | 1 | [529, 100, 563, 134] | 34 x 34 | [10] | body | yes |
| 4A8B_lampmid3_bathtile_clutter_01 | dim | 1 | [513, 100, 548, 133] | 35 x 33 | [1, 6] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_clutter_01 | dim | 1 | [532, 101, 569, 136] | 37 x 35 | [6] | body | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [103, 98, 126, 128] | 23 x 30 | [1, 2, 3] | stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [136, 99, 162, 128] | 26 x 29 | [3, 4, 5, 6, 7, 8, 9, 10] | stage12,stage12,stage12,stage12,stage12,stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [168, 99, 192, 129] | 24 x 30 | [5] | stage12 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [347, 99, 374, 128] | 27 x 29 | [9, 10] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [245, 99, 267, 127] | 22 x 28 | [0] | stage12 | yes |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [190, 99, 220, 128] | 30 x 29 | [1, 2, 3, 5, 6, 7, 8, 9, 10] | stage12,stage12,stage12,stage12,stage12,stage12,stage12,stage12,det2 | yes |
| 4A8B_lampmid3_bathtile_neg_02 | dim | 1 | [509, 100, 543, 133] | 34 x 33 | [4, 5] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_touch_01 | dim | 2 | [84, 96, 107, 116] | 23 x 20 | [1, 2, 3, 4] | stage12,stage12,stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_touch_01 | dim | 1 | [181, 99, 212, 128] | 31 x 29 | [4, 5, 6, 9, 10] | stage12,stage12,stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_touch_01 | dim | 1 | [260, 99, 291, 127] | 31 x 28 | [8, 9] | stage12,stage12 | yes |
| 4A8B_lampmid6_bathtile_core_01 | dim | 1 | [336, 92, 352, 110] | 16 x 18 | [1, 2] | contrast,contrast | yes |
| 4A8B_lampmid6_bathtile_touch_01 | dim | 1 | [220, 104, 248, 132] | 28 x 28 | [0, 1] | stage12,stage12 | yes |
| 4A8B_lampmid6_bathtile_touch_01 | dim | 1 | [373, 112, 416, 160] | 43 x 48 | [4, 5, 6, 8, 9, 10] | det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_wood_cluster_01 | dim | 1 | [190, 112, 233, 159] | 43 x 47 | [0] | contrast | yes |
| 4A8B_lampwarm6_bathtile_edge_01 | dim | 2 | [567, 96, 589, 120] | 22 x 24 | [1, 2, 3, 8] | stage12,stage12,stage12,stage12 | yes |
| 4A8B_lampwarm6_bathtile_edge_01 | dim | 1 | [564, 93, 585, 114] | 21 x 21 | [5] | stage12 | no |
| 4A8B_lampwarm6_bathtile_touch_01 | dim | 1 | [619, 96, 640, 121] | 21 x 25 | [6, 7, 8] | stage12,stage12,stage12 | yes |
| 4A8B_lampwarm6_ottoman_core_01 | dim | 1 | [166, 248, 282, 480] | 116 x 232 | [0, 1, 2, 3, 4, 5, 6, 7] | det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_lampwarm6_wood_cluster_01 | dim | 2 | [339, 94, 359, 117] | 20 x 23 | [3, 4, 5, 6, 7, 8] | stage12,stage12,stage12,stage12,stage12,stage12 | yes |
| 4A8B_lampwarm6_wood_cluster_01 | dim | 1 | [345, 98, 368, 126] | 23 x 28 | [4] | stage12 | yes |
| 4A8B_lampwarm6_wood_core_01 | dim | 2 | [335, 93, 354, 115] | 19 x 22 | [10] | stage12 | yes |
| 4A8B_lampwarm6_wood_occl_02 | dim | 1 | [316, 96, 344, 125] | 28 x 29 | [1, 2, 3] | stage12,stage12,stage12 | yes |
| 4A8B_lampwarm6_wood_occl_02 | dim | 1 | [360, 95, 379, 118] | 19 x 23 | [8, 9] | stage12,stage12 | yes |
| 4A8B_overheaddim_palewood_clutter_01 | dim | 1 | [248, 325, 573, 480] | 325 x 155 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | det1,det1,det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_core_01 | dim | 1 | [235, 273, 564, 480] | 329 x 207 | [0, 1, 2, 3, 4, 5, 6, 9, 10] | det1,det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_neg_02 | dim | 1 | [267, 328, 533, 480] | 266 x 152 | [3, 4, 5, 6, 8, 9, 10] | det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_occl_02 | dim | 1 | [292, 324, 526, 480] | 234 x 156 | [3, 4, 5, 6, 7, 8, 9] | det1,det1,det1,det1,det1,det1,det1 | yes |
