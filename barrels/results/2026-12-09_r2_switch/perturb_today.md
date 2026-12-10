# Brittleness without camera noise: the detector numbers of `today`

393 boxes on the clean train frames (today's mask: fixed colors + stage 11's paint), 21302 edits, 19816 of them one or two pixels.

**One or two pixels changed: the box changes in 17.7 % of the edits; an edge moves over 10 % of the height or the box is gone in 0.67 % (9 boxes gone, 134 cliffs: gone, or an edge moved at least 4 px and 10 %).**

## By edit

| edit | edits | pixels changed (median) | box changed at all | edge over 10 % of H, or gone | gone | px moved per px changed (mean) | largest move px |
|---|---|---|---|---|---|---|---|
| body +1px | 3144 | 1 | 8.6 % | 0.25 % | 0.03 % | 0.125 | 25 |
| body -1px | 3144 | 1 | 0.4 % | 0.00 % | 0.00 % | 0.004 | 1 |
| body grown | 393 | 351 | 98.7 % | 8.91 % | 0.76 % | 0.007 | 49 |
| body shrunk | 393 | 394 | 100.0 % | 27.74 % | 11.45 % | 0.010 | 37 |
| stray bottom | 1383 | 1 | 75.0 % | 2.60 % | 0.00 % | 1.902 | 51 |
| stray left | 1234 | 1 | 1.5 % | 0.00 % | 0.00 % | 0.023 | 3 |
| stray right | 1300 | 1 | 0.8 % | 0.00 % | 0.00 % | 0.014 | 3 |
| stray top | 1515 | 1 | 61.2 % | 2.51 % | 0.13 % | 1.504 | 14 |
| stray2 left | 1216 | 2 | 43.4 % | 1.32 % | 0.00 % | 0.500 | 15 |
| stray2 right | 1286 | 2 | 45.6 % | 1.79 % | 0.00 % | 0.524 | 13 |
| stripe +1px | 2779 | 1 | 3.3 % | 0.29 % | 0.18 % | 0.052 | 10 |
| stripe -1px | 2815 | 1 | 0.6 % | 0.11 % | 0.04 % | 0.016 | 15 |
| stripe grown | 348 | 102 | 21.0 % | 4.89 % | 1.44 % | 0.006 | 22 |
| stripe shrunk | 352 | 133 | 27.6 % | 8.52 % | 6.25 % | 0.006 | 51 |

## By the rule that drew the box (one- and two-pixel edits; then the grow / shrink edits)

| rule | boxes | 1-2 px edits | edge over 10 % or gone | gone | grow / shrink edits | edge over 10 % or gone | gone |
|---|---|---|---|---|---|---|---|
| whole_stripe | 259 | 13488 | 0.41 % | 0.01 % | 1033 | 8.2 % | 1.7 % |
| body_span | 46 | 2403 | 1.08 % | 0.12 % | 183 | 20.2 % | 11.5 % |
| hidden_side | 33 | 1703 | 1.47 % | 0.18 % | 132 | 20.5 % | 9.1 % |
| closeup | 28 | 1033 | 0.19 % | 0.19 % | 56 | 16.1 % | 8.9 % |
| centred | 10 | 506 | 2.77 % | 0.00 % | 40 | 45.0 % | 20.0 % |
| cap | 10 | 361 | 1.94 % | 0.00 % | 20 | 55.0 % | 40.0 % |
| half | 3 | 115 | 0.00 % | 0.00 % | 6 | 0.0 % | 0.0 % |
| outline | 2 | 112 | 2.68 % | 0.00 % | 8 | 25.0 % | 12.5 % |
| thin_frame | 2 | 95 | 0.00 % | 0.00 % | 8 | 25.0 % | 25.0 % |

## What the cliffs are (one or two pixels; gone, or an edge moved at least 4 px and 10 % of H)

