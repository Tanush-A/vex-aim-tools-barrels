## What was measured before any judged run

Scripts in `experiments/2026-12-20_m5a_still_camera/`: `two_barrels.py`, `census.py`, `looks.py`. Full tables:
`census.md`, `look_cal_seeds11-13.md`, `look_cal_homewhite_seeds14-19.md`.

### The two barrels on noise copy 4 (camera-matched noise)

Paint of the barrel's color inside its label box padded 8 px.

| | newest copy alone | still camera | the still camera drops | the still camera adds |
|---|---|---|---|---|
| `window_light_occl_01` barrel 1 (blue, behind the orange barrel) | 784 px | 861 px | 10 px (9 painted in one copy only; 3 thin, 7 solid) | 87 px (52 kept only by the memory, 35 by the median picture; 60 above the barrel's top, on the wall) |
| `window_light_occl_02` barrel 1 (orange, behind the blue barrel) | 651 px | 659 px | 2 px at the right edge (one painted in one copy, one in two) | 10 px (one above the top row) |

- `occl_01`: the memory keeps a clump of blue-gray wall pixels that one old copy painted above the barrel. The top
  showing above the front barrel then reads 6 rows higher (108, not 114) and 47 px wide, not 43. At row 108 a barrel is
  37.7 px wide; 47 is over 1.2 times that; stage 6 refuses it ("not barrel-wide for its row"). No box.
- `occl_02`: the top is 39 px wide, not 40, and starts one row higher. The bottom reading switches from the predicted
  row 161 to a seen end at row 152. The box is 9 px shorter and no longer counts.

### The paint on all train frames (brightness 1 out, 231 frames, pixels per frame)

| | judge's noise | camera-matched noise |
|---|---|---|
| painted, newest copy alone | 11944 | 12057 |
| painted, still camera | 12808 | 13199 |
| dropped by the still camera: thin on a barrel / thin off / solid on a barrel / solid off | 118 / 412 / 24 / 40 | 99 / 495 / 114 / 242 |
| added by the still camera: on a barrel / off | 396 / 1063 | 556 / 1536 |
| false paint against the clean photo: newest copy alone, still camera | 837, 1171 | 1366, 1761 |
| missing paint against the clean photo: newest copy alone, still camera | 830, 300 | 1246, 498 |
| paint that changes from one frame to the next in a still scene: no still camera, still camera | 2337, 211 | 3585, 589 |

The still camera adds about twice the paint it drops. It cuts the paint's flicker by 84 to 91 %.

### What each rule would do to the paint (camera-matched / judge's noise)

| rule | paint flicker given back | false paint off a barrel (today 1347 / 871) | paint on a barrel dropped against the newest copy (today 212 / 142) |
|---|---|---|---|
| median only, no memory | +36 % / +39 % | 738 / 415 | 280 / 189 |
| memory only where it touches (the fallback rule) | +7 % / +5 % | 1177 / 737 | 215 / 144 |
| newest copy's paint where it touches | +7 % / +4 % | 1628 / 1095 | 67 / 25 |
| memory where it touches + newest where it touches | +17 % / +12 % | 1458 / 960 | 70 / 27 |
| newest copy's thin paint | +9 % / +8 % | 1644 / 1185 | 133 / 28 |
| all of the newest copy's paint | +12 % / +8 % | 1769 / 1201 | 32 / 5 |
| vote of the three copies + memory | −5 % / −2 % | 1235 / 823 | 231 / 153 |
| vote with 1 px tolerance + memory | +8 % / +6 % | 1975 / 1378 | 48 / 8 |
| **vote + memory only where it touches (the lead rule)** | **+1 % / +1 %** | **999 / 670** | 232 / 153 |

### Boxes on noise copies, looks only (camera-matched noise; found per frame / boxes not the one box on their barrel)

| | copy 4, home white (16 frames) | fresh copies 11 to 13, all 261 train frames | fresh copies 14 to 19, home white |
|---|---|---|---|
| No-correction (the still camera today) | 26 / 1 | 1226 / 77 | 167 / 1 |
| the newest copy alone (no still camera) | 28 / 0 | 1205 / 78 | 166 / 2 |
| median only | 27 / 0 | 1218 / 67 | |
| memory only where it touches (fallback) | 27 / 0 | 1226 / 79 | |
| memory where it touches + newest where it touches | 28 / 0 | 1224 / 87 | 166 / 1 |
| vote + memory | 27 / 0 | 1223 / 66 | |
| vote + memory only where it touches (lead) | 28 / 0 | 1221 / 64 | 167 / 1 |

On the fresh copies 11 to 13 the still camera finds 21 more barrels than the newest copy alone (45 gained, 24 lost),
and at the home white table 28, 28, 28 against 27, 26, 27. Against today's still camera the lead rule gains 10 and
loses 15 barrels over the three copies; the fallback gains 5 and loses 5.

## Full check 1, the flicker run by place (camera-matched noise; No-correction -> No-correction+gentler-still-camera)

`flicker_by_place.py`; brightness 1 left out.

| place | steady | flickering (of ever found) | edge moves (of compared) | stray boxes that come and go | shown on/off | shown jumps |
|---|---|---|---|---|---|---|
| abp_gray | 14 -> 14 | 2 of 16 -> 2 of 16 | 2 of 16 -> 4 of 16 | 4 -> 4 | 0 -> 0 | 1 -> 1 |
| abp_white | 27 -> 27 | 1 of 28 -> 1 of 28 | 1 of 29 -> 1 of 29 | 0 -> 0 | 0 -> 0 | 1 -> 1 |
| campus_study | 35 -> 35 | 0 of 35 -> 0 of 35 | 2 of 35 -> 2 of 35 | 0 -> 0 | 0 -> 0 | 1 -> 1 |
| home_bathtile | 56 -> 56 | 1 of 57 -> 1 of 57 | 9 of 57 -> 10 of 57 | 22 -> 19 | 0 -> 0 | 4 -> 5 |
| home_black | 10 -> 9 | 15 of 25 -> 16 of 25 | 7 of 23 -> 8 of 19 | 0 -> 0 | 6 -> 6 | 6 -> 6 |
| home_glass | 73 -> 73 | 2 of 75 -> 2 of 75 | 2 of 75 -> 3 of 75 | 10 -> 8 | 0 -> 0 | 1 -> 1 |
| home_ottoman | 32 -> 35 | 12 of 44 -> 11 of 46 | 18 of 46 -> 18 of 46 | 1 -> 1 | 2 -> 3 | 11 -> 10 |
| home_white | 27 -> 28 | 1 of 28 -> 0 of 28 | 2 of 29 -> 2 of 29 | 0 -> 0 | 1 -> 1 | 0 -> 1 |
| home_wooddesk | 88 -> 88 | 18 of 106 -> 16 of 104 | 29 of 114 -> 31 of 112 | 2 -> 2 | 9 -> 8 | 12 -> 11 |
| uc_palewood | 13 -> 13 | 1 of 14 -> 1 of 14 | 1 of 14 -> 1 of 14 | 4 -> 4 | 0 -> 0 | 0 -> 1 |
| all | 375 -> 378 | 53 of 428 -> 50 of 428 | 73 of 438 -> 80 of 432 | 43 -> 38 | 18 -> 18 | 37 -> 38 |

The six noise copies, found against Current's own copy (placements): base mean 189.42, this version 188.67 (lower on
five copies by 0.1 to 1.7, higher on copy 4 by 0.9). The black table gives most of it: 122 placements over the six
copies for the base, 114 for this version. Boxes off a barrel: base mean 9.77, this version 7.91, lower on every copy.

