## Color step `today+med3stick`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 82484 (34 % of the boxes) | 65037 | 17447 | 21.2 % | 5.72 |
| campus gray table | 8 | 132715 (70 % of the boxes) | 128650 | 4065 | 3.1 % | 0.78 |
| campus white (ABP), daylight | 17 | 77717 (68 % of the boxes) | 76675 | 1042 | 1.3 % | 0.35 |
| campus white, daylight | 21 | 245689 (74 % of the boxes) | 241423 | 4266 | 1.7 % | 0.45 |
| glass table, daylight | 8 | 86316 (79 % of the boxes) | 84702 | 1614 | 1.9 % | 0.47 |
| home white, daylight | 16 | 160816 (81 % of the boxes) | 158807 | 2009 | 1.2 % | 0.32 |
| pale wood, dim overhead | 7 | 87643 (77 % of the boxes) | 85867 | 1776 | 2.0 % | 0.52 |
| lamp, bathroom tile | 28 | 274425 (65 % of the boxes) | 254280 | 20145 | 7.3 % | 1.92 |
| lamp, black ottoman | 28 | 146195 (25 % of the boxes) | 117942 | 28253 | 19.3 % | 5.14 |
| lamp, glass table | 28 | 352029 (81 % of the boxes) | 348689 | 3340 | 0.9 % | 0.25 |
| lamp, wood desk, brightness 3 and 6 | 60 | 385569 (32 % of the boxes) | 333641 | 51928 | 13.5 % | 3.50 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 36565 (6 % of the boxes) | 31157 | 5408 | 14.8 % | 3.90 |
| **all, brightness 1 left out** | 231 | 2031598 (52 % of the boxes) | 1895713 | 135885 | 6.7 % | 1.75 |
| all | 261 | 2068163 (46 % of the boxes) | 1926870 | 141293 | 6.8 % | 1.79 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 78 % | 4 % | 14 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 58 % | 2 % | 2 % | 1 % | 31 % | 5 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 26 % | 9 % | 17 % | 4 % | 10 % | 25 % | 3 % | 7 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 9 % | 12 % | 26 % | 16 % | 1 % | 28 % | 2 % | 6 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 32 % | 1 % | 37 % | 1 % | 6 % | 14 % | 0 % | 9 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 27 % | 9 % | 22 % | 12 % | 7 % | 17 % | 1 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 47 % | 7 % | 18 % | 1 % | 5 % | 18 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 72 % | 2 % | 21 % | 0 % | 3 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 0 % | 70 % | 6 % | 13 % | 0 % | 7 % | 2 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 15 % | 6 % | 47 % | 2 % | 9 % | 16 % | 0 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 39 % | 6 % | 37 % | 0 % | 14 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 2 % | 58 % | 7 % | 0 % | 0 % | 0 % | 23 % | 11 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 4 % | 52 % | 8 % | 23 % | 1 % | 10 % | 1 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 21.0 % | 14.5 % | 16.5 % | 12.5 % | 16.4 % | 19.0 % | 52.1 % |
| campus gray table | 3.1 % | 3.1 % | 5.4 % | 5.6 % | 9.1 % | 73.8 % | 11.5 % |
| campus white (ABP), daylight | 1.3 % | 1.0 % | 1.5 % | 1.6 % | 4.6 % | 89.9 % | 3.8 % |
| campus white, daylight | 1.9 % | 2.0 % | 2.7 % | 3.4 % | 10.8 % | 79.2 % | 6.6 % |
| glass table, daylight | 1.8 % | 1.7 % | 2.4 % | 2.9 % | 8.1 % | 83.1 % | 5.9 % |
| home white, daylight | 1.3 % | 1.2 % | 1.5 % | 1.9 % | 6.2 % | 88.0 % | 4.0 % |
| pale wood, dim overhead | 2.0 % | 1.7 % | 2.7 % | 3.0 % | 8.8 % | 81.7 % | 6.4 % |
| lamp, bathroom tile | 7.1 % | 4.0 % | 7.6 % | 6.2 % | 9.7 % | 65.3 % | 18.7 % |
| lamp, black ottoman | 21.2 % | 15.8 % | 15.1 % | 11.9 % | 17.2 % | 18.7 % | 52.2 % |
| lamp, glass table | 1.0 % | 0.8 % | 1.0 % | 1.3 % | 5.3 % | 90.7 % | 2.7 % |
| lamp, wood desk, brightness 3 and 6 | 13.6 % | 9.9 % | 11.8 % | 9.8 % | 16.6 % | 38.3 % | 35.3 % |
| lamp, wood desk, brightness 1 (not a target) | 21.1 % | 22.1 % | 18.4 % | 14.3 % | 16.0 % | 8.1 % | 61.7 % |
| **all, brightness 1 left out** | 6.8 % | 5.0 % | 6.3 % | 5.6 % | 10.6 % | 65.8 % | 18.1 % |
| of which nearest: orange: hue too low (red side) | 0.3 % | 0.3 % | 0.6 % | 0.7 % | 2.0 % | 18.5 % | 1.2 % |
| of which nearest: orange: hue too high (yellow side) | 3.6 % | 2.5 % | 3.4 % | 2.8 % | 4.7 % | 27.3 % | 9.5 % |
| of which nearest: orange: saturation too low | 0.5 % | 0.3 % | 0.3 % | 0.3 % | 0.4 % | 0.8 % | 1.2 % |
| of which nearest: blue: hue too low (green side) | 1.6 % | 1.3 % | 1.5 % | 1.3 % | 2.7 % | 16.6 % | 4.3 % |
| of which nearest: blue: hue too high (purple side) | 0.1 % | 0.1 % | 0.1 % | 0.1 % | 0.2 % | 1.8 % | 0.3 % |
| of which nearest: blue: saturation too low | 0.7 % | 0.4 % | 0.4 % | 0.3 % | 0.5 % | 0.7 % | 1.5 % |
| of which nearest: brightness under 40 | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.1 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 20302 | 1.86 | 5.33 |
| 30 to 49 | 84628 | 1.14 | 2.00 |
| 50 to 79 | 244413 | 0.76 | 1.23 |
| 80 to 119 | 580537 | 0.54 | 0.80 |
| 120 to 255 | 1101718 | 0.41 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 79095 | 5.63 | 9.27 |
| 70 to 99 | 164290 | 3.66 | 6.00 |
| 100 to 149 | 649800 | 2.47 | 4.08 |
| 150 to 199 | 785005 | 1.80 | 2.91 |
| 200 to 255 | 351671 | 1.47 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 77 of 2031598 (0.0 %).
