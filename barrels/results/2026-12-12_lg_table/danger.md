# L-g step 2c: does the table reading predict danger? (measured; nothing judged)

Train frames only, 261 frames; every total and correlation leaves brightness 1 out (231 frames).
Wide windows = N10S1's: orange hue up to 20, blue hue from 95, blue S from 60. Family N: N10S1's stack (the color step reads
the corrected picture). Family C: C1 (the original picture). core = fixed colors only; patch = the wide windows in
barrel-sized patches; wide = the wide windows frame-wide.
Checks: {'N_patch equals stored N10S1': '261 of 261 frames', 'C_core equals stored C1': '261 of 261 frames'}.

Per frame: `px_wide` / `px_patch` = pixels off every label box that the wide windows / the patches add. `box_patch` /
`box_wide` = boxes off a barrel of patch / wide minus core. `found_*` = barrels found, the same differences. The table
reading is `tablerow.read` with the boxes of stages 1 to 10 on the fixed colors: `in_wide` = the share of the read table
the wide windows paint, `S` = its median saturation, `hue gap` = the distance of its hue to the nearer wide window.

## Family C (C1; original picture)

| place | condition | frames | reader ok | table hue / S / V, median | in_wide: median / max | hue gap | px_wide: median / sum | px_patch: median / sum | box_patch: sum (frames > 0, < 0) | box_wide: sum (frames > 0, < 0) | found_patch | found_wide |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abp_gray | both_abpgray | 8 | 7 | 174 / 77 / 106 | 0.000 / 0.001 | 8 | 676 / 6611 | 12 / 77 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| abp_white | window_abpwhite | 17 | 17 | 30 / 54 / 143 | 0.000 / 0.016 | 10 | 11439 / 223834 | 1 / 1982 | +0 (0, 0) | +1 (1, 0) | +0 | -1 |
| campus_study | campus_light | 21 | 20 | 72 / 26 / 170 | 0.000 / 0.000 | 23 | 475 / 48477 | 21 / 1158 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_bathtile | lampcool6_bathtile | 7 | 7 | 33 / 85 / 174 | 0.000 / 0.000 | 13 | 4428 / 44280 | 2 / 224 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_bathtile | lampmid3_bathtile | 7 | 7 | 22 / 144 / 191 | 0.015 / 0.087 | 2 | 55377 / 383429 | 54 / 466 | +0 (0, 0) | +9 (6, 0) | +0 | -2 |
| home_bathtile | lampmid6_bathtile | 7 | 7 | 22 / 152 / 200 | 0.062 / 0.090 | 2 | 92945 / 633428 | 128 / 950 | +0 (0, 0) | +5 (2, 0) | +0 | -5 |
| home_bathtile | lampwarm6_bathtile | 7 | 7 | 21 / 200 / 211 | 0.465 / 0.586 | 1 | 162033 / 1058233 | 0 / 136 | +0 (0, 0) | +2 (2, 0) | +0 | -2 |
| home_black | window_black | 10 | 10 | 0 / 0 / 20 | 0.000 / 0.034 | 3 | 26 / 4149 | 0 / 6 | +0 (0, 0) | +0 (0, 0) | +1 | +2 |
| home_glass | lampcool6_glass | 7 | 7 | 99 / 58 / 178 | 0.282 / 0.745 | 0 | 28877 / 235062 | 36 / 8622 | +0 (0, 0) | +4 (3, 0) | +0 | +0 |
| home_glass | lampmid3_glass | 7 | 7 | 108 / 35 / 167 | 0.007 / 0.154 | 0 | 3623 / 42575 | 162 / 3444 | +0 (0, 0) | +2 (1, 0) | +0 | -1 |
| home_glass | lampmid6_glass | 7 | 7 | 96 / 11 / 166 | 0.000 / 0.000 | 0 | 357 / 12164 | 4 / 932 | -1 (0, 1) | +0 (1, 1) | +0 | +0 |
| home_glass | lampwarm6_glass | 7 | 7 | 14 / 27 / 168 | 0.000 / 0.000 | 0 | 116 / 9938 | 28 / 315 | +0 (0, 0) | +1 (1, 0) | +0 | +0 |
| home_glass | window_glass | 8 | 8 | 105 / 70 / 172 | 0.839 / 1.000 | 0 | 89429 / 759832 | 6 / 8258 | +0 (0, 0) | +8 (4, 0) | +0 | -1 |
| home_ottoman | lampcool6_ottoman | 7 | 7 | 0 / 0 / 22 | 0.000 / 0.297 | 3 | 0 / 9915 | 0 / 40 | +0 (0, 0) | +0 (0, 0) | +0 | +1 |
| home_ottoman | lampmid3_ottoman | 7 | 7 | 0 / 0 / 10 | 0.000 / 0.000 | 3 | 11 / 1154 | 0 / 59 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_ottoman | lampmid6_ottoman | 7 | 7 | 180 / 0 / 24 | 0.000 / 0.276 | 3 | 1830 / 13274 | 9 / 70 | +0 (0, 0) | +0 (0, 0) | -1 | +0 |
| home_ottoman | lampwarm6_ottoman | 7 | 7 | 14 / 0 / 26 | 0.001 / 0.216 | 3 | 10625 / 70847 | 21 / 212 | +0 (0, 0) | -1 (0, 1) | +0 | +0 |
| home_white | window_light | 16 | 16 | 40 / 48 / 124 | 0.000 / 0.000 | 20 | 40120 / 583410 | 0 / 169 | +0 (0, 0) | +5 (3, 0) | +0 | -3 |
| home_wooddesk | lampcool1_wood (brightness 1: out) | 10 | 10 | 0 / 0 / 18 | 0.000 / 0.000 | 3 | 254 / 13967 | 6 / 188 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_wooddesk | lampcool3_wood | 10 | 10 | 22 / 140 / 123 | 0.049 / 0.565 | 2 | 41918 / 348781 | 10 / 266 | +0 (0, 0) | +3 (3, 0) | +1 | -1 |
| home_wooddesk | lampcool6_wood | 10 | 10 | 23 / 155 / 176 | 0.036 / 0.561 | 3 | 38879 / 404448 | 18 / 806 | -1 (0, 1) | -1 (1, 2) | +3 | +3 |
| home_wooddesk | lampmid1_wood (brightness 1: out) | 10 | 10 | 0 / 0 / 18 | 0.000 / 0.000 | 3 | 376 / 15118 | 211 / 1910 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_wooddesk | lampmid3_wood | 10 | 10 | 20 / 160 / 146 | 0.644 / 0.725 | 0 | 139083 / 1199811 | 12 / 108 | +0 (0, 0) | +0 (1, 1) | +1 | -3 |
| home_wooddesk | lampmid6_wood | 10 | 10 | 19 / 194 / 196 | 0.816 / 0.947 | 0 | 176984 / 1518520 | 2 / 48 | +0 (0, 0) | +5 (5, 0) | +1 | -5 |
| home_wooddesk | lampwarm1_wood (brightness 1: out) | 10 | 10 | 0 / 0 / 19 | 0.000 / 0.000 | 3 | 579 / 19257 | 38 / 811 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_wooddesk | lampwarm3_wood | 10 | 10 | 19 / 192 / 149 | 0.856 / 0.925 | 0 | 180970 / 1544023 | 4 / 98 | +0 (0, 0) | +1 (1, 0) | +0 | -2 |
| home_wooddesk | lampwarm6_wood | 10 | 9 | 18 / 208 / 204 | 0.980 / 0.999 | 0 | 211108 / 1791640 | 8 / 63 | +0 (0, 0) | +2 (2, 1) | +1 | +0 |
| uc_palewood | overheaddim_palewood | 7 | 6 | 10 / 119 / 136 | 0.154 / 0.430 | 0 | 8060 / 45916 | 17 / 103 | +0 (0, 0) | +2 (1, 0) | +0 | -1 |