| rule before -> after | edit | count | median move px | example |
|---|---|---|---|---|
| whole_stripe -> whole_stripe | stray bottom | 26 | 4 | campus_light_far_01 [240, 110, 271, 146] |
| whole_stripe -> whole_stripe | stray top | 24 | 8 | lampmid3_bathtile_clutter_01 [408, 110, 442, 141] |
| body_span -> body_span | stray bottom | 9 | 4 | campus_light_core_01 [247, 110, 279, 144] |
| hidden_side -> body_span | stray2 right | 7 | 9 | campus_light_cluster_02 [370, 117, 416, 166] |
| body_span -> centred | stray2 left | 5 | 4 | lampcool3_wood_core_01 [329, 104, 372, 144] |
| body_span -> centred | stray2 right | 5 | 4 | lampcool3_wood_core_01 [329, 104, 372, 144] |
| hidden_side -> body_span | stray2 left | 5 | 10 | lampcool6_wood_occl_02 [179, 112, 225, 164] |
| body_span -> hidden_side | stray2 left | 4 | 12 | lampcool6_bathtile_clutter_01 [296, 110, 343, 150] |
| cap -> cap | stray top | 4 | 8 | lampmid6_wood_cluster_01 [190, 112, 233, 159] |
| whole_stripe -> whole_stripe | body +1px | 4 | 9 | lampwarm6_ottoman_clutter_01 [309, 128, 409, 236] |
| hidden_side -> hidden_side | stray top | 3 | 7 | campus_light_occl_02 [277, 127, 331, 178] |
| outline -> centred | stray2 right | 3 | 11 | lampcool6_bathtile_core_01 [220, 115, 267, 166] |
| body_span -> body_span | stray top | 3 | 4 | lampcool6_bathtile_core_01 [481, 112, 511, 148] |
| centred -> body_span | stray2 right | 3 | 5 | lampcool6_ottoman_core_01 [276, 114, 320, 158] |
| hidden_side -> gone | stripe +1px | 3 | gone | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| hidden_side -> whole_stripe | stripe +1px | 2 | 8 | lampcool6_bathtile_clutter_01 [496, 122, 554, 191] |
| body_span -> body_span | stray2 left | 2 | 7 | lampcool6_ottoman_touch_01 [328, 128, 389, 198] |
| body_span -> hidden_side | stray bottom | 2 | 51 | lampcool6_wood_occl_02 [186, 131, 261, 215] |
| body_span -> hidden_side | stray2 right | 2 | 12 | lampcool6_wood_occl_04 [186, 141, 266, 214] |
| cap -> whole_stripe | body +1px | 2 | 22 | lampmid3_bathtile_core_01 [218, 104, 256, 145] |
| closeup -> gone | stray top | 2 | gone | overheaddim_palewood_close_01 [292, 241, 568, 477] |
| hidden_side -> centred | stray2 right | 1 | 13 | campus_light_clutter_02 [470, 122, 521, 171] |
| body_span -> body_span | stray2 right | 1 | 6 | campus_light_far_01 [198, 116, 235, 160] |
| hidden_side -> hidden_side | stray bottom | 1 | 4 | lampcool6_bathtile_core_01 [327, 104, 358, 138] |
| centred -> hidden_side | stripe -1px | 1 | 7 | lampcool6_ottoman_core_01 [276, 114, 320, 158] |
| whole_stripe -> centred | stripe -1px | 1 | 15 | lampcool6_wood_touch_02 [194, 126, 269, 196] |
| whole_stripe -> gone | stripe +1px | 1 | gone | lampmid3_glass_occl_02 [577, 117, 636, 167] |
| hidden_side -> centred | stray2 left | 1 | 8 | lampmid3_wood_occl_02 [177, 114, 222, 163] |
| body_span -> hidden_side | stripe +1px | 1 | 10 | lampmid6_glass_clutter_01 [521, 110, 560, 171] |
| body_span -> gone | body +1px | 1 | gone | lampmid6_ottoman_clutter_01 [314, 142, 401, 233] |
| body_span -> gone | stripe +1px | 1 | gone | lampwarm6_bathtile_core_01 [465, 104, 495, 134] |
| cap -> cap | body +1px | 1 | 25 | lampwarm6_wood_occl_04 [179, 136, 254, 192] |
| body_span -> gone | stripe -1px | 1 | gone | window_black_clutter_02 [480, 123, 540, 192] |
| centred -> centred | stray bottom | 1 | 4 | window_light_far_02 [332, 107, 363, 135] |
| centred -> centred | stray top | 1 | 4 | window_light_far_02 [332, 107, 363, 135] |
