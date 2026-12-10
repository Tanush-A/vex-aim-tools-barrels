# C1s against R1

C1 + the still camera: median of the last 3 frames and sticky pixels (R2 med3stick) (2026-12-10)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 184.81 | +7.14 | 18 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 178.89 -> 185.72 | +6.83 | 16 / 2 | 4.94 -> 6.28 | 0 | 0.2 -> 0.4 |
| noise seed 2 | PASS | 177.56 -> 183.36 | +5.80 | 23 / 7 | 7.37 -> 6.53 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 186.56 | +3.53 | 16 / 4 | 5.14 -> 5.98 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 179.53 -> 185.69 | +6.17 | 17 / 4 | 6.76 -> 7.11 | 0 | 0.6 -> 0.4 |
| noise seed 5 | PASS | 173.31 -> 184.17 | +10.86 | 25 / 0 | 5.23 -> 7.84 | 0 | 0.4 -> 2.6 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 185.31 | +5.28 | 20 / 7 | 7.82 -> 9.41 | 0 | 2.4 -> 2.4 |

Noise seeds: change +3.53 to +10.86, mean +6.41; verdicts ['PASS', 'PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | C1s |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.56 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 17.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
