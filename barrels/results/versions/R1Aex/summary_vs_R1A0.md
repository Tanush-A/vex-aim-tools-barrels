# R1Aex against R1A0

R1 + add-only pass of R1 on the picture with the exposure gain only (first half of the correction; whole pass, as mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 180.5 -> 179.61 | -0.89 | 9 / 6 | 6.32 -> 4.61 | 0 | 0.6 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 179.11 -> 180.86 | +1.75 | 8 / 1 | 6.14 -> 6.19 | 0 | 0.4 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.78 -> 179.97 | +2.19 | 12 / 1 | 8.18 -> 8.62 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 183.03 -> 185.36 | +2.33 | 11 / 0 | 10.58 -> 6.37 | 0 | 1.6 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 181.0 -> 181.25 | +0.25 | 8 / 4 | 7.32 -> 7.76 | 0 | 0.6 -> 0.6 |
| noise seed 5 | FAIL | 177.31 -> 175.03 | -2.28 | 8 / 4 | 8.49 -> 6.12 | 0 | 2.6 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 181.25 -> 182.0 | +0.75 | 8 / 2 | 9.77 -> 8.93 | 0 | 2.6 -> 2.4 |

Noise seeds: change -2.28 to +2.33, mean +0.83; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE'].

| place | R1A0 | R1Aex |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.0 | 10.11 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 14.0 | 12.0 |

Reason: worse than the baseline by more than the noise in: found at home_black.
