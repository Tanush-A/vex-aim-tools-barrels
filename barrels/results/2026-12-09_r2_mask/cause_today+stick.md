## Color step `today+stick`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 92012 (38 % of the boxes) | 62896 | 29116 | 31.6 % | 8.03 |
| campus gray table | 8 | 134901 (71 % of the boxes) | 128035 | 6866 | 5.1 % | 1.24 |
| campus white (ABP), daylight | 17 | 78361 (69 % of the boxes) | 76517 | 1844 | 2.4 % | 0.58 |
| campus white, daylight | 21 | 248269 (75 % of the boxes) | 240461 | 7808 | 3.1 % | 0.75 |
| glass table, daylight | 8 | 87262 (80 % of the boxes) | 84463 | 2799 | 3.2 % | 0.77 |
| home white, daylight | 16 | 162182 (81 % of the boxes) | 158413 | 3769 | 2.3 % | 0.55 |
| pale wood, dim overhead | 7 | 88871 (78 % of the boxes) | 85570 | 3301 | 3.7 % | 0.90 |
| lamp, bathroom tile | 28 | 283749 (68 % of the boxes) | 253273 | 30476 | 10.7 % | 2.57 |
| lamp, black ottoman | 28 | 167091 (29 % of the boxes) | 114713 | 52378 | 31.3 % | 7.77 |
| lamp, glass table | 28 | 354005 (81 % of the boxes) | 348144 | 5861 | 1.7 % | 0.40 |
| lamp, wood desk, brightness 3 and 6 | 60 | 419079 (35 % of the boxes) | 328108 | 90971 | 21.7 % | 5.36 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 40795 (7 % of the boxes) | 29853 | 10942 | 26.8 % | 6.64 |
| **all, brightness 1 left out** | 231 | 2115782 (54 % of the boxes) | 1880593 | 235189 | 11.1 % | 2.74 |
| all | 261 | 2156577 (47 % of the boxes) | 1910446 | 246131 | 11.4 % | 2.81 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 77 % | 5 % | 14 % | 0 % | 3 % | 0 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 62 % | 2 % | 2 % | 1 % | 26 % | 5 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 22 % | 6 % | 20 % | 4 % | 10 % | 26 % | 3 % | 10 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 8 % | 10 % | 26 % | 12 % | 2 % | 29 % | 2 % | 11 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 27 % | 0 % | 37 % | 1 % | 7 % | 13 % | 0 % | 14 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 23 % | 7 % | 22 % | 9 % | 6 % | 24 % | 1 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 43 % | 5 % | 20 % | 1 % | 6 % | 18 % | 1 % | 7 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 66 % | 3 % | 23 % | 0 % | 4 % | 0 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 0 % | 71 % | 6 % | 9 % | 0 % | 7 % | 2 % | 5 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 13 % | 5 % | 45 % | 2 % | 10 % | 17 % | 0 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 38 % | 7 % | 35 % | 0 % | 15 % | 0 % | 4 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 2 % | 51 % | 6 % | 0 % | 0 % | 0 % | 22 % | 19 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 4 % | 49 % | 8 % | 21 % | 1 % | 11 % | 1 % | 5 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 29.4 % | 19.8 % | 17.0 % | 13.3 % | 14.3 % | 6.3 % | 66.2 % |
| campus gray table | 4.7 % | 5.2 % | 7.0 % | 7.3 % | 12.2 % | 63.6 % | 16.9 % |
| campus white (ABP), daylight | 2.1 % | 1.6 % | 2.3 % | 2.8 % | 9.0 % | 82.2 % | 6.0 % |
| campus white, daylight | 2.9 % | 3.3 % | 4.9 % | 7.0 % | 24.5 % | 57.4 % | 11.1 % |
| glass table, daylight | 2.9 % | 2.9 % | 4.2 % | 5.0 % | 16.1 % | 68.9 % | 10.0 % |
| home white, daylight | 2.1 % | 2.0 % | 2.6 % | 4.1 % | 15.1 % | 74.0 % | 6.7 % |
| pale wood, dim overhead | 3.3 % | 2.7 % | 4.0 % | 5.4 % | 15.5 % | 69.1 % | 10.0 % |
| lamp, bathroom tile | 10.0 % | 6.3 % | 9.5 % | 6.7 % | 17.5 % | 50.1 % | 25.8 % |
| lamp, black ottoman | 31.0 % | 21.3 % | 17.0 % | 12.4 % | 13.1 % | 5.1 % | 69.4 % |
| lamp, glass table | 1.5 % | 1.3 % | 1.9 % | 3.3 % | 13.8 % | 78.3 % | 4.6 % |
| lamp, wood desk, brightness 3 and 6 | 20.5 % | 13.8 % | 14.0 % | 11.9 % | 18.9 % | 20.9 % | 48.3 % |
| lamp, wood desk, brightness 1 (not a target) | 29.2 % | 30.6 % | 22.4 % | 11.2 % | 6.1 % | 0.5 % | 82.2 % |
| **all, brightness 1 left out** | 10.5 % | 7.5 % | 8.1 % | 7.5 % | 16.5 % | 49.9 % | 26.1 % |
| of which nearest: orange: hue too low (red side) | 0.4 % | 0.6 % | 1.0 % | 1.4 % | 4.1 % | 13.9 % | 2.0 % |
| of which nearest: orange: hue too high (yellow side) | 5.4 % | 3.7 % | 4.1 % | 3.4 % | 6.9 % | 21.2 % | 13.3 % |
| of which nearest: orange: saturation too low | 0.9 % | 0.5 % | 0.4 % | 0.3 % | 0.5 % | 0.4 % | 1.9 % |
| of which nearest: blue: hue too low (green side) | 2.3 % | 1.9 % | 1.9 % | 1.9 % | 4.2 % | 12.5 % | 6.1 % |
| of which nearest: blue: hue too high (purple side) | 0.2 % | 0.1 % | 0.1 % | 0.1 % | 0.3 % | 1.5 % | 0.4 % |
| of which nearest: blue: saturation too low | 1.2 % | 0.6 % | 0.5 % | 0.4 % | 0.4 % | 0.4 % | 2.3 % |
| of which nearest: brightness under 40 | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.2 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 27264 | 3.25 | 5.33 |
| 30 to 49 | 95568 | 1.85 | 2.00 |
| 50 to 79 | 261520 | 1.17 | 1.23 |
| 80 to 119 | 606144 | 0.79 | 0.80 |
| 120 to 255 | 1125286 | 0.57 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 89296 | 9.41 | 9.27 |
| 70 to 99 | 175565 | 6.08 | 6.00 |
| 100 to 149 | 681686 | 4.07 | 4.08 |
| 150 to 199 | 801711 | 2.93 | 2.91 |
| 200 to 255 | 364320 | 2.36 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 81 of 2115782 (0.0 %).
