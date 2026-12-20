# M4 census: what the checks behind the misses refuse today (clean train photos, brightness 1 out)

Made by `experiments/2026-12-20_m4_hidden/census.py --tables` from `census.json`. Counts are refusals per frame (a
refusal repeated in a later pass of the same frame counts once), on the 231 in-scope train frames. "best side": a
stripe with no reason for a hidden side is offered two boxes (left end its own, right end its own); the better one is
counted here, so this is the ceiling of a rule that always picks the right side.

## Current

| check | refusals | gain | strict on a found barrel | on a missed barrel, loose | on a found barrel | on a barrel of the other color | on nothing | no box |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `cap/both_sides` | 5 | 1 | 0 | 1 | 0 | 0 | 3 | 0 |
| `cap/height (short)` | 217 | 0 | 0 | 0 | 3 | 1 | 0 | 213 |
| `cap/height (tall)` | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 41 |
| `cap/narrow` | 204 | 0 | 0 | 0 | 0 | 0 | 0 | 204 |
| `cap/not_hidden` | 81 | 0 | 0 | 0 | 0 | 0 | 0 | 81 |
| `outline_unknown` | 8 | 5 | 1 | 0 | 0 | 0 | 2 | 0 |
| `side_unexplained` | 4 | 2 | 0 | 0 | 0 | 1 | 1 | 0 |
| `verify/front` | 3 | 0 | 0 | 1 | 0 | 2 | 0 | 0 |
| `verify/readings` | 4 | 0 | 0 | 0 | 0 | 1 | 3 | 0 |

- `cap/both_sides`: `lampwarm6_wood_close_01` #0 harsh, gain (centred on the wedge; bottom +0 px, overlap 0.863); `window_light_cluster_01` #2 normal, on a missed barrel, loose (centred on the wedge; bottom +10 px, overlap 0.617)
- `outline_unknown`: `lampcool6_ottoman_occl_02` #0 harsh, gain (left end is its own; bottom -4 px, overlap 0.793); `window_abpwhite_occlx_02` #0 normal, gain (right end is its own; bottom +1 px, overlap 0.854); `window_black_cluster_01` #3 harsh, gain (left end is its own; bottom -3 px, overlap 0.761); `window_black_occl_02` #0 harsh, gain (left end is its own; bottom -6 px, overlap 0.847); `window_black_occl_03` #0 harsh, gain (left end is its own; bottom -5 px, overlap 0.87)
- `side_unexplained`: `overheaddim_palewood_occl_02` #0 harsh, gain (right end is its own; bottom -2 px, overlap 0.801); `window_abpwhite_occlx_03` #0 normal, gain (left end is its own; bottom -1 px, overlap 0.925)
- `verify/front`: `window_light_cluster_01` #2 normal, on a missed barrel, loose (the dropped box; bottom -10 px, overlap 0.571)

