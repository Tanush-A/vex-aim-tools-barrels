## Color step `today+med3stick@real`: the pixels inside the truth boxes, 11 runs a frame

| place and light | frames | box pixels painted in any run | painted in every run | flicker (some runs, not all) | flicker share of the painted | flips per 100 painted pixels and run |
|---|---|---|---|---|---|---|
| black table, daylight | 10 | 79375 (33 % of the boxes) | 65935 | 13440 | 16.9 % | 4.26 |
| campus gray table | 8 | 129575 (68 % of the boxes) | 126410 | 3165 | 2.4 % | 0.63 |
| campus white (ABP), daylight | 17 | 74911 (66 % of the boxes) | 73168 | 1743 | 2.3 % | 0.56 |
| campus white, daylight | 21 | 240014 (73 % of the boxes) | 233788 | 6226 | 2.6 % | 0.60 |
| glass table, daylight | 8 | 84592 (78 % of the boxes) | 82758 | 1834 | 2.2 % | 0.54 |
| home white, daylight | 16 | 157578 (79 % of the boxes) | 154752 | 2826 | 1.8 % | 0.42 |
| pale wood, dim overhead | 7 | 86557 (76 % of the boxes) | 84500 | 2057 | 2.4 % | 0.58 |
| lamp, bathroom tile | 28 | 286643 (68 % of the boxes) | 252495 | 34148 | 11.9 % | 2.99 |
| lamp, black ottoman | 28 | 170601 (29 % of the boxes) | 113421 | 57180 | 33.5 % | 8.35 |
| lamp, glass table | 28 | 350794 (81 % of the boxes) | 336787 | 14007 | 4.0 % | 0.94 |
| lamp, wood desk, brightness 3 and 6 | 60 | 421577 (35 % of the boxes) | 311337 | 110240 | 26.1 % | 6.60 |
| lamp, wood desk, brightness 1 (not a target) | 30 | 39345 (7 % of the boxes) | 25685 | 13660 | 34.7 % | 8.15 |
| **all, brightness 1 left out** | 231 | 2082217 (53 % of the boxes) | 1835351 | 246866 | 11.9 % | 2.96 |
| all | 261 | 2121562 (47 % of the boxes) | 1861036 | 260526 | 12.3 % | 3.06 |

Which test said no, in the runs that do not paint a flickering pixel (share of those runs):

| place and light | orange: hue too low (red side) | orange: hue too high (yellow side) | orange: saturation too low | blue: hue too low (green side) | blue: hue too high (purple side) | blue: saturation too low | brightness under 40 | two limits at once | patch rule: the patch is bigger than a barrel | patch rule: the patch fills under 0.4 of its box | patch rule: below the patch's lowest core pixel | patch rule (not told apart) | the other color took it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| black table, daylight | 0 % | 63 % | 9 % | 21 % | 0 % | 5 % | 0 % | 2 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus gray table | 66 % | 1 % | 3 % | 2 % | 18 % | 6 % | 1 % | 3 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white (ABP), daylight | 19 % | 6 % | 23 % | 3 % | 11 % | 24 % | 2 % | 11 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| campus white, daylight | 11 % | 14 % | 24 % | 19 % | 2 % | 20 % | 2 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass table, daylight | 33 % | 0 % | 36 % | 2 % | 10 % | 11 % | 0 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| home white, daylight | 25 % | 6 % | 24 % | 7 % | 10 % | 20 % | 1 % | 7 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| pale wood, dim overhead | 46 % | 6 % | 19 % | 2 % | 7 % | 13 % | 1 % | 7 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, bathroom tile | 0 % | 60 % | 7 % | 21 % | 0 % | 4 % | 0 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, black ottoman | 1 % | 55 % | 12 % | 12 % | 0 % | 8 % | 1 % | 10 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, glass table | 15 % | 3 % | 44 % | 2 % | 8 % | 13 % | 0 % | 17 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 3 and 6 | 0 % | 38 % | 14 % | 28 % | 0 % | 13 % | 0 % | 7 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| lamp, wood desk, brightness 1 (not a target) | 13 % | 16 % | 19 % | 0 % | 0 % | 0 % | 24 % | 29 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| **all, brightness 1 left out** | 3 % | 42 % | 14 % | 20 % | 1 % | 10 % | 1 % | 8 % | 0 % | 0 % | 0 % | 0 % | 0 % |

How far a painted pixel sits from its nearest limit, in units of its own noise (share of the pixels painted in any run):

