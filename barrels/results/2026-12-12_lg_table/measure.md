# L-g step 2: the table reader, measured (nothing judged)

Train frames only: 261 frames, 231 with brightness 1 left out (every total below is on those 231).
The reader: `tablerow.read`, the bottom 96 rows with every box masked out and a close-up's columns taken out of the
whole band; ok when a quarter of the band is left. Truth (for measuring only): the same rules with the label boxes.
Stored boxes checked against a fresh run on six frames: {'today': True, 'C1s': True, 'N10S1': True}.

## 2a. Is the reader right?

WRONG = the reader says ok and the truth is not ok, or the two colors differ by more than 0.10 in (log R/G, log B/G),
or by more than 15 in saturation. LOST = the truth is ok and the reader is not.

| boxes from | frames | reader ok | truth ok | WRONG | WRONG of ok | LOST | color distance median / 90th / max | saturation diff median / max | brightness diff median / max | causes of WRONG | ms per read |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | 231 | 231 | 221 | 23 | 10.0 % | 0 | 0.000 / 0.054 / 0.481 | 0.0 / 49.0 | 0.0 / 100.0 | closeup_missed 23 | 23.39 |
| b10 | 231 | 227 | 221 | 8 | 3.5 % | 2 | 0.000 / 0.000 / 0.083 | 0.0 / 8.0 | 0.0 / 10.0 | closeup_missed 6, other 1, barrel_part 1 | 22.76 |
| today | 231 | 227 | 221 | 8 | 3.5 % | 2 | 0.000 / 0.000 / 0.083 | 0.0 / 8.0 | 0.0 / 10.0 | closeup_missed 6, other 1, barrel_part 1 | 23.03 |
| C1s | 231 | 227 | 221 | 8 | 3.5 % | 2 | 0.000 / 0.000 / 0.083 | 0.0 / 8.0 | 0.0 / 10.0 | closeup_missed 6, other 1, barrel_part 1 | 22.58 |
| N10S1 | 231 | 222 | 221 | 1 | 0.5 % | 0 | 0.000 / 0.000 / 0.083 | 0.0 / 8.0 | 0.0 / 4.0 | other 1 | 22.60 |
| b10c | 231 | 224 | 221 | 3 | 1.3 % | 0 | 0.000 / 0.000 / 0.070 | 0.0 / 13.0 | 0.0 / 3.0 | closeup_missed 2, other 1 | 23.44 |

