# M1a step 1: is a barrel's color far from the table's own colors, and is everything else near? (measured; nothing judged)

Made by `experiments/2026-12-20_m1a_table_far/tables.py` from `measure.json.gz`. Train frames only, brightness 1 out: 231 frames, 41 of them in the five warm-lamp sets (lampwarm6_wood, lampwarm3_wood, lampwarm6_ottoman, lampwarm6_glass, lampwarm6_bathtile).

**How to read.** A wider window ADDS the pixels inside it that the fixed colors do not paint. Each added pixel is one of: **right** (inside a part of a labelled barrel and of that part's own color: wanted), **wrong** (inside a part, the other color), **rim** (inside a label box grown by a quarter, in no part: the barrel's edge and shadow), or off every barrel: **band** (the bottom 96 rows, where the table is read), **mid** (below the horizon, above the band: farther table and whatever stands on it), **far** (rows 50 to 75, above the horizon: walls, cabinets). **missed** = the right pixels on barrels the family's base version (No-correction / With-correction, stored clean boxes) does not find; it counts a barrel's body-colored pixels and its stripe's together.

The distance of a pixel to the table's colors (`src/barrels/tablefar.py`): `hs` = to the nearest cell of the table's hue-saturation map, in hue steps (4 saturation steps = 1 hue step); `ab` = the same in (log R/G, log B/G); `med_ab` = to the table's median color; `med_abz` = that over the table's own spread. On a frame where the reader gives no answer every pixel counts as near.

Windows: `w60` = orange hue to 20, blue hue from 95, blue S from 60; `w35` = the same with the blue floor at 35; `xl` = orange hue to 24 and S from 120, blue hue 80 to 125 and S from 25.

## 0. The table reader and the cloud, by place

| place | frames | reader answers (C / N) | table hue / S / V, median (C) | table cells in the hs map, median (C / N) | share of the read pixels bright enough (C) |
|---|---|---|---|---|---|
| abp_gray | 8 | 7 / 7 | 175 / 78 / 107 | 176 / 239 | 100 % |
| abp_white | 17 | 17 / 17 | 30 / 54 / 143 | 107 / 122 | 100 % |
| campus_study | 21 | 20 / 20 | 72 / 26 / 170 | 41 / 52 | 100 % |
| home_bathtile | 28 | 28 / 28 | 22 / 147 / 193 | 39 / 90 | 100 % |
| home_black | 10 | 10 / 10 | 0 / 0 / 20 | 1 / 2 | 3 % |
| home_glass | 36 | 36 / 36 | 102 / 36 / 169 | 48 / 59 | 100 % |
| home_ottoman | 28 | 28 / 28 | 0 / 0 / 24 | 2 / 16 | 5 % |
| home_white | 16 | 16 / 16 | 40 / 48 / 126 | 94 / 104 | 100 % |
| home_wooddesk | 60 | 59 / 55 | 20 / 161 / 151 | 56 / 104 | 100 % |
| uc_palewood | 7 | 6 / 7 | 10 / 119 / 136 | 126 / 199 | 100 % |

## 1C. What the wider windows add, pixels per frame: the original picture (No-correction's color step)

### the five warm-lamp sets (41 frames)

| window | class | right | of it on missed barrels | wrong | rim | band | mid | far |
|---|---|---|---|---|---|---|---|---|
| w60 | orange | 901 | 144 | 959 | 14,086 | 27,356 | 78,065 | 3,609 |
| w60 | blue | 475 | 301 | 7.0 | 328 | 1.0 | 96.6 | 11.4 |
| w35 | orange | 901 | 147 | 959 | 14,086 | 27,356 | 78,065 | 3,609 |
| w35 | blue | 724 | 430 | 40.5 | 600 | 2.9 | 175 | 76.5 |
| xl | orange | 1,133 | 161 | 990 | 16,164 | 34,619 | 95,929 | 6,962 |
| xl | blue | 1,640 | 1,238 | 70.0 | 1,280 | 4.8 | 533 | 151 |

### all in scope (231 frames)

| window | class | right | of it on missed barrels | wrong | rim | band | mid | far |
|---|---|---|---|---|---|---|---|---|
| w60 | orange | 830 | 85.3 | 450 | 5,572 | 8,538 | 29,985 | 1,477 |
| w60 | blue | 837 | 501 | 31.0 | 1,030 | 2,301 | 4,132 | 1,159 |
| w35 | orange | 830 | 87.2 | 450 | 5,572 | 8,538 | 29,985 | 1,477 |
| w35 | blue | 945 | 526 | 47.6 | 1,882 | 4,217 | 12,463 | 1,699 |
| xl | orange | 951 | 102 | 541 | 8,129 | 17,399 | 48,121 | 2,834 |
| xl | blue | 1,181 | 686 | 58.4 | 2,619 | 6,395 | 17,248 | 2,210 |

## 1N. What the wider windows add, pixels per frame: the corrected picture (With-correction's color step)

### the five warm-lamp sets (41 frames)

| window | class | right | of it on missed barrels | wrong | rim | band | mid | far |
|---|---|---|---|---|---|---|---|---|
| w60 | orange | 732 | 156 | 872 | 7,312 | 6,772 | 33,688 | 1,188 |
| w60 | blue | 1,182 | 38.6 | 119 | 1,886 | 961 | 4,704 | 1,141 |
| w35 | orange | 732 | 157 | 872 | 7,312 | 6,772 | 33,688 | 1,188 |
| w35 | blue | 1,278 | 47.8 | 137 | 2,744 | 2,522 | 9,904 | 1,549 |
| xl | orange | 1,159 | 186 | 954 | 13,062 | 25,975 | 67,828 | 2,534 |
| xl | blue | 1,336 | 51.7 | 146 | 3,309 | 3,130 | 12,425 | 1,952 |

### all in scope (231 frames)

| window | class | right | of it on missed barrels | wrong | rim | band | mid | far |
|---|---|---|---|---|---|---|---|---|
| w60 | orange | 839 | 90.2 | 370 | 2,729 | 1,495 | 9,494 | 599 |
| w60 | blue | 508 | 31.2 | 50.6 | 1,079 | 544 | 4,543 | 1,792 |
| w35 | orange | 839 | 95.0 | 370 | 2,729 | 1,495 | 9,494 | 599 |
| w35 | blue | 546 | 37.9 | 66.2 | 2,573 | 3,249 | 10,682 | 2,935 |
| xl | orange | 1,051 | 111 | 520 | 5,593 | 8,002 | 24,839 | 1,402 |
| xl | blue | 592 | 45.3 | 130 | 4,346 | 7,091 | 19,309 | 4,068 |

## 2. Which distance tells wanted pixels from the rest

The chance that a **right** pixel is farther from the table than a pixel of the other kind (0.5 = no better than a coin; 1 = always farther). Window `w35`, all in scope, pooled over frames.

| family | class | distance | against band | against mid | against far | against mid + far |
|---|---|---|---|---|---|---|
| C | orange | hs | 0.88 | 0.83 | 0.58 | 0.82 |
| C | orange | ab | 0.92 | 0.87 | 0.65 | 0.86 |
| C | orange | med_ab | 0.98 | 0.94 | 0.87 | 0.94 |
| C | orange | med_abz | 0.97 | 0.95 | 0.79 | 0.94 |
| C | blue | hs | 0.75 | 0.57 | 0.48 | 0.56 |
| C | blue | ab | 0.75 | 0.59 | 0.48 | 0.58 |
| C | blue | med_ab | 0.92 | 0.79 | 0.61 | 0.77 |
| C | blue | med_abz | 0.63 | 0.52 | 0.49 | 0.51 |
| N | orange | hs | 0.81 | 0.72 | 0.43 | 0.70 |
| N | orange | ab | 0.84 | 0.74 | 0.49 | 0.72 |
| N | orange | med_ab | 0.98 | 0.94 | 0.82 | 0.93 |
| N | orange | med_abz | 0.93 | 0.88 | 0.74 | 0.87 |
| N | blue | hs | 0.89 | 0.67 | 0.56 | 0.65 |
| N | blue | ab | 0.89 | 0.75 | 0.68 | 0.73 |
| N | blue | med_ab | 0.93 | 0.76 | 0.66 | 0.74 |
| N | blue | med_abz | 0.86 | 0.76 | 0.73 | 0.75 |

## 3 (hs). Share of the added pixels at distance at least T (`hs`), window `w35`

### family C, warm-lamp sets