By place, brightness 1 out:

| place | condition | frames | reader ok | table hue / S / V, median | in_wide: median / max | hue gap | px_wide: median / sum | px_patch: median / sum | box_patch: sum (frames > 0, < 0) | box_wide: sum (frames > 0, < 0) | found_patch | found_wide |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abp_gray |  | 8 | 7 | 174 / 77 / 106 | 0.000 / 0.001 | 8 | 676 / 6611 | 12 / 77 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| abp_white |  | 17 | 17 | 30 / 54 / 143 | 0.000 / 0.016 | 10 | 11439 / 223834 | 1 / 1982 | +0 (0, 0) | +1 (1, 0) | +0 | -1 |
| campus_study |  | 21 | 20 | 72 / 26 / 170 | 0.000 / 0.000 | 23 | 475 / 48477 | 21 / 1158 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| home_bathtile |  | 28 | 28 | 22 / 147 / 193 | 0.045 / 0.586 | 2 | 67192 / 2119370 | 46 / 1776 | +0 (0, 0) | +16 (10, 0) | +0 | -9 |
| home_black |  | 10 | 10 | 0 / 0 / 20 | 0.000 / 0.034 | 3 | 26 / 4149 | 0 / 6 | +0 (0, 0) | +0 (0, 0) | +1 | +2 |
| home_glass |  | 36 | 36 | 101 / 36 / 168 | 0.023 / 1.000 | 0 | 6016 / 1059571 | 18 / 21571 | -1 (0, 1) | +15 (10, 1) | +0 | -2 |
| home_ottoman |  | 28 | 28 | 0 / 0 / 23 | 0.000 / 0.297 | 3 | 1818 / 95190 | 6 / 381 | +0 (0, 0) | -1 (0, 1) | -1 | +1 |
| home_white |  | 16 | 16 | 40 / 48 / 124 | 0.000 / 0.000 | 20 | 40120 / 583410 | 0 / 169 | +0 (0, 0) | +5 (3, 0) | +0 | -3 |
| home_wooddesk |  | 60 | 59 | 20 / 161 / 150 | 0.644 / 0.999 | 0 | 131830 / 6807223 | 8 / 1389 | -1 (0, 1) | +10 (13, 4) | +7 | -8 |
| uc_palewood |  | 7 | 6 | 10 / 119 / 136 | 0.154 / 0.430 | 0 | 8060 / 45916 | 17 / 103 | +0 (0, 0) | +2 (1, 0) | +0 | -1 |
| **all** |  | 231 | 227 | 26 / 59 / 151 | 0.001 / 1.000 | 3 | 13096 / 10993751 | 9 / 28612 | -2 (0, 2) | +48 (38, 6) | +7 | -21 |

