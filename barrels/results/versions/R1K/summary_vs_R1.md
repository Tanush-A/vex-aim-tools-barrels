# R1K against R1

REFERENCE: R1 with the corrected picture REPLACING the picture for the color step (mode K)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 177.67 -> 182.89 | +5.22 | 26 / 11 | 3.72 -> 2.53 | 0 | 0.0 -> 0.2 |
| noise seed 1 | PASS | 178.89 -> 187.03 | +8.14 | 33 / 6 | 4.94 -> 4.25 | 0 | 0.2 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 177.56 -> 179.97 | +2.42 | 26 / 11 | 7.37 -> 7.52 | 0 | 0.4 -> 2.6 |
| noise seed 3 | NO CLEAR DIFFERENCE | 183.03 -> 183.61 | +0.58 | 30 / 10 | 5.14 -> 3.93 | 0 | 0.4 -> 0.2 |
| noise seed 4 | NO CLEAR DIFFERENCE | 179.53 -> 184.56 | +5.03 | 28 / 11 | 6.76 -> 5.16 | 0 | 0.6 -> 2.6 |
| noise seed 5 | PASS | 173.31 -> 182.42 | +9.11 | 35 / 6 | 5.23 -> 6.37 | 0 | 0.4 -> 1.2 |
| noise seed 6 | PASS | 180.03 -> 182.39 | +2.36 | 29 / 9 | 7.82 -> 4.0 | 0 | 2.4 -> 1.6 |

Noise seeds: change +0.58 to +9.11, mean +4.61; verdicts ['PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'PASS'].

| place | R1 | R1K |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.67 | 10.89 |
| home_bathtile | 14.25 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 8.75 | 8.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 12.0 | 16.0 |

Reason: no count moved by more than a change that means nothing moves it.
