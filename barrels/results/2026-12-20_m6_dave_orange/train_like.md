# M6, step 3: do the train frames hold the case of Dave's orange barrel?

Made by `experiments/2026-12-20_m6_dave_orange/train_like.py tables`. Train frames only, brightness 1 out: 231 frames, 201 of them with barrels, 243 labelled orange barrels and 231 blue ones (per frame, so one placement under six lamp settings counts six times). Colors in OpenCV units. The part readings and stage 11's sides are L-f's (`results/2026-12-12_lf_warm/measure.json`), the blobs are `merge.json` here, the versions' states come from their stored clean boxes. Nothing is fitted or chosen; the cut-offs are round numbers for the search.

## What the scene tags hold (in scope)

| scene tag | frames | orange barrels | blue barrels | what they are |
|---|---|---|---|---|
| `hand` | 1 | 1 | 1 | a hand beside an orange barrel on the white campus table, normal light |
| `held` | 9 | 2 | 9 | a barrel held at the lens: only its lid, at the frame bottom |
| `close` | 25 | 19 | 8 | one barrel near the robot, most of them cut by the frame bottom |
| `occl` | 39 | 26 | 30 | barrels behind barrels or behind a thing |
| `occlx` | 18 | 15 | 17 | barrels behind things that are not barrels |

## Dave's barrel, read the same way (looking only)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| Dave's robot_snap2 (by eye) | 180 | - | 0 / 40 | 209 / 165 | 124 / 71 | 1.43 / 0.48 | 0.05 | - | - |

By the cut-offs below it has: A, B, B2, C, E, and D by eye (its upper body is one blob with the hand).

## How many train barrels have each signature (orange barrels)

| | signature | orange barrels | frames | places | of them with no occluded, truncated, held or no-stripe flag | found by Current / No-correction / With-correction |
|---|---|---|---|---|---|---|
| A | the stripe reads gray: stripe saturation 40 or less, brightness 25 or more | 36 | 25 | 3 | 29 | 24 / 30 / 29 |
| B | the lower body in shadow under a lit upper body: lower brightness half the upper's or less, upper 100 or more | 14 | 14 | 4 | 1 | 5 / 7 / 6 |
| B2 | B, and the lower body under the orange saturation floor of 140 | 14 | 14 | 4 | 1 | 5 / 7 / 6 |
| C | stage 11 lopsided: the upper side at 1.15 or more, the lower side under 0.65 | 13 | 13 | 3 | 0 | 6 / 8 / 6 |
| D | one blob with something that is no labelled barrel: 300 px or more of the blob outside every label box, at least half as many as inside this label, reaching 0.3 widths beyond it | 15 | 14 | 7 | 7 | 10 / 11 / 13 |
| E | near and whole: 120 px wide or more, no occluded, truncated, held or no-stripe flag | 7 | 7 | 2 | 7 | 5 / 6 / 6 |
| F | the geometry misfits a whole barrel: top and bottom together off by 8 % of the height or more | 15 | 15 | 5 | 15 | 14 / 14 / 14 |

## Together

| signatures together | orange barrels | which |
|---|---|---|
| A and B | 2 | lampwarm3_wood_occl_04 (bottom_estimated,no_stripe,occluded); lampwarm6_wood_occl_04 (bottom_estimated,no_stripe,occluded) |
| A and C | 1 | lampwarm6_wood_occl_04 (bottom_estimated,no_stripe,occluded) |
| B and C | 5 | lampcool3_wood_occl_04 (bottom_estimated,no_stripe,occluded); lampmid3_wood_occl_04 (bottom_estimated,no_stripe,occluded); lampmid6_wood_occl_04 (bottom_estimated,no_stripe,occluded); lampwarm6_wood_occl_04 (bottom_estimated,no_stripe,occluded); window_abpwhite_occlx_19 (bottom_estimated,occluded) |
| A and B and C | 1 | lampwarm6_wood_occl_04 (bottom_estimated,no_stripe,occluded) |
| A and D | 0 |  |
| B and D | 0 |  |
| C and D | 1 | lampwarm6_wood_occl_02 (bottom_estimated,occluded) |
| A and E | 0 |  |
| B and E | 1 | campus_light_topstripe_01 |
| C and E | 0 |  |
| D and E | 0 |  |
| E and F | 1 | campus_light_top_01 |
| A and B and C and E | 0 |  |
| A and B and C and D | 0 |  |

## A: the stripe reads gray: stripe saturation 40 or less, brightness 25 or more (36)

By condition: lampcool3_wood 4, lampmid3_bathtile 2, lampmid3_ottoman 1, lampmid3_wood 7, lampmid6_wood 7, lampwarm3_wood 8, lampwarm6_bathtile 1, lampwarm6_ottoman 1, lampwarm6_wood 5.