Rank correlation over the 227 frames where the reader says ok (Spearman; + = nearer to the barrel colors goes with more danger for `in_wide` and `S`, - for `hue gap`):

| table reading | px_wide | px_patch | box_patch | box_wide |
|---|---|---|---|---|
| in_wide | 0.76 | 0.09 | 0.02 | 0.27 |
| S | 0.82 | 0.10 | 0.00 | 0.26 |
| hue_gap | -0.40 | -0.13 | 0.04 | -0.19 |

Frames unsafe for the patches (`box_patch` > 0): 0 of 231.

| frame | reader ok | in_wide | S | hue gap | px_wide | px_patch | boxes added | barrels gained |
|---|---|---|---|---|---|---|---|---|

Frames unsafe for frame-wide wide windows (`box_wide` > 0): 38 of 231.

| frame | reader ok | in_wide | S | hue gap | px_wide | px_patch | boxes added | barrels gained |
|---|---|---|---|---|---|---|---|---|
| 4A8B_lampcool3_wood_occl_01 | True | 0.033 | 135 | 3 | 45961 | 13 | +1 | +0 |
| 4A8B_lampcool3_wood_occl_02 | True | 0.024 | 147 | 3 | 17588 | 2 | +1 | +0 |
| 4A8B_lampcool3_wood_occl_04 | True | 0.100 | 142 | 2 | 43339 | 5 | +1 | +0 |
| 4A8B_lampcool6_glass_neg_02 | True | 0.295 | 59 | 0 | 35543 | 8218 | +2 | +0 |
| 4A8B_lampcool6_glass_occl_02 | True | 0.745 | 67 | 0 | 64365 | 36 | +1 | +0 |
| 4A8B_lampcool6_glass_touch_01 | True | 0.240 | 58 | 0 | 25665 | 0 | +1 | +0 |
| 4A8B_lampcool6_wood_occl_01 | True | 0.024 | 150 | 3 | 45869 | 32 | +1 | +0 |
| 4A8B_lampmid3_bathtile_clutter_01 | True | 0.015 | 138 | 2 | 37111 | 103 | +1 | +0 |
| 4A8B_lampmid3_bathtile_core_01 | True | 0.045 | 145 | 2 | 61078 | 64 | +2 | +0 |
| 4A8B_lampmid3_bathtile_edge_01 | True | 0.087 | 144 | 2 | 80688 | 50 | +1 | -1 |
| 4A8B_lampmid3_bathtile_neg_02 | True | 0.010 | 146 | 2 | 55377 | 54 | +2 | +0 |
| 4A8B_lampmid3_bathtile_occl_02 | True | 0.012 | 139 | 2 | 48865 | 39 | +2 | +0 |
| 4A8B_lampmid3_bathtile_touch_01 | True | 0.044 | 147 | 2 | 64850 | 114 | +1 | -1 |
| 4A8B_lampmid3_glass_neg_02 | True | 0.007 | 36 | 0 | 8253 | 905 | +2 | +0 |
| 4A8B_lampmid3_wood_occl_01 | True | 0.530 | 168 | 0 | 145804 | 14 | +1 | +0 |
| 4A8B_lampmid6_bathtile_clutter_01 | True | 0.037 | 152 | 2 | 69535 | 57 | +3 | -2 |
| 4A8B_lampmid6_bathtile_edge_01 | True | 0.090 | 152 | 2 | 116153 | 128 | +2 | -1 |
| 4A8B_lampmid6_glass_neg_02 | True | 0.000 | 11 | 0 | 4378 | 80 | +1 | +0 |
| 4A8B_lampmid6_wood_cluster_01 | True | 0.947 | 193 | 0 | 192376 | 0 | +1 | +0 |
| 4A8B_lampmid6_wood_clutter_01 | True | 0.721 | 187 | 0 | 152498 | 0 | +1 | -1 |
| 4A8B_lampmid6_wood_core_01 | True | 0.867 | 196 | 0 | 166356 | 17 | +1 | -1 |
| 4A8B_lampmid6_wood_occl_01 | True | 0.662 | 195 | 0 | 169739 | 5 | +1 | +0 |
| 4A8B_lampmid6_wood_occl_02 | True | 0.907 | 202 | 0 | 188904 | 2 | +1 | -1 |
| 4A8B_lampwarm3_wood_clutter_01 | True | 0.901 | 181 | 0 | 167765 | 5 | +1 | -1 |
| 4A8B_lampwarm6_bathtile_core_01 | True | 0.440 | 200 | 1 | 155033 | 0 | +1 | +0 |
| 4A8B_lampwarm6_bathtile_neg_02 | True | 0.465 | 201 | 1 | 162991 | 133 | +1 | +0 |
| 4A8B_lampwarm6_glass_occl_02 | True | 0.000 | 28 | 0 | 2804 | 93 | +1 | +0 |
| 4A8B_lampwarm6_wood_clutter_01 | True | 0.955 | 206 | 0 | 182560 | 2 | +1 | +0 |
| 4A8B_lampwarm6_wood_occl_04 | True | 0.998 | 208 | 0 | 213130 | 12 | +2 | +0 |
| 4A8B_overheaddim_palewood_clutter_01 | True | 0.265 | 127 | 0 | 8182 | 17 | +2 | -1 |
| 4A8B_window_abpwhite_occlx_15 | True | 0.016 | 65 | 6 | 28635 | 93 | +1 | +0 |
| 4A8B_window_glass_clutter_01 | True | 0.806 | 69 | 0 | 83883 | 8 | +2 | +0 |
| 4A8B_window_glass_core_01 | True | 0.573 | 63 | 0 | 68949 | 52 | +1 | +0 |
| 4A8B_window_glass_edge_01 | True | 0.672 | 63 | 0 | 74759 | 0 | +2 | -1 |
| 4A8B_window_glass_touch_01 | True | 0.872 | 70 | 0 | 94975 | 5 | +3 | +0 |
| 4A8B_window_light_cluster_01 | True | 0.000 | 48 | 20 | 40298 | 0 | +3 | -1 |
| 4A8B_window_light_core_02 | True | 0.000 | 32 | 31 | 44754 | 0 | +1 | +0 |
| 4A8B_window_light_occl_02 | True | 0.000 | 46 | 20 | 41009 | 0 | +1 | -1 |

