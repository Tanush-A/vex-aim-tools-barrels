# today_HP against today

today + the half pass; only a stripe seen in part (its run under 0.7 W): the R4 candidate

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 173.16 | +5.08 | 16 / 0 | 3.02 -> 3.82 | 0 | 0.0 -> 0.4 |
| noise seed 1 | PASS | 172.79 -> 178.77 | +5.97 | 16 / 0 | 4.24 -> 6.04 | 0 | 0.2 -> 0.6 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 177.02 | +5.22 | 16 / 0 | 6.01 -> 6.41 | 0 | 0.4 -> 0.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 176.41 | +3.97 | 14 / 0 | 4.19 -> 4.59 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 174.99 | +2.72 | 12 / 0 | 5.44 -> 5.44 | 0 | 0.4 -> 0.4 |
| noise seed 5 | PASS | 168.24 -> 173.96 | +5.72 | 15 / 0 | 4.98 -> 6.58 | 0 | 0.4 -> 0.8 |
| noise seed 6 | NO CLEAR DIFFERENCE | 173.41 -> 178.13 | +4.72 | 14 / 0 | 6.16 -> 6.56 | 0 | 1.4 -> 1.6 |

Noise seeds: change +2.72 to +5.97, mean +4.72; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | today | today_HP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.11 |
| home_bathtile | 13.5 | 14.75 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 9.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 7.0 |

Reason: no count moved by more than a change that means nothing moves it.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (shown jumps).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| today_HP | 341 | 67 | 408 | 0.1642 | 118 | 416 | 28 | 11 | 408 | 50 | 404 | 382.5455 | 19.1818 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| today_HP | 341 | 67 | 408 | 0.1642 | 118 | 416 | 28 | 11 | 408 | 50 | 404 | 382.5455 | 19.1818 | 0 |
