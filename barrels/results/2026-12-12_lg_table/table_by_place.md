# L-g step 2b: the table's color by place (bottom rows; measuring only)

Hue, saturation and brightness in OpenCV units (hue 0-180, the others 0-255). The barrel colors' windows: fixed orange hue
3 to 13, S at least 140; fixed blue hue 103 to 119, S at least 113; wide (N10S1's patches) orange hue 3 to 20, S at least
140; wide blue hue 95 to 119, S at least 60. Both need brightness at least 40. 'True table' = the bottom 96 rows without
the label boxes. 'Reader' = `tablerow.read` with the boxes of `today`. 'In the wide windows' = the share of the true
table's pixels the wide windows paint (orange / blue apart), on the original picture and on the corrected picture
(what N10S1's color step reads). 'Hue gap' = the distance from the table's hue to the nearer wide window (0 = inside one).
'Uneven' = the largest difference between an eighth of the band and the whole, in log color ratios.

| place | condition | frames | truth ok | true table hue | S: median (min to max) | V: median (min to max) | S spread inside a frame | hue gap | reader ok | reader hue / S / V | in the wide windows, original: median / max (orange / blue median) | corrected picture: S median, in the wide windows median / max | in the fixed windows, max | uneven, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abp_gray | both_abpgray | 8 | 7 | 174 | 77 (36 to 84) | 106 (59 to 130) | 19 | 8 | 7 | 175 / 78 / 107 | 0.000 / 0.001 (0.000 / 0.000) | 57, 0.000 / 0.001 | 0.000 | 0.19 |
| abp_white | window_abpwhite | 17 | 17 | 30 | 54 (40 to 65) | 143 (128 to 160) | 29 | 10 | 17 | 30 / 54 / 143 | 0.000 / 0.016 (0.000 / 0.000) | 46, 0.000 / 0.015 | 0.005 | 0.24 |
| campus_study | campus_light | 21 | 19 | 73 | 26 (15 to 37) | 170 (126 to 194) | 11 | 22 | 20 | 72 / 26 / 170 | 0.000 / 0.000 (0.000 / 0.000) | 17, 0.000 / 0.000 | 0.000 | 0.10 |
| home_bathtile | lampcool6_bathtile | 7 | 7 | 33 | 85 (76 to 86) | 174 (172 to 176) | 9 | 13 | 7 | 33 / 85 / 174 | 0.000 / 0.000 (0.000 / 0.000) | 47, 0.000 / 0.000 | 0.000 | 0.11 |
| home_bathtile | lampmid3_bathtile | 7 | 7 | 22 | 144 (127 to 147) | 191 (186 to 193) | 10 | 2 | 7 | 22 / 144 / 191 | 0.015 / 0.087 (0.015 / 0.000) | 86, 0.000 / 0.000 | 0.000 | 0.07 |
| home_bathtile | lampmid6_bathtile | 7 | 7 | 22 | 152 (147 to 154) | 200 (192 to 203) | 8 | 2 | 7 | 22 / 152 / 200 | 0.062 / 0.090 (0.062 / 0.000) | 90, 0.000 / 0.000 | 0.000 | 0.08 |
| home_bathtile | lampwarm6_bathtile | 7 | 7 | 21 | 200 (187 to 202) | 211 (204 to 212) | 8 | 1 | 7 | 21 / 200 / 211 | 0.465 / 0.586 (0.465 / 0.000) | 139, 0.001 / 0.001 | 0.000 | 0.19 |
| home_black | window_black | 10 | 9 | 0 | 0 (0 to 0) | 20 (17 to 47) | 0 | 3 | 10 | 0 / 0 / 20 | 0.000 / 0.000 (0.000 / 0.000) | 0, 0.000 / 0.000 | 0.000 | 0.00 |
| home_glass | lampcool6_glass | 7 | 7 | 99 | 58 (54 to 67) | 178 (175 to 181) | 9 | 0 | 7 | 99 / 58 / 178 | 0.282 / 0.745 (0.000 / 0.282) | 38, 0.000 / 0.249 | 0.000 | 0.11 |
| home_glass | lampmid3_glass | 7 | 7 | 108 | 35 (29 to 46) | 167 (162 to 172) | 10 | 0 | 7 | 108 / 35 / 167 | 0.007 / 0.154 (0.000 / 0.007) | 22, 0.000 / 0.009 | 0.000 | 0.12 |
| home_glass | lampmid6_glass | 7 | 7 | 96 | 11 (9 to 19) | 166 (162 to 169) | 8 | 0 | 7 | 96 / 11 / 166 | 0.000 / 0.000 (0.000 / 0.000) | 12, 0.000 / 0.000 | 0.000 | 0.10 |
| home_glass | lampwarm6_glass | 7 | 7 | 14 | 27 (14 to 29) | 168 (167 to 172) | 9 | 0 | 7 | 14 / 27 / 168 | 0.000 / 0.000 (0.000 / 0.000) | 14, 0.000 / 0.000 | 0.000 | 0.14 |
| home_glass | window_glass | 8 | 8 | 105 | 70 (63 to 81) | 172 (167 to 178) | 12 | 0 | 8 | 105 / 70 / 172 | 0.839 / 1.000 (0.000 / 0.839) | 48, 0.198 / 0.467 | 0.000 | 0.14 |
| home_ottoman | lampcool6_ottoman | 7 | 7 | 0 | 0 (0 to 19) | 22 (16 to 48) | 0 | 3 | 7 | 0 / 0 / 22 | 0.000 / 0.000 (0.000 / 0.000) | 8, 0.000 / 0.005 | 0.000 | 0.00 |
| home_ottoman | lampmid3_ottoman | 7 | 7 | 0 | 0 (0 to 0) | 10 (8 to 30) | 0 | 3 | 7 | 0 / 0 / 10 | 0.000 / 0.000 (0.000 / 0.000) | 22, 0.000 / 0.000 | 0.000 | 0.00 |
| home_ottoman | lampmid6_ottoman | 7 | 7 | 180 | 0 (0 to 38) | 24 (18 to 63) | 0 | 3 | 7 | 180 / 0 / 24 | 0.000 / 0.000 (0.000 / 0.000) | 36, 0.000 / 0.003 | 0.000 | 0.03 |
| home_ottoman | lampwarm6_ottoman | 7 | 7 | 14 | 0 (0 to 53) | 26 (19 to 64) | 20 | 3 | 7 | 14 / 0 / 26 | 0.001 / 0.001 (0.000 / 0.000) | 57, 0.088 / 0.282 | 0.000 | 0.06 |
| home_white | window_light | 16 | 16 | 40 | 48 (31 to 63) | 124 (111 to 137) | 14 | 20 | 16 | 40 / 48 / 124 | 0.000 / 0.000 (0.000 / 0.000) | 46, 0.000 / 0.000 | 0.000 | 0.17 |
| home_wooddesk | lampcool1_wood (brightness 1: out) | 10 | 9 | 0 | 0 (0 to 0) | 18 (12 to 20) | 0 | 3 | 10 | 0 / 0 / 18 | 0.000 / 0.000 (0.000 / 0.000) | 11, 0.000 / 0.000 | 0.000 | 0.00 |
| home_wooddesk | lampcool3_wood | 10 | 9 | 22 | 136 (39 to 153) | 122 (109 to 136) | 23 | 2 | 10 | 22 / 140 / 123 | 0.034 / 0.154 (0.034 / 0.000) | 92, 0.001 / 0.002 | 0.000 | 0.16 |
| home_wooddesk | lampcool6_wood | 10 | 9 | 23 | 152 (32 to 166) | 176 (154 to 187) | 24 | 3 | 10 | 23 / 155 / 176 | 0.031 / 0.339 (0.031 / 0.000) | 104, 0.000 / 0.004 | 0.000 | 0.20 |
| home_wooddesk | lampmid1_wood (brightness 1: out) | 10 | 9 | 0 | 0 (0 to 0) | 18 (13 to 20) | 0 | 3 | 10 | 0 / 0 / 18 | 0.000 / 0.000 (0.000 / 0.000) | 14, 0.000 / 0.000 | 0.000 | 0.00 |
| home_wooddesk | lampmid3_wood | 10 | 9 | 19 | 160 (105 to 168) | 146 (129 to 146) | 18 | 0 | 10 | 20 / 160 / 146 | 0.620 / 0.721 (0.620 / 0.000) | 116, 0.005 / 0.015 | 0.004 | 0.17 |
| home_wooddesk | lampmid6_wood | 10 | 9 | 19 | 194 (115 to 202) | 196 (177 to 204) | 16 | 0 | 10 | 19 / 194 / 196 | 0.812 / 0.947 (0.812 / 0.000) | 148, 0.084 / 0.168 | 0.010 | 0.31 |
| home_wooddesk | lampwarm1_wood (brightness 1: out) | 10 | 9 | 0 | 0 (0 to 0) | 20 (14 to 23) | 0 | 3 | 10 | 0 / 0 / 19 | 0.000 / 0.000 (0.000 / 0.000) | 18, 0.000 / 0.000 | 0.000 | 0.00 |
| home_wooddesk | lampwarm3_wood | 10 | 9 | 19 | 192 (138 to 199) | 149 (131 to 151) | 15 | 0 | 10 | 19 / 192 / 149 | 0.856 / 0.925 (0.856 / 0.000) | 147, 0.103 / 0.168 | 0.055 | 0.23 |
| home_wooddesk | lampwarm6_wood | 10 | 9 | 18 | 208 (149 to 209) | 204 (179 to 211) | 6 | 0 | 9 | 18 / 208 / 204 | 0.980 / 0.999 (0.980 / 0.000) | 158, 0.382 / 0.628 | 0.050 | 0.13 |
| uc_palewood | overheaddim_palewood | 7 | 7 | 10 | 120 (97 to 136) | 136 (119 to 168) | 20 | 0 | 6 | 10 / 120 / 139 | 0.157 / 0.430 (0.157 / 0.000) | 94, 0.038 / 0.107 | 0.308 | 0.11 |
