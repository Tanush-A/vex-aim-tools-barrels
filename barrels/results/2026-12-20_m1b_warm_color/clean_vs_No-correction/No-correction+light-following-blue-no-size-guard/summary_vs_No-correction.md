# No-correction+light-following-blue-no-size-guard against No-correction

No-correction + blue follows the light, without the size guard, as an add-only pass (M1b, 2026-12-20)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | NO CLEAR DIFFERENCE | 187.0 -> 187.69 | +0.69 | 5 / 0 | 3.47 -> 4.05 | 0 | 0.0 -> 0.0 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | No-correction | No-correction+light-following-blue-no-size-guard |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 11.0 | 11.44 |
| home_bathtile | 14.25 | 14.5 |
| home_glass | 15.0 | 15.0 |
| home_ottoman | 10.75 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 18.0 | 18.0 |

Reason: no count moved by more than a change that means nothing moves it.
