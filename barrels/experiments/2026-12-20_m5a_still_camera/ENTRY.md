# ENTRY: M5a, the still camera on half-hidden barrels (2026-12-20)

Branch `wip/exp-m5a-still-camera` (from `wip/versions`). Plan: `PREREG.md`, committed and pushed (dc8d2224) after the
measuring and before any judged run. Train frames only. No test frame opened; `results/2026-12-20_test_look/` not
read. No new data, no learned part. Brightness 1 in no number that picked the rule. Nothing default changed:
`Current` is `pipeline.detect_frame` and finds 168.08; `python -m pytest` 1103 passed. Not merged.

## Short version

- **The still camera loses the two barrels mostly by ADDING paint, not by dropping it.** On `window_light_occl_01`
  the memory (the sticky pixels) keeps a clump of blue-gray wall pixels that one old copy painted above the back
  barrel. The barrel's top then reads 6 rows higher and 4 px wider, and stage 6 refuses it as too wide for its row.
  The still camera drops 10 px there and adds 87. On `window_light_occl_02` two dropped edge pixels and one added
  pixel make the top 1 px narrower and 1 row higher; the bottom reading switches to a seen end 9 px higher.
- **On all train frames the still camera adds about twice the paint it drops** (camera-matched noise, per frame: 2092
  px added, 949 dropped). The median removes false paint; the memory brings it back and more. Thin paint on barrels
  that it drops is small (99 px a frame of 12057).
- **The gentler rule: a vote, and a memory that must touch.** A pixel is painted when two of the three copies paint it,
  each read on its own. The memory keeps a pixel only where it touches such paint. Spec key
  `"still_gentle": {"base": "vote", "memory": "touch"}`, default off.
- **It keeps both barrels and costs no flicker.** `No-correction+gentler-still-camera` under the camera-matched noise:
  6 of 6 noise copies PASS (the base 5 of 6), home white on copy 4 back from 26 to 28, count gate PASS, flicker clause
  PASS. Steady barrels 378 (base 375), flickering 50 of 428 (53), stray boxes that come and go 38 (43), shown on/off
  18 (18), shown jumps 38 (37). Edge moves rise from 73 of 438 to 80 of 432, inside the plan's limit of 91.
- **The price:** under the camera-matched noise it finds 0.75 placements fewer per copy than the base (188.67 against
  189.42), almost all at the black table, where noise paint itself finds barrels. Boxes off a barrel fall from 9.77 to
  7.91 per copy. Under the judge's noise found is the same (187.89 against 187.82), 6 of 6 copies PASS, flicker the same
  or better.
- **On With-correction the same rule fails the plan.** 3 of 6 copies PASS against the base's 5 of 6. Copies 2 and 3
  fail on boxes on cluttered empty frames: stage 12's boxes on the one glass frame that already fails the base on copy
  4. The rule does not add boxes there (15 against 17 over the six copies), it moves them between copies. Found under
  noise is 2.6 placements lower per copy (black table). Its flicker numbers are all better (strays 45 to 35).
- The clean photos are unchanged by construction: the same boxes on 261 of 261 train frames for all three versions.

## 1. What the still camera drops and adds on the two barrels (`two_barrels.py`)

Noise copy 4, camera-matched noise. Paint of the barrel's color inside its label box padded 8 px.

| | newest copy alone | still camera | drops | adds |
|---|---|---|---|---|
| `occl_01` barrel 1 (blue, behind the orange barrel) | 784 px | 861 px | 10 px: 9 painted in one copy only, 1 in two; 3 thin, 7 solid | 87 px: 52 kept only by the memory, 35 painted by the median picture; 60 above the barrel's top, on the wall |
| `occl_02` barrel 1 (orange, behind the blue barrel) | 651 px | 659 px | 2 px at the right edge: one painted in one copy, one in two; both thin | 10 px: one above the top row |

`occl_01`. The wall behind the table is blue-gray, within 2 noise units of the blue limit. The oldest copy painted a
clump of it right above the barrel. The memory keeps every pixel that was painted once and is still within 2 noise
units, so the clump stays, joined to the barrel. Stage 6 reads the top showing above the front barrel: top row 108, not
114; 47 px wide, not 43. A barrel whose top is at row 108 is 37.7 px wide; the limit is 1.2 times that; no box.

`occl_02`. The top is 39 px wide and starts at row 116 in the still camera's mask; 40 px and row 117 in the newest
copy. With 40 and 117 the predicted bottom (row 161) stands. With 39 and 116 the estimate falls just far enough for a
seen end at row 152 to count as the bottom: the end of the small piece of the same barrel left of the front barrel.
The box is 9 px shorter and reads "off".

