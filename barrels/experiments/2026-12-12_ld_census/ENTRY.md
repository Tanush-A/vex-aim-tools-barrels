# ENTRY: L-d, for every miss, was the barrel painted? (2026-12-12)

Branch `wip/exp-ld-census` (from `wip/versions` 8344a00). Plan: `PREREG.md`, committed (first commit of the branch)
before any run; amendment 1 (details fixed while coding) committed before the first frame was run. A measuring job:
no detector change, nothing fitted, no new data, train frames only (`judge.load_frame` refuses the rest). Dave's two
frames were looked at, not scored, and set nothing. `today` still finds 168.08 of 219. Not merged anywhere.

All tables: `results/2026-12-12_ld_census/census.md`. Every miss: `misses.json`. The frames behind each cell:
`cells.json`.

## Short answer

**Most misses are color problems, in every version. The logic bugs are few, and they grow as the paint gets better.**
In scope (brightness 1 out), 219 placements, each barrel once:

| version | found | not found | A, not painted | B, painted, never proposed | C, proposed, dropped | D, a box that does not count |
|---|---:|---:|---:|---:|---:|---:|
| today | 172.47 | 46.53 | **37.67** (81 %) | 0.25 | 1.42 | 7.20 |
| C1s (and C1) | 190.08 | 28.92 | **19.83** (69 %) | 1.50 | 3.00 | 4.58 |
| N10S1 | 194.83 | 24.17 | **12.83** (53 %) | 2.42 | 3.58 | 5.33 |

- **Color (A):** today 37.67, C1s 19.83, N10S1 12.83 placements.
- **Logic (B + C):** today 1.67, C1s 4.50, N10S1 6.00.
- **A box is there but does not count (D):** today 7.20, C1s 4.58, N10S1 5.33. Almost all are the barrel's own box
  with its bottom edge off.
- Brightness 1 at the wood desk (out of scope): nothing is found (N10S1 0.33 of 21), and 60 of the 63 misses per
  frame are color (N10S1 59 of 62).

**This split leans on the threshold.** "Painted" is a quarter of the body and a quarter of the stripe. With the loose
threshold (a tenth) the same misses read: today A 29.75 / B 8.17, C1s A 15.00 / B 6.33, N10S1 A 5.83 / B 9.42. So 5 to
8 placements per version are painted faintly, between a tenth and a quarter. Whether a better rule could use that
little paint is open. With the strict threshold (a half) nearly everything is color.

## Checks

| version | found, this run | stored | traced boxes differ on | classes add up to |
|---|---:|---:|---:|---|
| today | 168.08 | 168.08 | 0 of 261 frames | 50.92 = 219 - 168.08 |
| C1s | 184.81 | 184.81 | 0 of 261 | 34.19 = 219 - 184.81 |
| N10S1 | 189.17 | 189.17 | 0 of 261 | 29.83 = 219 - 189.17 |

The traced run (`steptrace.py`) follows a version step by step and keeps every pass of stages 1 to 10. Its final boxes
equal the clean judge's on every frame of every version. C1 was not run again: on one clean photo C1s is C1, and their
stored clean boxes are the same on 261 of 261 frames. `python -m pytest`: 1073 passed.

A check of the method on a known case: `lampcool3_wood_occl_04`, the front blue barrel (the L-a frame). The census
says C: stage 11 painted it, stages 1 to 10 made a box that would have been a strict hit (overlap 0.92), and the
add-only rule dropped it because it is on the back orange barrel's found box. That is what the navigator saw. (In
N10S1 the same frame flips: the blue barrel is found, and the orange one behind it is missed, not painted.)

## 1. C1s: place by class, and by light (in scope)

A cell is `placements (barrels per frame)`.

