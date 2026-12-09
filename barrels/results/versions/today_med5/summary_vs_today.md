# today_med5 against today

today + each pixel reads the middle value of its last 5 frames (still camera) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 168.08 | +0.00 | 0 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 174.16 | +1.37 | 11 / 13 | 4.24 -> 7.81 | 0 | 0.2 -> 2.0 |
| noise seed 2 | FAIL | 171.8 -> 169.66 | -2.14 | 8 / 7 | 6.01 -> 5.09 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 172.43 -> 169.33 | -3.11 | 5 / 11 | 4.19 -> 4.19 | 0 | 0.4 -> 0.0 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 170.86 | -1.42 | 7 / 13 | 5.44 -> 4.42 | 0 | 0.4 -> 0.0 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 170.41 | +2.17 | 11 / 7 | 4.98 -> 5.44 | 0 | 0.4 -> 1.0 |
| noise seed 6 | FAIL | 173.41 -> 170.66 | -2.75 | 7 / 9 | 6.16 -> 5.81 | 0 | 1.4 -> 1.2 |

Noise seeds: change -3.11 to +2.17, mean -0.98; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'FAIL'].

| place | today | today_med5 |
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
| today_med5 | 37 | 381 | 0.0971 | 62 | 13 | 58 | 364.73 | 14.82 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_med5 | 37 | 381 | 0.0971 | 62 | 13 | 58 | 364.73 | 14.82 | 0 |
