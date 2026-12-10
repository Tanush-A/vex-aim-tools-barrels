# The census (shape checks, ranks 2 and 3)

Rows: 1421. Labelled barrels measured: 537 (474 in scope; brightness 1 shown apart). Support = mean agreement of the photo's gradient direction with the outline's normal (0 none, 1 all); outer parts on gray, |sum|; stripe borders on the red-against-blue channel, signed. Decoy level = the best of four decoy outlines. m2 = the largest margin of left, right and base over their decoys. Medians.

Labelled barrels with no distance from their box (not measured): 0.

## Rank 2: outline support on the labelled barrels (hand boxes)

### By light

| group | n | left | right | top | base | stripe up | stripe low | decoys: left / right / base | m2 > 0 |
|---|---|---|---|---|---|---|---|---|---|
| window / overhead / mixed | 153 | 0.77 | 0.64 | 0.74 | 0.90 | 0.86 | 0.78 | 0.46 / 0.44 / 0.55 | 93 % |
| lamp 6 | 198 | 0.63 | 0.62 | 0.63 | 0.89 | 0.82 | 0.76 | 0.31 / 0.39 / 0.54 | 93 % |
| lamp 3 | 108 | 0.54 | 0.60 | 0.63 | 0.87 | 0.77 | 0.72 | 0.31 / 0.33 / 0.48 | 94 % |
| overhead dim | 15 | 0.73 | 0.60 | 0.43 | 0.91 | 0.88 | 0.72 | 0.35 / 0.51 / 0.55 | 93 % |
| brightness 1 (out of scope) | 63 | 0.24 | 0.33 | 0.19 | 0.36 | 0.20 | 0.10 | 0.20 / 0.19 / 0.20 | 90 % |

### By distance band (predicted width, px; in scope)

| group | n | left | right | top | base | stripe up | stripe low | decoys: left / right / base | m2 > 0 |
|---|---|---|---|---|---|---|---|---|---|
| under 20 | 0 | - | - | - | - | - | - | - / - / - | - |
| 20-30 | 5 | 0.62 | 0.90 | 0.27 | 0.92 | 0.87 | 0.94 | 0.54 / 0.70 / 0.92 | 100 % |
| 30-45 | 77 | 0.68 | 0.57 | 0.53 | 0.92 | 0.86 | 0.88 | 0.45 / 0.55 / 0.79 | 97 % |
| over 45 | 392 | 0.66 | 0.64 | 0.72 | 0.88 | 0.80 | 0.73 | 0.32 / 0.34 / 0.46 | 92 % |

### By occlusion (in scope)

| group | n | left | right | top | base | stripe up | stripe low | decoys: left / right / base | m2 > 0 |
|---|---|---|---|---|---|---|---|---|---|
| alone | 177 | 0.69 | 0.71 | 0.81 | 0.92 | 0.88 | 0.86 | 0.33 / 0.38 / 0.59 | 99 % |
| half-hidden | 90 | 0.43 | 0.53 | 0.46 | 0.43 | 0.63 | 0.58 | 0.45 / 0.42 / 0.57 | 87 % |
| touching | 150 | 0.76 | 0.69 | 0.72 | 0.91 | 0.88 | 0.83 | 0.35 / 0.42 / 0.51 | 100 % |
| cut | 57 | 0.07 | 0.25 | 0.58 | 0.61 | 0.11 | -0.01 | 0.13 / 0.18 / 0.18 | 63 % |

### Light x occlusion (in scope; share with m2 > 0, n)

| light | alone | half-hidden | touching | cut |
|---|---|---|---|---|
| window / overhead / mixed | 97 % (59) | 89 % (36) | 100 % (45) | 50 % (10) |
| lamp 6 | 100 % (75) | 82 % (33) | 100 % (63) | 67 % (24) |
| lamp 3 | 100 % (35) | 89 % (19) | 100 % (39) | 67 % (12) |
| overhead dim | 100 % (7) | 100 % (2) | 100 % (3) | 67 % (3) |

### By what today and the color step do with the barrel (in scope)

