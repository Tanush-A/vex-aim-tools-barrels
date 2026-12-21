# M6: Dave's two frames, the read-out behind `routes.md` (LOOKING ONLY)

Made by `experiments/2026-12-20_m6_dave_orange/routes.py`. No label, no score. Every number here is read off Dave's frames and is a description, never a setting. The barrels are pointed at by eye (a box and a rectangle inside each part). Colors in OpenCV units (hue 0 to 179, saturation and brightness 0 to 255); q is stage 11's channel, log((R + 8) / (B + 8)).

# robot_snap2

## robot_snap2, the orange barrel: its parts (by-eye box (228, 198, 408, 410); rows by eye {'top': 198, 'lid_near': 256, 'stripe_top': 331, 'stripe_bottom': 368, 'bottom': 410})

| part | should be | R, G, B | hue, saturation, brightness | q | too dark for stage 11 (under 25) | on the corrected picture: hue, saturation, brightness | the fixed colors | the wider windows, every pixel | the fixed colors on the corrected picture | the wider windows on the corrected picture, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|
| hand above (290, 156, 350, 194) | not a barrel | [161, 89, 56] | [10, 165, 161] | 0.95 | 0 % | [11, 127, 137] | 95 / 0 | 98 / 0 | 20 / 0 | 27 / 0 |
| lid (250, 204, 380, 252) | orange | [222, 136, 45] | [15, 203, 222] | 1.45 | 0 % | [19, 181, 189] | 7 / 0 | 100 / 0 | 0 / 0 | 88 / 0 |
| upper (240, 264, 395, 324) | orange | [165, 78, 30] | [11, 209, 165] | 1.51 | 0 % | [13, 189, 141] | 96 / 0 | 96 / 0 | 62 / 0 | 95 / 1 |
| stripe (250, 336, 380, 364) | blue | [40, 40, 40] | [0, 0, 40] | 0.0 | 0 % | [105, 74, 48] | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 85 |
| lower (285, 374, 360, 400) | orange | [71, 44, 36] | [7, 124, 71] | 0.57 | 0 % | [13, 75, 61] | 28 / 0 | 29 / 0 | 0 / 0 | 1 / 0 |
| table below (260, 418, 380, 440) | not a barrel | [21, 21, 21] | [0, 0, 21] | 0.0 | 73 % | [103, 75, 25] | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 4 |

Painted shares are orange / blue, in % of the rectangle.

## robot_snap2, the blue barrel: its parts (by-eye box (18, 198, 205, 395); rows by eye {'top': 200, 'lid_near': 240, 'stripe_top': 308, 'stripe_bottom': 348, 'bottom': 392})

| part | should be | R, G, B | hue, saturation, brightness | q | too dark for stage 11 (under 25) | on the corrected picture: hue, saturation, brightness | the fixed colors | the wider windows, every pixel | the fixed colors on the corrected picture | the wider windows on the corrected picture, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|
| hand above (80, 156, 140, 192) | not a barrel | [127, 76, 50] | [10, 156, 127] | 0.86 | 0 % | [12, 116, 108] | 83 / 0 | 85 / 0 | 1 / 0 | 9 / 0 |
| lid (50, 206, 160, 236) | blue | [93, 105, 115] | [104, 50, 115] | -0.2 | 0 % | [105, 110, 139] | 0 / 0 | 0 / 25 | 0 / 38 | 0 / 97 |
| upper (40, 246, 150, 298) | blue | [56, 61, 68] | [108, 44, 68] | -0.16 | 0 % | [107, 106, 82] | 0 / 0 | 0 / 15 | 0 / 26 | 0 / 100 |
| stripe (40, 314, 160, 342) | orange | [128, 64, 28] | [11, 200, 128] | 1.33 | 0 % | [13, 176, 109] | 84 / 0 | 92 / 0 | 46 / 0 | 84 / 1 |
| lower (60, 356, 150, 386) | blue | [37, 37, 37] | [0, 0, 37] | 0.0 | 2 % | [105, 74, 45] | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 82 |
| table below (60, 400, 150, 430) | not a barrel | [24, 24, 24] | [0, 0, 24] | 0.0 | 53 % | [105, 75, 29] | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 11 |

Painted shares are orange / blue, in % of the rectangle.

## robot_snap2, Current

Boxes: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated']. The followed run gives the same boxes as the plain run: True.

### the orange barrel

Final boxes on it: none.

- Stages 1 to 10, pass 1 (called by `pipeline.detect_frame`). Parts painted in the mask it read, orange / blue %: hand above 95 / 0; lid 7 / 0; upper 96 / 0; stripe 0 / 0; lower 28 / 0; table below 0 / 0. Boxes it made on the barrel: none.
  - `piece/above_horizon` x 2, e.g. (143, 50, 301, 331) {'top_row': 50}
  - `piece/width` x 1, e.g. (341, 204, 358, 398) {'expected_w': 187.8}
  - `cap/width` (body read as orange) x 3, e.g. (341, 350, 396, 392) {'expected_w': 627.4}
- Stage 11 (`contrast.add_boxes`): 1 candidates in the frame; on this barrel: none.

### the blue barrel

Final boxes on it: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated'], overlap 0.43.

- Stages 1 to 10, pass 1 (called by `pipeline.detect_frame`). Parts painted in the mask it read, orange / blue %: hand above 83 / 0; lid 0 / 0; upper 0 / 0; stripe 84 / 0; lower 0 / 0; table below 0 / 0. Boxes it made on the barrel: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 3, e.g. (36, 176, 47, 321) {'expected_w': 137.5}
- Stage 11 (`contrast.add_boxes`): 1 candidates in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94; refused: found_already.

## robot_snap2, No-correction

Boxes: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated']. The followed run gives the same boxes as the plain run: True.

### the orange barrel

Final boxes on it: none.

- Stages 1 to 10, pass 1 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: hand above 95 / 0; lid 7 / 0; upper 96 / 0; stripe 0 / 0; lower 28 / 0; table below 0 / 0. Boxes it made on the barrel: none.
  - `piece/width` x 1, e.g. (341, 204, 358, 398) {'expected_w': 187.8}
  - `cap/width` (body read as orange) x 3, e.g. (341, 350, 396, 392) {'expected_w': 627.4}
