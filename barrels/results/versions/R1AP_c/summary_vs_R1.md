# R1AP_c against R1

R1 with the color patches in the BASE pass (not add-only) + add-only pass: corrected picture (K) with the patches

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 188.06 | +10.39 | 32 / 5 | 3.72 -> 4.92 | 0 | 0.0 -> 0.45 |
| noise seed 1 | PASS | 178.89 -> 189.19 | +10.30 | 32 / 5 | 4.94 -> 6.29 | 0 | 0.2 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 181.13 | +3.58 | 23 / 6 | 7.37 -> 11.52 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 184.55 | +1.52 | 27 / 7 | 5.14 -> 7.41 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 179.53 -> 187.78 | +8.25 | 30 / 5 | 6.76 -> 9.99 | 0 | 0.6 -> 2.8 |
| noise seed 5 | PASS | 173.31 -> 181.69 | +8.39 | 31 / 6 | 5.23 -> 6.98 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 180.03 -> 187.33 | +7.30 | 30 / 6 | 7.82 -> 10.06 | 0 | 2.4 -> 3.6 |

Noise seeds: change +1.52 to +10.30, mean +6.56; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS', 'PASS'].

| place | R1 | R1AP_c |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 11.56 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 20.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
