## Color step `n10s1+stick`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 141361 (58 % of the boxes) | 119898 | 21463 | 15.2 % | 2.66 |
| campus gray table | 8 | 137489 (72 % of the boxes) | 130472 | 7017 | 5.1 % | 1.12 |
| campus white (ABP), daylight | 17 | 80867 (71 % of the boxes) | 78160 | 2707 | 3.3 % | 0.83 |
| campus white, daylight | 21 | 250310 (76 % of the boxes) | 242749 | 7561 | 3.0 % | 0.73 |
| glass table, daylight | 8 | 87558 (80 % of the boxes) | 85177 | 2381 | 2.7 % | 0.68 |
| home white, daylight | 16 | 161931 (81 % of the boxes) | 157927 | 4004 | 2.5 % | 0.60 |
| pale wood, dim overhead | 7 | 87513 (77 % of the boxes) | 83597 | 3916 | 4.5 % | 1.10 |
| lamp, bathroom tile | 28 | 334317 (80 % of the boxes) | 316878 | 17439 | 5.2 % | 1.21 |
| lamp, black ottoman | 28 | 298391 (51 % of the boxes) | 215984 | 82407 | 27.6 % | 6.21 |
| lamp, glass table | 28 | 353807 (81 % of the boxes) | 346640 | 7167 | 2.0 % | 0.50 |
| lamp, wood desk, brightness 3 and 6 | 60 | 796664 (66 % of the boxes) | 689674 | 106990 | 13.4 % | 3.17 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 82680 (14 % of the boxes) | 20530 | 62150 | 75.2 % | 13.33 |
| **all, brightness 1 left out** | 231 | 2730208 (69 % of the boxes) | 2467156 | 263052 | 9.6 % | 2.20 |
| all | 261 | 2812888 (62 % of the boxes) | 2487686 | 325202 | 11.6 % | 2.52 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 14 % | 28 % | 15 % | 2 % | 4 % | 0 % | 3 % | 0 % | 0 % | 0 % | 34 % | 0 % |
| campus gray table | 36 % | 0 % | 2 % | 0 % | 22 % | 2 % | 0 % | 2 % | 0 % | 0 % | 0 % | 36 % | 0 % |
| campus white (ABP), daylight | 15 % | 0 % | 14 % | 0 % | 18 % | 21 % | 2 % | 7 % | 0 % | 0 % | 0 % | 23 % | 0 % |
| campus white, daylight | 9 % | 0 % | 31 % | 1 % | 8 % | 7 % | 3 % | 7 % | 0 % | 0 % | 0 % | 33 % | 0 % |
| glass table, daylight | 18 % | 0 % | 47 % | 0 % | 7 % | 1 % | 0 % | 8 % | 0 % | 0 % | 0 % | 18 % | 0 % |
| home white, daylight | 24 % | 0 % | 32 % | 0 % | 7 % | 1 % | 1 % | 3 % | 0 % | 0 % | 0 % | 32 % | 0 % |
| pale wood, dim overhead | 27 % | 0 % | 28 % | 0 % | 7 % | 0 % | 1 % | 7 % | 0 % | 0 % | 0 % | 30 % | 0 % |
| lamp, bathroom tile | 3 % | 2 % | 18 % | 1 % | 12 % | 4 % | 1 % | 5 % | 0 % | 0 % | 0 % | 54 % | 0 % |
| lamp, black ottoman | 0 % | 25 % | 10 % | 1 % | 1 % | 1 % | 1 % | 4 % | 0 % | 0 % | 0 % | 56 % | 0 % |
| lamp, glass table | 9 % | 1 % | 56 % | 0 % | 9 % | 5 % | 0 % | 5 % | 0 % | 0 % | 0 % | 14 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 0 % | 10 % | 1 % | 11 % | 10 % | 2 % | 8 % | 0 % | 0 % | 0 % | 58 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 1 % | 1 % | 7 % | 11 % | 8 % | 3 % | 2 % | 38 % | 0 % | 0 % | 0 % | 30 % | 0 % |
| **all, brightness 1 left out** | 3 % | 9 % | 14 % | 2 % | 8 % | 6 % | 2 % | 6 % | 0 % | 0 % | 0 % | 52 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 3.7 % | 2.3 % | 2.9 % | 3.1 % | 8.1 % | 79.9 % | 8.9 % |
| campus gray table | 3.3 % | 3.1 % | 4.7 % | 6.0 % | 10.0 % | 72.8 % | 11.2 % |
| campus white (ABP), daylight | 1.9 % | 1.4 % | 1.7 % | 1.8 % | 5.1 % | 88.2 % | 4.9 % |
| campus white, daylight | 1.5 % | 1.6 % | 2.1 % | 2.8 % | 9.1 % | 82.8 % | 5.3 % |
| glass table, daylight | 2.0 % | 1.9 % | 3.2 % | 4.5 % | 12.9 % | 75.4 % | 7.1 % |
| home white, daylight | 1.5 % | 1.4 % | 1.9 % | 2.8 % | 8.7 % | 83.7 % | 4.8 % |
| pale wood, dim overhead | 2.7 % | 2.1 % | 2.8 % | 3.7 % | 9.3 % | 79.5 % | 7.5 % |
| lamp, bathroom tile | 1.3 % | 1.4 % | 2.7 % | 3.9 % | 11.9 % | 78.9 % | 5.3 % |
| lamp, black ottoman | 6.2 % | 4.9 % | 6.6 % | 8.4 % | 22.6 % | 51.3 % | 17.7 % |
| lamp, glass table | 1.5 % | 1.2 % | 1.8 % | 3.1 % | 11.1 % | 81.4 % | 4.4 % |
| lamp, wood desk, brightness 3 and 6 | 2.8 % | 2.8 % | 3.7 % | 4.6 % | 9.6 % | 76.6 % | 9.2 % |
| lamp, wood desk, brightness 1 (not a target) | 33.2 % | 12.2 % | 10.6 % | 11.4 % | 19.8 % | 12.8 % | 56.0 % |
| **all, brightness 1 left out** | 2.6 % | 2.3 % | 3.3 % | 4.3 % | 11.3 % | 76.1 % | 8.2 % |
| of which nearest: orange: hue too low (red side) | 0.3 % | 0.4 % | 0.7 % | 1.3 % | 4.2 % | 24.8 % | 1.4 % |
| of which nearest: orange: hue too high (yellow side) | 0.4 % | 0.3 % | 0.5 % | 0.7 % | 2.1 % | 9.8 % | 1.2 % |
| of which nearest: orange: saturation too low | 1.0 % | 0.7 % | 0.8 % | 0.8 % | 1.7 % | 6.7 % | 2.6 % |
| of which nearest: blue: hue too low (green side) | 0.1 % | 0.1 % | 0.1 % | 0.2 % | 0.5 % | 16.3 % | 0.2 % |
| of which nearest: blue: hue too high (purple side) | 0.3 % | 0.5 % | 0.9 % | 1.1 % | 2.4 % | 17.1 % | 1.7 % |
| of which nearest: blue: saturation too low | 0.3 % | 0.3 % | 0.2 % | 0.2 % | 0.3 % | 1.0 % | 0.8 % |
| of which nearest: brightness under 40 | 0.2 % | 0.1 % | 0.1 % | 0.0 % | 0.1 % | 0.4 % | 0.3 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 87722 | 8.02 | 5.33 |
| 30 to 49 | 162096 | 2.09 | 2.00 |
| 50 to 79 | 347713 | 1.31 | 1.23 |
| 80 to 119 | 904936 | 0.86 | 0.80 |
| 120 to 255 | 1227741 | 0.63 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 105594 | 11.52 | 9.27 |
| 70 to 99 | 242506 | 7.05 | 6.00 |
| 100 to 149 | 862348 | 4.93 | 4.08 |
| 150 to 199 | 1150692 | 3.51 | 2.91 |
| 200 to 255 | 363181 | 2.67 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 2870 of 2730208 (0.1 %).
