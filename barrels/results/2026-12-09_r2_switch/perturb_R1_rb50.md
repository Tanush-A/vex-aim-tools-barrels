# Brittleness without camera noise: the detector numbers of `R1_rb50`

382 boxes on the clean train frames (today's mask: fixed colors + stage 11's paint), 20687 edits, 19233 of them one or two pixels.

**One or two pixels changed: the box changes in 1.9 % of the edits; an edge moves over 10 % of the height or the box is gone in 0.13 % (1 boxes gone, 25 cliffs: gone, or an edge moved at least 4 px and 10 %).**

## By edit

| edit | edits | pixels changed (median) | box changed at all | edge over 10 % of H, or gone | gone | px moved per px changed (mean) | largest move px |
|---|---|---|---|---|---|---|---|
| body +1px | 3056 | 1 | 3.4 % | 0.16 % | 0.00 % | 0.059 | 17 |
| body -1px | 3056 | 1 | 1.6 % | 0.26 % | 0.00 % | 0.042 | 15 |
| body grown | 382 | 338 | 98.7 % | 7.85 % | 1.31 % | 0.007 | 32 |
| body shrunk | 382 | 371 | 99.7 % | 20.42 % | 10.99 % | 0.009 | 73 |
| stray bottom | 1345 | 1 | 1.7 % | 0.00 % | 0.00 % | 0.022 | 4 |
| stray left | 1208 | 1 | 1.1 % | 0.17 % | 0.00 % | 0.032 | 13 |
| stray right | 1238 | 1 | 0.2 % | 0.00 % | 0.00 % | 0.003 | 2 |
| stray top | 1405 | 1 | 1.5 % | 0.07 % | 0.00 % | 0.024 | 6 |
| stray2 left | 1188 | 2 | 1.2 % | 0.25 % | 0.00 % | 0.026 | 23 |
| stray2 right | 1222 | 2 | 0.2 % | 0.00 % | 0.00 % | 0.002 | 2 |
| stripe +1px | 2739 | 1 | 4.5 % | 0.15 % | 0.04 % | 0.059 | 15 |
| stripe -1px | 2776 | 1 | 0.8 % | 0.07 % | 0.00 % | 0.014 | 11 |
| stripe grown | 343 | 102 | 35.6 % | 4.37 % | 0.87 % | 0.011 | 38 |
| stripe shrunk | 347 | 133 | 50.1 % | 8.36 % | 4.90 % | 0.010 | 45 |

## By the rule that drew the box (one- and two-pixel edits; then the grow / shrink edits)

| rule | boxes | 1-2 px edits | edge over 10 % or gone | gone | grow / shrink edits | edge over 10 % or gone | gone |
|---|---|---|---|---|---|---|---|
| whole_stripe | 257 | 13436 | 0.04 % | 0.01 % | 1025 | 5.3 % | 1.7 % |
| hidden_side | 41 | 2050 | 0.34 % | 0.00 % | 164 | 18.3 % | 7.3 % |
| body_span | 23 | 1186 | 0.08 % | 0.00 % | 91 | 16.5 % | 11.0 % |
| centred | 22 | 1150 | 0.35 % | 0.00 % | 88 | 30.7 % | 15.9 % |
| closeup | 26 | 881 | 0.00 % | 0.00 % | 52 | 19.2 % | 15.4 % |
| cap | 7 | 244 | 2.87 % | 0.00 % | 14 | 78.6 % | 28.6 % |
| outline | 3 | 163 | 0.00 % | 0.00 % | 12 | 33.3 % | 8.3 % |
| half | 2 | 75 | 0.00 % | 0.00 % | 4 | 0.0 % | 0.0 % |
| thin_frame | 1 | 48 | 0.00 % | 0.00 % | 4 | 25.0 % | 25.0 % |

## What the cliffs are (one or two pixels; gone, or an edge moved at least 4 px and 10 % of H)

| rule before -> after | edit | count | median move px | example |
|---|---|---|---|---|
| hidden_side -> centred | body -1px | 6 | 10 | campus_light_core_01 [246, 109, 278, 145] |
| centred -> whole_stripe | stripe +1px | 2 | 10 | lampcool6_bathtile_clutter_01 [490, 124, 548, 188] |
| whole_stripe -> whole_stripe | body +1px | 2 | 6 | lampcool6_wood_cluster_01 [271, 125, 329, 185] |
| cap -> cap | stray left | 2 | 13 | window_abpwhite_occlx_10 [101, 118, 152, 173] |
| cap -> cap | stray2 left | 2 | 13 | window_abpwhite_occlx_10 [101, 118, 152, 173] |
| centred -> outline | stripe +1px | 1 | 15 | both_abpgray_occl_02 [382, 123, 434, 176] |
| whole_stripe -> whole_stripe | stray top | 1 | 6 | campus_light_touch_02 [275, 123, 320, 176] |
| cap -> body_span | body +1px | 1 | 17 | lampcool6_ottoman_clutter_01 [288, 104, 324, 143] |
| centred -> hidden_side | stripe -1px | 1 | 5 | lampcool6_ottoman_core_01 [276, 114, 319, 159] |
| whole_stripe -> centred | stripe -1px | 1 | 11 | lampcool6_wood_touch_02 [198, 126, 265, 194] |
| cap -> whole_stripe | stray2 left | 1 | 23 | lampmid3_bathtile_core_01 [220, 104, 256, 143] |
| whole_stripe -> gone | stripe +1px | 1 | gone | lampmid3_glass_occl_02 [577, 117, 636, 168] |
| body_span -> body_span | body -1px | 1 | 11 | lampmid6_ottoman_clutter_01 [314, 142, 401, 233] |
| hidden_side -> centred | body +1px | 1 | 10 | lampwarm6_glass_clutter_01 [254, 116, 299, 164] |
| whole_stripe -> whole_stripe | body -1px | 1 | 15 | lampwarm6_wood_cluster_01 [140, 125, 211, 194] |
| cap -> cap | body +1px | 1 | 13 | window_abpwhite_occlx_10 [101, 118, 152, 173] |
