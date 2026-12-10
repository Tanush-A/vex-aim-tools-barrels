## Color step `today+hystB`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 106927 (44 % of the boxes) | 63605 | 43322 | 40.5 % | 9.04 |
| campus gray table | 8 | 136574 (72 % of the boxes) | 121903 | 14671 | 10.7 % | 2.37 |
| campus white (ABP), daylight | 17 | 79162 (70 % of the boxes) | 75828 | 3334 | 4.2 % | 0.93 |
| campus white, daylight | 21 | 250997 (76 % of the boxes) | 236043 | 14954 | 6.0 % | 1.27 |
| glass table, daylight | 8 | 88172 (81 % of the boxes) | 83266 | 4906 | 5.6 % | 1.20 |
| home white, daylight | 16 | 163600 (82 % of the boxes) | 156884 | 6716 | 4.1 % | 0.87 |
| pale wood, dim overhead | 7 | 90344 (79 % of the boxes) | 84401 | 5943 | 6.6 % | 1.46 |
| lamp, bathroom tile | 28 | 291576 (69 % of the boxes) | 238518 | 53058 | 18.2 % | 4.24 |
| lamp, black ottoman | 28 | 191759 (33 % of the boxes) | 98761 | 92998 | 48.5 % | 11.03 |
| lamp, glass table | 28 | 356577 (82 % of the boxes) | 345869 | 10708 | 3.0 % | 0.66 |
| lamp, wood desk, brightness 3 and 6 | 60 | 456240 (38 % of the boxes) | 307904 | 148336 | 32.5 % | 7.34 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 45369 (8 % of the boxes) | 22131 | 23238 | 51.2 % | 11.20 |
| **all, brightness 1 left out** | 231 | 2211928 (56 % of the boxes) | 1812982 | 398946 | 18.0 % | 4.07 |
| all | 261 | 2257297 (50 % of the boxes) | 1835113 | 422184 | 18.7 % | 4.21 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 70 % | 6 % | 17 % | 0 % | 4 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| campus gray table | 68 % | 3 % | 1 % | 1 % | 19 % | 5 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| campus white (ABP), daylight | 18 % | 3 % | 19 % | 6 % | 11 % | 25 % | 2 % | 15 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 6 % | 13 % | 26 % | 10 % | 2 % | 26 % | 2 % | 15 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 23 % | 1 % | 36 % | 1 % | 8 % | 13 % | 0 % | 17 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| home white, daylight | 20 % | 6 % | 24 % | 7 % | 8 % | 22 % | 1 % | 12 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| pale wood, dim overhead | 38 % | 8 % | 20 % | 1 % | 6 % | 17 % | 1 % | 9 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 72 % | 3 % | 16 % | 0 % | 3 % | 0 % | 5 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| lamp, black ottoman | 0 % | 69 % | 6 % | 8 % | 0 % | 6 % | 1 % | 8 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| lamp, glass table | 12 % | 5 % | 42 % | 1 % | 10 % | 17 % | 0 % | 12 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 37 % | 8 % | 34 % | 0 % | 14 % | 0 % | 6 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| lamp, wood desk, brightness 1 (not a target) | 2 % | 45 % | 5 % | 0 % | 0 % | 0 % | 19 % | 29 % | 0 % | 0 % | 0 % | 0 % | 1 % |
| **all, brightness 1 left out** | 4 % | 48 % | 9 % | 20 % | 1 % | 10 % | 1 % | 6 % | 0 % | 0 % | 0 % | 0 % | 1 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 39.2 % | 17.0 % | 14.6 % | 11.5 % | 12.3 % | 5.4 % | 70.9 % |
| campus gray table | 5.9 % | 5.1 % | 6.9 % | 7.2 % | 12.1 % | 62.8 % | 17.9 % |
| campus white (ABP), daylight | 3.1 % | 1.6 % | 2.2 % | 2.8 % | 8.9 % | 81.4 % | 7.0 % |
| campus white, daylight | 4.0 % | 3.3 % | 4.8 % | 6.9 % | 24.3 % | 56.7 % | 12.1 % |
| glass table, daylight | 3.9 % | 2.8 % | 4.2 % | 5.0 % | 15.9 % | 68.2 % | 10.9 % |
| home white, daylight | 3.0 % | 2.0 % | 2.6 % | 4.1 % | 15.0 % | 73.4 % | 7.6 % |
| pale wood, dim overhead | 4.9 % | 2.6 % | 3.9 % | 5.3 % | 15.2 % | 68.0 % | 11.5 % |
| lamp, bathroom tile | 12.4 % | 6.1 % | 9.2 % | 6.5 % | 17.0 % | 48.8 % | 27.8 % |
| lamp, black ottoman | 39.9 % | 18.6 % | 14.8 % | 10.8 % | 11.4 % | 4.5 % | 73.3 % |
| lamp, glass table | 2.2 % | 1.2 % | 1.9 % | 3.3 % | 13.7 % | 77.7 % | 5.3 % |
| lamp, wood desk, brightness 3 and 6 | 27.0 % | 12.7 % | 12.9 % | 10.9 % | 17.3 % | 19.2 % | 52.5 % |
| lamp, wood desk, brightness 1 (not a target) | 36.3 % | 27.5 % | 20.1 % | 10.1 % | 5.5 % | 0.4 % | 84.0 % |
| **all, brightness 1 left out** | 14.4 % | 7.2 % | 7.7 % | 7.2 % | 15.8 % | 47.7 % | 29.3 % |
| of which nearest: orange: hue too low (red side) | 0.6 % | 0.5 % | 0.9 % | 1.3 % | 4.0 % | 13.3 % | 2.0 % |
| of which nearest: orange: hue too high (yellow side) | 7.6 % | 3.6 % | 3.9 % | 3.2 % | 6.6 % | 20.3 % | 15.1 % |
| of which nearest: orange: saturation too low | 1.3 % | 0.5 % | 0.4 % | 0.3 % | 0.4 % | 0.4 % | 2.3 % |
| of which nearest: blue: hue too low (green side) | 3.1 % | 1.8 % | 1.8 % | 1.8 % | 4.1 % | 11.9 % | 6.7 % |
| of which nearest: blue: hue too high (purple side) | 0.2 % | 0.1 % | 0.1 % | 0.1 % | 0.3 % | 1.4 % | 0.5 % |
| of which nearest: blue: saturation too low | 1.5 % | 0.6 % | 0.5 % | 0.4 % | 0.4 % | 0.4 % | 2.6 % |
| of which nearest: brightness under 40 | 0.2 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.2 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 34987 | 3.38 | 5.33 |
| 30 to 49 | 107067 | 1.85 | 2.00 |
| 50 to 79 | 275513 | 1.17 | 1.23 |
| 80 to 119 | 637119 | 0.78 | 0.80 |
| 120 to 255 | 1157242 | 0.57 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 98382 | 9.42 | 9.27 |
| 70 to 99 | 186140 | 6.10 | 6.00 |
| 100 to 149 | 718058 | 4.06 | 4.08 |
| 150 to 199 | 829245 | 2.93 | 2.91 |
| 200 to 255 | 374671 | 2.36 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 82 of 2211928 (0.0 %).
