# M4, hidden barrels in normal light: the judged versions (clean train photos)

Made by `experiments/2026-12-20_m4_hidden/compare.py` from the judge's own clean runs (`check.py --clean`). "Found, the judge's"
is of 219 placements and averages brightness 1 in. "In scope" leaves brightness 1 out: 231 frames, the headline.
Hidden = the label flag `occluded`. Normal light: 60 frames, 127 barrels, 30 hidden. Harsh light, hidden: 60 barrels per frame,
19 placements. Boxes off a barrel: on nothing, on a barrel of the other color, or a second box, counted per frame.

| version | found, the judge's (of 219) | found in scope | normal light, all (of 127) | hidden, normal light (of 30) | hidden, harsh light, per frame (of 60) | the same by placement (of 19) | boxes off a barrel, per frame, in scope | clean-empty boxes | cluttered-empty boxes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Current` | 168.08 | 172.47 | 119 | 22 | 25 | 6.42 | 13 | 0 | 0 |
| `No-correction` | 187.00 | 192.50 | 120 | 24 | 33 | 10.50 | 15 | 0 | 0 |
| `No-correction+occluder-edge` | 188.00 | 193.50 | 121 | 25 | 33 | 10.50 | 15 | 0 | 0 |
| `No-correction+occluder-edge-slack` | 189.00 | 194.50 | 122 | 26 | 33 | 10.50 | 15 | 0 | 0 |
| `With-correction` | 192.61 | 198.50 | 120 | 24 | 41 | 13.67 | 13 | 0 | 2 |

## Each new version against its own base

| version | found in scope, change | gained / lost (barrels per frame, in scope) | the judge: found of 219, gained / lost, verdict | boxes off a barrel, the judge's (weighted) | new boxes off a barrel, per frame | clean-empty | cluttered-empty, the judge's | enters? |
|---|---:|---|---|---|---:|---:|---|---|
| `No-correction+occluder-edge` | +1.00 | 1 / 0 | 187.0 -> 188.0 (+1.00), 1 / 0, NO CLEAR DIFFERENCE | 3.47 -> 3.47 | +0 | 0 | 0.0 -> 0.0 | yes |
| `No-correction+occluder-edge-slack` | +2.00 | 2 / 0 | 187.0 -> 189.0 (+2.00), 2 / 0, NO CLEAR DIFFERENCE | 3.47 -> 3.47 | +0 | 0 | 0.0 -> 0.0 | yes |

"Enters?" is the coordinator's rule for a piece (found in scope up by 0.5, gained at least three times lost, no clean-empty box, boxes
off a barrel up by at most 0.5, cluttered-empty not up) and this experiment's stop condition (PREREG, section 6).

## What changed, frame by frame

### `No-correction+occluder-edge`

Barrels: gained `window_abpwhite_occlx_02` #0 orange (normal light, hidden; was missed, now found).

Frames whose boxes differ from `No-correction`: 2 of 261.

- `lampcool6_ottoman_occl_02`: new orange box [226, 126, 286, 188] (det2): found, gone orange box [214, 127, 275, 190]
- `window_abpwhite_occlx_02`: new orange box [91, 120, 140, 171] (det2): found

### `No-correction+occluder-edge-slack`

Barrels: gained `window_abpwhite_occlx_02` #0 orange (normal light, hidden; was missed, now found); gained `window_abpwhite_occlx_03` #0 orange (normal light, hidden; was missed, now found).

Frames whose boxes differ from `No-correction`: 4 of 261.

- `lampcool6_ottoman_occl_02`: new orange box [226, 126, 286, 188] (det2): found, gone orange box [214, 127, 275, 190]
- `overheaddim_palewood_core_01`: new orange box [363, 105, 397, 138] (det2): found, gone orange box [364, 105, 398, 138]
- `window_abpwhite_occlx_02`: new orange box [91, 120, 140, 171] (det2): found
- `window_abpwhite_occlx_03`: new orange box [101, 119, 151, 171] (det2): found

