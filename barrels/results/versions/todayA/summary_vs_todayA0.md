# todayA against todayA0

today + add-only correction: today's boxes kept; today with the corrected color step (mode K) only adds boxes on no kept box

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 171.66 -> 173.33 | +1.67 | 14 / 4 | 4.82 -> 3.69 | 0 | 0.6 -> 0.2 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.91 -> 176.16 | +3.25 | 15 / 0 | 4.64 -> 5.09 | 0 | 0.4 -> 0.85 |
| noise seed 2 | NO CLEAR DIFFERENCE | 172.27 -> 174.52 | +2.25 | 15 / 1 | 6.01 -> 9.77 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.93 -> 176.88 | +3.94 | 20 / 0 | 7.84 -> 5.59 | 0 | 1.6 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 173.24 -> 175.97 | +2.72 | 18 / 4 | 5.56 -> 8.79 | 0 | 0.4 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 169.24 -> 172.96 | +3.72 | 18 / 0 | 6.29 -> 6.23 | 0 | 1.6 -> 1.4 |
| noise seed 6 | NO CLEAR DIFFERENCE | 175.13 -> 177.86 | +2.72 | 17 / 0 | 6.36 -> 8.51 | 0 | 1.6 -> 2.6 |

Noise seeds: change +2.25 to +3.94, mean +3.10; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE'].

| place | todayA0 | todayA |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.11 | 9.78 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.25 | 8.5 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 8.0 | 8.0 |

Reason: no count moved by more than a change that means nothing moves it.