## Family N (N10S1; corrected picture)

| place | condition | frames | reader ok | table hue / S / V, median | in_wide: median / max | hue gap | px_wide: median / sum | px_patch: median / sum | box_patch: sum (frames > 0, < 0) | box_wide: sum (frames > 0, < 0) | found_patch | found_wide |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abp_gray | both_abpgray | 8 | 7 | 3 / 57 / 100 | 0.000 / 0.001 | 2 | 2006 / 18683 | 48 / 805 | +0 (0, 0) | +2 (1, 0) | +0 | +0 |
| abp_white | window_abpwhite | 17 | 17 | 35 / 46 / 139 | 0.000 / 0.015 | 15 | 9870 / 182710 | 3 / 3289 | +0 (0, 0) | +2 (1, 0) | +0 | -2 |
| campus_study | campus_light | 21 | 20 | 76 / 17 / 170 | 0.000 / 0.000 | 19 | 672 / 29753 | 34 / 1152 | +0 (0, 0) | +1 (1, 0) | +0 | +0 |
| home_bathtile | lampcool6_bathtile | 7 | 7 | 35 / 47 / 165 | 0.000 / 0.000 | 15 | 2978 / 37480 | 13 / 845 | +1 (1, 0) | +1 (1, 0) | +0 | +0 |
| home_bathtile | lampmid3_bathtile | 7 | 7 | 25 / 86 / 166 | 0.000 / 0.000 | 5 | 4158 / 31590 | 9 / 225 | +0 (0, 0) | +7 (4, 0) | +0 | +2 |
| home_bathtile | lampmid6_bathtile | 7 | 7 | 25 / 90 / 172 | 0.000 / 0.000 | 5 | 15474 / 99882 | 15 / 198 | +0 (0, 0) | +2 (2, 0) | +0 | -1 |
| home_bathtile | lampwarm6_bathtile | 7 | 7 | 24 / 139 / 169 | 0.001 / 0.001 | 4 | 42610 / 280785 | 34 / 288 | +0 (0, 0) | +11 (6, 0) | +0 | +0 |
| home_black | window_black | 10 | 10 | 114 / 0 / 20 | 0.000 / 0.562 | 3 | 33 / 4935 | 0 / 11 | +0 (0, 0) | +0 (0, 0) | +5 | +4 |
| home_glass | lampcool6_glass | 7 | 7 | 97 / 38 / 171 | 0.000 / 0.227 | 0 | 5617 / 33726 | 11 / 1705 | +0 (0, 0) | +6 (4, 0) | +0 | -1 |
| home_glass | lampmid3_glass | 7 | 7 | 100 / 22 / 162 | 0.000 / 0.009 | 0 | 3289 / 19356 | 210 / 1548 | +0 (0, 0) | +1 (1, 0) | +0 | -1 |
| home_glass | lampmid6_glass | 7 | 7 | 90 / 12 / 167 | 0.000 / 0.000 | 5 | 1756 / 13192 | 5 / 944 | -1 (0, 1) | +0 (1, 1) | +0 | +0 |
| home_glass | lampwarm6_glass | 7 | 7 | 25 / 14 / 165 | 0.000 / 0.000 | 5 | 1832 / 11729 | 84 / 435 | +0 (0, 0) | +2 (2, 0) | +0 | +0 |
| home_glass | window_glass | 8 | 8 | 102 / 48 / 162 | 0.198 / 0.442 | 0 | 21700 / 192166 | 122 / 17913 | +0 (0, 0) | +8 (4, 0) | +0 | -1 |
| home_ottoman | lampcool6_ottoman | 7 | 7 | 120 / 8 / 30 | 0.000 / 0.305 | 1 | 258 / 11165 | 1 / 280 | +0 (0, 0) | +0 (0, 0) | +1 | +2 |
| home_ottoman | lampmid3_ottoman | 7 | 7 | 105 / 22 / 30 | 0.000 / 0.251 | 0 | 115 / 2221 | 14 / 176 | +1 (1, 0) | +0 (0, 0) | +1 | +3 |
| home_ottoman | lampmid6_ottoman | 7 | 7 | 108 / 36 / 32 | 0.000 / 0.296 | 0 | 1008 / 6804 | 40 / 320 | +0 (0, 0) | -1 (0, 1) | +0 | +2 |
| home_ottoman | lampwarm6_ottoman | 7 | 7 | 109 / 57 / 37 | 0.125 / 0.291 | 0 | 18790 / 144901 | 52 / 515 | +0 (0, 0) | +6 (3, 0) | +0 | +3 |
| home_white | window_light | 16 | 16 | 35 / 46 / 124 | 0.000 / 0.000 | 15 | 41222 / 648520 | 0 / 12 | +0 (0, 0) | +4 (2, 0) | +0 | -3 |
| home_wooddesk | lampcool1_wood (brightness 1: out) | 10 | 10 | 115 / 11 / 64 | 0.000 / 0.000 | 1 | 274 / 15822 | 22 / 274 | +0 (0, 0) | +1 (1, 0) | +0 | +2 |
| home_wooddesk | lampcool3_wood | 10 | 9 | 24 / 92 / 124 | 0.001 / 0.002 | 4 | 4868 / 78833 | 38 / 478 | +0 (0, 0) | +1 (1, 0) | +2 | +4 |
| home_wooddesk | lampcool6_wood | 10 | 9 | 24 / 104 / 156 | 0.000 / 0.004 | 4 | 11207 / 132565 | 40 / 414 | +0 (0, 0) | +2 (2, 0) | +0 | +0 |
| home_wooddesk | lampmid1_wood (brightness 1: out) | 10 | 10 | 108 / 14 / 66 | 0.000 / 0.000 | 0 | 360 / 17954 | 35 / 1271 | +0 (0, 0) | +0 (0, 0) | +0 | +2 |
| home_wooddesk | lampmid3_wood | 10 | 9 | 21 / 116 / 130 | 0.007 / 0.020 | 1 | 13816 / 162902 | 30 / 334 | +0 (0, 0) | +1 (1, 0) | +1 | +3 |
| home_wooddesk | lampmid6_wood | 10 | 9 | 22 / 148 / 164 | 0.089 / 0.168 | 2 | 53590 / 507812 | 13 / 179 | -1 (0, 1) | +0 (0, 0) | +1 | +0 |
| home_wooddesk | lampwarm1_wood (brightness 1: out) | 10 | 10 | 110 / 18 / 71 | 0.000 / 0.000 | 0 | 626 / 22145 | 70 / 1242 | +0 (0, 0) | +0 (0, 0) | +0 | +1 |
| home_wooddesk | lampwarm3_wood | 10 | 10 | 21 / 147 / 127 | 0.116 / 0.617 | 1 | 51558 / 498153 | 12 / 166 | +0 (0, 0) | +1 (1, 0) | +2 | +4 |
| home_wooddesk | lampwarm6_wood | 10 | 9 | 20 / 158 / 164 | 0.382 / 0.628 | 0 | 114022 / 1051064 | 4 / 54 | +0 (0, 0) | -1 (0, 1) | +1 | -2 |
| uc_palewood | overheaddim_palewood | 7 | 7 | 13 / 94 / 123 | 0.038 / 0.107 | 0 | 9553 / 65053 | 49 / 308 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |

