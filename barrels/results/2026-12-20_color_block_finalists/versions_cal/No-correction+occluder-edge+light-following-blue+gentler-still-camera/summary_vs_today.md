# No-correction+occluder-edge+light-following-blue+gentler-still-camera against today

the No-correction finalist of the color block with the gentler still camera (M5a): a pixel is painted when two of the three copies paint it, and the memory keeps a pixel only where it touches such paint (2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 188.44 | +20.37 | 54 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 191.56 | +24.68 | 58 / 4 | 7.19 -> 5.93 | 0 | 1.4 -> 0.2 |
| noise seed 2 | PASS | 170.7 -> 188.49 | +17.79 | 53 / 5 | 5.82 -> 7.59 | 0 | 0.2 -> 1.6 |
| noise seed 3 | PASS | 169.9 -> 188.77 | +18.87 | 56 / 8 | 7.48 -> 7.44 | 0 | 1.2 -> 2.0 |
| noise seed 4 | PASS | 164.71 -> 188.63 | +23.93 | 62 / 3 | 8.54 -> 7.86 | 0 | 0.45 -> 1.0 |
| noise seed 5 | PASS | 168.71 -> 190.91 | +22.20 | 55 / 7 | 7.94 -> 7.98 | 0 | 2.2 -> 2.4 |
| noise seed 6 | PASS | 168.84 -> 192.31 | +23.47 | 63 / 3 | 6.81 -> 10.76 | 0 | 0.4 -> 0.4 |

Noise seeds: change +17.79 to +24.68, mean +21.82; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | No-correction+occluder-edge+light-following-blue+gentler-still-camera |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.44 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 5.0 | 18.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM; read the lists above. | FLICKER: PASS. No measure is worse than the baseline by more than its margin. Worse inside the margin: stray boxes that come and go.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| No-correction+occluder-edge+light-following-blue+gentler-still-camera | 383 | 51 | 434 | 0.1175 | 83 | 439 | 41 | 18 | 434 | 38 | 434 | 413.2727 | 20.3636 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| No-correction+occluder-edge+light-following-blue+gentler-still-camera | 383 | 51 | 434 | 0.1175 | 83 | 439 | 41 | 18 | 434 | 38 | 434 | 413.2727 | 20.3636 | 0 |
