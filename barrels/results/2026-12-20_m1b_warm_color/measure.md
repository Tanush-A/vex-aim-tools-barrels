# M1b step 1: where barrel paint and everything else sit in color, and how well each way separates them

Made by `experiments/2026-12-20_m1b_warm_color/tables.py` from the pixel table of `pixels.py`. Measuring only: no detector was changed, nothing was judged.
231 in-scope train frames (brightness 1 out), 474 labelled barrels. Hue 0 to 180 (orange's wrap undone: 178 reads -2), saturation and brightness 0 to 255, q = log((R + 8) / (B + 8)).
Barrel parts are the middle 60 % of a PLAIN barrel's box, rows from the label box and the camera geometry. "Off the barrels" = below row 50 and off every label box
(each grown a quarter width at the sides and above, half a height below), read on every fourth pixel both ways (counts are times 16): above the bottom 96 rows (walls, jars, tiles, far table) and inside them (the table).

## 1. The light, read from the frame, by set (median over the set's frames)

`above row 50` = (R - B) / (R + G + B) of the brightest 20 % of rows 0 to 49; `whole picture` = of the brightest 5 % of the picture; `reading` = the smaller of the two (what rule 1 uses);
`correction's own` = log(mean red / mean blue) of the readable pixels, what the picture correction K removes half of.

| set | frames | above row 50 | whole picture | reading: min / median / max | correction's own | table from the bottom rows, hue / S / V |
|---|---|---|---|---|---|---|
| lampwarm3_wood | 10 | 0.17 | 0.19 | 0.07 / 0.17 / 0.18 | 1.05 | 19 / 192 / 149 |
| lampwarm6_bathtile | 7 | 0.34 | 0.39 | 0.33 / 0.34 / 0.35 | 1.51 | 21 / 200 / 211 |
| lampwarm6_glass | 7 | 0.00 | 0.05 | -0.02 / 0.00 / 0.09 | 0.14 | 14 / 27 / 168 |
| lampwarm6_ottoman | 7 | 0.26 | 0.28 | 0.20 / 0.26 / 0.27 | 0.59 | 14 / 0 / 26 |
| lampwarm6_wood | 10 | 0.25 | 0.28 | 0.08 / 0.25 / 0.26 | 1.43 | 17 / 207 / 203 |
| lampmid3_bathtile | 7 | 0.21 | 0.23 | 0.18 / 0.21 / 0.22 | 0.84 | 22 / 144 / 191 |
| lampmid3_glass | 7 | -0.04 | -0.03 | -0.05 / -0.04 / -0.04 | -0.11 | 108 / 35 / 167 |
| lampmid3_ottoman | 7 | 0.07 | 0.13 | 0.00 / 0.07 / 0.14 | 0.19 | 0 / 0 / 10 |
| lampmid3_wood | 10 | 0.12 | 0.13 | 0.01 / 0.12 / 0.13 | 0.79 | 19 / 160 / 146 |
| lampmid6_bathtile | 7 | 0.22 | 0.26 | 0.22 / 0.22 / 0.22 | 0.93 | 22 / 152 / 200 |
| lampmid6_glass | 7 | -0.01 | 0.01 | -0.05 / -0.01 / 0.05 | 0.01 | 96 / 11 / 166 |
| lampmid6_ottoman | 7 | 0.16 | 0.18 | 0.11 / 0.15 / 0.17 | 0.32 | 180 / 0 / 24 |
| lampmid6_wood | 10 | 0.16 | 0.18 | 0.01 / 0.16 / 0.17 | 1.15 | 19 / 194 / 196 |
| lampcool3_wood | 10 | 0.05 | 0.06 | -0.38 / 0.05 / 0.08 | 0.62 | 22 / 139 / 123 |
| lampcool6_bathtile | 7 | 0.07 | 0.09 | 0.06 / 0.07 / 0.07 | 0.40 | 33 / 85 / 174 |
| lampcool6_glass | 7 | -0.06 | -0.05 | -0.07 / -0.06 / -0.06 | -0.21 | 99 / 58 / 178 |
| lampcool6_ottoman | 7 | 0.03 | 0.03 | 0.01 / 0.03 / 0.03 | 0.07 | 0 / 0 / 22 |
| lampcool6_wood | 10 | 0.05 | 0.06 | -0.06 / 0.05 / 0.08 | 0.73 | 23 / 155 / 176 |
| both_abpgray | 8 | -0.00 | -0.00 | -0.03 / -0.00 / 0.00 | 0.13 | 174 / 77 / 105 |
| campus_light | 21 | 0.00 | -0.00 | -0.08 / -0.01 / 0.00 | 0.00 | 72 / 26 / 170 |
| overheaddim_palewood | 7 | -0.01 | -0.01 | -0.01 / -0.01 / -0.01 | 0.42 | 10 / 119 / 136 |
| window_abpwhite | 17 | -0.04 | 0.02 | -0.04 / -0.04 / -0.02 | 0.11 | 30 / 54 / 143 |
| window_black | 10 | 0.01 | 0.00 | 0.00 / 0.00 / 0.01 | 0.05 | 0 / 0 / 19 |
| window_glass | 8 | -0.08 | -0.06 | -0.09 / -0.08 / -0.06 | -0.24 | 105 / 69 / 172 |
| window_light | 16 | -0.10 | -0.01 | -0.12 / -0.10 / -0.06 | -0.04 | 40 / 47 / 124 |

## 2. Where the barrel paint sits, by set and part (plain barrels)

Hue and saturation: 10th percentile / median / 90th. Painted = share of the part's pixels in the part's own color: by the fixed colors, in No-correction's final mask, after With-correction's color step (corrected picture, wider windows in patches), in With-correction's final mask.

| set | part (its paint) | pixels | hue | saturation | brightness | q | fixed colors | No-correction final | With-correction color step | With-correction final |
|---|---|---|---|---|---|---|---|---|---|---|
| lampwarm3_wood | orange barrel, lid (orange) | 1219 | 16 / 17 / 19 | 145 / 181 / 204 | 200 | 1.15 | 0 % | 41 % | 0 % | 8 % |
| lampwarm3_wood | orange barrel, upper body (orange) | 5764 | 12 / 14 / 15 | 183 / 206 / 216 | 183 | 1.49 | 46 % | 89 % | 26 % | 34 % |
| lampwarm3_wood | orange barrel, stripe (blue) | 2641 | 0 / 14 / 140 | 0 / 18 / 48 | 57 | 0.00 | 0 % | 82 % | 9 % | 18 % |
| lampwarm3_wood | orange barrel, lower body (orange) | 3439 | 10 / 12 / 13 | 197 / 210 / 219 | 137 | 1.51 | 96 % | 99 % | 84 % | 86 % |
| lampwarm3_wood | blue barrel, lid (blue) | 1387 | 16 / 23 / 70 | 18 / 64 / 140 | 126 | 0.26 | 0 % | 55 % | 46 % | 50 % |
| lampwarm3_wood | blue barrel, upper body (blue) | 6229 | 10 / 83 / 110 | 7 / 22 / 47 | 71 | -0.04 | 0 % | 99 % | 75 % | 89 % |
| lampwarm3_wood | blue barrel, stripe (orange) | 2783 | 11 / 12 / 14 | 169 / 210 / 220 | 143 | 1.51 | 78 % | 96 % | 57 % | 67 % |
| lampwarm3_wood | blue barrel, lower body (blue) | 3778 | 0 / 13 / 103 | 0 / 19 / 40 | 51 | 0.00 | 0 % | 100 % | 53 % | 77 % |
| lampwarm6_bathtile | orange barrel, lid (orange) | 456 | 9 / 12 / 16 | 197 / 212 / 222 | 186 | 1.59 | 68 % | 68 % | 61 % | 61 % |
| lampwarm6_bathtile | orange barrel, upper body (orange) | 2813 | 7 / 8 / 10 | 214 / 220 / 227 | 204 | 1.78 | 97 % | 97 % | 96 % | 96 % |
| lampwarm6_bathtile | orange barrel, stripe (blue) | 1312 | 11 / 29 / 65 | 23 / 47 / 94 | 53 | 0.13 | 0 % | 99 % | 64 % | 64 % |
| lampwarm6_bathtile | orange barrel, lower body (orange) | 1858 | 6 / 8 / 10 | 217 / 222 / 229 | 173 | 1.79 | 100 % | 100 % | 97 % | 97 % |
| lampwarm6_bathtile | blue barrel, lid (blue) | 790 | 13 / 54 / 91 | 27 / 74 / 178 | 85 | 0.03 | 0 % | 80 % | 63 % | 63 % |
| lampwarm6_bathtile | blue barrel, upper body (blue) | 4158 | 25 / 55 / 90 | 25 / 34 / 64 | 55 | 0.02 | 0 % | 99 % | 92 % | 92 % |
| lampwarm6_bathtile | blue barrel, stripe (orange) | 1923 | 7 / 8 / 9 | 214 / 220 / 228 | 176 | 1.76 | 100 % | 100 % | 95 % | 95 % |
| lampwarm6_bathtile | blue barrel, lower body (blue) | 2656 | 13 / 23 / 43 | 38 / 57 / 80 | 51 | 0.20 | 0 % | 100 % | 44 % | 44 % |
| lampwarm6_glass | orange barrel, lid (orange) | 639 | 6 / 9 / 10 | 146 / 215 / 228 | 192 | 1.67 | 87 % | 87 % | 87 % | 87 % |
| lampwarm6_glass | orange barrel, upper body (orange) | 3622 | 6 / 7 / 9 | 193 / 219 / 227 | 180 | 1.71 | 99 % | 99 % | 99 % | 99 % |
| lampwarm6_glass | orange barrel, stripe (blue) | 1631 | 107 / 110 / 113 | 165 / 213 / 230 | 107 | -1.52 | 95 % | 95 % | 96 % | 96 % |
| lampwarm6_glass | orange barrel, lower body (orange) | 2354 | 6 / 7 / 9 | 212 / 222 / 229 | 168 | 1.77 | 99 % | 99 % | 99 % | 99 % |
| lampwarm6_glass | blue barrel, lid (blue) | 600 | 108 / 109 / 113 | 117 / 219 / 234 | 134 | -1.65 | 90 % | 90 % | 91 % | 91 % |
| lampwarm6_glass | blue barrel, upper body (blue) | 3008 | 108 / 109 / 111 | 199 / 224 / 234 | 150 | -1.79 | 99 % | 99 % | 99 % | 99 % |
| lampwarm6_glass | blue barrel, stripe (orange) | 1408 | 6 / 7 / 9 | 206 / 221 / 230 | 175 | 1.75 | 98 % | 98 % | 98 % | 98 % |
| lampwarm6_glass | blue barrel, lower body (blue) | 1886 | 109 / 110 / 111 | 186 / 216 / 231 | 126 | -1.58 | 100 % | 100 % | 100 % | 100 % |
| lampwarm6_ottoman | orange barrel, lid (orange) | 2222 | 17 / 20 / 22 | 196 / 206 / 213 | 167 | 1.46 | 2 % | 97 % | 10 % | 87 % |
| lampwarm6_ottoman | orange barrel, upper body (orange) | 7776 | 13 / 16 / 20 | 202 / 211 / 219 | 157 | 1.54 | 17 % | 84 % | 26 % | 93 % |
| lampwarm6_ottoman | orange barrel, stripe (blue) | 3306 | 0 / 98 / 111 | 0 / 51 / 98 | 46 | -0.12 | 0 % | 45 % | 25 % | 61 % |
| lampwarm6_ottoman | orange barrel, lower body (orange) | 4224 | 8 / 11 / 14 | 204 / 217 / 231 | 107 | 1.57 | 84 % | 95 % | 78 % | 97 % |
| lampwarm6_ottoman | blue barrel, lid (blue) | 1044 | 17 / 87 / 111 | 12 / 29 / 49 | 90 | -0.05 | 0 % | 82 % | 1 % | 82 % |
| lampwarm6_ottoman | blue barrel, upper body (blue) | 4748 | 85 / 101 / 106 | 26 / 64 / 92 | 83 | -0.24 | 0 % | 81 % | 41 % | 84 % |
| lampwarm6_ottoman | blue barrel, stripe (orange) | 2160 | 12 / 15 / 16 | 195 / 213 / 225 | 139 | 1.56 | 27 % | 95 % | 21 % | 93 % |
| lampwarm6_ottoman | blue barrel, lower body (blue) | 2976 | 0 / 0 / 108 | 0 / 0 / 64 | 34 | 0.00 | 0 % | 59 % | 10 % | 60 % |
| lampwarm6_wood | orange barrel, lid (orange) | 1219 | 14 / 21 / 24 | 185 / 201 / 208 | 235 | 1.44 | 8 % | 10 % | 3 % | 3 % |
| lampwarm6_wood | orange barrel, upper body (orange) | 5764 | 10 / 12 / 17 | 207 / 215 / 222 | 224 | 1.69 | 75 % | 88 % | 70 % | 71 % |
| lampwarm6_wood | orange barrel, stripe (blue) | 2641 | 6 / 16 / 156 | 20 / 45 / 100 | 70 | 0.16 | 0 % | 92 % | 34 % | 40 % |
| lampwarm6_wood | orange barrel, lower body (orange) | 3439 | 8 / 9 / 10 | 214 / 219 / 224 | 182 | 1.73 | 100 % | 100 % | 100 % | 100 % |
| lampwarm6_wood | blue barrel, lid (blue) | 1387 | 13 / 22 / 68 | 24 / 82 / 166 | 164 | 0.36 | 0 % | 58 % | 37 % | 37 % |
| lampwarm6_wood | blue barrel, upper body (blue) | 6229 | 15 / 80 / 126 | 12 / 26 / 57 | 81 | -0.03 | 0 % | 99 % | 88 % | 93 % |
| lampwarm6_wood | blue barrel, stripe (orange) | 2783 | 8 / 9 / 12 | 206 / 218 / 226 | 187 | 1.72 | 99 % | 99 % | 92 % | 92 % |
| lampwarm6_wood | blue barrel, lower body (blue) | 3778 | 6 / 14 / 93 | 22 / 50 / 79 | 60 | 0.19 | 0 % | 99 % | 56 % | 75 % |
| lampmid3_bathtile | orange barrel, lid (orange) | 456 | 13 / 15 / 20 | 171 / 202 / 216 | 165 | 1.41 | 21 % | 50 % | 18 % | 18 % |
| lampmid3_bathtile | orange barrel, upper body (orange) | 2813 | 9 / 11 / 13 | 209 / 217 / 223 | 189 | 1.69 | 92 % | 96 % | 91 % | 91 % |
| lampmid3_bathtile | orange barrel, stripe (blue) | 1312 | 30 / 98 / 150 | 15 / 36 / 68 | 52 | -0.06 | 0 % | 99 % | 45 % | 45 % |
| lampmid3_bathtile | orange barrel, lower body (orange) | 1858 | 8 / 10 / 12 | 209 / 218 / 227 | 155 | 1.68 | 97 % | 100 % | 96 % | 96 % |
| lampmid3_bathtile | blue barrel, lid (blue) | 790 | 17 / 96 / 104 | 32 / 98 / 147 | 100 | -0.32 | 11 % | 77 % | 64 % | 64 % |
| lampmid3_bathtile | blue barrel, upper body (blue) | 4158 | 86 / 101 / 107 | 34 / 56 / 114 | 59 | -0.21 | 4 % | 99 % | 87 % | 87 % |
| lampmid3_bathtile | blue barrel, stripe (orange) | 1923 | 9 / 10 / 11 | 207 / 218 / 228 | 157 | 1.68 | 98 % | 99 % | 96 % | 96 % |
| lampmid3_bathtile | blue barrel, lower body (blue) | 2656 | 0 / 83 / 109 | 0 / 22 / 57 | 47 | -0.05 | 0 % | 99 % | 43 % | 43 % |
| lampmid3_glass | orange barrel, lid (orange) | 639 | 3 / 8 / 10 | 112 / 210 / 227 | 181 | 1.55 | 81 % | 81 % | 84 % | 84 % |
| lampmid3_glass | orange barrel, upper body (orange) | 3622 | 6 / 7 / 9 | 179 / 214 / 227 | 174 | 1.60 | 99 % | 99 % | 99 % | 99 % |
| lampmid3_glass | orange barrel, stripe (blue) | 1631 | 108 / 109 / 112 | 186 / 230 / 238 | 121 | -1.88 | 97 % | 97 % | 97 % | 97 % |
| lampmid3_glass | orange barrel, lower body (orange) | 2354 | 6 / 7 / 8 | 194 / 210 / 220 | 161 | 1.54 | 99 % | 99 % | 99 % | 99 % |
| lampmid3_glass | blue barrel, lid (blue) | 600 | 108 / 109 / 111 | 167 / 229 / 236 | 146 | -1.91 | 94 % | 94 % | 94 % | 94 % |
| lampmid3_glass | blue barrel, upper body (blue) | 3008 | 107 / 109 / 110 | 215 / 230 / 237 | 163 | -1.95 | 99 % | 99 % | 99 % | 99 % |
| lampmid3_glass | blue barrel, stripe (orange) | 1408 | 6 / 7 / 8 | 196 / 214 / 226 | 172 | 1.61 | 97 % | 97 % | 98 % | 98 % |
| lampmid3_glass | blue barrel, lower body (blue) | 1886 | 108 / 109 / 110 | 218 / 229 / 236 | 139 | -1.89 | 100 % | 100 % | 100 % | 100 % |
| lampmid3_ottoman | orange barrel, lid (orange) | 2230 | 14 / 16 / 16 | 192 / 205 / 216 | 72 | 1.29 | 5 % | 21 % | 38 % | 38 % |
| lampmid3_ottoman | orange barrel, upper body (orange) | 7816 | 11 / 13 / 15 | 181 / 210 / 224 | 61 | 1.31 | 54 % | 63 % | 56 % | 56 % |
| lampmid3_ottoman | orange barrel, stripe (blue) | 3364 | 0 / 0 / 25 | 0 / 0 / 70 | 16 | 0.00 | 0 % | 0 % | 2 % | 2 % |
| lampmid3_ottoman | orange barrel, lower body (orange) | 4210 | 0 / 11 / 14 | 0 / 113 / 229 | 27 | 0.42 | 31 % | 33 % | 41 % | 41 % |
| lampmid3_ottoman | blue barrel, lid (blue) | 1044 | 0 / 75 / 109 | 0 / 36 / 118 | 34 | -0.02 | 13 % | 13 % | 26 % | 42 % |
| lampmid3_ottoman | blue barrel, upper body (blue) | 4794 | 0 / 103 / 111 | 0 / 60 / 133 | 31 | -0.19 | 21 % | 21 % | 30 % | 34 % |
| lampmid3_ottoman | blue barrel, stripe (orange) | 2114 | 11 / 13 / 15 | 137 / 209 / 232 | 52 | 1.24 | 60 % | 60 % | 66 % | 66 % |
| lampmid3_ottoman | blue barrel, lower body (blue) | 2930 | 0 / 0 / 0 | 0 / 0 / 0 | 14 | 0.00 | 0 % | 0 % | 0 % | 0 % |
| lampmid3_wood | orange barrel, lid (orange) | 1219 | 15 / 17 / 19 | 123 / 158 / 187 | 201 | 0.90 | 1 % | 43 % | 0 % | 41 % |
| lampmid3_wood | orange barrel, upper body (orange) | 5764 | 12 / 14 / 15 | 175 / 196 / 208 | 181 | 1.34 | 46 % | 98 % | 29 % | 72 % |
| lampmid3_wood | orange barrel, stripe (blue) | 2641 | 0 / 103 / 126 | 0 / 24 / 51 | 61 | -0.05 | 0 % | 95 % | 6 % | 62 % |
| lampmid3_wood | orange barrel, lower body (orange) | 3439 | 10 / 12 / 13 | 185 / 202 / 214 | 135 | 1.36 | 90 % | 100 % | 79 % | 93 % |
| lampmid3_wood | blue barrel, lid (blue) | 1387 | 17 / 40 / 104 | 20 / 60 / 95 | 134 | 0.05 | 0 % | 55 % | 48 % | 51 % |
| lampmid3_wood | blue barrel, upper body (blue) | 6229 | 95 / 104 / 112 | 26 / 50 / 80 | 81 | -0.20 | 0 % | 99 % | 85 % | 95 % |
| lampmid3_wood | blue barrel, stripe (orange) | 2783 | 10 / 12 / 14 | 159 / 196 / 212 | 139 | 1.30 | 81 % | 95 % | 64 % | 81 % |
| lampmid3_wood | blue barrel, lower body (blue) | 3778 | 0 / 36 / 126 | 0 / 18 / 42 | 52 | 0.00 | 0 % | 100 % | 27 % | 62 % |
| lampmid6_bathtile | orange barrel, lid (orange) | 456 | 10 / 14 / 16 | 172 / 198 / 217 | 178 | 1.37 | 47 % | 62 % | 42 % | 42 % |
| lampmid6_bathtile | orange barrel, upper body (orange) | 2813 | 8 / 10 / 12 | 212 / 219 / 226 | 199 | 1.75 | 95 % | 96 % | 95 % | 95 % |
| lampmid6_bathtile | orange barrel, stripe (blue) | 1312 | 72 / 98 / 114 | 34 / 64 / 100 | 60 | -0.23 | 2 % | 100 % | 89 % | 89 % |
| lampmid6_bathtile | orange barrel, lower body (orange) | 1858 | 8 / 9 / 11 | 214 / 221 / 228 | 166 | 1.76 | 100 % | 100 % | 98 % | 98 % |
| lampmid6_bathtile | blue barrel, lid (blue) | 790 | 15 / 100 / 107 | 40 / 122 / 159 | 108 | -0.47 | 18 % | 78 % | 66 % | 66 % |
| lampmid6_bathtile | blue barrel, upper body (blue) | 4158 | 94 / 100 / 105 | 72 / 98 / 128 | 69 | -0.42 | 9 % | 99 % | 97 % | 97 % |
| lampmid6_bathtile | blue barrel, stripe (orange) | 1923 | 8 / 9 / 10 | 209 / 218 / 229 | 168 | 1.70 | 99 % | 99 % | 97 % | 97 % |
| lampmid6_bathtile | blue barrel, lower body (blue) | 2656 | 80 / 96 / 105 | 38 / 51 / 73 | 56 | -0.19 | 0 % | 100 % | 91 % | 91 % |
| lampmid6_glass | orange barrel, lid (orange) | 639 | 6 / 9 / 10 | 132 / 213 / 226 | 188 | 1.62 | 85 % | 85 % | 85 % | 85 % |
| lampmid6_glass | orange barrel, upper body (orange) | 3622 | 6 / 7 / 9 | 187 / 218 / 228 | 176 | 1.69 | 99 % | 99 % | 99 % | 99 % |
| lampmid6_glass | orange barrel, stripe (blue) | 1631 | 107 / 109 / 112 | 178 / 226 / 236 | 112 | -1.77 | 97 % | 97 % | 97 % | 97 % |
| lampmid6_glass | orange barrel, lower body (orange) | 2354 | 7 / 7 / 9 | 207 / 219 / 227 | 163 | 1.69 | 99 % | 99 % | 99 % | 99 % |
| lampmid6_glass | blue barrel, lid (blue) | 600 | 107 / 109 / 112 | 140 / 223 / 234 | 137 | -1.76 | 94 % | 94 % | 94 % | 94 % |
| lampmid6_glass | blue barrel, upper body (blue) | 3008 | 107 / 109 / 110 | 210 / 229 / 235 | 152 | -1.91 | 99 % | 99 % | 99 % | 99 % |
| lampmid6_glass | blue barrel, stripe (orange) | 1408 | 7 / 8 / 9 | 204 / 219 / 228 | 170 | 1.72 | 98 % | 98 % | 98 % | 98 % |
| lampmid6_glass | blue barrel, lower body (blue) | 1886 | 108 / 109 / 110 | 207 / 227 / 237 | 129 | -1.84 | 100 % | 100 % | 100 % | 100 % |
| lampmid6_ottoman | orange barrel, lid (orange) | 2230 | 18 / 21 / 22 | 192 / 205 / 213 | 173 | 1.46 | 2 % | 2 % | 15 % | 85 % |
| lampmid6_ottoman | orange barrel, upper body (orange) | 7816 | 13 / 17 / 20 | 194 / 210 / 218 | 160 | 1.53 | 10 % | 10 % | 26 % | 83 % |
| lampmid6_ottoman | orange barrel, stripe (blue) | 3364 | 15 / 105 / 117 | 38 / 133 / 169 | 70 | -0.56 | 49 % | 49 % | 63 % | 64 % |
| lampmid6_ottoman | orange barrel, lower body (orange) | 4210 | 8 / 12 / 15 | 196 / 216 / 229 | 108 | 1.56 | 73 % | 73 % | 70 % | 93 % |
| lampmid6_ottoman | blue barrel, lid (blue) | 1044 | 96 / 102 / 108 | 43 / 88 / 111 | 113 | -0.39 | 5 % | 56 % | 62 % | 70 % |
| lampmid6_ottoman | blue barrel, upper body (blue) | 4794 | 102 / 105 / 108 | 85 / 124 / 149 | 112 | -0.60 | 56 % | 80 % | 91 % | 93 % |
| lampmid6_ottoman | blue barrel, stripe (orange) | 2114 | 13 / 15 / 17 | 197 / 212 / 225 | 145 | 1.55 | 18 % | 67 % | 50 % | 83 % |
| lampmid6_ottoman | blue barrel, lower body (blue) | 2930 | 0 / 106 / 116 | 0 / 118 / 173 | 59 | -0.52 | 48 % | 54 % | 66 % | 66 % |
| lampmid6_wood | orange barrel, lid (orange) | 1219 | 15 / 21 / 24 | 148 / 187 / 204 | 236 | 1.23 | 3 % | 48 % | 1 % | 1 % |
| lampmid6_wood | orange barrel, upper body (orange) | 5764 | 11 / 13 / 17 | 204 / 214 / 221 | 223 | 1.66 | 69 % | 94 % | 61 % | 61 % |
| lampmid6_wood | orange barrel, stripe (blue) | 2641 | 11 / 120 / 156 | 12 / 25 / 60 | 72 | -0.05 | 0 % | 95 % | 69 % | 69 % |
| lampmid6_wood | orange barrel, lower body (orange) | 3439 | 8 / 9 / 11 | 211 / 217 / 223 | 176 | 1.68 | 100 % | 100 % | 100 % | 100 % |
| lampmid6_wood | blue barrel, lid (blue) | 1387 | 15 / 69 / 105 | 20 / 73 / 124 | 170 | 0.02 | 0 % | 59 % | 53 % | 53 % |
| lampmid6_wood | blue barrel, upper body (blue) | 6229 | 97 / 103 / 112 | 37 / 80 / 104 | 100 | -0.34 | 2 % | 99 % | 97 % | 97 % |
| lampmid6_wood | blue barrel, stripe (orange) | 2783 | 9 / 10 / 12 | 194 / 218 / 225 | 183 | 1.70 | 94 % | 98 % | 87 % | 87 % |
| lampmid6_wood | blue barrel, lower body (blue) | 3778 | 0 / 36 / 165 | 0 / 26 / 45 | 60 | 0.05 | 0 % | 99 % | 64 % | 64 % |
| lampcool3_wood | orange barrel, lid (orange) | 1219 | 16 / 18 / 22 | 97 / 145 / 174 | 183 | 0.79 | 0 % | 9 % | 0 % | 4 % |
| lampcool3_wood | orange barrel, upper body (orange) | 5764 | 13 / 14 / 16 | 172 / 201 / 214 | 166 | 1.39 | 34 % | 95 % | 31 % | 70 % |
| lampcool3_wood | orange barrel, stripe (blue) | 2641 | 73 / 103 / 113 | 29 / 40 / 72 | 54 | -0.13 | 0 % | 96 % | 16 % | 60 % |
| lampcool3_wood | orange barrel, lower body (orange) | 3439 | 10 / 12 / 13 | 183 / 209 / 221 | 120 | 1.48 | 91 % | 98 % | 83 % | 92 % |
| lampcool3_wood | blue barrel, lid (blue) | 1379 | 21 / 98 / 103 | 31 / 78 / 127 | 143 | -0.21 | 2 % | 55 % | 55 % | 55 % |
| lampcool3_wood | blue barrel, upper body (blue) | 6199 | 100 / 104 / 109 | 57 / 96 / 139 | 85 | -0.42 | 23 % | 98 % | 95 % | 97 % |
| lampcool3_wood | blue barrel, stripe (orange) | 2770 | 11 / 13 / 15 | 164 / 209 / 222 | 124 | 1.48 | 73 % | 92 % | 70 % | 79 % |
| lampcool3_wood | blue barrel, lower body (blue) | 3761 | 0 / 50 / 110 | 0 / 20 / 46 | 42 | 0.00 | 0 % | 99 % | 20 % | 42 % |
| lampcool6_bathtile | orange barrel, lid (orange) | 456 | 11 / 16 / 22 | 124 / 180 / 208 | 147 | 1.11 | 20 % | 20 % | 29 % | 29 % |
| lampcool6_bathtile | orange barrel, upper body (orange) | 2813 | 9 / 11 / 13 | 208 / 219 / 226 | 179 | 1.72 | 92 % | 92 % | 95 % | 95 % |
| lampcool6_bathtile | orange barrel, stripe (blue) | 1312 | 96 / 101 / 106 | 133 / 179 / 213 | 73 | -1.00 | 33 % | 33 % | 92 % | 92 % |
| lampcool6_bathtile | orange barrel, lower body (orange) | 1858 | 8 / 10 / 12 | 210 / 219 / 229 | 142 | 1.68 | 96 % | 96 % | 97 % | 97 % |
| lampcool6_bathtile | blue barrel, lid (blue) | 790 | 35 / 103 / 105 | 57 / 186 / 225 | 135 | -1.17 | 55 % | 55 % | 78 % | 78 % |
| lampcool6_bathtile | blue barrel, upper body (blue) | 4158 | 100 / 102 / 104 | 177 / 206 / 221 | 89 | -1.35 | 45 % | 45 % | 98 % | 98 % |
| lampcool6_bathtile | blue barrel, stripe (orange) | 1923 | 9 / 10 / 11 | 202 / 219 / 230 | 144 | 1.68 | 97 % | 97 % | 97 % | 97 % |
| lampcool6_bathtile | blue barrel, lower body (blue) | 2656 | 98 / 102 / 104 | 145 / 177 / 207 | 68 | -0.99 | 30 % | 30 % | 97 % | 97 % |
| lampcool6_glass | orange barrel, lid (orange) | 639 | 6 / 9 / 11 | 109 / 205 / 228 | 179 | 1.47 | 79 % | 79 % | 81 % | 81 % |
| lampcool6_glass | orange barrel, upper body (orange) | 3622 | 6 / 7 / 10 | 180 / 212 / 227 | 168 | 1.56 | 99 % | 99 % | 99 % | 99 % |
| lampcool6_glass | orange barrel, stripe (blue) | 1631 | 107 / 109 / 110 | 204 / 230 / 237 | 121 | -1.86 | 98 % | 98 % | 98 % | 98 % |
| lampcool6_glass | orange barrel, lower body (orange) | 2354 | 6 / 7 / 9 | 192 / 206 / 218 | 154 | 1.46 | 99 % | 99 % | 99 % | 99 % |
| lampcool6_glass | blue barrel, lid (blue) | 600 | 107 / 109 / 110 | 182 / 227 / 237 | 144 | -1.87 | 96 % | 96 % | 96 % | 96 % |
| lampcool6_glass | blue barrel, upper body (blue) | 3008 | 107 / 109 / 110 | 220 / 229 / 235 | 157 | -1.92 | 99 % | 99 % | 99 % | 99 % |
| lampcool6_glass | blue barrel, stripe (orange) | 1408 | 6 / 8 / 9 | 191 / 210 / 220 | 164 | 1.54 | 98 % | 98 % | 98 % | 98 % |
| lampcool6_glass | blue barrel, lower body (blue) | 1886 | 108 / 109 / 110 | 224 / 231 / 236 | 135 | -1.93 | 100 % | 100 % | 100 % | 100 % |
| lampcool6_ottoman | orange barrel, lid (orange) | 2230 | 17 / 19 / 21 | 166 / 186 / 205 | 162 | 1.19 | 0 % | 91 % | 36 % | 96 % |
| lampcool6_ottoman | orange barrel, upper body (orange) | 7816 | 14 / 17 / 18 | 172 / 206 / 215 | 142 | 1.44 | 5 % | 86 % | 46 % | 94 % |
| lampcool6_ottoman | orange barrel, stripe (blue) | 3364 | 30 / 105 / 110 | 63 / 192 / 217 | 84 | -1.16 | 69 % | 76 % | 75 % | 75 % |
| lampcool6_ottoman | orange barrel, lower body (orange) | 4210 | 8 / 13 / 16 | 101 / 210 / 223 | 92 | 1.45 | 42 % | 79 % | 58 % | 81 % |
| lampcool6_ottoman | blue barrel, lid (blue) | 1044 | 101 / 103 / 107 | 101 / 142 / 162 | 129 | -0.74 | 58 % | 81 % | 87 % | 89 % |
| lampcool6_ottoman | blue barrel, upper body (blue) | 4794 | 101 / 103 / 105 | 136 / 174 / 202 | 127 | -1.02 | 62 % | 87 % | 92 % | 95 % |
| lampcool6_ottoman | blue barrel, stripe (orange) | 2114 | 14 / 16 / 18 | 186 / 209 / 223 | 127 | 1.49 | 8 % | 75 % | 48 % | 82 % |
| lampcool6_ottoman | blue barrel, lower body (blue) | 2930 | 96 / 106 / 111 | 91 / 197 / 224 | 79 | -1.18 | 75 % | 77 % | 81 % | 81 % |
| lampcool6_wood | orange barrel, lid (orange) | 1219 | 17 / 21 / 23 | 105 / 160 / 189 | 232 | 0.93 | 0 % | 43 % | 6 % | 6 % |
| lampcool6_wood | orange barrel, upper body (orange) | 5764 | 12 / 14 / 18 | 201 / 212 / 219 | 217 | 1.62 | 39 % | 97 % | 47 % | 47 % |
| lampcool6_wood | orange barrel, stripe (blue) | 2641 | 95 / 107 / 119 | 42 / 81 / 117 | 84 | -0.33 | 7 % | 95 % | 81 % | 81 % |
| lampcool6_wood | orange barrel, lower body (orange) | 3439 | 9 / 11 / 12 | 209 / 216 / 223 | 163 | 1.65 | 99 % | 100 % | 99 % | 99 % |
| lampcool6_wood | blue barrel, lid (blue) | 1371 | 23 / 99 / 104 | 37 / 96 / 153 | 200 | -0.36 | 2 % | 62 % | 60 % | 60 % |
| lampcool6_wood | blue barrel, upper body (blue) | 6169 | 100 / 103 / 106 | 105 / 148 / 188 | 125 | -0.78 | 54 % | 99 % | 99 % | 99 % |
| lampcool6_wood | blue barrel, stripe (orange) | 2757 | 10 / 11 / 13 | 189 / 215 / 223 | 169 | 1.64 | 87 % | 96 % | 85 % | 85 % |
| lampcool6_wood | blue barrel, lower body (blue) | 3744 | 90 / 104 / 124 | 24 / 49 / 71 | 59 | -0.18 | 1 % | 96 % | 72 % | 72 % |
| both_abpgray | orange barrel, lid (orange) | 639 | -13 / 5 / 15 | 60 / 83 / 125 | 236 | 0.38 | 2 % | 2 % | 0 % | 0 % |
| both_abpgray | orange barrel, upper body (orange) | 3738 | 1 / 3 / 7 | 209 / 225 / 235 | 214 | 1.90 | 58 % | 92 % | 68 % | 90 % |
| both_abpgray | orange barrel, stripe (blue) | 1692 | 110 / 112 / 115 | 211 / 234 / 249 | 129 | -2.00 | 95 % | 96 % | 96 % | 96 % |
| both_abpgray | orange barrel, lower body (orange) | 2415 | -1 / 0 / 2 | 226 / 233 / 239 | 178 | 2.05 | 10 % | 68 % | 15 % | 53 % |
| both_abpgray | blue barrel, lid (blue) | 1384 | 103 / 107 / 124 | 57 / 132 / 175 | 223 | -0.69 | 64 % | 65 % | 80 % | 80 % |
| both_abpgray | blue barrel, upper body (blue) | 5105 | 108 / 111 / 112 | 220 / 233 / 239 | 158 | -2.03 | 98 % | 98 % | 98 % | 98 % |
| both_abpgray | blue barrel, stripe (orange) | 2288 | -1 / 0 / 2 | 227 / 233 / 239 | 193 | 2.08 | 6 % | 61 % | 9 % | 64 % |
| both_abpgray | blue barrel, lower body (blue) | 2795 | 112 / 117 / 120 | 230 / 241 / 252 | 99 | -2.06 | 77 % | 99 % | 81 % | 99 % |
| campus_light | orange barrel, lid (orange) | 20576 | 0 / 8 / 13 | 0 / 133 / 221 | 172 | 0.67 | 49 % | 49 % | 49 % | 49 % |
| campus_light | orange barrel, upper body (orange) | 42990 | 7 / 9 / 10 | 197 / 218 / 225 | 160 | 1.66 | 97 % | 97 % | 98 % | 98 % |
| campus_light | orange barrel, stripe (blue) | 15764 | 9 / 10 / 110 | 166 / 210 / 221 | 108 | 1.29 | 31 % | 31 % | 32 % | 32 % |
| campus_light | orange barrel, lower body (orange) | 14206 | 7 / 9 / 105 | 130 / 210 / 223 | 131 | 1.51 | 81 % | 81 % | 81 % | 82 % |
| campus_light | blue barrel, lid (blue) | 2587 | 101 / 106 / 109 | 45 / 171 / 225 | 133 | -1.00 | 71 % | 71 % | 72 % | 72 % |
| campus_light | blue barrel, upper body (blue) | 11836 | 104 / 107 / 111 | 162 / 219 / 236 | 110 | -1.55 | 94 % | 94 % | 96 % | 96 % |
| campus_light | blue barrel, stripe (orange) | 5295 | 4 / 8 / 13 | 145 / 200 / 223 | 133 | 1.34 | 83 % | 83 % | 87 % | 87 % |
| campus_light | blue barrel, lower body (blue) | 7083 | 103 / 107 / 110 | 138 / 205 / 233 | 106 | -1.39 | 93 % | 93 % | 94 % | 94 % |
| overheaddim_palewood | orange barrel, lid (orange) | 1066 | 3 / 9 / 12 | 96 / 151 / 194 | 230 | 0.84 | 65 % | 65 % | 17 % | 17 % |
| overheaddim_palewood | orange barrel, upper body (orange) | 4962 | 6 / 8 / 11 | 189 / 217 / 227 | 219 | 1.72 | 96 % | 96 % | 90 % | 90 % |
| overheaddim_palewood | orange barrel, stripe (blue) | 2250 | 108 / 110 / 114 | 184 / 227 / 238 | 139 | -1.83 | 92 % | 92 % | 93 % | 93 % |
| overheaddim_palewood | orange barrel, lower body (orange) | 3051 | 2 / 4 / 7 | 217 / 225 / 236 | 187 | 1.86 | 86 % | 86 % | 88 % | 88 % |
| overheaddim_palewood | blue barrel, lid (blue) | 233 | 110 / 123 / 164 | 31 / 79 / 151 | 157 | -0.16 | 20 % | 20 % | 34 % | 34 % |
| overheaddim_palewood | blue barrel, upper body (blue) | 1749 | 105 / 107 / 109 | 171 / 215 / 233 | 166 | -1.61 | 99 % | 99 % | 99 % | 99 % |
| overheaddim_palewood | blue barrel, stripe (orange) | 831 | 5 / 7 / 9 | 185 / 217 / 228 | 205 | 1.70 | 97 % | 97 % | 98 % | 98 % |
| overheaddim_palewood | blue barrel, lower body (blue) | 1199 | 108 / 110 / 113 | 194 / 226 / 243 | 115 | -1.76 | 95 % | 95 % | 96 % | 96 % |
| window_abpwhite | orange barrel, lid (orange) | 286 | 8 / 12 / 22 | 34 / 127 / 216 | 179 | 0.65 | 46 % | 46 % | 45 % | 45 % |
| window_abpwhite | orange barrel, upper body (orange) | 1888 | 6 / 8 / 10 | 182 / 218 / 227 | 197 | 1.72 | 99 % | 99 % | 99 % | 99 % |
| window_abpwhite | orange barrel, stripe (blue) | 801 | 108 / 110 / 112 | 215 / 229 / 241 | 153 | -1.91 | 99 % | 99 % | 99 % | 99 % |
| window_abpwhite | orange barrel, lower body (orange) | 1190 | 6 / 7 / 9 | 217 / 221 / 229 | 176 | 1.78 | 100 % | 100 % | 100 % | 100 % |
| window_abpwhite | blue barrel, lid (blue) | 2479 | 106 / 109 / 114 | 57 / 161 / 227 | 144 | -0.91 | 79 % | 79 % | 85 % | 85 % |
| window_abpwhite | blue barrel, upper body (blue) | 12472 | 104 / 108 / 110 | 207 / 228 / 235 | 188 | -1.94 | 99 % | 99 % | 99 % | 99 % |
| window_abpwhite | blue barrel, stripe (orange) | 5655 | 6 / 8 / 10 | 175 / 215 / 228 | 204 | 1.65 | 94 % | 94 % | 94 % | 94 % |
| window_abpwhite | blue barrel, lower body (blue) | 7529 | 107 / 108 / 111 | 224 / 230 / 236 | 179 | -1.98 | 100 % | 100 % | 100 % | 100 % |
| window_black | orange barrel, lid (orange) | 802 | 14 / 18 / 22 | 49 / 149 / 171 | 238 | 0.83 | 2 % | 49 % | 2 % | 47 % |
| window_black | orange barrel, upper body (orange) | 4090 | 17 / 24 / 31 | 22 / 98 / 153 | 247 | 0.47 | 0 % | 26 % | 0 % | 23 % |
| window_black | orange barrel, stripe (blue) | 1858 | 99 / 103 / 108 | 93 / 148 / 179 | 227 | -0.82 | 45 % | 77 % | 54 % | 81 % |
| window_black | orange barrel, lower body (orange) | 2540 | 14 / 18 / 23 | 123 / 159 / 188 | 238 | 0.93 | 8 % | 66 % | 8 % | 65 % |
| window_black | blue barrel, lid (blue) | 2721 | 98 / 102 / 105 | 91 / 154 / 173 | 225 | -0.88 | 34 % | 35 % | 86 % | 86 % |
| window_black | blue barrel, upper body (blue) | 10361 | 90 / 98 / 104 | 37 / 120 / 180 | 238 | -0.60 | 10 % | 19 % | 55 % | 55 % |
| window_black | blue barrel, stripe (orange) | 4478 | 14 / 22 / 31 | 54 / 108 / 156 | 245 | 0.52 | 2 % | 9 % | 16 % | 20 % |
| window_black | blue barrel, lower body (blue) | 5797 | 95 / 101 / 104 | 156 / 187 / 214 | 224 | -1.23 | 22 % | 31 % | 82 % | 84 % |
| window_glass | orange barrel, lid (orange) | 639 | 2 / 8 / 10 | 100 / 188 / 221 | 179 | 1.23 | 77 % | 77 % | 79 % | 79 % |
| window_glass | orange barrel, upper body (orange) | 3622 | 5 / 6 / 9 | 169 / 210 / 226 | 176 | 1.54 | 96 % | 96 % | 98 % | 98 % |
| window_glass | orange barrel, stripe (blue) | 1631 | 109 / 110 / 112 | 210 / 232 / 239 | 133 | -1.97 | 98 % | 98 % | 97 % | 97 % |
| window_glass | orange barrel, lower body (orange) | 2354 | 5 / 6 / 9 | 190 / 210 / 224 | 165 | 1.53 | 98 % | 98 % | 99 % | 99 % |
| window_glass | blue barrel, lid (blue) | 600 | 108 / 109 / 113 | 156 / 228 / 235 | 162 | -1.91 | 96 % | 96 % | 95 % | 95 % |
| window_glass | blue barrel, upper body (blue) | 3008 | 106 / 109 / 111 | 216 / 230 / 236 | 175 | -1.97 | 99 % | 99 % | 99 % | 99 % |
| window_glass | blue barrel, stripe (orange) | 1408 | 5 / 7 / 8 | 181 / 208 / 223 | 175 | 1.52 | 97 % | 97 % | 98 % | 98 % |
| window_glass | blue barrel, lower body (blue) | 1886 | 109 / 110 / 111 | 224 / 231 / 237 | 150 | -1.97 | 100 % | 100 % | 100 % | 100 % |
| window_light | orange barrel, lid (orange) | 1060 | 0 / 8 / 114 | 55 / 201 / 227 | 147 | 1.37 | 67 % | 67 % | 68 % | 68 % |
| window_light | orange barrel, upper body (orange) | 5232 | 4 / 8 / 10 | 207 / 221 / 231 | 181 | 1.78 | 97 % | 97 % | 97 % | 97 % |
| window_light | orange barrel, stripe (blue) | 2367 | 108 / 111 / 114 | 211 / 232 / 243 | 128 | -1.91 | 96 % | 96 % | 96 % | 96 % |
| window_light | orange barrel, lower body (orange) | 3196 | 4 / 6 / 8 | 217 / 224 / 231 | 169 | 1.81 | 98 % | 98 % | 98 % | 98 % |
| window_light | blue barrel, lid (blue) | 1291 | 104 / 107 / 110 | 105 / 173 / 232 | 107 | -0.95 | 77 % | 77 % | 75 % | 75 % |
| window_light | blue barrel, upper body (blue) | 6971 | 107 / 109 / 113 | 222 / 231 / 241 | 144 | -1.94 | 99 % | 99 % | 99 % | 99 % |
| window_light | blue barrel, stripe (orange) | 3173 | 5 / 7 / 9 | 205 / 223 / 237 | 162 | 1.80 | 96 % | 96 % | 96 % | 96 % |
| window_light | blue barrel, lower body (blue) | 4374 | 108 / 110 / 113 | 226 / 233 / 241 | 125 | -1.96 | 100 % | 100 % | 100 % | 100 % |

## 3. How well each way separates paint from everything else, before any detector runs

Every cell: share of the paint painted / pixels painted off the barrels per frame (above the table band + in the table band). Blue paint = the lid, upper and lower body of plain blue barrels and the stripe of plain orange ones.

### 3a. What is painted blue today, and by the bases



| set | fixed colors | No-correction final | With-correction color step | With-correction final |
|---|---|---|---|---|
| lampwarm3_wood | 0 % / 0 + 0 | 92 % / 0 + 0 | 54 % / 635 + 0 | 69 % / 1003 + 0 |
| lampwarm6_bathtile | 0 % / 0 + 0 | 97 % / 11 + 0 | 71 % / 2478 + 0 | 71 % / 3840 + 0 |
| lampwarm6_glass | 98 % / 2309 + 0 | 98 % / 2311 + 0 | 98 % / 2688 + 0 | 98 % / 2697 + 0 |
| lampwarm6_ottoman | 0 % / 5 + 2 | 66 % / 146 + 2 | 25 % / 160 + 41 | 72 % / 302 + 41 |
| lampwarm6_wood | 0 % / 0 + 0 | 94 % / 19 + 0 | 64 % / 1662 + 0 | 72 % / 6277 + 0 |
| lampmid3_bathtile | 3 % / 0 + 0 | 97 % / 187 + 0 | 66 % / 261 + 0 | 66 % / 795 + 0 |
| lampmid3_glass | 99 % / 3470 + 0 | 99 % / 3495 + 0 | 98 % / 3378 + 30 | 98 % / 3406 + 30 |
| lampmid3_ottoman | 9 % / 0 + 0 | 9 % / 0 + 0 | 15 % / 46 + 0 | 18 % / 71 + 0 |
| lampmid3_wood | 0 % / 0 + 0 | 94 % / 0 + 0 | 51 % / 115 + 0 | 76 % / 120 + 0 |
| lampmid6_bathtile | 6 % / 14 + 0 | 98 % / 18 + 0 | 91 % / 480 + 0 | 91 % / 1104 + 0 |
| lampmid6_glass | 98 % / 3074 + 0 | 98 % / 3081 + 0 | 98 % / 3154 + 0 | 98 % / 3159 + 0 |
| lampmid6_ottoman | 48 % / 206 + 0 | 63 % / 213 + 0 | 75 % / 409 + 9 | 76 % / 418 + 9 |
| lampmid6_wood | 1 % / 2 + 0 | 94 % / 29 + 0 | 79 % / 672 + 0 | 79 % / 4032 + 0 |
| lampcool3_wood | 10 % / 0 + 0 | 94 % / 50 + 0 | 56 % / 18 + 0 | 71 % / 1566 + 0 |
| lampcool6_bathtile | 40 % / 469 + 0 | 40 % / 718 + 0 | 95 % / 747 + 0 | 95 % / 1186 + 0 |
| lampcool6_glass | 99 % / 3765 + 0 | 99 % / 3849 + 0 | 99 % / 3627 + 14 | 99 % / 3733 + 14 |
| lampcool6_ottoman | 67 % / 859 + 0 | 81 % / 873 + 0 | 84 % / 910 + 9 | 86 % / 930 + 9 |
| lampcool6_wood | 26 % / 24 + 0 | 94 % / 205 + 0 | 84 % / 94 + 0 | 84 % / 3043 + 0 |
| both_abpgray | 88 % / 3128 + 0 | 94 % / 3264 + 0 | 91 % / 3418 + 0 | 96 % / 3630 + 8 |
| campus_light | 66 % / 628 + 0 | 66 % / 659 + 0 | 67 % / 704 + 0 | 67 % / 745 + 0 |
| overheaddim_palewood | 92 % / 597 + 0 | 92 % / 638 + 0 | 93 % / 885 + 2 | 93 % / 1312 + 2 |
| window_abpwhite | 97 % / 2375 + 0 | 97 % / 2382 + 0 | 98 % / 3296 + 27 | 98 % / 3336 + 27 |
| window_black | 20 % / 18 + 0 | 30 % / 42 + 0 | 66 % / 42 + 0 | 70 % / 42 + 0 |
| window_glass | 99 % / 6066 + 0 | 99 % / 6186 + 0 | 99 % / 5106 + 1944 | 99 % / 5302 + 1944 |
| window_light | 97 % / 53 + 0 | 97 % / 53 + 0 | 97 % / 22 + 0 | 97 % / 23 + 0 |

### 3b. A lower blue saturation floor everywhere (hue 95 to 119, brightness at least 40): plain wider ranges

The floor that holds lamp-lit blue (25 to 45) paints tens of thousands of pixels of wall, white table and glass table in daylight; under the mid and warm lamps it paints almost nothing off the barrels.

| set | S >= 25 | S >= 35 | S >= 45 | S >= 60 | S >= 80 | S >= 113 |
|---|---|---|---|---|---|---|
| lampwarm3_wood | 13 % / 101 + 0 | 8 % / 66 + 0 | 4 % / 43 + 0 | 1 % / 26 + 0 | 0 % / 8 + 0 | 0 % / 0 + 0 |
| lampwarm6_bathtile | 3 % / 7 + 0 | 3 % / 5 + 0 | 2 % / 5 + 0 | 0 % / 5 + 0 | 0 % / 0 + 0 | 0 % / 0 + 0 |
| lampwarm6_glass | 98 % / 3902 + 0 | 98 % / 3534 + 0 | 98 % / 3191 + 0 | 98 % / 2855 + 0 | 98 % / 2713 + 0 | 98 % / 2343 + 0 |
| lampwarm6_ottoman | 52 % / 87 + 27 | 48 % / 80 + 25 | 41 % / 75 + 11 | 29 % / 57 + 9 | 11 % / 30 + 5 | 0 % / 5 + 2 |
| lampwarm6_wood | 7 % / 51 + 0 | 5 % / 40 + 0 | 3 % / 29 + 0 | 1 % / 19 + 0 | 0 % / 10 + 0 | 0 % / 0 + 0 |
| lampmid3_bathtile | 53 % / 78 + 0 | 49 % / 62 + 0 | 40 % / 53 + 0 | 26 % / 43 + 0 | 17 % / 23 + 0 | 6 % / 0 + 0 |
| lampmid3_glass | 99 % / 76032 + 47602 | 99 % / 29177 + 27803 | 99 % / 13054 + 11867 | 99 % / 6830 + 2222 | 99 % / 4537 + 0 | 99 % / 3602 + 0 |
| lampmid3_ottoman | 15 % / 2 + 0 | 15 % / 2 + 0 | 15 % / 0 + 0 | 14 % / 0 + 0 | 13 % / 0 + 0 | 10 % / 0 + 0 |
| lampmid3_wood | 50 % / 99 + 0 | 41 % / 58 + 0 | 31 % / 38 + 0 | 17 % / 18 + 0 | 5 % / 10 + 0 | 0 % / 0 + 0 |
| lampmid6_bathtile | 71 % / 139 + 0 | 70 % / 135 + 0 | 68 % / 130 + 0 | 56 % / 126 + 0 | 43 % / 55 + 0 | 17 % / 14 + 0 |
| lampmid6_glass | 99 % / 8162 + 784 | 99 % / 6555 + 130 | 99 % / 5623 + 5 | 99 % / 4373 + 0 | 99 % / 3666 + 0 | 99 % / 3189 + 0 |
| lampmid6_ottoman | 81 % / 437 + 5 | 81 % / 418 + 2 | 80 % / 384 + 2 | 79 % / 359 + 2 | 75 % / 327 + 0 | 55 % / 206 + 0 |
| lampmid6_wood | 47 % / 80 + 0 | 43 % / 56 + 0 | 40 % / 35 + 0 | 33 % / 21 + 0 | 23 % / 11 + 0 | 1 % / 2 + 0 |
| lampcool3_wood | 71 % / 2928 + 11 | 64 % / 2115 + 3 | 53 % / 1016 + 3 | 47 % / 214 + 0 | 37 % / 24 + 0 | 14 % / 2 + 0 |
| lampcool6_bathtile | 96 % / 757 + 0 | 96 % / 747 + 0 | 96 % / 729 + 0 | 96 % / 697 + 0 | 96 % / 638 + 0 | 95 % / 471 + 0 |
| lampcool6_glass | 99 % / 128967 + 45863 | 99 % / 127362 + 45863 | 99 % / 84571 + 45778 | 99 % / 16176 + 20338 | 99 % / 6085 + 1017 | 99 % / 4002 + 0 |
| lampcool6_ottoman | 88 % / 3547 + 0 | 88 % / 3157 + 0 | 88 % / 2862 + 0 | 88 % / 2190 + 0 | 88 % / 1529 + 0 | 85 % / 871 + 0 |
| lampcool6_wood | 84 % / 3637 + 3 | 81 % / 3354 + 0 | 77 % / 2238 + 0 | 69 % / 728 + 0 | 58 % / 232 + 0 | 43 % / 30 + 0 |
| both_abpgray | 91 % / 6836 + 86 | 91 % / 5182 + 48 | 91 % / 4502 + 16 | 91 % / 3920 + 8 | 90 % / 3556 + 2 | 89 % / 3168 + 0 |
| campus_light | 70 % / 9573 + 2578 | 70 % / 6968 + 77 | 69 % / 5579 + 0 | 69 % / 2798 + 0 | 69 % / 1054 + 0 | 67 % / 653 + 0 |
| overheaddim_palewood | 93 % / 2921 + 0 | 93 % / 2782 + 0 | 93 % / 2631 + 0 | 93 % / 2510 + 0 | 93 % / 2379 + 0 | 92 % / 2208 + 0 |
| window_abpwhite | 98 % / 7750 + 67 | 98 % / 6076 + 40 | 98 % / 5213 + 11 | 98 % / 4459 + 5 | 98 % / 3681 + 3 | 97 % / 2462 + 0 |
| window_black | 80 % / 837 + 0 | 80 % / 555 + 0 | 80 % / 414 + 0 | 79 % / 302 + 0 | 77 % / 206 + 0 | 71 % / 18 + 0 |
| window_glass | 99 % / 157664 + 56304 | 99 % / 155750 + 56304 | 99 % / 130058 + 56282 | 99 % / 54464 + 46140 | 99 % / 19804 + 15220 | 99 % / 6244 + 0 |
| window_light | 99 % / 43465 + 0 | 99 % / 41332 + 0 | 99 % / 40526 + 0 | 99 % / 36212 + 0 | 98 % / 26939 + 0 | 97 % / 1650 + 0 |

### 3c. Rule 1, blue follows the light (w0 0.1, limits down to hue 80, saturation 25; before the size guard)



| set | fixed colors | fixed colors + rule 1 | rule 1's new paint alone |
|---|---|---|---|
| lampwarm3_wood | 0 % / 0 + 0 | 16 % / 130 + 0 | 16 % / 130 + 0 |
| lampwarm6_bathtile | 0 % / 0 + 0 | 12 % / 7 + 0 | 12 % / 7 + 0 |
| lampwarm6_glass | 98 % / 2309 + 0 | 98 % / 2309 + 0 | 0 % / 0 + 0 |
| lampwarm6_ottoman | 0 % / 5 + 2 | 56 % / 96 + 27 | 56 % / 91 + 25 |
| lampwarm6_wood | 0 % / 0 + 0 | 11 % / 62 + 0 | 11 % / 62 + 0 |
| lampmid3_bathtile | 3 % / 0 + 0 | 59 % / 98 + 0 | 56 % / 98 + 0 |
| lampmid3_glass | 99 % / 3470 + 0 | 99 % / 3470 + 0 | 0 % / 0 + 0 |
| lampmid3_ottoman | 9 % / 0 + 0 | 9 % / 0 + 0 | 0 % / 0 + 0 |
| lampmid3_wood | 0 % / 0 + 0 | 4 % / 6 + 0 | 4 % / 6 + 0 |
| lampmid6_bathtile | 6 % / 14 + 0 | 88 % / 139 + 0 | 82 % / 126 + 0 |
| lampmid6_glass | 98 % / 3074 + 0 | 98 % / 3074 + 0 | 0 % / 0 + 0 |
| lampmid6_ottoman | 48 % / 206 + 0 | 81 % / 309 + 0 | 33 % / 103 + 0 |
| lampmid6_wood | 1 % / 2 + 0 | 50 % / 59 + 0 | 50 % / 58 + 0 |
| lampcool3_wood | 10 % / 0 + 0 | 10 % / 0 + 0 | 0 % / 0 + 0 |
| lampcool6_bathtile | 40 % / 469 + 0 | 40 % / 469 + 0 | 0 % / 0 + 0 |
| lampcool6_glass | 99 % / 3765 + 0 | 99 % / 3765 + 0 | 0 % / 0 + 0 |
| lampcool6_ottoman | 67 % / 859 + 0 | 67 % / 859 + 0 | 0 % / 0 + 0 |
| lampcool6_wood | 26 % / 24 + 0 | 26 % / 24 + 0 | 0 % / 0 + 0 |
| both_abpgray | 88 % / 3128 + 0 | 88 % / 3128 + 0 | 0 % / 0 + 0 |
| campus_light | 66 % / 628 + 0 | 66 % / 628 + 0 | 0 % / 0 + 0 |
| overheaddim_palewood | 92 % / 597 + 0 | 92 % / 597 + 0 | 0 % / 0 + 0 |
| window_abpwhite | 97 % / 2375 + 0 | 97 % / 2375 + 0 | 0 % / 0 + 0 |
| window_black | 20 % / 18 + 0 | 20 % / 18 + 0 | 0 % / 0 + 0 |
| window_glass | 99 % / 6066 + 0 | 99 % / 6066 + 0 | 0 % / 0 + 0 |
| window_light | 97 % / 53 + 0 | 97 % / 53 + 0 | 0 % / 0 + 0 |

### 3d. The same blue windows by the light reading (all frames of a bin pooled): new pixels off the barrels per frame, 90th percentile / largest frame (share of the target blue paint inside the window)

Target blue paint = the plain parts above and the middle of blue barrels that are cut or held, not hidden. New = not painted blue by the fixed colors.

| light reading | frames | places | hue 95, S 60 | hue 95, S 35 | hue 95, S 25 | hue 80, S 35 | hue 80, S 25 |
|---|---|---|---|---|---|---|---|
| -0.40 to 0.02 | 120 | abp_gray, abp_white, campus_study, home_black, home_glass, home_ottoman, home_white, home_wooddesk, uc_palewood | 43379 / 149968 (86 %) | 172259 / 229488 (86 %) | 175616 / 230160 (86 %) | 189728 / 229856 (87 %) | 191880 / 230640 (87 %) |
| 0.02 to 0.06 | 24 | home_glass, home_ottoman, home_wooddesk | 70 / 4256 (83 %) | 203 / 7696 (87 %) | 285 / 10576 (87 %) | 251 / 8416 (87 %) | 376 / 12784 (88 %) |
| 0.06 to 0.10 | 13 | home_bathtile, home_glass, home_ottoman, home_wooddesk | 710 / 1792 (64 %) | 826 / 2192 (69 %) | 845 / 2432 (71 %) | 1549 / 2720 (70 %) | 1587 / 3056 (71 %) |
| 0.10 to 0.15 | 15 | home_ottoman, home_wooddesk | 234 / 736 (69 %) | 346 / 944 (78 %) | 358 / 1072 (81 %) | 362 / 976 (79 %) | 387 / 1152 (82 %) |
| 0.15 to 0.20 | 25 | home_bathtile, home_ottoman, home_wooddesk | 96 / 128 (44 %) | 163 / 176 (51 %) | 186 / 256 (55 %) | 208 / 240 (57 %) | 253 / 288 (69 %) |
| 0.20 to 0.30 | 27 | home_bathtile, home_ottoman, home_wooddesk | 192 / 336 (17 %) | 269 / 352 (25 %) | 285 / 384 (27 %) | 275 / 352 (55 %) | 298 / 400 (58 %) |
| 0.30 to 0.40 | 7 | home_bathtile | 16 / 16 (0 %) | 16 / 16 (3 %) | 22 / 32 (3 %) | 16 / 16 (9 %) | 22 / 32 (11 %) |

### 3e. Bluer than both sides, per pixel, before the size guard (and not reddish: q under 0.8), by the light reading

New pixels off the barrels per frame: median / 90th percentile / largest frame; frames over 400 px; share of the target blue paint painted (of the target paint No-correction's final mask does not have).

| light reading at least | frames | step 0.5 | step 0.6 | step 0.8 | step 1.0 |
|---|---|---|---|---|---|
| 0.10 | 74 | 0 / 571 / 1216; 11 over; 36 % (22 %) | 0 / 365 / 896; 6 over; 32 % (22 %) | 0 / 43 / 352; 0 over; 24 % (21 %) | 0 / 0 / 64; 0 over; 18 % (20 %) |
| 0.15 | 59 | 16 / 669 / 1216; 10 over; 36 % (21 %) | 0 / 390 / 896; 6 over; 32 % (21 %) | 0 / 54 / 352; 0 over; 25 % (20 %) | 0 / 0 / 64; 0 over; 18 % (19 %) |
| 0.20 | 34 | 56 / 742 / 800; 7 over; 38 % (20 %) | 24 / 427 / 480; 5 over; 33 % (20 %) | 0 / 70 / 144; 0 over; 25 % (19 %) | 0 / 0 / 32; 0 over; 18 % (19 %) |
| 0.30 | 7 | 0 / 790 / 800; 2 over; 53 % (0 %) | 0 / 480 / 480; 2 over; 48 % (0 %) | 0 / 93 / 112; 0 over; 32 % (0 %) | 0 / 0 / 0; 0 over; 14 % (0 %) |

For comparison, rule 1's full limits (hue 80, saturation 25) in the 59 frames reading 0.15 or more: 48 / 272 / 400; 0 over; 62 % (74 %).

### 3f. Orange: a higher hue limit (hue 3 up to the limit, saturation at least 140): lit orange is the color of the wood and the tile

Cell: share of the lid / of the upper body of plain orange barrels painted, then pixels painted off the barrels per frame (above the band + in the band).

| set | hue <= 13 | hue <= 16 | hue <= 18 | hue <= 20 |
|---|---|---|---|---|
| lampwarm3_wood | 0 % / 3064 + 160 | 26 % / 16978 + 1981 | 78 % / 72920 + 14997 | 89 % / 113342 + 42960 |
| lampwarm6_bathtile | 68 % / 12766 + 2 | 94 % / 36263 + 7 | 96 % / 68491 + 770 | 96 % / 135783 + 26078 |
| lampwarm6_glass | 87 % / 873 + 0 | 87 % / 1152 + 0 | 87 % / 1451 + 0 | 87 % / 1778 + 0 |
| lampwarm6_ottoman | 2 % / 999 + 5 | 6 % / 2601 + 11 | 19 % / 6352 + 16 | 59 % / 10921 + 21 |
| lampwarm6_wood | 8 % / 4533 + 157 | 16 % / 49830 + 5858 | 26 % / 106027 + 35966 | 44 % / 132632 + 50173 |
| lampmid3_bathtile | 21 % / 2471 + 0 | 66 % / 7543 + 0 | 84 % / 22386 + 18 | 89 % / 54846 + 1767 |
| lampmid3_glass | 81 % / 448 + 0 | 81 % / 553 + 0 | 81 % / 722 + 0 | 82 % / 878 + 0 |
| lampmid3_ottoman | 5 % / 638 + 0 | 93 % / 713 + 0 | 97 % / 766 + 0 | 97 % / 802 + 0 |
| lampmid3_wood | 1 % / 1448 + 14 | 28 % / 11587 + 846 | 67 % / 53557 + 8773 | 73 % / 89763 + 30600 |
| lampmid6_bathtile | 47 % / 4270 + 0 | 92 % / 22933 + 0 | 95 % / 44590 + 16 | 95 % / 90480 + 2992 |
| lampmid6_glass | 85 % / 603 + 0 | 85 % / 777 + 0 | 85 % / 939 + 0 | 85 % / 1136 + 0 |
| lampmid6_ottoman | 2 % / 725 + 0 | 5 % / 937 + 0 | 16 % / 1509 + 0 | 48 % / 2494 + 0 |
| lampmid6_wood | 3 % / 2771 + 21 | 14 % / 10448 + 574 | 23 % / 58144 + 9034 | 40 % / 112267 + 41074 |
| lampcool3_wood | 0 % / 578 + 2 | 15 % / 2056 + 18 | 44 % / 7621 + 299 | 52 % / 30978 + 3050 |
| lampcool6_bathtile | 20 % / 887 + 0 | 48 % / 1369 + 0 | 71 % / 3703 + 0 | 75 % / 6917 + 0 |
| lampcool6_glass | 79 % / 341 + 0 | 79 % / 407 + 0 | 79 % / 464 + 0 | 79 % / 574 + 0 |
| lampcool6_ottoman | 0 % / 242 + 0 | 5 % / 261 + 0 | 44 % / 265 + 0 | 86 % / 267 + 0 |
| lampcool6_wood | 0 % / 709 + 3 | 4 % / 2190 + 13 | 12 % / 6747 + 282 | 23 % / 35800 + 3386 |
| both_abpgray | 2 % / 1232 + 4 | 3 % / 1236 + 4 | 4 % / 1236 + 4 | 4 % / 1236 + 4 |
| campus_light | 49 % / 645 + 0 | 49 % / 731 + 0 | 49 % / 777 + 0 | 49 % / 798 + 0 |
| overheaddim_palewood | 65 % / 11257 + 8896 | 66 % / 13045 + 11499 | 66 % / 13232 + 11984 | 66 % / 13271 + 12142 |
| window_abpwhite | 46 % / 1459 + 22 | 46 % / 2967 + 26 | 46 % / 7189 + 28 | 46 % / 12340 + 52 |
| window_black | 2 % / 0 + 0 | 14 % / 26 + 0 | 49 % / 91 + 0 | 64 % / 128 + 0 |
| window_glass | 77 % / 412 + 0 | 77 % / 480 + 0 | 77 % / 532 + 0 | 77 % / 584 + 0 |
| window_light | 67 % / 144 + 0 | 67 % / 177 + 0 | 67 % / 212 + 0 | 67 % / 240 + 0 |

Lit orange against the table in stage 11's channel (median q): lampwarm3_wood: lid 1.15, upper body 1.49, table 1.26; lampwarm6_bathtile: lid 1.59, upper body 1.78, table 1.40; lampwarm6_glass: lid 1.67, upper body 1.71, table 0.10; lampwarm6_ottoman: lid 1.46, upper body 1.54, table 0.03; lampwarm6_wood: lid 1.44, upper body 1.69, table 1.52; lampmid3_bathtile: lid 1.41, upper body 1.69, table 0.79; lampmid3_glass: lid 1.55, upper body 1.60, table -0.14; lampmid3_ottoman: lid 1.29, upper body 1.31, table 0.00; lampmid3_wood: lid 0.90, upper body 1.34, table 0.91; lampmid6_bathtile: lid 1.37, upper body 1.75, table 0.85; lampmid6_glass: lid 1.62, upper body 1.69, table -0.02; lampmid6_ottoman: lid 1.46, upper body 1.53, table 0.00; lampmid6_wood: lid 1.23, upper body 1.66, table 1.33; lampcool3_wood: lid 0.79, upper body 1.39, table 0.70; lampcool6_bathtile: lid 1.11, upper body 1.72, table 0.35; lampcool6_glass: lid 1.47, upper body 1.56, table -0.25; lampcool6_ottoman: lid 1.19, upper body 1.44, table 0.00; lampcool6_wood: lid 0.93, upper body 1.62, table 0.82.

### 3g. A saturation floor that depends on brightness: saturation of pixels with a blue hue (95 to 119), by brightness

Blue paint (plain parts): saturation 10th percentile / median / 90th. Off the barrels: pixels per frame in that brightness range, and their saturation median / 90th / 99th.

| light | brightness | blue paint pixels | blue paint saturation | off the barrels, px per frame | off the barrels, saturation |
|---|---|---|---|---|---|
| warm lamp | 40 to 59 | 2517 | 31 / 54 / 75 | 117 | 40 / 84 / 169 |
| warm lamp | 60 to 89 | 5445 | 23 / 53 / 96 | 174 | 175 / 207 / 239 |
| warm lamp | 90 to 129 | 5550 | 32 / 118 / 228 | 277 | 175 / 213 / 236 |
| warm lamp | 130 to 255 | 3795 | 202 / 224 / 234 | 276 | 39 / 125 / 199 |
| mid lamp | 40 to 59 | 7460 | 32 / 58 / 133 | 238 | 59 / 103 / 162 |
| mid lamp | 60 to 89 | 15589 | 31 / 73 / 151 | 293 | 106 / 217 / 249 |
| mid lamp | 90 to 129 | 16377 | 67 / 120 / 230 | 991 | 118 / 229 / 244 |
| mid lamp | 130 to 255 | 11758 | 79 / 227 / 236 | 19284 | 30 / 47 / 80 |
| cool lamp | 40 to 59 | 5417 | 32 / 43 / 166 | 403 | 62 / 121 / 208 |
| cool lamp | 60 to 89 | 14950 | 55 / 145 / 213 | 602 | 70 / 169 / 243 |
| cool lamp | 90 to 129 | 14683 | 104 / 177 / 228 | 1228 | 98 / 235 / 247 |
| cool lamp | 130 to 255 | 13093 | 107 / 183 / 233 | 30225 | 50 / 65 / 84 |
| window, overhead | 40 to 59 | 2114 | 158 / 223 / 251 | 1299 | 73 / 200 / 255 |
| window, overhead | 60 to 89 | 9342 | 168 / 225 / 243 | 2411 | 86 / 138 / 242 |
| window, overhead | 90 to 129 | 20259 | 153 / 228 / 241 | 7100 | 87 / 104 / 238 |
| window, overhead | 130 to 255 | 70813 | 144 / 223 / 235 | 33868 | 46 / 77 / 164 |

## 4. The barrels the best versions miss that are hidden, cut or held: their colors and what would paint them

The middle of the label box (60 % of the width, rows 15 % to 90 %); a hidden barrel's box also holds what hides it. State: Current / No-correction / With-correction (f found, o a box that is off, m missed).
Hue and saturation: quartiles. Own color painted: fixed colors / No-correction final / With-correction color step / With-correction final.

| frame | barrel | flags | state | light reading | hue | saturation | brightness | own color painted | rule 1 would paint blue | bluer than both sides by 0.8 |
|---|---|---|---|---|---|---|---|---|---|---|
| both_abpgray_edge_01 | blue | truncated | foo | -0.01 | 7 / 110 / 119 | 226 / 233 / 244 | 108 | 49 / 49 / 50 / 50 % | 49 % | 0 % |
| lampcool3_wood_held_01 | blue | held no_stripe truncated | mmf | 0.05 | 101 / 102 / 102 | 146 / 155 / 166 | 137 | 19 / 19 / 98 / 98 % | 19 % | 24 % |
| lampcool3_wood_occl_01 | blue | bottom_estimated occluded | mmf | 0.06 | 11 / 102 / 111 | 86 / 106 / 142 | 103 | 12 / 12 / 38 / 38 % | 12 % | 21 % |
| lampcool3_wood_occl_04 | orange | bottom_estimated no_stripe occluded | ffm | 0.05 | 13 / 16 / 105 | 121 / 147 / 194 | 149 | 24 / 24 / 17 / 18 % | 16 % | 16 % |
| lampcool6_wood_clutter_01 | orange | occluded | mmf | 0.06 | 11 / 13 / 16 | 112 / 201 / 211 | 157 | 44 / 44 / 40 / 40 % | 1 % | 0 % |
| lampcool6_wood_core_01 | orange | truncated | ooo | 0.05 | 13 / 15 / 18 | 129 / 210 / 215 | 160 | 26 / 72 / 71 / 71 % | 7 % | 0 % |
| lampcool6_wood_held_01 | blue | held no_stripe truncated | mmf | 0.05 | 99 / 100 / 101 | 170 / 182 / 195 | 198 | 2 / 2 / 98 / 98 % | 2 % | 25 % |
| lampcool6_wood_occl_01 | blue | bottom_estimated occluded | mmf | 0.06 | 12 / 103 / 117 | 98 / 126 / 161 | 146 | 21 / 21 / 36 / 36 % | 21 % | 24 % |
| lampcool6_wood_occl_04 | orange | bottom_estimated no_stripe occluded | oom | 0.05 | 14 / 20 / 103 | 138 / 171 / 211 | 206 | 17 / 17 / 20 / 20 % | 19 % | 31 % |
| lampmid3_bathtile_occl_02 | orange | occluded | mmm | 0.19 | 10 / 13 / 18 | 125 / 158 / 208 | 122 | 49 / 49 / 38 / 38 % | 6 % | 0 % |
| lampmid3_ottoman_clutter_01 | blue | occluded | mmm | 0.07 | 0 / 13 / 107 | 0 / 85 / 140 | 35 | 6 / 6 / 12 / 21 % | 6 % | 0 % |
| lampmid3_ottoman_clutter_01 | orange | bottom_estimated occluded | mmm | 0.07 | 0 / 11 / 15 | 0 / 130 / 188 | 47 | 26 / 45 / 15 / 41 % | 0 % | 0 % |
| lampmid3_ottoman_edge_01 | blue | truncated | mmm | 0.00 | 0 / 0 / 13 | 0 / 0 / 166 | 22 | 0 / 0 / 1 / 1 % | 0 % | 0 % |
| lampmid3_ottoman_occl_02 | orange | occluded | mmm | 0.13 | 12 / 14 / 19 | 71 / 109 / 196 | 58 | 27 / 27 / 13 / 13 % | 0 % | 0 % |
| lampmid3_wood_clutter_01 | orange | occluded | mmf | 0.11 | 11 / 13 / 14 | 82 / 173 / 194 | 129 | 51 / 51 / 21 / 21 % | 0 % | 0 % |
| lampmid3_wood_held_01 | blue | held no_stripe truncated | mmf | 0.12 | 99 / 101 / 102 | 87 / 96 / 106 | 120 | 5 / 5 / 98 / 98 % | 94 % | 24 % |
| lampmid3_wood_occl_01 | blue | bottom_estimated occluded | mmm | 0.13 | 8 / 13 / 95 | 51 / 116 / 150 | 114 | 0 / 0 / 20 / 20 % | 2 % | 19 % |
| lampmid3_wood_occl_02 | orange | bottom_estimated occluded | ffm | 0.12 | 12 / 14 / 35 | 53 / 143 / 183 | 141 | 29 / 29 / 15 / 33 % | 2 % | 0 % |
| lampmid3_wood_occl_04 | orange | bottom_estimated no_stripe occluded | mmm | 0.12 | 13 / 15 / 103 | 77 / 167 / 192 | 178 | 25 / 27 / 16 / 17 % | 13 % | 16 % |
| lampmid6_bathtile_occl_02 | orange | occluded | mmf | 0.22 | 8 / 10 / 18 | 136 / 158 / 210 | 129 | 51 / 51 / 37 / 37 % | 7 % | 0 % |
| lampmid6_ottoman_clutter_01 | blue | occluded | mmf | 0.16 | 14 / 103 / 106 | 88 / 126 / 170 | 115 | 24 / 24 / 37 / 37 % | 49 % | 0 % |
| lampmid6_wood_core_01 | orange | truncated | mmm | 0.16 | 11 / 13 / 16 | 110 / 212 / 217 | 176 | 55 / 67 / 48 / 66 % | 7 % | 0 % |
| lampmid6_wood_held_01 | blue | held no_stripe truncated | mmf | 0.16 | 98 / 99 / 100 | 105 / 118 / 130 | 168 | 1 / 1 / 98 / 98 % | 98 % | 24 % |
| lampmid6_wood_occl_01 | blue | bottom_estimated occluded | mmf | 0.16 | 7 / 12 / 105 | 70 / 126 / 178 | 155 | 0 / 0 / 35 / 35 % | 28 % | 23 % |
| lampmid6_wood_occl_04 | orange | bottom_estimated no_stripe occluded | ooo | 0.16 | 13 / 18 / 101 | 87 / 197 / 212 | 217 | 34 / 34 / 27 / 27 % | 42 % | 32 % |
| lampwarm3_wood_core_01 | orange | truncated | moo | 0.18 | 14 / 15 / 17 | 117 / 210 / 214 | 132 | 12 / 72 / 7 / 71 % | 0 % | 0 % |
| lampwarm3_wood_held_01 | blue | held no_stripe truncated | mmf | 0.17 | 80 / 90 / 95 | 29 / 33 / 43 | 96 | 0 / 0 / 97 / 97 % | 74 % | 23 % |
| lampwarm3_wood_occl_01 | blue | bottom_estimated occluded | mmm | 0.18 | 8 / 12 / 90 | 34 / 138 / 167 | 110 | 0 / 0 / 24 / 24 % | 13 % | 21 % |
| lampwarm3_wood_occl_02 | orange | bottom_estimated occluded | mmm | 0.18 | 13 / 14 / 19 | 49 / 162 / 199 | 143 | 19 / 19 / 10 / 33 % | 5 % | 1 % |
| lampwarm3_wood_occl_04 | orange | bottom_estimated no_stripe occluded | mom | 0.18 | 13 / 16 / 88 | 37 / 179 / 206 | 181 | 28 / 28 / 19 / 19 % | 21 % | 26 % |
| lampwarm6_bathtile_occl_02 | orange | occluded | mmm | 0.34 | 8 / 9 / 15 | 176 / 196 / 214 | 140 | 62 / 62 / 35 / 35 % | 0 % | 0 % |
| lampwarm6_ottoman_clutter_01 | blue | occluded | mmm | 0.26 | 13 / 30 / 101 | 35 / 69 / 193 | 92 | 0 / 0 / 10 / 10 % | 31 % | 0 % |
| lampwarm6_wood_close_01 | blue | truncated | mmf | 0.08 | 105 / 107 / 111 | 70 / 110 / 133 | 97 | 45 / 45 / 97 / 98 % | 45 % | 38 % |
| lampwarm6_wood_clutter_01 | orange | occluded | mmf | 0.24 | 9 / 11 / 13 | 156 / 212 / 217 | 184 | 63 / 68 / 48 / 55 % | 0 % | 0 % |
| lampwarm6_wood_core_01 | orange | truncated | mmm | 0.26 | 11 / 12 / 15 | 166 / 214 / 219 | 184 | 60 / 64 / 55 / 63 % | 0 % | 0 % |
| lampwarm6_wood_held_01 | blue | held no_stripe truncated | mmf | 0.25 | 80 / 85 / 89 | 43 / 52 / 65 | 126 | 0 / 0 / 98 / 98 % | 76 % | 24 % |
| lampwarm6_wood_occl_01 | blue | bottom_estimated occluded | mmm | 0.25 | 9 / 11 / 30 | 42 / 160 / 192 | 154 | 0 / 0 / 24 / 24 % | 3 % | 24 % |
| lampwarm6_wood_occl_04 | orange | bottom_estimated no_stripe occluded | oom | 0.25 | 12 / 16 / 91 | 34 / 204 / 215 | 216 | 38 / 38 / 30 / 30 % | 19 % | 37 % |
| overheaddim_palewood_edge_01 | blue | truncated | mmm | -0.01 | 4 / 103 / 114 | 113 / 162 / 216 | 63 | 22 / 24 / 27 / 29 % | 22 % | 0 % |
| overheaddim_palewood_occl_02 | orange | occluded | mmm | -0.01 | 0 / 4 / 108 | 61 / 169 / 219 | 53 | 20 / 20 / 19 / 19 % | 10 % | 7 % |
| window_abpwhite_occlx_02 | orange | occluded | mmm | -0.04 | 0 / 0 / 32 | 0 / 59 / 175 | 14 | 14 / 16 / 14 / 16 % | 5 % | 0 % |
| window_abpwhite_occlx_03 | orange | occluded | mmm | -0.04 | 0 / 8 / 63 | 0 / 109 / 202 | 15 | 19 / 19 / 19 / 19 % | 7 % | 1 % |
| window_abpwhite_occlx_06 | orange | bottom_estimated occluded | ooo | -0.04 | 6 / 10 / 108 | 110 / 188 / 221 | 176 | 39 / 65 / 38 / 65 % | 29 % | 23 % |
| window_abpwhite_occlx_10 | orange | bottom_estimated occluded | mmm | -0.04 | 6 / 8 / 9 | 196 / 217 / 226 | 175 | 82 / 82 / 81 / 81 % | 10 % | 0 % |
| window_abpwhite_occlx_19 | orange | bottom_estimated occluded | mmm | -0.03 | 2 / 6 / 8 | 84 / 132 / 190 | 132 | 46 / 46 / 41 / 41 % | 0 % | 0 % |
| window_black_cluster_01 | orange | occluded | mmf | 0.00 | 20 / 28 / 99 | 62 / 100 / 124 | 244 | 1 / 1 / 1 / 31 % | 3 % | 0 % |
| window_black_clutter_02 | orange | truncated | oof | 0.00 | 21 / 28 / 92 | 99 / 142 / 180 | 242 | 3 / 3 / 2 / 41 % | 6 % | 0 % |
| window_black_held_01 | orange | truncated | mfm | 0.00 | 17 / 18 / 22 | 117 / 148 / 165 | 238 | 1 / 79 / 1 / 53 % | 7 % | 0 % |
| window_black_occl_02 | orange | bottom_estimated occluded | mmo | 0.00 | 30 / 87 / 99 | 19 / 76 / 131 | 250 | 0 / 0 / 0 / 2 % | 7 % | 1 % |
| window_black_occl_03 | orange | bottom_estimated occluded | mmf | 0.00 | 28 / 50 / 99 | 17 / 68 / 113 | 252 | 0 / 0 / 0 / 1 % | 6 % | 0 % |
| window_light_cluster_01 | orange | bottom_estimated occluded | mmm | -0.10 | 0 / 5 / 116 | 205 / 230 / 250 | 52 | 17 / 17 / 17 / 17 % | 17 % | 0 % |
