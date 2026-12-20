# Stray boxes that come and go, by the step that drew them (bright / dim), noise cal, the gated train frames, 11 runs each

| step | No-correction | With-correction |
|---|---|---|
| stage 12 (alone or with another step) | 19 (4 / 15) | 21 (6 / 15) |
| stage 11 (contrast, frame edge) | 11 (1 / 10) | 8 (2 / 6) |
| stages 1-10 | 11 (5 / 6) | 14 (7 / 7) |
| body proposer | 2 (0 / 2) | 2 (0 / 2) |
| all | 43 (10 / 33) | 45 (15 / 30) |

By place: all (of them stage 12's):

| place | No-correction | With-correction |
|---|---|---|
| abp_gray | 4 (0) | 4 (0) |
| abp_white | 0 (0) | 1 (0) |
| campus_study | 0 (0) | 1 (0) |
| home_bathtile | 22 (15) | 18 (12) |
| home_glass | 10 (4) | 13 (6) |
| home_ottoman | 1 (0) | 1 (0) |
| home_wooddesk | 2 (0) | 7 (3) |
| uc_palewood | 4 (0) | 0 (0) |

## No-correction: every stray box of stage 12 that comes and goes

| frame | scene | color | first box | runs |
|---|---|---|---|---|
| lampmid3_bathtile_core_01 | dim | 1 | [105, 98, 128, 128] | [6, 8, 10] |
| lampmid3_bathtile_core_01 | dim | 1 | [136, 99, 163, 129] | [3, 4, 5, 6, 7, 10] |
| lampmid3_bathtile_core_01 | dim | 1 | [165, 99, 192, 129] | [6, 7, 10] |
| lampmid3_bathtile_core_01 | dim | 1 | [270, 98, 297, 129] | [3] |
| lampmid3_bathtile_core_01 | dim | 1 | [300, 98, 326, 127] | [1, 2, 10] |
| lampmid3_bathtile_edge_01 | dim | 1 | [150, 99, 181, 128] | [6] |
| lampmid3_bathtile_edge_01 | dim | 1 | [193, 99, 224, 128] | [6, 8, 9, 10] |
| lampmid3_bathtile_edge_01 | dim | 1 | [220, 99, 251, 129] | [9] |
| lampmid3_bathtile_edge_01 | dim | 1 | [239, 99, 269, 128] | [5, 10] |
| lampmid3_bathtile_edge_01 | dim | 1 | [331, 98, 357, 127] | [1, 3, 7, 8, 10] |
| lampmid3_bathtile_touch_01 | dim | 1 | [238, 99, 270, 128] | [10] |
| lampmid3_bathtile_touch_01 | dim | 1 | [260, 99, 291, 127] | [8, 9] |
| lampmid3_bathtile_touch_01 | dim | 2 | [84, 96, 107, 116] | [1, 2] |
| lampmid3_bathtile_touch_01 | dim | 2 | [145, 97, 166, 123] | [5, 6] |
| lampmid6_bathtile_touch_01 | dim | 1 | [220, 104, 248, 132] | [0, 1] |
| lampmid6_glass_occl_02 | bright | 1 | [560, 120, 610, 172] | [0, 1, 2, 3, 4, 5, 6, 7, 9, 10] |
| lampmid6_glass_occl_02 | bright | 1 | [570, 102, 598, 132] | [6] |
| window_glass_occlx_16 | bright | 1 | [560, 128, 640, 202] | [10] |
| window_glass_occlx_16 | bright | 2 | [455, 107, 495, 147] | [10] |

## With-correction: every stray box of stage 12 that comes and goes

| frame | scene | color | first box | runs |
|---|---|---|---|---|
| lampcool6_bathtile_occl_02 | dim | 1 | [518, 99, 548, 132] | [10] |
| lampcool6_glass_occl_02 | bright | 1 | [560, 116, 607, 164] | [6, 7, 8, 9, 10] |
| lampcool6_wood_clutter_01 | dim | 2 | [395, 104, 428, 140] | [1, 8, 9] |
| lampmid3_bathtile_edge_01 | dim | 1 | [105, 99, 134, 129] | [9] |
| lampmid3_bathtile_edge_01 | dim | 1 | [239, 97, 262, 129] | [9] |
| lampmid6_bathtile_close_01 | dim | 1 | [213, 104, 246, 140] | [8] |
| lampmid6_bathtile_close_01 | dim | 1 | [293, 98, 320, 125] | [7, 8] |
| lampmid6_glass_occl_02 | bright | 1 | [560, 118, 609, 172] | [2, 3, 4, 5, 6, 7, 9, 10] |
| lampwarm3_wood_close_01 | dim | 2 | [404, 104, 432, 134] | [7] |
| lampwarm3_wood_occl_04 | dim | 2 | [189, 101, 223, 138] | [7, 8] |
| lampwarm6_bathtile_clutter_01 | dim | 1 | [309, 99, 337, 131] | [5] |
| lampwarm6_bathtile_core_01 | dim | 1 | [122, 100, 155, 129] | [4] |
| lampwarm6_bathtile_core_01 | dim | 1 | [189, 99, 215, 126] | [7, 8, 9] |
| lampwarm6_bathtile_core_01 | dim | 1 | [273, 99, 303, 128] | [4, 10] |
| lampwarm6_bathtile_edge_01 | dim | 1 | [188, 99, 218, 128] | [1, 9] |
| lampwarm6_bathtile_edge_01 | dim | 1 | [239, 99, 271, 127] | [4, 5, 6] |
| lampwarm6_bathtile_touch_01 | dim | 1 | [193, 99, 224, 128] | [0, 1, 2, 3, 4] |
| window_glass_occlx_16 | bright | 1 | [560, 125, 640, 203] | [9] |
| window_glass_occlx_16 | bright | 2 | [387, 106, 429, 145] | [8, 9, 10] |
| window_glass_occlx_16 | bright | 2 | [450, 107, 492, 147] | [8, 9, 10] |
| window_glass_occlx_16 | bright | 2 | [559, 108, 599, 149] | [9, 10] |
