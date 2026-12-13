# L-f: the fit of the asymmetric sandwich's two numbers (train frames, brightness 1 out; candidates, not boxes)

Made by `experiments/2026-12-12_lf_warm/fit.py` from `measure.json`; the rule is in its docstring and in `PREREG.md`. The weak side is the lower one.

Each cell, per version (today / C1s / N10S1): missed barrels that get a candidate ▏ candidates off a barrel on clean empty / cluttered empty / barrel frames. Then the score (barrels minus off-barrel candidates, summed over the three versions); `x` = not allowed (a candidate on a clean empty frame).

| S \ W | 0.35 | 0.5 | 0.65 | 0.8 | 0.95 | 1.05 |
|---|---|---|---|---|---|---|
| 1.15 | 11 ▏ 1 / 4 / 11<br>2 ▏ 1 / 4 / 9<br>8 ▏ 1 / 4 / 9<br>**-23 x** | 11 ▏ 1 / 4 / 6<br>2 ▏ 1 / 4 / 6<br>8 ▏ 1 / 4 / 6<br>**-12 x** | 11 ▏ 1 / 3 / 5<br>2 ▏ 1 / 3 / 5<br>8 ▏ 1 / 3 / 5<br>**-6 x** | 11 ▏ 0 / 2 / 4<br>2 ▏ 0 / 2 / 4<br>8 ▏ 0 / 2 / 4<br>**+3** | 10 ▏ 0 / 2 / 0<br>2 ▏ 0 / 2 / 0<br>7 ▏ 0 / 2 / 0<br>**+13** | 6 ▏ 0 / 1 / 0<br>1 ▏ 0 / 1 / 0<br>3 ▏ 0 / 1 / 0<br>**+7** |
| 1.3 | 4 ▏ 1 / 2 / 3<br>0 ▏ 1 / 2 / 2<br>3 ▏ 1 / 2 / 2<br>**-9 x** | 4 ▏ 1 / 2 / 2<br>0 ▏ 1 / 2 / 2<br>3 ▏ 1 / 2 / 2<br>**-8 x** | 4 ▏ 1 / 1 / 2<br>0 ▏ 1 / 1 / 2<br>3 ▏ 1 / 1 / 2<br>**-5 x** | 4 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>3 ▏ 0 / 0 / 0<br>**+7** | 2 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>1 ▏ 0 / 0 / 0<br>**+3** | 2 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>1 ▏ 0 / 0 / 0<br>**+3** |
| 1.5 | 1 ▏ 1 / 0 / 1<br>0 ▏ 1 / 0 / 1<br>1 ▏ 1 / 0 / 1<br>**-4 x** | 1 ▏ 1 / 0 / 1<br>0 ▏ 1 / 0 / 1<br>1 ▏ 1 / 0 / 1<br>**-4 x** | 1 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>1 ▏ 1 / 0 / 0<br>**-1 x** | 1 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>1 ▏ 1 / 0 / 0<br>**-1 x** | 1 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>1 ▏ 0 / 0 / 0<br>**+2** | 1 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>1 ▏ 0 / 0 / 0<br>**+2** |
| 1.75 | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>**+0** |
| 2.0 | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>0 ▏ 1 / 0 / 0<br>**-3 x** | 0 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>**+0** | 0 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>0 ▏ 0 / 0 / 0<br>**+0** |

**All ten places: the rule picks S = 1.15, W = 0.95 (score +13).**

At the pick, summed over the three versions: 19 missed barrels with a candidate, 6 candidates off a barrel (the stop condition of PREREG.md fires when the second is not smaller than the first).

| version | missed barrels with a candidate | off a barrel: clean empty / cluttered empty / barrel frames |
|---|---|---|
| today | 10 | 0 / 2 / 0 |
| C1s | 2 | 0 / 2 / 0 |
| N10S1 | 7 | 0 / 2 / 0 |

The barrels (frame, barrel number in the label, flags, light):

- `today`: lampcool3_wood_clutter_01 #2 (blue, plain); lampcool6_ottoman_occl_02 #0 (orange, occluded); lampmid3_wood_clutter_01 #1 (orange, occluded); lampmid3_wood_clutter_01 #2 (blue, plain); lampmid3_wood_clutter_01 #3 (blue, plain); lampmid3_wood_core_01 #3 (blue, plain); lampmid6_bathtile_edge_01 #0 (blue, truncated); lampmid6_wood_core_01 #0 (orange, truncated); lampwarm3_wood_clutter_01 #2 (blue, plain); lampwarm6_ottoman_touch_01 #1 (blue, plain)
- `C1s`: lampmid3_wood_clutter_01 #1 (orange, occluded); lampmid6_wood_core_01 #0 (orange, truncated)
- `N10S1`: lampcool3_wood_clutter_01 #2 (blue, plain); lampcool6_ottoman_occl_02 #0 (orange, occluded); lampmid3_wood_clutter_01 #2 (blue, plain); lampmid3_wood_clutter_01 #3 (blue, plain); lampmid6_wood_core_01 #0 (orange, truncated); lampwarm3_wood_clutter_01 #2 (blue, plain); lampwarm6_ottoman_touch_01 #1 (blue, plain)

The places off a barrel:

- `today`: both_abpgray_neg_02 (blue at 459, 123: pill blister pack); window_glass_occlx_16 (blue at 356, 121: dark tin with a yellow thing on it)
- `C1s`: both_abpgray_neg_02 (blue at 459, 123: pill blister pack); window_glass_occlx_16 (blue at 356, 121: dark tin with a yellow thing on it)
- `N10S1`: both_abpgray_neg_02 (blue at 459, 123: pill blister pack); window_glass_occlx_16 (blue at 356, 121: dark tin with a yellow thing on it)

## Leave one place out

| held-out place | pick without it (S, W) | score there | at the held-out place: missed barrels with a candidate (today / C1s / N10S1) | off a barrel there |
|---|---|---|---|---|
| abp_gray | 1.15, 0.95 | +16 | 0 / 0 / 0 | 1 / 1 / 1 |
| abp_white | 1.15, 0.95 | +13 | 0 / 0 / 0 | 0 / 0 / 0 |
| campus_study | 1.15, 0.95 | +13 | 0 / 0 / 0 | 0 / 0 / 0 |
| home_bathtile | 1.15, 0.95 | +12 | 1 / 0 / 0 | 0 / 0 / 0 |
| home_black | 1.15, 0.95 | +13 | 0 / 0 / 0 | 0 / 0 / 0 |
| home_glass | 1.15, 0.95 | +16 | 0 / 0 / 0 | 1 / 1 / 1 |
| home_ottoman | 1.15, 0.95 | +9 | 2 / 0 / 2 | 0 / 0 / 0 |
| home_white | 1.15, 0.95 | +13 | 0 / 0 / 0 | 0 / 0 / 0 |
| home_wooddesk | 1.3, 0.8 | +2 | 3 / 0 / 2 | 0 / 0 / 0 |
| uc_palewood | 1.15, 0.95 | +13 | 0 / 0 / 0 | 0 / 0 / 0 |

The folds do not all pick the same numbers: see PREREG.md, "Leave one place out", for how the judged run is composed.
