# today_med3stick against today

today + each pixel reads the middle value of its last 3 frames (still camera); and a painted pixel stays painted until its reading is 2 noise units outside a limit (hysteresis in time; the first frame is today's mask) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 168.08 | +0.00 | 0 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 173.6 | +0.81 | 6 / 11 | 4.24 -> 4.53 | 0 | 0.2 -> 0.4 |
| noise seed 2 | FAIL | 171.8 -> 169.87 | -1.93 | 7 / 8 | 6.01 -> 5.98 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 176.47 | +4.03 | 12 / 3 | 4.19 -> 4.73 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 172.08 | -0.19 | 8 / 11 | 5.44 -> 6.36 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 171.54 | +3.31 | 11 / 1 | 4.98 -> 6.09 | 0 | 0.4 -> 1.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 173.66 | +0.24 | 9 / 6 | 6.16 -> 7.14 | 0 | 1.4 -> 1.4 |

Noise seeds: change -1.93 to +4.03, mean +1.05; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | today_med3stick |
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
| today_med3stick | 39 | 387 | 0.1008 | 65 | 15 | 50 | 371.45 | 18.45 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_med3stick | 39 | 387 | 0.1008 | 65 | 15 | 50 | 371.45 | 18.45 | 0 |
