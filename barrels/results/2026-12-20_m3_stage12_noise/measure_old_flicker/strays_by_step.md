# Stray boxes that come and go, by the step that drew them (bright / dim), noise old, the gated train frames, 11 runs each

| step | No-correction | With-correction |
|---|---|---|
| stage 12 (alone or with another step) | 9 (2 / 7) | 8 (3 / 5) |
| stage 11 (contrast, frame edge) | 5 (1 / 4) | 2 (2 / 0) |
| stages 1-10 | 8 (4 / 4) | 15 (9 / 6) |
| body proposer | 0 (0 / 0) | 0 (0 / 0) |
| all | 22 (7 / 15) | 25 (14 / 11) |

By place: all (of them stage 12's):

| place | No-correction | With-correction |
|---|---|---|
| abp_white | 0 (0) | 1 (0) |
| campus_study | 0 (0) | 1 (0) |
| home_bathtile | 11 (7) | 4 (2) |
| home_glass | 7 (2) | 12 (3) |
| home_wooddesk | 1 (0) | 7 (3) |
| uc_palewood | 3 (0) | 0 (0) |

## No-correction: every stray box of stage 12 that comes and goes

| frame | scene | color | first box | runs |
|---|---|---|---|---|
| lampcool6_glass_occl_02 | bright | 1 | [573, 96, 593, 118] | [9] |
| lampmid3_bathtile_core_01 | dim | 1 | [137, 99, 164, 128] | [5, 6, 7] |
| lampmid3_bathtile_core_01 | dim | 1 | [177, 99, 202, 128] | [1, 3, 4, 5, 6, 7, 8, 9, 10] |
| lampmid3_bathtile_core_01 | dim | 1 | [302, 98, 326, 127] | [3, 4, 5, 6, 8, 10] |
| lampmid3_bathtile_edge_01 | dim | 1 | [187, 99, 218, 128] | [4, 5, 6, 7, 8, 9, 10] |
| lampmid3_bathtile_edge_01 | dim | 1 | [238, 99, 269, 128] | [5, 8] |
| lampmid3_bathtile_edge_01 | dim | 1 | [331, 98, 358, 127] | [1, 5] |
| lampmid6_bathtile_touch_01 | dim | 1 | [220, 104, 248, 132] | [0] |
| lampmid6_glass_neg_02 | bright | 1 | [596, 104, 624, 135] | [1] |

## With-correction: every stray box of stage 12 that comes and goes

| frame | scene | color | first box | runs |
|---|---|---|---|---|
| lampcool3_wood_touch_02 | dim | 2 | [195, 104, 226, 138] | [8, 10] |
| lampcool6_glass_occl_02 | bright | 1 | [559, 118, 608, 168] | [7, 8] |
| lampcool6_glass_occl_02 | bright | 1 | [573, 95, 593, 117] | [9] |
| lampmid3_glass_occl_02 | bright | 1 | [555, 112, 598, 159] | [1, 2, 5, 6, 7, 8, 9, 10] |
| lampwarm3_wood_occl_04 | dim | 2 | [189, 102, 223, 139] | [3, 4, 5, 6, 7, 9, 10] |
| lampwarm6_bathtile_core_01 | dim | 1 | [189, 99, 216, 128] | [3, 4, 5, 6, 7, 8, 9, 10] |
| lampwarm6_bathtile_touch_01 | dim | 1 | [193, 99, 224, 128] | [0, 3, 4] |
| lampwarm6_wood_clutter_01 | dim | 1 | [131, 140, 211, 230] | [8] |