| group | n | left | right | top | base | stripe up | stripe low | decoys: left / right / base | m2 > 0 |
|---|---|---|---|---|---|---|---|---|---|
| found by the color step (stages 1-10) | 234 | 0.69 | 0.67 | 0.75 | 0.91 | 0.88 | 0.79 | 0.35 / 0.40 / 0.55 | 90 % |
| missed by the color step | 240 | 0.61 | 0.58 | 0.58 | 0.87 | 0.77 | 0.73 | 0.34 / 0.37 / 0.50 | 96 % |
| missed by the color step, found by today | 145 | 0.68 | 0.62 | 0.58 | 0.91 | 0.84 | 0.81 | 0.32 / 0.36 / 0.54 | 98 % |
| missed by today | 95 | 0.47 | 0.53 | 0.60 | 0.51 | 0.54 | 0.51 | 0.39 / 0.40 / 0.45 | 92 % |

## The stop conditions (PREREG section 2)

| condition | value | n | fires when | fired |
|---|---|---|---|---|
| S2a: share of the barrels the color step loses under 0.40 on every part | 0.008 | 240 | >= 0.50 | **no** |
| S2b: median m2 of barrels under 20 px wide | - | 0 | <= 0 | **no** |
| S2c_half: share of half-hidden barrels s2 removes | 0.133 | 90 | > 0.05 | **YES** |
| S2c_touch: share of touching barrels s2 removes | 0.000 | 150 | > 0.05 | **no** |
| S3a_s3: share of barrels in a row s3 removes | 0.109 | 175 | > 0.02 | **YES** |
| S3a_s23: share of barrels in a row s23 removes | 0.080 | 175 | > 0.02 | **YES** |
| S3b: logged traps rank 3 removes beyond the mask checks | rank 3 removes 6 of 24; 2 of them the mask checks keep | 24 | every rank 3 removal also a mask-check removal | **no** |

Reference for S2a: the same share among barrels the color step finds: 0.030.

## What each rule removes

