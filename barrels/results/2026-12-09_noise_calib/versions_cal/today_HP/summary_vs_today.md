# today_HP against today

today + the half pass; only a stripe seen in part (its run under 0.7 W): the R4 candidate

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 173.16 | +5.08 | 16 / 0 | 3.02 -> 3.82 | 0 | 0.0 -> 0.4 |
| noise seed 1 | NO CLEAR DIFFERENCE | 166.87 -> 171.48 | +4.61 | 16 / 0 | 7.19 -> 9.41 | 0 | 1.4 -> 2.05 |
| noise seed 2 | NO CLEAR DIFFERENCE | 170.7 -> 175.64 | +4.94 | 16 / 0 | 5.82 -> 7.22 | 0 | 0.2 -> 0.6 |
| noise seed 3 | PASS | 169.9 -> 175.37 | +5.47 | 14 / 0 | 7.48 -> 9.1 | 0 | 1.2 -> 1.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 164.71 -> 168.54 | +3.83 | 14 / 0 | 8.54 -> 10.19 | 0 | 0.45 -> 1.65 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.71 -> 173.18 | +4.47 | 13 / 0 | 7.94 -> 9.19 | 0 | 2.2 -> 3.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 168.84 -> 173.31 | +4.47 | 16 / 0 | 6.81 -> 8.37 | 0 | 0.4 -> 0.6 |

Noise seeds: change +3.83 to +5.47, mean +4.63; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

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

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (edge moves, stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| today_HP | 308 | 111 | 419 | 0.2649 | 194 | 424 | 50 | 35 | 415 | 71 | 409 | 377.8182 | 20.9091 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 297 | 109 | 406 | 0.2685 | 175 | 404 | 36 | 32 | 397 | 61 | 391 | 363.0909 | 17.6364 | 0 |
| today_HP | 308 | 111 | 419 | 0.2649 | 194 | 424 | 53 | 35 | 415 | 71 | 409 | 377.8182 | 21.7273 | 0 |
