# R1_hystB against R1

R1 + pixel hysteresis, centred: seeds 1 noise unit inside the limits; up to 1 unit outside counts when joined to a seed (R2 mask, 2026-12-09)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 186.64 | +8.97 | 18 / 8 | 3.72 -> 7.86 | 0 | 0.0 -> 1.8 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 183.83 | +4.94 | 14 / 4 | 4.94 -> 8.99 | 0 | 0.2 -> 1.6 |
| noise seed 2 | PASS | 177.56 -> 184.28 | +6.72 | 13 / 6 | 7.37 -> 11.6 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 186.39 | +3.36 | 11 / 6 | 5.14 -> 8.82 | 0 | 0.4 -> 2.6 |
| noise seed 4 | PASS | 179.53 -> 186.08 | +6.56 | 13 / 2 | 6.76 -> 7.46 | 0 | 0.6 -> 1.4 |
| noise seed 5 | PASS | 173.31 -> 186.75 | +13.44 | 21 / 1 | 5.23 -> 9.51 | 0 | 0.4 -> 2.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 185.64 | +5.61 | 14 / 9 | 7.82 -> 9.09 | 0 | 2.4 -> 2.4 |

Noise seeds: change +3.36 to +13.44, mean +6.77; verdicts ['NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1_hystB |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 16.0 |
| home_wooddesk | 9.67 | 9.89 |
| home_bathtile | 14.25 | 13.75 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.0 |
| uc_palewood | 13.0 | 12.0 |
| abp_white | 27.0 | 28.0 |
| home_black | 12.0 | 20.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.

## Flicker on still frames (brightness 1 left out)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_hystB | 41 | 412 | 0.0995 | 67 | 30 | 42 | 394.91 | 27.27 | 0 |

## Flicker on still frames (every train frame)

| | flickering barrels | ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| R1 | 45 | 406 | 0.1108 | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| R1_hystB | 41 | 412 | 0.0995 | 67 | 30 | 42 | 394.91 | 27.27 | 0 |