| class | kind | pixels per frame | T = 2 | T = 4 | T = 6 | T = 8 | T = 12 |
|---|---|---|---|---|---|---|---|
| orange | right | 901 | 61 % | 36 % | 31 % | 31 % | 31 % |
| orange | missed | 147 | 63 % | 15 % | 3 % | 3 % | 3 % |
| orange | wrong | 959 | 4 % | 2 % | 1 % | 1 % | 1 % |
| orange | rim | 14,086 | 14 % | 5 % | 3 % | 2 % | 2 % |
| orange | band | 27,356 | 0 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 78,065 | 11 % | 4 % | 2 % | 1 % | 1 % |
| orange | far | 3,609 | 75 % | 54 % | 24 % | 22 % | 19 % |
| blue | right | 724 | 48 % | 46 % | 45 % | 45 % | 45 % |
| blue | missed | 430 | 12 % | 9 % | 8 % | 7 % | 7 % |
| blue | wrong | 40.5 | 22 % | 18 % | 18 % | 17 % | 17 % |
| blue | rim | 600 | 59 % | 58 % | 58 % | 58 % | 57 % |
| blue | band | 2.9 | 100 % | 100 % | 95 % | 95 % | 47 % |
| blue | mid | 175 | 99 % | 99 % | 97 % | 97 % | 92 % |
| blue | far | 76.5 | 98 % | 98 % | 97 % | 93 % | 79 % |

### family C, all in scope

| class | kind | pixels per frame | T = 2 | T = 4 | T = 6 | T = 8 | T = 12 |
|---|---|---|---|---|---|---|---|
| orange | right | 830 | 77 % | 61 % | 52 % | 47 % | 40 % |
| orange | missed | 87.2 | 85 % | 65 % | 58 % | 54 % | 47 % |
| orange | wrong | 450 | 15 % | 5 % | 4 % | 3 % | 3 % |
| orange | rim | 5,572 | 26 % | 13 % | 9 % | 8 % | 7 % |
| orange | band | 8,538 | 0 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 29,985 | 17 % | 8 % | 5 % | 4 % | 3 % |
| orange | far | 1,477 | 82 % | 64 % | 36 % | 28 % | 24 % |
| blue | right | 945 | 50 % | 49 % | 49 % | 49 % | 49 % |
| blue | missed | 526 | 10 % | 9 % | 9 % | 9 % | 9 % |
| blue | wrong | 47.6 | 68 % | 65 % | 63 % | 63 % | 61 % |
| blue | rim | 1,882 | 73 % | 59 % | 46 % | 43 % | 38 % |
| blue | band | 4,217 | 0 % | 0 % | 0 % | 0 % | 0 % |
| blue | mid | 12,463 | 63 % | 35 % | 26 % | 24 % | 20 % |
| blue | far | 1,699 | 91 % | 84 % | 79 % | 72 % | 63 % |

### family N, warm-lamp sets

| class | kind | pixels per frame | T = 2 | T = 4 | T = 6 | T = 8 | T = 12 |
|---|---|---|---|---|---|---|---|
| orange | right | 732 | 71 % | 61 % | 42 % | 37 % | 35 % |
| orange | missed | 157 | 88 % | 69 % | 32 % | 22 % | 22 % |
| orange | wrong | 872 | 5 % | 2 % | 1 % | 1 % | 1 % |
| orange | rim | 7,312 | 27 % | 13 % | 7 % | 5 % | 4 % |
| orange | band | 6,772 | 0 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 33,688 | 20 % | 10 % | 5 % | 2 % | 1 % |
| orange | far | 1,188 | 91 % | 85 % | 68 % | 26 % | 14 % |
| blue | right | 1,278 | 57 % | 53 % | 51 % | 49 % | 47 % |
| blue | missed | 47.8 | 83 % | 71 % | 57 % | 51 % | 34 % |
| blue | wrong | 137 | 53 % | 51 % | 51 % | 50 % | 50 % |
| blue | rim | 2,744 | 42 % | 39 % | 37 % | 37 % | 35 % |
| blue | band | 2,522 | 2 % | 1 % | 0 % | 0 % | 0 % |
| blue | mid | 9,904 | 32 % | 31 % | 30 % | 29 % | 28 % |
| blue | far | 1,549 | 85 % | 85 % | 83 % | 82 % | 80 % |

### family N, all in scope

| class | kind | pixels per frame | T = 2 | T = 4 | T = 6 | T = 8 | T = 12 |
|---|---|---|---|---|---|---|---|
| orange | right | 839 | 63 % | 58 % | 50 % | 46 % | 39 % |
| orange | missed | 95.0 | 90 % | 82 % | 67 % | 62 % | 53 % |
| orange | wrong | 370 | 6 % | 4 % | 4 % | 3 % | 3 % |
| orange | rim | 2,729 | 39 % | 26 % | 20 % | 17 % | 13 % |
| orange | band | 1,495 | 1 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 9,494 | 29 % | 19 % | 14 % | 12 % | 9 % |
| orange | far | 599 | 96 % | 91 % | 80 % | 61 % | 39 % |
| blue | right | 546 | 79 % | 77 % | 76 % | 75 % | 72 % |
| blue | missed | 37.9 | 85 % | 82 % | 79 % | 77 % | 70 % |
| blue | wrong | 66.2 | 52 % | 50 % | 49 % | 47 % | 44 % |
| blue | rim | 2,573 | 60 % | 54 % | 46 % | 42 % | 35 % |
| blue | band | 3,249 | 1 % | 0 % | 0 % | 0 % | 0 % |
| blue | mid | 10,682 | 63 % | 56 % | 52 % | 49 % | 44 % |
| blue | far | 2,935 | 91 % | 87 % | 83 % | 79 % | 72 % |

## 3 (ab). Share of the added pixels at distance at least T (`ab`), window `w35`

### family C, warm-lamp sets

| class | kind | pixels per frame | T = 0.04 | T = 0.08 | T = 0.12 | T = 0.2 | T = 0.3 |
|---|---|---|---|---|---|---|---|
| orange | right | 901 | 68 % | 60 % | 45 % | 33 % | 31 % |
| orange | missed | 147 | 71 % | 64 % | 41 % | 6 % | 3 % |
| orange | wrong | 959 | 10 % | 3 % | 2 % | 1 % | 1 % |
| orange | rim | 14,086 | 19 % | 12 % | 7 % | 3 % | 2 % |
| orange | band | 27,356 | 0 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 78,065 | 14 % | 9 % | 5 % | 2 % | 1 % |
| orange | far | 3,609 | 78 % | 71 % | 58 % | 29 % | 17 % |
| blue | right | 724 | 44 % | 38 % | 34 % | 26 % | 23 % |
| blue | missed | 430 | 9 % | 7 % | 6 % | 4 % | 3 % |
| blue | wrong | 40.5 | 18 % | 16 % | 16 % | 13 % | 13 % |
| blue | rim | 600 | 56 % | 51 % | 48 % | 38 % | 33 % |
| blue | band | 2.9 | 51 % | 30 % | 20 % | 1 % | 1 % |
| blue | mid | 175 | 98 % | 94 % | 86 % | 57 % | 45 % |
| blue | far | 76.5 | 98 % | 87 % | 75 % | 19 % | 11 % |

### family C, all in scope

| class | kind | pixels per frame | T = 0.04 | T = 0.08 | T = 0.12 | T = 0.2 | T = 0.3 |
|---|---|---|---|---|---|---|---|
| orange | right | 830 | 79 % | 74 % | 67 % | 59 % | 51 % |
| orange | missed | 87.2 | 88 % | 85 % | 75 % | 60 % | 52 % |
| orange | wrong | 450 | 19 % | 8 % | 5 % | 5 % | 4 % |
| orange | rim | 5,572 | 30 % | 21 % | 14 % | 10 % | 8 % |
| orange | band | 8,538 | 1 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 29,985 | 18 % | 12 % | 8 % | 4 % | 3 % |
| orange | far | 1,477 | 83 % | 75 % | 59 % | 32 % | 19 % |
| blue | right | 945 | 49 % | 48 % | 47 % | 45 % | 42 % |
| blue | missed | 526 | 10 % | 9 % | 9 % | 8 % | 7 % |
| blue | wrong | 47.6 | 65 % | 63 % | 56 % | 46 % | 40 % |
| blue | rim | 1,882 | 52 % | 45 % | 38 % | 29 % | 20 % |
| blue | band | 4,217 | 0 % | 0 % | 0 % | 0 % | 0 % |
| blue | mid | 12,463 | 33 % | 24 % | 20 % | 15 % | 4 % |
| blue | far | 1,699 | 82 % | 69 % | 62 % | 48 % | 4 % |

### family N, warm-lamp sets