- Stages 1 to 10, pass 2 (called by `stage12.run`). Parts painted in the mask it read, orange / blue %: hand above 96 / 0; lid 8 / 0; upper 96 / 0; stripe 0 / 0; lower 28 / 0; table below 0 / 0. Boxes it made on the barrel: none.
  - `piece/width` x 1, e.g. (341, 204, 358, 398) {'expected_w': 187.8}
  - `cap/width` (body read as orange) x 3, e.g. (341, 350, 396, 392) {'expected_w': 627.4}
- Stage 11 (`stack.run`): 1 candidates in the frame; on this barrel: none.
- Candidates asked for by `cutout.outlines` (floor 1.15): 1 in the frame; on this barrel: none.
- Candidates asked for by `contrast_oneside.extend` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `stack.run` (floor 1.15): 1 in the frame; on this barrel: none.
- Candidates asked for by `bodytable.propose` (floor 0.9): 1 in the frame; on this barrel: none.
- Body against the table: 0 candidates looked at; on this barrel: none. Boxes it added in the frame: none.
- Stage 12: learned from the boxes orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated']; notes {'refs': [1], 'd': 0.837, 'n_bg': 30, 'flood': {1: 0.0075}, 'painted': 1746}. Its paint before any clump rule, parts orange / blue %: hand above 1 / 0; lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0; whole frame 2051 orange px, 0 blue px. Paint kept: hand above 1 / 0; lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0. Boxes added: none.

### the blue barrel

Final boxes on it: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated'], overlap 0.43.

- Stages 1 to 10, pass 1 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: hand above 83 / 0; lid 0 / 0; upper 0 / 0; stripe 84 / 0; lower 0 / 0; table below 0 / 0. Boxes it made on the barrel: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 3, e.g. (36, 176, 47, 321) {'expected_w': 137.5}
- Stages 1 to 10, pass 2 (called by `stage12.run`). Parts painted in the mask it read, orange / blue %: hand above 85 / 0; lid 0 / 0; upper 0 / 0; stripe 84 / 0; lower 0 / 0; table below 0 / 0. Boxes it made on the barrel: orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 3, e.g. (36, 176, 47, 321) {'expected_w': 137.5}
- Stage 11 (`stack.run`): 1 candidates in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94; refused: found_already.
- Candidates asked for by `cutout.outlines` (floor 1.15): 1 in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94; passes stage 11's two checks; orange part 1.37; around the box, in d: left None, right 0.36, above 0.63, below 0.18.
- Candidates asked for by `contrast_oneside.extend` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `stack.run` (floor 1.15): 1 in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94.
- Candidates asked for by `bodytable.propose` (floor 0.9): 1 in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94.
- Body against the table: 0 candidates looked at; on this barrel: none. Boxes it added in the frame: none.
- Stage 12: learned from the boxes orange (30, 269, 205, 480) det1 ['bottom_inferred', 'truncated']; notes {'refs': [1], 'd': 0.837, 'n_bg': 30, 'flood': {1: 0.0075}, 'painted': 1746}. Its paint before any clump rule, parts orange / blue %: hand above 3 / 0; lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0; whole frame 2051 orange px, 0 blue px. Paint kept: hand above 3 / 0; lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0. Boxes added: none.

## robot_snap2, With-correction

Boxes: blue (0, 197, 200, 382) contrast ['truncated']. The followed run gives the same boxes as the plain run: True.

### the orange barrel

Final boxes on it: none.

- Stages 1 to 10, pass 1 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: hand above 20 / 0; lid 0 / 0; upper 62 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0. Boxes it made on the barrel: none.
  - `piece/width` x 6, e.g. (319, 269, 340, 480) {'expected_w': 337.4}
  - `piece/stripeless` (body read as orange) x 4, e.g. (207, 219, 342, 442)
  - `cap/width` (body read as orange) x 6, e.g. (352, 194, 374, 205) {'expected_w': 169.1}
  - `cap/not_hidden` (body read as orange) x 1, e.g. (207, 212, 428, 331) {'hidden_frac': 0.0}
- Stages 1 to 10, pass 2 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: hand above 20 / 0; lid 0 / 0; upper 62 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0. Boxes it made on the barrel: none.
  - `piece/width` x 6, e.g. (319, 269, 340, 480) {'expected_w': 337.4}
  - `piece/stripeless` (body read as orange) x 4, e.g. (207, 219, 342, 442)
  - `cap/width` (body read as orange) x 6, e.g. (352, 194, 374, 205) {'expected_w': 169.1}
  - `cap/not_hidden` (body read as orange) x 1, e.g. (207, 212, 428, 331) {'hidden_frac': 0.0}
- Stage 11 (`stack.run`): 1 candidates in the frame; on this barrel: none.
- Candidates asked for by `cutout.outlines` (floor 1.15): 1 in the frame; on this barrel: none.
- Candidates asked for by `contrast_oneside.extend` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `stack.run` (floor 1.15): 1 in the frame; on this barrel: none.
- Candidates asked for by `bodytable.propose` (floor 0.9): 1 in the frame; on this barrel: none.
- Body against the table: 0 candidates looked at; on this barrel: none. Boxes it added in the frame: none.
- Stage 12: learned from the boxes blue (0, 197, 200, 382) contrast ['truncated']; notes {'refs': [1, 2], 'd': 1.024, 'n_bg': 11, 'flood': {1: 0.0464, 2: 0.3433}, 'painted': 0}. Its paint before any clump rule, parts orange / blue %: hand above 0 / 0; lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0; whole frame 0 orange px, 0 blue px.
- The wider windows in barrel-sized patches: patches on this barrel: orange patch (24, 54, 531, 331), one barrel there is 143.8 px wide, 15872 new px: size; orange patch (311, 362, 389, 384), one barrel there is 178.3 px wide, 56 new px: fill; blue patch (0, 152, 640, 480), one barrel there is 98.8 px wide, 53905 new px: size. Parts painted after the patch rule, orange / blue %: hand above 20 / 0; lid 0 / 0; upper 62 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0.

### the blue barrel

Final boxes on it: blue (0, 197, 200, 382) contrast ['truncated'], overlap 0.83.

