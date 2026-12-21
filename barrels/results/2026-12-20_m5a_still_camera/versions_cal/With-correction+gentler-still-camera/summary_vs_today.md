# With-correction+gentler-still-camera against today

With-correction with a gentler still camera: a pixel is painted when two of the three copies paint it, each read on its own, and the memory keeps a pixel only where it touches such paint (M5a, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 192.61 | +24.53 | 69 / 5 | 3.02 -> 2.72 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 166.87 -> 190.06 | +23.18 | 69 / 4 | 7.19 -> 5.68 | 0 | 1.4 -> 0.2 |
| noise seed 2 | FAIL | 170.7 -> 190.25 | +19.55 | 67 / 9 | 5.82 -> 10.42 | 0 | 0.2 -> 4.05 |
| noise seed 3 | FAIL | 169.9 -> 189.86 | +19.96 | 67 / 7 | 7.48 -> 8.87 | 0 | 1.2 -> 6.0 |
| noise seed 4 | FAIL | 164.71 -> 189.52 | +24.82 | 76 / 6 | 8.54 -> 11.87 | 0 | 0.45 -> 5.6 |
| noise seed 5 | PASS | 168.71 -> 191.27 | +22.56 | 64 / 6 | 7.94 -> 7.21 | 0 | 2.2 -> 4.4 |
| noise seed 6 | PASS | 168.84 -> 192.61 | +23.77 | 74 / 7 | 6.81 -> 7.42 | 0 | 0.4 -> 0.65 |

Noise seeds: change +19.55 to +24.82, mean +22.31; verdicts ['PASS', 'FAIL', 'FAIL', 'FAIL', 'PASS', 'PASS'].

| place | today | With-correction+gentler-still-camera |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 12.11 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 11.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 22.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, OTTOMAN, boxes on empty frames with clutter; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| With-correction+gentler-still-camera | 383 | 59 | 442 | 0.1335 | 104 | 443 | 35 | 14 | 442 | 42 | 441 | 420.9091 | 18.0 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| With-correction+gentler-still-camera | 384 | 62 | 446 | 0.139 | 105 | 448 | 36 | 15 | 444 | 42 | 443 | 422.3636 | 18.0909 | 0 |
