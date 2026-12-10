## Color step `today+avg3`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 79245 (33 % of the boxes) | 50937 | 28308 | 35.7 % | 8.59 |
| campus gray table | 8 | 132336 (70 % of the boxes) | 123485 | 8851 | 6.7 % | 1.62 |
| campus white (ABP), daylight | 17 | 77564 (68 % of the boxes) | 75691 | 1873 | 2.4 % | 0.57 |
| campus white, daylight | 21 | 245180 (74 % of the boxes) | 234676 | 10504 | 4.3 % | 1.05 |
| glass table, daylight | 8 | 86147 (79 % of the boxes) | 82899 | 3248 | 3.8 % | 0.89 |
| home white, daylight | 16 | 160609 (81 % of the boxes) | 156239 | 4370 | 2.7 % | 0.67 |
| pale wood, dim overhead | 7 | 87432 (77 % of the boxes) | 84103 | 3329 | 3.8 % | 0.93 |
| lamp, bathroom tile | 28 | 272171 (65 % of the boxes) | 242375 | 29796 | 10.9 % | 2.69 |
| lamp, black ottoman | 28 | 141395 (24 % of the boxes) | 86668 | 54727 | 38.7 % | 9.49 |
| lamp, glass table | 28 | 351602 (81 % of the boxes) | 345231 | 6371 | 1.8 % | 0.44 |
| lamp, wood desk, brightness 3 and 6 | 60 | 376313 (31 % of the boxes) | 287883 | 88430 | 23.5 % | 5.73 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 35892 (6 % of the boxes) | 18506 | 17386 | 48.4 % | 12.65 |
| **all, brightness 1 left out** | 231 | 2009994 (51 % of the boxes) | 1770187 | 239807 | 11.9 % | 2.91 |
| all | 261 | 2045886 (45 % of the boxes) | 1788693 | 257193 | 12.6 % | 3.08 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 78 % | 5 % | 14 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 62 % | 2 % | 1 % | 1 % | 29 % | 3 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 28 % | 9 % | 16 % | 6 % | 11 % | 24 % | 2 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 10 % | 16 % | 22 % | 22 % | 2 % | 22 % | 2 % | 5 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 42 % | 1 % | 33 % | 1 % | 6 % | 11 % | 0 % | 6 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 27 % | 13 % | 22 % | 10 % | 7 % | 17 % | 1 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 47 % | 9 % | 17 % | 1 % | 6 % | 17 % | 1 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 72 % | 2 % | 21 % | 0 % | 3 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 0 % | 69 % | 6 % | 15 % | 0 % | 6 % | 2 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 18 % | 6 % | 45 % | 3 % | 10 % | 15 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 41 % | 6 % | 36 % | 0 % | 14 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 2 % | 72 % | 5 % | 0 % | 0 % | 0 % | 15 % | 6 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 5 % | 51 % | 8 % | 22 % | 2 % | 9 % | 1 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 18.0 % | 12.6 % | 15.8 % | 13.3 % | 16.0 % | 24.3 % | 46.4 % |
| campus gray table | 2.8 % | 2.6 % | 5.0 % | 5.7 % | 8.2 % | 75.7 % | 10.4 % |
| campus white (ABP), daylight | 1.1 % | 0.8 % | 1.4 % | 1.4 % | 3.7 % | 91.5 % | 3.3 % |
| campus white, daylight | 1.7 % | 1.7 % | 2.3 % | 2.8 % | 8.3 % | 83.2 % | 5.7 % |
| glass table, daylight | 1.6 % | 1.3 % | 2.1 % | 2.4 % | 6.7 % | 85.8 % | 5.1 % |
| home white, daylight | 1.2 % | 1.0 % | 1.4 % | 1.4 % | 4.8 % | 90.2 % | 3.6 % |
| pale wood, dim overhead | 1.7 % | 1.4 % | 2.5 % | 2.7 % | 7.2 % | 84.4 % | 5.6 % |
| lamp, bathroom tile | 6.2 % | 3.3 % | 6.7 % | 7.1 % | 7.9 % | 68.8 % | 16.2 % |
| lamp, black ottoman | 18.4 % | 14.3 % | 14.5 % | 12.0 % | 17.3 % | 23.5 % | 47.3 % |
| lamp, glass table | 0.8 % | 0.6 % | 0.8 % | 1.0 % | 3.9 % | 92.7 % | 2.3 % |
| lamp, wood desk, brightness 3 and 6 | 11.4 % | 8.5 % | 11.0 % | 9.7 % | 15.1 % | 44.3 % | 30.9 % |
| lamp, wood desk, brightness 1 (not a target) | 19.5 % | 20.6 % | 16.6 % | 14.1 % | 18.2 % | 10.9 % | 56.8 % |
| **all, brightness 1 left out** | 5.8 % | 4.3 % | 5.7 % | 5.4 % | 9.1 % | 69.7 % | 15.8 % |
| of which nearest: orange: hue too low (red side) | 0.3 % | 0.3 % | 0.6 % | 0.7 % | 1.7 % | 19.7 % | 1.1 % |
| of which nearest: orange: hue too high (yellow side) | 3.0 % | 2.1 % | 3.1 % | 2.9 % | 4.1 % | 28.6 % | 8.3 % |
| of which nearest: orange: saturation too low | 0.5 % | 0.3 % | 0.3 % | 0.2 % | 0.4 % | 0.8 % | 1.0 % |
| of which nearest: blue: hue too low (green side) | 1.3 % | 1.1 % | 1.4 % | 1.2 % | 2.3 % | 17.8 % | 3.7 % |
| of which nearest: blue: hue too high (purple side) | 0.1 % | 0.1 % | 0.1 % | 0.1 % | 0.2 % | 1.9 % | 0.3 % |
| of which nearest: blue: saturation too low | 0.6 % | 0.4 % | 0.3 % | 0.3 % | 0.5 % | 0.9 % | 1.3 % |
| of which nearest: brightness under 40 | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.1 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 19408 | 1.61 | 5.33 |
| 30 to 49 | 82733 | 0.99 | 2.00 |
| 50 to 79 | 240221 | 0.66 | 1.23 |
| 80 to 119 | 573787 | 0.48 | 0.80 |
| 120 to 255 | 1093845 | 0.37 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 77353 | 4.92 | 9.27 |
| 70 to 99 | 162198 | 3.18 | 6.00 |
| 100 to 149 | 641395 | 2.15 | 4.08 |
| 150 to 199 | 780033 | 1.55 | 2.91 |
| 200 to 255 | 347426 | 1.26 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 78 of 2009994 (0.0 %).