So the cause as first described (the median drops thin paint that only one copy has) holds for the two edge pixels of
the second barrel. The first barrel is the reverse: paint only one copy has is KEPT, by the memory.

## 2. The census of the paint (`census.py`, `results/…/census.md`)

231 train frames (brightness 1 out), the fixed colors, pixels per frame. Three noise copies as `check.py` plays them,
and the 11 frames of the flicker run. On a barrel = inside a label box of that color.

| | judge's noise | camera-matched noise |
|---|---|---|
| painted: newest copy alone, still camera | 11944, 12808 | 12057, 13199 |
| the still camera drops: thin on a barrel / thin off / solid on a barrel / solid off | 118 / 412 / 24 / 40 | 99 / 495 / 114 / 242 |
| the still camera adds: on a barrel / off | 396 / 1063 | 556 / 1536 |
| false paint against the clean photo: newest copy alone, still camera | 837, 1171 | 1366, 1761 |
| missing paint against the clean photo: newest copy alone, still camera | 830, 300 | 1246, 498 |
| paint that changes between two frames of a still scene: no still camera, still camera | 2337, 211 | 3585, 589 |

What it is for: paint that changes from frame to frame falls by 84 to 91 %, and missing paint by more than half.
What it costs: false paint rises by 29 to 40 %. Without the memory false paint would fall (974 and 571), but the
flicker would come back by 36 to 39 %.

Each idea, measured the same way ("given back" = the share of the flicker fall the rule brings back):

| rule | given back, camera-matched / judge's | false paint off a barrel (today 1347 / 871) | paint on a barrel dropped against the newest copy (today 212 / 142) |
|---|---|---|---|
| median only, no memory | +36 % / +39 % | 738 / 415 | 280 / 189 |
| memory only where it touches | +7 % / +5 % | 1177 / 737 | 215 / 144 |
| newest copy's paint where it touches (the first idea of the brief) | +7 % / +4 % | 1628 / 1095 | 67 / 25 |
| memory where it touches + newest where it touches | +17 % / +12 % | 1458 / 960 | 70 / 27 |
| newest copy's thin paint (the second idea) | +9 % / +8 % | 1644 / 1185 | 133 / 28 |
| all of the newest copy's paint | +12 % / +8 % | 1769 / 1201 | 32 / 5 |
| vote of the three copies + memory (the third idea) | −5 % / −2 % | 1235 / 823 | 231 / 153 |
| vote with 1 px tolerance + memory (the fourth idea) | +8 % / +6 % | 1975 / 1378 | 48 / 8 |
| **vote + memory only where it touches (judged)** | **+1 % / +1 %** | **999 / 670** | 232 / 153 |

The ideas that let the newest copy's paint back in do keep the barrel paint (dropped paint on barrels falls to a
third or less) but they let in three to four times as much paint off barrels. The vote and the touching memory go the
other way: they take out the false paint the memory adds, at no cost in flicker.

Boxes, looks only (`looks.py`; `results/…/look_cal_seeds11-13.md`, `look_cal_homewhite_seeds14-19.md`):

| camera-matched noise; found per frame / boxes not the one box on their barrel | copy 4, home white | fresh copies 11 to 13, 261 frames | fresh copies 14 to 19, home white |
|---|---|---|---|
| No-correction (the still camera today) | 26 / 1 | 1226 / 77 | 167 / 1 |
| the newest copy alone | 28 / 0 | 1205 / 78 | 166 / 2 |
| median only | 27 / 0 | 1218 / 67 | |
| memory only where it touches | 27 / 0 | 1226 / 79 | |
| memory where it touches + newest where it touches | 28 / 0 | 1224 / 87 | 166 / 1 |
| vote + memory | 27 / 0 | 1223 / 66 | |
| vote + memory only where it touches | 28 / 0 | 1221 / 64 | 167 / 1 |

The still camera is worth keeping: on the fresh copies it finds 21 more barrels than the newest copy alone, and at the
home white table 28, 28, 28 against 27, 26, 27. Copy 4 is the draw where it loses two there.

## 3. The rule and where it lives

`experiments/2026-12-20_m5a_still_camera/gentle.py`, reached through the spec key **`still_gentle`** (next to `avg` and
`x_mask`; absent = off). Wiring, three small additions: `tavg.wrap` shows its buffer of camera frames; `versions.make`
hands it to the arm when the spec has the key; `arms.make` then takes its color step from `gentle.hook`. A spec without
the key runs the same code as before.

