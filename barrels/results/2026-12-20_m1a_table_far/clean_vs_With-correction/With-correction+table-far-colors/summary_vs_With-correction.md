# With-correction+table-far-colors against With-correction

REFERENCE, cannot enter (stopped at the pixel tables): With-correction + wider colors far from the table, every such pixel, no patch rule: a pixel may take a wider color range (orange hue to 20, blue hue from 95, blue S from 35) only when its color is at least 4 hue steps from every color the table shows in the bottom rows (M1a, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | FAIL | 192.61 -> 189.53 | -3.08 | 21 / 16 | 2.72 -> 29.46 | 0 | 0.45 -> 5.16 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | With-correction | With-correction+table-far-colors |
|---|---|---|
| home_white | 28.0 | 25.0 |
| campus_study | 35.0 | 34.0 |
| abp_gray | 15.0 | 14.0 |
| home_wooddesk | 12.11 | 13.33 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 14.2 |
| home_ottoman | 11.25 | 11.5 |
| uc_palewood | 13.0 | 14.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 22.0 | 22.0 |

Reason: worse than the baseline by more than the noise in: found at home_white; boxes that are not on their barrel; boxes on empty frames.