| population | n | s2 | s3 | s23 | median m2 | median layout | median soft |
|---|---|---|---|---|---|---|---|
| labelled barrels, alone (in scope) | 177 | 2 | 7 | 8 | 0.47 | 0.89 | 0.94 |
| labelled barrels, half-hidden (in scope) | 90 | 12 | 13 | 10 | 0.22 | 0.72 | 0.78 |
| labelled barrels, touching (in scope) | 150 | 0 | 12 | 9 | 0.49 | 0.90 | 0.94 |
| labelled barrels, cut (in scope) | 57 | 18 | 27 | 24 | 0.10 | 0.08 | 0.50 |
| labelled barrels in a row (in scope) | 175 | 4 | 19 | 14 | 0.47 | 0.88 | 0.94 |
| labelled barrels, brightness 1 (out of scope) | 63 | 6 | 33 | 15 | 0.32 | 0.26 | 0.60 |
| half pass, no check (N10S1), on a barrel, clean | 9 | 1 | 0 | 0 | 0.22 | 0.80 | 0.83 |
| half pass, no check (N10S1), not on a barrel, clean | 6 | 4 | 0 | 0 | -0.03 | 0.74 | 0.65 |
| ... of which jar | 4 | 3 | 0 | 0 | -0.05 | 0.63 | 0.55 |
| ... of which lozenges | 1 | 0 | 0 | 0 | 0.06 | 0.94 | 0.79 |
| ... of which tin | 1 | 1 | 0 | 0 | -0.03 | 0.91 | 0.67 |
| ... of which on an empty frame | 4 | 2 | 0 | 0 | 0.01 | 0.77 | 0.67 |
| half pass, no check (N10S1), on a barrel, seeds 1-6 | 48 | 11 | 0 | 3 | 0.12 | 0.80 | 0.79 |
| half pass, no check (N10S1), not on a barrel, seeds 1-6 | 32 | 19 | 1 | 1 | -0.02 | 0.75 | 0.60 |
| ... of which jar | 16 | 13 | 0 | 0 | -0.06 | 0.67 | 0.48 |
| ... of which lozenges | 6 | 3 | 0 | 0 | 0.03 | 0.84 | 0.71 |
| ... of which pin_by_barrel | 2 | 1 | 0 | 0 | 0.01 | 0.64 | 0.58 |
| ... of which tin | 8 | 2 | 1 | 1 | 0.02 | 0.91 | 0.72 |
| ... of which on an empty frame | 22 | 12 | 0 | 0 | -0.00 | 0.75 | 0.67 |
| half pass, no check (R1), on a barrel, clean | 16 | 2 | 0 | 1 | 0.22 | 0.81 | 0.88 |
| half pass, no check (R1), not on a barrel, clean | 5 | 4 | 0 | 0 | -0.04 | 0.85 | 0.62 |
| ... of which jar | 3 | 3 | 0 | 0 | -0.06 | 0.68 | 0.47 |
| ... of which lozenges | 1 | 0 | 0 | 0 | 0.00 | 0.88 | 0.69 |
| ... of which tin | 1 | 1 | 0 | 0 | -0.03 | 0.91 | 0.66 |
| ... of which on an empty frame | 4 | 3 | 0 | 0 | -0.05 | 0.78 | 0.57 |
| half pass, no check (R1), on a barrel, seeds 1-6 | 78 | 15 | 2 | 7 | 0.17 | 0.78 | 0.84 |
| half pass, no check (R1), not on a barrel, seeds 1-6 | 27 | 16 | 1 | 1 | -0.02 | 0.79 | 0.61 |
| ... of which jar | 11 | 11 | 0 | 0 | -0.08 | 0.76 | 0.49 |
| ... of which lozenges | 6 | 2 | 0 | 0 | 0.04 | 0.91 | 0.76 |
| ... of which pin_by_barrel | 2 | 1 | 0 | 0 | 0.01 | 0.64 | 0.58 |
| ... of which tin | 8 | 2 | 1 | 1 | 0.06 | 0.88 | 0.74 |
| ... of which on an empty frame | 20 | 10 | 1 | 1 | 0.01 | 0.77 | 0.67 |
| half pass, no check (today), on a barrel, clean | 22 | 4 | 0 | 1 | 0.27 | 0.80 | 0.87 |
| half pass, no check (today), not on a barrel, clean | 6 | 4 | 0 | 0 | -0.03 | 0.63 | 0.55 |
| ... of which jar | 4 | 3 | 0 | 0 | -0.03 | 0.57 | 0.48 |
| ... of which lozenges | 1 | 0 | 0 | 0 | 0.01 | 0.67 | 0.60 |
| ... of which tin | 1 | 1 | 0 | 0 | -0.03 | 0.91 | 0.66 |
| ... of which on an empty frame | 4 | 3 | 0 | 0 | -0.04 | 0.63 | 0.53 |
| half pass, no check (today), on a barrel, seeds 1-6 | 123 | 35 | 7 | 17 | 0.20 | 0.76 | 0.83 |
| half pass, no check (today), not on a barrel, seeds 1-6 | 29 | 19 | 1 | 2 | -0.04 | 0.67 | 0.51 |
| ... of which jar | 13 | 12 | 0 | 1 | -0.07 | 0.60 | 0.46 |
| ... of which lozenges | 6 | 4 | 0 | 0 | -0.05 | 0.70 | 0.53 |
| ... of which pin_by_barrel | 2 | 1 | 0 | 0 | 0.01 | 0.64 | 0.58 |
| ... of which tin | 8 | 2 | 1 | 1 | 0.06 | 0.88 | 0.74 |
| ... of which on an empty frame | 20 | 12 | 1 | 2 | -0.03 | 0.66 | 0.57 |
| N10S1's patch boxes (N10S1), on a barrel, clean | 15 | 1 | 1 | 1 | 0.15 | 0.88 | 0.85 |
| N10S1's patch boxes (N10S1), not on a barrel, clean | 2 | 1 | 1 | 1 | 0.10 | 0.40 | 0.53 |
| ... of which other | 2 | 1 | 1 | 1 | 0.10 | 0.40 | 0.53 |
| ... of which on an empty frame | 1 | 0 | 0 | 0 | 0.27 | 0.57 | 0.78 |
| N10S1's patch boxes (N10S1), on a barrel, seeds 1-6 | 47 | 9 | 14 | 7 | 0.16 | 0.84 | 0.75 |
| N10S1's patch boxes (N10S1), not on a barrel, seeds 1-6 | 3 | 3 | 0 | 2 | -0.02 | 0.32 | 0.38 |
| ... of which jar | 1 | 1 | 0 | 1 | -0.02 | 0.32 | 0.38 |
| ... of which other | 2 | 2 | 0 | 1 | -0.21 | 0.34 | 0.29 |
| ... of which on an empty frame | 0 | 0 | 0 | 0 | - | - | - |
| the 24 logged traps (2026-11-27) | 24 | 10 | 6 | 9 | 0.02 | 0.42 | 0.48 |
| today's boxes on a barrel (second question) | 379 | 32 | 32 | 34 | 0.39 | 0.88 | 0.93 |
| today's boxes not on a barrel | 13 | 5 | 7 | 4 | 0.01 | 0.17 | 0.44 |

