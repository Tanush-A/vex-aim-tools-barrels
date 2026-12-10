# R1_med3stick against R1

R1 + each pixel reads the middle value of its last 3 frames (still camera); and a painted pixel stays painted until its reading is 2 noise units outside a limit (hysteresis in time; the first frame is today's mask) (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 177.67 | +0.00 | 0 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 182.69 | +3.81 | 7 / 6 | 4.94 -> 6.03 | 0 | 0.2 -> 0.4 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 180.33 | +2.77 | 10 / 7 | 7.37 -> 7.28 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 185.0 | +1.97 | 8 / 5 | 5.14 -> 5.98 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 182.81 | +3.28 | 5 / 5 | 6.76 -> 7.11 | 0 | 0.6 -> 0.4 |
| noise seed 5 | PASS | 173.31 -> 180.86 | +7.56 | 15 / 0 | 5.23 -> 7.84 | 0 | 0.4 -> 2.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 180.75 | +0.72 | 9 / 8 | 7.82 -> 9.16 | 0 | 2.4 -> 2.4 |

Noise seeds: change +0.72 to +7.56, mean +3.35; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_med3stick |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 9.67 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 12.0 |

Reason: no count moved by more than a change that means nothing moves it.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_med3stick | 28 | 404 | 0.0693 | 44 | 20 | 37 | 392.82 | 23.27 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_med3stick | 28 | 404 | 0.0693 | 44 | 20 | 37 | 392.82 | 23.27 | 0 |