`none` = no boxes at all (the v1 prior's reading). `b10` = stages 1 to 10 on the fixed colors. `b10c` = the same on the
corrected picture, read on the corrected picture (what a switch inside N10S1's color step has).

**The stop condition (PREREG 2a):** WRONG on more than 5 % of the frames where the reader says ok, or (use 1) ok on under half of the frames.

- `b10` (use 1, family C): wrong 3.5 % of ok, ok on 98 % of frames: **go on**.
- `b10c` (use 1, family N): wrong 1.3 % of ok, ok on 97 % of frames: **go on**.
- `C1s` (use 2 on C1s): wrong 3.5 % of ok, ok on 98 % of frames: **go on**.
- `N10S1` (use 2 on N10S1): wrong 0.5 % of ok, ok on 96 % of frames: **go on**.

### By place (frames / reader ok / WRONG / LOST)

| place | frames | frames with a close-up label | truth ok | none | b10 | today | C1s | N10S1 | b10c |
|---|---|---|---|---|---|---|---|---|---|
| abp_gray | 8 | 2 | 7 | 8 / 2 / 0 | 7 / 0 / 0 | 7 / 0 / 0 | 7 / 0 / 0 | 7 / 0 / 0 | 7 / 0 / 0 |
| abp_white | 17 | 0 | 17 | 17 / 0 / 0 | 17 / 0 / 0 | 17 / 0 / 0 | 17 / 0 / 0 | 17 / 0 / 0 | 17 / 0 / 0 |
| campus_study | 21 | 3 | 19 | 21 / 3 / 0 | 20 / 1 / 0 | 20 / 1 / 0 | 20 / 1 / 0 | 20 / 1 / 0 | 20 / 1 / 0 |
| home_bathtile | 28 | 4 | 28 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 |
| home_black | 10 | 2 | 9 | 10 / 2 / 0 | 10 / 1 / 0 | 10 / 1 / 0 | 10 / 1 / 0 | 9 / 0 / 0 | 10 / 1 / 0 |
| home_glass | 36 | 5 | 36 | 36 / 2 / 0 | 36 / 0 / 0 | 36 / 0 / 0 | 36 / 0 / 0 | 36 / 0 / 0 | 36 / 0 / 0 |
| home_ottoman | 28 | 4 | 28 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 | 28 / 0 / 0 |
| home_white | 16 | 2 | 16 | 16 / 2 / 0 | 16 / 0 / 0 | 16 / 0 / 0 | 16 / 0 / 0 | 16 / 0 / 0 | 16 / 0 / 0 |
| home_wooddesk | 60 | 12 | 54 | 60 / 11 / 0 | 59 / 6 / 1 | 59 / 6 / 1 | 59 / 6 / 1 | 54 / 0 / 0 | 55 / 1 / 0 |
| uc_palewood | 7 | 1 | 7 | 7 / 1 / 0 | 6 / 0 / 1 | 6 / 0 / 1 | 6 / 0 / 1 | 7 / 0 / 0 | 7 / 0 / 0 |

### Every WRONG reading

| frame | boxes from | cause | band left: reader / truth | close-ups: reader / labels | color distance | saturation: reader / truth | brightness: reader / truth |
|---|---|---|---|---|---|---|---|
| 4A8B_both_abpgray_close_01 | none | closeup_missed | 1.0 / 0.347 | 0 / 1 | 0.481 | 85 / 36 | 133 / 86 |
| 4A8B_both_abpgray_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.754 | 164 / 48 | 163 / 59 |
| 4A8B_campus_light_held_01 | none | closeup_missed | 1.0 / 0.037 | 0 / 1 | 0.948 | 193 / 29 | 133 / 145 |
| 4A8B_campus_light_top_01 | none | closeup_missed | 1.0 / 0.217 | 0 / 1 | 0.488 | 76 / 37 | 159 / 172 |
| 4A8B_campus_light_top_01 | b10 | other | 0.269 / 0.217 | 1 / 1 | 0.011 | 36 / 37 | 170 / 172 |
| 4A8B_campus_light_top_01 | today | other | 0.269 / 0.217 | 1 / 1 | 0.011 | 36 / 37 | 170 / 172 |
| 4A8B_campus_light_top_01 | C1s | other | 0.269 / 0.217 | 1 / 1 | 0.011 | 36 / 37 | 170 / 172 |
| 4A8B_campus_light_top_01 | N10S1 | other | 0.278 / 0.217 | 1 / 1 | 0.011 | 35 / 37 | 170 / 172 |
| 4A8B_campus_light_top_01 | b10c | other | 0.278 / 0.217 | 1 / 1 | 0.011 | 44 / 45 | 170 / 172 |
| 4A8B_campus_light_topstripe_01 | none | closeup_missed | 1.0 / 0.42 | 0 / 1 | 0.200 | 38 / 35 | 94 / 194 |
| 4A8B_lampcool3_wood_close_01 | none | closeup_missed | 1.0 / 0.414 | 0 / 1 | 0.047 | 55 / 39 | 97 / 111 |
| 4A8B_lampcool3_wood_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.782 | 146 / 114 | 126 / 109 |
| 4A8B_lampcool3_wood_held_01 | b10 | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.782 | 146 / 114 | 126 / 109 |
| 4A8B_lampcool3_wood_held_01 | today | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.782 | 146 / 114 | 126 / 109 |
| 4A8B_lampcool3_wood_held_01 | C1s | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.782 | 146 / 114 | 126 / 109 |
| 4A8B_lampcool6_wood_close_01 | none | closeup_missed | 1.0 / 0.414 | 0 / 1 | 0.064 | 63 / 32 | 148 / 163 |
| 4A8B_lampcool6_wood_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.989 | 172 / 124 | 183 / 154 |
| 4A8B_lampcool6_wood_held_01 | b10 | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.989 | 172 / 124 | 183 / 154 |
| 4A8B_lampcool6_wood_held_01 | today | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.989 | 172 / 124 | 183 / 154 |
| 4A8B_lampcool6_wood_held_01 | C1s | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.989 | 172 / 124 | 183 / 154 |
| 4A8B_lampmid3_wood_close_01 | none | closeup_missed | 1.0 / 0.414 | 0 / 1 | 0.111 | 106 / 105 | 115 / 129 |
| 4A8B_lampmid3_wood_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.644 | 114 / 137 | 122 / 129 |
| 4A8B_lampmid3_wood_held_01 | b10 | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.644 | 114 / 137 | 122 / 129 |
| 4A8B_lampmid3_wood_held_01 | today | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.644 | 114 / 137 | 122 / 129 |
| 4A8B_lampmid3_wood_held_01 | C1s | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.644 | 114 / 137 | 122 / 129 |
| 4A8B_lampmid6_wood_close_01 | none | closeup_missed | 1.0 / 0.414 | 0 / 1 | 0.077 | 134 / 115 | 167 / 187 |
| 4A8B_lampmid6_wood_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.829 | 140 / 153 | 169 / 177 |
| 4A8B_lampmid6_wood_held_01 | b10 | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.829 | 140 / 153 | 169 / 177 |
| 4A8B_lampmid6_wood_held_01 | today | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.829 | 140 / 153 | 169 / 177 |
| 4A8B_lampmid6_wood_held_01 | C1s | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.829 | 140 / 153 | 169 / 177 |
| 4A8B_lampwarm3_wood_close_01 | none | closeup_missed | 1.0 / 0.414 | 0 / 1 | 0.112 | 136 / 138 | 120 / 133 |
| 4A8B_lampwarm3_wood_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.568 | 52 / 161 | 100 / 131 |
| 4A8B_lampwarm3_wood_held_01 | b10 | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.568 | 52 / 161 | 100 / 131 |
| 4A8B_lampwarm3_wood_held_01 | today | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.568 | 52 / 161 | 100 / 131 |
| 4A8B_lampwarm3_wood_held_01 | C1s | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.568 | 52 / 161 | 100 / 131 |
| 4A8B_lampwarm3_wood_held_01 | b10c | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.579 | 112 / 112 | 125 / 120 |
| 4A8B_lampwarm6_glass_close_01 | none | closeup_missed | 1.0 / 0.356 | 0 / 1 | 0.088 | 59 / 18 | 165 / 167 |
| 4A8B_lampwarm6_wood_held_01 | none | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.846 | 85 / 189 | 132 / 179 |
| 4A8B_lampwarm6_wood_held_01 | b10 | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.846 | 85 / 189 | 132 / 179 |
| 4A8B_lampwarm6_wood_held_01 | today | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.846 | 85 / 189 | 132 / 179 |
| 4A8B_lampwarm6_wood_held_01 | C1s | closeup_missed | 1.0 / 0.033 | 0 / 1 | 0.846 | 85 / 189 | 132 / 179 |
| 4A8B_overheaddim_palewood_close_01 | none | closeup_missed | 1.0 / 0.355 | 0 / 1 | 0.242 | 107 / 97 | 162 / 168 |
| 4A8B_window_black_close_02 | none | closeup_missed | 1.0 / 0.362 | 0 / 1 | 0.179 | 0 / 0 | 42 / 36 |
| 4A8B_window_black_held_01 | none | closeup_missed | 1.0 / 0.017 | 0 / 1 | 0.802 | 178 / 0 | 125 / 47 |
| 4A8B_window_black_held_01 | b10 | barrel_part | 0.263 / 0.017 | 1 / 1 | 0.000 | 0 / 0 | 42 / 47 |
| 4A8B_window_black_held_01 | today | barrel_part | 0.263 / 0.017 | 1 / 1 | 0.000 | 0 / 0 | 42 / 47 |
| 4A8B_window_black_held_01 | C1s | barrel_part | 0.263 / 0.017 | 1 / 1 | 0.000 | 0 / 0 | 42 / 47 |
| 4A8B_window_black_held_01 | b10c | closeup_missed | 1.0 / 0.017 | 0 / 1 | 0.798 | 168 / 28 | 118 / 50 |
| 4A8B_window_glass_close_01 | none | closeup_missed | 1.0 / 0.356 | 0 / 1 | 0.144 | 68 / 63 | 161 / 167 |
| 4A8B_window_light_top_01 | none | closeup_missed | 1.0 / 0.32 | 0 / 1 | 0.294 | 91 / 55 | 131 / 111 |
| 4A8B_window_light_topstripe_01 | none | closeup_missed | 1.0 / 0.405 | 0 / 1 | 0.105 | 79 / 63 | 119 / 116 |

### Every LOST reading (the truth is ok, the reader is not), boxes of b10, today, C1s, N10S1

| frame | boxes from | band left: reader / truth | close-ups: reader / labels | boxes |
|---|---|---|---|---|
| 4A8B_lampwarm6_wood_close_01 | b10 | 0.039 / 0.414 | 1 / 1 | 1 |
| 4A8B_lampwarm6_wood_close_01 | today | 0.039 / 0.414 | 1 / 1 | 1 |
| 4A8B_lampwarm6_wood_close_01 | C1s | 0.039 / 0.414 | 1 / 1 | 1 |
| 4A8B_overheaddim_palewood_core_01 | b10 | 0.237 / 1.0 | 1 / 0 | 5 |
| 4A8B_overheaddim_palewood_core_01 | today | 0.237 / 1.0 | 1 / 0 | 5 |
| 4A8B_overheaddim_palewood_core_01 | C1s | 0.237 / 1.0 | 1 / 0 | 5 |

## 2d. The bottom rows against the table beside a barrel (for use 2)

Per labelled barrel: `q` = log((R+8)/(B+8)). Side boxes: `bodytable.read_box` on the label box. Bottom rows: the reader
with `today`'s boxes. 'side minus bottom' pools every side box that could be read. The score is the body against the
table (0.5 is the proposer's floor); with the side boxes it is the smaller over the sides, with the bottom rows there is one table.

| place | condition | barrels | no side box | no bottom reading | side minus bottom: median / 10th / 90th | median distance | score, sides: median / share >= 0.5 | score, bottom: median / share >= 0.5 | no side box but a bottom reading |
|---|---|---|---|---|---|---|---|---|---|
| abp_gray | both_abpgray | 16 | 3 | 1 | -0.20 / -0.34 / 0.03 | 0.20 | 1.91 / 1.00 | 1.73 / 1.00 | 2 |
| abp_white | window_abpwhite | 32 | 5 | 0 | -0.14 / -0.24 / 0.01 | 0.14 | 1.85 / 0.96 | 2.03 / 0.96 | 1 |
| campus_study | campus_light | 35 | 4 | 1 | 0.04 / -0.02 / 0.08 | 0.04 | 1.42 / 0.97 | 1.50 / 1.00 | 3 |
| home_bathtile | lampcool6_bathtile | 15 | 1 | 0 | 0.16 / 0.01 / 0.34 | 0.17 | 1.29 / 0.86 | 1.38 / 1.00 | 1 |
| home_bathtile | lampmid3_bathtile | 15 | 1 | 0 | 0.20 / -0.01 / 0.35 | 0.20 | 0.83 / 0.86 | 0.94 / 1.00 | 1 |
| home_bathtile | lampmid6_bathtile | 15 | 1 | 0 | 0.16 / -0.01 / 0.31 | 0.17 | 0.84 / 0.86 | 0.97 / 0.93 | 1 |
| home_bathtile | lampwarm6_bathtile | 15 | 1 | 0 | 0.06 / -0.07 / 0.16 | 0.09 | 0.44 / 0.50 | 0.52 / 0.53 | 1 |
| home_black | window_black | 26 | 7 | 0 | 0.04 / -0.15 / 0.08 | 0.05 | 0.74 / 0.84 | 0.77 / 0.87 | 4 |
| home_glass | lampcool6_glass | 15 | 2 | 0 | 0.05 / -0.02 / 0.25 | 0.07 | 1.48 / 1.00 | 1.68 / 1.00 | 2 |
| home_glass | lampmid3_glass | 15 | 2 | 0 | 0.05 / -0.01 / 0.25 | 0.06 | 1.56 / 1.00 | 1.68 / 1.00 | 2 |
| home_glass | lampmid6_glass | 15 | 2 | 0 | 0.05 / -0.03 / 0.24 | 0.06 | 1.63 / 1.00 | 1.66 / 1.00 | 2 |
| home_glass | lampwarm6_glass | 15 | 2 | 0 | 0.06 / -0.05 / 0.26 | 0.07 | 1.52 / 1.00 | 1.57 / 1.00 | 2 |
| home_glass | window_glass | 15 | 2 | 0 | 0.09 / -0.05 / 0.25 | 0.10 | 1.55 / 1.00 | 1.67 / 1.00 | 2 |
| home_ottoman | lampcool6_ottoman | 15 | 3 | 0 | 0.00 / -0.15 / 0.11 | 0.03 | 1.03 / 1.00 | 1.11 / 1.00 | 3 |
| home_ottoman | lampmid3_ottoman | 15 | 14 | 0 | 0.00 / 0.00 / 0.00 | 0.00 | 1.35 / 1.00 | 1.12 / 0.82 | 10 |
| home_ottoman | lampmid6_ottoman | 15 | 3 | 0 | 0.05 / -0.01 / 0.28 | 0.05 | 0.83 / 0.92 | 0.99 / 0.87 | 3 |
| home_ottoman | lampwarm6_ottoman | 15 | 2 | 0 | 0.18 / 0.00 / 0.41 | 0.18 | 0.73 / 0.54 | 1.14 / 0.53 | 2 |
| home_white | window_light | 29 | 5 | 0 | -0.17 / -0.34 / -0.12 | 0.18 | 1.82 / 0.88 | 1.69 / 0.86 | 5 |
| home_wooddesk | lampcool1_wood (brightness 1: out) | 21 | 17 | 0 | 0.10 / 0.00 / 0.21 | 0.10 | 0.87 / 1.00 | 1.03 / 1.00 | 4 |
| home_wooddesk | lampcool3_wood | 21 | 3 | 0 | -0.16 / -0.33 / 0.04 | 0.16 | 0.74 / 0.78 | 0.68 / 0.76 | 3 |
| home_wooddesk | lampcool6_wood | 21 | 3 | 0 | -0.14 / -0.36 / 0.07 | 0.14 | 0.95 / 0.78 | 0.83 / 0.81 | 3 |
| home_wooddesk | lampmid1_wood (brightness 1: out) | 21 | 17 | 0 | 0.19 / 0.01 / 0.34 | 0.19 | 0.86 / 1.00 | 1.14 / 1.00 | 4 |
| home_wooddesk | lampmid3_wood | 21 | 3 | 0 | -0.16 / -0.29 / -0.01 | 0.16 | 0.58 / 0.50 | 0.48 / 0.48 | 3 |
| home_wooddesk | lampmid6_wood | 21 | 3 | 0 | -0.26 / -0.44 / -0.00 | 0.26 | 0.66 / 0.61 | 0.39 / 0.48 | 3 |
| home_wooddesk | lampwarm1_wood (brightness 1: out) | 21 | 14 | 0 | 0.32 / 0.06 / 0.56 | 0.32 | 0.62 / 0.86 | 1.16 / 1.00 | 3 |
| home_wooddesk | lampwarm3_wood | 21 | 3 | 0 | -0.26 / -0.40 / -0.06 | 0.26 | 0.51 / 0.50 | 0.33 / 0.48 | 3 |
| home_wooddesk | lampwarm6_wood | 21 | 3 | 1 | -0.09 / -0.25 / 0.04 | 0.09 | 0.46 / 0.50 | 0.22 / 0.45 | 3 |
| uc_palewood | overheaddim_palewood | 15 | 1 | 4 | -0.27 / -0.51 / 0.02 | 0.27 | 1.24 / 0.93 | 1.02 / 1.00 | 1 |
| **all, brightness 1 out** |  | 474 | 79 | 7 | -0.00 / -0.31 / 0.20 | 0.12 | 1.13 / 0.82 | 1.21 / 0.82 | 66 |

Barrels with both scores: 390. Rank correlation of the two scores: 0.92. Sides >= 0.5 and bottom < 0.5: 6; sides < 0.5 and bottom >= 0.5: 11.