| class | kind | pixels per frame | T = 0.04 | T = 0.08 | T = 0.12 | T = 0.2 | T = 0.3 |
|---|---|---|---|---|---|---|---|
| orange | right | 732 | 72 % | 68 % | 60 % | 44 % | 36 % |
| orange | missed | 157 | 88 % | 83 % | 66 % | 34 % | 22 % |
| orange | wrong | 872 | 5 % | 2 % | 1 % | 1 % | 1 % |
| orange | rim | 7,312 | 27 % | 18 % | 11 % | 6 % | 4 % |
| orange | band | 6,772 | 0 % | 0 % | 0 % | 0 % | 0 % |
| orange | mid | 33,688 | 19 % | 13 % | 7 % | 2 % | 1 % |
| orange | far | 1,188 | 90 % | 87 % | 73 % | 29 % | 14 % |
| blue | right | 1,278 | 55 % | 51 % | 49 % | 46 % | 39 % |
| blue | missed | 47.8 | 73 % | 59 % | 50 % | 34 % | 29 % |
| blue | wrong | 137 | 52 % | 51 % | 50 % | 50 % | 44 % |
| blue | rim | 2,744 | 40 % | 38 % | 35 % | 32 % | 26 % |
| blue | band | 2,522 | 1 % | 0 % | 0 % | 0 % | 0 % |
| blue | mid | 9,904 | 31 % | 30 % | 28 % | 27 % | 25 % |
| blue | far | 1,549 | 84 % | 81 % | 78 % | 73 % | 63 % |

### family N, all in scope

| class | kind | pixels per frame | T = 0.04 | T = 0.08 | T = 0.12 | T = 0.2 | T = 0.3 |
|---|---|---|---|---|---|---|---|
| orange | right | 839 | 65 % | 62 % | 58 % | 50 % | 42 % |
| orange | missed | 95.0 | 90 % | 87 % | 80 % | 67 % | 57 % |
| orange | wrong | 370 | 7 % | 5 % | 4 % | 3 % | 3 % |
| orange | rim | 2,729 | 40 % | 31 % | 23 % | 18 % | 14 % |
| orange | band | 1,495 | 1 % | 1 % | 0 % | 0 % | 0 % |
| orange | mid | 9,494 | 28 % | 22 % | 16 % | 11 % | 7 % |
| orange | far | 599 | 95 % | 93 % | 83 % | 47 % | 29 % |
| blue | right | 546 | 78 % | 76 % | 74 % | 70 % | 61 % |
| blue | missed | 37.9 | 83 % | 79 % | 76 % | 65 % | 55 % |
| blue | wrong | 66.2 | 50 % | 47 % | 44 % | 40 % | 32 % |
| blue | rim | 2,573 | 54 % | 43 % | 37 % | 27 % | 17 % |
| blue | band | 3,249 | 0 % | 0 % | 0 % | 0 % | 0 % |
| blue | mid | 10,682 | 55 % | 49 % | 43 % | 32 % | 14 % |
| blue | far | 2,935 | 85 % | 77 % | 72 % | 53 % | 17 % |

## 4 (hs >= 4, `w60`). By place: what the rule keeps of the wanted pixels and what survives of everything else

Pixels per frame before the rule, and the share that is far from the table (kept). `everything else` = mid + far.

### family C

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 328, 1 % | 158, 4 % | 23,698, 1 % | 50,071, 0 % | 129,073, 3 % | 3,584 |
| lampwarm6_wood | 10 | blue | 1,093, 3 % | 1,075, 1 % | 570, 1 % | 0.0, - | 20.3, 79 % | 16.0 |
| lampwarm3_wood | 10 | orange | 861, 13 % | 413, 15 % | 20,971, 1 % | 43,222, 0 % | 111,158, 0 % | 45.0 |
| lampwarm3_wood | 10 | blue | 448, 86 % | 69.8, 8 % | 343, 92 % | 0.0, - | 22.7, 96 % | 21.7 |
| lampwarm6_ottoman | 7 | orange | 3,455, 48 % | 0.0, - | 3,614, 49 % | 14.3, 93 % | 10,072, 96 % | 9,686 |
| lampwarm6_ottoman | 7 | blue | 561, 100 % | 130, 100 % | 373, 100 % | 5.7, 100 % | 28.7, 100 % | 28.7 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 127, 100 % | 0.0, - | 882, 100 % | 882 |
| lampwarm6_glass | 7 | blue | 12.4, 100 % | 0.0, - | 224, 100 % | 0.0, - | 537, 100 % | 537 |
| lampwarm6_bathtile | 7 | orange | 124, 44 % | 26.1, 30 % | 14,947, 10 % | 26,936, 0 % | 124,235, 12 % | 14,823 |
| lampwarm6_bathtile | 7 | blue | 6.0, 100 % | 0.0, - | 17.3, 100 % | 0.0, - | 5.0, 100 % | 5.0 |
| **warm sets** | 41 | orange | 901, 36 % | 144, 13 % | 14,086, 5 % | 27,356, 0 % | 81,674, 6 % | 5,220 |
| **warm sets** | 41 | blue | 475, 42 % | 301, 9 % | 328, 56 % | 1.0, 100 % | 108, 99 % | 107 |
| abp_gray | 8 | orange | 15.2, 100 % | 0.0, - | 34.5, 100 % | 0.4, 100 % | 8.5, 96 % | 8.1 |
| abp_gray | 8 | blue | 60.8, 86 % | 4.9, 100 % | 224, 84 % | 5.5, 100 % | 812, 91 % | 742 |
| abp_white | 17 | orange | 3.0, 100 % | 2.9, 100 % | 58.9, 100 % | 33.9, 15 % | 11,045, 94 % | 10,398 |
| abp_white | 17 | blue | 14.9, 100 % | 0.0, - | 357, 100 % | 5.0, 100 % | 2,083, 100 % | 2,083 |
| campus_study | 21 | orange | 30.2, 100 % | 0.0, - | 33.0, 100 % | 0.0, - | 154, 99 % | 152 |
| campus_study | 21 | blue | 68.1, 89 % | 0.0, - | 685, 94 % | 0.0, - | 2,154, 93 % | 2,008 |
| home_bathtile | 28 | orange | 537, 94 % | 17.6, 53 % | 8,971, 23 % | 8,039, 0 % | 67,560, 21 % | 13,862 |
| home_bathtile | 28 | blue | 451, 100 % | 0.0, - | 338, 100 % | 0.0, - | 92.9, 100 % | 92.9 |
| home_black | 10 | orange | 3,271, 73 % | 199, 100 % | 3,048, 63 % | 0.0, - | 137, 100 % | 137 |
| home_black | 10 | blue | 1,540, 100 % | 636, 100 % | 1,756, 100 % | 0.0, - | 278, 100 % | 278 |
| home_glass | 36 | orange | 2.9, 100 % | 0.0, - | 63.9, 100 % | 0.0, - | 421, 100 % | 421 |
| home_glass | 36 | blue | 10.4, 91 % | 0.0, - | 1,220, 70 % | 14,761, 0 % | 14,250, 24 % | 3,452 |
| home_ottoman | 28 | orange | 3,714, 56 % | 216, 100 % | 3,423, 55 % | 3.6, 93 % | 2,999, 97 % | 2,902 |
| home_ottoman | 28 | blue | 462, 100 % | 90.9, 100 % | 579, 82 % | 1.5, 100 % | 396, 100 % | 396 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 13.2, 100 % | 0.0, - | 90.8, 100 % | 90.8 |
| home_white | 16 | blue | 56.9, 100 % | 0.0, - | 1,368, 100 % | 0.0, - | 36,372, 100 % | 36,372 |
| home_wooddesk | 60 | orange | 650, 51 % | 186, 38 % | 15,072, 4 % | 28,766, 0 % | 84,512, 2 % | 1,527 |
| home_wooddesk | 60 | blue | 2,469, 29 % | 1,777, 1 % | 1,739, 38 % | 0.0, - | 176, 99 % | 175 |
| uc_palewood | 7 | orange | 14.6, 65 % | 0.4, 0 % | 118, 15 % | 2,926, 1 % | 1,759, 1 % | 9.4 |
| uc_palewood | 7 | blue | 124, 98 % | 8.0, 100 % | 324, 95 % | 0.0, - | 1,875, 100 % | 1,871 |
| **all** | 231 | orange | 830, 61 % | 85.3, 64 % | 5,572, 13 % | 8,538, 0 % | 31,462, 10 % | 3,286 |
| **all** | 231 | blue | 837, 45 % | 501, 9 % | 1,030, 65 % | 2,301, 0 % | 5,291, 68 % | 3,592 |