It acts only when three copies are there. One photo, and the first two frames after a stop, are read as today.

1. **The vote.** Each of the three copies is tested on its own with today's color test. A pixel is painted when two of
   three say yes. (Today the copies are mixed into one picture, channel by channel, and that picture is tested.)
2. **The memory only where it touches.** A pixel painted on the frame before, whose reading in the median picture is
   within 2 noise units of the limit, stays painted only where it touches (8 neighbours) a pixel the vote paints.

No new number. In a version with picture correction the copies are corrected like the picture before they are tested.

Versions registered: `No-correction+gentler-still-camera`, `With-correction+gentler-still-camera` (the lead rule),
`No-correction+still-camera-touching-memory` (part 2 alone, the fallback of the plan; not needed, not judged under noise).

## 4. The clean photos are unchanged

`check.py NAME --clean --base BASE` (`results/…/clean_vs_No-correction/`, `clean_vs_With-correction/`): 0 gained,
0 lost, found 187.00 and 192.61, for all three versions. `same_boxes.py`: the boxes equal the bases' stored clean boxes
of 2026-12-13 on 261 of 261 frames (435 and 449 boxes).

## 5. The judged runs

Three full checks (`check.py`), the three the plan allowed. Each is: the clean photos, six noise copies against
Current, the count gate, the flicker run (brightness 1 out). The base rows are the stored runs of 2026-12-13 on the same
noise copies (`results/2026-12-13_c2/`). Everything beside its base, copy by copy: `results/…/compare.md`.

| version | noise | noise copies PASS | count gate | flicker clause | steady barrels | flickering | edge moves | stray boxes that come and go | shown on/off | shown jumps |
|---|---|---|---|---|---|---|---|---|---|---|
| No-correction (base) | camera-matched | 5 of 6 (copy 4 FAIL) | PASS | PASS | 375 | 53 of 428 | 73 of 438 | 43 | 18 of 435 | 37 of 432 |
| **No-correction+gentler-still-camera** | camera-matched | **6 of 6** | PASS | PASS | 378 | 50 of 428 | 80 of 432 | 38 | 18 of 429 | 38 of 429 |
| No-correction (base) | the judge's | 6 of 6 | PASS | PASS | 401 | 22 of 423 | 52 of 433 | 22 | 14 of 432 | 26 of 431 |
| **No-correction+gentler-still-camera** | the judge's | **6 of 6** | PASS | PASS | 400 | 23 of 423 | 45 of 432 | 23 | 9 of 429 | 23 of 429 |
| With-correction (base) | camera-matched | 5 of 6 (copy 4 FAIL) | PASS | PASS | 382 | 62 of 444 | 113 of 451 | 45 | 14 of 444 | 48 of 441 |
| **With-correction+gentler-still-camera** | camera-matched | **3 of 6 (copies 2, 3, 4 FAIL)** | PASS | PASS | 383 | 59 of 442 | 104 of 443 | 35 | 14 of 442 | 42 of 441 |

**No-correction+gentler-still-camera, camera-matched noise.** Copy 4: home white 26 to 28, the copy turns from FAIL to
PASS. No copy fails. Found against Current's own copy, the six copies: base 191.14, 188.16, 188.83, 186.28, 189.58,
192.53 (mean 189.42); this version 190.11, 187.05, 187.33, 187.19, 189.47, 190.86 (mean 188.67). The black table
gives the difference: 122 placements over the six copies for the base, 114 for this version. Boxes off a barrel: base
mean 9.77, this version 7.91, lower on every copy. No box on a clean empty frame in any run. Flicker by place: steady
up at the ottoman (32 to 35) and the home white table (27 to 28), down by one at the black table (10 to 9); stray boxes
that come and go fall at the bathroom tile (22 to 19) and the glass table (10 to 8); edge moves rise by one or two at
five places.

**The same version, the judge's noise.** No copy fails. Found: base mean 187.82, this version 187.89; the black table
108 placements over the six copies for both (lower on two copies, higher on two). Boxes off a barrel: 6.32 and 6.10. Flicker: edge moves 52 to 45, shown
on/off 14 to 9, shown jumps 26 to 23; steady 401 to 400, flickering 22 to 23, strays 22 to 23. At the black table steady
13 to 11.