| place | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found | A / B, loose 0.10 | A / B, strict 0.50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| home, white table | 29 | 28.00 | 0 | 0 | 1.00 (1) | 0 | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| campus study room | 35 | 35.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| ABP white table | 32 | 27.00 | 4.00 (4) | 0 | 0 | 1.00 (1) | 5.00 (5) | 1.00 / 3.00 | 4.00 / 0.00 |
| ABP gray table | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) | 0.00 / 0.00 | 0.00 / 0.00 |
| pale wood (UC) | 15 | 13.00 | 1.00 (1) | 1.00 (1) | 0 | 0 | 2.00 (2) | 0.00 / 2.00 | 2.00 / 0.00 |
| glass table | 15 | 15.00 | 0 | 0 | 0 | 0 | 0 | 0.00 / 0.00 | 0.00 / 0.00 |
| bathroom tile | 15 | 14.25 | 0.75 (3) | 0 | 0 | 0 | 0.75 (3) | 0.75 / 0.00 | 0.75 / 0.00 |
| ottoman | 15 | 10.00 | 4.25 (17) | 0.50 (2) | 0 | 0.25 (1) | 5.00 (20) | 4.25 / 0.50 | 4.75 / 0.00 |
| wood desk | 21 | 15.83 | 2.83 (17) | 0 | 1.00 (6) | 1.33 (8) | 5.17 (31) | 2.00 / 0.83 | 2.83 / 0.00 |
| black table | 26 | 17.00 | 7.00 (7) | 0 | 1.00 (1) | 1.00 (1) | 9.00 (9) | 7.00 / 0.00 | 7.00 / 0.00 |
| **all, in scope** | **219** | **190.08** | **19.83 (49)** | **1.50 (3)** | **3.00 (8)** | **4.58 (12)** | **28.92 (72)** | **15.00 / 6.33** | **21.33 / 0.00** |
| wood desk at brightness 1 (out of scope) | 21 | 0.00 | 20.00 (60) | 1.00 (3) | 0 | 0 | 21.00 (63) | 20.00 / 1.00 | 20.00 / 1.00 |

| light | placements | found | A color | B never proposed | C proposed, dropped | D box not counted | not found |
|---|---:|---:|---:|---:|---:|---:|---:|
| window | 102 | 87.00 | 11.00 (11) | 0 | 2.00 (2) | 2.00 (2) | 15.00 (15) |
| overhead | 50 | 48.00 | 1.00 (1) | 1.00 (1) | 0 | 0 | 2.00 (2) |
| window + ceiling (ABP gray) | 16 | 15.00 | 0 | 0 | 0 | 1.00 (1) | 1.00 (1) |
| lamp 6 | 66 | 57.33 | 4.67 (14) | 0.33 (1) | 1.67 (5) | 2.00 (6) | 8.67 (26) |
| lamp 3 | 66 | 46.67 | 16.33 (23) | 1.00 (1) | 0.33 (1) | 1.67 (3) | 19.33 (28) |
| lamp 1 (out of scope) | 21 | 0.00 | 20.00 (60) | 1.00 (3) | 0 | 0 | 21.00 (63) |

A placement shot under several lights counts once in each light's row, so the light rows do not add up to 219. The
glass table's lamp sets are in the lamp rows. The same two tables for `today` and `N10S1`: `census.md`.

Where C1s's color misses are: the black table 7.00, the ottoman 4.25, ABP white 4.00, the wood desk 2.83. By light:
lamp 3 has 16.33 of them, the window 11.00 (the black table's 7 and ABP white's 4). The four at ABP white are all
occluded barrels of the heavy occlusion set: two are painted a little over 20 % in both colors, one is two thirds
hidden, one has its body painted and 6 % of its stripe. They are an occlusion question more than a color question
(see cautions).

## 2. The reasons inside each class

### A: what is not painted, and why no later step painted it (C1s)

| which color is missing | placements | per frame | where (per frame) |
|---|---:|---:|---|
| body and stripe | 10.50 | 15 | black table 7, ottoman 6, ABP white 2 |
| body only | 5.08 | 22 | wood desk 14, ottoman 7, pale wood 1 |
| stripe only | 4.25 | 12 | ottoman 4, bathroom 3, wood desk 3, ABP white 2 |

| what stage 11 said at the barrel | placements | per frame | where (per frame) |
|---|---:|---:|---|
| no candidate | 10.83 | 28 | ottoman 14, wood desk 8, ABP white 3, black table 3 |
| too weak (at least half of the 1.15 floor) | 6.67 | 12 | black table 4, bathroom 3, ottoman 3, wood desk 1, pale wood 1 |
| refused: `extent_top`, read as the other color | 1.00 | 6 | wood desk 6 |
| refused: `found_already` | 1.00 | 1 | ABP white 1 |
| refused: `extent_bottom` | 0.33 | 2 | wood desk 2 |

