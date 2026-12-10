# R1AW against R1

R1 + add-only correction, mode W (the added pass reads the corrected picture everywhere)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 177.67 -> 184.86 | +7.19 | 24 / 0 | 3.72 -> 7.2 | 0 | 0.0 -> 1.2 |
| noise seed 1 | PASS | 178.89 -> 185.44 | +6.56 | 25 / 0 | 4.94 -> 8.72 | 0 | 0.2 -> 1.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 182.0 | +4.44 | 22 / 0 | 7.37 -> 12.88 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 187.39 | +4.36 | 28 / 0 | 5.14 -> 9.74 | 0 | 0.4 -> 1.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 185.19 | +5.67 | 25 / 0 | 6.76 -> 11.33 | 0 | 0.6 -> 2.8 |
| noise seed 5 | PASS | 173.31 -> 182.22 | +8.92 | 29 / 0 | 5.23 -> 8.37 | 0 | 0.4 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 185.69 | +5.67 | 25 / 0 | 7.82 -> 11.19 | 0 | 2.4 -> 3.6 |

Noise seeds: change +4.36 to +8.92, mean +5.94; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1AW |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 11.11 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 10.25 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 16.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
