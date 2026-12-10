# today_hystB against today

today + pixel hysteresis, centred: seeds 1 noise unit inside the limits; up to 1 unit outside counts when joined to a seed (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 173.16 | +5.08 | 17 / 10 | 3.02 -> 7.43 | 0 | 0.0 -> 1.6 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 171.61 | -1.19 | 7 / 8 | 4.24 -> 8.16 | 0 | 0.2 -> 1.6 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 174.36 | +2.56 | 12 / 5 | 6.01 -> 9.66 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 174.41 | +1.98 | 10 / 9 | 4.19 -> 7.41 | 0 | 0.4 -> 2.6 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 172.77 | +0.49 | 12 / 8 | 5.44 -> 6.73 | 0 | 0.4 -> 1.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 171.47 | +3.23 | 17 / 6 | 4.98 -> 9.14 | 0 | 0.4 -> 2.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 172.54 | -0.87 | 10 / 9 | 6.16 -> 7.89 | 0 | 1.4 -> 2.4 |

Noise seeds: change -1.19 to +3.23, mean +1.03; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | today | today_hystB |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.11 |
| home_bathtile | 13.5 | 12.75 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 8.5 |
| uc_palewood | 13.0 | 12.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 5.0 | 10.0 |

Reason: no count moved by more than a change that means nothing moves it.

## The never-regress gate

exit code 0: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. Lower inside the margin: GLASS, PALEWOOD, BATHROOM, BLACK, boxes on empty frames with clutter; read the lists above.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_hystB | 53 | 393 | 0.1349 | 89 | 21 | 64 | 371.82 | 21.91 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 | 391 | 0.1535 | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| today_hystB | 53 | 393 | 0.1349 | 89 | 21 | 64 | 371.82 | 21.91 | 0 |