Added after the run (a read of `misses.json`, no new run), for C1s's 49 color misses per frame:

- **Stage 12 had nothing to learn from in 33 of the 49.** No box was drawn anywhere in the frame, so it had no color
  reference. In 14 more it had an orange reference (with or without a blue one), in 2 a blue one only.
- The body proposer had 15 candidates on them: 11 times the body did not stand out from the table (`body`), 3 times
  `orange_min`, once no table beside it.
- 37 of the 49 have under 5 % of one color painted. 9 are between 10 and 25 %.
- 15 of the 49 are barrels standing free. 24 are labelled occluded, 6 are held in a hand, 4 are cut by the frame.
- At the black table, 4 of the 7 are "too weak": three with strengths 1.01 to 1.10 against the floor of 1.15, one
  with 0.62.

### B: painted, never proposed

| version | stage/why (DETECTOR-MAP names) | placements | per frame | where |
|---|---|---:|---:|---|
| today | `barrel/kept` (a touching blue pair at the ottoman: a box was made on it, and the final answer keeps a box that is the same barrel by the detector's test but counts for the neighbour; an edge case of amendment 1) | 0.25 | 1 | ottoman |
| C1s | `barrel/slice_not_full` | 1.00 | 1 | pale wood (a blue barrel cut by the frame side) |
| C1s | `stripe/area` | 0.25 | 1 | ottoman |
| C1s | `stripe/height` | 0.25 | 1 | ottoman |
| N10S1 | `barrel/slice_not_full` | 1.33 | 3 | wood desk 2, pale wood 1 |
| N10S1 | `stripe/area` | 0.33 | 2 | wood desk 2 |
| N10S1 | a box of the other color made from its paint (`cap/kept`, `barrel/kept`) | 0.42 | 2 | ottoman 1, wood desk 1 |
| N10S1 | `barrel/side_unexplained` | 0.17 | 1 | wood desk |
| N10S1 | `stripe/height` | 0.17 | 1 | wood desk |

All three of C1s's are barrels that only stage 12 painted. Five of N10S1's nine were first painted by the corrected
picture's colors, three by stage 12. The pattern: a later step paints a barrel thinly (most of them 25 to 50 % of
each color), and stage 2 or stage 3 then refuses the stripe as too small, too thin, or a slice that is not seen from
top to bottom.

### C: proposed, then dropped

| version | rule | the box made on the mask of | it would have | placements | per frame | where |
|---|---|---|---|---:|---:|---|
| today | add-only "already there", on a box of the other color | stage 11 | counted | 0.17 | 1 | wood desk |
| today | add-only "already there", on a box of its own color | stage 11 | counted | 0.25 | 1 | ottoman |
| today | stage 5, `verify: front` | the fixed colors | been loose | 1.00 | 1 | home white |
| **C1s** | **add-only "already there", on a box of the other color** | stage 12 (3), stage 11 (1) | **counted** | **1.50** | 4 | wood desk 3, black table 1 |
| C1s | stage 5, `verify: front` | the fixed colors | been loose | 1.00 | 1 | home white |
| C1s | stage 10, `verify: readings` | the frame edge | been loose | 0.33 | 2 | wood desk 2 |
| C1s | stage 12's guard, `extent_top` | stage 12 | counted | 0.17 | 1 | wood desk |
| N10S1 | add-only "already there", on a box of the other color | stage 12 | counted | 1.00 | 1 | black table |
| N10S1 | stage 5, `verify: front` | the sized patches | been loose | 1.00 | 1 | home white |
| N10S1 | stage 10, `verify: readings` | stage 12 (1), the frame edge (2) | been loose | 1.33 | 3 | black table 1, wood desk 2 |
| N10S1 | add-only "already there", on a box of its own color | stage 11 | been loose | 0.25 | 1 | ottoman |

