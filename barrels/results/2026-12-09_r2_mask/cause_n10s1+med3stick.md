## Color step `n10s1+med3stick`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 138585 (57 % of the boxes) | 130896 | 7689 | 5.5 % | 1.32 |
| campus gray table | 8 | 135653 (71 % of the boxes) | 131074 | 4579 | 3.4 % | 0.93 |
| campus white (ABP), daylight | 17 | 80220 (71 % of the boxes) | 78479 | 1741 | 2.2 % | 0.58 |
| campus white, daylight | 21 | 248060 (75 % of the boxes) | 243779 | 4281 | 1.7 % | 0.44 |
| glass table, daylight | 8 | 86714 (80 % of the boxes) | 85405 | 1309 | 1.5 % | 0.39 |
| home white, daylight | 16 | 160582 (81 % of the boxes) | 158365 | 2217 | 1.4 % | 0.36 |
| pale wood, dim overhead | 7 | 86212 (76 % of the boxes) | 84037 | 2175 | 2.5 % | 0.68 |
| lamp, bathroom tile | 28 | 329357 (78 % of the boxes) | 320075 | 9282 | 2.8 % | 0.71 |
| lamp, black ottoman | 28 | 281051 (48 % of the boxes) | 234601 | 46450 | 16.5 % | 3.93 |
| lamp, glass table | 28 | 351343 (81 % of the boxes) | 347366 | 3977 | 1.1 % | 0.30 |
| lamp, wood desk, brightness 3 and 6 | 60 | 772962 (64 % of the boxes) | 706296 | 66666 | 8.6 % | 2.29 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 52480 (9 % of the boxes) | 31089 | 21391 | 40.8 % | 10.07 |
| **all, brightness 1 left out** | 231 | 2670739 (68 % of the boxes) | 2520373 | 150366 | 5.6 % | 1.43 |
| all | 261 | 2723219 (60 % of the boxes) | 2551462 | 171757 | 6.3 % | 1.60 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 19 % | 29 % | 19 % | 2 % | 5 % | 0 % | 2 % | 0 % | 0 % | 0 % | 23 % | 0 % |
| campus gray table | 30 % | 0 % | 2 % | 0 % | 24 % | 3 % | 0 % | 1 % | 0 % | 0 % | 0 % | 40 % | 0 % |
| campus white (ABP), daylight | 14 % | 0 % | 11 % | 0 % | 16 % | 21 % | 1 % | 4 % | 0 % | 0 % | 0 % | 32 % | 0 % |
| campus white, daylight | 11 % | 1 % | 29 % | 1 % | 8 % | 8 % | 3 % | 5 % | 0 % | 0 % | 0 % | 35 % | 0 % |
| glass table, daylight | 20 % | 0 % | 47 % | 0 % | 7 % | 2 % | 0 % | 5 % | 0 % | 0 % | 0 % | 20 % | 0 % |
| home white, daylight | 26 % | 0 % | 31 % | 0 % | 7 % | 1 % | 1 % | 2 % | 0 % | 0 % | 0 % | 32 % | 0 % |
| pale wood, dim overhead | 27 % | 0 % | 29 % | 0 % | 6 % | 0 % | 1 % | 4 % | 0 % | 0 % | 0 % | 32 % | 0 % |
| lamp, bathroom tile | 4 % | 2 % | 18 % | 1 % | 11 % | 6 % | 1 % | 3 % | 0 % | 0 % | 0 % | 54 % | 0 % |
| lamp, black ottoman | 0 % | 33 % | 10 % | 0 % | 1 % | 1 % | 1 % | 1 % | 0 % | 0 % | 0 % | 53 % | 0 % |
| lamp, glass table | 10 % | 1 % | 57 % | 0 % | 8 % | 7 % | 0 % | 3 % | 0 % | 0 % | 0 % | 14 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 1 % | 7 % | 0 % | 10 % | 15 % | 2 % | 5 % | 0 % | 0 % | 0 % | 59 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 1 % | 1 % | 14 % | 2 % | 3 % | 1 % | 1 % | 14 % | 0 % | 0 % | 0 % | 62 % | 0 % |
| **all, brightness 1 left out** | 3 % | 12 % | 13 % | 1 % | 7 % | 8 % | 1 % | 4 % | 0 % | 0 % | 0 % | 51 % | 0 % |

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
| 0 to 29 | 74383 | 3.32 | 5.33 |
| 30 to 49 | 149775 | 1.27 | 2.00 |
| 50 to 79 | 337408 | 0.84 | 1.23 |
| 80 to 119 | 891782 | 0.58 | 0.80 |
| 120 to 255 | 1217391 | 0.45 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 96462 | 6.85 | 9.27 |
| 70 to 99 | 229691 | 4.28 | 6.00 |
| 100 to 149 | 845581 | 3.01 | 4.08 |
| 150 to 199 | 1139183 | 2.17 | 2.91 |
| 200 to 255 | 356957 | 1.70 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 2791 of 2670739 (0.1 %).