Of them, by how stage 11 reads the two sides: both at 1.15 or more: 30; the lower side under 0.65 with the upper at 1.15 or more: 1.

The ones with a shadowed lower body (B) or a lopsided reading (C), and the near ones (100 px or wider):

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| lampcool3_wood_clutter_01 | 109 | - | 38 / 50 | 205 / 150 | 197 / 103 | 1.60 / 1.47 | 0.02 | 1827 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid3_wood_clutter_01 | 109 | - | 21 / 58 | 199 / 169 | 202 / 125 | 1.41 / 1.38 | 0.02 | 2078 px in the label, 8 px outside every label, reach 5 px | found / found / found |
| lampmid6_wood_clutter_01 | 109 | - | 18 / 74 | 213 / 222 | 215 / 171 | 1.71 / 1.68 | 0.02 | 2700 px in the label, 0 px outside every label, reach 3 px | found / found / found |
| lampwarm3_wood_clutter_01 | 109 | - | 19 / 55 | 206 / 171 | 207 / 127 | 1.44 / 1.40 | 0.02 | 2478 px in the label, 0 px outside every label, reach 3 px | found / found / found |
| lampwarm3_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 28 / 76 | 183 / 181 | 7 / 62 | 0.22 / 1.32 | 0.16 | 300 px in the label, 0 px outside every label, reach 0 px | missed / off / missed |
| lampwarm6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 25 / 82 | 206 / 217 | 19 / 68 | 1.70 / 0.09 | 0.16 | 561 px in the label, 0 px outside every label, reach 0 px | off / off / missed |

## B: the lower body in shadow under a lit upper body: lower brightness half the upper's or less, upper 100 or more (14)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| campus_light_topstripe_01 | 247 | - | 206 / 82 | 218 / 123 | 133 / 51 | 0.62 / 0.12 | 0.03 | 41572 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampcool3_wood_occl_04 | 57 | bottom_estimated,no_stripe,occluded | 113 / 99 | 159 / 165 | 79 / 71 | 1.85 / 0.31 | 0.16 | 446 px in the label, 0 px outside every label, reach 26 px | found / found / missed |
| lampcool6_wood_occl_04 | 59 | bottom_estimated,no_stripe,occluded | 143 / 123 | 165 / 206 | 120 / 102 | 0.08 / 2.43 | 0.23 | 1227 px in the label, 0 px outside every label, reach 25 px | off / off / missed |
| lampmid3_ottoman_close_01 | 252 | truncated | 194 / 105 | 202 / 133 | 32 / 44 | 0.55 / 0.04 | 0.00 | 13734 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid3_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 63 / 89 | 170 / 179 | 39 / 69 | 1.51 / 0.17 | 0.16 | 285 px in the label, 0 px outside every label, reach 0 px | missed / missed / missed |
| lampmid6_ottoman_close_01 | 252 | truncated | 198 / 207 | 201 / 233 | 79 / 110 | 0.58 / 0.08 | 0.00 | 5636 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| lampmid6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 92 / 103 | 198 / 219 | 49 / 82 | 1.91 / 0.17 | 0.16 | 444 px in the label, 0 px outside every label, reach 0 px | off / off / off |
| lampwarm3_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 28 / 76 | 183 / 181 | 7 / 62 | 0.22 / 1.32 | 0.16 | 300 px in the label, 0 px outside every label, reach 0 px | missed / off / missed |
| lampwarm6_ottoman_close_01 | 252 | truncated | 205 / 211 | 206 / 233 | 24 / 84 | 0.52 / 0.06 | 0.00 | 6500 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| lampwarm6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 25 / 82 | 206 / 217 | 19 / 68 | 1.70 / 0.09 | 0.16 | 561 px in the label, 0 px outside every label, reach 0 px | off / off / missed |
| window_abpwhite_occlx_01 | 50 | occluded | 120 / 51 | 197 / 132 | 102 / 22 | 1.89 / 1.91 | 0.10 | 1103 px in the label, 0 px outside every label, reach 1 px | found / found / found |
| window_abpwhite_occlx_06 | 48 | bottom_estimated,occluded | 227 / 169 | 206 / 211 | 65 / 43 | 3.46 / 2.12 | 0.11 | 1160 px in the label, 0 px outside every label, reach 0 px | off / off / off |
| window_abpwhite_occlx_07 | 51 | bottom_estimated,occluded | 104 / 47 | 213 / 198 | 51 / 35 | 2.25 / 0.97 | 0.04 | 957 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| window_abpwhite_occlx_19 | 56 | bottom_estimated,occluded | 104 / 113 | 215 / 216 | 82 / 78 | 1.31 / 0.27 | 0.01 | 1566 px in the label, 632 px outside every label, reach 65 px | missed / missed / missed |

