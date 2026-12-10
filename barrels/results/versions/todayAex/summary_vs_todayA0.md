# todayAex against todayA0

today + add-only pass of today on the picture with the exposure gain only (first half of the correction; whole pass, as mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 171.66 -> 169.66 | -2.00 | 7 / 6 | 4.82 -> 3.79 | 0 | 0.6 -> 0.0 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.91 -> 174.41 | +1.50 | 7 / 1 | 4.64 -> 5.13 | 0 | 0.4 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 172.27 -> 173.86 | +1.58 | 9 / 1 | 6.01 -> 6.89 | 0 | 0.4 -> 0.4 |
| noise seed 3 | PASS | 172.93 -> 174.41 | +1.47 | 8 / 1 | 7.84 -> 5.31 | 0 | 1.6 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 173.24 -> 173.74 | +0.50 | 7 / 5 | 5.56 -> 6.33 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 169.24 -> 169.71 | +0.47 | 7 / 1 | 6.29 -> 5.76 | 0 | 1.6 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 175.13 -> 175.38 | +0.25 | 8 / 4 | 6.36 -> 7.16 | 0 | 1.6 -> 1.4 |

Noise seeds: change +0.25 to +1.58, mean +0.96; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | todayA0 | todayAex |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.11 | 9.11 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.25 | 9.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 8.0 | 5.0 |

Reason: worse than the baseline by more than the noise in: found at home_black.