The frames of C1s's top rule: `lampcool3_wood_occl_04` #1, `lampcool6_wood_occl_04` #1, `lampcool6_wood_cluster_01`
#2 (blue barrels, each dropped against an orange box) and `window_black_occl_04` #0 (an orange barrel labelled
occluded, dropped against a blue box). In two of the four the box "already there" is itself a wrong box (counted as
wrong color or loose), in two it is the neighbour's found box. All four dropped boxes would have been strict hits.
This is L-a's rule, and it is worth at most 1.50 placements on C1s. The home-white miss (`window_light_cluster_01`
#2) is a mostly hidden barrel; the box that stage 5 drops would not have counted.

### D: a box is there but does not count

| version | kind | placements | per frame |
|---|---|---:|---:|
| today | its own box, loose: the bottom edge (17 frames; 10 of them drawn by stage 11) | 6.37 | 17 |
| today | a box of the wrong color on it | 0.67 | 4 |
| today | two barrels in one box | 0.17 | 1 |
| C1s | its own box, loose: the bottom edge (in 3 of the 10 the overlap fails too) | 4.25 | 10 |
| C1s | a box of the wrong color on it | 0.33 | 2 |
| N10S1 | its own box, loose: the bottom edge | 5.17 | 10 |
| N10S1 | a box of the wrong color on it | 0.17 | 1 |

C1s's ten loose boxes are of two kinds. Four are barrels cut by the frame, where the box's bottom is 12 to 20 px above
the label's (tolerance 10 to 14); they are 2.33 placements. One more is a free barrel at the ottoman, 12 px high. Five
are occluded barrels whose label bottom was estimated by hand, the worst the hidden orange barrel of `*_wood_occl_04`
(up to 48 px off): there the label is as much a guess as the box. One of the two wrong-color boxes is
`lampwarm6_wood_close_01` #0: a blue close-up boxed orange by stage 4, the same thing as on Dave's `robot_snap2`
(section 4). N10S1 does not have it.

## 3. How the classes move (in scope)

| | today to C1s | C1s to N10S1 |
|---|---:|---:|
| misses fixed | 18.62 | 8.83 |
| of them, were A (not painted) | 14.50 | 6.33 |
| of them, were D | 3.62 | 1.58 |
| of them, were B or C | 0.50 | 0.92 |
| new misses | 1.00 | 4.08 |
| A that became painted but still has no box (A to B or C) | 3.00 | 0.33 |
| A that became a box that does not count (A to D) | 0.33 | 2.42 |

- **today to C1s.** 14.50 of the 18.62 gained placements were color misses that C1s's extra steps painted: the black
  table 11, the wood desk 1.5, the ottoman 1.25, the bathroom 0.75. 3.62 were loose or wrong boxes that got a good
  one. Three more placements got paint and no box (A to B 1.50, A to C 1.50): these are the logic bugs the better
  paint uncovers. One new miss (a frame-cut barrel at ABP gray, box bottom 15 px high).
- **C1s to N10S1.** N10S1 paints 6.33 more (black table 4, wood desk 1.83) and loses 4.08 that C1s had. 1.75 of
  those lost ones are no longer painted at all (the ottoman 1.25): the corrected picture takes paint away there.
  0.67 are painted and refused (wood desk), 1.25 are made and dropped.
- **What is left on N10S1:** 24.17. Color 12.83 (ottoman 5.00, ABP white 4.00, wood desk 1.33), logic 6.00 (wood
  desk 1.50, black table 2.00, home white, pale wood, ottoman), boxes that do not count 5.33.
- **What is left on C1s:** 28.92. Color 19.83, logic 4.50, boxes that do not count 4.58.
- Missed by every version: the four occluded barrels at ABP white (A each time), the hidden barrel at home white
  (C, `verify: front`, each time), and the frame-cut blue barrel at pale wood (A in today, B once a later step
  paints it).

The full matrices (class in one version against class in the next): `census.md`, "How the classes move".

## 4. Dave's two frames (looking only)

No labels, no score, and nothing is set from these frames. The barrels were pointed at by eye (`dave.py`, `ROUGH`).
The stripe rows inside a by-eye box come from our camera's geometry, and on `robot_snap2` the real stripes sit a
little higher than those rows, so the shares below are rough. Read-out: `results/2026-12-12_ld_census/dave/dave.md`;
pictures (not committed): `python experiments/2026-12-12_ld_census/dave.py`.

**`robot_snap0`: one orange barrel, a close-up cut by the frame bottom, on a dark table.**