## B2: B, and the lower body under the orange saturation floor of 140 (14)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| campus_light_topstripe_01 | 247 | - | 206 / 82 | 218 / 123 | 133 / 51 | 0.62 / 0.12 | 0.03 | 41572 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampcool3_wood_occl_04 | 57 | bottom_estimated,no_stripe,occluded | 113 / 99 | 159 / 165 | 79 / 71 | 1.85 / 0.31 | 0.16 | 446 px in the label, 0 px outside every label, reach 26 px | found / found / missed |
| lampcool6_wood_occl_04 | 59 | bottom_estimated,no_stripe,occluded | 143 / 123 | 165 / 206 | 120 / 102 | 0.08 / 2.43 | 0.23 | 1227 px in the label, 0 px outside every label, reach 25 px | off / off / missed |
| lampmid3_ottoman_close_01 | 252 | truncated | 194 / 105 | 202 / 133 | 32 / 44 | 0.55 / 0.04 | 0.00 | 13734 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid3_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 63 / 89 | 170 / 179 | 39 / 69 | 1.51 / 0.17 | 0.16 | 285 px in the label, 0 px outside every label, reach 0 px | missed / missed / missed |
| lampmid6_ottoman_close_01 | 252 | truncated | 198 / 207 | 201 / 233 | 79 / 110 | 0.58 / 0.08 | 0.00 | 5636 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| lampmid6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 92 / 103 | 198 / 219 | 49 / 82 | 1.91 / 0.17 | 0.16 | 444 px in the label, 0 px outside every label, reach 0 px | off / off / off |
| lampwarm3_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 28 / 76 | 183 / 181 | 7 / 62 | 0.22 / 1.32 | 0.16 | 300 px in the label, 0 px outside every label, reach 0 px | missed / off / missed |
| lampwarm6_ottoman_close_01 | 252 | truncated | 205 / 211 | 206 / 233 | 24 / 84 | 0.52 / 0.06 | 0.00 | 6500 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| lampwarm6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 25 / 82 | 206 / 217 | 19 / 68 | 1.70 / 0.09 | 0.16 | 561 px in the label, 0 px outside every label, reach 0 px | off / off / missed |
| window_abpwhite_occlx_01 | 50 | occluded | 120 / 51 | 197 / 132 | 102 / 22 | 1.89 / 1.91 | 0.10 | 1103 px in the label, 0 px outside every label, reach 1 px | found / found / found |
| window_abpwhite_occlx_06 | 48 | bottom_estimated,occluded | 227 / 169 | 206 / 211 | 65 / 43 | 3.46 / 2.12 | 0.11 | 1160 px in the label, 0 px outside every label, reach 0 px | off / off / off |
| window_abpwhite_occlx_07 | 51 | bottom_estimated,occluded | 104 / 47 | 213 / 198 | 51 / 35 | 2.25 / 0.97 | 0.04 | 957 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| window_abpwhite_occlx_19 | 56 | bottom_estimated,occluded | 104 / 113 | 215 / 216 | 82 / 78 | 1.31 / 0.27 | 0.01 | 1566 px in the label, 632 px outside every label, reach 65 px | missed / missed / missed |

