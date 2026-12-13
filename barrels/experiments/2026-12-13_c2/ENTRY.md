# ENTRY: C2 and N2, the pieces of the block L-a to L-g combined (2026-12-13)

Branch `wip/exp-c2` (from `wip/versions` with every item of the block merged). Plan: `PREREG.md`, committed before the
stage 1 results of L-a, L-b, L-c, L-d2 and L-g were read; amendment 1 (the composition) before any run of C2 or N2.
Train frames only; no test frame; brightness 1 in no fitted number; Dave's two frames looked at only. Nothing default
changed: `today` finds 168.08 and is identical to `pipeline.detect_frame`; `python -m pytest` 1103 passed on the merged
tree. Not merged into `barrels`.

## The two versions

- **C2** = C1s + `det.x_overlap` (L-a) + `contrast.x_oneside_cut` (L-c) + `s12_solid` (L-b). `specs/C2.json`.
- **N2** = N10S1 + body proposer + touching boundary + still camera (L-e's N10S1_Cs) + `det.x_overlap` +
  `contrast.x_oneside_cut`. `specs/N2.json`.

Left out by the entry rule: L-d2's lowest-row seam, L-f's asymmetric sandwich, L-g's table uses, the patches on C1s, on
C2 the close-up yield and the two-color close-up (no train frame changes on C1s), and L-b's rule on N2 (not measured
on N10S1).

## Results

| | C2 | N2 |
|---|---|---|
| clean photos, against today 168.08 | PASS 187.00 (+18.92; 49 / 1) | PASS 192.61 (+24.53; 69 / 5) |
| clean photos, against its base | C1s +2.19; 8 / 0 | N10S1_Cs +1.75; 4 / 0 |
| boxes off a barrel, clean (today 3.02) | 3.47 | 2.72 |
| cluttered-empty boxes, clean | 0.0 | 0.45 |
| judge's noise: six seeds against today | 6 PASS (+14.00 to +19.12) | 6 PASS (+15.93 to +21.04) |
| judge's noise: count gate / flicker clause | PASS / PASS | PASS / PASS |
| judge's noise: steady (today 331) | 401 | 401 |
| judge's noise: flickering (today 60 of 391) | 22 of 423 | 35 of 436 |
| judge's noise: edge moves (today 107 of 399) | 52 of 433 | 76 of 441 |
| judge's noise: stray boxes that come and go (today 22, margin 6) | 22 | 25 |
| judge's noise: shown on/off (today 11 of 390) | 14 of 432 | 8 of 440 |
| judge's noise: shown jumps (today 45 of 388) | 26 of 431 | 37 of 440 |
| camera-matched noise: six seeds against today | 5 PASS, 1 FAIL (+17.46 to +24.27) | 5 PASS, 1 FAIL (+20.74 to +28.93) |
| camera-matched noise: count gate / flicker clause | PASS / PASS | PASS / PASS |
| camera-matched noise: steady (today 297) | 375 | 382 |
| camera-matched noise: flickering (today 109 of 406) | 53 of 428 | 62 of 444 |
| camera-matched noise: edge moves (today 175 of 404) | 73 of 438 | 113 of 451 |
| camera-matched noise: stray boxes that come and go (today 36, margin 11) | 43 | 45 |
| camera-matched noise: shown on/off (today 32 of 397) | 18 of 435 | 14 of 444 |
| camera-matched noise: shown jumps (today 61 of 391) | 37 of 432 | 48 of 441 |
| box on a clean empty frame, any run | none | none |

By place, clean photos (today / C2 / N2): black table 5 / 18 / 22 of 26; ottoman 8.0 / 10.75 / 11.25; wood desk 8.78 /
11.0 / 12.11; bathroom 13.5 / 14.25 / 14.25; glass 14.8 / 15 / 15; home white, campus, ABP gray, pale wood, ABP white
unchanged.

Against the bases on the six seeds (`vs_base_old/`, `vs_base_cal/`):

