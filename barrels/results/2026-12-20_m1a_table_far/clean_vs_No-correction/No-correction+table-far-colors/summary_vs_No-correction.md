# No-correction+table-far-colors against No-correction

REFERENCE, cannot enter (stopped at the pixel tables): No-correction + wider colors far from the table, every such pixel, no patch rule: a pixel may take a wider color range (orange hue to 20, blue hue from 95, blue S from 35) only when its color is at least 4 hue steps from every color the table shows in the bottom rows (M1a, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 187.0 -> 182.66 | -4.34 | 9 / 22 | 3.47 -> 13.47 | 0 | 0.0 -> 2.8 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | No-correction | No-correction+table-far-colors |
|---|---|---|
| home_white | 28.0 | 25.0 |
| campus_study | 35.0 | 34.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.0 | 10.11 |
| home_bathtile | 14.25 | 14.0 |
| home_glass | 15.0 | 14.8 |
| home_ottoman | 10.75 | 10.75 |
| uc_palewood | 13.0 | 12.0 |
| abp_white | 27.0 | 26.0 |
| home_black | 18.0 | 21.0 |

Reason: worse than the baseline by more than the noise in: found at home_white; boxes that are not on their barrel.
