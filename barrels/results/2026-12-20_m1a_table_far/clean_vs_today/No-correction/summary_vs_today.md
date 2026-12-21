# No-correction against today

The best version that changes no pixel: frame edge, stage 12, box smoothing, body against the table, touching boundary, still-camera filter, the overlap fix, the one-sided stripe, the clump-size rule (the plain name of C2, DECISIONS 2026-12-19)

## The pass rule

| run | verdict | found | change | gained / lost | boxes off a barrel | clean-empty | cluttered-empty |
|---|---|---|---|---|---|---|---|
| clean | PASS | 168.08 -> 187.0 | +18.92 | 49 / 1 | 3.02 -> 3.47 | 0 | 0.0 -> 0.0 |

Noise seeds: not run (--clean, the first stage: the clean photos only).

| place | today | No-correction |
|---|---|---|
| home_white | 28.0 | 28.0 |
| campus_study | 35.0 | 35.0 |
| abp_gray | 15.0 | 15.0 |
| home_wooddesk | 8.78 | 11.0 |
| home_bathtile | 13.5 | 14.25 |
| home_glass | 14.8 | 15.0 |
| home_ottoman | 8.0 | 10.75 |
| uc_palewood | 13.0 | 13.0 |
| abp_white | 27.0 | 27.0 |
| home_black | 5.0 | 18.0 |

Reason: found is up by more than the noise, and nothing is worse by more than the noise.