| | judge's noise | camera-matched noise |
|---|---|---|
| C2 against C1s, found | +2.19 to +3.81; 8 to 12 gained, 0 lost on every seed | +2.19 to +3.33; 8 to 10 gained, 0 lost on every seed |
| C2 against C1s, boxes off a barrel | lower on every seed (by 0.4 to 1.4) | lower on every seed (by 0.4 to 2.6) |
| C2 against C1s, verdicts | 6 NO CLEAR DIFFERENCE | 4 PASS (boxes off a barrel down by more than the noise), 2 NO CLEAR DIFFERENCE |
| N2 against N10S1_Cs, found | +0.50 to +2.61; 2 to 5 gained, 0 lost on every seed | +1.50 to +1.75; 3 or 4 gained, 0 lost on every seed |
| N2 against N10S1_Cs, boxes off a barrel | the same or 0.11 higher | the same on five seeds, 0.22 higher on one |
| N2 against N10S1_Cs, verdicts | 6 NO CLEAR DIFFERENCE | 6 NO CLEAR DIFFERENCE |

The gains in found are all inside the +5.70 margin. No seed loses a barrel against its base under either noise.

Frames that change on the clean photos. C2 against C1s, 9: `lampcool3_wood_occl_04`, `lampcool6_wood_cluster_01`,
`lampcool6_wood_occl_02`, `lampcool6_wood_occl_04`, `window_black_occl_04` (L-a); `lampcool6`, `lampmid6`,
`lampwarm6_ottoman_close_01` (L-c); `lampmid3_bathtile_edge_01` (L-b). N2 against N10S1_Cs, 4: `window_black_occl_04`
(L-a); `lampmid3`, `lampmid6`, `lampwarm6_ottoman_close_01` (L-c).

## The two failing seeds (both seed 4, camera-matched noise)

- **C2** (`seed_diag.py 4 home_white cal C2 C1s R1`): found at the home white table 28 to 26 (place margin 1.00). Two
  half-hidden back barrels: `window_light_occl_01` #1 is missed, `window_light_occl_02` #1 gets a box 6 px short at the
  bottom. C2 finds both on the newest noisy copy alone and loses them reading the median of three copies. C1s loses
  the same two; R1, with no still camera, keeps them. C1s and C1s_shape fail the same seed for the same reason. C1s's
  other failing seed (seed 3, boxes on cluttered empty frames 1.2 to 5.4) passes in C2.
- **N2** (`seed_empty.py 4 cal today N10S1 N10S1_Cs N2`): boxes on cluttered empty frames 0.45 to 5.51 (margin 3.60).
  On `window_glass_occlx_16` N2 draws five blue boxes (four from stage 12, one from stage 11); N10S1_Cs draws the same
  five; N10S1 alone one. Raw boxes on the 33 empty frames on that seed: today 2, N10S1 5, N10S1_Cs 8, N2 8. So the
  cause is in N2's base (C1s's pieces and the still camera on N10S1), not in L-a or L-c. No box on a clean empty frame.

## Verdict against the plan

Clean PASS against today: both. More gained than lost against the base: both. Count gate: PASS for both under both
noises. No box on a clean empty frame: both. **No seed FAIL under either noise: not met by either** (one seed each
under the camera-matched noise). So by the pre-registered pass rule neither version passes. The flicker clause, which
the plan reports and does not use to fail a version, is PASS for both under both noises.

## Dave's two frames (looking only)

`robot_snap0`: every version boxes the orange close-up. `robot_snap2`: today, C1s and C2 draw an orange box on the lower
part of the blue barrel; N10S1 and N2 draw the blue barrel (the close-up yield); no version boxes the orange barrel under
the hand. No piece of this block adds, changes or removes a box on either frame.

## Cautions

- C2's gain over C1s is 8 barrels on 8 frames, N2's over its base 4 on 4; see each item for how few scenes.
- The pieces were screened on the clean photos only (compute triage). Had a combined version failed a count, the piece
  at fault would not be known without more runs.
- The dim part of the camera-matched noise rests on 13 recorded frames at two places.
- A full check took 55 to 76 minutes of a job slot per version and noise model with three slots busy.
- Time per frame, laptop, quiet machine, OpenCV's default threads (`experiments/2026-12-10_r8_speed/time_versions.py`,
  `results/2026-12-13_c2/speed/times.json`; mean / median / 90th percentile, ms): today 68 / 59 / 106; C1s 253 / 264 /
  373; N10S1 243 / 246 / 352; C2 272 / 287 / 390; N2 380 / 394 / 515. So C2 costs 8 % more than C1s (about 3.7 frames a
  second) and N2 57 % more than N10S1 (about 2.6 a second). The still camera's window of three frames takes about 0.8 s
  (C2) and 1.1 s (N2) to fill once the robot stops.
