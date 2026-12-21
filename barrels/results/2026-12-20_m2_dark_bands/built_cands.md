# M2: what the built rule proposes on the in-scope train frames (Current's color mask)

A candidate here has passed the search (both sides at 1.15 and 5 spreads, a dark window, the band ratio). "Painted" = it also passed stage 11's checks and got paint; whether stages 1 to 10 then make a box is in `compare.md`.

| setting | on a missed barrel: painted / refused | on a found barrel or left alone (found already, stage 11 has it) | on a barrel of the other color: painted / refused | off every barrel, frames with barrels: painted / refused | cluttered empty frames: painted / refused | clean empty frames: painted / refused |
|---|---|---|---|---|---|---|
| the rule | 8 / 1 | 21 | 0 / 0 | 5 / 0 | 3 / 0 | 0 / 0 |
| offset 8 | 3 / 1 | 15 | 0 / 0 | 0 / 0 | 1 / 0 | 0 / 0 |
| no band ratio | 10 / 2 | 26 | 0 / 0 | 15 / 0 | 10 / 3 | 0 / 0 |

## Every candidate of the rule that is not left alone

| frame | color | stripe point (row, x) | strength | where | painted px | refused by |
|---|---|---|---|---|---|---|
| lampmid3_glass_neg_02 | orange | 120, 605 | 1.29 | cluttered empty frame | 406 |  |
| lampmid3_ottoman_clutter_01 | orange | 194, 374 | 1.19 | missed barrel | 3738 |  |
| lampmid3_ottoman_core_01 | blue | 173, 120 | 1.56 | missed barrel | 3958 |  |
| lampmid3_ottoman_core_01 | blue | 138, 300 | 1.27 | missed barrel | 1219 |  |
| lampmid3_ottoman_core_01 | orange | 251, 239 | 1.09 | missed barrel | 10729 |  |
| lampmid3_ottoman_edge_01 | blue | 189, 0 | 1.54 | missed barrel | 0 | extent_bottom |
| lampmid3_ottoman_touch_01 | blue | 166, 234 | 1.3 | missed barrel | 3355 |  |
| lampmid3_ottoman_touch_01 | blue | 167, 301 | 1.32 | missed barrel | 3382 |  |
| lampmid6_glass_clutter_01 | orange | 120, 604 | 1.28 | off every barrel | 361 |  |
| lampmid6_glass_neg_02 | orange | 120, 610 | 1.28 | cluttered empty frame | 328 |  |
| lampmid6_glass_occl_02 | orange | 120, 607 | 1.16 | off every barrel | 296 |  |
| lampwarm6_glass_clutter_01 | orange | 120, 605 | 1.29 | off every barrel | 712 |  |
| lampwarm6_glass_neg_02 | orange | 120, 603 | 1.4 | cluttered empty frame | 785 |  |
| lampwarm6_glass_occl_02 | orange | 120, 607 | 1.23 | off every barrel | 769 |  |
| lampwarm6_ottoman_touch_01 | blue | 167, 299 | 1.85 | missed barrel | 3039 |  |
| lampwarm6_ottoman_touch_01 | blue | 166, 227 | 1.78 | missed barrel | 3223 |  |
| window_glass_occl_02 | blue | 131, 603 | 1.22 | off every barrel | 83 |  |
