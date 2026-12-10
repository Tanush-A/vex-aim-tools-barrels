# Brittleness without camera noise: the detector numbers of `R1_rc25`

392 boxes on the clean train frames (today's mask: fixed colors + stage 11's paint), 21209 edits, 19733 of them one or two pixels.

**One or two pixels changed: the box changes in 10.7 % of the edits; an edge moves over 10 % of the height or the box is gone in 0.14 % (11 boxes gone, 28 cliffs: gone, or an edge moved at least 4 px and 10 %).**

## By edit

| edit | edits | pixels changed (median) | box changed at all | edge over 10 % of H, or gone | gone | px moved per px changed (mean) | largest move px |
|---|---|---|---|---|---|---|---|
| body +1px | 3136 | 1 | 6.8 % | 0.10 % | 0.00 % | 0.091 | 21 |
| body -1px | 3136 | 1 | 1.0 % | 0.10 % | 0.06 % | 0.014 | 9 |
| body grown | 392 | 344 | 98.5 % | 5.87 % | 0.77 % | 0.006 | 38 |
| body shrunk | 392 | 386 | 99.7 % | 19.13 % | 11.22 % | 0.008 | 37 |
| stray bottom | 1354 | 1 | 63.0 % | 0.00 % | 0.00 % | 1.016 | 4 |
| stray left | 1253 | 1 | 2.0 % | 0.00 % | 0.00 % | 0.030 | 3 |
| stray right | 1301 | 1 | 0.8 % | 0.00 % | 0.00 % | 0.015 | 3 |
| stray top | 1508 | 1 | 53.7 % | 0.66 % | 0.33 % | 1.066 | 39 |
| stray2 left | 1232 | 2 | 2.8 % | 0.16 % | 0.00 % | 0.030 | 10 |
| stray2 right | 1283 | 2 | 1.2 % | 0.00 % | 0.00 % | 0.011 | 3 |
| stripe +1px | 2747 | 1 | 3.4 % | 0.25 % | 0.15 % | 0.055 | 15 |
| stripe -1px | 2783 | 1 | 0.9 % | 0.07 % | 0.00 % | 0.017 | 11 |
| stripe grown | 344 | 102 | 25.9 % | 4.07 % | 1.16 % | 0.008 | 34 |
| stripe shrunk | 348 | 133 | 33.6 % | 7.47 % | 4.89 % | 0.007 | 44 |

## By the rule that drew the box (one- and two-pixel edits; then the grow / shrink edits)

| rule | boxes | 1-2 px edits | edge over 10 % or gone | gone | grow / shrink edits | edge over 10 % or gone | gone |
|---|---|---|---|---|---|---|---|
| whole_stripe | 259 | 13521 | 0.02 % | 0.01 % | 1033 | 4.5 % | 1.8 % |
| body_span | 38 | 1976 | 0.05 % | 0.00 % | 151 | 15.9 % | 9.9 % |
| hidden_side | 35 | 1803 | 0.28 % | 0.17 % | 140 | 11.4 % | 4.3 % |
| closeup | 28 | 1033 | 0.19 % | 0.19 % | 56 | 16.1 % | 8.9 % |
| centred | 12 | 618 | 0.65 % | 0.00 % | 48 | 45.8 % | 25.0 % |
| cap | 13 | 468 | 2.56 % | 1.07 % | 26 | 57.7 % | 34.6 % |
| half | 3 | 115 | 0.00 % | 0.00 % | 6 | 0.0 % | 0.0 % |
| outline | 2 | 104 | 0.00 % | 0.00 % | 8 | 37.5 % | 0.0 % |
| thin_frame | 2 | 95 | 0.00 % | 0.00 % | 8 | 25.0 % | 25.0 % |

## What the cliffs are (one or two pixels; gone, or an edge moved at least 4 px and 10 % of H)

| rule before -> after | edit | count | median move px | example |
|---|---|---|---|---|
| hidden_side -> gone | stripe +1px | 3 | gone | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| cap -> whole_stripe | stray top | 3 | 39 | lampmid6_wood_cluster_01 [190, 112, 233, 159] |
| cap -> gone | stray top | 3 | gone | lampwarm3_wood_occl_04 [180, 139, 260, 234] |
| centred -> whole_stripe | stripe +1px | 2 | 15 | lampcool6_bathtile_clutter_01 [488, 122, 546, 189] |
| cap -> whole_stripe | body +1px | 2 | 21 | lampmid3_bathtile_core_01 [218, 104, 256, 145] |
| cap -> gone | body -1px | 2 | gone | lampmid3_wood_occl_04 [182, 139, 262, 214] |
| closeup -> gone | stray top | 2 | gone | overheaddim_palewood_close_01 [292, 241, 568, 477] |
| cap -> cap | stray top | 2 | 9 | window_light_occl_02 [399, 117, 439, 161] |
| centred -> outline | stripe +1px | 1 | 15 | both_abpgray_occl_02 [382, 123, 434, 179] |
| centred -> hidden_side | stripe -1px | 1 | 5 | lampcool6_ottoman_core_01 [276, 114, 319, 159] |
| whole_stripe -> centred | stripe -1px | 1 | 11 | lampcool6_wood_touch_02 [198, 126, 265, 195] |
| whole_stripe -> gone | stripe +1px | 1 | gone | lampmid3_glass_occl_02 [577, 117, 636, 168] |
| body_span -> body_span | body -1px | 1 | 9 | lampmid3_wood_cluster_01 [211, 118, 269, 182] |
| hidden_side -> hidden_side | stray2 left | 1 | 5 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| hidden_side -> centred | stray2 left | 1 | 10 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| whole_stripe -> whole_stripe | body +1px | 1 | 7 | lampwarm6_wood_cluster_01 [140, 125, 211, 191] |
| hidden_side -> hidden_side | body +1px | 1 | 5 | window_glass_occl_02 [255, 115, 300, 165] |
