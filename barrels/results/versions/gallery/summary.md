# The gallery of detector versions

Built 2026-12-20 20:30 by `experiments/versions/gallery.py`. The page: `index.html` in this folder (not committed).
Counted per frame by `counting.classify_frame`; "by placement" counts each physical barrel once (`counting.tally`).

| version | section | frames | barrels | found, per frame | by placement | loose box | missed | wrong boxes | perfect frames |
|---|---|---|---|---|---|---|---|---|---|
| Current | normal light | 70 | 127 | 119 | 119.0 of 127 | 3 | 5 | 0 | 62 |
| Current | harsh light | 161 | 347 | 243 | 67.7 of 107 | 14 | 90 | 13 | 77 |
| Current | normal + harsh (in scope) | 231 | 474 | 362 | 172.5 of 219 | 17 | 95 | 13 | 139 |
| Current | brightness 1 (out of scope) | 30 | 63 | 0 | 0.0 of 21 | 0 | 63 | 0 | 3 |
| Current | all train frames | 261 | 537 | 362 | 168.1 of 219 | 17 | 158 | 13 | 142 |
| No-correction | normal light | 70 | 127 | 120 | 120.0 of 127 | 2 | 5 | 0 | 63 |
| No-correction | harsh light | 161 | 347 | 290 | 87.5 of 107 | 8 | 49 | 15 | 103 |
| No-correction | normal + harsh (in scope) | 231 | 474 | 410 | 192.5 of 219 | 10 | 54 | 15 | 166 |
| No-correction | brightness 1 (out of scope) | 30 | 63 | 0 | 0.0 of 21 | 0 | 63 | 0 | 3 |
| No-correction | all train frames | 261 | 537 | 410 | 187.0 of 219 | 10 | 117 | 15 | 169 |
| With-correction | normal light | 70 | 127 | 120 | 120.0 of 127 | 2 | 5 | 1 | 62 |
| With-correction | harsh light | 161 | 347 | 305 | 93.5 of 107 | 8 | 34 | 12 | 117 |
| With-correction | normal + harsh (in scope) | 231 | 474 | 425 | 198.5 of 219 | 10 | 39 | 13 | 179 |
| With-correction | brightness 1 (out of scope) | 30 | 63 | 1 | 0.3 of 21 | 0 | 62 | 0 | 4 |
| With-correction | all train frames | 261 | 537 | 426 | 192.6 of 219 | 10 | 101 | 13 | 183 |
| No-correction+occluder-edge+light-following-blue | normal light | 70 | 127 | 121 | 121.0 of 127 | 2 | 4 | 0 | 64 |
| No-correction+occluder-edge+light-following-blue | harsh light | 161 | 347 | 294 | 88.2 of 107 | 8 | 45 | 15 | 107 |
| No-correction+occluder-edge+light-following-blue | normal + harsh (in scope) | 231 | 474 | 415 | 194.2 of 219 | 10 | 49 | 15 | 171 |
| No-correction+occluder-edge+light-following-blue | brightness 1 (out of scope) | 30 | 63 | 0 | 0.0 of 21 | 0 | 63 | 0 | 3 |
| No-correction+occluder-edge+light-following-blue | all train frames | 261 | 537 | 415 | 188.4 of 219 | 10 | 112 | 15 | 174 |
| With-correction+occluder-edge | normal light | 70 | 127 | 121 | 121.0 of 127 | 2 | 4 | 1 | 63 |
| With-correction+occluder-edge | harsh light | 161 | 347 | 306 | 93.8 of 107 | 8 | 33 | 12 | 118 |
| With-correction+occluder-edge | normal + harsh (in scope) | 231 | 474 | 427 | 199.8 of 219 | 10 | 37 | 13 | 181 |
| With-correction+occluder-edge | brightness 1 (out of scope) | 30 | 63 | 1 | 0.3 of 21 | 0 | 62 | 0 | 4 |
| With-correction+occluder-edge | all train frames | 261 | 537 | 428 | 193.9 of 219 | 10 | 99 | 13 | 185 |
| No-correction+occluder-edge | normal light | 70 | 127 | 121 | 121.0 of 127 | 2 | 4 | 0 | 64 |
| No-correction+occluder-edge | harsh light | 161 | 347 | 290 | 87.5 of 107 | 8 | 49 | 15 | 103 |
| No-correction+occluder-edge | normal + harsh (in scope) | 231 | 474 | 411 | 193.5 of 219 | 10 | 53 | 15 | 167 |
| No-correction+occluder-edge | brightness 1 (out of scope) | 30 | 63 | 0 | 0.0 of 21 | 0 | 63 | 0 | 3 |
| No-correction+occluder-edge | all train frames | 261 | 537 | 411 | 188.0 of 219 | 10 | 116 | 15 | 170 |
| No-correction+light-following-blue | normal light | 70 | 127 | 120 | 120.0 of 127 | 2 | 5 | 0 | 63 |
| No-correction+light-following-blue | harsh light | 161 | 347 | 294 | 88.2 of 107 | 8 | 45 | 15 | 107 |
| No-correction+light-following-blue | normal + harsh (in scope) | 231 | 474 | 414 | 193.2 of 219 | 10 | 50 | 15 | 170 |
| No-correction+light-following-blue | brightness 1 (out of scope) | 30 | 63 | 0 | 0.0 of 21 | 0 | 63 | 0 | 3 |
| No-correction+light-following-blue | all train frames | 261 | 537 | 414 | 187.4 of 219 | 10 | 113 | 15 | 173 |
| No-correction+dark-band-channel | normal light | 70 | 127 | 120 | 120.0 of 127 | 2 | 5 | 0 | 63 |
| No-correction+dark-band-channel | harsh light | 161 | 347 | 298 | 89.5 of 107 | 9 | 40 | 18 | 103 |
| No-correction+dark-band-channel | normal + harsh (in scope) | 231 | 474 | 418 | 194.5 of 219 | 11 | 45 | 18 | 166 |
| No-correction+dark-band-channel | brightness 1 (out of scope) | 30 | 63 | 0 | 0.0 of 21 | 0 | 63 | 3 | 3 |
| No-correction+dark-band-channel | all train frames | 261 | 537 | 418 | 189.0 of 219 | 11 | 108 | 21 | 169 |
| With-correction+table-far-colors-in-patches | normal light | 70 | 127 | 121 | 121.0 of 127 | 1 | 5 | 1 | 63 |
| With-correction+table-far-colors-in-patches | harsh light | 161 | 347 | 304 | 92.5 of 107 | 9 | 34 | 12 | 116 |
| With-correction+table-far-colors-in-patches | normal + harsh (in scope) | 231 | 474 | 425 | 198.5 of 219 | 10 | 39 | 13 | 179 |
| With-correction+table-far-colors-in-patches | brightness 1 (out of scope) | 30 | 63 | 1 | 0.3 of 21 | 0 | 62 | 0 | 4 |
| With-correction+table-far-colors-in-patches | all train frames | 261 | 537 | 426 | 192.6 of 219 | 10 | 101 | 13 | 183 |

