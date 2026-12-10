# R1P against R1

REFERENCE: R1 with the color patches (C10) in its color step, no correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 183.19 | +5.53 | 16 / 5 | 3.72 -> 3.41 | 0 | 0.0 -> 0.0 |
| noise seed 1 | PASS | 178.89 -> 185.13 | +6.24 | 16 / 7 | 4.94 -> 4.94 | 0 | 0.2 -> 0.2 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 178.44 | +0.88 | 10 / 8 | 7.37 -> 7.26 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 181.77 | -1.26 | 9 / 9 | 5.14 -> 5.03 | 0 | 0.4 -> 0.4 |
| noise seed 4 | PASS | 179.53 -> 185.61 | +6.08 | 15 / 7 | 6.76 -> 6.64 | 0 | 0.6 -> 0.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 173.31 -> 176.28 | +2.97 | 13 / 9 | 5.23 -> 5.12 | 0 | 0.4 -> 0.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 180.03 -> 182.91 | +2.88 | 12 / 8 | 7.82 -> 7.71 | 0 | 2.4 -> 2.4 |

Noise seeds: change -1.26 to +6.24, mean +2.97; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | R1 | R1P |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.44 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 17.0 |

Reason: no count moved by more than a change that means nothing moves it.
