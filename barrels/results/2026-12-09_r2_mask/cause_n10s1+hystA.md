## Color step `n10s1+hystA`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 150373 (62 % of the boxes) | 133950 | 16423 | 10.9 % | 2.43 |
| campus gray table | 8 | 140995 (74 % of the boxes) | 132479 | 8516 | 6.0 % | 1.28 |
| campus white (ABP), daylight | 17 | 82693 (73 % of the boxes) | 79175 | 3518 | 4.3 % | 1.00 |
| campus white, daylight | 21 | 255570 (77 % of the boxes) | 245251 | 10319 | 4.0 % | 0.89 |
| glass table, daylight | 8 | 89468 (82 % of the boxes) | 85856 | 3612 | 4.0 % | 0.85 |
| home white, daylight | 16 | 165036 (83 % of the boxes) | 159045 | 5991 | 3.6 % | 0.78 |
| pale wood, dim overhead | 7 | 90551 (79 % of the boxes) | 84538 | 6013 | 6.6 % | 1.45 |
| lamp, bathroom tile | 28 | 346214 (82 % of the boxes) | 322458 | 23756 | 6.9 % | 1.51 |
| lamp, black ottoman | 28 | 327634 (56 % of the boxes) | 232022 | 95612 | 29.2 % | 6.41 |
| lamp, glass table | 28 | 359641 (83 % of the boxes) | 348585 | 11056 | 3.1 % | 0.69 |
| lamp, wood desk, brightness 3 and 6 | 60 | 852215 (71 % of the boxes) | 725706 | 126509 | 14.8 % | 3.28 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 95987 (16 % of the boxes) | 20948 | 75039 | 78.2 % | 13.18 |
| **all, brightness 1 left out** | 231 | 2860390 (73 % of the boxes) | 2549065 | 311325 | 10.9 % | 2.40 |
| all | 261 | 2956377 (65 % of the boxes) | 2570013 | 386364 | 13.1 % | 2.75 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 7 % | 30 % | 11 % | 1 % | 4 % | 0 % | 9 % | 0 % | 0 % | 0 % | 37 % | 0 % |
| campus gray table | 55 % | 0 % | 3 % | 0 % | 17 % | 1 % | 1 % | 6 % | 0 % | 0 % | 0 % | 17 % | 0 % |
| campus white (ABP), daylight | 11 % | 0 % | 16 % | 0 % | 20 % | 14 % | 2 % | 17 % | 0 % | 0 % | 0 % | 19 % | 0 % |
| campus white, daylight | 5 % | 0 % | 35 % | 1 % | 8 % | 5 % | 4 % | 15 % | 0 % | 0 % | 0 % | 26 % | 0 % |
| glass table, daylight | 11 % | 0 % | 38 % | 0 % | 11 % | 5 % | 0 % | 13 % | 0 % | 0 % | 0 % | 21 % | 0 % |
| home white, daylight | 19 % | 0 % | 32 % | 1 % | 10 % | 1 % | 1 % | 7 % | 0 % | 0 % | 0 % | 29 % | 0 % |
| pale wood, dim overhead | 22 % | 0 % | 29 % | 0 % | 8 % | 0 % | 1 % | 11 % | 0 % | 0 % | 0 % | 30 % | 0 % |
| lamp, bathroom tile | 2 % | 1 % | 19 % | 1 % | 8 % | 3 % | 1 % | 9 % | 0 % | 0 % | 0 % | 55 % | 0 % |
| lamp, black ottoman | 0 % | 15 % | 12 % | 1 % | 2 % | 1 % | 2 % | 8 % | 0 % | 0 % | 0 % | 59 % | 0 % |
| lamp, glass table | 7 % | 0 % | 49 % | 0 % | 14 % | 4 % | 0 % | 11 % | 0 % | 0 % | 0 % | 14 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 1 % | 16 % | 0 % | 6 % | 3 % | 1 % | 9 % | 0 % | 0 % | 0 % | 63 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 1 % | 1 % | 7 % | 12 % | 9 % | 3 % | 2 % | 42 % | 0 % | 0 % | 0 % | 23 % | 0 % |
| **all, brightness 1 left out** | 3 % | 5 % | 18 % | 1 % | 6 % | 3 % | 1 % | 9 % | 0 % | 0 % | 0 % | 53 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 7.1 % | 2.3 % | 2.9 % | 3.0 % | 7.9 % | 76.8 % | 12.3 % |
| campus gray table | 5.9 % | 3.0 % | 4.6 % | 5.9 % | 9.7 % | 70.9 % | 13.5 % |
| campus white (ABP), daylight | 3.8 % | 1.4 % | 1.7 % | 1.8 % | 5.0 % | 86.4 % | 6.8 % |
| campus white, daylight | 3.0 % | 1.7 % | 2.2 % | 2.9 % | 9.0 % | 81.2 % | 6.9 % |
| glass table, daylight | 3.7 % | 1.9 % | 3.2 % | 4.5 % | 12.7 % | 74.0 % | 8.8 % |
| home white, daylight | 2.8 % | 1.4 % | 2.0 % | 2.8 % | 8.7 % | 82.3 % | 6.2 % |
| pale wood, dim overhead | 4.9 % | 2.1 % | 2.8 % | 3.7 % | 9.2 % | 77.4 % | 9.7 % |
| lamp, bathroom tile | 2.7 % | 1.6 % | 3.0 % | 4.1 % | 11.9 % | 76.7 % | 7.3 % |
| lamp, black ottoman | 10.4 % | 4.9 % | 6.5 % | 8.2 % | 21.5 % | 48.5 % | 21.8 % |
| lamp, glass table | 2.8 % | 1.2 % | 1.8 % | 3.1 % | 11.0 % | 80.2 % | 5.8 % |
| lamp, wood desk, brightness 3 and 6 | 5.2 % | 2.9 % | 3.8 % | 4.8 % | 9.9 % | 73.4 % | 12.0 % |
| lamp, wood desk, brightness 1 (not a target) | 39.0 % | 12.8 % | 9.7 % | 10.0 % | 17.4 % | 11.1 % | 61.5 % |
| **all, brightness 1 left out** | 4.9 % | 2.4 % | 3.4 % | 4.4 % | 11.3 % | 73.6 % | 10.7 % |
| of which nearest: orange: hue too low (red side) | 0.5 % | 0.3 % | 0.7 % | 1.2 % | 4.0 % | 23.7 % | 1.5 % |
| of which nearest: orange: hue too high (yellow side) | 0.7 % | 0.3 % | 0.5 % | 0.7 % | 2.2 % | 9.9 % | 1.5 % |
| of which nearest: orange: saturation too low | 2.0 % | 0.8 % | 0.8 % | 0.8 % | 1.7 % | 6.5 % | 3.6 % |
| of which nearest: blue: hue too low (green side) | 0.1 % | 0.1 % | 0.1 % | 0.2 % | 0.5 % | 15.6 % | 0.3 % |
| of which nearest: blue: hue too high (purple side) | 0.7 % | 0.6 % | 1.0 % | 1.2 % | 2.5 % | 16.4 % | 2.2 % |
| of which nearest: blue: saturation too low | 0.5 % | 0.3 % | 0.2 % | 0.2 % | 0.3 % | 1.0 % | 1.0 % |
| of which nearest: brightness under 40 | 0.4 % | 0.1 % | 0.1 % | 0.0 % | 0.1 % | 0.4 % | 0.5 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 120330 | 9.23 | 5.33 |
| 30 to 49 | 186243 | 2.13 | 2.00 |
| 50 to 79 | 369128 | 1.31 | 1.23 |
| 80 to 119 | 934745 | 0.86 | 0.80 |
| 120 to 255 | 1249944 | 0.63 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 124135 | 11.73 | 9.27 |
| 70 to 99 | 269039 | 7.18 | 6.00 |
| 100 to 149 | 898153 | 4.96 | 4.08 |
| 150 to 199 | 1177504 | 3.53 | 2.91 |
| 200 to 255 | 378321 | 2.69 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 3127 of 2860390 (0.1 %).
