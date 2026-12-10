# R1P against R1A

REFERENCE: R1 with the color patches (C10) in its color step, no correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 183.39 -> 183.19 | -0.19 | 9 / 15 | 5.09 -> 3.41 | 0 | 0.2 -> 0.0 |
| noise seed 1 | FAIL | 184.94 -> 185.13 | +0.19 | 10 / 21 | 6.49 -> 4.94 | 0 | 0.85 -> 0.2 |
| noise seed 2 | FAIL | 180.25 -> 178.44 | -1.81 | 6 / 19 | 11.74 -> 7.26 | 0 | 2.6 -> 0.4 |
| noise seed 3 | FAIL | 186.11 -> 181.77 | -4.34 | 5 / 29 | 7.72 -> 5.03 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 183.69 -> 185.61 | +1.92 | 10 / 21 | 10.11 -> 6.64 | 0 | 2.8 -> 0.6 |
| noise seed 5 | FAIL | 180.72 -> 176.28 | -4.44 | 8 / 27 | 7.23 -> 5.12 | 0 | 1.4 -> 0.4 |
| noise seed 6 | FAIL | 184.19 -> 182.91 | -1.28 | 8 / 23 | 9.97 -> 7.71 | 0 | 3.6 -> 2.4 |

Noise seeds: change -4.44 to +1.92, mean -1.63; verdicts ['FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | R1A | R1P |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 10.89 | 10.44 |
| home_bathtile | 14.5 | 14.25 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 9.0 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 16.0 | 17.0 |

Reason: no count moved by more than a change that means nothing moves it.