**With-correction+gentler-still-camera, camera-matched noise: fails the plan.** Copies 2 and 3 FAIL where the base
passes; copy 4 fails for both. The reason each time: boxes on cluttered empty frames more than 3.6 over Current's
(copy 2: 4.05 against the base's 2.85; copy 3: 6.0 against 3.65; copy 4: 5.6 against 5.51). They sit on one frame,
`window_glass_occlx_16`, the cluttered glass frame that fails the base on copy 4 (the other half of M5): stage 12 draws
blue boxes on it. Boxes on that frame on copies 1 to 6 (`seed_empty.py`, `looks.py`):

| | copy 1 | 2 | 3 | 4 | 5 | 6 | sum |
|---|---|---|---|---|---|---|---|
| With-correction (base) | 3 | 2 | 3 | 5 | 2 | 2 | 17 |
| the touching memory alone | 3 | 3 | 2 | 5 | 2 | 2 | 17 |
| the vote alone | 3 | 2 | 2 | 3 | 2 | 2 | 14 |
| With-correction+gentler-still-camera | 0 | 3 | 5 | 5 | 2 | 0 | 15 |

So the rule does not add boxes on that frame. It moves them between copies, and two more copies cross the line. Found
is lower on every copy: base mean 193.19, this version 190.60; the black table 132 placements over the six copies
against 116. Boxes off a barrel 9.53 against 8.58. The flicker run is better on every number: stray boxes that come and
go 45 to 35 (bathroom tile 18 to 10, wood desk 7 to 2), edge moves 113 of 451 to 104 of 443, shown jumps 48 to 42,
flickering 62 of 444 to 59 of 442, steady 382 to 383.

## 6. Verdict against the plan

- **`No-correction+gentler-still-camera` passes.** P1: copy 4 is PASS, home white 28 of 28. P2: no copy fails. P3: the
  count gate is PASS and no clean empty frame gets a box. P4: the flicker clause is PASS; flickering 50 (limit 60), edge
  moves 80 (limit 91), steady 378 (at least 369), strays that come and go 38 (limit 47). Under the judge's noise: 6 of 6,
  gate and clause PASS, flickering 23 (limit 26). It meets the coordinator's entry rule for a noise piece on
  No-correction: the clean photos unchanged, the targeted failure gone, no failing copy the base does not also fail.
- **`With-correction+gentler-still-camera` fails P2** (copies 2 and 3). P3 and P4 hold. As it is, the piece does not
  enter With-correction. The cause is not this item's target: it is stage 12's boxes on one cluttered glass frame, which
  M3 and the other half of M5 work on. With that fixed, this check would have to be run again.
- The fallback rule (`No-correction+still-camera-touching-memory`) was not needed. It has the clean-photo check only.
- All three full checks are used.

## 7. Cautions

- **Two barrels, one noise copy, one place.** The run shows that this draw no longer fails. It does not show that no
  draw fails: on fresh copies every version, the base included, flips a barrel at the home white table about once in
  six copies, and the place margin is one barrel.
- **Not blind on the target.** The rule was seen to recover both barrels on copy 4 before the plan was written. The
  other five copies, the gate and the flicker run were not looked at before.
- **The rule was picked on the paint census and on fresh noise copies (11 to 19), on these train frames.**
- **Found under noise is a little lower** (0.75 placements per copy on No-correction, 2.6 on With-correction,
  camera-matched), at the black table. There the still camera's extra paint finds barrels; the rule takes some of that
  paint out with the false paint. It is far inside the margins, and it is a real cost. Under the judge's noise
  No-correction loses nothing.
- **The With-correction failure rests on one frame.** Three failing copies, all on `window_glass_occlx_16`. Stage 12's
  boxes there change with any change of the paint; which copies cross the line is close to chance. That cuts both
  ways: the base's 5 of 6 is not safer than this version's 3 of 6 by much, and the plan's rule still says FAIL.
- **Not run:** the six noise copies of each version against its base as the judged pair (gained and lost per copy);
  the tables give found per place per copy against Current instead. With-correction under the judge's noise. The
  fallback rule under noise.
- The dim part of the camera-matched noise rests on 13 recorded frames at two places.
- Time per frame was not measured (the machine was shared and overloaded). The vote reads three copies in place of one
  picture; each copy is read once and kept while it is among the last three.

## Files

- `PREREG.md`; `gentle.py` (the rule); `two_barrels.py`, `census.py`, `looks.py` (measuring); `clean_spot.py`,
  `same_boxes.py` (the clean photos); `compare.py`, `flicker_by_place.py` (tables); `mkspecs.py` (the spec files).
- `results/2026-12-20_m5a_still_camera/`: `compare.md` (every judged run beside its base), `census.md`, the looks,
  `versions_cal/`, `versions_old/` (the full checks), `clean_vs_*/`.
