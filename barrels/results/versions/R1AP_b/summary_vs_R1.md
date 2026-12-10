# R1AP_b against R1

R1 + add-only pass 1: the color patches on the original picture; + add-only pass 2: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 188.33 | +10.67 | 27 / 0 | 3.72 -> 5.23 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 178.89 -> 190.17 | +11.28 | 27 / 0 | 4.94 -> 6.61 | 0 | 0.2 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 182.47 | +4.92 | 19 / 0 | 7.37 -> 11.63 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 187.03 | +4.00 | 23 / 0 | 5.14 -> 7.52 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 179.53 -> 188.92 | +9.39 | 26 / 0 | 6.76 -> 10.31 | 0 | 0.6 -> 2.8 |
| noise seed 5 | PASS | 173.31 -> 182.83 | +9.53 | 26 / 0 | 5.23 -> 7.09 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 180.03 -> 188.67 | +8.64 | 26 / 0 | 7.82 -> 10.17 | 0 | 2.4 -> 3.6 |

Noise seeds: change +4.00 to +11.28, mean +7.96; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'PASS'].

| place | R1 | R1AP_b |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 11.33 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 20.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
