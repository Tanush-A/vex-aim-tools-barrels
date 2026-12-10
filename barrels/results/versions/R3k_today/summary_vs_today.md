# R3k_today against today

today + the cutout, part b only, fixed: no stripe join across the boundary between two ADJACENT outlines of one color, for that color only (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 168.8 | +0.72 | 4 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 172.79 | +0.00 | 0 / 0 | 4.24 -> 4.24 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 172.27 | +0.47 | 3 / 0 | 6.01 -> 6.01 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 172.54 | +0.11 | 1 / 0 | 4.19 -> 4.19 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 172.49 | +0.22 | 2 / 0 | 5.44 -> 5.44 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 168.71 | +0.47 | 3 / 0 | 4.98 -> 4.98 | 0 | 0.4 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 173.41 | +0.00 | 0 / 0 | 6.16 -> 6.16 | 0 | 1.4 -> 1.4 |

Noise seeds: change +0.00 to +0.47, mean +0.21; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | R3k_today |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.0 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.5 |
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
| R3k_today | 55 | 391 | 0.1407 | 101 | 14 | 86 | 370.09 | 16.73 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3k_today | 55 | 391 | 0.1407 | 101 | 14 | 86 | 370.09 | 16.73 | 0 |
