## Color step `today+hystA`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 112985 (47 % of the boxes) | 71399 | 41586 | 36.8 % | 8.04 |
| campus gray table | 8 | 138842 (73 % of the boxes) | 130573 | 8269 | 6.0 % | 1.22 |
| campus white (ABP), daylight | 17 | 80018 (70 % of the boxes) | 77051 | 2967 | 3.7 % | 0.79 |
| campus white, daylight | 21 | 254033 (77 % of the boxes) | 242887 | 11146 | 4.4 % | 0.96 |
| glass table, daylight | 8 | 89123 (82 % of the boxes) | 85309 | 3814 | 4.3 % | 0.94 |
| home white, daylight | 16 | 165345 (83 % of the boxes) | 159537 | 5808 | 3.5 % | 0.79 |
| pale wood, dim overhead | 7 | 91744 (81 % of the boxes) | 86468 | 5276 | 5.8 % | 1.29 |
| lamp, bathroom tile | 28 | 308451 (73 % of the boxes) | 270061 | 38390 | 12.4 % | 2.85 |
| lamp, black ottoman | 28 | 216451 (37 % of the boxes) | 133377 | 83074 | 38.4 % | 8.55 |
| lamp, glass table | 28 | 359260 (82 % of the boxes) | 349801 | 9459 | 2.6 % | 0.58 |
| lamp, wood desk, brightness 3 and 6 | 60 | 510862 (43 % of the boxes) | 359270 | 151592 | 29.7 % | 6.67 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 51243 (9 % of the boxes) | 33463 | 17780 | 34.7 % | 7.45 |
| **all, brightness 1 left out** | 231 | 2327114 (59 % of the boxes) | 1965733 | 361381 | 15.5 % | 3.47 |
| all | 261 | 2378357 (52 % of the boxes) | 1999196 | 379161 | 15.9 % | 3.55 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 69 % | 7 % | 17 % | 0 % | 4 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 66 % | 1 % | 2 % | 1 % | 16 % | 7 % | 1 % | 7 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 13 % | 2 % | 21 % | 1 % | 11 % | 26 % | 1 % | 24 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 5 % | 5 % | 30 % | 5 % | 2 % | 27 % | 1 % | 24 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 16 % | 1 % | 36 % | 0 % | 9 % | 16 % | 0 % | 20 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 18 % | 3 % | 24 % | 3 % | 7 % | 25 % | 1 % | 19 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 33 % | 3 % | 20 % | 0 % | 6 % | 21 % | 1 % | 15 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 57 % | 4 % | 16 % | 0 % | 6 % | 0 % | 16 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 0 % | 68 % | 7 % | 3 % | 0 % | 8 % | 1 % | 13 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 9 % | 4 % | 40 % | 1 % | 11 % | 17 % | 0 % | 18 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 34 % | 8 % | 31 % | 0 % | 14 % | 0 % | 12 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 1 % | 21 % | 4 % | 0 % | 0 % | 0 % | 22 % | 51 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 3 % | 44 % | 9 % | 18 % | 1 % | 12 % | 0 % | 13 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 42.5 % | 16.1 % | 13.8 % | 10.8 % | 11.6 % | 5.1 % | 72.4 % |
| campus gray table | 7.4 % | 5.0 % | 6.8 % | 7.1 % | 11.9 % | 61.8 % | 19.3 % |
| campus white (ABP), daylight | 4.2 % | 1.6 % | 2.2 % | 2.7 % | 8.8 % | 80.5 % | 8.0 % |
| campus white, daylight | 5.1 % | 3.3 % | 4.8 % | 6.8 % | 24.0 % | 56.0 % | 13.1 % |
| glass table, daylight | 4.9 % | 2.8 % | 4.1 % | 4.9 % | 15.8 % | 67.4 % | 11.9 % |
| home white, daylight | 4.0 % | 2.0 % | 2.6 % | 4.0 % | 14.8 % | 72.6 % | 8.5 % |
| pale wood, dim overhead | 6.4 % | 2.6 % | 3.9 % | 5.2 % | 15.0 % | 66.9 % | 12.8 % |
| lamp, bathroom tile | 17.2 % | 5.8 % | 8.7 % | 6.1 % | 16.1 % | 46.1 % | 31.7 % |
| lamp, black ottoman | 46.8 % | 16.5 % | 13.1 % | 9.6 % | 10.1 % | 4.0 % | 76.3 % |
| lamp, glass table | 2.9 % | 1.2 % | 1.8 % | 3.3 % | 13.6 % | 77.1 % | 6.0 % |
| lamp, wood desk, brightness 3 and 6 | 34.8 % | 11.3 % | 11.5 % | 9.8 % | 15.5 % | 17.1 % | 57.6 % |
| lamp, wood desk, brightness 1 (not a target) | 43.6 % | 24.4 % | 17.8 % | 8.9 % | 4.9 % | 0.4 % | 85.8 % |
| **all, brightness 1 left out** | 18.7 % | 6.8 % | 7.4 % | 6.8 % | 15.0 % | 45.4 % | 32.8 % |
| of which nearest: orange: hue too low (red side) | 0.7 % | 0.5 % | 0.9 % | 1.3 % | 3.8 % | 12.6 % | 2.0 % |
| of which nearest: orange: hue too high (yellow side) | 9.2 % | 3.4 % | 3.7 % | 3.1 % | 6.3 % | 19.3 % | 16.3 % |
| of which nearest: orange: saturation too low | 1.9 % | 0.5 % | 0.4 % | 0.3 % | 0.4 % | 0.4 % | 2.8 % |
| of which nearest: blue: hue too low (green side) | 4.1 % | 1.7 % | 1.7 % | 1.7 % | 3.9 % | 11.3 % | 7.5 % |
| of which nearest: blue: hue too high (purple side) | 0.3 % | 0.1 % | 0.1 % | 0.1 % | 0.3 % | 1.4 % | 0.5 % |
| of which nearest: blue: saturation too low | 2.3 % | 0.6 % | 0.5 % | 0.3 % | 0.4 % | 0.3 % | 3.4 % |
| of which nearest: brightness under 40 | 0.2 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.3 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 51134 | 3.72 | 5.33 |
| 30 to 49 | 125415 | 1.85 | 2.00 |
| 50 to 79 | 298056 | 1.17 | 1.23 |
| 80 to 119 | 664305 | 0.78 | 0.80 |
| 120 to 255 | 1188204 | 0.56 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 111654 | 9.53 | 9.27 |
| 70 to 99 | 202470 | 6.15 | 6.00 |
| 100 to 149 | 756970 | 4.08 | 4.08 |
| 150 to 199 | 842906 | 2.93 | 2.91 |
| 200 to 255 | 403784 | 2.35 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 91 of 2327114 (0.0 %).
