# Brittleness without camera noise: the detector numbers of `R1`

394 boxes on the clean train frames (today's mask: fixed colors + stage 11's paint), 21303 edits, 19815 of them one or two pixels.

**One or two pixels changed: the box changes in 16.1 % of the edits; an edge moves over 10 % of the height or the box is gone in 0.26 % (16 boxes gone, 62 cliffs: gone, or an edge moved at least 4 px and 10 %).**

## By edit

| edit | edits | pixels changed (median) | box changed at all | edge over 10 % of H, or gone | gone | px moved per px changed (mean) | largest move px |
|---|---|---|---|---|---|---|---|
| body +1px | 3152 | 1 | 6.5 % | 0.19 % | 0.06 % | 0.097 | 25 |
| body -1px | 3152 | 1 | 0.6 % | 0.06 % | 0.03 % | 0.008 | 4 |
| body grown | 394 | 354 | 97.5 % | 5.84 % | 0.76 % | 0.006 | 49 |
| body shrunk | 394 | 393 | 100.0 % | 22.59 % | 11.42 % | 0.009 | 37 |
| stray bottom | 1369 | 1 | 62.4 % | 0.00 % | 0.00 % | 1.007 | 4 |
| stray left | 1232 | 1 | 1.5 % | 0.00 % | 0.00 % | 0.023 | 3 |
| stray right | 1301 | 1 | 0.8 % | 0.00 % | 0.00 % | 0.015 | 3 |
| stray top | 1516 | 1 | 53.6 % | 0.66 % | 0.53 % | 0.991 | 9 |
| stray2 left | 1212 | 2 | 44.0 % | 0.74 % | 0.00 % | 0.496 | 17 |
| stray2 right | 1287 | 2 | 46.2 % | 1.24 % | 0.00 % | 0.517 | 13 |
| stripe +1px | 2779 | 1 | 4.2 % | 0.22 % | 0.14 % | 0.060 | 8 |
| stripe -1px | 2815 | 1 | 1.2 % | 0.11 % | 0.04 % | 0.020 | 11 |
| stripe grown | 348 | 102 | 25.0 % | 4.31 % | 1.72 % | 0.007 | 22 |
| stripe shrunk | 352 | 133 | 32.4 % | 7.95 % | 6.25 % | 0.006 | 44 |

## By the rule that drew the box (one- and two-pixel edits; then the grow / shrink edits)

| rule | boxes | 1-2 px edits | edge over 10 % or gone | gone | grow / shrink edits | edge over 10 % or gone | gone |
|---|---|---|---|---|---|---|---|
| whole_stripe | 259 | 13464 | 0.03 % | 0.01 % | 1033 | 5.5 % | 1.7 % |
| body_span | 45 | 2332 | 0.51 % | 0.04 % | 179 | 14.5 % | 8.9 % |
| hidden_side | 34 | 1753 | 0.97 % | 0.29 % | 136 | 21.3 % | 11.0 % |
| closeup | 28 | 1033 | 0.19 % | 0.19 % | 56 | 16.1 % | 8.9 % |
| centred | 9 | 458 | 0.44 % | 0.00 % | 36 | 41.7 % | 22.2 % |
| cap | 11 | 397 | 3.02 % | 1.76 % | 22 | 54.5 % | 36.4 % |
| half | 3 | 115 | 0.00 % | 0.00 % | 6 | 0.0 % | 0.0 % |
| outline | 2 | 112 | 2.68 % | 0.00 % | 8 | 25.0 % | 12.5 % |
| thin_frame | 2 | 95 | 0.00 % | 0.00 % | 8 | 25.0 % | 25.0 % |
| thin_span | 1 | 56 | 0.00 % | 0.00 % | 4 | 75.0 % | 75.0 % |

## What the cliffs are (one or two pixels; gone, or an edge moved at least 4 px and 10 % of H)

| rule before -> after | edit | count | median move px | example |
|---|---|---|---|---|
| hidden_side -> hidden_side | stray2 right | 8 | 6 | both_abpgray_occl_02 [368, 123, 421, 179] |
| cap -> gone | stray top | 6 | gone | lampmid6_wood_cluster_01 [190, 112, 233, 159] |
| body_span -> centred | stray2 left | 5 | 4 | lampcool3_wood_core_01 [329, 105, 372, 145] |
| body_span -> centred | stray2 right | 5 | 4 | lampcool3_wood_core_01 [329, 105, 372, 145] |
| body_span -> hidden_side | stray2 left | 4 | 14 | lampcool6_bathtile_clutter_01 [296, 110, 343, 151] |
| outline -> centred | stray2 right | 3 | 11 | lampcool6_bathtile_core_01 [220, 115, 267, 166] |
| hidden_side -> gone | stripe +1px | 3 | gone | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| hidden_side -> whole_stripe | stripe +1px | 2 | 8 | lampcool6_bathtile_clutter_01 [496, 122, 553, 189] |
| body_span -> body_span | stray2 left | 2 | 7 | lampcool6_ottoman_touch_01 [328, 128, 389, 198] |
| body_span -> hidden_side | stray2 right | 2 | 12 | lampcool6_wood_occl_04 [186, 132, 266, 207] |
| cap -> whole_stripe | body +1px | 2 | 21 | lampmid3_bathtile_core_01 [218, 104, 256, 145] |
| closeup -> gone | stray top | 2 | gone | overheaddim_palewood_close_01 [292, 241, 568, 477] |
| cap -> cap | stray top | 2 | 9 | window_light_occl_02 [399, 117, 439, 161] |
| hidden_side -> centred | stray2 right | 1 | 13 | campus_light_clutter_02 [470, 121, 521, 172] |
| body_span -> body_span | stray2 right | 1 | 5 | campus_light_far_01 [197, 115, 236, 160] |
| centred -> hidden_side | stripe -1px | 1 | 7 | lampcool6_ottoman_core_01 [278, 114, 318, 159] |
| whole_stripe -> centred | stripe -1px | 1 | 11 | lampcool6_wood_touch_02 [198, 126, 265, 195] |
| whole_stripe -> gone | stripe +1px | 1 | gone | lampmid3_glass_occl_02 [577, 117, 636, 168] |
| hidden_side -> hidden_side | stray2 left | 1 | 5 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| hidden_side -> centred | stray2 left | 1 | 10 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| whole_stripe -> whole_stripe | body -1px | 1 | 4 | lampmid6_bathtile_clutter_01 [408, 106, 444, 142] |
| body_span -> gone | body +1px | 1 | gone | lampmid6_ottoman_clutter_01 [314, 142, 401, 233] |
| centred -> body_span | stray2 right | 1 | 8 | lampmid6_ottoman_core_01 [79, 135, 149, 207] |
| cap -> gone | body -1px | 1 | gone | lampwarm3_wood_occl_04 [180, 139, 260, 234] |
| whole_stripe -> whole_stripe | body +1px | 1 | 7 | lampwarm6_wood_cluster_01 [140, 125, 211, 191] |
| cap -> cap | body +1px | 1 | 25 | lampwarm6_wood_occl_04 [179, 136, 254, 192] |
| hidden_side -> body_span | stray2 left | 1 | 7 | window_abpwhite_occlx_09 [107, 116, 150, 167] |
| hidden_side -> gone | body +1px | 1 | gone | window_black_clutter_02 [480, 123, 538, 189] |
| hidden_side -> gone | stripe -1px | 1 | gone | window_black_clutter_02 [480, 123, 538, 189] |
