# today_rc25 against today

today + robust side columns: a body column counts with at least 0.25 of the typical column (x_robust_cols; R2 switches, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 167.33 | -0.75 | 1 / 1 | 3.02 -> 3.91 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 171.79 | -1.00 | 1 / 2 | 4.24 -> 5.24 | 0 | 0.2 -> 0.2 |
| noise seed 2 | FAIL | 171.8 -> 168.55 | -3.25 | 0 / 4 | 6.01 -> 6.01 | 0 | 0.4 -> 0.4 |
| noise seed 3 | FAIL | 172.43 -> 167.43 | -5.00 | 0 / 5 | 4.19 -> 4.31 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 172.27 -> 169.27 | -3.00 | 0 / 3 | 5.44 -> 4.94 | 0 | 0.4 -> 0.4 |
| noise seed 5 | FAIL | 168.24 -> 165.24 | -3.00 | 0 / 3 | 4.98 -> 4.78 | 0 | 0.4 -> 0.4 |
| noise seed 6 | FAIL | 173.41 -> 171.41 | -2.00 | 0 / 2 | 6.16 -> 6.09 | 0 | 1.4 -> 1.4 |

Noise seeds: change -5.00 to -1.00, mean -2.88; verdicts ['NO CLEAR DIFFERENCE', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | today | today_rc25 |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 8.78 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 4.0 |

Reason: no count moved by more than a change that means nothing moves it.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: ABPWHITE, BLACK; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_rc25 | 59 | 388 | 0.1521 | 102 | 21 | 84 | 365.0 | 16.36 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_rc25 | 59 | 388 | 0.1521 | 102 | 21 | 84 | 365.0 | 16.36 | 0 |
