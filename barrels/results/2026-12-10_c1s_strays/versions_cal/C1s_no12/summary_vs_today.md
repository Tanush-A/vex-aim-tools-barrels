# C1s_no12 against today

REFERENCE ONLY: C1s without stage 12 (what stage 12 is worth to C1s, and its share of the strays) (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 179.44 | +11.37 | 34 / 1 | 3.02 -> 2.77 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 166.87 -> 181.69 | +14.82 | 42 / 9 | 7.19 -> 7.21 | 0 | 1.4 -> 1.4 |
| noise seed 2 | PASS | 170.7 -> 179.27 | +8.57 | 36 / 10 | 5.82 -> 8.28 | 0 | 0.2 -> 2.4 |
| noise seed 3 | PASS | 169.9 -> 178.52 | +8.62 | 37 / 11 | 7.48 -> 6.78 | 0 | 1.2 -> 2.4 |
| noise seed 4 | FAIL | 164.71 -> 179.08 | +14.38 | 45 / 8 | 8.54 -> 9.03 | 0 | 0.45 -> 1.0 |
| noise seed 5 | PASS | 168.71 -> 178.88 | +10.17 | 36 / 10 | 7.94 -> 9.03 | 0 | 2.2 -> 2.4 |
| noise seed 6 | PASS | 168.84 -> 181.36 | +12.52 | 42 / 9 | 6.81 -> 10.39 | 0 | 0.4 -> 2.4 |

Noise seeds: change +8.57 to +14.82, mean +11.51; verdicts ['PASS', 'PASS', 'PASS', 'FAIL', 'PASS', 'PASS'].

| place | today | C1s_no12 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.44 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 9.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 12.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) | FLICKER: PASS. No measure is worse than the baseline by more than its margin.

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1s_no12 | 362 | 52 | 414 | 0.1256 | 72 | 422 | 25 | 23 | 421 | 34 | 417 | 393.1818 | 19.4545 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| C1s_no12 | 362 | 52 | 414 | 0.1256 | 72 | 422 | 25 | 23 | 421 | 34 | 417 | 393.1818 | 19.4545 | 0 |
