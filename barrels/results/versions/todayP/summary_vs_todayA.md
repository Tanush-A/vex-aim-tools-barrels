# todayP against todayA

REFERENCE: today with the color patches (C10) in its color step, no correction

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 173.33 -> 170.49 | -2.83 | 6 / 16 | 3.69 -> 2.91 | 0 | 0.2 -> 0.0 |
| noise seed 1 | FAIL | 176.16 -> 170.57 | -5.59 | 5 / 23 | 5.09 -> 4.56 | 0 | 0.85 -> 0.2 |
| noise seed 2 | FAIL | 174.52 -> 170.91 | -3.61 | 4 / 21 | 9.77 -> 5.89 | 0 | 2.6 -> 0.4 |
| noise seed 3 | FAIL | 176.88 -> 171.91 | -4.97 | 6 / 26 | 5.59 -> 4.28 | 0 | 0.4 -> 0.4 |
| noise seed 4 | FAIL | 175.97 -> 170.27 | -5.69 | 3 / 24 | 8.79 -> 5.33 | 0 | 2.6 -> 0.4 |
| noise seed 5 | FAIL | 172.96 -> 166.99 | -5.97 | 3 / 24 | 6.23 -> 4.87 | 0 | 1.4 -> 0.4 |
| noise seed 6 | FAIL | 177.86 -> 171.32 | -6.53 | 5 / 29 | 8.51 -> 6.04 | 0 | 2.6 -> 1.4 |

Noise seeds: change -6.53 to -3.61, mean -5.39; verdicts ['FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL'].

| place | todayA | todayP |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 9.78 | 9.44 |
| home_bathtile | 14.25 | 13.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.5 | 7.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 8.0 | 7.0 |

Reason: no count moved by more than a change that means nothing moves it.
