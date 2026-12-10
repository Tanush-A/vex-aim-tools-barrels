# Brittleness without camera noise: the detector numbers of `R1_rb25`

387 boxes on the clean train frames (today's mask: fixed colors + stage 11's paint), 21053 edits, 19583 of them one or two pixels.

**One or two pixels changed: the box changes in 1.5 % of the edits; an edge moves over 10 % of the height or the box is gone in 0.08 % (6 boxes gone, 16 cliffs: gone, or an edge moved at least 4 px and 10 %).**

## By edit

| edit | edits | pixels changed (median) | box changed at all | edge over 10 % of H, or gone | gone | px moved per px changed (mean) | largest move px |
|---|---|---|---|---|---|---|---|
| body +1px | 3096 | 1 | 2.2 % | 0.06 % | 0.00 % | 0.033 | 7 |
| body -1px | 3096 | 1 | 1.0 % | 0.06 % | 0.06 % | 0.012 | 5 |
| body grown | 387 | 341 | 98.4 % | 6.20 % | 0.78 % | 0.006 | 45 |
| body shrunk | 387 | 379 | 99.5 % | 18.35 % | 10.59 % | 0.007 | 50 |
| stray bottom | 1359 | 1 | 1.1 % | 0.00 % | 0.00 % | 0.015 | 3 |
| stray left | 1232 | 1 | 1.0 % | 0.00 % | 0.00 % | 0.015 | 5 |
| stray right | 1283 | 1 | 0.5 % | 0.00 % | 0.00 % | 0.018 | 7 |
| stray top | 1481 | 1 | 1.4 % | 0.00 % | 0.00 % | 0.022 | 3 |
| stray2 left | 1209 | 2 | 2.0 % | 0.17 % | 0.00 % | 0.024 | 10 |
| stray2 right | 1265 | 2 | 0.8 % | 0.00 % | 0.00 % | 0.012 | 7 |
| stripe +1px | 2763 | 1 | 3.1 % | 0.25 % | 0.14 % | 0.050 | 15 |
| stripe -1px | 2799 | 1 | 0.8 % | 0.07 % | 0.00 % | 0.015 | 11 |
| stripe grown | 346 | 102 | 26.9 % | 4.62 % | 1.45 % | 0.008 | 34 |
| stripe shrunk | 350 | 133 | 32.3 % | 7.14 % | 4.86 % | 0.006 | 45 |

## By the rule that drew the box (one- and two-pixel edits; then the grow / shrink edits)

| rule | boxes | 1-2 px edits | edge over 10 % or gone | gone | grow / shrink edits | edge over 10 % or gone | gone |
|---|---|---|---|---|---|---|---|
| whole_stripe | 258 | 13479 | 0.03 % | 0.01 % | 1029 | 4.6 % | 1.7 % |
| body_span | 38 | 1989 | 0.00 % | 0.00 % | 151 | 15.2 % | 9.9 % |
| hidden_side | 36 | 1857 | 0.27 % | 0.16 % | 144 | 11.1 % | 4.2 % |
| closeup | 27 | 985 | 0.00 % | 0.00 % | 54 | 16.7 % | 11.1 % |
| centred | 14 | 707 | 0.71 % | 0.14 % | 56 | 51.8 % | 28.6 % |
| cap | 7 | 252 | 0.00 % | 0.00 % | 14 | 50.0 % | 21.4 % |
| half | 3 | 115 | 0.00 % | 0.00 % | 6 | 0.0 % | 0.0 % |
| outline | 2 | 104 | 0.00 % | 0.00 % | 8 | 37.5 % | 0.0 % |
| thin_frame | 2 | 95 | 1.05 % | 1.05 % | 8 | 25.0 % | 25.0 % |

## What the cliffs are (one or two pixels; gone, or an edge moved at least 4 px and 10 % of H)

| rule before -> after | edit | count | median move px | example |
|---|---|---|---|---|
| hidden_side -> gone | stripe +1px | 3 | gone | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| centred -> whole_stripe | stripe +1px | 2 | 15 | lampcool6_bathtile_clutter_01 [488, 122, 546, 189] |
| whole_stripe -> whole_stripe | body +1px | 2 | 7 | lampcool6_wood_cluster_01 [271, 125, 329, 185] |
| centred -> outline | stripe +1px | 1 | 15 | both_abpgray_occl_02 [382, 123, 434, 179] |
| centred -> hidden_side | stripe -1px | 1 | 5 | lampcool6_ottoman_core_01 [276, 114, 319, 159] |
| whole_stripe -> centred | stripe -1px | 1 | 11 | lampcool6_wood_touch_02 [198, 126, 265, 195] |
| whole_stripe -> gone | stripe +1px | 1 | gone | lampmid3_glass_occl_02 [577, 117, 636, 168] |
| hidden_side -> hidden_side | stray2 left | 1 | 5 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| hidden_side -> centred | stray2 left | 1 | 10 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| thin_frame -> gone | body -1px | 1 | gone | lampmid6_ottoman_edge_01 [0, 144, 35, 222] |
| hidden_side -> hidden_side | body +1px | 1 | 5 | window_glass_occl_02 [255, 115, 300, 165] |
| centred -> gone | body -1px | 1 | gone | window_light_cluster_01 [359, 109, 395, 153] |