## The check: the boxes drawn against the stored clean boxes, and the step view

Per train photo, the boxes drawn here against the clean boxes the version's experiment stored (`check.py --clean`). A row has a note
when the traced run behind the step view drew other boxes than the version, or could not run. Both are expected to be 0.

| version | stored clean boxes | train photos compared | photos whose boxes differ | rows with a note on the step view |
|---|---|---|---|---|
| Current | `results/versions/today/boxes.json` | 261 | 0 | 0 |
| No-correction | `results/2026-12-13_c2/clean_vs_today/C2/boxes.json` | 261 | 0 | 0 |
| With-correction | `results/2026-12-13_c2/clean_vs_today/N2/boxes.json` | 261 | 0 | 0 |
| No-correction+occluder-edge+light-following-blue | `results/2026-12-20_color_block_finalists/clean_vs_No-correction/No-correction+occluder-edge+light-following-blue/boxes.json` | 261 | 0 | 0 |
| With-correction+occluder-edge | `results/2026-12-20_m4_hidden/clean_vs_With-correction/With-correction+occluder-edge/boxes.json` | 261 | 0 | 0 |
| No-correction+occluder-edge | `results/2026-12-20_m4_hidden/clean_vs_No-correction/No-correction+occluder-edge/boxes.json` | 261 | 0 | 0 |
| No-correction+light-following-blue | `results/2026-12-20_m1b_warm_color/clean_vs_No-correction/No-correction+light-following-blue/boxes.json` | 261 | 0 | 0 |
| No-correction+dark-band-channel | `results/2026-12-20_m2_dark_bands/clean_vs_No-correction/No-correction+dark-band-channel/boxes.json` | 261 | 0 | 0 |
| With-correction+table-far-colors-in-patches | `results/2026-12-20_m1a_table_far/clean_vs_With-correction/With-correction+table-far-colors-in-patches/boxes.json` | 261 | 0 | 0 |