## C: stage 11 lopsided: the upper side at 1.15 or more, the lower side under 0.65 (13)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| lampcool3_wood_occl_02 | 43 | bottom_estimated,occluded | 138 / 115 | 195 / 167 | 129 / 128 | 1.47 / 0.28 | 0.16 | 74 px in the label, 0 px outside every label, reach 18 px | missed / found / found |
| lampcool3_wood_occl_04 | 57 | bottom_estimated,no_stripe,occluded | 113 / 99 | 159 / 165 | 79 / 71 | 1.85 / 0.31 | 0.16 | 446 px in the label, 0 px outside every label, reach 26 px | found / found / missed |
| lampcool6_wood_occl_02 | 43 | bottom_estimated,occluded | 145 / 156 | 209 / 214 | 165 / 167 | 2.11 / 0.37 | 0.16 | 501 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid3_wood_occl_02 | 43 | bottom_estimated,occluded | 135 / 130 | 184 / 184 | 86 / 118 | 1.26 / 0.27 | 0.16 | 215 px in the label, 0 px outside every label, reach 0 px | found / found / missed |
| lampmid3_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 63 / 89 | 170 / 179 | 39 / 69 | 1.51 / 0.17 | 0.16 | 285 px in the label, 0 px outside every label, reach 0 px | missed / missed / missed |
| lampmid6_wood_occl_02 | 43 | bottom_estimated,occluded | 174 / 167 | 211 / 221 | 97 / 141 | 1.64 / 0.33 | 0.16 | 351 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 92 / 103 | 198 / 219 | 49 / 82 | 1.91 / 0.17 | 0.16 | 444 px in the label, 0 px outside every label, reach 0 px | off / off / off |
| lampwarm3_wood_occl_02 | 43 | bottom_estimated,occluded | 161 / 132 | 199 / 183 | 55 / 106 | 1.30 / 0.35 | 0.16 | 83 px in the label, 0 px outside every label, reach 0 px | missed / missed / missed |
| lampwarm6_wood_occl_02 | 43 | bottom_estimated,occluded | 185 / 170 | 214 / 222 | 55 / 116 | 1.41 / 0.37 | 0.16 | 562 px in the label, 1034 px outside every label, reach 66 px | off / found / found |
| lampwarm6_wood_occl_04 | 60 | bottom_estimated,no_stripe,occluded | 25 / 82 | 206 / 217 | 19 / 68 | 1.70 / 0.09 | 0.16 | 561 px in the label, 0 px outside every label, reach 0 px | off / off / missed |
| window_abpwhite_occlx_11 | 48 | bottom_estimated,occluded | 180 / 135 | 201 / 194 | 232 / 153 | 3.12 / 0.00 | 0.03 | 2293 px in the label, 0 px outside every label, reach 61 px, piece too wide | found / found / found |
| window_abpwhite_occlx_19 | 56 | bottom_estimated,occluded | 104 / 113 | 215 / 216 | 82 / 78 | 1.31 / 0.27 | 0.01 | 1566 px in the label, 632 px outside every label, reach 65 px | missed / missed / missed |
| window_light_occl_02 | 46 | bottom_estimated,occluded | 228 / 111 | 221 / 177 | 229 / 150 | 3.60 / 0.26 | 0.11 | 1595 px in the label, 0 px outside every label, reach 72 px, piece too wide | found / found / found |

## D: one blob with something that is no labelled barrel: 300 px or more of the blob outside every label box, at least half as many as inside this label, reaching 0.3 widths beyond it (15)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| campus_light_room_03 | 37 | - | 209 / 84 | 216 / 143 | 201 / 122 | 2.63 / 2.30 | 0.07 | 1057 px in the label, 542 px outside every label, reach 34 px | found / found / found |
| lampwarm6_bathtile_core_01 | 47 | - | 44 / 53 | 221 / 214 | 223 / 174 | 1.67 / 1.71 | 0.01 | 1013 px in the label, 8848 px outside every label, reach 170 px | found / found / found |
| lampwarm6_bathtile_core_01 | 30 | - | 69 / 57 | 223 / 208 | 224 / 177 | 1.51 / 1.57 | 0.08 | 771 px in the label, 8848 px outside every label, reach 275 px | found / found / found |
| lampwarm6_glass_clutter_01 | 59 | - | 214 / 84 | 220 / 167 | 223 / 142 | 3.24 / 3.25 | 0.03 | 2688 px in the label, 1546 px outside every label, reach 61 px, piece too wide | found / found / found |
| overheaddim_palewood_core_01 | 82 | - | 231 / 129 | 220 / 215 | 228 / 177 | 3.74 / 3.86 | 0.02 | 5010 px in the label, 2537 px outside every label, reach 63 px | found / found / found |
| overheaddim_palewood_edge_01 | 62 | - | 228 / 142 | 217 / 222 | 225 / 193 | 3.66 / 3.84 | 0.01 | 3231 px in the label, 6654 px outside every label, reach 126 px, piece too wide | found / found / found |
| window_black_touch_02 | 70 | - | 156 / 226 | 95 / 246 | 167 / 236 | 1.20 / 1.44 | 0.01 | 949 px in the label, 837 px outside every label, reach 67 px | found / found / found |
| lampmid3_ottoman_clutter_01 | 72 | bottom_estimated,occluded | 0 / 20 | 188 / 54 | 143 / 57 | 0.50 / 0.33 | 0.03 | 730 px in the label, 450 px outside every label, reach 24 px | missed / missed / missed |
| lampmid6_ottoman_clutter_01 | 72 | bottom_estimated,occluded | 77 / 73 | 207 / 157 | 172 / 162 | 1.70 / 1.37 | 0.03 | 1007 px in the label, 987 px outside every label, reach 44 px | found / found / found |
| lampwarm3_wood_clutter_01 | 44 | occluded | 134 / 97 | 191 / 178 | 188 / 132 | 1.27 / 1.27 | 0.13 | 543 px in the label, 789 px outside every label, reach 53 px | found / found / found |
| lampwarm6_bathtile_occl_02 | 30 | occluded | 210 / 142 | 187 / 162 | 214 / 182 | 0.68 / 0.92 | 0.25 | 525 px in the label, 9811 px outside every label, reach 202 px | missed / missed / missed |
| lampwarm6_ottoman_clutter_01 | 72 | bottom_estimated,occluded | 51 / 60 | 207 / 153 | 193 / 161 | 1.48 / 1.28 | 0.03 | 920 px in the label, 1923 px outside every label, reach 95 px | found / found / found |
| lampwarm6_wood_clutter_01 | 44 | occluded | 188 / 141 | 213 / 223 | 209 / 185 | 1.44 / 1.44 | 0.13 | 1070 px in the label, 1244 px outside every label, reach 55 px | missed / missed / found |
| lampwarm6_wood_occl_02 | 43 | bottom_estimated,occluded | 185 / 170 | 214 / 222 | 55 / 116 | 1.41 / 0.37 | 0.16 | 562 px in the label, 1034 px outside every label, reach 66 px | off / found / found |
| window_black_clutter_02 | 110 | truncated | 163 / 232 | 144 / 247 | 139 / 243 | 1.46 / 1.77 | 0.11 | 1772 px in the label, 1228 px outside every label, reach 50 px, piece too wide | off / off / found |