| step | what it painted on the barrel |
|---|---|
| the fixed colors | the lit middle of the orange body (0.40 of the by-eye box). Not the pale top of the lid, not the blue stripe (0.00), not the shadowed orange under the stripe |
| N10S1's corrected picture, then its wider colors | the corrected picture loses some orange (0.32); the wider colors add the lid's rim and top (0.51). Still no stripe |
| stage 11 | no candidate at all (strength 0.00). The frame bottom cuts the body band under the stripe, so the comparison "above and below" cannot be made. The frame-edge rule only handles the left and right sides |
| stage 12 (C1s, N10S1) | learned orange only (no blue was ever painted). About 100 pixels of orange elsewhere, nothing new on the barrel |

All three versions draw the same box, `orange [211, 248, 439, 480]`, by stage 4 (close-ups): the orange blob's top row
puts its base under the frame. No box was refused. The box starts 22 px under the lid's far edge, because the top of
the lid is not painted. In the census's words: found, and the stripe is a color problem that stage 4 hides.

**`robot_snap2`: a blue barrel (left) and an orange barrel (right), a hand above both, a dark table.**

The fixed colors paint the hand orange, from the left frame edge to the right (skin is inside the orange range).

*The blue barrel.*

| step | what it painted on the barrel |
|---|---|
| the fixed colors | its orange stripe, whole. Nothing of the blue body (0.00): the lid is too gray, the shadowed side too dark |
| stages 1 to 10, today and C1s | the orange stripe alone is a blob with nothing under it but dark. Stage 4 reads it as an orange close-up and draws `orange [30, 269, 205, 480]`: **a box of the wrong color on the blue barrel** |
| stage 11, today and C1s | it does see this barrel: a blue candidate, strength 1.21 (the floor is 1.15), at the stripe. It is **refused as `found_already`**: its stripe point lies inside the wrong orange box. So the wrong box blocks the right one |
| stage 12, C1s | learns "orange" from the wrong box (the stripe and the hand) and paints 2051 more orange pixels. Nothing blue |
| N10S1 | its yield rule lets a close-up box give way when stage 11 paints a stripe of the other color inside it. Stage 11 then paints the barrel (body 0.74 of the by-eye box), stages 1 to 10 box it: `blue [0, 197, 200, 382]`. The orange box is gone |

So for the blue barrel the fixed colors are a color problem (no blue), stage 11 answers it, and what loses the barrel
in today and C1s is logic: stage 4's close-up from a lone stripe, then stage 11's `found_already`. In the census's
words: class D, a box of the wrong color (and its own box never made). N10S1 fixes it with the yield rule (L-c). The
train frames have the same case once: `lampwarm6_wood_close_01`, a blue close-up boxed orange by stage 4 in today and
C1s, found by N10S1.

*The orange barrel.*

| step | what it painted on the barrel |
|---|---|
| the fixed colors | the upper body and the lid's rim (0.48). Not the blue stripe (0.00), and only specks of the orange under the stripe |
| stages 1 to 10 | the lid's rim touches the hand, so barrel and hand are one orange blob, several barrels wide: `piece/width`. No stripe, so no stage-3 box either |
| stage 11 | no candidate: the best strength at the stripe is 0.48 with enough of the window agreeing (the floor is 1.15). The body above the stripe is bright orange, the body below is in shadow, so the weaker side of the comparison is small (the L-f case) |
| stage 12, C1s | orange only, learned from the wrong box. No blue reference, so the stripe stays unpainted |
| N10S1 | the corrected picture paints less of the body (0.24). Stage 12 now has both references (the blue barrel was found), but blue would cover 34 % of the frame and orange 4.6 % (the limit is 3 %), so it paints nothing |

No version boxes it, and no version ever paints its stripe. In the census's words: class A, the stripe is not painted.
There is a logic part too: even with the stripe painted, the upper body is one blob with the hand.

**What the two frames say together.** All three barrels lack their blue under this light: the fixed colors paint no
blue pixel in either frame. Stage 11 is the only step that can supply it, and it worked for one barrel of three (in
N10S1 only). It failed once on the frame bottom (no lower band) and once on a shadowed lower body (0.48 against 1.15).

## 5. Where the effort should go (from the counts only)

