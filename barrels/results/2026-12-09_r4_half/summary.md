## On `today`

| version | clean verdict | found (of 219) | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | noise seeds: change min / mean / max | noise verdicts | noise: boxes off a barrel, base -> version | gate |
|---|---|---|---|---|---|---|---|---|---|---|
| `today_H0` | NO CLEAR DIFFERENCE | 168.08 -> 173.61 (+5.53) | 20 / 0 | 3.02 -> 5.82 | 0 | 0.0 -> 2.4 | +3.06 / +5.08 / +6.31 | PASS 2, NO CLEAR DIFFERENCE 4 | 5.17 -> 8.27 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `today_HW` | NO CLEAR DIFFERENCE | 168.08 -> 173.61 (+5.53) | 20 / 0 | 3.02 -> 4.82 | 0 | 0.0 -> 1.4 | +3.06 / +5.08 / +6.31 | PASS 2, NO CLEAR DIFFERENCE 4 | 5.17 -> 7.27 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `today_HP` | NO CLEAR DIFFERENCE | 168.08 -> 173.16 (+5.08) | 16 / 0 | 3.02 -> 3.82 | 0 | 0.0 -> 0.4 | +2.72 / +4.72 / +5.97 | PASS 2, NO CLEAR DIFFERENCE 4 | 5.17 -> 5.94 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `today_HPR` | NO CLEAR DIFFERENCE | 168.08 -> 171.16 (+3.08) | 14 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 | +2.22 / +3.47 / +4.97 | NO CLEAR DIFFERENCE 6 | 5.17 -> 5.27 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `today_HPB` | NO CLEAR DIFFERENCE | 168.08 -> 170.91 (+2.83) | 10 / 0 | 3.02 -> 3.02 | 0 | 0.0 -> 0.0 | +1.47 / +2.80 / +3.97 | NO CLEAR DIFFERENCE 6 | 5.17 -> 5.60 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |

Half-pass boxes by what they are on (clean frames; then the sum over noise seeds 1 to 6):

| version | on a barrel, found | on a barrel, box off | jar | tin | lozenges | pin_by_barrel | other |
|---|---|---|---|---|---|---|---|
| `today_H0` | 20; 106 | 2; 17 | 4; 13 | 1; 8 | 1; 6 | 0; 2 | 0; 0 |
| `today_HW` | 20; 106 | 2; 17 | 4; 13 | 1; 8 | 0; 0 | 0; 2 | 0; 0 |
| `today_HP` | 16; 87 | 2; 17 | 4; 13 | 0; 0 | 0; 0 | 0; 2 | 0; 0 |
| `today_HPR` | 14; 75 | 2; 16 | 0; 3 | 0; 0 | 0; 0 | 0; 0 | 0; 0 |
| `today_HPB` | 10; 53 | 2; 17 | 0; 3 | 0; 0 | 0; 0 | 0; 2 | 0; 0 |

Flicker on still frames, brightness 1 left out (11 runs a frame):

| version | flickering barrels / ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|
| `today` | 60 / 391 | 15.3 % | 103 | 17 | 89 | 367.91 | 16.73 | 0 |
| `today_HP` | 67 / 408 | 16.4 % | 114 | 17 | 100 | 382.55 | 19.18 | 0 |

## On `R1`

| version | clean verdict | found (of 219) | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | noise seeds: change min / mean / max | noise verdicts | noise: boxes off a barrel, base -> version | gate |
|---|---|---|---|---|---|---|---|---|---|---|
| `R1_H0` | NO CLEAR DIFFERENCE | 177.67 -> 182.11 (+4.44) | 14 / 0 | 3.72 -> 6.32 | 0 | 0.0 -> 2.4 | +1.83 / +3.68 / +5.33 | NO CLEAR DIFFERENCE 6 | 6.21 -> 9.24 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `R1_HW` | NO CLEAR DIFFERENCE | 177.67 -> 182.11 (+4.44) | 14 / 0 | 3.72 -> 5.32 | 0 | 0.0 -> 1.4 | +1.83 / +3.68 / +5.33 | NO CLEAR DIFFERENCE 6 | 6.21 -> 8.24 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `R1_HP` | NO CLEAR DIFFERENCE | 177.67 -> 181.67 (+4.00) | 10 / 0 | 3.72 -> 4.32 | 0 | 0.0 -> 0.4 | +1.50 / +3.33 / +5.00 | NO CLEAR DIFFERENCE 6 | 6.21 -> 6.91 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `R1_HPR` | NO CLEAR DIFFERENCE | 177.67 -> 179.67 (+2.00) | 8 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 | +1.25 / +2.33 / +4.00 | NO CLEAR DIFFERENCE 6 | 6.21 -> 6.31 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `R1_HPB` | NO CLEAR DIFFERENCE | 177.67 -> 180.17 (+2.50) | 7 / 0 | 3.72 -> 3.72 | 0 | 0.0 -> 0.0 | +1.00 / +2.17 / +3.50 | NO CLEAR DIFFERENCE 6 | 6.21 -> 6.61 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |

