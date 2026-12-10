# todayAP_a against today

today + add-only pass: corrected picture (K) with the color patches. Patches only in the add pass

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 168.08 -> 173.3 | +5.22 | 21 / 0 | 3.02 -> 3.83 | 0 | 0.0 -> 0.45 |
| noise seed 1 | NO CLEAR DIFFERENCE | 172.79 -> 176.63 | +3.83 | 19 / 0 | 4.24 -> 4.89 | 0 | 0.2 -> 0.65 |
| noise seed 2 | NO CLEAR DIFFERENCE | 171.8 -> 174.99 | +3.19 | 20 / 0 | 6.01 -> 9.66 | 0 | 0.4 -> 2.6 |
| noise seed 3 | PASS | 172.43 -> 178.38 | +5.94 | 25 / 0 | 4.19 -> 5.79 | 0 | 0.4 -> 0.4 |
| noise seed 4 | NO CLEAR DIFFERENCE | 172.27 -> 176.66 | +4.39 | 24 / 0 | 5.44 -> 8.79 | 0 | 0.4 -> 2.6 |
| noise seed 5 | NO CLEAR DIFFERENCE | 168.24 -> 173.21 | +4.97 | 20 / 0 | 4.98 -> 6.23 | 0 | 0.4 -> 1.4 |
| noise seed 6 | PASS | 173.41 -> 179.47 | +6.06 | 26 / 0 | 6.16 -> 8.96 | 0 | 1.4 -> 2.6 |

Noise seeds: change +3.19 to +6.06, mean +4.73; verdicts ['NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS', 'NO CLEAR DIFFERENCE', 'NO CLEAR DIFFERENCE', 'PASS'].

| place | today | todayAP_a |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 10.0 |
| home_bathtile | 13.5 | 14.5 |
| home_glass | 14.8 | 14.8 |
| home_ottoman | 8.0 | 9.0 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 7.0 |

Reason: no count moved by more than a change that means nothing moves it.
