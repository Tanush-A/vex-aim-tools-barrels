## Color step `n10s1+med3`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 138584 (57 % of the boxes) | 128461 | 10123 | 7.3 % | 1.70 |
| campus gray table | 8 | 135653 (71 % of the boxes) | 127143 | 8510 | 6.3 % | 1.66 |
| campus white (ABP), daylight | 17 | 80220 (71 % of the boxes) | 77457 | 2763 | 3.4 % | 0.84 |
| campus white, daylight | 21 | 248060 (75 % of the boxes) | 238244 | 9816 | 4.0 % | 0.94 |
| glass table, daylight | 8 | 86714 (80 % of the boxes) | 83517 | 3197 | 3.7 % | 0.88 |
| home white, daylight | 16 | 160582 (81 % of the boxes) | 155809 | 4773 | 3.0 % | 0.70 |
| pale wood, dim overhead | 7 | 86212 (76 % of the boxes) | 81395 | 4817 | 5.6 % | 1.35 |
| lamp, bathroom tile | 28 | 329353 (78 % of the boxes) | 312179 | 17174 | 5.2 % | 1.22 |
| lamp, black ottoman | 28 | 281061 (48 % of the boxes) | 217210 | 63851 | 22.7 % | 5.30 |
| lamp, glass table | 28 | 351343 (81 % of the boxes) | 343076 | 8267 | 2.4 % | 0.56 |
| lamp, wood desk, brightness 3 and 6 | 60 | 772893 (64 % of the boxes) | 675670 | 97223 | 12.6 % | 3.15 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 52479 (9 % of the boxes) | 23179 | 29300 | 55.8 % | 13.61 |
| **all, brightness 1 left out** | 231 | 2670675 (68 % of the boxes) | 2440161 | 230514 | 8.6 % | 2.09 |
| all | 261 | 2723154 (60 % of the boxes) | 2463340 | 259814 | 9.5 % | 2.32 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 14 % | 31 % | 14 % | 2 % | 4 % | 0 % | 2 % | 0 % | 0 % | 0 % | 34 % | 0 % |
| campus gray table | 40 % | 0 % | 2 % | 0 % | 30 % | 1 % | 0 % | 1 % | 0 % | 0 % | 0 % | 26 % | 0 % |
| campus white (ABP), daylight | 21 % | 0 % | 15 % | 0 % | 16 % | 13 % | 2 % | 4 % | 0 % | 0 % | 0 % | 27 % | 0 % |
| campus white, daylight | 14 % | 0 % | 30 % | 0 % | 5 % | 3 % | 3 % | 3 % | 0 % | 0 % | 0 % | 41 % | 0 % |
| glass table, daylight | 28 % | 0 % | 43 % | 0 % | 6 % | 1 % | 0 % | 4 % | 0 % | 0 % | 0 % | 19 % | 0 % |
| home white, daylight | 29 % | 0 % | 30 % | 0 % | 9 % | 0 % | 1 % | 1 % | 0 % | 0 % | 0 % | 30 % | 0 % |
| pale wood, dim overhead | 27 % | 0 % | 28 % | 0 % | 6 % | 0 % | 1 % | 3 % | 0 % | 0 % | 0 % | 36 % | 0 % |
| lamp, bathroom tile | 5 % | 1 % | 15 % | 1 % | 8 % | 3 % | 1 % | 2 % | 0 % | 0 % | 0 % | 65 % | 0 % |
| lamp, black ottoman | 1 % | 24 % | 11 % | 0 % | 1 % | 0 % | 1 % | 1 % | 0 % | 0 % | 0 % | 61 % | 0 % |
| lamp, glass table | 14 % | 0 % | 56 % | 0 % | 8 % | 3 % | 0 % | 2 % | 0 % | 0 % | 0 % | 15 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 0 % | 10 % | 0 % | 7 % | 9 % | 2 % | 4 % | 0 % | 0 % | 0 % | 67 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 1 % | 1 % | 13 % | 2 % | 3 % | 1 % | 1 % | 11 % | 0 % | 0 % | 0 % | 69 % | 0 % |
| **all, brightness 1 left out** | 5 % | 7 % | 15 % | 1 % | 6 % | 5 % | 1 % | 3 % | 0 % | 0 % | 0 % | 57 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 2.4 % | 1.5 % | 2.1 % | 2.0 % | 4.4 % | 87.6 % | 6.0 % |
| campus gray table | 2.2 % | 1.8 % | 3.3 % | 3.4 % | 8.0 % | 81.3 % | 7.3 % |
| campus white (ABP), daylight | 1.2 % | 0.8 % | 1.1 % | 1.1 % | 2.7 % | 93.1 % | 3.1 % |
| campus white, daylight | 0.9 % | 0.9 % | 1.2 % | 1.4 % | 3.8 % | 91.8 % | 3.0 % |
| glass table, daylight | 1.3 % | 1.1 % | 1.6 % | 2.3 % | 6.7 % | 87.0 % | 4.0 % |
| home white, daylight | 0.9 % | 0.8 % | 1.1 % | 1.3 % | 3.8 % | 92.1 % | 2.8 % |
| pale wood, dim overhead | 1.6 % | 1.2 % | 1.7 % | 1.9 % | 5.0 % | 88.6 % | 4.5 % |
| lamp, bathroom tile | 0.8 % | 0.7 % | 1.2 % | 1.7 % | 5.2 % | 90.5 % | 2.6 % |
| lamp, black ottoman | 4.0 % | 3.0 % | 4.7 % | 4.6 % | 12.1 % | 71.6 % | 11.7 % |
| lamp, glass table | 0.9 % | 0.7 % | 0.9 % | 1.2 % | 4.6 % | 91.8 % | 2.5 % |
| lamp, wood desk, brightness 3 and 6 | 1.9 % | 1.6 % | 1.8 % | 2.3 % | 5.5 % | 86.9 % | 5.3 % |
| lamp, wood desk, brightness 1 (not a target) | 8.6 % | 5.2 % | 6.7 % | 9.0 % | 20.4 % | 50.1 % | 20.5 % |
| **all, brightness 1 left out** | 1.7 % | 1.4 % | 1.9 % | 2.2 % | 5.8 % | 87.1 % | 4.9 % |
| of which nearest: orange: hue too low (red side) | 0.2 % | 0.2 % | 0.4 % | 0.5 % | 1.9 % | 30.0 % | 0.8 % |
| of which nearest: orange: hue too high (yellow side) | 0.3 % | 0.2 % | 0.4 % | 0.4 % | 1.0 % | 12.1 % | 0.9 % |
| of which nearest: orange: saturation too low | 0.6 % | 0.4 % | 0.5 % | 0.5 % | 1.0 % | 6.6 % | 1.5 % |
| of which nearest: blue: hue too low (green side) | 0.0 % | 0.0 % | 0.1 % | 0.1 % | 0.2 % | 17.1 % | 0.1 % |
| of which nearest: blue: hue too high (purple side) | 0.2 % | 0.2 % | 0.4 % | 0.5 % | 1.3 % | 19.5 % | 0.8 % |
| of which nearest: blue: saturation too low | 0.2 % | 0.2 % | 0.1 % | 0.1 % | 0.2 % | 1.5 % | 0.6 % |
| of which nearest: brightness under 40 | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.1 % | 0.4 % | 0.2 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 74318 | 3.32 | 5.33 |
| 30 to 49 | 149776 | 1.27 | 2.00 |
| 50 to 79 | 337412 | 0.84 | 1.23 |
| 80 to 119 | 891778 | 0.58 | 0.80 |
| 120 to 255 | 1217391 | 0.45 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 96419 | 6.85 | 9.27 |
| 70 to 99 | 229687 | 4.28 | 6.00 |
| 100 to 149 | 845580 | 3.01 | 4.08 |
| 150 to 199 | 1139180 | 2.17 | 2.91 |
| 200 to 255 | 356957 | 1.70 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 2791 of 2670675 (0.1 %).