What the other thing is. Two frames were looked at by eye: at the bath floor under the warm lamp the wooden door behind the floor paints orange and joins the far barrels (`lampwarm6_bathtile_core_01`); on the black table the barrels' own reflections join them (`window_black_touch_02`). The rest, from their blob boxes and scene tags: the pale wood table, and jars, packs or a tin beside a barrel in the clutter and hidden-barrel scenes. None is a hand, and none sits above a near barrel.

## E: near and whole: 120 px wide or more, no occluded, truncated, held or no-stripe flag (7)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| campus_light_close_01 | 148 | - | 173 / 80 | 221 / 134 | 205 / 133 | 2.63 / 2.23 | 0.04 | 19627 px in the label, 0 px outside every label, reach 1 px | found / found / found |
| campus_light_top_01 | 333 | - | 216 / 159 | 217 / 171 | 216 / 139 | 0.14 / 0.11 | 0.20 | 52277 px in the label, 0 px outside every label, reach 2 px | found / found / found |
| campus_light_topstripe_01 | 247 | - | 206 / 82 | 218 / 123 | 133 / 51 | 0.62 / 0.12 | 0.03 | 41572 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampcool6_ottoman_core_01 | 125 | - | 197 / 94 | 208 / 152 | 213 / 102 | 2.66 / 2.49 | 0.05 | 3288 px in the label, 0 px outside every label, reach 3 px | found / found / found |
| lampmid3_ottoman_core_01 | 125 | - | 0 / 18 | 215 / 64 | 185 / 39 | 0.03 / 0.03 | 0.05 | 3185 px in the label, 0 px outside every label, reach 0 px | missed / missed / missed |
| lampmid6_ottoman_core_01 | 125 | - | 145 / 80 | 211 / 168 | 216 / 121 | 2.17 / 2.14 | 0.05 | 2122 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampwarm6_ottoman_core_01 | 125 | - | 63 / 53 | 210 / 162 | 218 / 120 | 1.74 / 1.70 | 0.05 | 2709 px in the label, 0 px outside every label, reach 2 px | missed / found / found |

