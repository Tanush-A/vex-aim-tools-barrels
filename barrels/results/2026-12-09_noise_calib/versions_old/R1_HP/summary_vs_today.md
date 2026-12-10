# R1_HP against today

R1 + the half pass; only a stripe seen in part (its run under 0.7 W): the R4 candidate

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 181.67 | +13.59 | 33 / 1 | 3.02 -> 4.32 | 0 | 0.0 -> 0.4 |
| noise seed 1 | PASS | 172.79 -> 183.89 | +11.09 | 28 / 2 | 4.24 -> 6.54 | 0 | 0.2 -> 0.6 |
| noise seed 2 | PASS | 171.8 -> 181.56 | +9.76 | 28 / 1 | 6.01 -> 7.77 | 0 | 0.4 -> 0.6 |
| noise seed 3 | PASS | 172.43 -> 185.78 | +13.34 | 30 / 1 | 4.19 -> 5.34 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 172.27 -> 181.03 | +8.76 | 27 / 1 | 5.44 -> 6.76 | 0 | 0.4 -> 0.6 |
| noise seed 5 | PASS | 168.24 -> 177.31 | +9.07 | 27 / 2 | 4.98 -> 6.83 | 0 | 0.4 -> 0.8 |
| noise seed 6 | PASS | 173.41 -> 182.78 | +9.37 | 27 / 1 | 6.16 -> 8.22 | 0 | 1.4 -> 2.6 |

Noise seeds: change +8.76 to +13.34, mean +10.23; verdicts ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS'].

| place | today | R1_HP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.67 |
| home_bathtile | 13.5 | 14.75 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 14.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## The never-regress gate

exit code 1: RESULT: PASS. No protected set is worse than the baseline by more than its margin, and no clean empty frame gained a box. (the counts; the flicker clause follows) Lower inside the margin: GLASS, BATHROOM, boxes on empty frames with clutter; read the lists above. | FLICKER: FAIL. Flicker on still frames worse by more than its margin (stray boxes that come and go).

## Flicker on still frames (brightness 1 left out)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| R1_HP | 366 | 51 | 417 | 0.1223 | 82 | 423 | 43 | 11 | 415 | 31 | 414 | 395.0 | 23.4545 | 0 |

## Flicker on still frames (every train frame)

| | steady barrels | flickering | ever found | share | barrels with an edge moving over 10 % | of | stray boxes that come and go | shown box goes on or off | of | shown box jumps | of | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 331 | 60 | 391 | 0.1535 | 107 | 399 | 22 | 11 | 390 | 45 | 388 | 367.9091 | 16.7273 | 0 |
| R1_HP | 366 | 51 | 417 | 0.1223 | 82 | 423 | 43 | 11 | 415 | 31 | 414 | 395.0 | 23.4545 | 0 |