### family N

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 262, 29 % | 160, 44 % | 16,178, 2 % | 21,820, 0 % | 78,971, 2 % | 1,217 |
| lampwarm6_wood | 10 | blue | 606, 87 % | 8.1, 100 % | 1,452, 75 % | 0.0, - | 4,315, 88 % | 3,801 |
| lampwarm3_wood | 10 | orange | 887, 71 % | 472, 76 % | 9,204, 8 % | 5,910, 0 % | 35,336, 1 % | 267 |
| lampwarm3_wood | 10 | blue | 3,240, 41 % | 9.7, 100 % | 2,986, 54 % | 0.0, - | 8,570, 93 % | 7,986 |
| lampwarm6_ottoman | 7 | orange | 2,524, 60 % | 0.0, - | 2,725, 55 % | 1.1, 100 % | 2,366, 100 % | 2,366 |
| lampwarm6_ottoman | 7 | blue | 1,029, 54 % | 201, 83 % | 3,982, 13 % | 5,630, 2 % | 12,704, 5 % | 607 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 147, 100 % | 0.0, - | 662, 100 % | 662 |
| lampwarm6_glass | 7 | blue | 13.6, 100 % | 0.0, - | 275, 100 % | 0.0, - | 1,014, 100 % | 1,014 |
| lampwarm6_bathtile | 7 | orange | 120, 97 % | 12.9, 84 % | 3,693, 63 % | 46.9, 2 % | 37,950, 53 % | 20,127 |
| lampwarm6_bathtile | 7 | blue | 387, 100 % | 0.0, - | 450, 100 % | 0.0, - | 2,115, 100 % | 2,115 |
| **warm sets** | 41 | orange | 732, 61 % | 156, 68 % | 7,312, 13 % | 6,772, 0 % | 34,876, 12 % | 4,315 |
| **warm sets** | 41 | blue | 1,182, 52 % | 38.6, 85 % | 1,886, 46 % | 961, 2 % | 5,846, 60 % | 3,513 |
| abp_gray | 8 | orange | 119, 100 % | 0.0, - | 191, 100 % | 0.1, 100 % | 35.6, 98 % | 34.9 |
| abp_gray | 8 | blue | 152, 86 % | 9.1, 100 % | 949, 90 % | 20.6, 92 % | 2,279, 89 % | 2,017 |
| abp_white | 17 | orange | 2.9, 100 % | 2.6, 100 % | 37.4, 100 % | 9.9, 57 % | 8,467, 98 % | 8,290 |
| abp_white | 17 | blue | 11.9, 100 % | 0.0, - | 443, 100 % | 37.6, 22 % | 2,233, 98 % | 2,188 |
| campus_study | 21 | orange | 14.0, 100 % | 0.0, - | 25.4, 100 % | 0.0, - | 170, 99 % | 168 |
| campus_study | 21 | blue | 60.7, 88 % | 0.0, - | 579, 93 % | 0.0, - | 1,247, 89 % | 1,109 |
| home_bathtile | 28 | orange | 650, 100 % | 5.3, 91 % | 2,290, 85 % | 11.8, 2 % | 14,812, 70 % | 10,357 |
| home_bathtile | 28 | blue | 291, 100 % | 27.2, 100 % | 473, 100 % | 0.1, 100 % | 1,238, 100 % | 1,238 |
| home_black | 10 | orange | 4,010, 35 % | 66.8, 48 % | 3,174, 35 % | 0.0, - | 103, 100 % | 103 |
| home_black | 10 | blue | 1,451, 100 % | 261, 100 % | 1,755, 99 % | 0.0, - | 391, 97 % | 378 |
| home_glass | 36 | orange | 2.6, 100 % | 0.0, - | 75.8, 100 % | 0.0, - | 481, 100 % | 481 |
| home_glass | 36 | blue | 11.8, 99 % | 0.0, - | 636, 93 % | 2,365, 0 % | 4,658, 65 % | 3,040 |
| home_ottoman | 28 | orange | 3,367, 49 % | 334, 100 % | 3,105, 45 % | 0.3, 100 % | 710, 100 % | 710 |
| home_ottoman | 28 | blue | 450, 73 % | 117, 93 % | 1,608, 35 % | 1,421, 2 % | 3,764, 19 % | 704 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 8.5, 100 % | 0.0, - | 96.2, 100 % | 96.2 |
| home_white | 16 | blue | 55.2, 100 % | 0.0, - | 1,321, 100 % | 0.0, - | 40,436, 100 % | 40,436 |
| home_wooddesk | 60 | orange | 608, 82 % | 177, 75 % | 7,300, 12 % | 5,503, 0 % | 28,710, 4 % | 1,257 |
| home_wooddesk | 60 | blue | 1,297, 73 % | 7.2, 100 % | 1,651, 78 % | 0.0, 100 % | 6,309, 95 % | 5,978 |
| uc_palewood | 7 | orange | 461, 91 % | 0.7, 60 % | 564, 59 % | 2,108, 3 % | 936, 4 % | 40.0 |
| uc_palewood | 7 | blue | 50.6, 100 % | 6.9, 100 % | 424, 100 % | 1.3, 100 % | 6,248, 100 % | 6,248 |
| **all** | 231 | orange | 839, 58 % | 90.2, 86 % | 2,729, 26 % | 1,495, 0 % | 10,093, 24 % | 2,382 |
| **all** | 231 | blue | 508, 79 % | 31.2, 97 % | 1,079, 78 % | 544, 1 % | 6,335, 88 % | 5,600 |

## 4 (hs >= 4, `w35`). By place: what the rule keeps of the wanted pixels and what survives of everything else

Pixels per frame before the rule, and the share that is far from the table (kept). `everything else` = mid + far.

### family C

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 328, 1 % | 164, 7 % | 23,698, 1 % | 50,071, 0 % | 129,073, 3 % | 3,584 |
| lampwarm6_wood | 10 | blue | 1,220, 7 % | 1,152, 1 % | 860, 4 % | 0.0, - | 44.0, 74 % | 32.6 |
| lampwarm3_wood | 10 | orange | 861, 13 % | 423, 17 % | 20,971, 1 % | 43,222, 0 % | 111,158, 0 % | 45.0 |
| lampwarm3_wood | 10 | blue | 1,059, 55 % | 484, 2 % | 778, 81 % | 0.0, - | 77.0, 94 % | 72.7 |
| lampwarm6_ottoman | 7 | orange | 3,455, 48 % | 0.0, - | 3,614, 49 % | 14.3, 93 % | 10,072, 96 % | 9,686 |
| lampwarm6_ottoman | 7 | blue | 931, 100 % | 179, 100 % | 756, 91 % | 16.9, 100 % | 51.4, 100 % | 51.4 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 127, 100 % | 0.0, - | 882, 100 % | 882 |
| lampwarm6_glass | 7 | blue | 16.9, 100 % | 0.0, - | 383, 100 % | 0.0, - | 1,242, 100 % | 1,242 |
| lampwarm6_bathtile | 7 | orange | 124, 44 % | 26.1, 30 % | 14,947, 10 % | 26,936, 0 % | 124,235, 12 % | 14,823 |
| lampwarm6_bathtile | 7 | blue | 36.9, 100 % | 0.0, - | 34.1, 100 % | 0.0, - | 8.1, 100 % | 8.1 |
| **warm sets** | 41 | orange | 901, 36 % | 147, 15 % | 14,086, 5 % | 27,356, 0 % | 81,674, 6 % | 5,220 |
| **warm sets** | 41 | blue | 724, 46 % | 430, 9 % | 600, 58 % | 2.9, 100 % | 252, 98 % | 248 |
| abp_gray | 8 | orange | 15.2, 100 % | 0.0, - | 34.5, 100 % | 0.4, 100 % | 8.5, 96 % | 8.1 |
| abp_gray | 8 | blue | 66.2, 87 % | 5.5, 100 % | 287, 87 % | 47.8, 77 % | 2,094, 85 % | 1,772 |
| abp_white | 17 | orange | 3.0, 100 % | 2.9, 100 % | 58.9, 100 % | 33.9, 15 % | 11,045, 94 % | 10,398 |
| abp_white | 17 | blue | 18.2, 100 % | 0.0, - | 674, 100 % | 36.3, 39 % | 3,770, 99 % | 3,745 |
| campus_study | 21 | orange | 30.2, 100 % | 0.0, - | 33.0, 100 % | 0.0, - | 154, 99 % | 152 |
| campus_study | 21 | blue | 83.0, 84 % | 0.0, - | 1,089, 92 % | 96.6, 0 % | 6,356, 93 % | 5,885 |
| home_bathtile | 28 | orange | 537, 94 % | 17.6, 53 % | 8,971, 23 % | 8,039, 0 % | 67,560, 21 % | 13,862 |
| home_bathtile | 28 | blue | 579, 100 % | 0.0, - | 414, 100 % | 0.0, - | 112, 100 % | 112 |
| home_black | 10 | orange | 3,271, 73 % | 202, 100 % | 3,048, 63 % | 0.0, - | 137, 100 % | 137 |
| home_black | 10 | blue | 1,575, 100 % | 643, 100 % | 2,128, 99 % | 0.0, - | 609, 99 % | 603 |
| home_glass | 36 | orange | 2.9, 100 % | 0.0, - | 63.9, 100 % | 0.0, - | 421, 100 % | 421 |
| home_glass | 36 | blue | 12.7, 85 % | 0.0, - | 5,275, 47 % | 26,972, 0 % | 63,601, 16 % | 10,193 |
| home_ottoman | 28 | orange | 3,714, 56 % | 216, 100 % | 3,423, 55 % | 3.6, 93 % | 2,999, 97 % | 2,902 |
| home_ottoman | 28 | blue | 572, 100 % | 107, 100 % | 812, 83 % | 4.5, 100 % | 656, 100 % | 656 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 13.2, 100 % | 0.0, - | 90.8, 100 % | 90.8 |
| home_white | 16 | blue | 61.2, 100 % | 0.0, - | 1,799, 100 % | 0.0, - | 41,646, 100 % | 41,646 |
| home_wooddesk | 60 | orange | 650, 51 % | 192, 41 % | 15,072, 4 % | 28,766, 0 % | 84,512, 2 % | 1,527 |
| home_wooddesk | 60 | blue | 2,757, 33 % | 1,867, 1 % | 2,020, 43 % | 0.5, 90 % | 973, 96 % | 935 |
| uc_palewood | 7 | orange | 14.6, 65 % | 0.4, 0 % | 118, 15 % | 2,926, 1 % | 1,759, 1 % | 9.4 |
| uc_palewood | 7 | blue | 130, 98 % | 8.7, 100 % | 361, 94 % | 0.0, - | 2,162, 100 % | 2,156 |
| **all** | 231 | orange | 830, 61 % | 87.2, 65 % | 5,572, 13 % | 8,538, 0 % | 31,462, 10 % | 3,286 |
| **all** | 231 | blue | 945, 49 % | 526, 9 % | 1,882, 59 % | 4,217, 0 % | 14,162, 41 % | 5,772 |