Half-pass boxes by what they are on (clean frames; then the sum over noise seeds 1 to 6):

| version | on a barrel, found | on a barrel, box off | jar | tin | lozenges | pin_by_barrel | other |
|---|---|---|---|---|---|---|---|
| `R1_H0` | 14; 72 | 2; 6 | 3; 11 | 1; 8 | 1; 6 | 0; 2 | 0; 0 |
| `R1_HW` | 14; 72 | 2; 6 | 3; 11 | 1; 8 | 0; 0 | 0; 2 | 0; 0 |
| `R1_HP` | 10; 53 | 2; 6 | 3; 11 | 0; 0 | 0; 0 | 0; 2 | 0; 0 |
| `R1_HPR` | 8; 44 | 2; 6 | 0; 3 | 0; 0 | 0; 0 | 0; 0 | 0; 0 |
| `R1_HPB` | 7; 37 | 2; 6 | 0; 2 | 0; 0 | 0; 0 | 0; 2 | 0; 0 |

Flicker on still frames, brightness 1 left out (11 runs a frame):

| version | flickering barrels / ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|
| `R1` | 45 / 406 | 11.1 % | 70 | 23 | 51 | 386.09 | 21.27 | 0 |
| `R1_HP` | 51 / 417 | 12.2 % | 76 | 19 | 61 | 395.0 | 23.45 | 0 |

## On `N10S1`

| version | clean verdict | found (of 219) | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | noise seeds: change min / mean / max | noise verdicts | noise: boxes off a barrel, base -> version | gate |
|---|---|---|---|---|---|---|---|---|---|---|
| `N10S1_H0` | NO CLEAR DIFFERENCE | 189.17 -> 190.89 (+1.72) | 8 / 0 | 2.72 -> 5.52 | 0 | 0.45 -> 2.85 | +1.25 / +2.12 / +4.36 | NO CLEAR DIFFERENCE 6 | 5.65 -> 8.72 (clean-empty 0) | FAIL. 1 protected set(s) worse by more than the margin (GLAS |
| `N10S1_HW` | NO CLEAR DIFFERENCE | 189.17 -> 190.89 (+1.72) | 8 / 0 | 2.72 -> 4.52 | 0 | 0.45 -> 1.85 | +1.25 / +2.12 / +4.36 | NO CLEAR DIFFERENCE 6 | 5.65 -> 7.72 (clean-empty 0) | FAIL. 1 protected set(s) worse by more than the margin (GLAS |
| `N10S1_HP` | NO CLEAR DIFFERENCE | 189.17 -> 190.67 (+1.50) | 6 / 0 | 2.72 -> 3.52 | 0 | 0.45 -> 0.85 | +1.25 / +2.08 / +4.25 | NO CLEAR DIFFERENCE 6 | 5.65 -> 6.55 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `N10S1_HPR` | NO CLEAR DIFFERENCE | 189.17 -> 190.67 (+1.50) | 6 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 | +1.25 / +1.62 / +3.25 | NO CLEAR DIFFERENCE 6 | 5.65 -> 5.75 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |
| `N10S1_HPB` | NO CLEAR DIFFERENCE | 189.17 -> 190.42 (+1.25) | 5 / 0 | 2.72 -> 2.92 | 0 | 0.45 -> 0.45 | +1.00 / +1.83 / +4.00 | NO CLEAR DIFFERENCE 6 | 5.65 -> 6.09 (clean-empty 0) | PASS. No protected set is worse than the baseline by more th |

Half-pass boxes by what they are on (clean frames; then the sum over noise seeds 1 to 6):

| version | on a barrel, found | on a barrel, box off | jar | tin | lozenges | pin_by_barrel | other |
|---|---|---|---|---|---|---|---|
| `N10S1_H0` | 8; 43 | 1; 5 | 4; 16 | 1; 8 | 1; 6 | 0; 2 | 0; 0 |
| `N10S1_HW` | 8; 43 | 1; 5 | 4; 16 | 1; 8 | 0; 0 | 0; 2 | 0; 0 |
| `N10S1_HP` | 6; 41 | 1; 5 | 4; 16 | 0; 1 | 0; 0 | 0; 2 | 0; 0 |
| `N10S1_HPR` | 6; 36 | 1; 4 | 0; 3 | 0; 0 | 0; 0 | 0; 0 | 0; 0 |
| `N10S1_HPB` | 5; 35 | 1; 5 | 1; 2 | 0; 1 | 0; 0 | 0; 2 | 0; 0 |

Flicker on still frames, brightness 1 left out (11 runs a frame):

| version | flickering barrels / ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | boxes off a barrel, mean | boxes on clean empty frames, 11 runs |
|---|---|---|---|---|---|---|---|---|
| `N10S1` | 60 / 433 | 13.9 % | 98 | 31 | 57 | 411.09 | 17.55 | 0 |
| `N10S1_HP` | 61 / 439 | 13.9 % | 101 | 28 | 65 | 418.0 | 20.27 | 0 |

