# M1b: the judged versions on the clean train photos (stage 1 only)

Made by `experiments/2026-12-20_m1b_warm_color/compare.py` from the boxes `check.py --clean` stored. No noise copies, no gate, no flicker run (the coordinator's triage).
Found is out of 219 placements, each barrel once. "Judge's" averages brightness 1 in (261 frames); "in scope" leaves it out (231 frames) and is what the entry rule reads.
Gained / lost are barrels per frame, in scope. Rule 1's numbers are the same in every leave-one-place-out fit, so its rows are held-out rows as they stand.

| version | what it adds | found, judge's | found, in scope | gained / lost | boxes off a barrel | clean-empty boxes | cluttered-empty boxes | against Current (judge's verdict, found, gained / lost) | held out | enters the finalists by the rule |
|---|---|---|---|---|---|---|---|---|---|---|
| **No-correction** (the base) | - | 187.00 | 192.50 | - | 3.80 | 0 | 0.00 | - | - | - |
| No-correction+light-following-blue | rule 1 (blue follows the light), size guard, add-only pass: the primary | 187.00 -> 187.44 (+0.44) | 192.50 -> 193.17 (+0.67) | 4 / 0 | 3.80 -> 3.80 | 0 | 0.00 -> 0.00 | PASS, 168.08 -> 187.44 (53 / 1) | yes (every fold gives these numbers) | YES |
| No-correction+light-following-blue-no-size-guard | rule 1 without the size guard, add-only pass | 187.00 -> 187.69 (+0.69) | 192.50 -> 193.42 (+0.92) | 5 / 0 | 3.80 -> 4.55 | 0 | 0.00 -> 0.00 | PASS, 168.08 -> 187.69 (54 / 1) | yes (every fold gives these numbers) | no: boxes off a barrel +0.75 |
| No-correction+light-following-blue-in-color-step | rule 1 with the size guard, painted in the color step | 187.00 -> 187.44 (+0.44) | 192.50 -> 193.17 (+0.67) | 4 / 0 | 3.80 -> 3.55 | 0 | 0.00 -> 0.00 | PASS, 168.08 -> 187.44 (53 / 1) | yes (every fold gives these numbers) | YES |
| No-correction+light-following-blue+bluer-than-sides | rules 1 and 2, size guard, add-only pass | 187.00 -> 187.44 (+0.44) | 192.50 -> 193.17 (+0.67) | 4 / 0 | 3.80 -> 3.97 | 0 | 0.00 -> 0.00 | PASS, 168.08 -> 187.44 (53 / 1) | no: fitted on all ten places | YES |
| No-correction+light-following-blue+bluer-than-sides (held out) | rules 1 and 2, size guard, add-only pass | 187.00 -> 187.44 (+0.44) | 192.50 -> 193.17 (+0.67) | 4 / 0 | 3.80 -> 3.97 | 0 | 0.00 -> 0.00 | - | yes (wood desk from the fit without it) | YES |
| **With-correction** (the base) | - | 192.61 | 198.50 | - | 2.83 | 0 | 0.45 | - | - | - |
| With-correction+light-following-blue | rule 1 (blue follows the light), size guard, add-only pass: the primary | 192.61 -> 192.61 (+0.00) | 198.50 -> 198.50 (+0.00) | 0 / 0 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | PASS, 168.08 -> 192.61 (69 / 5) | yes (every fold gives these numbers) | no: found +0.00, under +0.5; gained 0 against lost 0 |
| With-correction+light-following-blue-no-size-guard | rule 1 without the size guard, add-only pass | 192.61 -> 192.61 (+0.00) | 198.50 -> 198.50 (+0.00) | 0 / 0 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | PASS, 168.08 -> 192.61 (69 / 5) | yes (every fold gives these numbers) | no: found +0.00, under +0.5; gained 0 against lost 0 |
| With-correction+light-following-blue-in-color-step | rule 1 with the size guard, painted in the color step | 192.61 -> 192.36 (-0.25) | 198.50 -> 198.25 (-0.25) | 0 / 1 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | PASS, 168.08 -> 192.36 (69 / 6) | yes (every fold gives these numbers) | no: found -0.25, under +0.5; gained 0 against lost 1 |
| With-correction+light-following-blue+bluer-than-sides | rules 1 and 2, size guard, add-only pass | 192.61 -> 192.61 (+0.00) | 198.50 -> 198.50 (+0.00) | 0 / 0 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | PASS, 168.08 -> 192.61 (69 / 5) | no: fitted on all ten places | no: found +0.00, under +0.5; gained 0 against lost 0 |
| With-correction+light-following-blue+bluer-than-sides (held out) | rules 1 and 2, size guard, add-only pass | 192.61 -> 192.61 (+0.00) | 198.50 -> 198.50 (+0.00) | 0 / 0 | 2.83 -> 2.83 | 0 | 0.45 -> 0.45 | - | yes (wood desk from the fit without it) | no: found +0.00, under +0.5; gained 0 against lost 0 |

The entry rule (fixed by the coordinator before any item had a result): against its own base, brightness 1 out: found up by at least 0.5; gained at least three times lost; no box on a clean empty frame; boxes off a barrel up by at most 0.5; cluttered-empty boxes not up.
The last column applies that rule's numbers only. By this item's own plan (PREREG.md) the versions with rule 2 are STOPPED all the same: they find nothing the primary does not and add a box off a barrel; and no variant is proposed beyond the primary.

## Barrels found per frame, by warm-lamp set (in scope)