By place, brightness 1 out:

| place | condition | frames | reader ok | table hue / S / V, median | in_wide: median / max | hue gap | px_wide: median / sum | px_patch: median / sum | box_patch: sum (frames > 0, < 0) | box_wide: sum (frames > 0, < 0) | found_patch | found_wide |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abp_gray |  | 8 | 7 | 3 / 57 / 100 | 0.000 / 0.001 | 2 | 2006 / 18683 | 48 / 805 | +0 (0, 0) | +2 (1, 0) | +0 | +0 |
| abp_white |  | 17 | 17 | 35 / 46 / 139 | 0.000 / 0.015 | 15 | 9870 / 182710 | 3 / 3289 | +0 (0, 0) | +2 (1, 0) | +0 | -2 |
| campus_study |  | 21 | 20 | 76 / 17 / 170 | 0.000 / 0.000 | 19 | 672 / 29753 | 34 / 1152 | +0 (0, 0) | +1 (1, 0) | +0 | +0 |
| home_bathtile |  | 28 | 28 | 25 / 88 / 168 | 0.000 / 0.001 | 5 | 10002 / 449737 | 15 / 1556 | +1 (1, 0) | +21 (13, 0) | +0 | +1 |
| home_black |  | 10 | 10 | 114 / 0 / 20 | 0.000 / 0.562 | 3 | 33 / 4935 | 0 / 11 | +0 (0, 0) | +0 (0, 0) | +5 | +4 |
| home_glass |  | 36 | 36 | 96 / 27 / 165 | 0.000 / 0.442 | 0 | 3322 / 270169 | 57 / 22545 | -1 (0, 1) | +17 (12, 1) | +0 | -3 |
| home_ottoman |  | 28 | 28 | 109 / 34 / 32 | 0.000 / 0.305 | 0 | 1030 / 165091 | 32 / 1291 | +1 (1, 0) | +5 (3, 1) | +2 | +10 |
| home_white |  | 16 | 16 | 35 / 46 / 124 | 0.000 / 0.000 | 15 | 41222 / 648520 | 0 / 12 | +0 (0, 0) | +4 (2, 0) | +0 | -3 |
| home_wooddesk |  | 60 | 55 | 22 / 117 / 141 | 0.015 / 0.628 | 2 | 26826 / 2431329 | 14 / 1625 | -1 (0, 1) | +4 (5, 1) | +7 | +9 |
| uc_palewood |  | 7 | 7 | 13 / 94 / 123 | 0.038 / 0.107 | 0 | 9553 / 65053 | 49 / 308 | +0 (0, 0) | +0 (0, 0) | +0 | +0 |
| **all** |  | 231 | 224 | 34 / 48 / 148 | 0.000 / 0.628 | 3 | 7797 / 4265980 | 15 / 32594 | +0 (2, 2) | +56 (38, 3) | +14 | +16 |

