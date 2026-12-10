# Blinking stray boxes, C1s_bx against C1s, noise cal (gated train frames, 11 runs each)

C1s_bx: 37; C1s: 54.

## C1s_bx: by scene kind and source

| scene | source | count | also a stray of the other version there |
|---|---|---:|---:|
| bright | contrast | 1 | 1 |
| bright | det2 | 3 | 3 |
| bright | det2+stage12 | 1 | 1 |
| bright | det3 | 2 | 2 |
| bright | stage12 | 2 | 2 |
| dim | body | 2 | 2 |
| dim | body+contrast | 1 | 1 |
| dim | contrast | 8 | 8 |
| dim | det1 | 5 | 5 |
| dim | det2 | 1 | 1 |
| dim | det2+stage12 | 1 | 1 |
| dim | stage12 | 10 | 10 |

| place | bright | dim |
|---|---:|---:|
| abp_gray | 0 | 4 |
| home_bathtile | 0 | 16 |
| home_glass | 9 | 0 |
| home_ottoman | 0 | 1 |
| home_wooddesk | 0 | 3 |
| uc_palewood | 0 | 4 |

| runs pattern | count |
|---|---:|
| scattered | 25 |
| from run 10 on | 3 |
| from run 8 on | 2 |
| from run 3 on | 1 |
| from run 9 on | 1 |
| runs 0-1 only | 1 |
| from run 2 on | 1 |
| runs 0-0 only | 1 |
| runs 0-7 only | 1 |
| from run 1 on | 1 |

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
| dim | stage12 | 24 | 11 |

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

## Every blinking stray of C1s_bx

| frame | scene | color | box (first) | w x h | runs | source per run | stray of C1s here |
|---|---|---|---|---|---|---|---|
| 4A8B_lampcool6_glass_neg_02 | bright | 1 | [562, 117, 610, 166] | 48 x 49 | [4, 5, 6, 10] | det2,det2,det2,det2 | yes |
| 4A8B_lampmid3_glass_clutter_01 | bright | 2 | [541, 102, 569, 133] | 28 x 31 | [9] | det3 | yes |
| 4A8B_lampmid3_glass_neg_02 | bright | 1 | [556, 117, 605, 170] | 49 x 53 | [1, 2, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_glass_neg_02 | bright | 1 | [561, 118, 612, 170] | 51 x 52 | [2, 3, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_glass_occl_02 | bright | 1 | [560, 120, 610, 172] | 50 x 52 | [0, 1, 2, 3, 4, 5, 6, 7, 9, 10] | stage12,det2,det2,det2,det2,det2,det2,stage12,det2,det2 | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [352, 91, 369, 112] | 17 x 21 | [1, 2] | det3,det3 | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [338, 103, 376, 138] | 38 x 35 | [8, 9, 10] | contrast,contrast,contrast | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [385, 106, 428, 145] | 43 x 39 | [10] | stage12 | yes |
| 4A8B_window_glass_occlx_16 | bright | 2 | [450, 107, 492, 146] | 42 x 39 | [10] | stage12 | yes |
| 4A8B_both_abpgray_clutter_01 | dim | 2 | [442, 102, 479, 139] | 37 x 37 | [8] | contrast | yes |
| 4A8B_both_abpgray_clutter_01 | dim | 1 | [444, 113, 482, 154] | 38 x 41 | [8] | contrast | yes |
| 4A8B_both_abpgray_neg_02 | dim | 1 | [440, 113, 478, 156] | 38 x 43 | [5, 8, 10] | contrast,body,contrast | yes |
| 4A8B_both_abpgray_neg_02 | dim | 2 | [441, 102, 478, 139] | 37 x 37 | [5, 10] | contrast,contrast | yes |
| 4A8B_lampcool6_bathtile_clutter_01 | dim | 1 | [529, 100, 563, 134] | 34 x 34 | [10] | body | yes |
| 4A8B_lampmid3_bathtile_clutter_01 | dim | 1 | [513, 100, 548, 133] | 35 x 33 | [1, 6] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_clutter_01 | dim | 1 | [532, 101, 569, 136] | 37 x 35 | [6] | body | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [105, 98, 128, 128] | 23 x 30 | [3, 10] | stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [136, 99, 163, 129] | 27 x 30 | [3, 4, 5, 6, 7, 8, 9, 10] | stage12,stage12,stage12,stage12,stage12,stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [176, 99, 207, 128] | 31 x 29 | [8, 9, 10] | stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [347, 99, 374, 128] | 27 x 29 | [9, 10] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [245, 99, 267, 127] | 22 x 28 | [0, 4, 5] | stage12,stage12,stage12 | yes |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [204, 99, 231, 127] | 27 x 28 | [3, 10] | stage12,det2 | yes |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [331, 99, 355, 128] | 24 x 29 | [5] | stage12 | yes |
| 4A8B_lampmid3_bathtile_neg_02 | dim | 1 | [509, 100, 543, 133] | 34 x 33 | [4, 5] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_touch_01 | dim | 2 | [92, 98, 116, 123] | 24 x 25 | [3, 4] | stage12,stage12 | yes |
| 4A8B_lampmid6_bathtile_core_01 | dim | 1 | [336, 92, 352, 110] | 16 x 18 | [1, 2] | contrast,contrast | yes |
| 4A8B_lampmid6_bathtile_touch_01 | dim | 1 | [220, 104, 248, 132] | 28 x 28 | [0, 1] | stage12,stage12 | yes |
| 4A8B_lampmid6_bathtile_touch_01 | dim | 1 | [373, 112, 416, 160] | 43 x 48 | [4, 5, 6, 8, 9, 10] | det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_wood_cluster_01 | dim | 1 | [190, 112, 233, 159] | 43 x 47 | [0] | contrast | yes |
| 4A8B_lampwarm6_bathtile_edge_01 | dim | 2 | [565, 98, 588, 121] | 23 x 23 | [3] | stage12 | yes |
| 4A8B_lampwarm6_ottoman_core_01 | dim | 1 | [166, 248, 282, 480] | 116 x 232 | [0, 1, 2, 3, 4, 5, 6, 7] | det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_lampwarm6_wood_cluster_01 | dim | 2 | [338, 94, 358, 117] | 20 x 23 | [7] | stage12 | yes |
| 4A8B_lampwarm6_wood_occl_02 | dim | 1 | [361, 94, 379, 117] | 18 x 23 | [9] | stage12 | yes |
| 4A8B_overheaddim_palewood_clutter_01 | dim | 1 | [248, 325, 573, 480] | 325 x 155 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | det1,det1,det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_core_01 | dim | 1 | [235, 273, 564, 480] | 329 x 207 | [0, 1, 2, 3, 4, 5, 6, 9, 10] | det1,det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_neg_02 | dim | 1 | [267, 328, 533, 480] | 266 x 152 | [3, 4, 5, 6, 8, 9, 10] | det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_occl_02 | dim | 1 | [292, 324, 526, 480] | 234 x 156 | [3, 4, 5, 6, 7, 8, 9] | det1,det1,det1,det1,det1,det1,det1 | yes |
