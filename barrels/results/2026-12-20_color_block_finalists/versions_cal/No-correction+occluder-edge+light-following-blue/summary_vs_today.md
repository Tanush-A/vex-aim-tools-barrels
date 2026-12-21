# No-correction+occluder-edge+light-following-blue against today

No-correction + the occluder's edge read from the photo for a half-hidden barrel (M4) + blue limits that follow the light, as an add-only pass (M1b): the No-correction finalist of the color block (2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 188.44 | +20.37 | 54 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 192.58 | +25.71 | 58 / 4 | 7.19 -> 9.47 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 189.61 | +18.91 | 56 / 6 | 5.82 -> 9.28 | 0 | 0.2 -> 2.4 |
| noise seed 3 | PASS | 169.9 -> 190.27 | +20.37 | 57 / 9 | 7.48 -> 9.89 | 0 | 1.2 -> 3.4 |
| noise seed 4 | FAIL | 164.71 -> 187.72 | +23.02 | 64 / 6 | 8.54 -> 9.28 | 0 | 0.45 -> 1.0 |
| noise seed 5 | PASS | 168.71 -> 191.02 | +22.31 | 55 / 6 | 7.94 -> 10.03 | 0 | 2.2 -> 2.4 |
| noise seed 6 | PASS | 168.84 -> 193.97 | +25.13 | 63 / 4 | 6.81 -> 10.89 | 0 | 0.4 -> 2.4 |

Noise seeds: change +18.91 to +25.71, mean +22.58; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | No-correction+occluder-edge+light-following-blue |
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
| No-correction+occluder-edge+light-following-blue | 380 | 54 | 434 | 0.1244 | 75 | 444 | 45 | 18 | 440 | 37 | 437 | 413.7273 | 25.0909 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| No-correction+occluder-edge+light-following-blue | 380 | 54 | 434 | 0.1244 | 75 | 444 | 45 | 18 | 440 | 37 | 437 | 413.7273 | 25.0909 | 0 |