## The pieces of 2026-12-12 and 2026-12-20, each against the same version run without it (train photos)

| version | piece | boxes added | boxes changed | boxes removed | photos with a change |
|---|---|---|---|---|---|
| No-correction | the already-there rule (L-a) | 5 | 2 | 0 | 5 |
| No-correction | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction | stage 12 fits one barrel (L-b) | 0 | 0 | 1 | 1 |
| With-correction | the already-there rule (L-a) | 1 | 0 | 0 | 1 |
| With-correction | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction+occluder-edge+light-following-blue | the occluder's edge read from the photo (M4) | 1 | 1 | 0 | 2 |
| No-correction+occluder-edge+light-following-blue | blue that follows the light (M1b) | 4 | 0 | 0 | 4 |
| No-correction+occluder-edge+light-following-blue | the already-there rule (L-a) | 5 | 2 | 0 | 5 |
| No-correction+occluder-edge+light-following-blue | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction+occluder-edge+light-following-blue | stage 12 fits one barrel (L-b) | 0 | 0 | 1 | 1 |
| With-correction+occluder-edge | the occluder's edge read from the photo (M4) | 2 | 2 | 0 | 4 |
| With-correction+occluder-edge | the already-there rule (L-a) | 1 | 0 | 0 | 1 |
| With-correction+occluder-edge | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction+occluder-edge | the occluder's edge read from the photo (M4) | 1 | 1 | 0 | 2 |
| No-correction+occluder-edge | the already-there rule (L-a) | 5 | 2 | 0 | 5 |
| No-correction+occluder-edge | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction+occluder-edge | stage 12 fits one barrel (L-b) | 0 | 0 | 1 | 1 |
| No-correction+light-following-blue | blue that follows the light (M1b) | 4 | 0 | 0 | 4 |
| No-correction+light-following-blue | the already-there rule (L-a) | 5 | 2 | 0 | 5 |
| No-correction+light-following-blue | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction+light-following-blue | stage 12 fits one barrel (L-b) | 0 | 0 | 1 | 1 |
| No-correction+dark-band-channel | stage 11 on dark bands (M2) | 15 | 2 | 0 | 10 |
| No-correction+dark-band-channel | the already-there rule (L-a) | 5 | 2 | 0 | 5 |
| No-correction+dark-band-channel | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |
| No-correction+dark-band-channel | stage 12 fits one barrel (L-b) | 0 | 1 | 3 | 3 |
| With-correction+table-far-colors-in-patches | the wider colors far from the table (M1a) | 1 | 45 | 1 | 41 |
| With-correction+table-far-colors-in-patches | the already-there rule (L-a) | 0 | 0 | 0 | 0 |
| With-correction+table-far-colors-in-patches | the one-sided stripe (L-c) | 3 | 0 | 0 | 3 |

## The versions

A tab carries the name it was asked for. A plain name (DECISIONS 2026-12-19) runs the spec of the version beside it.