| version | lampwarm6_wood | lampwarm3_wood | lampwarm6_bathtile | lampwarm6_ottoman | lampwarm6_glass | mid lamps (8 sets) | cool lamps (5 sets) | window, overhead (7 sets) |
|---|---|---|---|---|---|---|---|---|
| No-correction | 15 of 21 | 15 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 107 of 132 | 80 of 87 | 151 of 168 |
| No-correction+light-following-blue | 16 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 109 of 132 | 80 of 87 | 151 of 168 |
| No-correction+light-following-blue-no-size-guard | 16 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 110 of 132 | 80 of 87 | 151 of 168 |
| No-correction+light-following-blue-in-color-step | 16 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 109 of 132 | 80 of 87 | 151 of 168 |
| No-correction+light-following-blue+bluer-than-sides | 16 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 109 of 132 | 80 of 87 | 151 of 168 |
| No-correction+light-following-blue+bluer-than-sides (held out) | 16 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 109 of 132 | 80 of 87 | 151 of 168 |
| With-correction | 17 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 112 of 132 | 83 of 87 | 155 of 168 |
| With-correction+light-following-blue | 17 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 112 of 132 | 83 of 87 | 155 of 168 |
| With-correction+light-following-blue-no-size-guard | 17 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 112 of 132 | 83 of 87 | 155 of 168 |
| With-correction+light-following-blue-in-color-step | 17 of 21 | 16 of 21 | 14 of 15 | 12 of 15 | 15 of 15 | 112 of 132 | 83 of 87 | 155 of 168 |
| With-correction+light-following-blue+bluer-than-sides | 17 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 112 of 132 | 83 of 87 | 155 of 168 |
| With-correction+light-following-blue+bluer-than-sides (held out) | 17 of 21 | 16 of 21 | 14 of 15 | 13 of 15 | 15 of 15 | 112 of 132 | 83 of 87 | 155 of 168 |

## Checks

- No-correction: this run's boxes equal the boxes stored on 2026-12-13 on 261 of 261 frames.
- With-correction: this run's boxes equal the boxes stored on 2026-12-13 on 261 of 261 frames.

## Every change, version by version (in scope)

### No-correction+light-following-blue against No-correction

Frames whose boxes differ from the base's: 4 of 231 in scope (4 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampmid3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampmid6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |

New or moved boxes: 4; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: warm 4.

### No-correction+light-following-blue-no-size-guard against No-correction

Frames whose boxes differ from the base's: 10 of 231 in scope (10 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampmid3_bathtile_occl_02 | 0 orange | occluded | missed -> found (gained) |
| 4A8B_lampmid3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampmid6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm6_ottoman_touch_01 | 0 blue |  | missed -> off (other) |
| 4A8B_lampwarm6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |

New or moved boxes: 10; of them not the one box on their barrel: 4. They are:

- 4A8B_lampmid6_wood_core_01: orange [334, 103, 368, 139] (warm), wrong_color
- 4A8B_lampmid6_wood_touch_02: orange [191, 107, 225, 144] (warm), nothing
- 4A8B_lampwarm6_bathtile_touch_01: orange [348, 108, 391, 150] (warm), wrong_color
- 4A8B_lampwarm6_wood_core_01: orange [188, 118, 238, 174] (warm), wrong_color

New or moved boxes by the step that drew them: warm 10.

### No-correction+light-following-blue-in-color-step against No-correction

Frames whose boxes differ from the base's: 18 of 231 in scope (18 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampmid3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampmid6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |

New or moved boxes: 27; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: body 1, contrast 3, det1 4, det2 19.

### No-correction+light-following-blue+bluer-than-sides against No-correction

Frames whose boxes differ from the base's: 5 of 231 in scope (5 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampmid3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampmid6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |

New or moved boxes: 5; of them not the one box on their barrel: 1. They are:

- 4A8B_lampwarm6_wood_cluster_01: orange [96, 113, 144, 162] (warm), wrong_color

New or moved boxes by the step that drew them: warm 5.

### No-correction+light-following-blue+bluer-than-sides (held out) against No-correction

Frames whose boxes differ from the base's: 5 of 231 in scope (5 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampmid3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampmid6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm3_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |
| 4A8B_lampwarm6_wood_held_01 | 0 blue | held no_stripe truncated | missed -> found (gained) |

New or moved boxes: 5; of them not the one box on their barrel: 1. They are:

- 4A8B_lampmid6_wood_occl_01: orange [235, 93, 256, 116] (warm), nothing

New or moved boxes by the step that drew them: warm 5.

### With-correction+light-following-blue against With-correction

Frames whose boxes differ from the base's: 0 of 231 in scope (0 of 261 with brightness 1).

No barrel changes state.

New or moved boxes: 0; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: none.

### With-correction+light-following-blue-no-size-guard against With-correction

Frames whose boxes differ from the base's: 1 of 231 in scope (1 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampwarm6_ottoman_clutter_01 | 1 blue | occluded | missed -> off (other) |

New or moved boxes: 1; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: warm 1.

### With-correction+light-following-blue-in-color-step against With-correction

Frames whose boxes differ from the base's: 3 of 231 in scope (3 of 261 with brightness 1).

| frame | barrel | flags | before -> after |
|---|---|---|---|
| 4A8B_lampwarm6_ottoman_edge_01 | 0 blue | truncated | found -> off (lost) |

New or moved boxes: 3; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: det2 3.

### With-correction+light-following-blue+bluer-than-sides against With-correction

Frames whose boxes differ from the base's: 0 of 231 in scope (0 of 261 with brightness 1).

No barrel changes state.

New or moved boxes: 0; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: none.

### With-correction+light-following-blue+bluer-than-sides (held out) against With-correction

Frames whose boxes differ from the base's: 0 of 231 in scope (0 of 261 with brightness 1).

No barrel changes state.

New or moved boxes: 0; of them not the one box on their barrel: 0.


New or moved boxes by the step that drew them: none.

