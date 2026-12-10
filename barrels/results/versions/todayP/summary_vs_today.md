# todayP against today

REFERENCE: today with the color patches (C10) in its color step, no correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 170.49 | +2.42 | 12 / 5 | 3.02 -> 2.91 | 0 | 0.0 -> 0.0 |
| noise seed 1 | FAIL | 172.79 -> 170.57 | -2.23 | 9 / 11 | 4.24 -> 4.56 | 0 | 0.2 -> 0.2 |
| noise seed 2 | FAIL | 171.8 -> 170.91 | -0.89 | 8 / 8 | 6.01 -> 5.89 | 0 | 0.4 -> 0.4 |
| noise seed 3 | NO CLEAR DIFFERENCE | 172.43 -> 171.91 | -0.53 | 10 / 8 | 4.19 -> 4.28 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 172.27 -> 170.27 | -2.00 | 8 / 10 | 5.44 -> 5.33 | 0 | 0.4 -> 0.4 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 166.99 | -1.25 | 7 / 9 | 4.98 -> 4.87 | 0 | 0.4 -> 0.4 |
| noise seed 6 | FAIL | 173.41 -> 171.32 | -2.09 | 9 / 11 | 6.16 -> 6.04 | 0 | 1.4 -> 1.4 |

Noise seeds: change -2.23 to -0.53, mean -1.50; verdicts ['FAIL', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL', 'NO CLEAR DIFFERENCE', 'FAIL'].

| place | today | todayP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 9.44 |
| home_bathtile | 13.5 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 7.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 7.0 |

Reason: no count moved by more than a change that means nothing moves it.
