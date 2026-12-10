# Step 2: the calibrated model against the real camera (the audit's 9 still stretches, 154 frames)

Each stretch's middle frame re-shot as many times as the stretch has frames, by the old model (gain uniform 0.97..1.03, sigma 2, independent pixels) and by the calibrated one (`barrels.camnoise`), measured exactly as the real frames. Pooled over stretches, weighted by frames.

| quantity | real | old model | calibrated |
|---|---:|---:|---:|
| per-frame gain sd, % (audit's estimate) | 0.685 | 1.678 | 0.680 |
| pixel sd, frame means removed (audit's residual) | 2.319 | 2.211 | 2.534 |
| pixel sd, per-frame gain removed (supplement's residual) | 2.301 | 2.015 | 2.505 |
|   B | 2.644 | 2.015 | 2.797 |
|   G | 1.969 | 2.016 | 2.218 |
|   R | 2.240 | 2.015 | 2.465 |
| alike 1 px, horizontal | 0.823 | 0.000 | 0.820 |
| alike 2 px, horizontal | 0.672 | 0.000 | 0.643 |
| alike 3 px, horizontal | 0.560 | 0.000 | 0.553 |
| alike 4 px, horizontal | 0.479 | 0.000 | 0.483 |
| alike 6 px, horizontal | 0.355 | 0.000 | 0.356 |
| alike 8 px, horizontal | 0.282 | 0.000 | 0.270 |
| alike 12 px, horizontal | 0.219 | 0.000 | 0.205 |
| alike 16 px, horizontal | 0.173 | 0.000 | 0.180 |
| alike 1 px, vertical | 0.756 | 0.000 | 0.743 |
| alike 2 px, vertical | 0.567 | 0.000 | 0.562 |
| alike 3 px, vertical | 0.447 | 0.000 | 0.449 |
| alike 4 px, vertical | 0.363 | 0.000 | 0.354 |
| alike 6 px, vertical | 0.255 | -0.000 | 0.237 |
| alike 8 px, vertical | 0.173 | 0.000 | 0.194 |
| alike 12 px, vertical | 0.145 | 0.000 | 0.149 |
| alike 16 px, vertical | 0.123 | 0.000 | 0.106 |
| alike 1 px inside an 8 px block | 0.877 | 0.000 | 0.821 |
| alike 1 px across a block border | 0.462 | -0.000 | 0.815 |
| channels alike, B-G | 0.552 | 0.000 | 0.486 |
| B-R | 0.499 | 0.000 | 0.495 |
| G-R | 0.487 | 0.000 | 0.484 |
| sd of a 4 x 4 square's mean | 1.788 | 0.504 | 1.986 |
| sd of an 8 x 8 square's mean | 1.483 | 0.253 | 1.655 |
| sd of a 16 x 16 square's mean | 1.163 | 0.128 | 1.315 |

## By kind of scene (bright: the 7 campus stretches, 141 frames; dim: black and wood desk, 13 frames)

| quantity | bright real | bright old | bright cal | dim real | dim old | dim cal |
|---|---:|---:|---:|---:|---:|---:|
| gain sd % | 0.624 | 1.673 | 0.683 | 1.346 | 1.732 | 0.647 |
| pixel sd | 1.963 | 2.015 | 2.209 | 4.574 | 2.020 | 4.622 |
| B | 2.090 | 2.015 | 2.264 | 5.952 | 2.020 | 6.088 |
| G | 1.739 | 2.015 | 2.043 | 3.627 | 2.020 | 3.606 |
| R | 2.042 | 2.015 | 2.312 | 3.767 | 2.020 | 3.745 |
| alike 1 px h | 0.820 | -0.000 | 0.819 | 0.846 | 0.002 | 0.832 |
| 4 px h | 0.486 | 0.000 | 0.483 | 0.402 | 0.002 | 0.493 |
| 8 px h | 0.287 | 0.000 | 0.270 | 0.218 | 0.001 | 0.276 |
| 1 px v | 0.754 | 0.000 | 0.742 | 0.782 | 0.002 | 0.754 |
| 4 px v | 0.371 | -0.000 | 0.353 | 0.268 | 0.001 | 0.362 |
| 8 px v | 0.170 | 0.000 | 0.193 | 0.212 | 0.001 | 0.201 |
| 8 x 8 mean sd | 1.318 | 0.252 | 1.455 | 2.686 | 0.264 | 3.079 |
| 16 x 16 mean sd | 1.037 | 0.126 | 1.153 | 2.087 | 0.144 | 2.460 |

## Per stretch (the scene the model reads from the photo; pixel sd, supplement's residual; sd of a 16 x 16 mean)

| stretch | frames | fine_sd -> scene | pixel sd real / old / cal | 16 x 16 mean sd real / old / cal | gain sd % real / old / cal |
|---|---:|---|---|---|---|
| 2026-11-07_campus/r1_static[0:54] | 54 | 0.87 -> bright | 1.73 / 2.02 / 2.23 | 0.67 / 0.13 / 1.16 | 0.63 / 1.71 / 0.71 |
| 2026-11-07_campus/r3_enter_leave[0:17] | 17 | 0.837 -> bright | 1.68 / 2.01 / 2.19 | 0.70 / 0.13 / 1.13 | 0.20 / 1.52 / 0.62 |
| 2026-11-07_campus/r3_enter_leave[18:41] | 23 | 0.853 -> bright | 2.03 / 2.02 / 2.19 | 1.19 / 0.13 / 1.14 | 0.60 / 1.81 / 0.65 |
| 2026-11-07_campus/r3_enter_leave[44:60] | 16 | 0.826 -> bright | 1.68 / 2.01 / 2.20 | 0.80 / 0.13 / 1.15 | 1.08 / 1.66 / 0.70 |
| 2026-11-07_campus/r4_hand_occlusion[1:15] | 14 | 0.839 -> bright | 1.74 / 2.01 / 2.18 | 0.80 / 0.13 / 1.16 | 0.70 / 1.75 / 0.70 |
| 2026-11-07_campus/r4_hand_occlusion[23:33] | 10 | 0.872 -> bright | 3.10 / 2.01 / 2.24 | 2.21 / 0.13 / 1.16 | 0.49 / 1.50 / 0.64 |
| 2026-11-07_campus/r4_hand_occlusion[54:61] | 7 | 0.855 -> bright | 2.81 / 2.01 / 2.19 | 1.61 / 0.13 / 1.16 | 0.71 / 1.48 / 0.73 |
| 2026-11-16_black/rec_2026-11-16_131933[0:7] | 7 | 2.322 -> dim | 4.20 / 2.02 / 4.60 | 2.47 / 0.16 / 2.46 | 1.91 / 1.64 / 0.84 |
| 2026-11-16_wood/rec_2026-11-16_121306[0:6] | 6 | 2.417 -> dim | 4.97 / 2.02 / 4.64 | 1.53 / 0.13 / 2.46 | 0.69 / 1.84 / 0.43 |

## Pixel sd by brightness and channel, every stretch pooled by pixels (supplement's residual; levels; pixels in thousands)

| level | real B | old B | cal B | real G | old G | cal G | real R | old R | cal R |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0-31 | 3.48 (267k) | 1.97 | 4.12 | 3.31 (239k) | 1.97 | 2.89 | 3.36 (245k) | 1.96 | 3.03 |
| 32-63 | 5.07 (381k) | 2.02 | 5.28 | 2.85 (267k) | 2.02 | 3.14 | 3.50 (245k) | 2.02 | 3.72 |
| 64-95 | 6.37 (184k) | 2.02 | 5.71 | 3.93 (109k) | 2.02 | 4.12 | 4.39 (105k) | 2.02 | 4.16 |
| 96-127 | 4.97 (155k) | 2.02 | 4.63 | 3.68 (211k) | 2.02 | 4.00 | 3.99 (131k) | 2.02 | 3.81 |
| 128-159 | 2.57 (460k) | 2.02 | 2.42 | 2.70 (363k) | 2.02 | 2.82 | 2.61 (400k) | 2.02 | 2.51 |
| 160-191 | 1.41 (968k) | 2.02 | 1.41 | 1.26 (1211k) | 2.02 | 1.22 | 1.67 (1113k) | 2.02 | 1.68 |
| 192-223 | 5.79 (9k) | 2.03 | 5.27 | 4.61 (23k) | 2.02 | 2.85 | 2.99 (169k) | 2.02 | 3.67 |
| 224-255 | 4.61 (7k) | 2.07 | 5.34 | 4.56 (9k) | 2.10 | 3.27 | 3.20 (22k) | 2.06 | 3.47 |

## Real pixel sd by brightness, flat pixels against textured ones (gradient of the mean frame under / over 1.5 levels a px)

| level | B flat | B textured | G flat | G textured | R flat | R textured |
|---|---:|---:|---:|---:|---:|---:|
| 0-31 | 3.08 (127k) | 3.80 (140k) | 2.98 (120k) | 3.61 (119k) | 3.02 (122k) | 3.67 (123k) |
| 32-63 | 4.46 (180k) | 5.55 (201k) | 2.69 (136k) | 3.01 (130k) | 3.29 (128k) | 3.71 (116k) |
| 64-95 | 5.74 (70k) | 6.74 (113k) | 3.64 (42k) | 4.10 (66k) | 3.99 (42k) | 4.65 (62k) |
| 96-127 | 3.97 (103k) | 6.49 (52k) | 3.31 (115k) | 4.09 (95k) | 3.29 (87k) | 5.10 (44k) |
| 128-159 | 2.09 (418k) | 5.38 (41k) | 2.45 (306k) | 3.75 (57k) | 2.32 (353k) | 4.20 (47k) |
| 160-191 | 1.25 (950k) | 5.00 (17k) | 1.13 (1191k) | 4.49 (19k) | 1.48 (1059k) | 3.88 (54k) |
| 192-223 | 3.50 (4k) | 7.43 (4k) | 2.75 (16k) | 7.25 (7k) | 2.70 (110k) | 3.45 (59k) |
| 224-255 | 3.20 (3k) | 5.71 (3k) | 3.41 (5k) | 5.79 (3k) | 2.50 (16k) | 4.53 (6k) |
