# L-d2: the nearer of two readings of a stripe (`x_low_seam`), judged (2026-12-13)

Made by `experiments/2026-12-12_ld2_bottom/compare.py` from the runs of `experiments/versions/check.py`. Train frames. The plan, the pass rule and
the stages: `PREREG.md` with amendment 1. "Not run" = dropped by the compute triage of amendment 1, not by a result.

## The table

| version | noise | found on clean photos (today 168.08) | against its base, clean | seeds PASS against today | count gate | flicker clause | edge moves |
|---|---|---|---|---|---|---|---|
| today_low | none (stage 1 only) | 168.06 (NO CLEAR DIFFERENCE against today) | 168.08 -> 168.06 (-0.02; gained 2, lost 7; NO CLEAR DIFFERENCE) | not run | not run | not run | not run |
| C1s_low | old | 185.92 (PASS against today) | 184.81 -> 185.92 (+1.11; gained 7, lost 9; NO CLEAR DIFFERENCE) | not run | not run | not run | not run |
| C1s_low | camera-matched | the same photos | the same | not run | not run | not run | not run |
| N10S1_low | none (stage 1 only) | 190.66 (PASS against today) | 189.17 -> 190.66 (+1.49; gained 7, lost 6; FAIL) | not run | not run | not run | not run |

"Edge moves" = barrels whose box edge moves over 10 % of the height across the eleven re-shot copies, of those with a box in two or more.

## Against its own base on the clean photos (and the entry rule of the C2 plan)

The C2 plan (`origin/wip/exp-c2`, `experiments/2026-12-13_c2/PREREG.md`) lets a piece in when, against its own base on the clean photos: found +0.5 or
more, gained at least three times lost, no box on a clean empty frame, boxes off a barrel up by at most 0.5, cluttered-empty boxes not up.

| version | base | found | gained / lost (barrels per frame) | boxes off a barrel | boxes on clean empty frames | cluttered-empty boxes | verdict | enters C2? |
|---|---|---|---|---|---|---|---|---|
| today_low | today | 168.08 -> 168.06 (-0.02) | 2 / 7 | 3.02 -> 3.13 | 0 | 0.00 -> 0.00 | NO CLEAR DIFFERENCE | no: found under +0.5; gained under three times lost |
| C1s_low | C1s | 184.81 -> 185.92 (+1.11) | 7 / 9 | 3.72 -> 3.83 | 0 | 0.00 -> 0.00 | NO CLEAR DIFFERENCE | no: gained under three times lost |
| N10S1_low | N10S1 | 189.17 -> 190.66 (+1.49) | 7 / 6 | 2.72 -> 2.22 | 0 | 0.45 -> 0.00 | FAIL | no: gained under three times lost |

## The four side-cut barrels (clean photos)

| frame, barrel | label bottom | allowed | version | base: box, bottom error | with the rule: box, bottom error | counts with the rule |
|---|---|---|---|---|---|---|
| `both_abpgray_edge_01`, blue | 260 | 11.0 | today_low | [589, 151, 640, 251] det2, -9 | [589, 151, 640, 251] det2, -9 | yes |
| `window_black_clutter_02`, orange | 247 | 10.3 | today_low | [539, 143, 640, 235] det2, -12 | [537, 145, 640, 238] det2, -9 | yes (was no) |
| `lampcool6_wood_core_01`, orange | 309 | 14.1 | today_low | [0, 171, 84, 289] contrast, -20 | [0, 171, 110, 310] contrast, +1 | yes (was no) |
| `lampwarm3_wood_core_01`, orange | 309 | 14.1 | today_low | no box | no box | no |
| `both_abpgray_edge_01`, blue | 260 | 11.0 | C1s_low | [589, 150, 640, 245] det2, -15 | [589, 150, 640, 250] det2, -10 | yes (was no) |
| `window_black_clutter_02`, orange | 247 | 10.3 | C1s_low | [539, 143, 640, 235] det2, -12 | [537, 145, 640, 238] det2, -9 | yes (was no) |
| `lampcool6_wood_core_01`, orange | 309 | 14.1 | C1s_low | [0, 169, 84, 289] contrast, -20 | [0, 170, 105, 307] contrast, -2 | yes (was no) |
| `lampwarm3_wood_core_01`, orange | 309 | 14.1 | C1s_low | [0, 160, 80, 291] contrast_edge, -18 | [0, 161, 80, 305] contrast_edge, -4 | yes (was no) |
| `both_abpgray_edge_01`, blue | 260 | 11.0 | N10S1_low | [589, 150, 640, 247] det2, -13 | [589, 150, 640, 250] det2, -10 | yes (was no) |
| `window_black_clutter_02`, orange | 247 | 10.3 | N10S1_low | [538, 145, 615, 239] contrast, -8 | [538, 146, 615, 242] contrast, -5 | yes |
| `lampcool6_wood_core_01`, orange | 309 | 14.1 | N10S1_low | [0, 170, 77, 288] det2, -21 | [0, 171, 86, 303] det2, -6 | yes (was no) |
| `lampwarm3_wood_core_01`, orange | 309 | 14.1 | N10S1_low | [0, 160, 80, 291] contrast_edge, -18 | [0, 161, 80, 305] contrast_edge, -4 | yes (was no) |

