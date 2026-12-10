## Color step `today@real`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 85350 (35 % of the boxes) | 48517 | 36833 | 43.2 % | 9.94 |
| campus gray table | 8 | 130770 (69 % of the boxes) | 121434 | 9336 | 7.1 % | 1.65 |
| campus white (ABP), daylight | 17 | 75501 (66 % of the boxes) | 71341 | 4160 | 5.5 % | 1.28 |
| campus white, daylight | 21 | 241910 (73 % of the boxes) | 225644 | 16266 | 6.7 % | 1.59 |
| glass table, daylight | 8 | 85310 (78 % of the boxes) | 80244 | 5066 | 5.9 % | 1.37 |
| home white, daylight | 16 | 158574 (80 % of the boxes) | 151231 | 7343 | 4.6 % | 1.02 |
| pale wood, dim overhead | 7 | 87347 (77 % of the boxes) | 81572 | 5775 | 6.6 % | 1.44 |
| lamp, bathroom tile | 28 | 298009 (71 % of the boxes) | 221772 | 76237 | 25.6 % | 6.28 |
| lamp, black ottoman | 28 | 193335 (33 % of the boxes) | 56077 | 137258 | 71.0 % | 16.86 |
| lamp, glass table | 28 | 354579 (81 % of the boxes) | 317348 | 37231 | 10.5 % | 2.25 |
| lamp, wood desk, brightness 3 and 6 | 60 | 469561 (39 % of the boxes) | 205754 | 263807 | 56.2 % | 13.02 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 44307 (7 % of the boxes) | 11633 | 32674 | 73.7 % | 16.72 |
| **all, brightness 1 left out** | 231 | 2180246 (55 % of the boxes) | 1580934 | 599312 | 27.5 % | 6.42 |
| all | 261 | 2224553 (49 % of the boxes) | 1592567 | 631986 | 28.4 % | 6.62 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 68 % | 7 % | 19 % | 0 % | 4 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 65 % | 2 % | 2 % | 2 % | 20 % | 5 % | 1 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 20 % | 7 % | 21 % | 3 % | 12 % | 24 % | 2 % | 11 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 11 % | 13 % | 22 % | 22 % | 3 % | 18 % | 2 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 36 % | 1 % | 33 % | 2 % | 9 % | 11 % | 0 % | 10 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 26 % | 8 % | 23 % | 8 % | 9 % | 17 % | 2 % | 6 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 45 % | 7 % | 19 % | 2 % | 7 % | 14 % | 1 % | 6 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 62 % | 5 % | 20 % | 0 % | 4 % | 0 % | 9 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 1 % | 58 % | 9 % | 12 % | 0 % | 7 % | 1 % | 11 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 19 % | 4 % | 37 % | 3 % | 8 % | 11 % | 0 % | 17 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 37 % | 10 % | 32 % | 0 % | 12 % | 0 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 13 % | 19 % | 16 % | 0 % | 0 % | 0 % | 23 % | 29 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 4 % | 43 % | 11 % | 22 % | 1 % | 9 % | 1 % | 9 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 19.9 % | 15.5 % | 16.7 % | 18.6 % | 9.4 % | 19.9 % | 52.1 % |
| campus gray table | 3.2 % | 2.4 % | 5.5 % | 8.2 % | 8.8 % | 71.8 % | 11.1 % |
| campus white (ABP), daylight | 2.4 % | 1.9 % | 2.8 % | 3.8 % | 9.5 % | 79.4 % | 7.2 % |
| campus white, daylight | 2.6 % | 2.9 % | 3.9 % | 4.7 % | 10.9 % | 75.0 % | 9.4 % |
| glass table, daylight | 2.7 % | 2.0 % | 2.8 % | 3.7 % | 8.8 % | 80.1 % | 7.5 % |
| home white, daylight | 2.1 % | 1.6 % | 2.4 % | 2.9 % | 7.4 % | 83.6 % | 6.1 % |
| pale wood, dim overhead | 2.9 % | 2.2 % | 3.7 % | 4.6 % | 11.2 % | 75.4 % | 8.8 % |
| lamp, bathroom tile | 12.5 % | 8.9 % | 10.4 % | 9.1 % | 17.4 % | 41.7 % | 31.8 % |
| lamp, black ottoman | 34.6 % | 26.3 % | 19.2 % | 10.3 % | 7.0 % | 2.6 % | 80.1 % |
| lamp, glass table | 3.3 % | 3.4 % | 5.9 % | 9.1 % | 23.8 % | 54.5 % | 12.6 % |
| lamp, wood desk, brightness 3 and 6 | 28.2 % | 18.5 % | 16.3 % | 12.3 % | 15.0 % | 9.7 % | 63.0 % |
| lamp, wood desk, brightness 1 (not a target) | 30.4 % | 30.9 % | 23.6 % | 9.0 % | 4.7 % | 1.4 % | 84.9 % |
| **all, brightness 1 left out** | 13.1 % | 9.5 % | 9.5 % | 8.7 % | 13.9 % | 45.3 % | 32.1 % |
| of which nearest: orange: hue too low (red side) | 0.4 % | 0.6 % | 1.2 % | 1.9 % | 4.1 % | 13.1 % | 2.3 % |
| of which nearest: orange: hue too high (yellow side) | 5.6 % | 4.6 % | 4.8 % | 3.9 % | 5.4 % | 17.6 % | 14.9 % |
| of which nearest: orange: saturation too low | 1.7 % | 1.2 % | 0.8 % | 0.5 % | 0.5 % | 1.3 % | 3.7 % |
| of which nearest: blue: hue too low (green side) | 3.3 % | 2.2 % | 2.0 % | 1.8 % | 3.1 % | 11.2 % | 7.5 % |
| of which nearest: blue: hue too high (purple side) | 0.2 % | 0.1 % | 0.2 % | 0.2 % | 0.3 % | 1.3 % | 0.4 % |
| of which nearest: blue: saturation too low | 1.8 % | 0.7 % | 0.5 % | 0.4 % | 0.4 % | 0.7 % | 3.1 % |
| of which nearest: brightness under 40 | 0.2 % | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.2 % | 0.3 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 41120 | 9.24 | 5.33 |
| 30 to 49 | 118006 | 3.11 | 2.00 |
| 50 to 79 | 286292 | 1.77 | 1.23 |
| 80 to 119 | 640218 | 1.06 | 0.80 |
| 120 to 255 | 1094610 | 0.69 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 99144 | 16.33 | 9.27 |
| 70 to 99 | 191232 | 10.88 | 6.00 |
| 100 to 149 | 714107 | 7.50 | 4.08 |
| 150 to 199 | 804161 | 5.50 | 2.91 |
| 200 to 255 | 365487 | 4.65 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 244 of 2180246 (0.0 %).