## The 24 logged traps, one by one

| frame | state | box | m2 | layout | s2 | s3 | s23 | mask checks |
|---|---|---|---|---|---|---|---|---|
| lampmid3_bathtile_clutter_01 | nothing | [516, 102, 551, 134] | 0.02 | 0.71 | kept | kept | kept | removes |
| lampmid3_bathtile_clutter_01 | nothing | [529, 100, 557, 127] | 0.10 | 0.13 | kept | layout | kept | removes |
| lampmid3_bathtile_core_01 | second | [218, 104, 256, 145] | 0.09 | 0.15 | kept | layout | kept | keeps |
| lampmid3_bathtile_neg_02 | nothing | [529, 105, 569, 142] | -0.25 | 0.28 | outline_at_decoy | kept | soft | removes |
| lampmid3_bathtile_occl_02 | nothing | [529, 113, 574, 157] | 0.17 | 0.38 | kept | kept | kept | removes |
| lampmid3_glass_occl_02 | nothing | [577, 117, 636, 167] | -0.06 | 0.02 | outline_at_decoy | layout | soft | removes |
| lampmid6_bathtile_neg_02 | nothing | [527, 117, 578, 160] | 0.34 | 0.65 | kept | kept | kept | removes |
| lampmid6_bathtile_occl_02 | nothing | [369, 102, 399, 132] | -0.06 | 0.00 | outline_at_decoy | layout | soft | keeps |
| lampmid6_bathtile_occl_02 | nothing | [526, 112, 579, 160] | 0.21 | 0.69 | kept | kept | kept | removes |
| lampmid6_glass_clutter_01 | nothing | [554, 117, 604, 171] | 0.01 | 0.81 | kept | kept | kept | removes |
| lampwarm6_bathtile_core_01 | nothing | [465, 101, 495, 134] | -0.29 | 0.63 | outline_at_decoy | kept | soft | removes |
| lampwarm6_bathtile_clutter_01 | wrong_color | [294, 117, 340, 166] | 0.27 | 0.92 | kept | kept | kept | keeps |
| lampwarm6_bathtile_neg_02 | nothing | [305, 95, 332, 121] | -0.00 | 0.52 | outline_at_decoy | kept | kept | removes |
| lampwarm6_bathtile_neg_02 | nothing | [527, 111, 581, 160] | 0.29 | 0.55 | kept | kept | kept | removes |
| lampwarm6_bathtile_neg_02 | nothing | [544, 100, 576, 135] | -0.27 | 0.42 | outline_at_decoy | kept | soft | removes |
| lampwarm6_bathtile_occl_02 | nothing | [165, 91, 182, 107] | 0.08 | 0.00 | kept | layout | soft | removes |
| lampwarm6_bathtile_occl_02 | nothing | [172, 95, 195, 118] | 0.23 | 0.37 | kept | kept | kept | removes |
| lampwarm6_bathtile_occl_02 | nothing | [298, 105, 327, 133] | -0.17 | 0.19 | outline_at_decoy | layout | soft | removes |
| lampwarm6_bathtile_occl_02 | nothing | [299, 96, 321, 121] | 0.30 | 0.62 | kept | kept | kept | removes |
| lampwarm6_bathtile_occl_02 | nothing | [310, 98, 336, 126] | -0.03 | 0.34 | outline_at_decoy | kept | soft | removes |
| lampwarm6_bathtile_occl_02 | nothing | [527, 111, 580, 161] | 0.36 | 0.46 | kept | kept | kept | removes |
| lampwarm6_glass_clutter_01 | nothing | [555, 117, 605, 172] | 0.01 | 0.69 | kept | kept | kept | removes |
| lampwarm6_ottoman_touch_01 | wrong_color | [298, 131, 357, 184] | -0.28 | 0.28 | outline_at_decoy | kept | soft | keeps |
| overheaddim_palewood_core_01 | nothing | [235, 273, 564, 480] | -0.04 | - | outline_at_decoy | kept | kept | removes |