### family N

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 262, 29 % | 161, 44 % | 16,178, 2 % | 21,820, 0 % | 78,971, 2 % | 1,217 |
| lampwarm6_wood | 10 | blue | 620, 87 % | 8.6, 100 % | 1,534, 75 % | 0.0, - | 5,053, 89 % | 4,506 |
| lampwarm3_wood | 10 | orange | 887, 71 % | 474, 77 % | 9,204, 8 % | 5,910, 0 % | 35,336, 1 % | 267 |
| lampwarm3_wood | 10 | blue | 3,482, 45 % | 9.7, 100 % | 3,356, 59 % | 0.0, - | 10,107, 94 % | 9,518 |
| lampwarm6_ottoman | 7 | orange | 2,524, 60 % | 0.0, - | 2,725, 55 % | 1.1, 100 % | 2,366, 100 % | 2,366 |
| lampwarm6_ottoman | 7 | blue | 1,206, 48 % | 254, 68 % | 7,810, 7 % | 14,771, 1 % | 40,407, 2 % | 682 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 147, 100 % | 0.0, - | 662, 100 % | 662 |
| lampwarm6_glass | 7 | blue | 16.3, 100 % | 0.0, - | 775, 100 % | 0.0, - | 2,823, 100 % | 2,813 |
| lampwarm6_bathtile | 7 | orange | 120, 97 % | 12.9, 84 % | 3,693, 63 % | 46.9, 2 % | 37,950, 53 % | 20,127 |
| lampwarm6_bathtile | 7 | blue | 404, 100 % | 0.0, - | 498, 100 % | 0.0, - | 2,196, 100 % | 2,196 |
| **warm sets** | 41 | orange | 732, 61 % | 157, 69 % | 7,312, 13 % | 6,772, 0 % | 34,876, 12 % | 4,315 |
| **warm sets** | 41 | blue | 1,278, 53 % | 47.8, 71 % | 2,744, 39 % | 2,522, 1 % | 11,453, 38 % | 4,392 |
| abp_gray | 8 | orange | 119, 100 % | 0.0, - | 191, 100 % | 0.1, 100 % | 35.6, 98 % | 34.9 |
| abp_gray | 8 | blue | 165, 85 % | 9.2, 100 % | 1,467, 79 % | 237, 48 % | 10,644, 58 % | 6,201 |
| abp_white | 17 | orange | 2.9, 100 % | 2.6, 100 % | 37.4, 100 % | 9.9, 57 % | 8,467, 98 % | 8,290 |
| abp_white | 17 | blue | 17.2, 91 % | 0.0, - | 868, 98 % | 1,909, 1 % | 6,715, 70 % | 4,681 |
| campus_study | 21 | orange | 14.0, 100 % | 0.0, - | 25.4, 100 % | 0.0, - | 170, 99 % | 168 |
| campus_study | 21 | blue | 74.9, 85 % | 0.0, - | 980, 94 % | 0.0, - | 5,694, 96 % | 5,478 |
| home_bathtile | 28 | orange | 650, 100 % | 5.3, 91 % | 2,290, 85 % | 11.8, 2 % | 14,812, 70 % | 10,357 |
| home_bathtile | 28 | blue | 300, 100 % | 27.2, 100 % | 560, 100 % | 1.0, 89 % | 1,469, 100 % | 1,469 |
| home_black | 10 | orange | 4,010, 35 % | 68.9, 49 % | 3,174, 35 % | 0.0, - | 103, 100 % | 103 |
| home_black | 10 | blue | 1,496, 100 % | 265, 100 % | 3,173, 67 % | 225, 0 % | 3,254, 40 % | 1,309 |
| home_glass | 36 | orange | 2.6, 100 % | 0.0, - | 75.8, 100 % | 0.0, - | 481, 100 % | 481 |
| home_glass | 36 | blue | 13.8, 94 % | 0.0, - | 4,686, 54 % | 14,461, 0 % | 19,228, 31 % | 6,002 |
| home_ottoman | 28 | orange | 3,367, 49 % | 372, 90 % | 3,105, 45 % | 0.3, 100 % | 710, 100 % | 710 |
| home_ottoman | 28 | blue | 587, 59 % | 170, 67 % | 6,317, 11 % | 6,897, 1 % | 21,707, 6 % | 1,222 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 8.5, 100 % | 0.0, - | 96.2, 100 % | 96.2 |
| home_white | 16 | blue | 62.1, 100 % | 0.0, - | 1,671, 100 % | 0.0, - | 42,598, 100 % | 42,598 |
| home_wooddesk | 60 | orange | 608, 82 % | 178, 75 % | 7,300, 12 % | 5,503, 0 % | 28,710, 4 % | 1,257 |
| home_wooddesk | 60 | blue | 1,356, 74 % | 7.5, 100 % | 2,022, 82 % | 0.6, 100 % | 10,395, 96 % | 9,985 |
| uc_palewood | 7 | orange | 461, 91 % | 0.7, 60 % | 564, 59 % | 2,108, 3 % | 936, 4 % | 40.0 |
| uc_palewood | 7 | blue | 57.6, 100 % | 8.9, 100 % | 886, 100 % | 7.9, 100 % | 21,094, 100 % | 21,094 |
| **all** | 231 | orange | 839, 58 % | 95.0, 82 % | 2,729, 26 % | 1,495, 0 % | 10,093, 24 % | 2,382 |
| **all** | 231 | blue | 546, 77 % | 37.9, 82 % | 2,573, 54 % | 3,249, 0 % | 13,617, 63 % | 8,558 |

## 4 (ab >= 0.08, `w60`). By place: what the rule keeps of the wanted pixels and what survives of everything else

Pixels per frame before the rule, and the share that is far from the table (kept). `everything else` = mid + far.

