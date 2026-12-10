# R1Agw against R1

R1 + add-only pass of R1 on the picture with half of a gray-world white balance only (second half of the correction; whole pass, as mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 183.39 | +5.72 | 17 / 0 | 3.72 -> 5.84 | 0 | 0.0 -> 1.2 |
| noise seed 1 | NO CLEAR DIFFERENCE | 178.89 -> 184.11 | +5.22 | 18 / 0 | 4.94 -> 7.49 | 0 | 0.2 -> 1.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 179.92 | +2.36 | 12 / 0 | 7.37 -> 11.63 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 184.97 | +1.94 | 15 / 0 | 5.14 -> 8.74 | 0 | 0.4 -> 1.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 183.72 | +4.19 | 18 / 0 | 6.76 -> 9.61 | 0 | 0.6 -> 2.8 |
| noise seed 5 | PASS | 173.31 -> 180.64 | +7.33 | 21 / 0 | 5.23 -> 7.48 | 0 | 0.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 183.83 | +3.81 | 17 / 0 | 7.82 -> 9.83 | 0 | 2.4 -> 3.6 |

Noise seeds: change +1.94 to +7.33, mean +4.14; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1Agw |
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
