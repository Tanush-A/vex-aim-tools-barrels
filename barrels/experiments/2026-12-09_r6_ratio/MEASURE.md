# R6 part 0: what was measured, and both stop conditions (2026-12-09)

**Updated:** 2026-12-09. Measuring only: nothing was judged, no detector code changed, no pixel changed. Train frames
only (261; `judge.train_frames()`), no test frame, no Dave frame. Plan and both stop numbers: `PREREG.md` (committed
269cdd8 before the script read a frame). Full tables: `TABLES.md` (variant `fixed`) and `TABLES_prereg.md` (variant
`prereg`). Per barrel: `barrels.csv`; per stage 11 candidate: `candidates.csv`; per frame table color: `tables_px.csv`;
traps: `traps.json` (named by `name_traps.py` after looking at crop sheets); numbers: `numbers.json`,
`numbers_prereg.json`. Remake: `python measure13.py collect --jobs 3` (about 5 minutes), `crops`, `tables`.

**Short version.** Both stop conditions FIRED, under both variants.
- Rank 1 (the stripe as a three-channel ratio): the barrels' spread across lamps (12.2 deg) is wider than the median
  trap (9.9 deg). The jar with a teal label, the red cube toy and the blue tins point the same way as a barrel. The
  red-and-white package that stopped the weak-stripe line does NOT (23 deg), nor does the Vaseline tin (21 to 27 deg).
- Rank 3 (the light's line): blue paint and the tables move along one line (blue 0.98 of its movement), but orange
  paint does not (0.39 pooled over places). The line is almost the orange-to-blue direction (5 deg at home daylight,
  not 13), and the coordinate across it does not separate orange paint from the wood desk.

## One correction made after the first look (read this first)

PREREG's "clean barrel" left out boxes touching the frame's SIDES only. The first tables showed every barrel with an
angle error over 30 deg (24: 21 orange, 3 blue) to be a close-up whose box reaches the frame's BOTTOM (every
`*_close_01`, `*_close_02`, `*_top_01`, `*_topstripe_01`). For them the geometry picks the last searchable row (429)
and the bands sit on the wrong rows, so the "stripe" and "body" are swapped or mixed. 22 of the 24 touch the bottom
row and are left out in `fixed`; two campus close-ups end 2 to 3 px above it and stay (overhead light, so they enter
neither S nor G; they are the campus orange maximum of 175 deg). Variant `fixed` also leaves out a box touching the
frame's top or bottom (and, for rank 3 (c), the pixel samples of those frames). This was decided AFTER seeing the
`prereg` numbers. Both variants are reported; **both stop conditions fire under both**, so the decision does not rest
on the correction. Numbers below are `fixed` unless marked.

## Rank 1: the table

Definition (PREREG): per band, mean R, G, B of the usable pixels; v = log stripe - mean(log upper, log lower); mean
removed; two coordinates (a = red against blue, b = red + blue against green). Reference direction per barrel color
= mean unit vector of the clean home-daylight barrels (`window_light`): orange -176.5 deg (n 8), blue 5.7 deg (n 11);
the two are 177.7 deg apart (the same two paints, the other way round). Angle error = angle to the reference.

| group (clean, readable barrels) | n | angle error median | 90th pct | 95th pct |
|---|---|---|---|---|
| window light | 58 | 1.4 | 4.3 | 5.4 |
| overhead light | 41 | 2.0 | 6.0 | 6.4 |
| lamp-lit (lamp, mixed), brightness 1 out | 210 | 7.5 | **12.2 (= S)** | 13.4 |
| ... orange barrels only | 104 | 7.4 | 11.6 | 12.1 |
| ... blue barrels only | 106 | 7.6 | 13.0 | 14.1 |
| brightness 1 | 0 | every brightness-1 barrel is unreadable (under half its band pixels reach 25) | | |

Per condition (TABLES.md has every row; medians): under window and overhead light barrels of both colors stay within
1 to 4 deg (the gray board 9 to 10); under the lamps at the bathroom and glass 1 to 9 deg; at the wood desk 7 to 12
deg for both colors; at the ottoman under mid and warm 6, 11 to 15 deg. The direction turns with the lamp by about
the same amount for both paints, more than the theory's "fixed property of the two paints" allows; the
length falls with dim and warm light (home daylight about 2.9, wood desk at brightness 3 about 1.1).