- Stages 1 to 10, pass 1 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: hand above 1 / 0; lid 0 / 38; upper 0 / 26; stripe 46 / 0; lower 0 / 0; table below 0 / 0. Boxes it made on the barrel: orange (33, 273, 202, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 6, e.g. (24, 224, 80, 457) {'expected_w': 229.0}
  - `stripe/width` (body read as orange) x 5, e.g. (139, 229, 143, 269) {'core_h': 32.3, 'expected_w': 120.4}
  - `stripe/area` (body read as orange) x 9, e.g. (82, 275, 86, 279) {'area': 9}
  - `stripe/height` (body read as orange) x 1, e.g. (82, 264, 86, 272) {'core_h': 7.8, 'expected_stripe_h': 30.4, 'seam_h': 70.4}
  - `stripe/area` (body read as blue) x 1, e.g. (166, 292, 170, 295) {'area': 10}
  - `stripe/width` (body read as blue) x 1, e.g. (166, 299, 170, 326) {'core_h': 20.4, 'expected_w': 163.5}
  - `piece/covered` (body read as blue) x 1, e.g. (49, 206, 182, 404)
  - `cap/width` (body read as orange) x 1, e.g. (192, 208, 208, 212) {'expected_w': 195.8}
  - `cap/narrow` (body read as blue) x 1, e.g. (49, 206, 182, 288) {'expected_w': 191.9}
  - `cap/width` (body read as blue) x 3, e.g. (24, 224, 80, 256) {'expected_w': 228.6}
  - `half/width` (body read as orange) x 3, e.g. (24, 224, 80, 256) {'expected_w': 157.0}
  - `half/far_edge` (body read as blue) x 1, e.g. (33, 273, 202, 352) {'seen': 204, 'predicted': 180.8}
  - `half/width` (body read as blue) x 2, e.g. (79, 316, 95, 322) {'expected_w': 158.1}
- Stages 1 to 10, pass 2 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: hand above 1 / 0; lid 0 / 98; upper 0 / 100; stripe 84 / 2; lower 0 / 98; table below 0 / 0. Boxes it made on the barrel: blue (0, 197, 200, 382) det2 ['truncated'].
  - `piece/width` x 3, e.g. (192, 208, 208, 410) {'expected_w': 196.0}
  - `stripe/width` (body read as orange) x 7, e.g. (188, 227, 200, 274) {'core_h': 32.0, 'expected_w': 119.7}
  - `stripe/area` (body read as orange) x 2, e.g. (77, 240, 79, 248) {'area': 16}
  - `stripe/height` (body read as orange) x 2, e.g. (139, 229, 143, 291) {'core_h': 50.0, 'expected_stripe_h': 29.4}
  - `barrel/kept` (body read as blue) x 1, e.g. (33, 273, 200, 352) {'box': (0, 197, 200, 382), 'rule': 'whole_stripe'}
  - `piece/covered` (body read as blue) x 1, e.g. (0, 183, 202, 340)
  - `cap/width` (body read as orange) x 2, e.g. (192, 208, 208, 212) {'expected_w': 195.8}
  - `half/width` (body read as orange) x 1, e.g. (196, 384, 200, 394) {'expected_w': 166.6}
- Stage 11 (`stack.run`): 1 candidates in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94; painted 25698 px; orange part 1.37; around the box, in d: left None, right 0.36, above 0.63, below 0.18.
- Candidates asked for by `cutout.outlines` (floor 1.15): 1 in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94; passes stage 11's two checks; orange part 1.37; around the box, in d: left None, right 0.36, above 0.63, below 0.18.
- Candidates asked for by `contrast_oneside.extend` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `stack.run` (floor 1.15): 1 in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94.
- Candidates asked for by `bodytable.propose` (floor 0.9): 1 in the frame; on this barrel: blue at row 328, column 98: strength 1.21, share 0.94.
- Body against the table: 0 candidates looked at; on this barrel: none. Boxes it added in the frame: none.
- Stage 12: learned from the boxes blue (0, 197, 200, 382) contrast ['truncated']; notes {'refs': [1, 2], 'd': 1.024, 'n_bg': 11, 'flood': {1: 0.0464, 2: 0.3433}, 'painted': 0}. Its paint before any clump rule, parts orange / blue %: hand above 0 / 0; lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; table below 0 / 0; whole frame 0 orange px, 0 blue px.
- The wider windows in barrel-sized patches: patches on this barrel: orange patch (24, 54, 531, 331), one barrel there is 143.8 px wide, 15872 new px: size; orange patch (33, 271, 203, 352), one barrel there is 157.3 px wide, 2043 new px: fill; blue patch (0, 152, 640, 480), one barrel there is 98.8 px wide, 53905 new px: size. Parts painted after the patch rule, orange / blue %: hand above 1 / 0; lid 0 / 38; upper 0 / 26; stripe 46 / 0; lower 0 / 0; table below 0 / 0.

## robot_snap2, the orange barrel: stage 11 as it reads it

Best point in the box where the width share passes: row 344, column 312, strength 0.48 (floor 1.15); the largest share anywhere in the box 0.54 (needs 0.5). There, over the window: upper side 1.43, lower side 0.48.

Down the middle column (318); the bands are the rows the geometry gives for a stripe middle on that row; U, S, L the band means in that column; upper and lower side, share and strength over the window:

| stripe middle row | predicted top, stripe, bottom, width | upper band | stripe band | lower band | U | S | L | upper side | lower side | share | strength |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 309 | 190, 291 to 327, 360, 162 | 251 to 283 | 299 to 320 | 336 to 356 | 1.57 | 1.49 | 0.04 | 0.08 | 0.00 | 0.00 | 0.00 |
| 319 | 194, 301 to 337, 370, 169 | 259 to 292 | 308 to 330 | 347 to 367 | 1.62 | 1.51 | 0.01 | 0.35 | 0.00 | 0.00 | 0.00 |
| 329 | 198, 310 to 348, 381, 176 | 267 to 301 | 318 to 340 | 357 to 377 | 1.62 | 0.97 | 0.18 | 0.95 | 0.13 | 0.10 | 0.13 |
| 339 | 201, 320 to 358, 391, 183 | 275 to 310 | 327 to 351 | 368 to 388 | 1.57 | 0.38 | 0.47 | 1.39 | 0.43 | 0.29 | 0.43 |
| 344 (best) | 203, 324 to 364, 396, 187 | 279 to 315 | 332 to 356 | 373 to 393 | 1.55 | 0.08 | 0.59 | 1.43 | 0.48 | 0.52 | 0.48 |
| 349 (real middle) | 205, 329 to 369, 401, 190 | 284 to 319 | 337 to 361 | 379 to 398 | 1.54 | 0.03 | 0.55 | 1.29 | 0.41 | 0.47 | 0.41 |
| 359 | 209, 339 to 379, 412, 197 | 292 to 329 | 347 to 371 | 389 to 408 | 1.50 | 0.02 | 0.47 | 0.96 | 0.21 | 0.09 | 0.21 |
| 369 | 212, 348 to 390, 422, 204 | 300 to 338 | 357 to 381 | 400 to 418 | 1.26 | 0.25 | 0.28 | 0.39 | 0.01 | 0.00 | 0.01 |
| 379 | 216, 358 to 400, 432, 211 | 309 to 347 | 366 to 392 | 411 to 428 | 0.94 | 0.48 | 0.06 | 0.03 | 0.00 | 0.00 | 0.00 |
| 389 | 219, 367 to 411, 442, 218 | 317 to 356 | 376 to 402 | 421 to 438 | 0.61 | 0.53 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |

The two sides with the bands laid on the parts as they really are (medians of the by-eye rectangles):

| offset in the channel | upper | stripe | lower | upper - stripe | lower - stripe |
|---|---|---|---|---|---|
| 8 | 1.51 | 0.00 | 0.57 | 1.51 | 0.57 |
| 4 | 1.60 | 0.00 | 0.61 | 1.60 | 0.61 |
| 1 | 1.68 | 0.00 | 0.65 | 1.68 | 0.65 |

## robot_snap2, the orange barrel: the hand

In the fixed colors' mask the upper body is one blob with the hand: box (33, 50, 541, 332), 60924 px, 508 px wide; one barrel at its bottom row is 144 px wide, so the blob is 3.5 barrels wide (a piece may be 0.4 to 1.6). Hand and upper body: they part after 4 px are taken off every edge (a bridge about 8 px wide).

Stage 1 cuts a blob that wide into barrel-wide pieces. The pieces that hold part of the upper body:

- Current (no horizon clip): the piece in columns 301 to 437, top row 50, is refused `above_horizon`. No piece kept for stage 4.
- No-correction and With-correction (rows above the horizon cleared): the piece in columns 255 to 437, top row 77, is refused `too_far` (one barrel with its base on the row that top row predicts, 78, is 0.8 px wide). No piece kept for stage 4.

## robot_snap2, the orange barrel: which orange window would paint the lid and the lower body (every pixel, no patch rule)

| orange hue up to | orange saturation from | lid | upper | lower | hand above | orange px in the whole frame |
|---|---|---|---|---|---|---|
| 13 | 140 | 7 % | 96 % | 28 % | 95 % | 66808 |
| 13 | 120 | 7 % | 96 % | 54 % | 96 % | 86908 |
| 13 | 100 | 7 % | 96 % | 88 % | 96 % | 98382 |
| 13 | 80 | 7 % | 97 % | 91 % | 96 % | 104441 |
| 16 | 140 | 98 % | 96 % | 29 % | 98 % | 79250 |
| 16 | 120 | 98 % | 97 % | 54 % | 99 % | 100417 |
| 16 | 100 | 98 % | 97 % | 89 % | 99 % | 112291 |
| 16 | 80 | 98 % | 97 % | 92 % | 99 % | 118548 |
| 20 | 140 | 100 % | 96 % | 29 % | 98 % | 79649 |
| 20 | 120 | 100 % | 97 % | 54 % | 99 % | 100912 |
| 20 | 100 | 100 % | 97 % | 89 % | 99 % | 112865 |
| 20 | 80 | 100 % | 97 % | 92 % | 99 % | 119194 |

## robot_snap2, the orange barrel: what-ifs on the mask (stages 1 to 10, default numbers, on the fixed colors' mask changed by hand)

The parts are painted by eye from the picture (inside the by-eye box: orange where q is over 0.3; the stripe is the rest of the stripe's rows). "Hand taken off" clears the pixels of the hand's blob outside the by-eye box.

| stripe painted blue | lower body painted orange | lid painted orange | hand taken off | boxes on the barrel (overlap with the by-eye box) | else, what the reason log says there |
|---|---|---|---|---|---|
| no | no | no | no | none | `piece/above_horizon` x 2, e.g. (143, 50, 301, 331) {'top_row': 50}; `piece/width` x 1, e.g. (341, 204, 358, 398) {'expected_w': 187.8}; `cap/width` (body read as orange) x 3, e.g. (341, 350, 396, 392) {'expected_w': 627.4} |
| yes | no | no | no | none | `piece/above_horizon` x 1, e.g. (157, 50, 415, 392) {'top_row': 50}; `piece/width` x 1, e.g. (341, 204, 358, 398) {'expected_w': 187.8}; `stripe/width` (body read as orange) x 6, e.g. (250, 331, 262, 362) {'core_h': 24.0, 'expected_w': 186.5}; `stripe/area` (body read as blue) x 1, e.g. (246, 358, 248, 360) {'area': 3}; `barrel/slice_not_full` (body read as orange) x 1, e.g. (304, 332, 337, 368) {'expected_w': 190.7}; `barrel/side_unexplained` (body read as orange) x 1, e.g. (341, 331, 396, 368) {'expected_w': 187.2} |
| no | yes | no | no | none | `piece/above_horizon` x 2, e.g. (143, 50, 301, 331) {'top_row': 50}; `piece/width` x 2, e.g. (241, 350, 400, 480) {'expected_w': 627.4}; `cap/width` (body read as orange) x 2, e.g. (241, 350, 400, 410) {'expected_w': 627.4} |
| yes | yes | no | no | orange (207, 204, 434, 410) det2 ['top_inferred'], overlap 0.78 [barrel (whole_stripe)] |  |
| no | no | yes | no | none | `piece/above_horizon` x 1, e.g. (256, 50, 437, 332) {'top_row': 50}; `cap/width` (body read as orange) x 2, e.g. (341, 350, 396, 392) {'expected_w': 627.4} |
| yes | no | yes | no | none | `piece/above_horizon` x 1, e.g. (157, 50, 415, 392) {'top_row': 50}; `stripe/width` (body read as orange) x 6, e.g. (250, 331, 262, 362) {'core_h': 24.0, 'expected_w': 186.5}; `stripe/area` (body read as blue) x 1, e.g. (246, 358, 248, 360) {'area': 3}; `barrel/slice_not_full` (body read as orange) x 1, e.g. (304, 332, 337, 368) {'expected_w': 190.7}; `barrel/side_unexplained` (body read as orange) x 1, e.g. (341, 331, 396, 368) {'expected_w': 187.2}; `cap/width` (body read as orange) x 2, e.g. (341, 350, 396, 392) {'expected_w': 627.4} |
| no | yes | yes | no | none | `piece/above_horizon` x 1, e.g. (256, 50, 437, 332) {'top_row': 50}; `piece/width` x 1, e.g. (241, 350, 400, 480) {'expected_w': 627.4}; `cap/width` (body read as orange) x 1, e.g. (241, 350, 400, 410) {'expected_w': 627.4} |
| yes | yes | yes | no | orange (207, 204, 434, 410) det2 ['top_inferred'], overlap 0.78 [barrel (whole_stripe)] |  |
| no | no | no | yes | none | `piece/width` x 1, e.g. (341, 204, 358, 398) {'expected_w': 187.8}; `piece/stripeless` (body read as orange) x 1, e.g. (228, 198, 408, 381); `cap/not_hidden` (body read as orange) x 1, e.g. (228, 198, 408, 332) {'hidden_frac': 0.0}; `cap/width` (body read as orange) x 3, e.g. (341, 350, 396, 392) {'expected_w': 627.4} |
| yes | no | no | yes | orange (228, 198, 408, 392) det2 ['occluded'], overlap 0.92 [barrel (body_span)] |  |
| no | yes | no | yes | none | `piece/width` x 2, e.g. (241, 350, 400, 480) {'expected_w': 627.4}; `piece/stripeless` (body read as orange) x 1, e.g. (228, 198, 408, 381); `cap/not_hidden` (body read as orange) x 1, e.g. (228, 198, 408, 332) {'hidden_frac': 0.0}; `cap/width` (body read as orange) x 2, e.g. (241, 350, 400, 410) {'expected_w': 627.4} |
| yes | yes | no | yes | orange (228, 198, 408, 410) det2, overlap 1.00 [barrel (whole_stripe)] |  |
| no | no | yes | yes | none | `piece/stripeless` (body read as orange) x 1, e.g. (228, 198, 408, 381); `cap/not_hidden` (body read as orange) x 1, e.g. (228, 198, 408, 332) {'hidden_frac': 0.0}; `cap/width` (body read as orange) x 2, e.g. (341, 350, 396, 392) {'expected_w': 627.4} |
| yes | no | yes | yes | orange (228, 198, 408, 392) det2 ['occluded'], overlap 0.92 [barrel (body_span)] |  |
| no | yes | yes | yes | none | `piece/width` x 1, e.g. (241, 350, 400, 480) {'expected_w': 627.4}; `piece/stripeless` (body read as orange) x 1, e.g. (228, 198, 408, 381); `cap/not_hidden` (body read as orange) x 1, e.g. (228, 198, 408, 332) {'hidden_frac': 0.0}; `cap/width` (body read as orange) x 1, e.g. (241, 350, 400, 410) {'expected_w': 627.4} |
| yes | yes | yes | yes | orange (228, 198, 408, 410) det2, overlap 1.00 [barrel (whole_stripe)] |  |

## robot_snap2, the orange barrel: what-ifs on stage 11

**(a) Stage 11's floor lowered to this barrel's own strength (0.47 in place of 1.15).** For looking: it shows what the rest of the chain would do with the candidate. At that floor the frame has 3 candidates (1 at 1.15); on the barrel: 1.

- orange at row 344, column 342: strength 0.45, share 0.52; passes stage 11's two checks; orange part 1.07; around the box, in d: left 0.91, right 1.04, above 0.27, below 1.06. Predicted box (249, 203, 436, 396), stripe rows 324 to 364. Channel: upper 1.52, stripe 0.0, lower 0.62; d 0.78.
  - Painted 16470 px. Parts painted after it, orange / blue %: hand above 95 / 0; lid 20 / 0; upper 96 / 3; stripe 1 / 99; lower 55 / 16; table below 0 / 0. Stages 1 to 10 on that mask: orange (210, 204, 435, 400) det2 ['top_inferred'], overlap with the by-eye box 0.75

**(b) The stripe against the upper body alone (the one-sided reading of L-c, allowed on every row instead of the frame-cut rows only).** Best point on the barrel: row 344, column 314, strength 1.45 (floor 1.15). The frame then has 2 one-sided candidates; on the barrel: 1.

- orange at row 345, column 318: strength 1.45, share 1.00; passes stage 11's two checks; orange part 1.52; around the box, in d: left 0.97, right 1.02, above 0.38, below 1.06. Predicted box (225, 204, 412, 397).
  - Painted 21096 px. Parts painted after it, orange / blue %: hand above 95 / 0; lid 97 / 0; upper 96 / 3; stripe 0 / 99; lower 28 / 27; table below 0 / 0. Stages 1 to 10 on that mask: no box on the barrel. Reason log there: `piece/above_horizon` x 1, e.g. (157, 50, 415, 395) {'top_row': 50}; `stripe/width` (body read as orange) x 6, e.g. (250, 319, 262, 368) {'core_h': 37.0, 'expected_w': 185.9}; `stripe/area` (body read as orange) x 4, e.g. (333, 376, 337, 384) {'area': 17}; `stripe/height` (body read as blue) x 2, e.g. (277, 371, 352, 392) {'core_h': 15.0, 'expected_stripe_h': 42.7}; `barrel/body_min` (body read as blue) x 1, e.g. (272, 350, 396, 388) {'box': (210, 213, 427, 395), 'body_frac': 0.2, 'other_frac': 0.8}; `barrel/slice_not_full` (body read as orange) x 1, e.g. (304, 332, 337, 376) {'expected_w': 192.1}; `barrel/kept` (body read as orange) x 1, e.g. (341, 310, 396, 371) {'box': (341, 203, 533, 394), 'rule': 'body_span'}; `cap/width` (body read as orange) x 1, e.g. (250, 365, 262, 373) {'expected_w': 701.9}

**(c) The asymmetric sandwich of L-f** (upper side at 1.15, the lower side at a weaker bar, the weak side must be the lower one), through `pipeline.detect_frame`:

| lower side's bar | asymmetric candidates in the frame | on the barrel | boxes on the barrel |
|---|---|---|---|
| 0.95 | 0 | none | none |
| 0.8 | 0 | none | none |
| 0.65 | 0 | none | none |
| 0.5 | 0 | none | none |
| 0.45 | 0 | none | none |
| 0.4 | 1 | strength 1.193, painted 16384 px | orange (210, 204, 435, 400) contrast_asym ['top_inferred'], overlap 0.75 |
| 0.35 | 1 | strength 1.232, painted 16479 px | orange (210, 204, 435, 400) contrast_asym ['top_inferred'], overlap 0.75 |
| 0.2 | 1 | strength 1.319, painted 16196 px | orange (210, 204, 435, 400) contrast_asym ['top_inferred'], overlap 0.75 |

**(d) A smaller offset in the channel** (M2's idea; the rest of stage 11 as it is):

| offset | best strength on the barrel (share passing) | upper side | lower side |
|---|---|---|---|
| 8 | 0.48 at row 344 | 1.43 | 0.48 |
| 4 | 0.53 at row 343 | 1.53 | 0.53 |
| 1 | 0.56 at row 343 | 1.60 | 0.56 |

**(e) The stripe by structure (stage 11b of 2026-12-04, in no version):** a band the color step left unpainted, darker than the body, with the body color painted in at least 0.6 of both body bands. On the fixed colors' mask the frame has 2 such candidates; on the barrel: 0. At stage 11's best point (row 344, column 312), over the window: body color in the upper band 0.99, in the lower band 0.27 (needs 0.6 in each); paint in the stripe band 0.00 (at most 0.15); stripe brightness over the darker body band 0.60 (at most 0.85).

## robot_snap2, the orange barrel: the camera geometry

By eye the barrel's rows are {'top': 198, 'lid_near': 256, 'stripe_top': 331, 'stripe_bottom': 368, 'bottom': 410} and it is 180 px wide. Our camera (tilt 22.25) for a barrel that wide: top 200, stripe 316 to 354, bottom 386. From its top row (198): bottom 381, stripe 311 to 349. From its stripe's middle row (349): top 205, stripe 329 to 369, bottom 401, width 190.

Looking only: with f and the camera height kept, the tilt whose rows are nearest this barrel's is 24.00 degrees (ours 22.25) at 51 mm: top 198 (seen 198), lid_near 247 (seen 256), stripe_top 331 (seen 331), stripe_bottom 372 (seen 368), bottom 403 (seen 410), width 201 (seen 180); summed misfit 20 rows. Stage 11 with that camera: best strength on the barrel 0.46 at row 344 (upper side 1.39, lower side 0.46).

## robot_snap2, the orange barrel: the close-up rule and the body against the table

Close-up (stage 4): a piece is a close-up when its box reaches the frame bottom (its top at row 232 or lower) or its top row puts the stripe's bottom edge at or below row 480 (top at row 241 or lower). This barrel's top is at row 198: its top row puts the stripe at rows 311 to 349 and the bottom at 381. Its stripe is in view at rows 331 to 368 and its base at row 410, 70 rows above the frame bottom.

Body against the table (the proposer's second test), read on the box the geometry gives at the stripe's real middle row: body q 1.46, the table beside it {'right': 0.03} (dropped: {'left': 'barrel'}), score 1.44 (needs 0.5); its first test is a stage 11 candidate at 0.9.

## robot_snap2, the blue barrel: stage 11 as it reads it

Best point in the box where the width share passes: row 327, column 93, strength 1.22 (floor 1.15); the largest share anywhere in the box 0.99 (needs 0.5). There, over the window: upper side 1.35, lower side 1.23.

Down the middle column (111); the bands are the rows the geometry gives for a stripe middle on that row; U, S, L the band means in that column; upper and lower side, share and strength over the window:

| stripe middle row | predicted top, stripe, bottom, width | upper band | stripe band | lower band | U | S | L | upper side | lower side | share | strength |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 288 | 182, 272 to 305, 337, 148 | 234 to 264 | 278 to 298 | 313 to 334 | -0.21 | -0.14 | 1.38 | 0.16 | 0.00 | 0.00 | 0.00 |
| 298 | 186, 281 to 315, 348, 154 | 242 to 273 | 288 to 308 | 324 to 344 | -0.23 | -0.10 | 1.33 | 0.40 | 0.11 | 0.10 | 0.11 |
| 308 | 190, 291 to 326, 358, 161 | 250 to 282 | 298 to 319 | 335 to 355 | -0.22 | 0.49 | 0.90 | 0.83 | 0.38 | 0.32 | 0.38 |
| 318 | 194, 300 to 336, 369, 168 | 258 to 291 | 307 to 329 | 345 to 366 | -0.20 | 1.16 | 0.23 | 1.18 | 0.82 | 0.63 | 0.82 |
| 327 (best) | 197, 308 to 346, 379, 175 | 265 to 299 | 316 to 338 | 355 to 375 | -0.16 | 1.39 | 0.00 | 1.27 | 1.16 | 0.87 | 1.15 |
| 328 (real middle) | 197, 309 to 347, 380, 175 | 266 to 300 | 317 to 339 | 356 to 376 | -0.16 | 1.39 | 0.00 | 1.26 | 1.16 | 0.87 | 1.14 |
| 338 | 201, 319 to 357, 390, 182 | 275 to 309 | 327 to 350 | 367 to 387 | -0.11 | 1.21 | 0.00 | 0.93 | 0.90 | 0.73 | 0.87 |
| 348 | 205, 328 to 368, 400, 189 | 283 to 318 | 336 to 360 | 378 to 397 | 0.20 | 0.69 | 0.00 | 0.40 | 0.47 | 0.43 | 0.39 |
| 358 | 208, 338 to 378, 411, 196 | 291 to 328 | 346 to 370 | 388 to 407 | 0.62 | 0.15 | 0.00 | 0.00 | 0.09 | 0.00 | 0.00 |
| 368 | 212, 347 to 389, 421, 203 | 300 to 337 | 356 to 380 | 399 to 417 | 0.97 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

The two sides with the bands laid on the parts as they really are (medians of the by-eye rectangles):

| offset in the channel | upper | stripe | lower | upper - stripe | lower - stripe |
|---|---|---|---|---|---|
| 8 | -0.16 | 1.33 | 0.00 | -1.50 | -1.33 |
| 4 | -0.17 | 1.42 | 0.00 | -1.60 | -1.42 |
| 1 | -0.18 | 1.50 | 0.00 | -1.68 | -1.50 |

# robot_snap0

## robot_snap0, the orange barrel: its parts (by-eye box (212, 226, 438, 480); rows by eye {'top': 226, 'lid_near': 298, 'stripe_top': 412, 'stripe_bottom': 460})

| part | should be | R, G, B | hue, saturation, brightness | q | too dark for stage 11 (under 25) | on the corrected picture: hue, saturation, brightness | the fixed colors | the wider windows, every pixel | the fixed colors on the corrected picture | the wider windows on the corrected picture, every pixel |
|---|---|---|---|---|---|---|---|---|---|---|
| lid (245, 232, 395, 292) | orange | [236, 165, 96] | [15, 150, 236] | 0.84 | 0 % | [17, 121, 212] | 4 / 0 | 63 / 0 | 0 / 0 | 25 / 0 |
| upper (225, 320, 425, 402) | orange | [151, 70, 26] | [11, 211, 151] | 1.54 | 0 % | [12, 199, 136] | 95 / 0 | 96 / 0 | 87 / 0 | 95 / 0 |
| stripe (245, 418, 395, 454) | blue | [38, 38, 38] | [0, 0, 39] | 0.0 | 0 % | [108, 55, 44] | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 2 |
| lower (260, 464, 385, 480) | orange | [68, 45, 40] | [6, 107, 68] | 0.47 | 0 % | [165, 73, 61] | 3 / 0 | 3 / 0 | 0 / 0 | 0 / 0 |

Painted shares are orange / blue, in % of the rectangle.

## robot_snap0, Current

Boxes: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated']. The followed run gives the same boxes as the plain run: True.

### the orange barrel

Final boxes on it: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated'], overlap 0.91.

- Stages 1 to 10, pass 1 (called by `pipeline.detect_frame`). Parts painted in the mask it read, orange / blue %: lid 4 / 0; upper 95 / 0; stripe 0 / 0; lower 3 / 0. Boxes it made on the barrel: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 19, e.g. (311, 222, 352, 451) {'expected_w': 224.7}
  - `cap/width` (body read as orange) x 5, e.g. (311, 222, 352, 230) {'expected_w': 224.4}
- Stage 11 (`contrast.add_boxes`): 0 candidates in the frame; on this barrel: none.

## robot_snap0, No-correction

Boxes: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated']. The followed run gives the same boxes as the plain run: True.

### the orange barrel

Final boxes on it: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated'], overlap 0.91.

- Stages 1 to 10, pass 1 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: lid 4 / 0; upper 95 / 0; stripe 0 / 0; lower 3 / 0. Boxes it made on the barrel: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 19, e.g. (311, 222, 352, 451) {'expected_w': 224.7}
  - `cap/width` (body read as orange) x 5, e.g. (311, 222, 352, 230) {'expected_w': 224.4}
- Stages 1 to 10, pass 2 (called by `stage12.run`). Parts painted in the mask it read, orange / blue %: lid 4 / 0; upper 95 / 0; stripe 0 / 0; lower 3 / 0. Boxes it made on the barrel: orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 19, e.g. (311, 222, 352, 451) {'expected_w': 224.7}
  - `cap/width` (body read as orange) x 5, e.g. (311, 222, 352, 230) {'expected_w': 224.4}
- Stage 11 (`stack.run`): 1 candidates in the frame; on this barrel: orange at row 441, column 316: strength 1.21, share 0.92; one-sided; refused: found_already.
- Candidates asked for by `cutout.outlines` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `contrast_oneside.extend` (floor 1.15): 1 in the frame; on this barrel: orange at row 441, column 316: strength 1.21, share 0.92; one-sided; refused: found_already.
- Candidates asked for by `stack.run` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `bodytable.propose` (floor 0.9): 0 in the frame; on this barrel: none.
- Body against the table: 0 candidates looked at; on this barrel: none. Boxes it added in the frame: none.
- Stage 12: learned from the boxes orange (211, 248, 439, 480) det1 ['bottom_inferred', 'truncated']; notes {'refs': [1], 'd': 1.004, 'n_bg': 28, 'flood': {1: 0.0003}, 'painted': 76}. Its paint before any clump rule, parts orange / blue %: lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; whole frame 88 orange px, 0 blue px. Paint kept: lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0. Boxes added: none.

## robot_snap0, With-correction

Boxes: orange (211, 248, 438, 480) det1 ['bottom_inferred', 'truncated']. The followed run gives the same boxes as the plain run: True.

### the orange barrel

Final boxes on it: orange (211, 248, 438, 480) det1 ['bottom_inferred', 'truncated'], overlap 0.91.

- Stages 1 to 10, pass 1 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: lid 25 / 0; upper 95 / 0; stripe 0 / 0; lower 0 / 0. Boxes it made on the barrel: orange (211, 248, 438, 480) det1 ['bottom_inferred', 'truncated'].
  - `piece/width` x 3, e.g. (288, 224, 337, 457) {'expected_w': 229.0}
  - `cap/width` (body read as orange) x 3, e.g. (288, 224, 337, 244) {'expected_w': 228.6}
- Stages 1 to 10, pass 2 (called by `stack.run`). Parts painted in the mask it read, orange / blue %: lid 61 / 0; upper 96 / 4; stripe 0 / 100; lower 1 / 99. Boxes it made on the barrel: orange (169, 223, 464, 480) det1 ['truncated'].
  - `piece/width` x 1, e.g. (352, 278, 361, 480) {'expected_w': 362.7}
  - `stripe/width` (body read as orange) x 5, e.g. (348, 410, 355, 470) {'core_h': 48.2, 'expected_w': 252.8}
  - `stripe/width` (body read as blue) x 1, e.g. (398, 296, 399, 341) {'core_h': 36.2, 'expected_w': 168.4}
  - `stripe/area` (body read as blue) x 1, e.g. (407, 442, 410, 445) {'area': 9}
  - `half/height` (body read as blue) x 1, e.g. (209, 223, 440, 413) {'core_h': 128.6, 'expected_stripe_h': 42.8}
- Stages 1 to 10, pass 3 (called by `stage12.run`). Parts painted in the mask it read, orange / blue %: lid 61 / 0; upper 96 / 4; stripe 0 / 100; lower 1 / 99. Boxes it made on the barrel: orange (169, 223, 464, 480) det1 ['truncated'].
  - `piece/width` x 1, e.g. (352, 278, 361, 480) {'expected_w': 362.7}
  - `stripe/width` (body read as orange) x 5, e.g. (348, 410, 355, 470) {'core_h': 48.2, 'expected_w': 252.8}
  - `stripe/width` (body read as blue) x 1, e.g. (398, 296, 399, 341) {'core_h': 36.2, 'expected_w': 168.4}
  - `stripe/area` (body read as blue) x 1, e.g. (407, 442, 410, 445) {'area': 9}
  - `half/height` (body read as blue) x 1, e.g. (209, 223, 440, 413) {'core_h': 128.6, 'expected_stripe_h': 42.8}
- Stage 11 (`stack.run`): 1 candidates in the frame; on this barrel: orange at row 441, column 316: strength 1.21, share 0.92; one-sided; painted 29605 px; orange part 1.53; around the box, in d: left 0.9, right 0.91, above 0.85, below None.
- Candidates asked for by `cutout.outlines` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `contrast_oneside.extend` (floor 1.15): 1 in the frame; on this barrel: orange at row 441, column 316: strength 1.21, share 0.92; one-sided; painted 29605 px; orange part 1.53; around the box, in d: left 0.9, right 0.91, above 0.85, below None.
- Candidates asked for by `stack.run` (floor 1.15): 0 in the frame; on this barrel: none.
- Candidates asked for by `bodytable.propose` (floor 0.9): 0 in the frame; on this barrel: none.
- Body against the table: 0 candidates looked at; on this barrel: none. Boxes it added in the frame: none.
- Stage 12: learned from the boxes orange (211, 248, 438, 480) det1 ['bottom_inferred', 'truncated']; notes {'refs': [1, 2], 'd': 1.057, 'n_bg': 4, 'flood': {1: 0.0005, 2: 0.4302}, 'painted': 136}. Its paint before any clump rule, parts orange / blue %: lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0; whole frame 136 orange px, 0 blue px. Paint kept: lid 0 / 0; upper 0 / 0; stripe 0 / 0; lower 0 / 0. Boxes added: none.
- The wider windows in barrel-sized patches: patches on this barrel: orange patch (211, 224, 438, 412), one barrel there is 197.3 px wide, 9121 new px: ok; orange patch (350, 471, 354, 472), one barrel there is 239.9 px wide, 2 new px: ok; blue patch (414, 376, 432, 397), one barrel there is 187.1 px wide, 26 new px: fill; blue patch (214, 381, 304, 474), one barrel there is 241.4 px wide, 271 new px: fill; blue patch (336, 413, 408, 459), one barrel there is 230.4 px wide, 171 new px: fill; blue patch (309, 422, 316, 424), one barrel there is 205.6 px wide, 11 new px: ok; blue patch (413, 461, 416, 464), one barrel there is 234.1 px wide, 8 new px: ok. Parts painted after the patch rule, orange / blue %: lid 25 / 0; upper 95 / 0; stripe 0 / 0; lower 0 / 0.

## robot_snap0, the orange barrel: stage 11 as it reads it

Best point in the box where the width share passes: row 226, column 212, strength -1.00 (floor 1.15); the largest share anywhere in the box 0.25 (needs 0.5). There, over the window: upper side 0.12, lower side 0.08.

Down the middle column (325); the bands are the rows the geometry gives for a stripe middle on that row; U, S, L the band means in that column; upper and lower side, share and strength over the window:

| stripe middle row | predicted top, stripe, bottom, width | upper band | stripe band | lower band | U | S | L | upper side | lower side | share | strength |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 226 (best) | 156, 214 to 239, 267, 104 | 185 to 208 | 219 to 234 | 245 to 264 | 0.21 | 0.83 | 1.08 | 0.00 | 0.17 | 0.00 | 0.00 |
| 396 | 221, 374 to 418, 448, 223 | 323 to 363 | 383 to 409 | 429 to 445 | 1.58 | 1.59 | 0.00 | 0.37 | 0.00 | 0.00 | 0.00 |
| 406 | 225, 383 to 428, 458, 230 | 332 to 372 | 392 to 419 | 439 to 455 | 1.56 | 1.16 | 0.00 | 0.86 | 0.07 | 0.03 | 0.07 |
| 416 | 228, 393 to 439, 468, 237 | 341 to 382 | 402 to 430 | 450 to 465 | 1.61 | 0.56 | 0.05 | 1.30 | 0.16 | 0.13 | 0.16 |
| 426 | 231, 403 to 449, 477, 244 | 349 to 391 | 412 to 440 | 461 to 474 | 1.61 | 0.07 | 0.35 | 1.47 | 0.31 | 0.09 | 0.31 |
| 436 (real middle) | 234, 412 to 459, 487, 251 | 358 to 401 | 422 to 450 | 471 to 480 | 1.61 | 0.00 | 0.48 | 1.34 | 0.33 | 0.23 | 0.33 |
| 446 | not read (a band is cut by the frame, or no barrel can stand there) | | | | | | | | | | |
| 456 | not read (a band is cut by the frame, or no barrel can stand there) | | | | | | | | | | |
| 466 | not read (a band is cut by the frame, or no barrel can stand there) | | | | | | | | | | |
| 476 | not read (a band is cut by the frame, or no barrel can stand there) | | | | | | | | | | |

The two sides with the bands laid on the parts as they really are (medians of the by-eye rectangles):

| offset in the channel | upper | stripe | lower | upper - stripe | lower - stripe |
|---|---|---|---|---|---|
| 8 | 1.54 | 0.00 | 0.47 | 1.54 | 0.47 |
| 4 | 1.64 | 0.00 | 0.51 | 1.64 | 0.51 |
| 1 | 1.73 | 0.00 | 0.53 | 1.73 | 0.53 |

