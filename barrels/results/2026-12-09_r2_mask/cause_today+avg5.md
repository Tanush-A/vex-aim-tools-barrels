## Color step `today+avg5`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 75440 (31 % of the boxes) | 54538 | 20902 | 27.7 % | 6.71 |
| campus gray table | 8 | 131473 (69 % of the boxes) | 125040 | 6433 | 4.9 % | 1.21 |
| campus white (ABP), daylight | 17 | 77351 (68 % of the boxes) | 75992 | 1359 | 1.8 % | 0.42 |
| campus white, daylight | 21 | 244276 (74 % of the boxes) | 236562 | 7714 | 3.2 % | 0.78 |
| glass table, daylight | 8 | 85803 (79 % of the boxes) | 83484 | 2319 | 2.7 % | 0.66 |
| home white, daylight | 16 | 160164 (80 % of the boxes) | 156947 | 3217 | 2.0 % | 0.50 |
| pale wood, dim overhead | 7 | 87026 (76 % of the boxes) | 84602 | 2424 | 2.8 % | 0.70 |
| lamp, bathroom tile | 28 | 268289 (64 % of the boxes) | 245898 | 22391 | 8.3 % | 2.04 |
| lamp, black ottoman | 28 | 134566 (23 % of the boxes) | 93773 | 40793 | 30.3 % | 7.50 |
| lamp, glass table | 28 | 350888 (81 % of the boxes) | 346243 | 4645 | 1.3 % | 0.33 |
| lamp, wood desk, brightness 3 and 6 | 60 | 365189 (30 % of the boxes) | 299215 | 65974 | 18.1 % | 4.44 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 34526 (6 % of the boxes) | 20962 | 13564 | 39.3 % | 10.24 |
| **all, brightness 1 left out** | 231 | 1980465 (50 % of the boxes) | 1802294 | 178171 | 9.0 % | 2.21 |
| all | 261 | 2014991 (44 % of the boxes) | 1823256 | 191735 | 9.5 % | 2.35 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 77 % | 5 % | 14 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 61 % | 2 % | 1 % | 1 % | 31 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 28 % | 9 % | 15 % | 6 % | 12 % | 25 % | 3 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 10 % | 17 % | 21 % | 22 % | 1 % | 22 % | 2 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 44 % | 1 % | 33 % | 1 % | 5 % | 12 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 28 % | 12 % | 21 % | 10 % | 8 % | 18 % | 1 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 47 % | 9 % | 18 % | 1 % | 6 % | 17 % | 1 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 74 % | 2 % | 20 % | 0 % | 3 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 0 % | 69 % | 6 % | 15 % | 0 % | 6 % | 2 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 18 % | 6 % | 45 % | 3 % | 10 % | 15 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 42 % | 7 % | 36 % | 0 % | 14 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 1 % | 75 % | 5 % | 0 % | 0 % | 0 % | 14 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 5 % | 52 % | 8 % | 23 % | 2 % | 9 % | 1 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 14.0 % | 9.6 % | 13.9 % | 16.4 % | 13.7 % | 32.5 % | 37.5 % |
| campus gray table | 2.2 % | 1.8 % | 4.0 % | 6.3 % | 6.3 % | 79.3 % | 8.0 % |
| campus white (ABP), daylight | 0.9 % | 0.6 % | 1.1 % | 1.3 % | 2.9 % | 93.3 % | 2.6 % |
| campus white, daylight | 1.3 % | 1.2 % | 1.8 % | 2.3 % | 5.4 % | 88.0 % | 4.3 % |
| glass table, daylight | 1.2 % | 1.0 % | 1.8 % | 1.7 % | 5.0 % | 89.2 % | 4.0 % |
| home white, daylight | 0.9 % | 0.7 % | 1.1 % | 1.1 % | 3.2 % | 93.0 % | 2.8 % |
| pale wood, dim overhead | 1.3 % | 1.0 % | 2.0 % | 2.6 % | 5.2 % | 87.9 % | 4.3 % |
| lamp, bathroom tile | 4.9 % | 2.4 % | 5.4 % | 8.4 % | 5.9 % | 73.0 % | 12.7 % |
| lamp, black ottoman | 14.3 % | 11.2 % | 13.4 % | 12.2 % | 15.8 % | 33.1 % | 38.9 % |
| lamp, glass table | 0.6 % | 0.5 % | 0.7 % | 0.7 % | 2.4 % | 95.1 % | 1.8 % |
| lamp, wood desk, brightness 3 and 6 | 8.7 % | 6.5 % | 9.5 % | 10.5 % | 12.0 % | 52.7 % | 24.7 % |
| lamp, wood desk, brightness 1 (not a target) | 16.4 % | 16.8 % | 14.2 % | 12.9 % | 19.5 % | 20.3 % | 47.3 % |
| **all, brightness 1 left out** | 4.4 % | 3.2 % | 4.8 % | 5.7 % | 6.9 % | 74.9 % | 12.4 % |
| of which nearest: orange: hue too low (red side) | 0.2 % | 0.2 % | 0.5 % | 0.6 % | 1.2 % | 21.6 % | 0.9 % |
| of which nearest: orange: hue too high (yellow side) | 2.3 % | 1.6 % | 2.6 % | 3.3 % | 3.2 % | 30.1 % | 6.5 % |
| of which nearest: orange: saturation too low | 0.4 % | 0.2 % | 0.2 % | 0.2 % | 0.3 % | 0.8 % | 0.8 % |
| of which nearest: blue: hue too low (green side) | 1.0 % | 0.8 % | 1.2 % | 1.2 % | 1.7 % | 19.3 % | 3.0 % |
| of which nearest: blue: hue too high (purple side) | 0.1 % | 0.1 % | 0.1 % | 0.1 % | 0.1 % | 2.0 % | 0.2 % |
| of which nearest: blue: saturation too low | 0.4 % | 0.3 % | 0.3 % | 0.2 % | 0.4 % | 1.0 % | 1.0 % |
| of which nearest: brightness under 40 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.1 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 17612 | 1.20 | 5.33 |
| 30 to 49 | 79010 | 0.76 | 2.00 |
| 50 to 79 | 234086 | 0.53 | 1.23 |
| 80 to 119 | 565022 | 0.40 | 0.80 |
| 120 to 255 | 1084735 | 0.32 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 73839 | 3.67 | 9.27 |
| 70 to 99 | 158289 | 2.38 | 6.00 |
| 100 to 149 | 630584 | 1.61 | 4.08 |
| 150 to 199 | 774651 | 1.18 | 2.91 |
| 200 to 255 | 341891 | 0.96 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 76 of 1980465 (0.0 %).