The traps (each object once per frame, its strongest candidate at the floor 0.6):

| object | frames | angle error median (min to max) | below S (12.2) |
|---|---|---|---|
| red jar (teal label, gold lid), bathroom floor and glass | 26 | 4.8 (0.1 to 24.5) | 20 |
| blue tin with a barcode (glass) | 10 | 17.2 (9.9 to 25.2) | 4 |
| flat blue tin (glass) | 6 | 9.0 (5.0 to 26.3) | 5 |
| Vaseline tin (bathroom) | 4 | 24.2 (21.1 to 26.9) | 0 |
| red cube toy (bathroom) | 3 | 0.4 (0.4 to 3.1) | 3 |
| **red-and-white package (campus, clean empty frames)** | 2 | **23.6 (23.1 to 24.1)** | **0** |
| cream tin, blue lid (ABP white, pale wood) | 2 | 16.1 (7.3 to 24.9) | 1 |
| pill blister pack (gray board, pale wood) | 2 | 5.6 (4.4 to 6.7) | 2 |
| cardboard edge (the logged box, wood desk) | 1 | 18.1 | 0 |
| blue tube (glass) | 1 | 1.9 | 1 |
| **all 57 (G = the median)** | 57 | **9.9** | 36 |

Every stage 11 candidate at the floor 0.6 (brightness 1 out): on a barrel, strong 352 (median 4.0 deg, 92 % below S),
weak 42 (8.4 deg, 71 % below S); off a barrel, strong 9 (15.4 deg, 22 %), weak 116 (13.4 deg, 49 %). Clean empty
frames hold 3 candidates (all at `campus_light_neg_04` / `_05`; the package twice, outside S).

**Rank 1's stop condition: FIRED.** PREREG: stop if S >= G. `fixed`: S = 12.2 >= G = 9.9. `prereg`: S = 14.4 >= G = 8.8.

What it means: the direction test is real but cannot tell the jar from a barrel. The jar is a red body with a teal
label: physically the same two-color pairing, so its ratio points where a barrel's does (20 of 26 jar frames inside
S). The same holds for the red cube toy (0.4 deg) and the blister packs. It does reject the package and the Vaseline
tin, the objects a single red-blue number could not.

**Caution on G (sensitivity, not a change of the decision).** G counts each object once per frame, so the jar is 26 of
57 entries. Counting each object once overall (the median of the ten object medians) gives about 12.6 deg in `fixed`,
which would be just above S = 12.2 (no stop), and about 10.7 against S = 14.4 in `prereg` (stop). The pre-registered
count is the one used.

**For information only, in-sample (not part 1, nothing run through the detector):** with part 1's numbers fitted on all
places (T = 14.0 deg, L = 0.535), weak candidates passing the direction test AND today's guards: 29 on barrels, 33
off a barrel or on the wrong color (19 of them the jar, 3 the red cube toy), 0 on clean empty frames, 11 on cluttered
empty frames. So the rule would likely have removed the package but added boxes on the jar and the toy.

## Rank 3: the table (for the rank 3 agent)

Plane: x = log R/G, y = log B/G (logs of band means). Orange paint = orange barrels' body bands and blue barrels'
stripe bands; blue paint the other way round; table = each frame's median R, G, B in rows 240 to 479 outside every
label box grown by 15 %. Clean readable barrels only.

