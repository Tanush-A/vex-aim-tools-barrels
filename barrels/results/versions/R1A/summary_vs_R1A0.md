# R1A against R1A0

R1 + add-only correction: R1's boxes kept; R1 with the corrected color step (mode K) only adds boxes on no kept box

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 180.5 -> 183.39 | +2.89 | 13 / 3 | 6.32 -> 5.09 | 0 | 0.6 -> 0.2 |
| noise seed 1 | PASS | 179.11 -> 184.94 | +5.83 | 18 / 0 | 6.14 -> 6.49 | 0 | 0.4 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.78 -> 180.25 | +2.47 | 13 / 0 | 8.18 -> 11.74 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 183.03 -> 186.11 | +3.08 | 24 / 0 | 10.58 -> 7.72 | 0 | 1.6 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 181.0 -> 183.69 | +2.69 | 17 / 2 | 7.32 -> 10.11 | 0 | 0.6 -> 2.8 |
| noise seed 5 | NO CLEAR DIFFERENCE | 177.31 -> 180.72 | +3.42 | 19 / 0 | 8.49 -> 7.23 | 0 | 2.6 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 181.25 -> 184.19 | +2.94 | 16 / 0 | 9.77 -> 9.97 | 0 | 2.6 -> 3.6 |

Noise seeds: change +2.47 to +5.83, mean +3.41; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1A0 | R1A |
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