| version | runs the spec of | what it is |
|---|---|---|
| Current | today | Today's detector, pipeline.detect_frame: the fixed colors, the ten-stage detector, the stripe by contrast (the plain name of today, DECISIONS 2026-12-19) |
| No-correction | C2 | The best version that changes no pixel: frame edge, stage 12, box smoothing, body against the table, touching boundary, still-camera filter, the overlap fix, the one-sided stripe, the clump-size rule (the plain name of C2, DECISIONS 2026-12-19) |
| With-correction | N2 | No-correction's pieces on top of picture correction and wider colors in barrel-sized patches, with the close-up rules (the plain name of N2, DECISIONS 2026-12-19) |
| No-correction+occluder-edge+light-following-blue |  | No-correction + the occluder's edge read from the photo for a half-hidden barrel (M4) + blue limits that follow the light, as an add-only pass (M1b): the No-correction finalist of the color block (2026-12-20) |
| With-correction+occluder-edge |  | With-correction (N2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20) |
| No-correction+occluder-edge |  | No-correction (C2) + a barrel hidden at one side by a thing that is not a barrel gets its box when the photo shows the thing's straight edge running on past the barrel at exactly one end of what is seen (src/barrels/sidecut.py; the rule and numbers of 2026-11-27_occl_photo, arm cut) (M4, 2026-12-20) |
| No-correction+light-following-blue |  | No-correction + blue follows the light (under lamp light the blue hue range and saturation floor go down), in barrel-sized patches, as an add-only pass after the version's answer (M1b, 2026-12-20) |
| No-correction+dark-band-channel |  | No-correction (C2) + stage 11's comparison on dark bands (M2): where the darkest band is under stage 11's brightness floor, the bands are read as sums with offset 2, both sides at least 1.15 and 5 times their own noise, no band far darker than the others (2026-12-20) |
| With-correction+table-far-colors-in-patches |  | With-correction + wider colors far from the table, in barrel-sized patches: a pixel may take a wider color range (orange hue to 20, blue hue from 95, blue S from 35) only when its color is at least 4 hue steps from every color the table shows in the bottom rows, and only in a patch the size of a barrel (M1a, 2026-12-20) |

## Dave's two frames (looking only: no truth, and no number is ever chosen from them)

| version | robot_snap0 | robot_snap2 |
|---|---|---|
| Current | 1 box: orange at columns 211 to 439, rows 248 to 480 (det1) | 1 box: orange at columns 30 to 205, rows 269 to 480 (det1) |
| No-correction | 1 box: orange at columns 211 to 439, rows 248 to 480 (det1) | 1 box: orange at columns 30 to 205, rows 269 to 480 (det1) |
| With-correction | 1 box: orange at columns 211 to 438, rows 248 to 480 (det1) | 1 box: blue at columns 0 to 200, rows 197 to 382 (contrast) |
| No-correction+occluder-edge+light-following-blue | 1 box: orange at columns 211 to 439, rows 248 to 480 (det1). light reading 0.075: no lamp (it starts at 0.1), the fixed blue limits | 1 box: orange at columns 30 to 205, rows 269 to 480 (det1). light reading 0.212: lamp light, blue hue from 80 and saturation from 25 (fixed: 103 and 113); 12,733 new blue pixels, 44 of them in barrel-sized patches |
| With-correction+occluder-edge | 1 box: orange at columns 211 to 438, rows 248 to 480 (det1) | 1 box: blue at columns 0 to 200, rows 197 to 382 (contrast) |
| No-correction+occluder-edge | 1 box: orange at columns 211 to 439, rows 248 to 480 (det1) | 1 box: orange at columns 30 to 205, rows 269 to 480 (det1) |
| No-correction+light-following-blue | 1 box: orange at columns 211 to 439, rows 248 to 480 (det1). light reading 0.075: no lamp (it starts at 0.1), the fixed blue limits | 1 box: orange at columns 30 to 205, rows 269 to 480 (det1). light reading 0.212: lamp light, blue hue from 80 and saturation from 25 (fixed: 103 and 113); 12,733 new blue pixels, 44 of them in barrel-sized patches |
| No-correction+dark-band-channel | 1 box: orange at columns 211 to 439, rows 248 to 480 (det1) | 1 box: orange at columns 30 to 205, rows 269 to 480 (det1) |
| With-correction+table-far-colors-in-patches | 1 box: orange at columns 211 to 438, rows 248 to 480 (det1). wider colors: 40,872 pixels in the wider range, 560 far from the table | 1 box: blue at columns 16 to 202, rows 198 to 374 (det2). the wider colors far from the table (M1a): 0 added, 1 changed, 0 removed. wider colors: 108,200 pixels in the wider range, 28,690 far from the table |
