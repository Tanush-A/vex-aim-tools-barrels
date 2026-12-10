# R1Agw against R1A0

R1 + add-only pass of R1 on the picture with half of a gray-world white balance only (second half of the correction; whole pass, as mode W)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 180.5 -> 183.39 | +2.89 | 12 / 2 | 6.32 -> 5.84 | 0 | 0.6 -> 1.2 |
| noise seed 1 | NO CLEAR DIFFERENCE | 179.11 -> 184.11 | +5.00 | 16 / 0 | 6.14 -> 7.49 | 0 | 0.4 -> 1.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.78 -> 179.92 | +2.14 | 11 / 1 | 8.18 -> 11.63 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 183.03 -> 184.97 | +1.94 | 15 / 0 | 10.58 -> 8.74 | 0 | 1.6 -> 1.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 181.0 -> 183.72 | +2.72 | 16 / 2 | 7.32 -> 9.61 | 0 | 0.6 -> 2.8 |
| noise seed 5 | NO CLEAR DIFFERENCE | 177.31 -> 180.64 | +3.33 | 17 / 0 | 8.49 -> 7.48 | 0 | 2.6 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 181.25 -> 183.83 | +2.58 | 14 / 0 | 9.77 -> 9.83 | 0 | 2.6 -> 3.6 |

Noise seeds: change +1.94 to +5.00, mean +2.95; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1A0 | R1Agw |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.0 | 10.89 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.25 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 14.0 | 16.0 |

Reason: no count moved by more than a change that means nothing moves it.