### family C

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 328, 34 % | 158, 40 % | 23,698, 6 % | 50,071, 0 % | 129,073, 7 % | 8,725 |
| lampwarm6_wood | 10 | blue | 1,093, 3 % | 1,075, 1 % | 570, 1 % | 0.0, - | 20.3, 79 % | 16.0 |
| lampwarm3_wood | 10 | orange | 861, 68 % | 413, 72 % | 20,971, 5 % | 43,222, 0 % | 111,158, 1 % | 1,028 |
| lampwarm3_wood | 10 | blue | 448, 85 % | 69.8, 4 % | 343, 91 % | 0.0, - | 22.7, 95 % | 21.5 |
| lampwarm6_ottoman | 7 | orange | 3,455, 60 % | 0.0, - | 3,614, 59 % | 14.3, 100 % | 10,072, 100 % | 10,072 |
| lampwarm6_ottoman | 7 | blue | 561, 84 % | 130, 95 % | 373, 83 % | 5.7, 82 % | 28.7, 93 % | 26.7 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 127, 100 % | 0.0, - | 882, 100 % | 882 |
| lampwarm6_glass | 7 | blue | 12.4, 100 % | 0.0, - | 224, 100 % | 0.0, - | 537, 100 % | 537 |
| lampwarm6_bathtile | 7 | orange | 124, 72 % | 26.1, 68 % | 14,947, 26 % | 26,936, 0 % | 124,235, 25 % | 30,972 |
| lampwarm6_bathtile | 7 | blue | 6.0, 100 % | 0.0, - | 17.3, 100 % | 0.0, - | 5.0, 100 % | 5.0 |
| **warm sets** | 41 | orange | 901, 60 % | 144, 63 % | 14,086, 12 % | 27,356, 0 % | 81,674, 12 % | 9,537 |
| **warm sets** | 41 | blue | 475, 39 % | 301, 8 % | 328, 53 % | 1.0, 82 % | 108, 98 % | 106 |
| abp_gray | 8 | orange | 15.2, 100 % | 0.0, - | 34.5, 100 % | 0.4, 100 % | 8.5, 96 % | 8.1 |
| abp_gray | 8 | blue | 60.8, 86 % | 4.9, 100 % | 224, 84 % | 5.5, 86 % | 812, 90 % | 734 |
| abp_white | 17 | orange | 3.0, 100 % | 2.9, 100 % | 58.9, 100 % | 33.9, 65 % | 11,045, 99 % | 10,984 |
| abp_white | 17 | blue | 14.9, 100 % | 0.0, - | 357, 100 % | 5.0, 48 % | 2,083, 96 % | 2,001 |
| campus_study | 21 | orange | 30.2, 100 % | 0.0, - | 33.0, 100 % | 0.0, - | 154, 99 % | 152 |
| campus_study | 21 | blue | 68.1, 89 % | 0.0, - | 685, 92 % | 0.0, - | 2,154, 82 % | 1,772 |
| home_bathtile | 28 | orange | 537, 97 % | 17.6, 75 % | 8,971, 34 % | 8,039, 0 % | 67,560, 30 % | 20,241 |
| home_bathtile | 28 | blue | 451, 100 % | 0.0, - | 338, 100 % | 0.0, - | 92.9, 100 % | 92.9 |
| home_black | 10 | orange | 3,271, 98 % | 199, 100 % | 3,048, 90 % | 0.0, - | 137, 100 % | 137 |
| home_black | 10 | blue | 1,540, 100 % | 636, 100 % | 1,756, 100 % | 0.0, - | 278, 100 % | 278 |
| home_glass | 36 | orange | 2.9, 100 % | 0.0, - | 63.9, 100 % | 0.0, - | 421, 100 % | 421 |
| home_glass | 36 | blue | 10.4, 84 % | 0.0, - | 1,220, 54 % | 14,761, 0 % | 14,250, 17 % | 2,389 |
| home_ottoman | 28 | orange | 3,714, 62 % | 216, 100 % | 3,423, 61 % | 3.6, 100 % | 2,999, 100 % | 2,999 |
| home_ottoman | 28 | blue | 462, 95 % | 90.9, 98 % | 579, 80 % | 1.5, 83 % | 396, 100 % | 395 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 13.2, 100 % | 0.0, - | 90.8, 100 % | 90.8 |
| home_white | 16 | blue | 56.9, 100 % | 0.0, - | 1,368, 100 % | 0.0, - | 36,372, 100 % | 36,372 |
| home_wooddesk | 60 | orange | 650, 76 % | 186, 73 % | 15,072, 10 % | 28,766, 0 % | 84,512, 4 % | 3,551 |
| home_wooddesk | 60 | blue | 2,469, 29 % | 1,777, 1 % | 1,739, 38 % | 0.0, - | 176, 99 % | 175 |
| uc_palewood | 7 | orange | 14.6, 83 % | 0.4, 0 % | 118, 30 % | 2,926, 11 % | 1,759, 4 % | 67.9 |
| uc_palewood | 7 | blue | 124, 98 % | 8.0, 100 % | 324, 95 % | 0.0, - | 1,875, 100 % | 1,871 |
| **all** | 231 | orange | 830, 74 % | 85.3, 84 % | 5,572, 21 % | 8,538, 0 % | 31,462, 15 % | 4,642 |
| **all** | 231 | blue | 837, 45 % | 501, 9 % | 1,030, 62 % | 2,301, 0 % | 5,291, 64 % | 3,399 |

### family N

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 262, 59 % | 160, 72 % | 16,178, 6 % | 21,820, 0 % | 78,971, 2 % | 1,959 |
| lampwarm6_wood | 10 | blue | 606, 87 % | 8.1, 100 % | 1,452, 75 % | 0.0, - | 4,315, 88 % | 3,801 |
| lampwarm3_wood | 10 | orange | 887, 83 % | 472, 86 % | 9,204, 13 % | 5,910, 0 % | 35,336, 2 % | 608 |
| lampwarm3_wood | 10 | blue | 3,240, 41 % | 9.7, 100 % | 2,986, 54 % | 0.0, - | 8,570, 93 % | 7,951 |
| lampwarm6_ottoman | 7 | orange | 2,524, 60 % | 0.0, - | 2,725, 57 % | 1.1, 100 % | 2,366, 100 % | 2,366 |
| lampwarm6_ottoman | 7 | blue | 1,029, 41 % | 201, 69 % | 3,982, 9 % | 5,630, 1 % | 12,704, 2 % | 266 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 147, 100 % | 0.0, - | 662, 100 % | 662 |
| lampwarm6_glass | 7 | blue | 13.6, 100 % | 0.0, - | 275, 100 % | 0.0, - | 1,014, 100 % | 1,013 |
| lampwarm6_bathtile | 7 | orange | 120, 99 % | 12.9, 94 % | 3,693, 78 % | 46.9, 8 % | 37,950, 67 % | 25,418 |
| lampwarm6_bathtile | 7 | blue | 387, 100 % | 0.0, - | 450, 100 % | 0.0, - | 2,115, 100 % | 2,115 |
| **warm sets** | 41 | orange | 732, 68 % | 156, 83 % | 7,312, 18 % | 6,772, 0 % | 34,876, 16 % | 5,483 |
| **warm sets** | 41 | blue | 1,182, 50 % | 38.6, 73 % | 1,886, 45 % | 961, 1 % | 5,846, 59 % | 3,446 |
| abp_gray | 8 | orange | 119, 100 % | 0.0, - | 191, 100 % | 0.1, 100 % | 35.6, 98 % | 34.9 |
| abp_gray | 8 | blue | 152, 85 % | 9.1, 100 % | 949, 89 % | 20.6, 61 % | 2,279, 77 % | 1,759 |
| abp_white | 17 | orange | 2.9, 100 % | 2.6, 100 % | 37.4, 100 % | 9.9, 99 % | 8,467, 100 % | 8,460 |
| abp_white | 17 | blue | 11.9, 96 % | 0.0, - | 443, 98 % | 37.6, 12 % | 2,233, 81 % | 1,817 |
| campus_study | 21 | orange | 14.0, 100 % | 0.0, - | 25.4, 100 % | 0.0, - | 170, 99 % | 168 |
| campus_study | 21 | blue | 60.7, 88 % | 0.0, - | 579, 92 % | 0.0, - | 1,247, 87 % | 1,086 |
| home_bathtile | 28 | orange | 650, 100 % | 5.3, 97 % | 2,290, 91 % | 11.8, 8 % | 14,812, 79 % | 11,673 |
| home_bathtile | 28 | blue | 291, 100 % | 27.2, 100 % | 473, 100 % | 0.1, 100 % | 1,238, 100 % | 1,238 |
| home_black | 10 | orange | 4,010, 42 % | 66.8, 48 % | 3,174, 38 % | 0.0, - | 103, 100 % | 103 |
| home_black | 10 | blue | 1,451, 100 % | 261, 100 % | 1,755, 97 % | 0.0, - | 391, 93 % | 365 |
| home_glass | 36 | orange | 2.6, 100 % | 0.0, - | 75.8, 100 % | 0.0, - | 481, 100 % | 481 |
| home_glass | 36 | blue | 11.8, 96 % | 0.0, - | 636, 80 % | 2,365, 0 % | 4,658, 50 % | 2,317 |
| home_ottoman | 28 | orange | 3,367, 51 % | 334, 100 % | 3,105, 47 % | 0.3, 100 % | 710, 100 % | 710 |
| home_ottoman | 28 | blue | 450, 64 % | 117, 87 % | 1,608, 31 % | 1,421, 1 % | 3,764, 15 % | 577 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 8.5, 100 % | 0.0, - | 96.2, 100 % | 96.2 |
| home_white | 16 | blue | 55.2, 100 % | 0.0, - | 1,321, 100 % | 0.0, - | 40,436, 100 % | 40,436 |
| home_wooddesk | 60 | orange | 608, 90 % | 177, 87 % | 7,300, 17 % | 5,503, 0 % | 28,710, 6 % | 1,667 |
| home_wooddesk | 60 | blue | 1,297, 73 % | 7.2, 100 % | 1,651, 78 % | 0.0, 100 % | 6,309, 95 % | 5,972 |
| uc_palewood | 7 | orange | 461, 96 % | 0.7, 60 % | 564, 74 % | 2,108, 14 % | 936, 14 % | 128 |
| uc_palewood | 7 | blue | 50.6, 100 % | 6.9, 100 % | 424, 100 % | 1.3, 100 % | 6,248, 100 % | 6,248 |
| **all** | 231 | orange | 839, 62 % | 90.2, 91 % | 2,729, 31 % | 1,495, 1 % | 10,093, 26 % | 2,663 |
| **all** | 231 | blue | 508, 78 % | 31.2, 94 % | 1,079, 76 % | 544, 0 % | 6,335, 86 % | 5,432 |

