## Color step `n10s1@real`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 142168 (59 % of the boxes) | 123620 | 18548 | 13.0 % | 2.87 |
| campus gray table | 8 | 133607 (70 % of the boxes) | 124452 | 9155 | 6.9 % | 1.61 |
| campus white (ABP), daylight | 17 | 78567 (69 % of the boxes) | 73839 | 4728 | 6.0 % | 1.44 |
| campus white, daylight | 21 | 244473 (74 % of the boxes) | 230537 | 13936 | 5.7 % | 1.36 |
| glass table, daylight | 8 | 86117 (79 % of the boxes) | 81160 | 4957 | 5.8 % | 1.31 |
| home white, daylight | 16 | 158323 (79 % of the boxes) | 151022 | 7301 | 4.6 % | 1.02 |
| pale wood, dim overhead | 7 | 85974 (75 % of the boxes) | 78647 | 7327 | 8.5 % | 1.91 |
| lamp, bathroom tile | 28 | 339798 (81 % of the boxes) | 264988 | 74810 | 22.0 % | 4.91 |
| lamp, black ottoman | 28 | 313882 (54 % of the boxes) | 163352 | 150530 | 48.0 % | 11.34 |
| lamp, glass table | 28 | 356371 (82 % of the boxes) | 316136 | 40235 | 11.3 % | 2.45 |
| lamp, wood desk, brightness 3 and 6 | 60 | 826240 (69 % of the boxes) | 588558 | 237682 | 28.8 % | 6.82 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 69025 (11 % of the boxes) | 11089 | 57936 | 83.9 % | 19.46 |
| **all, brightness 1 left out** | 231 | 2765520 (70 % of the boxes) | 2196311 | 569209 | 20.6 % | 4.79 |
| all | 261 | 2834545 (62 % of the boxes) | 2207400 | 627145 | 22.1 % | 5.15 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 6 % | 30 % | 10 % | 2 % | 4 % | 0 % | 3 % | 21 % | 22 % | 0 % | 0 % | 0 % |
| campus gray table | 55 % | 0 % | 4 % | 0 % | 21 % | 1 % | 1 % | 2 % | 14 % | 1 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 17 % | 0 % | 17 % | 0 % | 22 % | 12 % | 2 % | 9 % | 18 % | 1 % | 0 % | 0 % | 0 % |
| campus white, daylight | 15 % | 0 % | 29 % | 0 % | 7 % | 3 % | 4 % | 6 % | 29 % | 6 % | 0 % | 0 % | 0 % |
| glass table, daylight | 23 % | 0 % | 34 % | 0 % | 8 % | 1 % | 0 % | 6 % | 15 % | 13 % | 0 % | 0 % | 0 % |
| home white, daylight | 29 % | 0 % | 31 % | 0 % | 11 % | 1 % | 2 % | 4 % | 15 % | 7 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 26 % | 0 % | 27 % | 0 % | 8 % | 0 % | 1 % | 5 % | 19 % | 13 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 10 % | 2 % | 21 % | 2 % | 5 % | 3 % | 1 % | 13 % | 38 % | 3 % | 1 % | 0 % | 0 % |
| lamp, black ottoman | 1 % | 16 % | 16 % | 3 % | 2 % | 1 % | 2 % | 9 % | 40 % | 8 % | 2 % | 0 % | 0 % |
| lamp, glass table | 15 % | 0 % | 44 % | 1 % | 9 % | 3 % | 0 % | 13 % | 10 % | 3 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 1 % | 1 % | 17 % | 1 % | 6 % | 7 % | 3 % | 10 % | 46 % | 8 % | 1 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 6 % | 1 % | 17 % | 7 % | 10 % | 2 % | 2 % | 18 % | 30 % | 7 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 5 % | 5 % | 20 % | 2 % | 5 % | 4 % | 2 % | 9 % | 39 % | 7 % | 1 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 3.2 % | 2.6 % | 3.0 % | 2.9 % | 6.3 % | 82.1 % | 8.8 % |
| campus gray table | 2.6 % | 2.2 % | 4.0 % | 3.7 % | 7.9 % | 79.5 % | 8.9 % |
| campus white (ABP), daylight | 2.2 % | 1.7 % | 2.1 % | 2.4 % | 5.6 % | 85.9 % | 6.1 % |
| campus white, daylight | 1.5 % | 1.5 % | 1.9 % | 2.4 % | 5.8 % | 86.9 % | 4.9 % |
| glass table, daylight | 2.0 % | 1.6 % | 2.6 % | 2.7 % | 6.5 % | 84.5 % | 6.2 % |
| home white, daylight | 1.6 % | 1.3 % | 1.8 % | 2.2 % | 5.5 % | 87.6 % | 4.8 % |
| pale wood, dim overhead | 2.5 % | 2.1 % | 2.7 % | 3.1 % | 7.8 % | 81.8 % | 7.3 % |
| lamp, bathroom tile | 3.5 % | 5.5 % | 8.5 % | 11.0 % | 23.3 % | 48.1 % | 17.6 % |
| lamp, black ottoman | 9.6 % | 10.8 % | 12.6 % | 13.2 % | 25.9 % | 27.9 % | 33.0 % |
| lamp, glass table | 3.4 % | 3.4 % | 5.2 % | 7.4 % | 19.0 % | 61.7 % | 11.9 % |
| lamp, wood desk, brightness 3 and 6 | 4.8 % | 6.3 % | 7.9 % | 8.5 % | 14.4 % | 58.0 % | 19.1 % |
| lamp, wood desk, brightness 1 (not a target) | 24.1 % | 27.9 % | 20.1 % | 14.3 % | 10.5 % | 3.1 % | 72.1 % |
| **all, brightness 1 left out** | 4.1 % | 4.8 % | 6.4 % | 7.3 % | 14.7 % | 62.7 % | 15.3 % |
| of which nearest: orange: hue too low (red side) | 0.4 % | 0.7 % | 1.4 % | 1.8 % | 4.1 % | 18.2 % | 2.5 % |
| of which nearest: orange: hue too high (yellow side) | 0.4 % | 0.5 % | 0.7 % | 0.8 % | 1.6 % | 4.3 % | 1.6 % |
| of which nearest: orange: saturation too low | 2.0 % | 1.9 % | 2.3 % | 2.6 % | 4.7 % | 9.3 % | 6.3 % |
| of which nearest: blue: hue too low (green side) | 0.2 % | 0.4 % | 0.4 % | 0.4 % | 1.0 % | 14.6 % | 0.9 % |
| of which nearest: blue: hue too high (purple side) | 0.4 % | 0.7 % | 1.0 % | 1.2 % | 2.6 % | 13.4 % | 2.0 % |
| of which nearest: blue: saturation too low | 0.4 % | 0.5 % | 0.4 % | 0.3 % | 0.4 % | 1.2 % | 1.3 % |
| of which nearest: brightness under 40 | 0.4 % | 0.2 % | 0.1 % | 0.1 % | 0.3 % | 1.7 % | 0.7 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 105698 | 12.83 | 5.33 |
| 30 to 49 | 178604 | 4.63 | 2.00 |
| 50 to 79 | 378162 | 2.13 | 1.23 |
| 80 to 119 | 917300 | 1.26 | 0.80 |
| 120 to 255 | 1185756 | 0.78 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 113495 | 18.41 | 9.27 |
| 70 to 99 | 250732 | 13.11 | 6.00 |
| 100 to 149 | 871759 | 9.46 | 4.08 |
| 150 to 199 | 1151234 | 6.82 | 2.91 |
| 200 to 255 | 366125 | 5.09 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 4790 of 2765520 (0.2 %).
