# Old against calibrated photo noise: the margins and the verdicts

**Identity check (PREREG step 2):** held: 46 noise-free neighbours (A, D, the 12 joint moves): every change equal to the stored 2026-12-01 run.

**The merge of wip/exp-c1 (after the 9 calibrated runs):** clean-photo boxes before against after: the same boxes on every photo for all 9.

## The judge's margins (`margins.json`)

| margin | old | calibrated | change | bound | holds |
|---|---:|---:|---:|---:|---|
| found_gain | 5.70 | 5.42 | -0.28 | 1.14 | yes |
| found_loss | 4.75 | 4.75 | +0.00 | 1.00 | yes |
| extra_rise | 6.17 | 6.17 | +0.00 | 1.23 | yes |
| extra_fall | 1.60 | 1.60 | +0.00 | 1.00 | yes |
| cluttered_empty | 3.60 | 3.60 | +0.00 | 1.00 | yes |
| every other place | 1.00 | 1.00 | 0 | 1.00 | yes |
| gate HOME extra | 1.00 | 2.00 | +1.00 | 1.00 | NO |
| gate GLASS extra | 2.00 | 1.60 | -0.40 | 1.00 | yes |
| gate PALEWOOD extra | 2.00 | 4.00 | +2.00 | 1.00 | NO |
| gate BATHROOM extra | 1.00 | 1.50 | +0.50 | 1.00 | yes |

(Gate and place margins not listed are the same under both noises.)

How far re-shooting moves today (found over the ordinary conditions, fall / rise; boxes not on a barrel, fall / rise):

| photo noise seeds | old found | calibrated found | old boxes | calibrated boxes |
|---|---|---|---|---|
| E: seeds 1..6 | +0.16 / +5.33 | -3.37 / +2.62 | +1.18 / +3.14 | +2.81 / +5.52 |
| C: seeds 7..10 | +2.57 / +5.69 | +0.13 / +4.52 | +2.76 / +4.27 | +5.51 / +5.93 |

Rule 2 (widened with set C): old True, calibrated True.

## The flicker margins (`flicker_margins.json`) and today's flicker (gated frames)

| number | old margin | calibrated margin | change | bound | holds | today, old noise | today, calibrated noise |
|---|---:|---:|---:|---:|---|---:|---:|
| steady barrels | 6 | 6 | 0 | 2 | yes | 331 | 297 |
| flickering share | 2.59 pts | 1.14 pts | -1.45 pts | 0.52 pts | NO | 15.35 % | 26.85 % |
| edge moves share | 2.25 pts | 1.60 pts | -0.65 pts | 0.50 pts | NO | 26.82 % | 43.32 % |
| stray boxes that come and go | 6 | 11 | 5 | 2 | NO | 22 | 36 |
| shown on/off share | 2.25 pts | 0.85 pts | -1.40 pts | 0.50 pts | NO | 2.82 % | 8.06 % |
| shown jumps share | 0.26 pts | 2.23 pts | 1.97 pts | 0.50 pts | NO | 11.60 % | 15.60 % |

Rule 2 (widened with set C): old True, calibrated True.

## The candidates against today: old noise -> calibrated noise

| candidate | clean verdict | clean change | seeds PASS of 6 (majority) | seed changes | gate counts | flicker clause | flicker numbers WORSE | a verdict changed |
|---|---|---|---|---|---|---|---|---|
| C1 | PASS -> PASS | +16.73 | 6 (PASS) -> 6 (PASS) | +7.40..+13.01 -> +9.13..+13.87 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 38 (+16) -> boxes on no barrel that come and go 36 -> 82 (+46) | no |
| C1s | PASS -> PASS | +16.73 | 6 (PASS) -> 4 (PASS) | +11.56..+15.93 -> +14.91..+22.07 | PASS -> PASS | PASS -> FAIL | - -> boxes on no barrel that come and go 36 -> 54 (+18) | flicker |
| R1 | PASS -> PASS | +9.59 | 5 (PASS) -> 6 (PASS) | +5.07..+10.59 -> +6.22..+10.54 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 38 (+16) -> boxes on no barrel that come and go 36 -> 79 (+43) | no |
| R1_live | PASS -> PASS | +9.59 | 5 (PASS) -> 6 (PASS) | +5.07..+10.59 -> +6.22..+10.54 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 42 (+20) -> boxes on no barrel that come and go 36 -> 81 (+45) | no |
| S3F | PASS -> PASS | +14.81 | 6 (PASS) -> 5 (PASS) | +8.17..+14.23 -> +11.24..+16.46 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 32 (+10) -> boxes on no barrel that come and go 36 -> 76 (+40) | no |
| N10S1 | PASS -> PASS | +21.09 | 6 (PASS) -> 6 (PASS) | +9.14..+20.07 -> +13.74..+24.18 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 32 (+10) -> boxes on no barrel that come and go 36 -> 75 (+39) | no |
| N10S1_live | PASS -> PASS | +21.09 | 6 (PASS) -> 6 (PASS) | +9.14..+20.07 -> +13.74..+24.18 | PASS -> PASS | PASS -> FAIL | - -> boxes on no barrel that come and go 36 -> 84 (+48) | flicker |
| R1A | PASS -> PASS | +15.31 | 6 (PASS) -> 5 (PASS) | +8.45..+13.68 -> +9.49..+15.63 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 54 (+32) -> boxes on no barrel that come and go 36 -> 117 (+81) | no |
| R1AP | PASS -> PASS | +18.56 | 6 (PASS) -> 5 (PASS) | +10.45..+17.42 -> +14.32..+21.84 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 56 (+34) -> boxes on no barrel that come and go 36 -> 117 (+81) | no |
| R1_HP | PASS -> PASS | +13.59 | 6 (PASS) -> 5 (PASS) | +8.76..+13.34 -> +8.47..+13.79 | PASS -> PASS | FAIL -> FAIL | boxes on no barrel that come and go 22 -> 43 (+21) -> boxes on no barrel that come and go 36 -> 93 (+57) | no |
| today_HP | NO CLEAR DIFFERENCE -> NO CLEAR DIFFERENCE | +5.08 | 2 (NO CLEAR DIFFERENCE) -> 1 (NO CLEAR DIFFERENCE) | +2.72..+5.97 -> +3.83..+5.47 | PASS -> PASS | FAIL -> FAIL | 11.6 % -> 12.4 % (+0.8) [45 of 388 -> 50 of 404] -> barrels whose box edges move over 10 % of the height, of those with a box in 2+ runs 43.3 % -> 45.8 % (+2.4), boxes on no barrel that come and go 36 -> 50 (+14) | no |

**Counts margins hold:** no. **Flicker margins hold:** no. **Verdicts changed:** C1s: flicker; N10S1_live: flicker. **The margins hold (PREREG):** NO.