| condition | place | light | orange paint (x, y) | n | blue paint (x, y) | n | table (x, y) | frames |
|---|---|---|---|---|---|---|---|---|
| both_abpgray | abp_gray | mixed | +2.026, -0.248 | 10 | -1.289, +1.107 | 10 | +0.396, +0.101 | 8 |
| window_abpwhite | abp_white | window | +0.912, -0.732 | 17 | -1.370, +0.778 | 17 | +0.026, -0.063 | 17 |
| campus_light | campus_study | overhead | +0.833, -0.664 | 31 | -0.668, +0.463 | 31 | -0.045, -0.019 | 21 |
| lampcool6_bathtile | home_bathtile | lamp | +0.833, -1.107 | 12 | -0.933, +0.319 | 12 | -0.022, -0.379 | 7 |
| lampmid3_bathtile | home_bathtile | lamp | +0.825, -1.097 | 12 | -0.071, +0.038 | 12 | +0.167, -0.629 | 7 |
| lampmid6_bathtile | home_bathtile | lamp | +0.920, -1.062 | 12 | -0.222, +0.070 | 12 | +0.183, -0.713 | 7 |
| lampwarm6_bathtile | home_bathtile | lamp | +1.018, -1.003 | 12 | +0.021, -0.175 | 12 | +0.291, -1.228 | 7 |
| window_black | home_black | window | +0.194, -0.477 | 12 | -0.640, +0.249 | 12 | +0.003, +0.000 | 10 |
| lampcool6_glass | home_glass | mixed | +0.917, -0.723 | 10 | -1.300, +0.800 | 10 | -0.142, +0.076 | 7 |
| lampmid3_glass | home_glass | mixed | +0.966, -0.718 | 10 | -1.218, +0.816 | 10 | -0.040, +0.085 | 7 |
| lampmid6_glass | home_glass | mixed | +0.981, -0.849 | 10 | -1.127, +0.773 | 10 | -0.006, +0.018 | 7 |
| lampwarm6_glass | home_glass | mixed | +1.011, -0.876 | 10 | -0.897, +0.754 | 10 | +0.073, -0.025 | 7 |
| window_glass | home_glass | window | +0.962, -0.615 | 10 | -1.285, +0.867 | 10 | -0.093, +0.155 | 8 |
| lampcool6_ottoman | home_ottoman | lamp | +0.474, -1.055 | 10 | -0.803, +0.409 | 10 | +0.000, -0.006 | 7 |
| lampmid3_ottoman | home_ottoman | lamp | - | 0 | - | 0 | +0.021, -0.034 | 3 |
| lampmid6_ottoman | home_ottoman | lamp | +0.549, -1.178 | 10 | -0.340, +0.274 | 10 | +0.017, -0.034 | 7 |
| lampwarm6_ottoman | home_ottoman | lamp | +0.580, -1.159 | 8 | -0.068, +0.043 | 8 | +0.042, -0.055 | 7 |
| window_light | home_white | window | +1.039, -0.888 | 19 | -1.336, +0.880 | 19 | -0.020, -0.111 | 16 |
| lampcool1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, +0.000 | 5 |
| lampcool3_wood | home_wooddesk | lamp | +0.588, -0.913 | 14 | -0.141, +0.115 | 14 | +0.177, -0.616 | 10 |
| lampcool6_wood | home_wooddesk | lamp | +0.684, -1.027 | 14 | -0.261, +0.192 | 14 | +0.184, -0.730 | 10 |
| lampmid1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, +0.000 | 7 |
| lampmid3_wood | home_wooddesk | lamp | +0.577, -0.801 | 14 | -0.039, +0.055 | 14 | +0.274, -0.710 | 10 |
| lampmid6_wood | home_wooddesk | lamp | +0.781, -1.020 | 14 | -0.044, +0.065 | 14 | +0.332, -1.101 | 10 |
| lampwarm1_wood | home_wooddesk | lamp (b1) | - | 0 | - | 0 | +0.000, -0.011 | 7 |
| lampwarm3_wood | home_wooddesk | lamp | +0.606, -0.958 | 14 | -0.003, -0.020 | 14 | +0.341, -1.006 | 10 |
| lampwarm6_wood | home_wooddesk | lamp | +0.837, -1.050 | 14 | +0.069, -0.077 | 14 | +0.423, -1.217 | 10 |
| overheaddim_palewood | uc_palewood | overhead | +1.062, -0.803 | 10 | -1.034, +0.774 | 10 | +0.365, -0.251 | 7 |

(n = clean readable barrels for the paints, frames for the table. The brightness-1 wood conditions have no readable
barrel; their table points are dark pixels and mean little.)

