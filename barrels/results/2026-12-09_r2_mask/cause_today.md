## Color step `today`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 92012 (38 % of the boxes) | 38397 | 53615 | 58.3 % | 13.58 |
| campus gray table | 8 | 134901 (71 % of the boxes) | 117170 | 17731 | 13.1 % | 2.98 |
| campus white (ABP), daylight | 17 | 78361 (69 % of the boxes) | 74416 | 3945 | 5.0 % | 1.11 |
| campus white, daylight | 21 | 248269 (75 % of the boxes) | 225834 | 22435 | 9.0 % | 1.98 |
| glass table, daylight | 8 | 87262 (80 % of the boxes) | 80065 | 7197 | 8.2 % | 1.78 |
| home white, daylight | 16 | 162182 (81 % of the boxes) | 153018 | 9164 | 5.7 % | 1.25 |
| pale wood, dim overhead | 7 | 88871 (78 % of the boxes) | 81828 | 7043 | 7.9 % | 1.75 |
| lamp, bathroom tile | 28 | 283749 (68 % of the boxes) | 226230 | 57519 | 20.3 % | 4.68 |
| lamp, black ottoman | 28 | 167091 (29 % of the boxes) | 62650 | 104441 | 62.5 % | 14.53 |
| lamp, glass table | 28 | 354005 (81 % of the boxes) | 340338 | 13667 | 3.9 % | 0.84 |
| lamp, wood desk, brightness 3 and 6 | 60 | 419079 (35 % of the boxes) | 244141 | 174938 | 41.7 % | 9.50 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 40795 (7 % of the boxes) | 10315 | 30480 | 74.7 % | 18.58 |
| **all, brightness 1 left out** | 231 | 2115782 (54 % of the boxes) | 1644087 | 471695 | 22.3 % | 5.09 |
| all | 261 | 2156577 (47 % of the boxes) | 1654402 | 502175 | 23.3 % | 5.35 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | the patch rule (size, fill, below the core) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 77 % | 5 % | 14 % | 0 % | 3 % | 0 % | 1 % | 0 % | 0 % |
| campus gray table | 65 % | 2 % | 1 % | 1 % | 25 % | 4 % | 0 % | 1 % | 0 % | 0 % |
| campus white (ABP), daylight | 25 % | 7 % | 17 % | 6 % | 11 % | 23 % | 3 % | 8 % | 0 % | 0 % |
| campus white, daylight | 9 % | 14 % | 21 % | 21 % | 2 % | 22 % | 2 % | 8 % | 0 % | 0 % |
| glass table, daylight | 41 % | 1 % | 32 % | 1 % | 6 % | 10 % | 0 % | 9 % | 0 % | 0 % |
| home white, daylight | 25 % | 12 % | 20 % | 10 % | 7 % | 19 % | 1 % | 5 % | 0 % | 0 % |
| pale wood, dim overhead | 45 % | 8 % | 18 % | 1 % | 6 % | 16 % | 1 % | 5 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 70 % | 2 % | 21 % | 0 % | 3 % | 0 % | 3 % | 0 % | 0 % |
| lamp, black ottoman | 0 % | 70 % | 5 % | 13 % | 0 % | 6 % | 1 % | 4 % | 0 % | 0 % |
| lamp, glass table | 18 % | 6 % | 43 % | 3 % | 10 % | 15 % | 0 % | 6 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 40 % | 6 % | 36 % | 0 % | 14 % | 0 % | 3 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 2 % | 66 % | 5 % | 0 % | 0 % | 0 % | 15 % | 12 % | 0 % | 0 % |
| **all, brightness 1 left out** | 5 % | 50 % | 8 % | 22 % | 2 % | 10 % | 1 % | 3 % | 0 % | 0 % |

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