## F: the geometry misfits a whole barrel: top and bottom together off by 8 % of the height or more (15)

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| campus_light_core_01 | 32 | - | 179 / 184 | 192 / 224 | 207 / 226 | 2.47 / 2.30 | 0.10 | 689 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| campus_light_far_01 | 35 | - | 185 / 130 | 207 / 195 | 207 / 186 | 2.58 / 2.30 | 0.11 | 1098 px in the label, 0 px outside every label, reach 1 px | found / found / found |
| campus_light_top_01 | 333 | - | 216 / 159 | 217 / 171 | 216 / 139 | 0.14 / 0.11 | 0.20 | 52277 px in the label, 0 px outside every label, reach 2 px | found / found / found |
| lampcool6_bathtile_clutter_01 | 32 | - | 144 / 74 | 214 / 186 | 219 / 138 | 2.29 / 2.22 | 0.10 | 633 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampcool6_glass_clutter_01 | 28 | - | 227 / 134 | 206 / 198 | 214 / 168 | 3.11 / 3.18 | 0.09 | 719 px in the label, 7 px outside every label, reach 6 px | found / found / found |
| lampmid3_bathtile_clutter_01 | 32 | - | 43 / 56 | 214 / 197 | 215 / 152 | 1.65 / 1.57 | 0.10 | 316 px in the label, 1 px outside every label, reach 4 px | found / found / found |
| lampmid3_glass_clutter_01 | 28 | - | 224 / 134 | 204 / 197 | 215 / 166 | 3.05 / 3.19 | 0.09 | 719 px in the label, 7 px outside every label, reach 7 px | found / found / found |
| lampmid6_bathtile_clutter_01 | 32 | - | 61 / 60 | 220 / 203 | 224 / 164 | 1.90 / 1.86 | 0.10 | 316 px in the label, 13 px outside every label, reach 10 px | found / found / found |
| lampmid6_glass_clutter_01 | 28 | - | 210 / 126 | 209 / 202 | 220 / 174 | 2.88 / 2.99 | 0.09 | 739 px in the label, 2 px outside every label, reach 5 px | found / found / found |
| lampwarm6_bathtile_clutter_01 | 32 | - | 72 / 53 | 218 / 208 | 224 / 171 | 1.44 / 1.43 | 0.10 | 349 px in the label, 126 px outside every label, reach 25 px | found / found / found |
| lampwarm6_glass_clutter_01 | 28 | - | 203 / 126 | 210 / 208 | 218 / 178 | 2.76 / 2.93 | 0.09 | 727 px in the label, 10 px outside every label, reach 7 px | found / found / found |
| window_black_clutter_02 | 30 | - | 81 / 244 | 24 / 255 | 96 / 251 | 0.04 / 0.11 | 0.11 | - | missed / missed / missed |
| window_glass_clutter_01 | 28 | - | 224 / 152 | 203 / 208 | 203 / 176 | 3.03 / 3.05 | 0.09 | 642 px in the label, 7 px outside every label, reach 7 px | found / found / found |
| window_light_core_03 | 29 | - | 220 / 151 | 205 / 200 | 227 / 186 | 3.06 / 2.99 | 0.15 | 689 px in the label, 8 px outside every label, reach 5 px | found / found / found |
| window_light_far_02 | 30 | - | 225 / 144 | 208 / 184 | 226 / 176 | 3.01 / 3.00 | 0.09 | 688 px in the label, 4 px outside every label, reach 5 px | found / found / found |

Blue barrels with signature D: 16: campus_light_far_01; lampcool6_bathtile_clutter_01; lampcool6_glass_clutter_01; lampmid3_glass_clutter_01; lampmid6_glass_clutter_01; lampmid6_wood_occl_01; lampwarm3_wood_occl_01; lampwarm6_glass_clutter_01; lampwarm6_wood_occl_01; overheaddim_palewood_clutter_01; window_abpwhite_occlx_13; window_abpwhite_occlx_18; window_black_clutter_02; window_glass_clutter_01; window_light_far_02.

