# R1W against R1

REFERENCE: R1 on the corrected picture, color step, stage 11 and stage 12 (mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 184.47 | +6.81 | 34 / 11 | 3.72 -> 4.64 | 0 | 0.0 -> 1.2 |
| noise seed 1 | PASS | 178.89 -> 187.28 | +8.39 | 38 / 7 | 4.94 -> 5.47 | 0 | 0.2 -> 1.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 180.97 | +3.42 | 33 / 14 | 7.37 -> 7.66 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 184.53 | +1.50 | 34 / 12 | 5.14 -> 5.96 | 0 | 0.4 -> 1.2 |
| noise seed 4 | PASS | 179.53 -> 185.81 | +6.28 | 35 / 13 | 6.76 -> 6.38 | 0 | 0.6 -> 2.6 |
| noise seed 5 | PASS | 173.31 -> 183.67 | +10.36 | 41 / 7 | 5.23 -> 5.4 | 0 | 0.4 -> 1.2 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 180.28 | +0.25 | 35 / 15 | 7.82 -> 6.22 | 0 | 2.4 -> 2.6 |

Noise seeds: change +0.25 to +10.36, mean +5.03; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1W |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 11.22 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 10.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