Stripes with no reason for a hidden side, one row each (cost = the outline's cost of "this end is the barrel's own", in barrel heights; the rule asks 0.05 or less on exactly one end):

| frame | check | stripe / W | seen / W | cost left | cost right | left end its own | right end its own |
|---|---|---:|---:|---:|---:|---|---|
| `lampcool6_ottoman_occl_02` | outline_unknown thin | 0.22 | 0.57 | 0.1201 | 0.0995 | gain | on a missed barrel, loose |
| `lampmid3_glass_occl_02` | side_unexplained | 0.32 | 0.48 | 0.0751 | 0.0729 | on nothing | on nothing |
| `lampmid6_wood_cluster_01` | side_unexplained | 0.39 | 0.57 | 0.1003 | 0.1121 | on nothing | on a barrel of the other color |
| `lampwarm6_glass_neg_02` | outline_unknown thin | 0.22 | 0.22 | 0.1321 | 0.105 | on nothing | on nothing |
| `lampwarm6_glass_occl_02` | outline_unknown thin | 0.27 | 0.27 | 0.1024 | 0.1067 | on nothing | on nothing |
| `overheaddim_palewood_occl_02` | side_unexplained | 0.36 | 0.50 | 0.1166 | 0.1787 | on a missed barrel, loose | gain |
| `window_abpwhite_occlx_02` | outline_unknown thin | 0.24 | 0.38 | 0.0835 | 0.1948 | on nothing | gain |
| `window_abpwhite_occlx_03` | side_unexplained | 0.28 | 0.44 | 0.1084 | 0.1009 | gain | on nothing |
| `window_black_cluster_01` | outline_unknown thin | 0.16 | 0.51 | 0.1575 | 0.1268 | gain | on a missed barrel, loose |
| `window_black_occl_02` | outline_unknown thin | 0.15 | 0.38 | 0.1479 | 0.0973 | gain | on nothing |
| `window_black_occl_03` | outline_unknown thin | 0.18 | 0.55 | 0.1671 | 0.0971 | gain | on a missed barrel, loose |
| `window_light_occl_01` | outline_unknown thin | 0.21 | 0.27 | 0.1711 | 0.077 | on nothing | strict on a found barrel |

`verify/front`, one row each (the check asks for 20 own pixels):

| frame | own pixels | explained | the dropped box |
|---|---:|---:|---|
| `both_abpgray_clutter_01` | 1 | 0.998 | on a barrel of the other color |
| `window_abpwhite_occlx_17` | 13 | 0.947 | on a barrel of the other color |
| `window_light_cluster_01` | 3 | 0.989 | on a missed barrel, loose |

## No-correction

| check | refusals | gain | strict on a found barrel | on a missed barrel, loose | on a found barrel | on a barrel of the other color | on nothing | no box |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `cap/both_sides` | 6 | 1 | 0 | 2 | 0 | 0 | 3 | 0 |
| `cap/height (short)` | 291 | 0 | 0 | 2 | 5 | 1 | 1 | 282 |
| `cap/height (tall)` | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |
| `cap/narrow` | 226 | 0 | 0 | 0 | 0 | 0 | 0 | 226 |
| `cap/not_hidden` | 97 | 0 | 0 | 0 | 0 | 0 | 0 | 97 |
| `outline_unknown` | 10 | 4 | 3 | 0 | 0 | 0 | 3 | 0 |
| `side_unexplained` | 7 | 2 | 1 | 0 | 0 | 1 | 3 | 0 |
| `verify/front` | 5 | 0 | 0 | 1 | 0 | 4 | 0 | 0 |
| `verify/readings` | 6 | 0 | 0 | 2 | 0 | 1 | 3 | 0 |

- `cap/both_sides`: `lampmid3_wood_occl_04` #0 harsh, on a missed barrel, loose (centred on the wedge; bottom +39 px, overlap 0.378); `lampwarm6_wood_close_01` #0 harsh, gain (centred on the wedge; bottom +0 px, overlap 0.863); `window_light_cluster_01` #2 normal, on a missed barrel, loose (centred on the wedge; bottom +10 px, overlap 0.617)
- `cap/height (short)`: `lampcool6_wood_occl_04` #0 harsh, on a missed barrel, loose (the lower limit taken away; bottom +55 px, overlap 0.289); `window_abpwhite_occlx_10` #0 normal, on a missed barrel, loose (the lower limit taken away; bottom -8 px, overlap 0.703)
- `outline_unknown`: `lampmid3_ottoman_clutter_01` #2 harsh, gain (right end is its own; bottom -9 px, overlap 0.794); `window_abpwhite_occlx_02` #0 normal, gain (right end is its own; bottom +1 px, overlap 0.889); `window_black_occl_02` #0 harsh, gain (left end is its own; bottom -7 px, overlap 0.846); `window_black_occl_03` #0 harsh, gain (left end is its own; bottom -8 px, overlap 0.854)
- `side_unexplained`: `overheaddim_palewood_occl_02` #0 harsh, gain (right end is its own; bottom -2 px, overlap 0.785); `window_abpwhite_occlx_03` #0 normal, gain (left end is its own; bottom -1 px, overlap 0.909)
- `verify/front`: `window_light_cluster_01` #2 normal, on a missed barrel, loose (the dropped box; bottom -10 px, overlap 0.568)
- `verify/readings`: `lampmid6_wood_core_01` #0 harsh, on a missed barrel, loose (the dropped box; bottom -20 px, overlap 0.814); `lampwarm6_wood_core_01` #0 harsh, on a missed barrel, loose (the dropped box; bottom -20 px, overlap 0.825)

Stripes with no reason for a hidden side, one row each (cost = the outline's cost of "this end is the barrel's own", in barrel heights; the rule asks 0.05 or less on exactly one end):

| frame | check | stripe / W | seen / W | cost left | cost right | left end its own | right end its own |
|---|---|---:|---:|---:|---:|---|---|
| `lampcool6_glass_occl_02` | outline_unknown thin | 0.19 | 0.19 | 0.0994 | 0.0962 | on nothing | on nothing |
| `lampcool6_glass_occl_02` | side_unexplained | 0.29 | 0.29 | 0.0855 | 0.1092 | on nothing | on nothing |
| `lampcool6_ottoman_occl_02` | outline_unknown thin | 0.22 | 0.57 | 0.1201 | 0.0995 | strict on a found barrel | on a found barrel |
| `lampcool6_wood_touch_02` | side_unexplained | 0.29 | 0.29 | 0.1078 | 0.117 | on a found barrel | strict on a found barrel |
| `lampmid3_glass_occl_02` | side_unexplained | 0.32 | 0.48 | 0.0751 | 0.0729 | on nothing | on nothing |
| `lampmid3_glass_occl_02` | side_unexplained | 0.39 | 0.48 | 0.0802 | 0.0802 | on nothing | on nothing |
| `lampmid3_ottoman_clutter_01` | outline_unknown thin | 0.24 | 0.29 | 0.1881 | 0.0551 | on nothing | gain |
| `lampmid6_wood_cluster_01` | side_unexplained | 0.39 | 0.57 | 0.1003 | 0.1121 | on nothing | on a barrel of the other color |
| `lampwarm6_glass_neg_02` | outline_unknown thin | 0.22 | 0.22 | 0.1321 | 0.105 | on nothing | on nothing |
| `lampwarm6_glass_occl_02` | outline_unknown thin | 0.27 | 0.27 | 0.1024 | 0.1067 | on nothing | on nothing |
| `overheaddim_palewood_close_01` | outline_unknown thin | 0.13 | 1.09 | 0.126 | 0.1243 | strict on a found barrel | strict on a found barrel |
| `overheaddim_palewood_occl_02` | side_unexplained | 0.36 | 0.50 | 0.1166 | 0.1787 | on a missed barrel, loose | gain |
| `window_abpwhite_occlx_02` | outline_unknown thin | 0.24 | 0.38 | 0.0835 | 0.1948 | on nothing | gain |
| `window_abpwhite_occlx_03` | side_unexplained | 0.28 | 0.44 | 0.1084 | 0.1009 | gain | on nothing |
| `window_black_occl_02` | outline_unknown thin | 0.15 | 0.35 | 0.1584 | 0.0973 | gain | on nothing |
| `window_black_occl_03` | outline_unknown thin | 0.18 | 0.55 | 0.1671 | 0.0971 | gain | on a missed barrel, loose |
| `window_light_occl_01` | outline_unknown thin | 0.21 | 0.27 | 0.1711 | 0.077 | on nothing | strict on a found barrel |

`verify/front`, one row each (the check asks for 20 own pixels):

| frame | own pixels | explained | the dropped box |
|---|---:|---:|---|
| `both_abpgray_clutter_01` | 0 | 1.0 | on a barrel of the other color |
| `lampwarm6_bathtile_core_01` | 15 | 0.929 | on a barrel of the other color |
| `window_abpwhite_occlx_17` | 0 | 1.0 | on a barrel of the other color |
| `window_light_cluster_01` | 3 | 0.989 | on a missed barrel, loose |
| `window_light_far_02` | 0 | 1.0 | on a barrel of the other color |

## With-correction

| check | refusals | gain | strict on a found barrel | on a missed barrel, loose | on a found barrel | on a barrel of the other color | on nothing | no box |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `cap/both_sides` | 5 | 0 | 0 | 1 | 0 | 0 | 4 | 0 |
| `cap/height (short)` | 177 | 0 | 0 | 2 | 1 | 0 | 0 | 174 |
| `cap/height (tall)` | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 54 |
| `cap/narrow` | 165 | 0 | 0 | 0 | 0 | 0 | 0 | 165 |
| `cap/not_hidden` | 79 | 0 | 0 | 0 | 0 | 0 | 0 | 79 |
| `outline_unknown` | 13 | 1 | 7 | 2 | 0 | 0 | 3 | 0 |
| `side_unexplained` | 8 | 3 | 2 | 0 | 1 | 1 | 1 | 0 |
| `verify/front` | 10 | 0 | 1 | 1 | 1 | 7 | 0 | 0 |
| `verify/readings` | 10 | 0 | 1 | 3 | 1 | 3 | 2 | 0 |

- `cap/both_sides`: `window_light_cluster_01` #2 normal, on a missed barrel, loose (centred on the wedge; bottom +10 px, overlap 0.617)
- `cap/height (short)`: `lampcool6_wood_occl_04` #0 harsh, on a missed barrel, loose (the lower limit taken away; bottom +21 px, overlap 0.429); `window_abpwhite_occlx_10` #0 normal, on a missed barrel, loose (the lower limit taken away; bottom -8 px, overlap 0.703)
- `outline_unknown`: `lampcool3_wood_occl_04` #0 harsh, on a missed barrel, loose (left end is its own; bottom +19 px, overlap 0.519); `lampwarm6_ottoman_clutter_01` #1 harsh, on a missed barrel, loose (left end is its own; bottom +5 px, overlap 0.495); `window_abpwhite_occlx_02` #0 normal, gain (right end is its own; bottom +1 px, overlap 0.906)
- `side_unexplained`: `lampwarm3_wood_occl_02` #0 harsh, gain (right end is its own; bottom +0 px, overlap 0.736); `overheaddim_palewood_occl_02` #0 harsh, gain (right end is its own; bottom -2 px, overlap 0.785); `window_abpwhite_occlx_03` #0 normal, gain (left end is its own; bottom -1 px, overlap 0.909)
- `verify/front`: `window_light_cluster_01` #2 normal, on a missed barrel, loose (the dropped box; bottom -10 px, overlap 0.568)
- `verify/readings`: `lampmid6_wood_core_01` #0 harsh, on a missed barrel, loose (the dropped box; bottom -18 px, overlap 0.711); `lampwarm6_wood_core_01` #0 harsh, on a missed barrel, loose (the dropped box; bottom -19 px, overlap 0.81); `window_black_held_01` #0 harsh, on a missed barrel, loose (the dropped box; bottom -10 px, overlap 0.776)

Stripes with no reason for a hidden side, one row each (cost = the outline's cost of "this end is the barrel's own", in barrel heights; the rule asks 0.05 or less on exactly one end):

| frame | check | stripe / W | seen / W | cost left | cost right | left end its own | right end its own |
|---|---|---:|---:|---:|---:|---|---|
| `lampcool3_wood_occl_04` | outline_unknown thin | 0.15 | 0.16 | 0.1309 | 0.0983 | on a missed barrel, loose | on nothing |
| `lampcool3_wood_touch_02` | outline_unknown thin | 0.23 | 0.29 | 0.0711 | 0.178 | strict on a found barrel | on nothing |
| `lampcool3_wood_touch_02` | side_unexplained | 0.29 | 0.35 | 0.0834 | 0.0834 | on a barrel of the other color | on a barrel of the other color |
| `lampcool6_glass_occl_02` | outline_unknown thin | 0.33 | 0.33 | 0.0986 | 0.0823 | on nothing | on nothing |
| `lampcool6_glass_occl_02` | outline_unknown thin | 0.31 | 0.31 | 0.1188 | 0.0698 | on nothing | on nothing |
| `lampcool6_glass_occl_02` | side_unexplained | 0.29 | 0.29 | 0.0855 | 0.1145 | on nothing | on nothing |
| `lampcool6_ottoman_occl_02` | outline_unknown thin | 0.22 | 0.57 | 0.098 | 0.0995 | strict on a found barrel | on a found barrel |
| `lampmid3_wood_cluster_01` | side_unexplained | 0.33 | 0.52 | 0.0858 | 0.0858 | strict on a found barrel | on a found barrel |
| `lampwarm3_wood_core_01` | side_unexplained | 0.36 | 0.51 | 0.0894 | 0.0826 | strict on a found barrel | on a found barrel |
| `lampwarm3_wood_occl_02` | side_unexplained | 0.31 | 0.31 | 0.1089 | 0.0848 | on nothing | gain |
| `lampwarm6_glass_neg_02` | outline_unknown thin | 0.26 | 0.26 | 0.1395 | 0.1041 | on nothing | on nothing |
| `lampwarm6_ottoman_clutter_01` | outline_unknown thin | 0.25 | 0.35 | 0.0811 | 0.1033 | on a missed barrel, loose | on a missed barrel, loose |
| `lampwarm6_ottoman_core_01` | outline_unknown thin | 0.14 | 0.38 | 0.1073 | 0.1109 | on nothing | strict on a found barrel |
| `lampwarm6_wood_close_01` | outline_unknown thin | 0.09 | 0.95 | 0.1248 | 0.1265 | strict on a found barrel | strict on a found barrel |
| `overheaddim_palewood_close_01` | outline_unknown thin | 0.09 | 1.08 | 0.1275 | 0.1812 | strict on a found barrel | strict on a found barrel |
| `overheaddim_palewood_occl_02` | side_unexplained | 0.36 | 0.48 | 0.1293 | 0.1787 | on a missed barrel, loose | gain |
| `window_abpwhite_occlx_02` | outline_unknown thin | 0.22 | 0.38 | 0.0813 | 0.1899 | on nothing | gain |
| `window_abpwhite_occlx_03` | side_unexplained | 0.28 | 0.44 | 0.0946 | 0.1009 | gain | on nothing |
| `window_black_clutter_02` | side_unexplained | 0.40 | 0.50 | 0.1504 | 0.1031 | on a found barrel | on a found barrel |
| `window_black_clutter_02` | outline_unknown thin | 0.24 | 0.59 | 0.107 | 0.1453 | strict on a found barrel | on a found barrel |
| `window_light_occl_01` | outline_unknown thin | 0.18 | 0.27 | 0.1868 | 0.0665 | on nothing | strict on a found barrel |

`verify/front`, one row each (the check asks for 20 own pixels):

| frame | own pixels | explained | the dropped box |
|---|---:|---:|---|
| `both_abpgray_clutter_01` | 0 | 1.0 | on a barrel of the other color |
| `lampcool3_wood_occl_01` | 0 | 1.0 | on a barrel of the other color |
| `lampmid6_wood_occl_01` | 0 | 1.0 | on a barrel of the other color |
| `lampwarm6_bathtile_core_01` | 5 | 0.971 | on a barrel of the other color |
| `lampwarm6_bathtile_touch_01` | 14 | 0.981 | on a barrel of the other color |
| `overheaddim_palewood_clutter_01` | 7 | 0.995 | on a found barrel |
| `window_abpwhite_occlx_17` | 0 | 1.0 | on a barrel of the other color |
| `window_black_far_01` | 19 | 0.0 | strict on a found barrel |
| `window_light_cluster_01` | 3 | 0.989 | on a missed barrel, loose |
| `window_light_far_02` | 0 | 1.0 | on a barrel of the other color |