## 4 (ab >= 0.08, `w35`). By place: what the rule keeps of the wanted pixels and what survives of everything else

Pixels per frame before the rule, and the share that is far from the table (kept). `everything else` = mid + far.

### family C

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 328, 34 % | 164, 42 % | 23,698, 6 % | 50,071, 0 % | 129,073, 7 % | 8,725 |
| lampwarm6_wood | 10 | blue | 1,220, 7 % | 1,152, 1 % | 860, 3 % | 0.0, - | 44.0, 74 % | 32.4 |
| lampwarm3_wood | 10 | orange | 861, 68 % | 423, 73 % | 20,971, 5 % | 43,222, 0 % | 111,158, 1 % | 1,028 |
| lampwarm3_wood | 10 | blue | 1,059, 55 % | 484, 1 % | 778, 80 % | 0.0, - | 77.0, 92 % | 71.2 |
| lampwarm6_ottoman | 7 | orange | 3,455, 60 % | 0.0, - | 3,614, 59 % | 14.3, 100 % | 10,072, 100 % | 10,072 |
| lampwarm6_ottoman | 7 | blue | 931, 68 % | 179, 87 % | 756, 60 % | 16.9, 30 % | 51.4, 62 % | 31.7 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 127, 100 % | 0.0, - | 882, 100 % | 882 |
| lampwarm6_glass | 7 | blue | 16.9, 100 % | 0.0, - | 383, 99 % | 0.0, - | 1,242, 94 % | 1,171 |
| lampwarm6_bathtile | 7 | orange | 124, 72 % | 26.1, 68 % | 14,947, 26 % | 26,936, 0 % | 124,235, 25 % | 30,972 |
| lampwarm6_bathtile | 7 | blue | 36.9, 100 % | 0.0, - | 34.1, 100 % | 0.0, - | 8.1, 100 % | 8.1 |
| **warm sets** | 41 | orange | 901, 60 % | 147, 64 % | 14,086, 12 % | 27,356, 0 % | 81,674, 12 % | 9,537 |
| **warm sets** | 41 | blue | 724, 38 % | 430, 7 % | 600, 51 % | 2.9, 30 % | 252, 92 % | 232 |
| abp_gray | 8 | orange | 15.2, 100 % | 0.0, - | 34.5, 100 % | 0.4, 100 % | 8.5, 96 % | 8.1 |
| abp_gray | 8 | blue | 66.2, 85 % | 5.5, 100 % | 287, 81 % | 47.8, 26 % | 2,094, 68 % | 1,428 |
| abp_white | 17 | orange | 3.0, 100 % | 2.9, 100 % | 58.9, 100 % | 33.9, 65 % | 11,045, 99 % | 10,984 |
| abp_white | 17 | blue | 18.2, 94 % | 0.0, - | 674, 98 % | 36.3, 8 % | 3,770, 71 % | 2,681 |
| campus_study | 21 | orange | 30.2, 100 % | 0.0, - | 33.0, 100 % | 0.0, - | 154, 99 % | 152 |
| campus_study | 21 | blue | 83.0, 80 % | 0.0, - | 1,089, 71 % | 96.6, 0 % | 6,356, 45 % | 2,842 |
| home_bathtile | 28 | orange | 537, 97 % | 17.6, 75 % | 8,971, 34 % | 8,039, 0 % | 67,560, 30 % | 20,241 |
| home_bathtile | 28 | blue | 579, 100 % | 0.0, - | 414, 100 % | 0.0, - | 112, 100 % | 112 |
| home_black | 10 | orange | 3,271, 98 % | 202, 100 % | 3,048, 90 % | 0.0, - | 137, 100 % | 137 |
| home_black | 10 | blue | 1,575, 100 % | 643, 100 % | 2,128, 99 % | 0.0, - | 609, 98 % | 598 |
| home_glass | 36 | orange | 2.9, 100 % | 0.0, - | 63.9, 100 % | 0.0, - | 421, 100 % | 421 |
| home_glass | 36 | blue | 12.7, 76 % | 0.0, - | 5,275, 17 % | 26,972, 0 % | 63,601, 5 % | 3,268 |
| home_ottoman | 28 | orange | 3,714, 62 % | 216, 100 % | 3,423, 61 % | 3.6, 100 % | 2,999, 100 % | 2,999 |
| home_ottoman | 28 | blue | 572, 86 % | 107, 94 % | 812, 75 % | 4.5, 33 % | 656, 96 % | 630 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 13.2, 100 % | 0.0, - | 90.8, 100 % | 90.8 |
| home_white | 16 | blue | 61.2, 100 % | 0.0, - | 1,799, 100 % | 0.0, - | 41,646, 100 % | 41,599 |
| home_wooddesk | 60 | orange | 650, 76 % | 192, 74 % | 15,072, 10 % | 28,766, 0 % | 84,512, 4 % | 3,551 |
| home_wooddesk | 60 | blue | 2,757, 33 % | 1,867, 2 % | 2,020, 42 % | 0.5, 17 % | 973, 46 % | 452 |
| uc_palewood | 7 | orange | 14.6, 83 % | 0.4, 0 % | 118, 30 % | 2,926, 11 % | 1,759, 4 % | 67.9 |
| uc_palewood | 7 | blue | 130, 98 % | 8.7, 100 % | 361, 94 % | 0.0, - | 2,162, 100 % | 2,156 |
| **all** | 231 | orange | 830, 74 % | 87.2, 85 % | 5,572, 21 % | 8,538, 0 % | 31,462, 15 % | 4,642 |
| **all** | 231 | blue | 945, 48 % | 526, 9 % | 1,882, 45 % | 4,217, 0 % | 14,162, 30 % | 4,194 |

### family N