| place and light | outside on average | 0 to 1 | 1 to 2 | 2 to 3 | 3 to 5 | over 5 | within 2 |
|---|---|---|---|---|---|---|---|
| black table, daylight | 14.1 % | 12.7 % | 12.5 % | 23.7 % | 9.4 % | 27.6 % | 39.2 % |
| campus gray table | 2.2 % | 1.8 % | 4.3 % | 7.7 % | 6.7 % | 77.3 % | 8.3 % |
| campus white (ABP), daylight | 1.7 % | 1.3 % | 1.7 % | 2.6 % | 5.8 % | 86.9 % | 4.7 % |
| campus white, daylight | 1.9 % | 1.9 % | 2.7 % | 3.5 % | 7.1 % | 82.9 % | 6.5 % |
| glass table, daylight | 1.8 % | 1.4 % | 1.8 % | 2.7 % | 5.8 % | 86.4 % | 5.1 % |
| home white, daylight | 1.5 % | 1.0 % | 1.7 % | 1.9 % | 4.5 % | 89.6 % | 4.1 % |
| pale wood, dim overhead | 1.9 % | 1.5 % | 2.5 % | 3.1 % | 7.6 % | 83.4 % | 5.9 % |
| lamp, bathroom tile | 9.6 % | 6.3 % | 8.2 % | 7.8 % | 12.2 % | 55.9 % | 24.1 % |
| lamp, black ottoman | 26.3 % | 19.7 % | 18.7 % | 12.6 % | 13.4 % | 9.3 % | 64.7 % |
| lamp, glass table | 2.3 % | 2.1 % | 3.0 % | 4.6 % | 14.1 % | 73.9 % | 7.4 % |
| lamp, wood desk, brightness 3 and 6 | 20.0 % | 13.9 % | 13.7 % | 11.6 % | 17.7 % | 23.1 % | 47.6 % |
| lamp, wood desk, brightness 1 (not a target) | 22.1 % | 21.4 % | 23.6 % | 14.1 % | 12.9 % | 5.9 % | 67.1 % |
| **all, brightness 1 left out** | 9.1 % | 6.7 % | 7.3 % | 7.5 % | 11.4 % | 57.9 % | 23.2 % |
| of which nearest: orange: hue too low (red side) | 0.3 % | 0.4 % | 0.7 % | 1.3 % | 2.7 % | 17.9 % | 1.4 % |
| of which nearest: orange: hue too high (yellow side) | 4.1 % | 3.2 % | 3.8 % | 3.8 % | 4.8 % | 22.0 % | 11.1 % |
| of which nearest: orange: saturation too low | 1.2 % | 0.8 % | 0.7 % | 0.5 % | 0.6 % | 1.1 % | 2.7 % |
| of which nearest: blue: hue too low (green side) | 2.2 % | 1.6 % | 1.6 % | 1.5 % | 2.6 % | 14.4 % | 5.4 % |
| of which nearest: blue: hue too high (purple side) | 0.1 % | 0.1 % | 0.1 % | 0.1 % | 0.2 % | 1.6 % | 0.3 % |
| of which nearest: blue: saturation too low | 1.2 % | 0.6 % | 0.4 % | 0.4 % | 0.5 % | 0.8 % | 2.1 % |
| of which nearest: brightness under 40 | 0.1 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.2 % | 0.2 % |

The spread of hue over the 11 runs, by chroma (max - min of the three channels):

| chroma | pixels | hue spread (hue units) | 40 x 2.0 / chroma |
|---|---|---|---|
| 0 to 29 | 29262 | 4.37 | 5.33 |
| 30 to 49 | 103781 | 1.97 | 2.00 |
| 50 to 79 | 268165 | 1.17 | 1.23 |
| 80 to 119 | 611602 | 0.73 | 0.80 |
| 120 to 255 | 1069407 | 0.50 | 0.50 |

The spread of saturation over the 11 runs, by brightness (max channel):

| brightness | pixels | saturation spread | 255 x 2.0 / brightness |
|---|---|---|---|
| 40 to 69 | 88537 | 11.11 | 9.27 |
| 70 to 99 | 178584 | 7.17 | 6.00 |
| 100 to 149 | 678247 | 4.99 | 4.08 |
| 150 to 199 | 781495 | 3.64 | 2.91 |
| 200 to 255 | 352212 | 3.04 | 2.24 |

Painted pixels with a channel at 255 in the clean photo (in scope): 231 of 2082217 (0.0 %).
