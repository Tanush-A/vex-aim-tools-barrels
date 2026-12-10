# Step 5: boxes that come and go on the still recordings: real camera, old model, calibrated model

Today's detector. Per stretch: come_go / flips / one_frame / boxes_per_frame / shown_onoff / shown_jumps (the audit's measure: clusters of boxes over the stretch; a model's number is the mean over three source frames, each re-shot as many times as the stretch has frames).

| stretch | frames | real | old model | calibrated |
|---|---:|---|---|---|
| 2026-11-07_campus/r1_static[0:54] | 54 | 0 / 0 / 0 / 3 / 3 / 1 | 0 / 0 / 0 / 3 / 3 / 0 | 0 / 0 / 0 / 3 / 3 / 0 |
| 2026-11-07_campus/r3_enter_leave[0:17] | 17 | 1 / 4 / 0 / 0.235 / 1 / 1 | 0 / 0 / 0 / 0.33 / 0.33 / 0 | 0 / 0 / 0 / 0.33 / 0.33 / 0 |
| 2026-11-07_campus/r3_enter_leave[18:41] | 23 | 2 / 18 / 0 / 1 / 1 / 4 | 0 / 0 / 0 / 1 / 1 / 0 | 0 / 0 / 0 / 1 / 1 / 0 |
| 2026-11-07_campus/r3_enter_leave[44:60] | 16 | 1 / 4 / 0 / 0.25 / 2 / 1 | 0 / 0 / 0 / 0.33 / 0.33 / 0 | 0 / 0 / 0 / 0.33 / 0.33 / 0 |
| 2026-11-07_campus/r4_hand_occlusion[1:15] | 14 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0 |
| 2026-11-07_campus/r4_hand_occlusion[23:33] | 10 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0 |
| 2026-11-07_campus/r4_hand_occlusion[54:61] | 7 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0 |
| 2026-11-16_black/rec_2026-11-16_131933[0:7] | 7 | 0 / 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 / 0 |
| 2026-11-16_wood/rec_2026-11-16_121306[0:6] | 6 | 0 / 0 / 0 / 2 / 2 / 0 | 0 / 0 / 0 / 2 / 2 / 0.33 | 0.33 / 0.33 / 0.33 / 2.11 / 2 / 0 |
| **all** | 154 | 4 / 26 / 0 / 12.485 / 15 / 7 | 0 / 0 / 0 / 12.66 / 12.66 / 0.33 | 0.33 / 0.33 / 0.33 / 12.77 / 12.66 / 0 |