C1s_low: 4 of the four count with the rule (the pass rule asks for at least two).

## Stage 1: does C1s_low go on to the full check?

Against C1s on the clean photos: found 184.81 -> 185.92 (+1.11), gained 7, lost 9 (barrels per frame), boxes off a barrel 3.72 -> 3.83, boxes on clean empty frames 0, verdict NO CLEAR DIFFERENCE; 4 of the four barrels count.

**No.** The amendment asks for: found not lower, not FAIL, more gained than lost, no box on a clean empty frame, at least two of the four.

## How many boxes the rule moves (clean photos, brightness 1 left out)

| version | frames with any change | boxes the same | moved (same barrel, other edges) | gone | new | bottom edge of the moved boxes: down / up, median move |
|---|---|---|---|---|---|---|
| today_low | 37 of 231 | 344 | 47 | 1 | 2 | 22 / 0, +0 px |
| C1s_low | 99 of 231 | 298 | 130 | 0 | 4 | 105 / 0, +1 px |
| N10S1_low | 76 of 231 | 339 | 93 | 3 | 4 | 81 / 0, +1 px |

## The box bottoms the rule moves, against the labels (clean photos, brightness 1 left out)

Every labelled barrel with a box of its color on it before and after, where the box's bottom row changed. "In" = within the scorer's tolerance of the
label's bottom (a tenth of its height, at least 3 px). Barrels whose label bottom was estimated by hand are counted apart. Labels are read, never written.

| version | label bottom | bottoms moved | nearer the label | farther from it | out -> in (right) | in -> out (wrong) | in before and after | out before and after |
|---|---|---|---|---|---|---|---|---|
| today_low | seen | 19 | 8 | 10 | 2 | 6 | 11 | 0 |
| today_low | estimated by hand | 2 | 0 | 1 | 0 | 1 | 1 | 0 |
| C1s_low | seen | 95 | 63 | 30 | 4 | 8 | 83 | 0 |
| C1s_low | estimated by hand | 4 | 0 | 3 | 0 | 1 | 1 | 2 |
| N10S1_low | seen | 74 | 61 | 13 | 5 | 6 | 62 | 1 |
| N10S1_low | estimated by hand | 2 | 0 | 1 | 0 | 0 | 1 | 1 |

## The pass rule for C1s_low (PREREG.md as amended), item by item

1. Clean photos against C1s: found not lower, not FAIL, at least two of the four barrels: **yes** (+1.11, NO CLEAR DIFFERENCE, 4 of four).
2. and 3. Seeds, old noise: **not run**.
2. and 3. Seeds, camera-matched noise: **not run**.

today_low and N10S1_low: items 2, 3 and 4 were not run (stage 1 only).

## Barrels gained and lost against each base (clean photos)

### today_low against today

Gained 2, lost 7 (barrels per frame). Every change of a barrel's state:

- lost: `lampcool3_wood_occl_04` orange [181, 128, 238, 186]: found -> off
- lost: `lampcool6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampcool6_wood_core_01` orange [0, 168, 78, 309]: off -> found
- lost: `lampmid3_glass_core_01` orange [143, 112, 182, 152]: found -> off
- lost: `lampmid6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- lost: `lampmid6_wood_cluster_01` orange [270, 125, 322, 183]: found -> off
- lost: `lampwarm3_wood_cluster_01` orange [270, 125, 322, 183]: found -> off
- lost: `lampwarm6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `window_black_clutter_02` orange [530, 144, 640, 247]: off -> found

Frames where the boxes that are not the one box on a barrel changed:

- `lampwarm6_wood_occl_02`: {'wrong_color': 0, 'second': 0, 'nothing': 0} -> {'wrong_color': 1, 'second': 0, 'nothing': 0}

### C1s_low against C1s

Gained 7, lost 9 (barrels per frame). Every change of a barrel's state:

- gained: `both_abpgray_edge_01` blue [588, 150, 640, 260]: off -> found
- lost: `lampcool3_wood_occl_04` orange [181, 128, 238, 186]: found -> off
- lost: `lampcool6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampcool6_wood_core_01` orange [0, 168, 78, 309]: off -> found
- lost: `lampmid3_bathtile_touch_01` orange [285, 121, 337, 177]: found -> off
- lost: `lampmid3_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampmid3_ottoman_clutter_01` orange [313, 141, 401, 236]: missed -> found
- lost: `lampmid6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- lost: `lampmid6_wood_cluster_01` orange [270, 125, 322, 183]: found -> off
- gained: `lampmid6_wood_core_01` orange [0, 168, 78, 309]: missed -> found
- lost: `lampwarm3_wood_cluster_01` orange [270, 125, 322, 183]: found -> off
- gained: `lampwarm3_wood_core_01` orange [0, 168, 78, 309]: off -> found
- lost: `lampwarm6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampwarm6_wood_core_01` orange [0, 168, 78, 309]: missed -> found
- gained: `window_black_clutter_02` orange [530, 144, 640, 247]: off -> found
- lost: `window_glass_clutter_01` orange [520, 118, 579, 169]: found -> off

Frames where the boxes that are not the one box on a barrel changed:

- `lampwarm6_wood_occl_02`: {'wrong_color': 0, 'second': 0, 'nothing': 0} -> {'wrong_color': 1, 'second': 0, 'nothing': 0}

### N10S1_low against N10S1

Gained 7, lost 6 (barrels per frame). Every change of a barrel's state:

- gained: `both_abpgray_edge_01` blue [588, 150, 640, 260]: off -> found
- lost: `lampcool6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampcool6_wood_core_01` orange [0, 168, 78, 309]: off -> found
- lost: `lampmid3_glass_clutter_01` orange [520, 118, 579, 169]: found -> off
- lost: `lampmid3_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampmid3_ottoman_clutter_01` orange [313, 141, 401, 236]: off -> found
- lost: `lampmid6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampmid6_wood_core_01` orange [0, 168, 78, 309]: missed -> found
- gained: `lampwarm3_wood_core_01` orange [0, 168, 78, 309]: off -> found
- lost: `lampwarm6_glass_core_01` orange [143, 112, 182, 152]: found -> off
- gained: `lampwarm6_wood_core_01` orange [0, 168, 78, 309]: missed -> found
- other: `window_black_held_01` orange [0, 132, 48, 208]: missed -> off
- gained: `window_black_occl_03` blue [270, 157, 376, 275]: off -> found
- lost: `window_glass_core_01` orange [143, 112, 182, 152]: found -> off

Frames where the boxes that are not the one box on a barrel changed:

- `lampcool6_bathtile_neg_02`: {'wrong_color': 0, 'second': 0, 'nothing': 1} -> {'wrong_color': 0, 'second': 0, 'nothing': 0}
- `lampcool6_glass_clutter_01`: {'wrong_color': 0, 'second': 0, 'nothing': 1} -> {'wrong_color': 0, 'second': 0, 'nothing': 2}
- `lampcool6_glass_neg_02`: {'wrong_color': 0, 'second': 0, 'nothing': 1} -> {'wrong_color': 0, 'second': 0, 'nothing': 0}
- `lampmid3_ottoman_clutter_01`: {'wrong_color': 0, 'second': 1, 'nothing': 0} -> {'wrong_color': 0, 'second': 0, 'nothing': 0}