## Every orange barrel 120 px wide or more (26), whole or cut

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| window_black_held_01 | 431 | held,truncated | - / - | 198 / 147 | - / - | cut | 0.48 | 15805 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| campus_light_top_01 | 333 | - | 216 / 159 | 217 / 171 | 216 / 139 | 0.14 / 0.11 | 0.20 | 52277 px in the label, 0 px outside every label, reach 2 px | found / found / found |
| window_light_top_01 | 289 | bottom_estimated,no_stripe,truncated | - / - | 217 / 147 | - / - | cut | 0.25 | 54315 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| both_abpgray_close_01 | 278 | truncated | 216 / 143 | 226 / 202 | - / - | cut | 0.19 | 53732 px in the label, 0 px outside every label, reach 1 px | found / found / found |
| overheaddim_palewood_close_01 | 275 | truncated | 162 / 119 | 211 / 195 | - / - | cut | 0.13 | 51494 px in the label, 0 px outside every label, reach 2 px | found / found / found |
| lampcool6_glass_close_01 | 274 | truncated | 178 / 95 | 209 / 149 | - / - | cut | 0.19 | 51277 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid3_glass_close_01 | 274 | truncated | 179 / 103 | 209 / 155 | - / - | cut | 0.19 | 52619 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid6_glass_close_01 | 274 | truncated | 180 / 109 | 213 / 158 | - / - | cut | 0.19 | 53146 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampwarm6_glass_close_01 | 274 | truncated | 195 / 110 | 219 / 160 | - / - | cut | 0.19 | 53587 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| window_glass_close_01 | 274 | truncated | 187 / 92 | 215 / 148 | - / - | cut | 0.19 | 50959 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampcool6_bathtile_close_01 | 273 | truncated | 213 / 119 | 218 / 183 | - / - | cut | 0.11 | 47857 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid3_bathtile_close_01 | 273 | truncated | 215 / 132 | 217 / 189 | - / - | cut | 0.11 | 29119 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid6_bathtile_close_01 | 273 | truncated | 222 / 136 | 221 / 199 | - / - | cut | 0.11 | 52813 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampwarm6_bathtile_close_01 | 273 | truncated | 221 / 147 | 221 / 206 | - / - | cut | 0.11 | 53429 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| window_black_close_02 | 272 | truncated | 186 / 117 | 206 / 159 | - / - | cut | 0.14 | 25172 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| window_light_topstripe_01 | 253 | bottom_estimated,truncated | 179 / 96 | 219 / 150 | - / - | cut | 0.10 | 44967 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampcool6_ottoman_close_01 | 252 | truncated | 201 / 189 | 203 / 229 | 143 / 131 | 0.67 / 0.09 | 0.00 | 4459 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| lampmid3_ottoman_close_01 | 252 | truncated | 194 / 105 | 202 / 133 | 32 / 44 | 0.55 / 0.04 | 0.00 | 13734 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampmid6_ottoman_close_01 | 252 | truncated | 198 / 207 | 201 / 233 | 79 / 110 | 0.58 / 0.08 | 0.00 | 5636 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| lampwarm6_ottoman_close_01 | 252 | truncated | 205 / 211 | 206 / 233 | 24 / 84 | 0.52 / 0.06 | 0.00 | 6500 px in the label, 0 px outside every label, reach 0 px | missed / found / found |
| campus_light_topstripe_01 | 247 | - | 206 / 82 | 218 / 123 | 133 / 51 | 0.62 / 0.12 | 0.03 | 41572 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| campus_light_close_01 | 148 | - | 173 / 80 | 221 / 134 | 205 / 133 | 2.63 / 2.23 | 0.04 | 19627 px in the label, 0 px outside every label, reach 1 px | found / found / found |
| lampcool6_ottoman_core_01 | 125 | - | 197 / 94 | 208 / 152 | 213 / 102 | 2.66 / 2.49 | 0.05 | 3288 px in the label, 0 px outside every label, reach 3 px | found / found / found |
| lampmid3_ottoman_core_01 | 125 | - | 0 / 18 | 215 / 64 | 185 / 39 | 0.03 / 0.03 | 0.05 | 3185 px in the label, 0 px outside every label, reach 0 px | missed / missed / missed |
| lampmid6_ottoman_core_01 | 125 | - | 145 / 80 | 211 / 168 | 216 / 121 | 2.17 / 2.14 | 0.05 | 2122 px in the label, 0 px outside every label, reach 0 px | found / found / found |
| lampwarm6_ottoman_core_01 | 125 | - | 63 / 53 | 210 / 162 | 218 / 120 | 1.74 / 1.70 | 0.05 | 2709 px in the label, 0 px outside every label, reach 2 px | missed / found / found |

## The one `hand` frame

| frame | width | label flags | stripe: saturation / brightness | upper body | lower body | stage 11: upper / lower side | geometry misfit | the blob it sits in | Current / No-correction / With-correction |
|---|---|---|---|---|---|---|---|---|---|
| campus_light_hand_02 | 58 | - | 231 / 99 | 220 / 165 | 222 / 142 | 3.40 / 3.48 | 0.02 | 3025 px in the label, 1020 px outside every label, reach 32 px | found / found / found |

The hand lies beside the orange barrel and touches it, in daylight on the white table. The fixed colors paint part of it and it is one blob with the barrel: 3025 px of the blob in the label box, 1020 px outside every label box, reaching 32 px beyond the box. It is under the cut-off of D (fewer pixels outside than half of those inside). The barrel's stripe is plain blue with both sides far over the floor, so the stripe route boxes it in every version: the frame holds a hand, not Dave's case.

## G: near whole barrels (100 px or wider, both colors): where the picture has the stripe, and where the geometry puts it

The stripe's rows are read off the picture (`stripe_seen`: the middle columns of the label box, the rows on the stripe's side of the channel). In brackets: predicted minus seen (rows), or predicted minus the label box.

