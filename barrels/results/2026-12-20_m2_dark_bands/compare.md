# M2, the dark-band reading: the clean train photos

Made by `experiments/2026-12-20_m2_dark_bands/compare.py` from the runs of `run_clean.sh`. Train frames only. "Judge" = `check.py`'s count over all 261 train frames (219 placements, brightness 1 averaged in). "In scope" = the 231 frames without brightness 1, each placement once (`counting.tally`). A box off a barrel = on no barrel, a second box, or the wrong color; weighted per arrangement.

## The one table

| version | found, judge (base -> version) | found, in scope | gained / lost (in scope, barrels per frame) | boxes off a barrel, in scope | clean-empty boxes | cluttered-empty boxes | ottoman | black table | lamp 3 elsewhere | entry rule |
|---|---|---|---|---|---|---|---|---|---|---|
| `Current+dark-band-channel` | 168.08 -> 170.08 (+2.00), NO CLEAR DIFFERENCE | 172.47 -> 174.47 (+2.00) of 219 | 8 / 0 | 3.35 -> 3.95 (+0.60) | 0 -> 0 | 0.00 -> 0.20 | 8.00 -> 10.00 of 15 | 5.00 -> 5.00 of 26 | 41.00 -> 41.00 of 51 | does not enter |
| `No-correction+dark-band-channel` | 187.00 -> 189.00 (+2.00), NO CLEAR DIFFERENCE | 192.50 -> 194.50 (+2.00) of 219 | 8 / 0 | 3.80 -> 4.40 (+0.60) | 0 -> 0 | 0.00 -> 0.20 | 10.75 -> 12.75 of 15 | 18.00 -> 18.00 of 26 | 46.00 -> 46.00 of 51 | does not enter |
| `With-correction+dark-band-channel` | 192.61 -> 194.22 (+1.61), NO CLEAR DIFFERENCE | 198.50 -> 200.00 (+1.50) of 219 | 6 / 0 | 2.83 -> 4.43 (+1.60) | 0 -> 0 | 0.45 -> 0.85 | 11.25 -> 12.75 of 15 | 22.00 -> 22.00 of 26 | 45.67 -> 45.67 of 51 | does not enter |
| `No-correction+dark-band-channel-offset8` | 187.00 -> 187.75 (+0.75), NO CLEAR DIFFERENCE | 192.50 -> 193.25 (+0.75) of 219 | 3 / 0 | 3.80 -> 4.00 (+0.20) | 0 -> 0 | 0.00 -> 0.20 | 10.75 -> 11.50 of 15 | 18.00 -> 18.00 of 26 | 46.00 -> 46.00 of 51 | reference: the offset left at 8 |
| `No-correction+dark-band-channel-no-ratio` | 187.00 -> 190.25 (+3.25), NO CLEAR DIFFERENCE | 192.50 -> 195.75 (+3.25) of 219 | 10 / 0 | 3.80 -> 4.60 (+0.80) | 0 -> 0 | 0.00 -> 0.20 | 10.75 -> 13.00 of 15 | 18.00 -> 18.00 of 26 | 46.00 -> 46.00 of 51 | reference: no band-ratio condition |