## Full check 2, the flicker run by place (the judge's noise; No-correction -> No-correction+gentler-still-camera)

| place | steady | flickering (of ever found) | edge moves (of compared) | stray boxes that come and go | shown on/off | shown jumps |
|---|---|---|---|---|---|---|
| abp_gray | 15 -> 15 | 0 of 15 -> 0 of 15 | 0 of 16 -> 0 of 16 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| abp_white | 27 -> 27 | 1 of 28 -> 1 of 28 | 1 of 29 -> 1 of 29 | 0 -> 0 | 0 -> 0 | 1 -> 1 |
| campus_study | 35 -> 35 | 0 of 35 -> 0 of 35 | 2 of 35 -> 1 of 35 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| home_bathtile | 57 -> 57 | 0 of 57 -> 0 of 57 | 6 of 57 -> 6 of 57 | 11 -> 12 | 0 -> 0 | 2 -> 3 |
| home_black | 13 -> 11 | 12 of 25 -> 14 of 25 | 5 of 25 -> 5 of 25 | 0 -> 0 | 7 -> 6 | 5 -> 4 |
| home_glass | 75 -> 75 | 0 of 75 -> 0 of 75 | 4 of 75 -> 3 of 75 | 7 -> 9 | 0 -> 0 | 1 -> 1 |
| home_ottoman | 42 -> 42 | 2 of 44 -> 2 of 44 | 12 of 45 -> 8 of 45 | 0 -> 0 | 2 -> 1 | 8 -> 4 |
| home_white | 28 -> 28 | 0 of 28 -> 0 of 28 | 1 of 28 -> 1 of 28 | 0 -> 0 | 0 -> 0 | 0 -> 0 |
| home_wooddesk | 96 -> 97 | 7 of 103 -> 5 of 102 | 21 of 110 -> 19 of 108 | 1 -> 1 | 5 -> 2 | 9 -> 9 |
| uc_palewood | 13 -> 13 | 0 of 13 -> 1 of 14 | 0 of 13 -> 1 of 14 | 3 -> 1 | 0 -> 0 | 0 -> 1 |
| all | 401 -> 400 | 22 of 423 -> 23 of 423 | 52 of 433 -> 45 of 432 | 22 -> 23 | 14 -> 9 | 26 -> 23 |