| barrel | box | stripe seen, rows | stripe middle from the box's top row | from its bottom row | from its width | from the seen stripe's middle: top | bottom | width |
|---|---|---|---|---|---|---|---|---|
| Dave's robot_snap2, blue (by eye), blue | (18, 198, 205, 395) | 312 to 344 | 330 (+2) | 343 (+15) | 345 (+17) | 197 (-1) | 379 (-16) | 175 (-12) |
| Dave's robot_snap2, orange (by eye), orange | (228, 198, 408, 410) | 332 to 371 | 330 (-22) | 358 (+6) | 335 (-17) | 206 (+8) | 403 (-7) | 191 (+11) |
| both_abpgray_core_01, blue | (233, 165, 353, 299) | 238 to 265 | 248 (-4) | 254 (+3) | 249 (-3) | 167 (+2) | 296 (-3) | 122 (+2) |
| campus_light_close_01, orange | (252, 182, 400, 357) | 282 to 313 | 288 (-9) | 307 (+9) | 289 (-9) | 186 (+4) | 347 (-10) | 154 (+6) |
| campus_light_core_01, blue | (90, 161, 208, 286) | 226 to 249 | 238 (+1) | 243 (+5) | 246 (+8) | 161 (-0) | 280 (-6) | 112 (-6) |
| campus_light_held_01 | | no stripe read | | | | | | |
| campus_light_plain_01, blue | (62, 149, 166, 255) | 200 to 221 | 212 (+1) | 216 (+6) | 226 (+15) | 148 (-1) | 248 (-7) | 93 (-11) |
| campus_light_plain_01, orange | (498, 145, 603, 243) | 192 to 211 | 203 (+2) | 206 (+5) | 227 (+26) | 144 (-1) | 237 (-6) | 87 (-18) |
| campus_light_top_01 | | no stripe read | | | | | | |
| campus_light_topstripe_01, orange | (221, 238, 468, 477) | 456 to 477 | 449 (-18) | 426 (-41) | 430 (-36) | 243 (+5) | 515 (+38) | 272 (+25) |
| lampcool3_wood_clutter_01, orange | (35, 154, 144, 259) | 205 to 227 | 223 (+7) | 220 (+4) | 233 (+17) | 151 (-3) | 255 (-4) | 97 (-12) |
| lampcool6_ottoman_core_01, orange | (155, 166, 280, 311) | 245 to 271 | 250 (-8) | 265 (+7) | 256 (-2) | 169 (+3) | 303 (-8) | 126 (+1) |
| lampcool6_wood_clutter_01, orange | (35, 154, 144, 259) | 206 to 226 | 223 (+7) | 220 (+4) | 233 (+17) | 151 (-3) | 255 (-4) | 97 (-12) |
| lampmid3_ottoman_core_01, orange | (155, 166, 280, 311) | 243 to 274 | 250 (-9) | 265 (+6) | 256 (-3) | 170 (+4) | 304 (-7) | 127 (+2) |
| lampmid3_wood_clutter_01, orange | (35, 154, 144, 259) | 206 to 226 | 223 (+7) | 220 (+4) | 233 (+17) | 151 (-3) | 255 (-4) | 97 (-12) |
| lampmid6_ottoman_core_01, orange | (155, 166, 280, 311) | 245 to 270 | 250 (-8) | 265 (+7) | 256 (-2) | 169 (+3) | 302 (-9) | 126 (+1) |
| lampmid6_wood_clutter_01, orange | (35, 154, 144, 259) | 206 to 226 | 223 (+7) | 220 (+4) | 233 (+17) | 151 (-3) | 255 (-4) | 97 (-12) |
| lampwarm3_wood_clutter_01, orange | (35, 154, 144, 259) | 206 to 226 | 223 (+7) | 220 (+4) | 233 (+17) | 151 (-3) | 255 (-4) | 97 (-12) |
| lampwarm6_ottoman_core_01, orange | (155, 166, 280, 311) | 245 to 272 | 250 (-9) | 265 (+6) | 256 (-3) | 170 (+4) | 304 (-7) | 127 (+2) |
| lampwarm6_wood_clutter_01, orange | (35, 154, 144, 259) | 206 to 226 | 223 (+7) | 220 (+4) | 233 (+17) | 151 (-3) | 255 (-4) | 97 (-12) |
| window_black_occl_02, blue | (269, 156, 378, 273) | 215 to 240 | 227 (-0) | 232 (+4) | 233 (+6) | 156 (+0) | 268 (-5) | 105 (-4) |
| window_black_occl_03, blue | (270, 157, 376, 275) | 215 to 240 | 229 (+2) | 233 (+6) | 229 (+1) | 156 (-1) | 268 (-7) | 105 (-1) |
| window_black_occl_04, blue | (269, 156, 377, 273) | 216 to 240 | 227 (-1) | 232 (+4) | 232 (+4) | 156 (+0) | 269 (-4) | 105 (-3) |

Train barrels in this table: 19. Stripe middle from the top row minus seen: median +1 rows, from -18 to +7; 15 rows or more off: 1.