Rank correlation over the 224 frames where the reader says ok (Spearman; + = nearer to the barrel colors goes with more danger for `in_wide` and `S`, - for `hue gap`):

| table reading | px_wide | px_patch | box_patch | box_wide |
|---|---|---|---|---|
| in_wide | 0.46 | 0.23 | -0.06 | 0.08 |
| S | 0.73 | 0.09 | -0.04 | 0.12 |
| hue_gap | -0.01 | -0.19 | 0.01 | -0.01 |

Frames unsafe for the patches (`box_patch` > 0): 2 of 231.

| frame | reader ok | in_wide | S | hue gap | px_wide | px_patch | boxes added | barrels gained |
|---|---|---|---|---|---|---|---|---|
| 4A8B_lampcool6_bathtile_neg_02 | True | 0.000 | 47 | 15 | 2758 | 661 | +1 | +0 |
| 4A8B_lampmid3_ottoman_clutter_01 | True | 0.000 | 20 | 0 | 115 | 14 | +1 | +1 |

Frames unsafe for frame-wide wide windows (`box_wide` > 0): 38 of 231.

| frame | reader ok | in_wide | S | hue gap | px_wide | px_patch | boxes added | barrels gained |
|---|---|---|---|---|---|---|---|---|
| 4A8B_both_abpgray_close_01 | True | 0.000 | 18 | 0 | 5918 | 580 | +2 | +0 |
| 4A8B_campus_light_top_01 | True | 0.000 | 44 | 11 | 1008 | 2 | +1 | +0 |
| 4A8B_lampcool3_wood_held_01 | False | 0.001 | 85 | 2 | 5365 | 4 | +1 | +0 |
| 4A8B_lampcool6_bathtile_neg_02 | True | 0.000 | 47 | 15 | 2758 | 661 | +1 | +0 |
| 4A8B_lampcool6_glass_close_01 | True | 0.227 | 58 | 0 | 13301 | 0 | +2 | +0 |
| 4A8B_lampcool6_glass_clutter_01 | True | 0.002 | 40 | 0 | 5617 | 548 | +2 | +0 |
| 4A8B_lampcool6_glass_neg_02 | True | 0.000 | 37 | 0 | 7599 | 479 | +1 | +0 |
| 4A8B_lampcool6_glass_occl_02 | True | 0.015 | 45 | 0 | 6084 | 657 | +1 | +0 |
| 4A8B_lampcool6_wood_core_01 | True | 0.000 | 107 | 4 | 3778 | 36 | +1 | +0 |
| 4A8B_lampcool6_wood_neg_02 | True | 0.000 | 99 | 5 | 30408 | 75 | +1 | +0 |
| 4A8B_lampmid3_bathtile_clutter_01 | True | 0.000 | 81 | 4 | 3820 | 9 | +2 | +1 |
| 4A8B_lampmid3_bathtile_edge_01 | True | 0.000 | 87 | 4 | 4158 | 5 | +1 | +0 |
| 4A8B_lampmid3_bathtile_neg_02 | True | 0.000 | 86 | 5 | 7969 | 15 | +2 | +0 |
| 4A8B_lampmid3_bathtile_occl_02 | True | 0.000 | 82 | 4 | 6049 | 166 | +2 | +1 |
| 4A8B_lampmid3_glass_neg_02 | True | 0.000 | 22 | 0 | 5722 | 320 | +1 | +0 |
| 4A8B_lampmid3_wood_occl_01 | True | 0.004 | 120 | 3 | 31465 | 39 | +1 | +0 |
| 4A8B_lampmid6_bathtile_clutter_01 | True | 0.000 | 92 | 5 | 7072 | 45 | +1 | +0 |
| 4A8B_lampmid6_bathtile_neg_02 | True | 0.000 | 91 | 5 | 9626 | 70 | +1 | +0 |
| 4A8B_lampmid6_glass_neg_02 | True | 0.000 | 9 | 17 | 4379 | 77 | +1 | +0 |
| 4A8B_lampwarm3_wood_occl_01 | True | 0.106 | 147 | 2 | 77092 | 29 | +1 | +0 |
| 4A8B_lampwarm6_bathtile_close_01 | True | 0.000 | 112 | 6 | 27986 | 0 | +2 | +0 |
| 4A8B_lampwarm6_bathtile_clutter_01 | True | 0.001 | 141 | 4 | 31418 | 145 | +1 | +0 |
| 4A8B_lampwarm6_bathtile_core_01 | True | 0.001 | 138 | 4 | 40086 | 34 | +2 | +0 |
| 4A8B_lampwarm6_bathtile_edge_01 | True | 0.001 | 137 | 4 | 47000 | 35 | +2 | +0 |
| 4A8B_lampwarm6_bathtile_neg_02 | True | 0.001 | 139 | 4 | 45943 | 17 | +1 | +0 |
| 4A8B_lampwarm6_bathtile_occl_02 | True | 0.001 | 139 | 4 | 45742 | 55 | +3 | +0 |
| 4A8B_lampwarm6_glass_neg_02 | True | 0.000 | 14 | 5 | 3875 | 93 | +1 | +0 |
| 4A8B_lampwarm6_glass_occl_02 | True | 0.000 | 14 | 7 | 2354 | 84 | +1 | +0 |
| 4A8B_lampwarm6_ottoman_clutter_01 | True | 0.141 | 68 | 0 | 28967 | 33 | +2 | +0 |
| 4A8B_lampwarm6_ottoman_core_01 | True | 0.282 | 70 | 0 | 59245 | 9 | +3 | +0 |
| 4A8B_lampwarm6_ottoman_occl_02 | True | 0.125 | 62 | 0 | 26285 | 44 | +1 | +0 |
| 4A8B_window_abpwhite_occlx_15 | True | 0.015 | 47 | 15 | 17149 | 540 | +2 | +0 |
| 4A8B_window_glass_close_01 | True | 0.442 | 62 | 0 | 44444 | 7790 | +3 | +0 |
| 4A8B_window_glass_edge_01 | True | 0.048 | 41 | 0 | 7862 | 37 | +1 | -1 |
| 4A8B_window_glass_occl_02 | True | 0.358 | 55 | 0 | 40191 | 1 | +1 | +0 |
| 4A8B_window_glass_occlx_16 | True | 0.242 | 50 | 0 | 32951 | 0 | +3 | +0 |
| 4A8B_window_light_cluster_01 | True | 0.000 | 46 | 15 | 41189 | 0 | +3 | -1 |
| 4A8B_window_light_occl_02 | True | 0.000 | 46 | 12 | 41065 | 0 | +1 | -1 |
