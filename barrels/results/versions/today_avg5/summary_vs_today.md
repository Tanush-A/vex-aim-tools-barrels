# today_avg5 against today

today + each pixel reads the mean of its last 5 frames (still camera, still scene) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 168.08 | +0.00 | 0 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 |
| noise seed 1 | FAIL | 172.79 -> 168.41 | -4.38 | 9 / 16 | 4.24 -> 4.61 | 0 | 0.2 -> 0.2 |
| noise seed 2 | FAIL | 171.8 -> 170.33 | -1.47 | 9 / 10 | 6.01 -> 5.06 | 0 | 0.4 -> 1.0 |
| noise seed 3 | FAIL | 172.43 -> 170.13 | -2.31 | 7 / 13 | 4.19 -> 3.86 | 0 | 0.4 -> 0.0 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 170.11 | -2.17 | 9 / 15 | 5.44 -> 5.36 | 0 | 0.4 -> 0.0 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 169.19 | +0.95 | 11 / 10 | 4.98 -> 7.94 | 0 | 0.4 -> 2.2 |
| noise seed 6 | FAIL | 173.41 -> 167.55 | -5.86 | 7 / 13 | 6.16 -> 3.16 | 0 | 1.4 -> 0.0 |

Noise seeds: change -5.86 to +0.95, mean -2.54; verdicts ['FAIL', 'FAIL', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL'].

| place | today | today_avg5 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 8.78 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 5.0 |

Reason: no count moved by more than a change that means nothing moves it.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_avg5 | 33 | 381 | 0.0866 | 60 | 18 | 52 | 364.82 | 15.36 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_avg5 | 33 | 381 | 0.0866 | 60 | 18 | 52 | 364.82 | 15.36 | 0 |