## Rank 3: around and inside (medians)

| group | n | sides above top (min L, R) | sides below base | top margin | ring left / right / above / below | crossing | stripe borders (min) | hw | agree | reach (max L, R) | layout |
|---|---|---|---|---|---|---|---|---|---|---|---|
| barrels alone | 177 | 0.08 | 0.04 | -0.02 | 0.53 / 0.51 / 0.48 / 0.48 | 0.83 | 0.83 | 0.97 | 0.04 | 0.90 | 0.89 |
| barrels in front of or beside barrels | 175 | 0.04 | 0.06 | -0.07 | 0.53 / 0.53 / 0.50 / 0.48 | 0.83 | 0.77 | 0.97 | 0.05 | 0.86 | 0.88 |
| barrels half-hidden | 90 | 0.15 | 0.09 | -0.20 | 0.44 / 0.54 / 0.40 / 0.47 | 0.90 | 0.51 | 0.95 | 0.70 | 0.82 | 0.72 |
| the 24 logged traps | 24 | 0.16 | 0.15 | -0.19 | 0.59 / 0.19 / 0.43 / 0.81 | 1.00 | 0.23 | 1.51 | 0.39 | 0.17 | 0.42 |
| proposer false boxes: jar | 52 | 0.25 | 0.11 | -0.59 | 0.13 / 0.80 / 0.55 / 0.24 | 1.00 | 0.36 | 0.82 | 0.44 | 0.89 | 0.62 |
| proposer false boxes: lozenges | 21 | 0.05 | 0.11 | 0.15 | 0.23 / 0.26 / 0.31 / 0.95 | 0.57 | 0.58 | 1.22 | 0.17 | 0.56 | 0.78 |
| proposer false boxes: other | 4 | 0.14 | 0.16 | -0.01 | 0.80 / 0.56 / 0.68 / 0.70 | 1.00 | 0.21 | 1.39 | 16.25 | 0.62 | 0.34 |
| proposer false boxes: pin_by_barrel | 6 | 0.75 | 0.22 | -0.37 | 0.04 / 0.65 / 0.01 / 0.07 | 0.80 | 0.08 | 1.23 | 0.30 | 1.00 | 0.64 |
| proposer false boxes: tin | 27 | 0.11 | 0.11 | -0.24 | 0.11 / 0.85 / 0.05 / 0.08 | 0.86 | 0.65 | 1.15 | 0.15 | 1.00 | 0.91 |
| proposer boxes on a barrel | 358 | 0.15 | 0.12 | -0.04 | 0.51 / 0.55 / 0.47 / 0.31 | 0.73 | 0.48 | 0.99 | 0.15 | 0.78 | 0.79 |

## Flips under the six noise seeds

A proposer box is followed over the clean run and seeds 1-6 (same base, frame, color, IoU over 0.5). It flips when a check keeps it in some runs and removes it in others.

| boxes | followed in 2 runs or more | s2 flips | s3 flips | s23 flips |
|---|---|---|---|---|
| half | 72 | 35 | 8 | 14 |
| patch | 13 | 2 | 1 | 2 |

## Second question: the checks on every box of today (clean, in scope)

- **s2** removes 32 of 379 boxes on a barrel (26 strict hits), and 5 of 13 boxes off a barrel. By source: contrast 8, det1 11, det2 12, det3 1
- **s3** removes 32 of 379 boxes on a barrel (30 strict hits), and 7 of 13 boxes off a barrel. By source: contrast 9, det1 18, det2 4, det3 1
- **s23** removes 34 of 379 boxes on a barrel (29 strict hits), and 4 of 13 boxes off a barrel. By source: contrast 12, det1 15, det2 6, det3 1