On C1s, 19.83 of the 28.92 missing placements were never painted, and the logic that follows never had a chance. The
biggest single group is frames where no box at all is drawn: stage 12 had no reference in 33 of the 49 color misses,
and stage 11 had no candidate (10.83) or a weak one (6.67). They sit at the black table (7.00), the ottoman (4.25) and
the wood desk (2.83), and 16.33 of them are under lamp 3. So the first effort is a source of paint that does not need
a found barrel or a strong stripe: that is L-f (the weak or one-sided stripe: 6.67 "too weak", three of them at the
black table within 0.14 of the floor) and L-g (a table color that does not need a found barrel). The second effort is
the add-only rule, L-a: 1.50 placements on C1s, every one a box that would have counted, the largest single logic
rule in the census. The third is boxes that are there and loose, 4.25: 2.33 of that are frame-cut barrels whose bottom
is drawn 12 to 20 px high, which is one rule; most of the rest are hidden barrels with estimated labels, which is not
worth chasing. The close-up with the wrong color (L-c) is 0.17 on the train frames and one of Dave's three barrels.
Stage 12's specks (L-b) do not show up as misses at all. One warning for L-e: N10S1 gains its paint with the
corrected picture, and the same picture costs 1.75 placements of paint that C1s had, most at the ottoman; and the
thin paint it adds is what stages 2 and 3 refuse (B 2.42, `slice_not_full` and `stripe/area`). Better paint moves
misses from color into logic; it does not remove the need for the logic fixes.

## Cautions

- **The threshold decides the A / B split.** A quarter was fixed before the run. At a tenth, C1s has 4.83 more
  placements in B and N10S1 has 7.00 more. C and D do not move.
- **Occluded barrels lean towards A.** A label covers what is hidden. Pixels under a nearer barrel's label are left
  out, but a hand, a book or clutter has no label. 24 of C1s's 49 color misses per frame are labelled occluded, and
  the four at ABP white are all of that kind.
- **"Painted" does not mean "painted well".** It asks for the right colors in the right rows, not for a solid,
  barrel-shaped region. A B miss may be paint too ragged for any rule.
- **Class D's loose boxes lean on the labels.** Five of C1s's ten have a hand-estimated bottom edge.
- **Small numbers.** Logic on C1s is 8 barrels per frame in C and 3 in B. One arrangement at the wood
  desk shot under six lamp settings gives several of them (`occl_04`, `core_01`).
- The clean photo only. Nothing here says what noise does.
- The stripe rows inside a label come from the camera geometry scaled to the label. A few rows of error move paint
  between "body" and "stripe".

## Decisions made on the way

- C1 was not run: it equals C1s on one clean photo (checked on the stored boxes, 261 of 261).
- Places are rows; "in scope" is every condition but brightness 1, and a placement's weight is 1 over its in-scope
  lights. Brightness 1 is its own row, with its own weights. The judge's 219-placement numbers are in the last row of
  each table in `census.md`.
- Light rows come from the condition's name (window, overhead, lamp 6, lamp 3); ABP gray (window and ceiling light)
  has its own row.
- The order of the classes for a miss with two causes is in `PREREG.md`. How often a second answer exists: `census.md`,
  "A miss with two causes" (C1s: 2 C misses also have a foreign box on them, 6 C or D misses are also not painted).
- Everything marked "added after the run" in section 2 is a read of `misses.json`; no planned number was replaced.

## Files

| file | what |
|---|---|
| `PREREG.md` | the plan, the definition of "painted", the classes and their order, amendment 1 |
| `steptrace.py` | a version's steps on one clean photo with every pass of stages 1 to 10 kept (mask, reason log, each box's fate) |
| `run.py` | per version and frame: the judge's boxes, the traced run, one record per miss. Writes `misses.json`, `states.json`, `check.json` |
| `tables.py` | `census.md` and `cells.json` from those (no detector runs) |
| `dave.py` | the looking-only read-out of Dave's two frames |
| `results/2026-12-12_ld_census/` | `census.md`, `cells.json`, `misses.json`, `states.json`, `check.json`, `dave/dave.md`, `dave/dave.json` |

```zsh
cd barrels
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld_census/run.py --versions today,C1s,N10S1 --jobs 3   # about 9 minutes
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld_census/tables.py
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld_census/dave.py
```