| place or set | frames | class | right: px, kept | on missed barrels: px, kept | rim: px, kept | band: px, kept | everything else: px, kept | everything else, px per frame left |
|---|---|---|---|---|---|---|---|---|
| lampwarm6_wood | 10 | orange | 262, 59 % | 161, 72 % | 16,178, 6 % | 21,820, 0 % | 78,971, 2 % | 1,959 |
| lampwarm6_wood | 10 | blue | 620, 87 % | 8.6, 100 % | 1,534, 75 % | 0.0, - | 5,053, 89 % | 4,506 |
| lampwarm3_wood | 10 | orange | 887, 83 % | 474, 86 % | 9,204, 13 % | 5,910, 0 % | 35,336, 2 % | 608 |
| lampwarm3_wood | 10 | blue | 3,482, 45 % | 9.7, 100 % | 3,356, 58 % | 0.0, - | 10,107, 94 % | 9,454 |
| lampwarm6_ottoman | 7 | orange | 2,524, 60 % | 0.0, - | 2,725, 57 % | 1.1, 100 % | 2,366, 100 % | 2,366 |
| lampwarm6_ottoman | 7 | blue | 1,206, 35 % | 254, 55 % | 7,810, 5 % | 14,771, 0 % | 40,407, 1 % | 266 |
| lampwarm6_glass | 7 | orange | 2.4, 100 % | 0.0, - | 147, 100 % | 0.0, - | 662, 100 % | 662 |
| lampwarm6_glass | 7 | blue | 16.3, 100 % | 0.0, - | 775, 97 % | 0.0, - | 2,823, 75 % | 2,117 |
| lampwarm6_bathtile | 7 | orange | 120, 99 % | 12.9, 94 % | 3,693, 78 % | 46.9, 8 % | 37,950, 67 % | 25,418 |
| lampwarm6_bathtile | 7 | blue | 404, 100 % | 0.0, - | 498, 100 % | 0.0, - | 2,196, 100 % | 2,196 |
| **warm sets** | 41 | orange | 732, 68 % | 157, 83 % | 7,312, 18 % | 6,772, 0 % | 34,876, 16 % | 5,483 |
| **warm sets** | 41 | blue | 1,278, 51 % | 47.8, 59 % | 2,744, 38 % | 2,522, 0 % | 11,453, 37 % | 4,187 |
| abp_gray | 8 | orange | 119, 100 % | 0.0, - | 191, 100 % | 0.1, 100 % | 35.6, 98 % | 34.9 |
| abp_gray | 8 | blue | 165, 81 % | 9.2, 100 % | 1,467, 64 % | 237, 9 % | 10,644, 30 % | 3,162 |
| abp_white | 17 | orange | 2.9, 100 % | 2.6, 100 % | 37.4, 100 % | 9.9, 99 % | 8,467, 100 % | 8,460 |
| abp_white | 17 | blue | 17.2, 74 % | 0.0, - | 868, 88 % | 1,909, 0 % | 6,715, 34 % | 2,308 |
| campus_study | 21 | orange | 14.0, 100 % | 0.0, - | 25.4, 100 % | 0.0, - | 170, 99 % | 168 |
| campus_study | 21 | blue | 74.9, 81 % | 0.0, - | 980, 77 % | 0.0, - | 5,694, 53 % | 3,017 |
| home_bathtile | 28 | orange | 650, 100 % | 5.3, 97 % | 2,290, 91 % | 11.8, 8 % | 14,812, 79 % | 11,673 |
| home_bathtile | 28 | blue | 300, 100 % | 27.2, 100 % | 560, 99 % | 1.0, 52 % | 1,469, 100 % | 1,462 |
| home_black | 10 | orange | 4,010, 42 % | 68.9, 48 % | 3,174, 38 % | 0.0, - | 103, 100 % | 103 |
| home_black | 10 | blue | 1,496, 99 % | 265, 100 % | 3,173, 63 % | 225, 0 % | 3,254, 23 % | 737 |
| home_glass | 36 | orange | 2.6, 100 % | 0.0, - | 75.8, 100 % | 0.0, - | 481, 100 % | 481 |
| home_glass | 36 | blue | 13.8, 87 % | 0.0, - | 4,686, 21 % | 14,461, 0 % | 19,228, 17 % | 3,291 |
| home_ottoman | 28 | orange | 3,367, 51 % | 372, 90 % | 3,105, 47 % | 0.3, 100 % | 710, 100 % | 710 |
| home_ottoman | 28 | blue | 587, 50 % | 170, 61 % | 6,317, 9 % | 6,897, 0 % | 21,707, 4 % | 861 |
| home_white | 16 | orange | 0.0, - | 0.0, - | 8.5, 100 % | 0.0, - | 96.2, 100 % | 96.2 |
| home_white | 16 | blue | 62.1, 100 % | 0.0, - | 1,671, 100 % | 0.0, - | 42,598, 100 % | 42,578 |
| home_wooddesk | 60 | orange | 608, 90 % | 178, 87 % | 7,300, 17 % | 5,503, 0 % | 28,710, 6 % | 1,667 |
| home_wooddesk | 60 | blue | 1,356, 74 % | 7.5, 100 % | 2,022, 81 % | 0.6, 40 % | 10,395, 92 % | 9,609 |
| uc_palewood | 7 | orange | 461, 96 % | 0.7, 60 % | 564, 74 % | 2,108, 14 % | 936, 14 % | 128 |
| uc_palewood | 7 | blue | 57.6, 100 % | 8.9, 100 % | 886, 99 % | 7.9, 95 % | 21,094, 100 % | 21,059 |
| **all** | 231 | orange | 839, 62 % | 95.0, 87 % | 2,729, 31 % | 1,495, 1 % | 10,093, 26 % | 2,663 |
| **all** | 231 | blue | 546, 76 % | 37.9, 79 % | 2,573, 43 % | 3,249, 0 % | 13,617, 55 % | 7,463 |

## 5. The barrels the base versions miss (in scope), by set: is there paint to be had, and does the rule keep it?

Per barrel the four parts pooled, each in its own color. `fixed` = painted by the fixed colors; `+ w60`, `+ w35`, `+ xl` = painted with the wider window, every pixel; `far` = with the wider window only on pixels at `hs` >= 4 from the table. Shares of the parts' pixels, pooled over the set's missed barrels.

### family C: barrels No-correction does not find

| set | missed barrels | part pixels | fixed | + w60 | + w60 far | + w35 | + w35 far | + xl | + xl far |
|---|---|---|---|---|---|---|---|---|---|
| both_abpgray | 1 | 2304 | 59 % | 60 % | 60 % | 61 % | 61 % | 72 % | 72 % |
| lampcool3_wood | 2 | 44238 | 12 % | 59 % | 13 % | 59 % | 13 % | 59 % | 13 % |
| lampcool6_wood | 5 | 51280 | 5 % | 60 % | 11 % | 60 % | 11 % | 62 % | 11 % |
| lampmid3_bathtile | 1 | 504 | 17 % | 48 % | 39 % | 48 % | 39 % | 63 % | 41 % |
| lampmid3_ottoman | 14 | 34916 | 27 % | 48 % | 48 % | 48 % | 48 % | 49 % | 49 % |
| lampmid3_wood | 4 | 46944 | 4 % | 57 % | 6 % | 58 % | 6 % | 59 % | 7 % |
| lampmid6_bathtile | 1 | 504 | 26 % | 57 % | 46 % | 57 % | 46 % | 66 % | 48 % |
| lampmid6_ottoman | 1 | 999 | 27 % | 60 % | 60 % | 66 % | 66 % | 69 % | 69 % |
| lampmid6_wood | 4 | 50208 | 5 % | 58 % | 6 % | 59 % | 6 % | 60 % | 7 % |
| lampwarm3_wood (warm) | 6 | 52894 | 3 % | 12 % | 4 % | 20 % | 5 % | 48 % | 5 % |
| lampwarm6_bathtile (warm) | 1 | 504 | 35 % | 71 % | 46 % | 71 % | 46 % | 73 % | 46 % |
| lampwarm6_ottoman (warm) | 2 | 2861 | 7 % | 39 % | 39 % | 51 % | 51 % | 58 % | 58 % |
| lampwarm6_wood (warm) | 6 | 77148 | 21 % | 37 % | 21 % | 38 % | 21 % | 62 % | 21 % |
| overheaddim_palewood | 2 | 2075 | 27 % | 30 % | 30 % | 30 % | 30 % | 33 % | 32 % |
| window_abpwhite | 5 | 5948 | 40 % | 40 % | 40 % | 40 % | 40 % | 41 % | 41 % |
| window_black | 8 | 20824 | 6 % | 46 % | 46 % | 47 % | 47 % | 65 % | 65 % |
| window_light | 1 | 828 | 18 % | 18 % | 18 % | 18 % | 18 % | 18 % | 18 % |
| **all** | 64 | 394979 | 12 % | 46 % | 17 % | 47 % | 18 % | 58 % | 19 % |

### family N: barrels With-correction does not find

| set | missed barrels | part pixels | fixed | + w60 | + w60 far | + w35 | + w35 far | + xl | + xl far |
|---|---|---|---|---|---|---|---|---|---|
| both_abpgray | 1 | 2304 | 60 % | 63 % | 63 % | 63 % | 63 % | 75 % | 75 % |
| lampcool3_wood | 2 | 2185 | 36 % | 54 % | 51 % | 55 % | 51 % | 60 % | 55 % |
| lampcool6_wood | 2 | 6028 | 30 % | 65 % | 64 % | 65 % | 64 % | 75 % | 65 % |
| lampmid3_bathtile | 2 | 3042 | 58 % | 85 % | 85 % | 85 % | 85 % | 87 % | 87 % |
| lampmid3_ottoman | 13 | 30972 | 17 % | 53 % | 53 % | 60 % | 54 % | 63 % | 56 % |
| lampmid3_wood | 3 | 3658 | 21 % | 38 % | 35 % | 38 % | 35 % | 43 % | 38 % |
| lampmid6_wood | 2 | 5970 | 41 % | 65 % | 59 % | 65 % | 59 % | 74 % | 60 % |
| lampwarm3_wood (warm) | 5 | 9722 | 17 % | 66 % | 55 % | 66 % | 55 % | 71 % | 57 % |
| lampwarm6_bathtile (warm) | 1 | 504 | 18 % | 36 % | 33 % | 36 % | 33 % | 46 % | 39 % |
| lampwarm6_ottoman (warm) | 2 | 2861 | 16 % | 66 % | 57 % | 79 % | 59 % | 82 % | 61 % |
| lampwarm6_wood (warm) | 4 | 8412 | 44 % | 64 % | 54 % | 64 % | 54 % | 73 % | 55 % |
| overheaddim_palewood | 2 | 2075 | 30 % | 33 % | 33 % | 33 % | 33 % | 35 % | 35 % |
| window_abpwhite | 5 | 5948 | 39 % | 39 % | 39 % | 39 % | 39 % | 41 % | 41 % |
| window_black | 4 | 8720 | 9 % | 46 % | 42 % | 47 % | 43 % | 63 % | 57 % |
| window_light | 1 | 828 | 18 % | 18 % | 18 % | 18 % | 18 % | 18 % | 18 % |
| **all** | 49 | 93229 | 26 % | 56 % | 52 % | 59 % | 53 % | 64 % | 56 % |

