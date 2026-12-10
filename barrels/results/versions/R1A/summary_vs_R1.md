# R1A against R1

R1 + add-only correction: R1's boxes kept; R1 with the corrected color step (mode K) only adds boxes on no kept box

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 183.39 | +5.72 | 17 / 0 | 3.72 -> 5.09 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 178.89 -> 184.94 | +6.06 | 20 / 0 | 4.94 -> 6.49 | 0 | 0.2 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 180.25 | +2.69 | 15 / 0 | 7.37 -> 11.74 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 186.11 | +3.08 | 24 / 0 | 5.14 -> 7.72 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 183.69 | +4.17 | 19 / 0 | 6.76 -> 10.11 | 0 | 0.6 -> 2.8 |
| noise seed 5 | PASS | 173.31 -> 180.72 | +7.42 | 23 / 0 | 5.23 -> 7.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 184.19 | +4.17 | 19 / 0 | 7.82 -> 9.97 | 0 | 2.4 -> 3.6 |

Noise seeds: change +2.69 to +7.42, mean +4.60; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1A |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.89 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
