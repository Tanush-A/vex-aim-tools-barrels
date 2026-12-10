# R3_today against today

today + the cutout: wider colors inside a stripe's outline + no stripe join across two outlines (R3, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 167.27 | -0.81 | 10 / 14 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 174.01 | +1.22 | 9 / 12 | 4.24 -> 4.22 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 172.77 | +0.97 | 14 / 15 | 6.01 -> 5.37 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 172.29 | -0.14 | 9 / 15 | 4.19 -> 5.39 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 173.6 | +1.33 | 10 / 12 | 5.44 -> 5.03 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 168.82 | +0.58 | 13 / 15 | 4.98 -> 5.27 | 0 | 0.4 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 172.41 | -1.01 | 8 / 15 | 6.16 -> 5.71 | 0 | 1.4 -> 1.4 |

Noise seeds: change -1.01 to +1.33, mean +0.49; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | R3_today |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 8.67 |
| home_bathtile | 13.5 | 12.5 |
| home_glass | 14.8 | 14.6 |
| home_ottoman | 8.0 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 5.0 |

Reason: no count moved by more than a change that means nothing moves it.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: GLASS, BATHROOM, WOODDESK; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3_today | 65 | 392 | 0.1658 | 104 | 19 | 59 | 364.82 | 15.91 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| R3_today | 65 | 392 | 0.1658 | 104 | 19 | 59 | 364.82 | 15.91 | 0 |
