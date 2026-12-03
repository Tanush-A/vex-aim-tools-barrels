S1 PASS 174.56 6.48
S2 PASS 176.03 7.95
S3 PASS 179.78 11.7
S4 PASS 180.36 12.28
R_E NO CLEAR DIFFERENCE 169.16 1.08
R_F PASS 174.08 6.0
R_DK PASS 173.97 5.89
R_DW PASS 175.44 7.37
# Stacking: results (train frames; today = 168.08 of 219)

R_none identical to pipeline.detect_frame on all 261 frames: True

| arm | verdict | found | Δ | gained / lost (frames) | boxes not on a barrel | clean-empty | clutter-empty |
|---|---|---|---|---|---|---|---|
| S1 | PASS | 174.56 | +6.48 | 37 / 14 (35 / 12) | 3.02 → 1.63 | 0 | 0.0 → 0.2 |
| S2 | PASS | 176.03 | +7.95 | 45 / 15 (41 / 13) | 3.02 → 3.74 | 0 | 0.0 → 1.2 |
| S3 | PASS | 179.78 | +11.70 | 44 / 14 (39 / 12) | 3.02 → 2.78 | 0 | 0.0 → 0.2 |
| S4 | PASS | 180.36 | +12.28 | 51 / 14 (45 / 12) | 3.02 → 4.89 | 0 | 0.0 → 1.2 |
| R_E | NO CLEAR DIFFERENCE | 169.16 | +1.08 | 6 / 0 (6 / 0) | 3.02 → 3.02 | 0 | 0.0 → 0.0 |
| R_F | PASS | 174.08 | +6.00 | 9 / 0 (7 / 0) | 3.02 → 4.22 | 0 | 0.0 → 0.0 |
| R_DK | PASS | 173.97 | +5.89 | 33 / 14 (32 / 12) | 3.02 → 1.63 | 0 | 0.0 → 0.2 |
| R_DW | PASS | 175.44 | +7.37 | 41 / 15 (38 / 13) | 3.02 → 3.63 | 0 | 0.0 → 1.2 |

| arm | Δ per seed 1-6 | min / mean / max | clean-empty on any seed | verdicts |
|---|---|---|---|---|
| S1 | +5.72, +2.06, +2.21, +4.81, +5.12, +4.37 | +2.06 / +4.05 / +5.72 | 0 | PASS, no clear, PASS, no clear, no clear, PASS |
| S2 | +6.33, +2.17, +3.21, +6.17, +6.73, +3.87 | +2.17 / +4.75 / +6.73 | 0 | PASS, FAIL, no clear, PASS, PASS, no clear |
| S3 | +10.31, +5.53, +5.09, +9.25, +8.17, +8.20 | +5.09 / +7.76 / +10.31 | 0 | PASS, no clear, no clear, PASS, PASS, PASS |
| S4 | +10.67, +6.39, +6.76, +10.39, +9.53, +8.20 | +6.39 / +8.66 / +10.67 | 0 | PASS, PASS, PASS, PASS, PASS, PASS |

Places that moved (clean run):

- S1: {'abp_gray': 1.0, 'home_wooddesk': 1.78, 'home_glass': 0.2, 'home_ottoman': 0.5, 'home_black': 3.0}
- S2: {'abp_gray': 1.0, 'home_wooddesk': 2.0, 'home_glass': 0.2, 'home_ottoman': 1.75, 'home_black': 3.0}
- S3: {'abp_gray': 1.0, 'home_wooddesk': 2.0, 'home_glass': 0.2, 'home_ottoman': 0.5, 'home_black': 8.0}
- S4: {'abp_gray': 1.0, 'home_wooddesk': 2.33, 'home_glass': 0.2, 'home_ottoman': 1.75, 'home_black': 7.0}
- R_E: {'home_wooddesk': 0.33, 'home_bathtile': 0.75}
- R_F: {'home_bathtile': 0.75, 'home_ottoman': 0.25, 'home_black': 5.0}
- R_DK: {'abp_gray': 1.0, 'home_wooddesk': 1.44, 'home_bathtile': -0.25, 'home_glass': 0.2, 'home_ottoman': 0.5, 'home_black': 3.0}
- R_DW: {'abp_gray': 1.0, 'home_wooddesk': 1.67, 'home_bathtile': -0.25, 'home_glass': 0.2, 'home_ottoman': 1.75, 'home_black': 3.0}