The six noise copies, found against Current's own copy: base mean 187.82, this version 187.89. The black table over
the six copies: 108 placements for the base, 108 for this version (lower on two copies, higher on two).

## Full check 3, the flicker run by place (camera-matched noise; With-correction -> With-correction+gentler-still-camera)

| place | steady | flickering (of ever found) | edge moves (of compared) | stray boxes that come and go | shown on/off | shown jumps |
|---|---|---|---|---|---|---|
| abp_gray | 14 -> 14 | 2 of 16 -> 2 of 16 | 1 of 16 -> 3 of 16 | 4 -> 5 | 0 -> 0 | 1 -> 1 |
| abp_white | 27 -> 27 | 1 of 28 -> 1 of 28 | 1 of 29 -> 1 of 29 | 1 -> 1 | 0 -> 0 | 1 -> 1 |
| campus_study | 35 -> 35 | 0 of 35 -> 0 of 35 | 1 of 35 -> 1 of 35 | 1 -> 1 | 0 -> 0 | 0 -> 0 |
| home_bathtile | 57 -> 56 | 2 of 59 -> 3 of 59 | 8 of 59 -> 9 of 58 | 18 -> 10 | 0 -> 0 | 4 -> 3 |
| home_black | 11 -> 11 | 14 of 25 -> 14 of 25 | 12 of 24 -> 10 of 24 | 0 -> 0 | 0 -> 4 | 4 -> 5 |
| home_glass | 73 -> 73 | 2 of 75 -> 2 of 75 | 5 of 75 -> 6 of 75 | 13 -> 15 | 0 -> 0 | 1 -> 2 |
| home_ottoman | 36 -> 36 | 17 of 53 -> 13 of 49 | 27 of 53 -> 19 of 47 | 1 -> 1 | 6 -> 4 | 9 -> 7 |
| home_white | 27 -> 28 | 1 of 28 -> 0 of 28 | 2 of 29 -> 2 of 29 | 0 -> 0 | 0 -> 0 | 1 -> 1 |
| home_wooddesk | 89 -> 90 | 23 of 112 -> 24 of 114 | 55 of 117 -> 52 of 116 | 7 -> 2 | 7 -> 5 | 27 -> 21 |
| uc_palewood | 13 -> 13 | 0 of 13 -> 0 of 13 | 1 of 14 -> 1 of 14 | 0 -> 0 | 1 -> 1 | 0 -> 1 |
| all | 382 -> 383 | 62 of 444 -> 59 of 442 | 113 of 451 -> 104 of 443 | 45 -> 35 | 14 -> 14 | 48 -> 42 |

The six noise copies, found against Current's own copy: base mean 193.19, this version 190.60, lower on every copy. The
black table: 132 placements over the six copies for the base, 116 for this version. Boxes off a barrel: 9.53 and 8.58.

**Why copies 2 and 3 fail.** Boxes on cluttered empty frames more than 3.6 over Current's. All on one frame,
`window_glass_occlx_16` (stage 12's blue boxes; the frame that fails the base on copy 4). Boxes on that frame per copy
(`experiments/2026-12-13_c2/seed_empty.py`, `looks.py`):

| | copy 1 | 2 | 3 | 4 | 5 | 6 | sum |
|---|---|---|---|---|---|---|---|
| With-correction (base) | 3 | 2 | 3 | 5 | 2 | 2 | 17 |
| the touching memory alone | 3 | 3 | 2 | 5 | 2 | 2 | 17 |
| the vote alone | 3 | 2 | 2 | 3 | 2 | 2 | 14 |
| With-correction+gentler-still-camera | 0 | 3 | 5 | 5 | 2 | 0 | 15 |