The entry rule (finalists' plan, 2026-12-20), in scope against the own base: found up by at least 0.5 placements; gained at least three times lost; no box on a clean empty frame; boxes off a barrel up by at most 0.5; boxes on cluttered empty frames not up.

Against Current (the judge's count): `No-correction+dark-band-channel` 189.00 (+20.92, PASS, 57 gained / 1 lost, boxes off a barrel 3.02 -> 4.4); `With-correction+dark-band-channel` 194.22 (+26.14, PASS, 76 gained / 5 lost, boxes off a barrel 3.02 -> 4.66).

## Every frame that changes

### `Current+dark-band-channel` against Current: 7 of 231 in-scope frames draw other boxes

| frame | barrels gained | barrels lost | states (base -> version) | boxes the version draws and the base does not |
|---|---|---|---|---|
| lampmid3_ottoman_clutter_01 | 1 | 0 | 0 found, 1 loose, 3 missed, 0 off a barrel -> 1 found, 1 loose, 2 missed, 0 off a barrel | orange [305, 142, 400, 232] (contrast) |
| lampmid3_ottoman_core_01 | 3 | 0 | 0 found, 0 loose, 4 missed, 0 off a barrel -> 3 found, 0 loose, 1 missed, 0 off a barrel | orange [161, 167, 281, 304] (contrast); blue [81, 132, 160, 209] (contrast); blue [281, 114, 316, 157] (contrast) |
| lampmid3_ottoman_touch_01 | 2 | 0 | 0 found, 0 loose, 3 missed, 0 off a barrel -> 2 found, 0 loose, 1 missed, 0 off a barrel | blue [204, 128, 268, 194] (contrast); blue [261, 128, 324, 195] (contrast) |
| lampwarm6_glass_clutter_01 | 0 | 0 | 4 found, 0 loose, 0 missed, 1 off a barrel -> 4 found, 0 loose, 0 missed, 2 off a barrel | orange [588, 104, 625, 140] (contrast) |
| lampwarm6_glass_neg_02 | 0 | 0 | 0 found, 0 loose, 0 missed, 0 off a barrel -> 0 found, 0 loose, 0 missed, 1 off a barrel | orange [584, 103, 623, 138] (contrast) |
| lampwarm6_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 0 off a barrel -> 1 found, 0 loose, 0 missed, 1 off a barrel | orange [588, 104, 627, 140] (contrast) |
| lampwarm6_ottoman_touch_01 | 2 | 0 | 1 found, 0 loose, 2 missed, 0 off a barrel -> 3 found, 0 loose, 0 missed, 0 off a barrel | orange [324, 127, 391, 198] (contrast); blue [191, 128, 263, 200] (contrast); blue [258, 128, 330, 201] (contrast) |

### `No-correction+dark-band-channel` against No-correction: 7 of 231 in-scope frames draw other boxes

| frame | barrels gained | barrels lost | states (base -> version) | boxes the version draws and the base does not |
|---|---|---|---|---|
| lampmid3_ottoman_clutter_01 | 1 | 0 | 0 found, 1 loose, 3 missed, 0 off a barrel -> 1 found, 1 loose, 2 missed, 0 off a barrel | orange [305, 142, 400, 232] (contrast) |
| lampmid3_ottoman_core_01 | 4 | 0 | 0 found, 0 loose, 4 missed, 0 off a barrel -> 4 found, 0 loose, 0 missed, 0 off a barrel | orange [161, 167, 281, 302] (contrast); orange [425, 126, 479, 186] (stage12); blue [81, 132, 160, 207] (contrast); blue [277, 114, 316, 158] (contrast) |
| lampmid3_ottoman_touch_01 | 2 | 0 | 0 found, 0 loose, 3 missed, 0 off a barrel -> 2 found, 1 loose, 0 missed, 0 off a barrel | orange [331, 127, 387, 189] (stage12); blue [204, 128, 268, 194] (contrast); blue [261, 128, 324, 195] (contrast) |
| lampwarm6_glass_clutter_01 | 0 | 0 | 4 found, 0 loose, 0 missed, 1 off a barrel -> 4 found, 0 loose, 0 missed, 2 off a barrel | orange [588, 104, 625, 140] (contrast) |
| lampwarm6_glass_neg_02 | 0 | 0 | 0 found, 0 loose, 0 missed, 0 off a barrel -> 0 found, 0 loose, 0 missed, 1 off a barrel | orange [584, 103, 623, 138] (contrast) |
| lampwarm6_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 0 off a barrel -> 1 found, 0 loose, 0 missed, 1 off a barrel | orange [588, 104, 627, 140] (contrast) |
| lampwarm6_ottoman_touch_01 | 1 | 0 | 2 found, 0 loose, 1 missed, 0 off a barrel -> 3 found, 0 loose, 0 missed, 0 off a barrel | orange [324, 127, 391, 197] (contrast); blue [191, 128, 263, 199] (contrast); blue [258, 128, 330, 200] (contrast) |

### `With-correction+dark-band-channel` against With-correction: 11 of 231 in-scope frames draw other boxes

| frame | barrels gained | barrels lost | states (base -> version) | boxes the version draws and the base does not |
|---|---|---|---|---|
| lampmid3_glass_neg_02 | 0 | 0 | 0 found, 0 loose, 0 missed, 0 off a barrel -> 0 found, 0 loose, 0 missed, 1 off a barrel | blue [585, 108, 623, 149] (contrast) |
| lampmid3_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 0 off a barrel -> 1 found, 0 loose, 0 missed, 2 off a barrel | orange [567, 103, 604, 135] (contrast); orange [598, 104, 626, 140] (stage12) |
| lampmid3_ottoman_clutter_01 | 0 | 0 | 1 found, 1 loose, 2 missed, 1 off a barrel -> 1 found, 1 loose, 2 missed, 1 off a barrel | blue [83, 138, 184, 240] (contrast) |
| lampmid3_ottoman_core_01 | 3 | 0 | 0 found, 0 loose, 4 missed, 0 off a barrel -> 3 found, 1 loose, 0 missed, 0 off a barrel | orange [160, 167, 281, 302] (contrast); orange [421, 127, 480, 198] (stage12); blue [81, 132, 160, 207] (contrast); blue [281, 114, 320, 158] (contrast) |
| lampmid3_ottoman_touch_01 | 2 | 0 | 0 found, 0 loose, 3 missed, 0 off a barrel -> 2 found, 1 loose, 0 missed, 0 off a barrel | orange [331, 127, 389, 191] (stage12); blue [204, 128, 267, 194] (contrast); blue [261, 128, 324, 195] (contrast) |
| lampmid6_glass_clutter_01 | 0 | 0 | 4 found, 0 loose, 0 missed, 1 off a barrel -> 4 found, 0 loose, 0 missed, 2 off a barrel | orange [587, 104, 624, 140] (stage12) |
| lampmid6_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 0 off a barrel -> 1 found, 0 loose, 0 missed, 1 off a barrel | orange [585, 104, 625, 140] (stage12) |
| lampwarm6_glass_clutter_01 | 0 | 0 | 4 found, 0 loose, 0 missed, 1 off a barrel -> 4 found, 0 loose, 0 missed, 2 off a barrel | orange [588, 104, 625, 140] (contrast) |
| lampwarm6_glass_neg_02 | 0 | 0 | 0 found, 0 loose, 0 missed, 0 off a barrel -> 0 found, 0 loose, 0 missed, 1 off a barrel | orange [584, 102, 623, 138] (contrast) |
| lampwarm6_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 0 off a barrel -> 1 found, 0 loose, 0 missed, 1 off a barrel | orange [588, 104, 627, 140] (contrast) |
| lampwarm6_ottoman_touch_01 | 1 | 0 | 2 found, 0 loose, 1 missed, 0 off a barrel -> 3 found, 0 loose, 0 missed, 0 off a barrel | blue [191, 128, 263, 199] (contrast); blue [258, 128, 328, 200] (contrast) |

### `No-correction+dark-band-channel-offset8` against No-correction: 3 of 231 in-scope frames draw other boxes

| frame | barrels gained | barrels lost | states (base -> version) | boxes the version draws and the base does not |
|---|---|---|---|---|
| lampmid3_ottoman_core_01 | 2 | 0 | 0 found, 0 loose, 4 missed, 0 off a barrel -> 2 found, 1 loose, 1 missed, 0 off a barrel | orange [161, 166, 279, 283] (stage12); orange [425, 126, 479, 186] (stage12); blue [81, 132, 160, 207] (contrast) |
| lampwarm6_glass_neg_02 | 0 | 0 | 0 found, 0 loose, 0 missed, 0 off a barrel -> 0 found, 0 loose, 0 missed, 1 off a barrel | orange [583, 103, 622, 138] (contrast) |
| lampwarm6_ottoman_touch_01 | 1 | 0 | 2 found, 0 loose, 1 missed, 0 off a barrel -> 3 found, 0 loose, 0 missed, 0 off a barrel | orange [324, 127, 391, 197] (contrast); blue [191, 128, 263, 199] (contrast); blue [258, 128, 330, 200] (contrast) |

### `No-correction+dark-band-channel-no-ratio` against No-correction: 11 of 231 in-scope frames draw other boxes

| frame | barrels gained | barrels lost | states (base -> version) | boxes the version draws and the base does not |
|---|---|---|---|---|
| lampcool6_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 0 off a barrel -> 1 found, 0 loose, 0 missed, 1 off a barrel | orange [579, 104, 617, 140] (contrast) |
| lampcool6_ottoman_clutter_01 | 0 | 0 | 4 found, 0 loose, 0 missed, 0 off a barrel -> 4 found, 0 loose, 0 missed, 0 off a barrel | blue [281, 114, 327, 165] (contrast) |
| lampmid3_glass_clutter_01 | 0 | 0 | 4 found, 0 loose, 0 missed, 0 off a barrel -> 4 found, 0 loose, 0 missed, 1 off a barrel | orange [580, 104, 611, 140] (contrast) |
| lampmid3_glass_occl_02 | 0 | 0 | 1 found, 0 loose, 0 missed, 1 off a barrel -> 1 found, 0 loose, 0 missed, 2 off a barrel | orange [542, 118, 592, 170] (stage12) |
| lampmid3_ottoman_clutter_01 | 1 | 0 | 0 found, 1 loose, 3 missed, 0 off a barrel -> 1 found, 1 loose, 2 missed, 0 off a barrel | orange [305, 142, 400, 232] (contrast) |
| lampmid3_ottoman_core_01 | 4 | 0 | 0 found, 0 loose, 4 missed, 0 off a barrel -> 4 found, 0 loose, 0 missed, 0 off a barrel | orange [161, 167, 281, 302] (contrast); orange [425, 126, 479, 186] (stage12); blue [81, 132, 160, 207] (contrast); blue [277, 114, 316, 158] (contrast) |
| lampmid3_ottoman_touch_01 | 2 | 0 | 0 found, 0 loose, 3 missed, 0 off a barrel -> 2 found, 1 loose, 0 missed, 0 off a barrel | orange [331, 127, 387, 189] (stage12); blue [204, 128, 268, 194] (contrast); blue [261, 128, 324, 195] (contrast) |
| lampmid6_ottoman_clutter_01 | 1 | 0 | 3 found, 0 loose, 1 missed, 0 off a barrel -> 4 found, 0 loose, 0 missed, 0 off a barrel | blue [281, 114, 326, 166] (contrast) |
| lampwarm6_glass_neg_02 | 0 | 0 | 0 found, 0 loose, 0 missed, 0 off a barrel -> 0 found, 0 loose, 0 missed, 1 off a barrel | orange [582, 103, 621, 138] (contrast) |
| lampwarm6_ottoman_touch_01 | 1 | 0 | 2 found, 0 loose, 1 missed, 0 off a barrel -> 3 found, 0 loose, 0 missed, 0 off a barrel | blue [195, 128, 271, 197] (contrast); blue [267, 128, 330, 199] (contrast) |
| overheaddim_palewood_edge_01 | 1 | 0 | 1 found, 0 loose, 1 missed, 0 off a barrel -> 2 found, 0 loose, 0 missed, 0 off a barrel | blue [0, 131, 28, 198] (contrast) |

## The noise look: boxes on the empty train frames under the camera-matched noise (`seed_empty.py`, seeds 1 to 3)

Raw boxes on the 30 in-scope empty frames plus the brightness-1 ones the script also reads (33 in all); "clean" = on a clean empty frame.

| seed | Current | Current+dark-band-channel | No-correction | No-correction+dark-band-channel | With-correction | With-correction+dark-band-channel |
|---|---|---|---|---|---|---|
| 1 | 3 (0 clean) | 5 (0 clean) | 3 (0 clean) | 5 (0 clean) | 6 (0 clean) | 7 (0 clean) |
| 2 | 1 (0 clean) | 4 (0 clean) | 4 (0 clean) | 6 (0 clean) | 6 (0 clean) | 8 (0 clean) |
| 3 | 2 (0 clean) | 6 (0 clean) | 5 (0 clean) | 7 (0 clean) | 6 (0 clean) | 7 (0 clean) |

The frames and boxes behind each number: `seed_empty_cal_<seed>.txt`.

## The switch off changes nothing

| base | frames whose boxes in this run differ from the boxes its experiment stored |
|---|---|
| Current | 0 of 261 (`results/versions/today/boxes.json`) |
| No-correction | 0 of 261 (`results/2026-12-13_c2/clean_vs_today/C2/boxes.json`) |
| With-correction | 0 of 261 (`results/2026-12-13_c2/clean_vs_today/N2/boxes.json`) |