**The line** (first principal direction of 67 centred condition means: each paint centred on its own mean over all
in-scope conditions, each table on its own place's mean; brightness 1 out): direction (+0.853, -0.522), -31.4 deg in
the plane: warmer light = redder against green, less blue against green. (`prereg`: -34.9 deg.)

**(a) How much of each surface's movement lies along the line** (share of its centred variance):

| surface | share along the line | size of its movement (RMS) |
|---|---|---|
| all pooled (the fit) | 0.804 | |
| **orange paint, pooled over places** | **0.389** | across 0.31, along 0.25 (std) |
| **blue paint, pooled over places** | **0.977** | along 0.64, across 0.10 (std) |
| tables, each centred on its place | 0.618 | |
| orange paint at the wood desk (6 lamps) | 0.892 | 0.131 |
| orange paint at the ottoman (3 lamps; mid 3 unreadable) | 0.853 | 0.070 |
| orange paint at the glass table (4 lamps + window) | 0.475 | 0.100 |
| orange paint at the bathroom floor (4 lamps) | 0.271 | 0.088 |
| blue paint at the wood desk / ottoman / glass / bathroom | 0.967 / 0.977 / 0.868 / 0.963 | 0.137 / 0.339 / 0.153 / 0.414 |
| table at the wood desk / ottoman / glass / bathroom | 0.617 / 0.895 / 0.883 / 0.590 | |
| brightness 1 points (report only) | 0.576 | |

**(b) The line against orange-to-blue:** at home daylight the blue-minus-orange direction is **5.2 deg** from the
line (`prereg` 1.3 deg; the report guessed 13 from assumed sensor curves). Per condition: median 9.4 deg, range 2.0
to 30.2. So a change of lamp and a change of paint move a pixel the same way; only the size of the move differs.

**(c) The coordinate across the line, orange paint against the wood desk** (pixels, offset 8 as in
`contrast.features`; balanced error of the best single threshold, 0 = apart, 0.5 = no separation):

| condition | error across the line | error along the line |
|---|---|---|
| lampcool3_wood | 0.451 | 0.060 |
| lampcool6_wood | 0.402 | 0.030 |
| lampmid3_wood | 0.367 | 0.099 |
| lampmid6_wood | 0.190 | 0.067 |
| lampwarm3_wood | 0.293 | 0.168 |
| lampwarm6_wood | 0.094 | 0.066 |

Across the line, orange paint and wood mostly overlap (errors 0.09 to 0.45); ALONG the line they separate better (0.03
to 0.17). The across coordinate does not separate orange paint from wood.

**Rank 3's stop condition: FIRED.** PREREG: stop if the pooled share < 0.80, or orange or blue paint's share < 0.70.
`fixed`: pooled 0.804, orange **0.389**, blue 0.977. `prereg`: pooled 0.818, orange **0.432**, blue 0.969. Orange
paint's share is far under 0.70 in both: the movement is not along one line for orange paint.

**My reading, for the rank 3 agent.**
1. The light's line is real for blue paint (0.98) and for the ottoman and glass tables (0.89, 0.88), and for orange
   paint at ONE place under the lamp ladder (wood desk 0.89, ottoman 0.85; their orange moves only 0.07 to 0.13).
2. Pooled over places, orange paint moves mostly ACROSS the line (0.31 against 0.25): its position changes with the
   place (table, room, the camera's automatic white balance and exposure), not with the lamp. The bathroom and glass
   orange shares (0.27, 0.48) are shares of a very small movement (0.09, 0.10) and are less telling.
   Inference, not tested: orange paint is the color nearest the sensor's limits (blue channel about 20 of 255, red
   near clipping at bright places, clipped pixels left out of the means), so the diagonal model holds worst for it.
3. The line is within 5 to 10 deg of the orange-to-blue direction, so "slide the daylight colors along the line" would
   move orange toward blue: one free slide per barrel can also turn a wrong-colored thing into a barrel.
4. The coordinate across the line does not separate orange paint from wood (point (c)); that part of rank 3's hope
   is gone in these frames.
5. The ottoman's orange, the known doubt, is NOT the problem here once close-ups are left out (0.85; in `prereg` it was
   0.50, pulled by a close-up's swapped bands). The problem is orange paint between places.

## What is out of reach of these numbers

- Brightness 1: no barrel is readable (every one under half usable pixels), so nothing about it is known here.
- `lampmid3_ottoman`: 1 readable barrel (orange) of 15; its rank 3 point is one barrel.
- The traps were named by me from crops; the jar dominates their count. Everything was measured on train frames that
  also shaped stage 11 itself.
