# Round 2: photo-noise robustness (seeds 1-6; gain 0.97-1.03, sigma 2)

| arm | seed | today | arm | Δ found | boxes not on a barrel (today → arm) | clean-empty | verdict |
|---|---|---|---|---|---|---|---|
| D_exposure_halfgray:W | 1 | 172.8 | 178.8 | +6.00 | 4.2 → 4.6 | 0 → 0 | PASS |
| D_exposure_halfgray:W | 2 | 171.8 | 173.4 | +1.59 | 6.0 → 6.5 | 0 → 0 | FAIL |
| D_exposure_halfgray:W | 3 | 172.4 | 175.3 | +2.87 | 4.2 → 4.5 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:W | 4 | 172.3 | 178.0 | +5.69 | 5.4 → 5.6 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:W | 5 | 168.2 | 174.4 | +6.14 | 5.0 → 4.1 | 0 → 0 | PASS |
| D_exposure_halfgray:W | 6 | 173.4 | 176.7 | +3.28 | 6.2 → 5.5 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:K | 1 | 172.8 | 178.2 | +5.39 | 4.2 → 3.4 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:K | 2 | 171.8 | 173.5 | +1.73 | 6.0 → 6.7 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:K | 3 | 172.4 | 174.3 | +1.87 | 4.2 → 2.6 | 0 → 0 | PASS |
| D_exposure_halfgray:K | 4 | 172.3 | 176.9 | +4.58 | 5.4 → 4.5 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:K | 5 | 168.2 | 173.0 | +4.78 | 5.0 → 4.5 | 0 → 0 | NO CLEAR DIFFERENCE |
| D_exposure_halfgray:K | 6 | 173.4 | 177.4 | +4.03 | 6.2 → 3.5 | 0 → 0 | PASS |
| A2_gray_world_half:K | 1 | 172.8 | 178.0 | +5.17 | 4.2 → 3.4 | 0 → 0 | NO CLEAR DIFFERENCE |
| A2_gray_world_half:K | 2 | 171.8 | 173.4 | +1.62 | 6.0 → 6.7 | 0 → 0 | NO CLEAR DIFFERENCE |
| A2_gray_world_half:K | 3 | 172.4 | 173.1 | +0.68 | 4.2 → 2.6 | 0 → 0 | PASS |
| A2_gray_world_half:K | 4 | 172.3 | 176.4 | +4.11 | 5.4 → 4.2 | 0 → 0 | NO CLEAR DIFFERENCE |
| A2_gray_world_half:K | 5 | 168.2 | 172.6 | +4.39 | 5.0 → 4.5 | 0 → 0 | NO CLEAR DIFFERENCE |
| A2_gray_world_half:K | 6 | 173.4 | 176.8 | +3.42 | 6.2 → 3.5 | 0 → 0 | PASS |

| arm | Δ min | Δ mean | Δ max | seeds Δ > 0 | seeds PASS and Δ > +5.70 |
|---|---|---|---|---|---|
| D_exposure_halfgray:W | +1.59 | +4.26 | +6.14 | 6 of 6 | 2 of 6 |
| D_exposure_halfgray:K | +1.73 | +3.73 | +5.39 | 6 of 6 | 0 of 6 |
| A2_gray_world_half:K | +0.68 | +3.23 | +5.17 | 6 of 6 | 0 of 6 |
