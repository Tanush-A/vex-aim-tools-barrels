# Blinking stray boxes, C1s against today, noise old (gated train frames, 11 runs each)

C1s: 26; today: 22.

## C1s: by scene kind and source

| scene | source | count | also a stray of the other version there |
|---|---|---:|---:|
| bright | contrast | 1 | 0 |
| bright | det2 | 3 | 3 |
| bright | det3 | 1 | 1 |
| bright | stage12 | 1 | 0 |
| dim | contrast | 4 | 3 |
| dim | det1 | 3 | 2 |
| dim | det2 | 1 | 1 |
| dim | stage12 | 12 | 0 |

| place | bright | dim |
|---|---:|---:|
| home_bathtile | 0 | 14 |
| home_glass | 6 | 0 |
| home_wooddesk | 0 | 3 |
| uc_palewood | 0 | 3 |

| runs pattern | count |
|---|---:|
| scattered | 15 |
| from run 1 on | 4 |
| from run 2 on | 1 |
| from run 4 on | 1 |
| runs 0-0 only | 1 |
| from run 3 on | 1 |
| runs 0-2 only | 1 |
| from run 5 on | 1 |
| from run 9 on | 1 |

## today: by scene kind and source

| scene | source | count | also a stray of the other version there |
|---|---|---:|---:|
| bright | det2 | 7 | 5 |
| bright | det2+det3 | 1 | 1 |
| bright | det3 | 2 | 0 |
| dim | contrast | 8 | 3 |
| dim | det1 | 3 | 1 |
| dim | det2 | 1 | 1 |

| place | bright | dim |
|---|---:|---:|
| home_bathtile | 0 | 8 |
| home_glass | 9 | 0 |
| home_white | 1 | 0 |
| home_wooddesk | 0 | 2 |
| uc_palewood | 0 | 2 |

| runs pattern | count |
|---|---:|
| scattered | 21 |
| from run 1 on | 1 |

## Every blinking stray of C1s

| frame | scene | color | box (first) | w x h | runs | source per run | stray of today here |
|---|---|---|---|---|---|---|---|
| 4A8B_lampcool6_glass_neg_02 | bright | 1 | [559, 116, 608, 166] | 49 x 50 | [2, 3, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampcool6_glass_occl_02 | bright | 2 | [557, 106, 600, 145] | 43 x 39 | [9] | contrast | no |
| 4A8B_lampmid3_glass_neg_02 | bright | 1 | [556, 120, 606, 172] | 50 x 52 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_glass_neg_02 | bright | 1 | [563, 117, 612, 169] | 49 x 52 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_glass_neg_02 | bright | 1 | [596, 104, 624, 135] | 28 x 31 | [1] | stage12 | no |
| 4A8B_window_glass_clutter_01 | bright | 1 | [548, 128, 612, 165] | 64 x 37 | [1] | det3 | yes |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [177, 99, 202, 128] | 25 x 29 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | stage12,stage12,stage12,stage12,stage12,stage12,stage12,stage12,stage12,stage12 | no |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [302, 98, 326, 127] | 24 x 29 | [3, 4, 5, 6, 8, 10] | stage12,stage12,stage12,stage12,stage12,stage12 | no |
| 4A8B_lampmid3_bathtile_core_01 | dim | 1 | [137, 99, 164, 128] | 27 x 29 | [5, 6, 7] | stage12,stage12,stage12 | no |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [245, 99, 267, 127] | 22 x 28 | [0, 3, 4, 5, 7, 8] | stage12,stage12,stage12,stage12,stage12,stage12 | no |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [331, 98, 358, 127] | 27 x 29 | [1, 5, 6, 7] | stage12,stage12,stage12,stage12 | no |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [305, 104, 336, 138] | 31 x 34 | [3, 4] | contrast,contrast | yes |
| 4A8B_lampmid3_bathtile_edge_01 | dim | 1 | [203, 99, 227, 128] | 24 x 29 | [4, 5, 6, 7, 8, 9, 10] | stage12,stage12,stage12,stage12,stage12,stage12,stage12 | no |
| 4A8B_lampmid3_bathtile_touch_01 | dim | 1 | [207, 98, 232, 128] | 25 x 30 | [1] | stage12 | no |
| 4A8B_lampmid3_bathtile_touch_01 | dim | 1 | [303, 102, 328, 129] | 25 x 27 | [6] | contrast | yes |
| 4A8B_lampmid6_bathtile_touch_01 | dim | 1 | [220, 104, 248, 132] | 28 x 28 | [0] | stage12 | no |
| 4A8B_lampmid6_bathtile_touch_01 | dim | 1 | [361, 112, 409, 161] | 48 x 49 | [3, 4, 5, 6, 7, 8, 9, 10] | det2,det2,det2,det2,det2,det2,det2,det2 | yes |
| 4A8B_lampmid6_wood_cluster_01 | dim | 1 | [190, 112, 233, 159] | 43 x 47 | [0, 1, 2] | contrast,contrast,contrast | yes |
| 4A8B_lampwarm6_bathtile_core_01 | dim | 1 | [464, 102, 496, 133] | 32 x 31 | [1] | contrast | no |
| 4A8B_lampwarm6_bathtile_edge_01 | dim | 2 | [567, 97, 590, 121] | 23 x 24 | [1, 2] | stage12,stage12 | no |
| 4A8B_lampwarm6_bathtile_touch_01 | dim | 1 | [627, 96, 640, 120] | 13 x 24 | [5, 6, 7, 8, 9, 10] | stage12,stage12,stage12,stage12,stage12,stage12 | no |
| 4A8B_lampwarm6_wood_cluster_01 | dim | 2 | [331, 94, 354, 117] | 23 x 23 | [9, 10] | stage12,stage12 | no |
| 4A8B_lampwarm6_wood_occl_02 | dim | 1 | [360, 94, 379, 115] | 19 x 21 | [2] | stage12 | no |
| 4A8B_overheaddim_palewood_clutter_01 | dim | 1 | [288, 347, 563, 480] | 275 x 133 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | det1,det1,det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_core_01 | dim | 1 | [235, 273, 564, 480] | 329 x 207 | [0, 1, 2, 3, 4, 7, 8, 9, 10] | det1,det1,det1,det1,det1,det1,det1,det1,det1 | yes |
| 4A8B_overheaddim_palewood_neg_02 | dim | 1 | [320, 328, 544, 480] | 224 x 152 | [6, 7] | det1,det1 | no |
