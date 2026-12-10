# today_med3 against today

today + each pixel reads the middle value of its last 3 frames (still camera) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 168.08 | +0.00 | 0 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 170.77 | -2.02 | 7 / 13 | 4.24 -> 5.99 | 0 | 0.2 -> 0.6 |
| noise seed 2 | FAIL | 171.8 -> 168.37 | -3.43 | 7 / 8 | 6.01 -> 5.14 | 0 | 0.4 -> 1.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 170.33 | -2.11 | 7 / 12 | 4.19 -> 6.96 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 172.27 -> 167.08 | -5.19 | 5 / 13 | 5.44 -> 5.71 | 0 | 0.4 -> 1.2 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 169.47 | +1.23 | 10 / 9 | 4.98 -> 5.56 | 0 | 0.4 -> 0.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 170.68 | -2.73 | 6 / 7 | 6.16 -> 2.49 | 0 | 1.4 -> 0.0 |

Noise seeds: change -5.19 to +1.23, mean -2.38; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | today_med3 |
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
| today_med3 | 40 | 383 | 0.1044 | 77 | 14 | 69 | 366.55 | 15.36 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_med3 | 40 | 383 | 0.1044 | 77 | 14 | 69 | 366.55 | 15.36 | 0 |
