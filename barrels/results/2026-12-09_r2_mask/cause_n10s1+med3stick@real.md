## Color step `n10s1+med3stick@real`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 139315 (58 % of the boxes) | 131062 | 8253 | 5.9 % | 1.45 |
| campus gray table | 8 | 132344 (70 % of the boxes) | 128803 | 3541 | 2.7 % | 0.67 |
| campus white (ABP), daylight | 17 | 77948 (69 % of the boxes) | 75517 | 2431 | 3.1 % | 0.70 |
| campus white, daylight | 21 | 242726 (74 % of the boxes) | 237135 | 5591 | 2.3 % | 0.55 |
| glass table, daylight | 8 | 85417 (78 % of the boxes) | 83348 | 2069 | 2.4 % | 0.58 |
| home white, daylight | 16 | 157099 (79 % of the boxes) | 154321 | 2778 | 1.8 % | 0.42 |
| pale wood, dim overhead | 7 | 84941 (75 % of the boxes) | 82253 | 2688 | 3.2 % | 0.77 |
| lamp, bathroom tile | 28 | 333246 (79 % of the boxes) | 299671 | 33575 | 10.1 % | 2.43 |
| lamp, black ottoman | 28 | 291103 (50 % of the boxes) | 209430 | 81673 | 28.1 % | 6.84 |
| lamp, glass table | 28 | 351816 (81 % of the boxes) | 335471 | 16345 | 4.6 % | 1.10 |
| lamp, wood desk, brightness 3 and 6 | 60 | 799138 (67 % of the boxes) | 663663 | 135475 | 17.0 % | 4.18 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 63443 (11 % of the boxes) | 23943 | 39500 | 62.3 % | 14.94 |
| **all, brightness 1 left out** | 231 | 2695093 (68 % of the boxes) | 2400674 | 294419 | 10.9 % | 2.67 |
| all | 261 | 2758536 (61 % of the boxes) | 2424617 | 333919 | 12.1 % | 2.95 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 11 % | 30 % | 15 % | 3 % | 7 % | 0 % | 3 % | 0 % | 0 % | 0 % | 31 % | 0 % |
| campus gray table | 56 % | 0 % | 4 % | 0 % | 18 % | 3 % | 1 % | 2 % | 0 % | 0 % | 0 % | 17 % | 0 % |
| campus white (ABP), daylight | 12 % | 0 % | 10 % | 0 % | 21 % | 16 % | 2 % | 8 % | 0 % | 0 % | 0 % | 32 % | 0 % |
| campus white, daylight | 13 % | 0 % | 27 % | 1 % | 7 % | 6 % | 4 % | 6 % | 0 % | 0 % | 0 % | 34 % | 0 % |
| glass table, daylight | 14 % | 0 % | 30 % | 0 % | 7 % | 3 % | 0 % | 4 % | 0 % | 0 % | 0 % | 42 % | 0 % |
| home white, daylight | 27 % | 0 % | 30 % | 0 % | 12 % | 1 % | 2 % | 5 % | 0 % | 0 % | 0 % | 22 % | 0 % |
| pale wood, dim overhead | 24 % | 0 % | 26 % | 0 % | 8 % | 0 % | 1 % | 6 % | 0 % | 0 % | 0 % | 34 % | 0 % |
| lamp, bathroom tile | 5 % | 2 % | 24 % | 2 % | 5 % | 4 % | 1 % | 12 % | 0 % | 0 % | 0 % | 45 % | 0 % |
| lamp, black ottoman | 1 % | 22 % | 19 % | 2 % | 1 % | 1 % | 3 % | 7 % | 0 % | 0 % | 0 % | 45 % | 0 % |
| lamp, glass table | 10 % | 0 % | 48 % | 1 % | 9 % | 5 % | 0 % | 11 % | 0 % | 0 % | 0 % | 15 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 1 % | 17 % | 1 % | 6 % | 11 % | 4 % | 8 % | 0 % | 0 % | 0 % | 52 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 5 % | 0 % | 18 % | 5 % | 14 % | 2 % | 3 % | 16 % | 0 % | 0 % | 0 % | 36 % | 0 % |
| **all, brightness 1 left out** | 3 % | 7 % | 20 % | 2 % | 5 % | 7 % | 3 % | 8 % | 0 % | 0 % | 0 % | 45 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 2.2 % | 1.7 % | 2.2 % | 2.2 % | 4.0 % | 87.7 % | 6.1 % |
| campus gray table | 1.7 % | 1.6 % | 3.2 % | 3.4 % | 6.2 % | 84.0 % | 6.4 % |
| campus white (ABP), daylight | 1.5 % | 1.1 % | 1.5 % | 1.7 % | 3.5 % | 90.8 % | 4.1 % |
| campus white, daylight | 1.0 % | 0.9 % | 1.2 % | 1.6 % | 3.5 % | 91.7 % | 3.2 % |
| glass table, daylight | 1.3 % | 1.1 % | 1.6 % | 2.3 % | 4.1 % | 89.6 % | 4.0 % |
| home white, daylight | 1.1 % | 0.8 % | 1.2 % | 1.5 % | 3.2 % | 92.3 % | 3.0 % |
| pale wood, dim overhead | 1.7 % | 1.4 % | 1.8 % | 2.0 % | 4.7 % | 88.4 % | 4.9 % |
| lamp, bathroom tile | 2.5 % | 3.0 % | 4.6 % | 5.8 % | 14.7 % | 69.5 % | 10.0 % |
| lamp, black ottoman | 6.8 % | 6.8 % | 8.6 % | 8.5 % | 18.8 % | 50.5 % | 22.2 % |
| lamp, glass table | 2.3 % | 2.1 % | 2.7 % | 3.8 % | 11.2 % | 77.9 % | 7.1 % |
| lamp, wood desk, brightness 3 and 6 | 3.5 % | 3.8 % | 4.6 % | 5.2 % | 10.8 % | 72.2 % | 11.9 % |
| lamp, wood desk, brightness 1 (not a target) | 23.4 % | 17.7 % | 15.2 % | 13.3 % | 17.3 % | 13.1 % | 56.3 % |
| **all, brightness 1 left out** | 2.9 % | 2.9 % | 3.8 % | 4.4 % | 9.9 % | 76.2 % | 9.6 % |
| of which nearest: orange: hue too low (red side) | 0.3 % | 0.4 % | 0.8 % | 1.1 % | 2.8 % | 23.6 % | 1.5 % |
| of which nearest: orange: hue too high (yellow side) | 0.3 % | 0.3 % | 0.5 % | 0.5 % | 1.1 % | 7.2 % | 1.2 % |
| of which nearest: orange: saturation too low | 1.4 % | 1.2 % | 1.4 % | 1.6 % | 3.2 % | 10.0 % | 4.0 % |
| of which nearest: blue: hue too low (green side) | 0.1 % | 0.1 % | 0.2 % | 0.2 % | 0.5 % | 15.9 % | 0.4 % |
| of which nearest: blue: hue too high (purple side) | 0.3 % | 0.3 % | 0.5 % | 0.7 % | 1.6 % | 16.1 % | 1.1 % |
| of which nearest: blue: saturation too low | 0.3 % | 0.3 % | 0.3 % | 0.3 % | 0.4 % | 1.9 % | 1.0 % |
| of which nearest: brightness under 40 | 0.2 % | 0.1 % | 0.1 % | 0.1 % | 0.2 % | 1.5 % | 0.5 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 86871 | 7.15 | 5.33 |
| 30 to 49 | 162610 | 2.53 | 2.00 |
| 50 to 79 | 365585 | 1.37 | 1.23 |
| 80 to 119 | 904821 | 0.86 | 0.80 |
| 120 to 255 | 1175206 | 0.56 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 102861 | 12.81 | 9.27 |
| 70 to 99 | 234504 | 8.75 | 6.00 |
| 100 to 149 | 852978 | 6.30 | 4.08 |
| 150 to 199 | 1136969 | 4.52 | 2.91 |
| 200 to 255 | 360197 | 3.37 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 4535 of 2695093 (0.2 %).
