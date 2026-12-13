# L-f step 1: what each rule paints, per barrel part (train frames, brightness 1 out; measuring only)

Made by `experiments/2026-12-12_lf_warm/tables.py` from `measure.json`. 474 labelled barrels in scope; the part table reads the 323 that are plain (not hidden, not cut by the frame, not held, stripe visible) and whose label box the camera geometry fits (top and bottom within a quarter of the height).

**How to read.** A part is the middle 60 % of the box's width over the part's rows (lid, body above the stripe, stripe, body below it; rows from the label box and the camera geometry). Every number is a share (%) of the part's pixels, pooled over the barrels of the set, painted in the part's OWN color (the body color; for the stripe the other color).

- **fixed colors**: the color step of today (orange hue 3 to 13, S at least 140; blue hue 103 to 119, S at least 113; brightness at least 40).
- **left: ...**: of the pixels the fixed colors do not paint, which gate refuses them (too dark = brightness under 40; hue; saturation; both). Shares of all the part's pixels.
- **+ stage 11**: today's final mask (fixed colors plus the paint of the stripe by contrast).
- **R1 final**: the mask of version R1 (today + frame-edge rule + stage 12; C1s is built on it); **of it stage 12**: the pixels stage 12 added.
- **corrected, fixed**: the fixed colors on the corrected picture (N10S1's first step); **+ wide patches**: after N10S1's wider windows in barrel-sized patches (orange hue to 20, blue hue from 95, blue S from 60); **N10S1 final**: its final mask.
- **wide, every pixel**: the same wider windows on the original picture with no patch rule (what the window itself holds).
- hue / sat / value: the median over the barrels of each part's median (OpenCV units; hue 178 is written -2).

## The lamps pooled

### warm lamp

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 29 | 5755 | 17 / 203 / 188 | 18 | 0 | 80 | 1 | 2 | 43 | 63 | 20 | 15 | 19 | 50 | 68 |
| orange | upper (orange) | 29 | 25739 | 11 / 215 / 190 | 57 | 0 | 42 | 0 | 1 | 82 | 89 | 7 | 48 | 54 | 76 | 97 |
| orange | stripe (blue) | 29 | 11531 | 34 / 44 / 59 | 13 | 11 | 5 | 12 | 58 | 78 | 78 | 0 | 36 | 38 | 52 | 21 |
| orange | lower (orange) | 29 | 15314 | 9 / 219 / 168 | 94 | 0 | 5 | 0 | 0 | 98 | 98 | 0 | 87 | 90 | 95 | 99 |
| blue | lid (blue) | 31 | 5208 | 25 / 109 / 102 | 10 | 2 | 21 | 2 | 64 | 66 | 66 | 0 | 27 | 42 | 57 | 11 |
| blue | upper (blue) | 31 | 24372 | 83 / 36 / 80 | 12 | 0 | 1 | 15 | 71 | 88 | 88 | 0 | 69 | 78 | 87 | 23 |
| blue | stripe (orange) | 31 | 11057 | 11 / 218 / 169 | 80 | 0 | 18 | 1 | 1 | 92 | 97 | 4 | 70 | 71 | 87 | 98 |
| blue | lower (blue) | 31 | 15074 | 21 / 42 / 55 | 12 | 12 | 1 | 7 | 67 | 85 | 85 | 0 | 28 | 49 | 67 | 14 |

### mid lamp

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 46 | 9088 | 16 / 196 / 181 | 17 | 1 | 75 | 2 | 5 | 31 | 35 | 4 | 16 | 28 | 50 | 72 |
| orange | upper (orange) | 46 | 40030 | 12 / 214 / 184 | 60 | 2 | 37 | 0 | 1 | 71 | 73 | 2 | 50 | 60 | 75 | 95 |
| orange | stripe (blue) | 46 | 17896 | 105 / 51 / 63 | 27 | 23 | 4 | 13 | 33 | 70 | 70 | 0 | 49 | 51 | 56 | 34 |
| orange | lower (orange) | 46 | 23722 | 9 / 216 / 158 | 81 | 12 | 6 | 0 | 0 | 83 | 83 | 0 | 77 | 81 | 86 | 88 |
| blue | lid (blue) | 46 | 7642 | 38 / 86 / 108 | 20 | 9 | 12 | 15 | 44 | 60 | 59 | 0 | 51 | 59 | 62 | 47 |
| blue | upper (blue) | 46 | 36378 | 103 / 82 / 90 | 28 | 9 | 5 | 31 | 27 | 83 | 82 | 0 | 79 | 85 | 87 | 65 |
| blue | stripe (orange) | 46 | 16456 | 10 / 216 / 159 | 79 | 2 | 16 | 1 | 1 | 88 | 86 | 0 | 70 | 80 | 85 | 96 |
| blue | lower (blue) | 46 | 22500 | 96 / 30 / 57 | 23 | 20 | 1 | 9 | 47 | 77 | 77 | 0 | 42 | 56 | 60 | 28 |

### cool lamp

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 29 | 5763 | 19 / 162 / 176 | 10 | 0 | 67 | 2 | 20 | 56 | 56 | 0 | 11 | 26 | 50 | 64 |
| orange | upper (orange) | 29 | 25779 | 14 / 210 / 176 | 42 | 0 | 57 | 1 | 1 | 90 | 90 | 0 | 41 | 55 | 79 | 97 |
| orange | stripe (blue) | 29 | 11589 | 105 / 153 / 76 | 39 | 4 | 12 | 32 | 12 | 78 | 79 | 1 | 67 | 68 | 78 | 67 |
| orange | lower (orange) | 29 | 15300 | 10 / 213 / 142 | 81 | 3 | 14 | 2 | 0 | 93 | 93 | 0 | 79 | 84 | 92 | 95 |
| blue | lid (blue) | 31 | 5184 | 100 / 95 / 128 | 32 | 2 | 22 | 8 | 36 | 53 | 54 | 0 | 66 | 71 | 71 | 69 |
| blue | upper (blue) | 31 | 24328 | 103 / 163 / 114 | 52 | 0 | 25 | 16 | 7 | 82 | 82 | 0 | 94 | 96 | 97 | 96 |
| blue | stripe (orange) | 31 | 10972 | 12 / 210 / 146 | 72 | 0 | 25 | 2 | 2 | 91 | 91 | 0 | 69 | 78 | 86 | 96 |
| blue | lower (blue) | 31 | 14977 | 103 / 85 / 66 | 33 | 13 | 13 | 20 | 21 | 67 | 72 | 5 | 57 | 68 | 73 | 52 |

### window, overhead

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 51 | 25068 | 9 / 124 / 167 | 49 | 0 | 2 | 10 | 39 | 49 | 50 | 1 | 46 | 46 | 48 | 51 |
| orange | upper (orange) | 51 | 66522 | 8 / 217 / 195 | 89 | 0 | 5 | 0 | 6 | 91 | 92 | 1 | 89 | 89 | 92 | 91 |
| orange | stripe (blue) | 51 | 26363 | 109 / 225 / 133 | 54 | 0 | 43 | 1 | 2 | 54 | 56 | 2 | 54 | 55 | 57 | 58 |
| orange | lower (orange) | 51 | 28952 | 8 / 220 / 175 | 73 | 1 | 19 | 1 | 6 | 79 | 82 | 3 | 74 | 74 | 82 | 79 |
| blue | lid (blue) | 60 | 11295 | 108 / 130 / 140 | 64 | 1 | 14 | 12 | 9 | 64 | 65 | 0 | 63 | 80 | 80 | 87 |
| blue | upper (blue) | 60 | 51502 | 107 / 227 / 170 | 80 | 0 | 10 | 1 | 9 | 80 | 82 | 2 | 81 | 89 | 89 | 92 |
| blue | stripe (orange) | 60 | 23128 | 8 / 214 / 192 | 66 | 0 | 16 | 1 | 17 | 71 | 72 | 1 | 67 | 69 | 76 | 70 |
| blue | lower (blue) | 60 | 30663 | 108 / 230 / 143 | 81 | 0 | 17 | 1 | 0 | 84 | 85 | 2 | 83 | 93 | 95 | 96 |

## Stage 11 at the stripe, each side on its own (plain barrels)

The mean over stage 11's window of (body above - stripe) and of (body below - stripe), signed so that a barrel's own stripe is positive; stage 11's score is the smaller of the two and its floor is 1.15.

| set | barrel | barrels | against above (median) | against below (median) | lower side the weaker | stage 11 strength (median) | under the floor |
|---|---|---|---|---|---|---|---|
| lampwarm6_wood | orange | 6 | 1.57 | 1.60 | 3 of 6 | 1.54 | 0 |
| lampwarm6_wood | blue | 8 | 1.75 | 1.46 | 8 of 8 | 1.46 | 0 |
| lampwarm3_wood | orange | 6 | 1.41 | 1.46 | 2 of 6 | 1.37 | 0 |
| lampwarm3_wood | blue | 8 | 1.49 | 1.30 | 8 of 8 | 1.30 | 2 |
| lampwarm6_ottoman | orange | 5 | 1.48 | 1.44 | 5 of 5 | 1.39 | 0 |
| lampwarm6_ottoman | blue | 5 | 1.35 | 1.25 | 5 of 5 | 1.24 | 2 |
| lampwarm6_glass | orange | 6 | 3.21 | 3.20 | 2 of 6 | 3.10 | 0 |
| lampwarm6_glass | blue | 4 | 3.36 | 3.04 | 4 of 4 | 3.00 | 0 |
| lampwarm6_bathtile | orange | 6 | 1.62 | 1.62 | 3 of 6 | 1.59 | 0 |
| lampwarm6_bathtile | blue | 6 | 1.75 | 1.53 | 6 of 6 | 1.53 | 0 |
| lampmid6_wood | orange | 6 | 1.73 | 1.76 | 3 of 6 | 1.69 | 0 |
| lampmid6_wood | blue | 8 | 1.98 | 1.52 | 8 of 8 | 1.52 | 0 |
| lampmid3_wood | orange | 6 | 1.36 | 1.39 | 2 of 6 | 1.30 | 0 |
| lampmid3_wood | blue | 8 | 1.44 | 1.21 | 8 of 8 | 1.21 | 3 |
| lampmid6_ottoman | orange | 5 | 1.96 | 1.85 | 5 of 5 | 1.76 | 0 |
| lampmid6_ottoman | blue | 5 | 1.71 | 1.66 | 4 of 5 | 1.57 | 0 |
| lampmid3_ottoman | orange | 5 | 0.06 | 0.03 | 4 of 5 | 0.03 | 5 |
| lampmid3_ottoman | blue | 5 | 0.00 | 0.00 | 0 of 5 | 0.00 | 5 |
| lampmid6_glass | orange | 6 | 3.36 | 3.36 | 2 of 6 | 3.27 | 0 |
| lampmid6_glass | blue | 4 | 3.53 | 3.28 | 4 of 4 | 3.24 | 0 |
| lampmid3_glass | orange | 6 | 3.40 | 3.28 | 5 of 6 | 3.20 | 0 |
| lampmid3_glass | blue | 4 | 3.47 | 3.26 | 4 of 4 | 3.22 | 0 |
| lampmid6_bathtile | orange | 6 | 1.95 | 1.91 | 3 of 6 | 1.89 | 0 |
| lampmid6_bathtile | blue | 6 | 2.16 | 1.85 | 6 of 6 | 1.85 | 0 |
| lampmid3_bathtile | orange | 6 | 1.75 | 1.73 | 5 of 6 | 1.71 | 0 |
| lampmid3_bathtile | blue | 6 | 1.92 | 1.71 | 6 of 6 | 1.71 | 0 |
| lampcool6_wood | orange | 6 | 2.00 | 2.01 | 3 of 6 | 1.95 | 0 |
| lampcool6_wood | blue | 8 | 2.25 | 1.63 | 8 of 8 | 1.63 | 0 |
| lampcool3_wood | orange | 6 | 1.53 | 1.57 | 2 of 6 | 1.44 | 0 |
| lampcool3_wood | blue | 8 | 1.83 | 1.37 | 8 of 8 | 1.37 | 1 |
| lampcool6_ottoman | orange | 5 | 2.46 | 2.28 | 5 of 5 | 2.18 | 0 |
| lampcool6_ottoman | blue | 5 | 2.01 | 2.03 | 1 of 5 | 1.83 | 0 |
| lampcool6_glass | orange | 6 | 3.45 | 3.28 | 5 of 6 | 3.22 | 0 |
| lampcool6_glass | blue | 4 | 3.38 | 3.31 | 4 of 4 | 3.27 | 0 |
| lampcool6_bathtile | orange | 6 | 2.66 | 2.58 | 5 of 6 | 2.57 | 0 |
| lampcool6_bathtile | blue | 6 | 3.06 | 2.59 | 6 of 6 | 2.59 | 0 |
| both_abpgray | orange | 5 | 4.07 | 4.06 | 2 of 5 | 3.95 | 0 |
| both_abpgray | blue | 5 | 4.00 | 4.04 | 1 of 5 | 3.93 | 0 |
| campus_light | orange | 17 | 2.63 | 2.30 | 14 of 17 | 2.27 | 2 |
| campus_light | blue | 14 | 2.81 | 2.55 | 13 of 14 | 2.50 | 0 |
| overheaddim_palewood | orange | 6 | 3.46 | 3.62 | 0 of 6 | 3.43 | 0 |
| overheaddim_palewood | blue | 4 | 3.26 | 3.18 | 2 of 4 | 3.04 | 0 |
| window_abpwhite | orange | 3 | 3.54 | 3.59 | 0 of 3 | 3.49 | 0 |
| window_abpwhite | blue | 14 | 3.56 | 3.56 | 6 of 14 | 3.45 | 0 |
| window_black | orange | 6 | 1.14 | 1.37 | 0 of 6 | 1.14 | 3 |
| window_black | blue | 8 | 1.09 | 1.50 | 0 of 8 | 1.05 | 6 |
| window_glass | orange | 6 | 3.42 | 3.38 | 3 of 6 | 3.29 | 0 |
| window_glass | blue | 4 | 3.30 | 3.23 | 2 of 4 | 3.16 | 0 |
| window_light | orange | 8 | 3.72 | 3.69 | 7 of 8 | 3.59 | 0 |
| window_light | blue | 11 | 3.75 | 3.62 | 11 of 11 | 3.58 | 0 |

## Every lamp set on its own

### Warm lamp: `lampwarm6_wood`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 1219 | 20 / 200 / 234 | 8 | 0 | 92 | 0 | 0 | 10 | 10 | 0 | 3 | 3 | 3 | 44 |
| orange | upper (orange) | 6 | 5764 | 12 / 216 / 224 | 75 | 0 | 24 | 0 | 0 | 88 | 88 | 0 | 70 | 70 | 71 | 96 |
| orange | stripe (blue) | 6 | 2641 | 18 / 38 / 68 | 0 | 0 | 8 | 2 | 89 | 92 | 92 | 0 | 34 | 34 | 40 | 0 |
| orange | lower (orange) | 6 | 3439 | 8 / 220 / 184 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 100 | 100 | 100 |
| blue | lid (blue) | 8 | 1387 | 21 / 125 / 163 | 0 | 0 | 42 | 0 | 58 | 58 | 58 | 0 | 24 | 37 | 37 | 0 |
| blue | upper (blue) | 8 | 6229 | 78 / 30 / 86 | 0 | 0 | 1 | 9 | 90 | 99 | 99 | 0 | 88 | 88 | 93 | 3 |
| blue | stripe (orange) | 8 | 2783 | 10 / 218 / 190 | 99 | 0 | 0 | 1 | 0 | 99 | 99 | 0 | 92 | 92 | 92 | 99 |
| blue | lower (blue) | 8 | 3778 | 14 / 52 / 62 | 0 | 0 | 2 | 1 | 97 | 99 | 99 | 0 | 30 | 56 | 75 | 0 |

### Warm lamp: `lampwarm3_wood`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 1219 | 18 / 167 / 190 | 0 | 0 | 92 | 1 | 7 | 41 | 41 | 0 | 0 | 0 | 8 | 89 |
| orange | upper (orange) | 6 | 5764 | 14 / 206 / 189 | 46 | 0 | 53 | 0 | 0 | 89 | 89 | 0 | 26 | 26 | 34 | 100 |
| orange | stripe (blue) | 6 | 2641 | 22 / 18 / 59 | 0 | 0 | 5 | 3 | 92 | 82 | 82 | 0 | 9 | 9 | 18 | 0 |
| orange | lower (orange) | 6 | 3439 | 12 / 211 / 139 | 96 | 0 | 4 | 0 | 0 | 99 | 99 | 0 | 84 | 84 | 86 | 100 |
| blue | lid (blue) | 8 | 1387 | 22 / 72 / 124 | 0 | 0 | 22 | 1 | 77 | 52 | 52 | 0 | 6 | 46 | 49 | 0 |
| blue | upper (blue) | 8 | 6229 | 83 / 24 / 76 | 0 | 0 | 0 | 21 | 79 | 83 | 83 | 0 | 44 | 75 | 87 | 1 |
| blue | stripe (orange) | 8 | 2783 | 12 / 204 / 146 | 78 | 0 | 18 | 2 | 1 | 93 | 93 | 0 | 57 | 57 | 66 | 97 |
| blue | lower (blue) | 8 | 3778 | 16 / 19 / 53 | 0 | 1 | 0 | 4 | 95 | 83 | 83 | 0 | 9 | 53 | 73 | 1 |

### Warm lamp: `lampwarm6_ottoman`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 5 | 2222 | 19 / 206 / 152 | 2 | 0 | 98 | 0 | 0 | 46 | 97 | 51 | 1 | 10 | 87 | 59 |
| orange | upper (orange) | 5 | 7776 | 16 / 211 / 156 | 17 | 0 | 82 | 0 | 1 | 61 | 84 | 23 | 8 | 26 | 93 | 94 |
| orange | stripe (blue) | 5 | 3306 | 101 / 46 / 38 | 0 | 40 | 7 | 37 | 17 | 45 | 45 | 0 | 25 | 25 | 61 | 27 |
| orange | lower (orange) | 5 | 4224 | 11 / 218 / 96 | 84 | 1 | 15 | 0 | 0 | 95 | 95 | 0 | 67 | 78 | 97 | 98 |
| blue | lid (blue) | 5 | 1044 | 55 / 27 / 60 | 0 | 7 | 1 | 8 | 85 | 68 | 68 | 0 | 1 | 1 | 68 | 1 |
| blue | upper (blue) | 5 | 4748 | 101 / 63 / 84 | 0 | 2 | 2 | 38 | 58 | 64 | 64 | 0 | 41 | 41 | 70 | 50 |
| blue | stripe (orange) | 5 | 2160 | 14 / 215 / 149 | 27 | 0 | 68 | 1 | 3 | 72 | 95 | 23 | 16 | 21 | 93 | 95 |
| blue | lower (blue) | 5 | 2976 | 0 / 0 / 37 | 0 | 61 | 0 | 30 | 8 | 49 | 49 | 0 | 10 | 10 | 49 | 9 |

### Warm lamp: `lampwarm6_glass`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 639 | 9 / 214 / 190 | 87 | 0 | 4 | 6 | 3 | 87 | 87 | 0 | 87 | 87 | 87 | 87 |
| orange | upper (orange) | 6 | 3622 | 7 / 218 / 181 | 99 | 0 | 1 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 100 |
| orange | stripe (blue) | 6 | 1631 | 110 / 213 / 110 | 95 | 0 | 1 | 0 | 4 | 95 | 95 | 0 | 96 | 96 | 96 | 96 |
| orange | lower (orange) | 6 | 2354 | 7 / 222 / 166 | 99 | 0 | 0 | 0 | 1 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | lid (blue) | 4 | 600 | 110 / 159 / 102 | 90 | 4 | 1 | 3 | 2 | 90 | 90 | 0 | 91 | 91 | 91 | 93 |
| blue | upper (blue) | 4 | 3008 | 109 / 218 / 149 | 99 | 0 | 0 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | stripe (orange) | 4 | 1408 | 8 / 221 / 173 | 98 | 0 | 1 | 0 | 1 | 98 | 98 | 0 | 98 | 98 | 98 | 98 |
| blue | lower (blue) | 4 | 1886 | 110 / 210 / 125 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 100 | 100 | 100 |

### Warm lamp: `lampwarm6_bathtile`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 456 | 13 / 209 / 186 | 68 | 0 | 32 | 0 | 0 | 68 | 68 | 0 | 61 | 61 | 61 | 96 |
| orange | upper (orange) | 6 | 2813 | 8 / 221 / 208 | 97 | 0 | 3 | 0 | 0 | 97 | 97 | 0 | 96 | 96 | 96 | 100 |
| orange | stripe (blue) | 6 | 1312 | 25 / 46 / 53 | 0 | 0 | 4 | 1 | 95 | 99 | 99 | 0 | 53 | 64 | 64 | 0 |
| orange | lower (orange) | 6 | 1858 | 8 / 223 / 173 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 97 | 97 | 97 | 100 |
| blue | lid (blue) | 6 | 790 | 15 / 121 / 93 | 0 | 0 | 25 | 1 | 74 | 80 | 80 | 0 | 57 | 63 | 63 | 2 |
| blue | upper (blue) | 6 | 4158 | 53 / 32 / 58 | 0 | 0 | 2 | 1 | 97 | 99 | 99 | 0 | 89 | 92 | 92 | 1 |
| blue | stripe (orange) | 6 | 1923 | 8 / 220 / 178 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 95 | 95 | 95 | 100 |
| blue | lower (blue) | 6 | 2656 | 24 / 61 / 51 | 0 | 0 | 2 | 0 | 97 | 100 | 100 | 0 | 21 | 44 | 44 | 0 |

### Mid lamp: `lampmid6_wood`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 1219 | 20 / 162 / 233 | 3 | 0 | 91 | 1 | 4 | 48 | 48 | 0 | 1 | 1 | 1 | 40 |
| orange | upper (orange) | 6 | 5764 | 12 / 214 / 223 | 69 | 0 | 30 | 0 | 0 | 94 | 94 | 0 | 61 | 61 | 61 | 96 |
| orange | stripe (blue) | 6 | 2641 | 122 / 26 / 70 | 0 | 0 | 5 | 19 | 76 | 95 | 95 | 0 | 69 | 69 | 69 | 2 |
| orange | lower (orange) | 6 | 3439 | 9 / 219 / 178 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 100 | 100 | 100 |
| blue | lid (blue) | 8 | 1387 | 24 / 72 / 166 | 0 | 0 | 17 | 10 | 73 | 59 | 59 | 0 | 48 | 53 | 53 | 18 |
| blue | upper (blue) | 8 | 6229 | 104 / 80 / 108 | 2 | 0 | 2 | 58 | 39 | 99 | 99 | 0 | 96 | 97 | 97 | 70 |
| blue | stripe (orange) | 8 | 2783 | 10 / 216 / 186 | 94 | 0 | 4 | 2 | 0 | 98 | 98 | 0 | 87 | 87 | 87 | 98 |
| blue | lower (blue) | 8 | 3778 | 102 / 26 / 63 | 0 | 0 | 0 | 12 | 88 | 99 | 99 | 0 | 27 | 64 | 64 | 1 |

### Mid lamp: `lampmid3_wood`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 1219 | 17 / 139 / 190 | 1 | 0 | 72 | 2 | 25 | 43 | 43 | 0 | 0 | 0 | 37 | 73 |
| orange | upper (orange) | 6 | 5764 | 14 / 195 / 187 | 46 | 0 | 53 | 0 | 0 | 98 | 98 | 0 | 29 | 29 | 57 | 99 |
| orange | stripe (blue) | 6 | 2641 | 109 / 24 / 62 | 0 | 0 | 4 | 31 | 65 | 95 | 95 | 0 | 6 | 6 | 39 | 1 |
| orange | lower (orange) | 6 | 3439 | 11 / 202 / 137 | 90 | 0 | 10 | 0 | 0 | 100 | 100 | 0 | 79 | 79 | 89 | 100 |
| blue | lid (blue) | 8 | 1387 | 25 / 59 / 126 | 0 | 0 | 7 | 10 | 83 | 51 | 51 | 0 | 20 | 48 | 48 | 12 |
| blue | upper (blue) | 8 | 6229 | 104 / 52 / 88 | 0 | 0 | 0 | 62 | 38 | 79 | 79 | 0 | 63 | 85 | 92 | 33 |
| blue | stripe (orange) | 8 | 2783 | 12 / 194 / 143 | 81 | 0 | 14 | 4 | 1 | 90 | 90 | 0 | 61 | 64 | 69 | 95 |
| blue | lower (blue) | 8 | 3778 | 38 / 19 / 56 | 0 | 1 | 0 | 16 | 83 | 79 | 79 | 0 | 5 | 27 | 46 | 2 |

### Mid lamp: `lampmid6_ottoman`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 5 | 2230 | 19 / 205 / 161 | 2 | 0 | 97 | 0 | 1 | 2 | 2 | 0 | 1 | 15 | 85 | 48 |
| orange | upper (orange) | 5 | 7816 | 16 / 210 / 154 | 10 | 0 | 87 | 1 | 2 | 10 | 10 | 0 | 6 | 26 | 83 | 90 |
| orange | stripe (blue) | 5 | 3364 | 105 / 134 / 66 | 49 | 23 | 10 | 12 | 6 | 49 | 49 | 0 | 63 | 63 | 64 | 66 |
| orange | lower (orange) | 5 | 4210 | 12 / 216 / 99 | 73 | 2 | 24 | 1 | 0 | 73 | 73 | 0 | 60 | 70 | 93 | 97 |
| blue | lid (blue) | 5 | 1044 | 102 / 82 / 82 | 5 | 5 | 4 | 42 | 45 | 56 | 46 | 0 | 57 | 62 | 71 | 78 |
| blue | upper (blue) | 5 | 4794 | 104 / 122 / 113 | 56 | 0 | 12 | 28 | 4 | 80 | 73 | 0 | 89 | 91 | 93 | 95 |
| blue | stripe (orange) | 5 | 2114 | 15 / 214 / 152 | 18 | 0 | 79 | 1 | 1 | 67 | 53 | 0 | 12 | 50 | 83 | 98 |
| blue | lower (blue) | 5 | 2930 | 106 / 118 / 56 | 48 | 31 | 4 | 15 | 2 | 54 | 52 | 0 | 65 | 66 | 67 | 67 |

### Mid lamp: `lampmid3_ottoman`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 5 | 2230 | 16 / 205 / 61 | 5 | 2 | 93 | 0 | 0 | 5 | 21 | 16 | 2 | 38 | 38 | 97 |
| orange | upper (orange) | 5 | 7816 | 13 / 207 / 57 | 54 | 9 | 37 | 0 | 0 | 54 | 63 | 9 | 27 | 56 | 56 | 91 |
| orange | stripe (blue) | 5 | 3364 | 0 / 0 / 14 | 0 | 97 | 3 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 0 |
| orange | lower (orange) | 5 | 4210 | 11 / 87 / 25 | 31 | 65 | 3 | 0 | 0 | 31 | 33 | 1 | 31 | 41 | 41 | 35 |
| blue | lid (blue) | 5 | 1044 | 0 / 0 / 21 | 13 | 54 | 1 | 24 | 9 | 13 | 13 | 0 | 26 | 26 | 42 | 38 |
| blue | upper (blue) | 5 | 4794 | 103 / 58 / 30 | 21 | 70 | 1 | 7 | 1 | 21 | 21 | 0 | 30 | 30 | 34 | 28 |
| blue | stripe (orange) | 5 | 2114 | 13 / 209 / 52 | 60 | 17 | 22 | 1 | 0 | 60 | 60 | 0 | 31 | 66 | 66 | 82 |
| blue | lower (blue) | 5 | 2930 | 0 / 0 / 13 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

### Mid lamp: `lampmid6_glass`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 639 | 9 / 206 / 189 | 85 | 1 | 3 | 7 | 4 | 85 | 85 | 0 | 85 | 85 | 85 | 85 |
| orange | upper (orange) | 6 | 3622 | 8 / 218 / 178 | 99 | 0 | 1 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| orange | stripe (blue) | 6 | 1631 | 109 / 226 / 116 | 97 | 0 | 1 | 0 | 3 | 97 | 97 | 0 | 97 | 97 | 97 | 97 |
| orange | lower (orange) | 6 | 2354 | 8 / 220 / 162 | 99 | 0 | 0 | 0 | 1 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | lid (blue) | 4 | 600 | 109 / 190 / 117 | 94 | 4 | 1 | 0 | 1 | 94 | 94 | 0 | 94 | 94 | 94 | 95 |
| blue | upper (blue) | 4 | 3008 | 108 / 227 / 151 | 99 | 0 | 0 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | stripe (orange) | 4 | 1408 | 8 / 219 / 168 | 98 | 0 | 1 | 0 | 1 | 98 | 98 | 0 | 98 | 98 | 98 | 98 |
| blue | lower (blue) | 4 | 1886 | 109 / 224 / 128 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 100 | 100 | 100 |

### Mid lamp: `lampmid3_glass`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 639 | 8 / 200 / 180 | 81 | 1 | 3 | 9 | 7 | 81 | 81 | 0 | 84 | 84 | 84 | 82 |
| orange | upper (orange) | 6 | 3622 | 7 / 212 / 178 | 99 | 0 | 1 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| orange | stripe (blue) | 6 | 1631 | 109 / 229 / 127 | 97 | 0 | 1 | 0 | 2 | 97 | 97 | 0 | 97 | 97 | 97 | 97 |
| orange | lower (orange) | 6 | 2354 | 7 / 210 / 162 | 99 | 0 | 0 | 0 | 1 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | lid (blue) | 4 | 600 | 109 / 208 / 122 | 94 | 4 | 1 | 1 | 0 | 94 | 94 | 0 | 94 | 94 | 94 | 96 |
| blue | upper (blue) | 4 | 3008 | 108 / 228 / 164 | 99 | 0 | 0 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | stripe (orange) | 4 | 1408 | 8 / 214 / 172 | 97 | 0 | 2 | 0 | 1 | 97 | 97 | 0 | 98 | 98 | 98 | 97 |
| blue | lower (blue) | 4 | 1886 | 110 / 230 / 139 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 100 | 100 | 100 |

### Mid lamp: `lampmid6_bathtile`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 456 | 14 / 198 / 181 | 47 | 0 | 53 | 0 | 0 | 62 | 62 | 0 | 42 | 42 | 42 | 95 |
| orange | upper (orange) | 6 | 2813 | 10 / 219 / 203 | 95 | 0 | 5 | 0 | 0 | 96 | 96 | 0 | 95 | 95 | 95 | 100 |
| orange | stripe (blue) | 6 | 1312 | 101 / 67 / 61 | 2 | 0 | 3 | 28 | 67 | 100 | 100 | 0 | 80 | 89 | 89 | 41 |
| orange | lower (orange) | 6 | 1858 | 8 / 222 / 166 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 98 | 98 | 98 | 100 |
| blue | lid (blue) | 6 | 790 | 18 / 102 / 105 | 18 | 0 | 41 | 9 | 32 | 78 | 78 | 0 | 64 | 66 | 66 | 58 |
| blue | upper (blue) | 6 | 4158 | 100 / 100 / 70 | 9 | 0 | 20 | 14 | 58 | 99 | 99 | 0 | 96 | 97 | 97 | 85 |
| blue | stripe (orange) | 6 | 1923 | 9 / 219 / 169 | 99 | 0 | 0 | 1 | 0 | 99 | 99 | 0 | 97 | 97 | 97 | 99 |
| blue | lower (blue) | 6 | 2656 | 93 / 51 / 55 | 0 | 0 | 0 | 10 | 90 | 100 | 100 | 0 | 86 | 91 | 91 | 16 |

### Mid lamp: `lampmid3_bathtile`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 456 | 16 / 202 / 167 | 21 | 0 | 77 | 0 | 2 | 50 | 50 | 0 | 18 | 18 | 18 | 89 |
| orange | upper (orange) | 6 | 2813 | 10 / 218 / 194 | 92 | 0 | 8 | 0 | 0 | 96 | 96 | 0 | 91 | 91 | 91 | 100 |
| orange | stripe (blue) | 6 | 1312 | 98 / 44 / 54 | 0 | 1 | 1 | 24 | 74 | 99 | 99 | 0 | 30 | 45 | 45 | 10 |
| orange | lower (orange) | 6 | 1858 | 10 / 219 / 156 | 97 | 0 | 3 | 0 | 0 | 100 | 100 | 0 | 96 | 96 | 96 | 100 |
| blue | lid (blue) | 6 | 790 | 20 / 90 / 98 | 11 | 0 | 25 | 12 | 52 | 77 | 77 | 0 | 60 | 64 | 64 | 47 |
| blue | upper (blue) | 6 | 4158 | 101 / 56 / 60 | 4 | 0 | 6 | 35 | 54 | 99 | 99 | 0 | 76 | 87 | 87 | 42 |
| blue | stripe (orange) | 6 | 1923 | 10 / 218 / 158 | 98 | 0 | 1 | 1 | 0 | 99 | 99 | 0 | 96 | 96 | 96 | 99 |
| blue | lower (blue) | 6 | 2656 | 79 / 24 / 46 | 0 | 20 | 0 | 14 | 66 | 99 | 99 | 0 | 10 | 43 | 43 | 3 |

### Cool lamp: `lampcool6_wood`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 1219 | 21 / 132 / 226 | 0 | 0 | 61 | 1 | 37 | 38 | 38 | 0 | 0 | 6 | 6 | 23 |
| orange | upper (orange) | 6 | 5764 | 14 / 212 / 220 | 39 | 0 | 60 | 0 | 1 | 84 | 86 | 1 | 36 | 47 | 47 | 95 |
| orange | stripe (blue) | 6 | 2641 | 107 / 84 / 84 | 7 | 0 | 6 | 62 | 25 | 71 | 75 | 5 | 81 | 81 | 81 | 74 |
| orange | lower (orange) | 6 | 3439 | 10 / 218 / 167 | 99 | 0 | 1 | 0 | 0 | 100 | 100 | 0 | 99 | 99 | 99 | 100 |
| blue | lid (blue) | 8 | 1371 | 56 / 72 / 188 | 2 | 1 | 34 | 7 | 56 | 11 | 11 | 0 | 57 | 60 | 60 | 53 |
| blue | upper (blue) | 8 | 6169 | 103 / 140 / 136 | 54 | 0 | 31 | 8 | 6 | 79 | 79 | 0 | 98 | 99 | 99 | 98 |
| blue | stripe (orange) | 8 | 2757 | 12 / 212 / 174 | 87 | 0 | 9 | 3 | 1 | 96 | 96 | 0 | 84 | 85 | 85 | 96 |
| blue | lower (blue) | 8 | 3744 | 104 / 51 / 63 | 1 | 0 | 0 | 52 | 48 | 40 | 60 | 20 | 45 | 72 | 72 | 23 |

### Cool lamp: `lampcool3_wood`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 1219 | 20 / 124 / 174 | 0 | 0 | 54 | 0 | 45 | 9 | 9 | 0 | 0 | 0 | 4 | 52 |
| orange | upper (orange) | 6 | 5764 | 14 / 199 / 170 | 34 | 0 | 65 | 0 | 0 | 95 | 95 | 0 | 31 | 31 | 70 | 99 |
| orange | stripe (blue) | 6 | 2641 | 103 / 43 / 53 | 0 | 0 | 3 | 75 | 22 | 96 | 96 | 0 | 16 | 16 | 60 | 13 |
| orange | lower (orange) | 6 | 3439 | 12 / 211 / 122 | 91 | 0 | 8 | 1 | 0 | 98 | 98 | 0 | 83 | 83 | 92 | 99 |
| blue | lid (blue) | 8 | 1379 | 26 / 64 / 133 | 2 | 1 | 19 | 11 | 67 | 55 | 55 | 1 | 47 | 55 | 55 | 46 |
| blue | upper (blue) | 8 | 6199 | 103 / 97 / 93 | 23 | 0 | 6 | 51 | 21 | 96 | 96 | 0 | 89 | 95 | 97 | 88 |
| blue | stripe (orange) | 8 | 2770 | 13 / 206 / 128 | 73 | 0 | 21 | 4 | 2 | 92 | 92 | 1 | 65 | 70 | 78 | 94 |
| blue | lower (blue) | 8 | 3761 | 27 / 20 / 45 | 0 | 35 | 0 | 29 | 36 | 94 | 94 | 0 | 4 | 20 | 38 | 3 |

### Cool lamp: `lampcool6_ottoman`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 5 | 2230 | 19 / 189 / 138 | 0 | 0 | 97 | 1 | 2 | 91 | 91 | 0 | 0 | 36 | 96 | 86 |
| orange | upper (orange) | 5 | 7816 | 17 / 204 / 134 | 5 | 0 | 91 | 1 | 3 | 86 | 86 | 0 | 5 | 46 | 94 | 95 |
| orange | stripe (blue) | 5 | 3364 | 105 / 197 / 76 | 69 | 15 | 12 | 2 | 3 | 76 | 76 | 0 | 75 | 75 | 75 | 79 |
| orange | lower (orange) | 5 | 4210 | 13 / 210 / 85 | 42 | 12 | 41 | 5 | 1 | 79 | 79 | 0 | 38 | 58 | 81 | 83 |
| blue | lid (blue) | 5 | 1044 | 104 / 132 / 94 | 58 | 3 | 23 | 11 | 5 | 81 | 81 | 0 | 75 | 87 | 89 | 94 |
| blue | upper (blue) | 5 | 4794 | 103 / 175 / 125 | 62 | 0 | 35 | 2 | 1 | 87 | 87 | 0 | 87 | 92 | 95 | 98 |
| blue | stripe (orange) | 5 | 2114 | 16 / 208 / 130 | 8 | 0 | 88 | 1 | 2 | 75 | 75 | 0 | 9 | 48 | 82 | 97 |
| blue | lower (blue) | 5 | 2930 | 105 / 204 / 76 | 75 | 20 | 4 | 1 | 0 | 77 | 77 | 0 | 80 | 81 | 81 | 79 |

### Cool lamp: `lampcool6_glass`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 639 | 10 / 192 / 178 | 79 | 0 | 3 | 12 | 6 | 79 | 79 | 0 | 81 | 81 | 81 | 79 |
| orange | upper (orange) | 6 | 3622 | 8 / 210 / 172 | 99 | 0 | 1 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| orange | stripe (blue) | 6 | 1631 | 109 / 230 / 124 | 98 | 0 | 0 | 0 | 2 | 98 | 98 | 0 | 98 | 98 | 98 | 98 |
| orange | lower (orange) | 6 | 2354 | 8 / 208 / 154 | 99 | 0 | 0 | 0 | 1 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | lid (blue) | 4 | 600 | 108 / 210 / 130 | 96 | 3 | 0 | 0 | 0 | 96 | 96 | 0 | 96 | 96 | 96 | 97 |
| blue | upper (blue) | 4 | 3008 | 108 / 228 / 157 | 99 | 0 | 0 | 0 | 0 | 99 | 99 | 0 | 99 | 99 | 99 | 99 |
| blue | stripe (orange) | 4 | 1408 | 8 / 210 / 164 | 98 | 0 | 1 | 0 | 1 | 98 | 98 | 0 | 98 | 98 | 98 | 98 |
| blue | lower (blue) | 4 | 1886 | 108 / 230 / 135 | 100 | 0 | 0 | 0 | 0 | 100 | 100 | 0 | 100 | 100 | 100 | 100 |

### Cool lamp: `lampcool6_bathtile`

| barrel | part (paint) | barrels | pixels | hue / sat / value | fixed colors | left: too dark | left: hue | left: sat | left: hue + sat | + stage 11 | R1 final | of it stage 12 | corrected, fixed | + wide patches | N10S1 final | wide, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orange | lid (orange) | 6 | 456 | 17 / 163 / 148 | 20 | 0 | 62 | 5 | 13 | 20 | 20 | 0 | 29 | 29 | 29 | 75 |
| orange | upper (orange) | 6 | 2813 | 10 / 219 / 184 | 92 | 0 | 8 | 0 | 0 | 92 | 92 | 0 | 95 | 95 | 95 | 99 |
| orange | stripe (blue) | 6 | 1312 | 101 / 173 / 73 | 33 | 0 | 62 | 0 | 4 | 33 | 33 | 0 | 86 | 92 | 92 | 93 |
| orange | lower (orange) | 6 | 1858 | 9 / 220 / 142 | 96 | 0 | 4 | 0 | 0 | 96 | 96 | 0 | 97 | 97 | 97 | 100 |
| blue | lid (blue) | 6 | 790 | 102 / 110 / 114 | 55 | 0 | 23 | 4 | 17 | 55 | 55 | 0 | 78 | 78 | 78 | 79 |
| blue | upper (blue) | 6 | 4158 | 102 / 206 / 87 | 45 | 0 | 53 | 1 | 1 | 45 | 45 | 0 | 97 | 98 | 98 | 98 |
| blue | stripe (orange) | 6 | 1923 | 10 / 219 / 143 | 97 | 0 | 1 | 1 | 1 | 97 | 97 | 0 | 97 | 97 | 97 | 98 |
| blue | lower (blue) | 6 | 2656 | 102 / 176 / 66 | 30 | 0 | 69 | 0 | 1 | 30 | 30 | 0 | 95 | 97 | 97 | 99 |

