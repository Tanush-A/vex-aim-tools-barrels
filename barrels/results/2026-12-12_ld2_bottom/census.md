# L-d2 step 2: the census of the risk (2026-12-12)

Train frames only, the clean photo, brightness 1 out. Measuring only. A cell `p (n)` = p placements (each barrel once, by the share of its
lights), n barrels per frame. `census.py --tables` writes this file from `census.json`.

## 1. Barrels the bottom of the frame cuts

A label whose bottom is within 2 rows of the frame's last row.

| version | barrels (placements) | found | own box, off | no box of its color | box bottom at the frame bottom | box bottom above it (how far) |
|---|---|---|---|---|---|---|
| today | 34 (14.00) | 24 | 0 | 10 | 23 | 1 (3) |
| C1s | 34 (14.00) | 24 | 0 | 10 | 23 | 1 (3) |
| N10S1 | 34 (14.00) | 31 | 0 | 3 | 31 | 0 (none) |

Every such barrel:

| version | frame | color | label | label flags | state | its box | drawn by | bottom set by | rows above the frame bottom |
|---|---|---|---|---|---|---|---|---|---|
| today | 4A8B_both_abpgray_close_01 | orange | [189, 250, 467, 480] | truncated | found | [188, 250, 466, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_both_abpgray_held_01 | blue | [97, 330, 514, 480] | held, no_stripe, truncated | found | [95, 331, 518, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_campus_light_held_01 | blue | [97, 332, 512, 479] |  | found | [98, 334, 505, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_campus_light_top_01 | orange | [160, 280, 493, 478] |  | found | [167, 281, 479, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampcool3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [118, 240, 355, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampcool3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| today | 4A8B_lampcool6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [126, 244, 390, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampcool6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [174, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampcool6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| today | 4A8B_lampcool6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [114, 270, 355, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampcool6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| today | 4A8B_lampmid3_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [127, 294, 386, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid3_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [170, 251, 435, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid3_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | found | [229, 272, 428, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [121, 243, 347, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| today | 4A8B_lampmid6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [124, 246, 390, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [169, 251, 435, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| today | 4A8B_lampmid6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [120, 242, 352, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampmid6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| today | 4A8B_lampwarm3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [124, 248, 338, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampwarm3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| today | 4A8B_lampwarm6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [124, 246, 390, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampwarm6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [167, 251, 436, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_lampwarm6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| today | 4A8B_lampwarm6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | missed | None |  |  | None |
| today | 4A8B_lampwarm6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| today | 4A8B_overheaddim_palewood_close_01 | orange | [291, 243, 566, 480] | truncated | found | [292, 241, 568, 477] | det1 | close-up (stage 4) | 3 |
| today | 4A8B_window_black_close_02 | orange | [154, 245, 426, 480] | truncated | found | [159, 258, 366, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_window_black_held_01 | orange | [90, 327, 521, 480] | held, truncated | found | [102, 335, 416, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_window_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [174, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_window_light_top_01 | orange | [163, 259, 452, 480] | bottom_estimated, no_stripe, truncated | found | [165, 261, 448, 480] | det1 | close-up (stage 4) | 0 |
| today | 4A8B_window_light_topstripe_01 | orange | [173, 240, 426, 480] | bottom_estimated, truncated | found | [177, 243, 423, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_both_abpgray_close_01 | orange | [189, 250, 467, 480] | truncated | found | [188, 250, 466, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_both_abpgray_held_01 | blue | [97, 330, 514, 480] | held, no_stripe, truncated | found | [95, 331, 518, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_campus_light_held_01 | blue | [97, 332, 512, 479] |  | found | [98, 334, 505, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_campus_light_top_01 | orange | [160, 280, 493, 478] |  | found | [167, 281, 479, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampcool3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [118, 240, 355, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampcool3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| C1s | 4A8B_lampcool6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [126, 244, 390, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampcool6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [174, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampcool6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| C1s | 4A8B_lampcool6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [114, 270, 355, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampcool6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| C1s | 4A8B_lampmid3_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [127, 294, 386, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid3_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [170, 251, 435, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid3_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | found | [229, 272, 428, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [121, 243, 347, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| C1s | 4A8B_lampmid6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [124, 246, 390, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [169, 251, 435, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| C1s | 4A8B_lampmid6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [120, 242, 352, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampmid6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| C1s | 4A8B_lampwarm3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [124, 248, 338, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampwarm3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| C1s | 4A8B_lampwarm6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [124, 246, 390, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampwarm6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [167, 251, 436, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_lampwarm6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| C1s | 4A8B_lampwarm6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | missed | None |  |  | None |
| C1s | 4A8B_lampwarm6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | missed | None |  |  | None |
| C1s | 4A8B_overheaddim_palewood_close_01 | orange | [291, 243, 566, 480] | truncated | found | [292, 241, 568, 477] | det1 | close-up (stage 4) | 3 |
| C1s | 4A8B_window_black_close_02 | orange | [154, 245, 426, 480] | truncated | found | [159, 258, 366, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_window_black_held_01 | orange | [90, 327, 521, 480] | held, truncated | found | [102, 335, 416, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_window_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [174, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_window_light_top_01 | orange | [163, 259, 452, 480] | bottom_estimated, no_stripe, truncated | found | [165, 261, 448, 480] | det1 | close-up (stage 4) | 0 |
| C1s | 4A8B_window_light_topstripe_01 | orange | [173, 240, 426, 480] | bottom_estimated, truncated | found | [177, 243, 423, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_both_abpgray_close_01 | orange | [189, 250, 467, 480] | truncated | found | [189, 251, 466, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_both_abpgray_held_01 | blue | [97, 330, 514, 480] | held, no_stripe, truncated | found | [95, 331, 519, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_campus_light_held_01 | blue | [97, 332, 512, 479] |  | found | [95, 333, 510, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_campus_light_top_01 | orange | [160, 280, 493, 478] |  | found | [168, 281, 476, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [113, 240, 357, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | found | [101, 336, 512, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [123, 245, 391, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [174, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | found | [224, 235, 474, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [112, 240, 357, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampcool6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | found | [99, 335, 512, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid3_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [122, 245, 393, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid3_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [171, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid3_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| N10S1 | 4A8B_lampmid3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [114, 240, 355, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | found | [102, 336, 511, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [121, 243, 394, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [170, 251, 433, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| N10S1 | 4A8B_lampmid6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [114, 240, 358, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampmid6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | found | [100, 335, 512, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampwarm3_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [113, 241, 354, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampwarm3_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | found | [102, 336, 508, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampwarm6_bathtile_close_01 | orange | [122, 242, 395, 480] | truncated | found | [124, 246, 389, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampwarm6_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [168, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampwarm6_ottoman_close_01 | orange | [218, 232, 470, 480] | truncated | missed | None |  |  | None |
| N10S1 | 4A8B_lampwarm6_wood_close_01 | blue | [109, 239, 358, 480] | truncated | found | [113, 241, 362, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_lampwarm6_wood_held_01 | blue | [97, 335, 514, 480] | held, no_stripe, truncated | found | [102, 336, 510, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_overheaddim_palewood_close_01 | orange | [291, 243, 566, 480] | truncated | found | [294, 242, 567, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_window_black_close_02 | orange | [154, 245, 426, 480] | truncated | found | [160, 245, 425, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_window_black_held_01 | orange | [90, 327, 521, 480] | held, truncated | found | [102, 331, 514, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_window_glass_close_01 | orange | [164, 249, 438, 480] | truncated | found | [174, 251, 434, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_window_light_top_01 | orange | [163, 259, 452, 480] | bottom_estimated, no_stripe, truncated | found | [166, 261, 449, 480] | det1 | close-up (stage 4) | 0 |
| N10S1 | 4A8B_window_light_topstripe_01 | orange | [173, 240, 426, 480] | bottom_estimated, truncated | found | [178, 243, 422, 480] | det1 | close-up (stage 4) | 0 |

## 2. Boxes that reach the bottom of the frame though their barrel does not

A box whose bottom is the frame's last row, on a barrel whose label ends above the last rows, or on no barrel.

| version | frame | box | color | drawn by | flags | on the barrel (label) | state of the box |
|---|---|---|---|---|---|---|---|
| today | 4A8B_campus_light_topstripe_01 | [230, 241, 463, 480] | orange | det1 | bottom_inferred, truncated | orange [221, 238, 468, 477] | found |
| today | 4A8B_lampwarm6_ottoman_core_01 | [166, 248, 282, 480] | orange | det1 | bottom_inferred, truncated | no barrel | nothing |
| today | 4A8B_overheaddim_palewood_core_01 | [235, 273, 564, 480] | orange | det1 | bottom_inferred, truncated | no barrel | nothing |
| C1s | 4A8B_campus_light_topstripe_01 | [230, 241, 463, 480] | orange | det1 | bottom_inferred, truncated | orange [221, 238, 468, 477] | found |
| C1s | 4A8B_lampwarm6_ottoman_core_01 | [166, 248, 282, 480] | orange | det1 | bottom_inferred, truncated | no barrel | nothing |
| C1s | 4A8B_overheaddim_palewood_core_01 | [235, 273, 564, 480] | orange | det1 | bottom_inferred, truncated | no barrel | nothing |
| N10S1 | 4A8B_campus_light_topstripe_01 | [230, 242, 458, 480] | orange | det1 | bottom_inferred, truncated | orange [221, 238, 468, 477] | found |

Boxes at the frame bottom, per version: today: 24 on a barrel the frame bottom cuts, 3 not; C1s: 24 on a barrel the frame bottom cuts, 3 not; N10S1: 31 on a barrel the frame bottom cuts, 1 not.

## 3. Barrels a side of the frame cuts (and the bottom does not)

A label that touches the left or the right side of the frame.

| version | frame | color | label | state | its box | drawn by | rule | bottom set by | stripe | read at row | predicted bottom | seen bottom | drawn | label bottom | error | allowed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| today | 4A8B_both_abpgray_edge_01 | blue | [588, 150, 640, 260] | found | [589, 151, 640, 251] | det2 | hidden_side | seen | [595, 191, 640, 220] | 204.5 | 240.9 | 251 | 251 | 260 | -9 | 11.0 |
| today | 4A8B_lampcool3_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| today | 4A8B_lampcool6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 131, 28, 192] | det2 | hidden_side | seen | [0, 154, 24, 173] | 163.5 | 190.8 | 192 | 192 | 196 | -4 | 6.9 |
| today | 4A8B_lampcool6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 39, 239] | det2 | hidden_side | seen | [0, 180, 35, 206] | 193.5 | 227.7 | 239 | 239 | 237 | +2 | 9.2 |
| today | 4A8B_lampcool6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 140, 42, 226] | contrast | hidden_side | seen | [0, 174, 39, 200] | 186.5 | 219.2 | 226 | 226 | 229 | -3 | 8.8 |
| today | 4A8B_lampcool6_wood_core_01 | orange | [0, 168, 78, 309] | off | [0, 171, 84, 289] | contrast | hidden_side | predicted | [0, 218, 73, 269] | 245.5 | 288.8 | 310 | 289 | 309 | -20 | 14.1 |
| today | 4A8B_lampmid3_bathtile_edge_01 | blue | [0, 127, 31, 196] | missed | none | | | | | | | | | 196 | | 6.9 |
| today | 4A8B_lampmid3_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 146, 39, 238] | det2 | hidden_side | seen | [0, 180, 34, 206] | 193.5 | 227.7 | 238 | 238 | 237 | +1 | 9.2 |
| today | 4A8B_lampmid3_ottoman_edge_01 | blue | [0, 141, 43, 229] | missed | none | | | | | | | | | 229 | | 8.8 |
| today | 4A8B_lampmid3_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| today | 4A8B_lampmid6_bathtile_edge_01 | blue | [0, 127, 31, 196] | missed | none | | | | | | | | | 196 | | 6.9 |
| today | 4A8B_lampmid6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 147, 38, 237] | det2 | hidden_side | seen | [0, 181, 34, 206] | 193.5 | 227.7 | 237 | 237 | 237 | +0 | 9.2 |
| today | 4A8B_lampmid6_ottoman_edge_01 | blue | [0, 141, 43, 229] | off | [0, 149, 36, 219] | det2 | thin_frame | seen | [14, 173, 32, 197] | 192.5 | 226.5 | 219 | 219 | 229 | -10 | 8.8 |
| today | 4A8B_lampmid6_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| today | 4A8B_lampwarm3_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| today | 4A8B_lampwarm6_bathtile_edge_01 | blue | [0, 127, 31, 196] | missed | none | | | | | | | | | 196 | | 6.9 |
| today | 4A8B_lampwarm6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 147, 37, 237] | det2 | hidden_side | seen | [0, 180, 34, 207] | 193.5 | 227.7 | 237 | 237 | 237 | +0 | 9.2 |
| today | 4A8B_lampwarm6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 136, 67, 225] | contrast | body_span | seen | [0, 172, 47, 201] | 185.5 | 218.0 | 225 | 225 | 229 | -4 | 8.8 |
| today | 4A8B_lampwarm6_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| today | 4A8B_overheaddim_palewood_clutter_01 | orange | [557, 134, 640, 216] | found | [557, 136, 640, 211] | det2 | whole_stripe | predicted | [560, 167, 640, 190] | 179.5 | 210.7 | 294 | 211 | 216 | -5 | 8.2 |
| today | 4A8B_overheaddim_palewood_edge_01 | blue | [0, 131, 35, 199] | missed | none | | | | | | | | | 199 | | 6.8 |
| today | 4A8B_window_abpwhite_occlx_14 | orange | [0, 120, 45, 179] | found | [0, 119, 52, 180] | contrast | body_span | seen | [0, 144, 41, 159] | 151.5 | 175.8 | 180 | 180 | 179 | +1 | 5.9 |
| today | 4A8B_window_abpwhite_occlx_17 | blue | [0, 124, 19, 183] | found | [0, 128, 16, 185] | det2 | thin_frame | seen | [0, 149, 13, 162] | 155.5 | 180.8 | 185 | 185 | 183 | +2 | 5.9 |
| today | 4A8B_window_black_close_02 | orange | [0, 132, 51, 207] | missed | none | | | | | | | | | 207 | | 7.5 |
| today | 4A8B_window_black_clutter_02 | blue | [0, 135, 73, 212] | missed | none | | | | | | | | | 212 | | 7.7 |
| today | 4A8B_window_black_clutter_02 | orange | [530, 144, 640, 247] | off | [539, 143, 640, 235] | det2 | whole_stripe | predicted | [540, 188, 640, 213] | 199.5 | 234.9 | 275 | 235 | 247 | -12 | 10.3 |
| today | 4A8B_window_black_held_01 | orange | [0, 132, 48, 208] | missed | none | | | | | | | | | 208 | | 7.6 |
| today | 4A8B_window_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 39, 228] | det2 | hidden_side | predicted | [0, 180, 35, 206] | 193.5 | 227.7 | 242 | 228 | 237 | -9 | 9.2 |
| today | 4A8B_window_light_edge_01 | blue | [0, 133, 34, 198] | found | [0, 132, 32, 197] | det2 | hidden_side | seen | [0, 158, 27, 174] | 165.5 | 193.3 | 197 | 197 | 198 | -1 | 6.5 |
| C1s | 4A8B_both_abpgray_edge_01 | blue | [588, 150, 640, 260] | off | [589, 150, 640, 245] | det2 | hidden_side | blend | [595, 191, 640, 220] | 204.5 | 240.9 | 251 | 245 | 260 | -15 | 11.0 |
| C1s | 4A8B_lampcool3_wood_core_01 | orange | [0, 168, 78, 309] | found | [0, 172, 80, 297] | contrast_edge | hidden_side | blend | [0, 220, 70, 272] | 246.5 | 290.0 | 301 | 297 | 309 | -12 | 14.1 |
| C1s | 4A8B_lampcool6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 129, 28, 192] | det2 | hidden_side | seen | [0, 154, 24, 173] | 163.5 | 190.8 | 192 | 192 | 196 | -4 | 6.9 |
| C1s | 4A8B_lampcool6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 144, 39, 230] | det2 | hidden_side | blend | [0, 180, 35, 206] | 193.5 | 227.7 | 239 | 230 | 237 | -7 | 9.2 |
| C1s | 4A8B_lampcool6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 139, 42, 224] | contrast | hidden_side | blend | [0, 174, 39, 200] | 186.5 | 219.2 | 226 | 224 | 229 | -5 | 8.8 |
| C1s | 4A8B_lampcool6_wood_core_01 | orange | [0, 168, 78, 309] | off | [0, 169, 84, 289] | contrast | hidden_side | predicted | [0, 218, 73, 269] | 245.5 | 288.8 | 310 | 289 | 309 | -20 | 14.1 |
| C1s | 4A8B_lampmid3_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 127, 30, 192] | contrast_edge | hidden_side | blend | [0, 152, 26, 173] | 163.5 | 190.8 | 193 | 192 | 196 | -4 | 6.9 |
| C1s | 4A8B_lampmid3_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 39, 231] | det2 | hidden_side | blend | [0, 180, 34, 206] | 193.5 | 227.7 | 238 | 231 | 237 | -6 | 9.2 |
| C1s | 4A8B_lampmid3_ottoman_edge_01 | blue | [0, 141, 43, 229] | missed | none | | | | | | | | | 229 | | 8.8 |
| C1s | 4A8B_lampmid3_wood_core_01 | orange | [0, 168, 78, 309] | found | [0, 170, 80, 295] | contrast_edge | hidden_side | blend | [0, 220, 72, 272] | 246.5 | 290.0 | 305 | 295 | 309 | -14 | 14.1 |
| C1s | 4A8B_lampmid6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 127, 31, 194] | contrast_edge | hidden_side | blend | [0, 152, 27, 173] | 163.5 | 190.8 | 195 | 194 | 196 | -2 | 6.9 |
| C1s | 4A8B_lampmid6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 38, 232] | det2 | hidden_side | blend | [0, 181, 34, 206] | 193.5 | 227.7 | 237 | 232 | 237 | -5 | 9.2 |
| C1s | 4A8B_lampmid6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 144, 36, 222] | det2 | thin_frame | blend | [14, 173, 32, 197] | 192.5 | 226.5 | 219 | 222 | 229 | -7 | 8.8 |
| C1s | 4A8B_lampmid6_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| C1s | 4A8B_lampwarm3_wood_core_01 | orange | [0, 168, 78, 309] | off | [0, 160, 80, 291] | contrast_edge | hidden_side | blend | [0, 220, 77, 270] | 245.5 | 288.8 | 306 | 291 | 309 | -18 | 14.1 |
| C1s | 4A8B_lampwarm6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 126, 31, 194] | contrast_edge | hidden_side | blend | [0, 152, 27, 174] | 163.5 | 190.8 | 195 | 194 | 196 | -2 | 6.9 |
| C1s | 4A8B_lampwarm6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 37, 232] | det2 | hidden_side | blend | [0, 180, 34, 207] | 193.5 | 227.7 | 237 | 232 | 237 | -5 | 9.2 |
| C1s | 4A8B_lampwarm6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 136, 67, 223] | contrast | body_span | blend | [0, 172, 47, 201] | 185.5 | 218.0 | 225 | 223 | 229 | -6 | 8.8 |
| C1s | 4A8B_lampwarm6_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| C1s | 4A8B_overheaddim_palewood_clutter_01 | orange | [557, 134, 640, 216] | found | [557, 135, 640, 211] | det2 | whole_stripe | predicted | [560, 167, 640, 190] | 179.5 | 210.7 | 294 | 211 | 216 | -5 | 8.2 |
| C1s | 4A8B_overheaddim_palewood_edge_01 | blue | [0, 131, 35, 199] | missed | none | | | | | | | | | 199 | | 6.8 |
| C1s | 4A8B_window_abpwhite_occlx_14 | orange | [0, 120, 45, 179] | found | [0, 119, 52, 179] | contrast | body_span | blend | [0, 144, 41, 159] | 151.5 | 175.8 | 180 | 179 | 179 | +0 | 5.9 |
| C1s | 4A8B_window_abpwhite_occlx_17 | blue | [0, 124, 19, 183] | found | [0, 124, 16, 184] | det2 | thin_frame | blend | [0, 149, 13, 162] | 155.5 | 180.8 | 185 | 184 | 183 | +1 | 5.9 |
| C1s | 4A8B_window_black_close_02 | orange | [0, 132, 51, 207] | found | [0, 133, 49, 201] | body | hidden_side | predicted | [0, 161, 49, 181] | 171.5 | 200.8 | 216 | 201 | 207 | -6 | 7.5 |
| C1s | 4A8B_window_black_clutter_02 | blue | [0, 135, 73, 212] | found | [0, 136, 71, 208] | stage12 | whole_stripe | predicted | [0, 165, 64, 187] | 177.5 | 208.2 | 224 | 208 | 212 | -4 | 7.7 |
| C1s | 4A8B_window_black_clutter_02 | orange | [530, 144, 640, 247] | off | [539, 143, 640, 235] | det2 | whole_stripe | predicted | [540, 188, 640, 213] | 199.5 | 234.9 | 282 | 235 | 247 | -12 | 10.3 |
| C1s | 4A8B_window_black_held_01 | orange | [0, 132, 48, 208] | found | [0, 133, 46, 202] | body | hidden_side | blend | [0, 161, 46, 181] | 171.5 | 200.8 | 211 | 202 | 208 | -6 | 7.6 |
| C1s | 4A8B_window_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 144, 39, 228] | det2 | hidden_side | predicted | [0, 180, 35, 206] | 193.5 | 227.7 | 242 | 228 | 237 | -9 | 9.2 |
| C1s | 4A8B_window_light_edge_01 | blue | [0, 133, 34, 198] | found | [0, 130, 32, 196] | det2 | hidden_side | blend | [0, 158, 27, 174] | 165.5 | 193.3 | 197 | 196 | 198 | -2 | 6.5 |
| N10S1 | 4A8B_both_abpgray_edge_01 | blue | [588, 150, 640, 260] | off | [589, 150, 640, 247] | det2 | hidden_side | blend | [595, 190, 640, 220] | 205.5 | 242.1 | 251 | 247 | 260 | -13 | 11.0 |
| N10S1 | 4A8B_lampcool3_wood_core_01 | orange | [0, 168, 78, 309] | found | [0, 171, 80, 295] | contrast_edge | hidden_side | blend | [8, 220, 70, 269] | 245.5 | 288.8 | 301 | 295 | 309 | -14 | 14.1 |
| N10S1 | 4A8B_lampcool6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 127, 31, 194] | det2 | hidden_side | blend | [0, 154, 28, 172] | 163.0 | 190.2 | 196 | 194 | 196 | -2 | 6.9 |
| N10S1 | 4A8B_lampcool6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 144, 43, 229] | det2 | hidden_side | blend | [0, 180, 36, 206] | 192.5 | 226.5 | 238 | 229 | 237 | -8 | 9.2 |
| N10S1 | 4A8B_lampcool6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 136, 48, 224] | det2 | hidden_side | blend | [0, 174, 41, 197] | 186.5 | 219.2 | 227 | 224 | 229 | -5 | 8.8 |
| N10S1 | 4A8B_lampcool6_wood_core_01 | orange | [0, 168, 78, 309] | off | [0, 170, 77, 288] | det2 | hidden_side | predicted | [0, 219, 73, 266] | 244.5 | 287.7 | 480 | 288 | 309 | -21 | 14.1 |
| N10S1 | 4A8B_lampmid3_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 127, 28, 193] | det2 | hidden_side | blend | [0, 154, 26, 172] | 163.5 | 190.8 | 194 | 193 | 196 | -3 | 6.9 |
| N10S1 | 4A8B_lampmid3_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 144, 40, 229] | det2 | hidden_side | blend | [0, 180, 36, 206] | 192.5 | 226.5 | 238 | 229 | 237 | -8 | 9.2 |
| N10S1 | 4A8B_lampmid3_ottoman_edge_01 | blue | [0, 141, 43, 229] | missed | none | | | | | | | | | 229 | | 8.8 |
| N10S1 | 4A8B_lampmid3_wood_core_01 | orange | [0, 168, 78, 309] | found | [0, 170, 80, 295] | contrast_edge | hidden_side | blend | [0, 221, 69, 272] | 246.5 | 290.0 | 305 | 295 | 309 | -14 | 14.1 |
| N10S1 | 4A8B_lampmid6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 127, 29, 192] | det2 | hidden_side | seen | [0, 153, 27, 172] | 163.5 | 190.8 | 192 | 192 | 196 | -4 | 6.9 |
| N10S1 | 4A8B_lampmid6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 40, 232] | det2 | hidden_side | blend | [0, 181, 35, 206] | 193.5 | 227.7 | 237 | 232 | 237 | -5 | 9.2 |
| N10S1 | 4A8B_lampmid6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 141, 48, 223] | det2 | hidden_side | blend | [0, 173, 38, 200] | 186.5 | 219.2 | 224 | 223 | 229 | -6 | 8.8 |
| N10S1 | 4A8B_lampmid6_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| N10S1 | 4A8B_lampwarm3_wood_core_01 | orange | [0, 168, 78, 309] | off | [0, 160, 80, 291] | contrast_edge | hidden_side | blend | [0, 220, 77, 270] | 245.5 | 288.8 | 306 | 291 | 309 | -18 | 14.1 |
| N10S1 | 4A8B_lampwarm6_bathtile_edge_01 | blue | [0, 127, 31, 196] | found | [0, 128, 27, 190] | det2 | thin_frame | seen | [14, 155, 24, 170] | 162.5 | 189.6 | 190 | 190 | 196 | -6 | 6.9 |
| N10S1 | 4A8B_lampwarm6_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 39, 232] | det2 | hidden_side | blend | [0, 180, 35, 207] | 193.5 | 227.7 | 237 | 232 | 237 | -5 | 9.2 |
| N10S1 | 4A8B_lampwarm6_ottoman_edge_01 | blue | [0, 141, 43, 229] | found | [0, 136, 67, 223] | contrast | body_span | blend | [0, 172, 47, 200] | 185.5 | 218.0 | 225 | 223 | 229 | -6 | 8.8 |
| N10S1 | 4A8B_lampwarm6_wood_core_01 | orange | [0, 168, 78, 309] | missed | none | | | | | | | | | 309 | | 14.1 |
| N10S1 | 4A8B_overheaddim_palewood_clutter_01 | orange | [557, 134, 640, 216] | found | [557, 135, 640, 211] | det2 | whole_stripe | predicted | [560, 166, 640, 190] | 179.5 | 210.7 | 224 | 211 | 216 | -5 | 8.2 |
| N10S1 | 4A8B_overheaddim_palewood_edge_01 | blue | [0, 131, 35, 199] | missed | none | | | | | | | | | 199 | | 6.8 |
| N10S1 | 4A8B_window_abpwhite_occlx_14 | orange | [0, 120, 45, 179] | found | [0, 119, 43, 179] | det2 |  | half stripe or cap |  |  |  |  | 179 | 179 | +0 | 5.9 |
| N10S1 | 4A8B_window_abpwhite_occlx_17 | blue | [0, 124, 19, 183] | found | [0, 124, 20, 184] | det2 | thin_frame | blend | [0, 149, 14, 162] | 155.5 | 180.8 | 186 | 184 | 183 | +1 | 5.9 |
| N10S1 | 4A8B_window_black_close_02 | orange | [0, 132, 51, 207] | found | [0, 131, 48, 200] | stage12 | hidden_side | predicted | [13, 161, 47, 179] | 170.5 | 199.6 | 212 | 200 | 207 | -7 | 7.5 |
| N10S1 | 4A8B_window_black_clutter_02 | blue | [0, 135, 73, 212] | found | [0, 135, 74, 208] | stage12 | whole_stripe | predicted | [0, 165, 67, 187] | 177.5 | 208.2 | 224 | 208 | 212 | -4 | 7.7 |
| N10S1 | 4A8B_window_black_clutter_02 | orange | [530, 144, 640, 247] | found | [538, 145, 615, 239] | contrast | whole_stripe | predicted | [538, 186, 615, 216] | 202.5 | 238.5 | 267 | 239 | 247 | -8 | 10.3 |
| N10S1 | 4A8B_window_black_held_01 | orange | [0, 132, 48, 208] | missed | none | | | | | | | | | 208 | | 7.6 |
| N10S1 | 4A8B_window_glass_edge_01 | blue | [0, 145, 40, 237] | found | [0, 145, 39, 230] | det2 | hidden_side | blend | [0, 180, 35, 206] | 193.5 | 227.7 | 239 | 230 | 237 | -7 | 9.2 |
| N10S1 | 4A8B_window_light_edge_01 | blue | [0, 133, 34, 198] | found | [0, 130, 32, 197] | det2 | hidden_side | blend | [0, 158, 28, 174] | 165.5 | 193.3 | 198 | 197 | 198 | -1 | 6.5 |

| version | side-cut barrels (placements) | found (placements) |
|---|---|---|
| today | 29 (14.00) | 13 (6.75) |
| C1s | 29 (14.00) | 21 (10.08) |
| N10S1 | 29 (14.00) | 21 (10.08) |

## 4. The predicted bottom against the label, for every box drawn from a stripe

Every box of the stripe step that is the own box of a barrel whose label has a seen bottom (not `bottom_estimated`, not `occluded`, not cut
by the frame bottom). Error = the row minus the label's bottom row, as a share of the label's height (negative = too high). The scorer allows 10 %.
Three readings of the same stripe: the row the detector uses (the median row of the stripe's pixels), the stripe's lowest row read as its
bottom seam, and the seen bottom of the body.

| version | how the stripe is seen | boxes | predicted bottom: median error | share of boxes beyond 10 % | lowest-row reading: median error | beyond 10 % | seen bottom: median error | beyond 10 % | the nearer of the two readings: median error | beyond 10 % | boxes where the lowest row reads nearer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| today | partly, inside the frame (under 0.8 wide), farther | 36 | +0.2 % | 0 of 36 | -2.3 % | 1 of 36 | -1.9 % | 4 of 36 | +0.7 % | 1 of 36 | 8 |
| today | partly, inside the frame (under 0.8 wide), near (label 85 px tall or more) | 8 | -4.9 % | 0 of 8 | -5.7 % | 0 of 8 | -2.1 % | 2 of 8 | -3.8 % | 0 of 8 | 3 |
| today | the frame side cuts the stripe, farther | 4 | -6.8 % | 0 of 4 | -4.5 % | 0 of 4 | +0.9 % | 1 of 4 | -4.3 % | 0 of 4 | 3 |
| today | the frame side cuts the stripe, near (label 85 px tall or more) | 11 | -10.4 % | 11 of 11 | -7.0 % | 1 of 11 | +0.0 % | 1 of 11 | -7.0 % | 1 of 11 | 11 |
| today | whole (at least 0.8 of a barrel wide), farther | 200 | -2.7 % | 1 of 200 | -3.1 % | 6 of 200 | +0.0 % | 17 of 200 | -2.2 % | 6 of 200 | 70 |
| today | whole (at least 0.8 of a barrel wide), near (label 85 px tall or more) | 41 | -5.8 % | 1 of 41 | -3.8 % | 0 of 41 | +0.6 % | 2 of 41 | -3.8 % | 0 of 41 | 41 |
| C1s | partly, inside the frame (under 0.8 wide), farther | 47 | +0.2 % | 1 of 47 | -1.9 % | 1 of 47 | -2.0 % | 5 of 47 | +1.1 % | 1 of 47 | 12 |
| C1s | partly, inside the frame (under 0.8 wide), near (label 85 px tall or more) | 9 | -4.9 % | 1 of 9 | -5.7 % | 0 of 9 | -2.1 % | 2 of 9 | -3.7 % | 0 of 9 | 4 |
| C1s | the frame side cuts the stripe, farther | 10 | -7.5 % | 0 of 10 | -4.3 % | 0 of 10 | +1.0 % | 3 of 10 | -4.3 % | 0 of 10 | 9 |
| C1s | the frame side cuts the stripe, near (label 85 px tall or more) | 14 | -11.4 % | 14 of 14 | -6.8 % | 1 of 14 | -0.6 % | 1 of 14 | -6.8 % | 1 of 14 | 14 |
| C1s | whole (at least 0.8 of a barrel wide), farther | 204 | -2.7 % | 0 of 204 | -3.1 % | 6 of 204 | +0.0 % | 20 of 204 | -2.2 % | 6 of 204 | 70 |
| C1s | whole (at least 0.8 of a barrel wide), near (label 85 px tall or more) | 41 | -5.8 % | 1 of 41 | -3.8 % | 0 of 41 | +0.6 % | 3 of 41 | -3.8 % | 0 of 41 | 41 |
| N10S1 | partly, inside the frame (under 0.8 wide), farther | 85 | -0.6 % | 1 of 85 | -3.1 % | 1 of 85 | -2.4 % | 23 of 85 | +0.0 % | 2 of 85 | 11 |
| N10S1 | partly, inside the frame (under 0.8 wide), near (label 85 px tall or more) | 16 | -5.7 % | 3 of 16 | -5.7 % | 0 of 16 | -1.6 % | 4 of 16 | -4.9 % | 0 of 16 | 7 |
| N10S1 | the frame side cuts the stripe, farther | 7 | -7.2 % | 0 of 7 | -5.8 % | 0 of 7 | +0.0 % | 1 of 7 | -5.8 % | 0 of 7 | 6 |
| N10S1 | the frame side cuts the stripe, near (label 85 px tall or more) | 13 | -11.4 % | 13 of 13 | -7.0 % | 1 of 13 | -1.2 % | 1 of 13 | -7.0 % | 1 of 13 | 13 |
| N10S1 | whole (at least 0.8 of a barrel wide), farther | 160 | -2.8 % | 1 of 160 | -4.1 % | 1 of 160 | +0.0 % | 16 of 160 | -2.3 % | 1 of 160 | 40 |
| N10S1 | whole (at least 0.8 of a barrel wide), near (label 85 px tall or more) | 42 | -5.8 % | 0 of 42 | -4.3 % | 1 of 42 | -0.3 % | 5 of 42 | -4.3 % | 0 of 42 | 37 |

## 5. Which reading set the bottom of a stripe box, and does the bottom pass

The same boxes as in 4 (labels with a seen bottom). 'Passes' = the bottom is within the scorer's tenth of the label's height.

| version | bottom set by | boxes | drawn bottom passes | the seen bottom would pass | the predicted bottom would pass |
|---|---|---|---|---|---|
| today | seen | 271 | 265 | 265 | 265 |
| today | predicted | 29 | 27 | 8 | 27 |
| C1s | seen | 124 | 124 | 124 | 124 |
| C1s | blend | 167 | 165 | 160 | 157 |
| C1s | predicted | 34 | 32 | 7 | 32 |
| N10S1 | seen | 122 | 122 | 122 | 122 |
| N10S1 | blend | 158 | 154 | 147 | 142 |
| N10S1 | predicted | 43 | 40 | 4 | 40 |

## 6. The nearer of the two readings against the middle-row reading (the stop check of PREREG.md)

The same boxes as in 4, measured with no rule on. A predicted bottom is 'in' when it is within the scorer's tolerance of the label's bottom (a tenth
of the label's height, at least 3 px). Moved in = out with the middle-row reading and in with the nearer of the two. Moved out = the reverse.

| version | how the stripe is seen | boxes | the reading changes | moved in | moved out |
|---|---|---|---|---|---|
| today | partly, inside the frame (under 0.8 wide), farther | 36 | 8 | 0 | 1 |
| today | partly, inside the frame (under 0.8 wide), near (label 85 px tall or more) | 8 | 3 | 0 | 0 |
| today | the frame side cuts the stripe, farther | 4 | 3 | 0 | 0 |
| today | the frame side cuts the stripe, near (label 85 px tall or more) | 11 | 11 | 10 | 0 |
| today | whole (at least 0.8 of a barrel wide), farther | 200 | 70 | 1 | 6 |
| today | whole (at least 0.8 of a barrel wide), near (label 85 px tall or more) | 41 | 41 | 1 | 0 |
| today | **all** | 300 | 136 | **12** | **7** |
| C1s | partly, inside the frame (under 0.8 wide), farther | 47 | 12 | 1 | 1 |
| C1s | partly, inside the frame (under 0.8 wide), near (label 85 px tall or more) | 9 | 4 | 1 | 0 |
| C1s | the frame side cuts the stripe, farther | 10 | 9 | 0 | 0 |
| C1s | the frame side cuts the stripe, near (label 85 px tall or more) | 14 | 14 | 13 | 0 |
| C1s | whole (at least 0.8 of a barrel wide), farther | 204 | 70 | 0 | 6 |
| C1s | whole (at least 0.8 of a barrel wide), near (label 85 px tall or more) | 41 | 41 | 1 | 0 |
| C1s | **all** | 325 | 150 | **16** | **7** |
| N10S1 | partly, inside the frame (under 0.8 wide), farther | 85 | 11 | 0 | 1 |
| N10S1 | partly, inside the frame (under 0.8 wide), near (label 85 px tall or more) | 16 | 7 | 3 | 0 |
| N10S1 | the frame side cuts the stripe, farther | 7 | 6 | 0 | 0 |
| N10S1 | the frame side cuts the stripe, near (label 85 px tall or more) | 13 | 13 | 12 | 0 |
| N10S1 | whole (at least 0.8 of a barrel wide), farther | 160 | 40 | 1 | 1 |
| N10S1 | whole (at least 0.8 of a barrel wide), near (label 85 px tall or more) | 42 | 37 | 0 | 0 |
| N10S1 | **all** | 323 | 114 | **16** | **2** |

Over the three versions: moved in 44, moved out 16.
