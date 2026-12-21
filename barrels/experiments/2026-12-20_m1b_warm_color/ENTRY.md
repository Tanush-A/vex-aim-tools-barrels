# 2026-12-20: M1b, warm-light color by ways other than "far from the table" (draft entry for EXPERIMENTS.md)

**Branch** `wip/exp-m1b-warm-color` (from `wip/versions` b5d1dbbc), pushed, not merged. Plan: `PREREG.md`, committed
and pushed (c8fa6ac5) before any judged run. Train frames only; no test frame was opened and
`results/2026-12-20_test_look/` was not read. No new data, no learned part. Brightness 1 is out of every fitted number
and was never opened by the measuring scripts; brightness 3 is in. Dave's two frames were looked at only. The logic
chat does not edit `docs/`; this file is the entry.

## Short answer

- **What separates lamp-lit barrel paint from walls, jars and tiles is the light reading, and only for blue.** Read
  how yellow the brightest pixels are. Where that reads as a lamp, the blue hue range is nearly empty off the barrels
  at any saturation, so the blue limits can go far down (hue from 80, saturation from 25) and paint at most 392 new
  pixels off the barrels in any train frame. In daylight the same limits paint up to 214,000. The numbers come out
  the same in every leave-one-place-out fit.
- **Orange has no such way.** Lit orange is the color of the lamp-lit wood and tile, per pixel and against its
  surroundings. A brightness-dependent floor has nothing to work with either. Both were stopped at measuring.
- **Does a rule find more barrels safely? On No-correction yes, a little; on With-correction no.**
  `No-correction+light-following-blue` finds 193.17 of 219 in scope against 192.50 (+0.67; the judge's count 187.00 to
  187.44), 4 barrels gained, none lost, no box moved, no new box off a barrel, nothing on any empty frame. It meets the
  finalists' entry rule. **All four gained barrels are one barrel:** the blue lid held at the lens on the wood desk,
  under the mid lamp at brightness 3 and 6 and the warm lamp at 3 and 6. Nothing else on train is gained.
  `With-correction+light-following-blue` changes no box on any of the 261 frames: its corrected picture and patches
  already hold that blue.
- **The size guard is needed.** Without it the pass gains one more barrel (5 / 0) and adds 4 wrong boxes (boxes off a
  barrel 3.80 to 4.55): it fails the entry rule.
- **Rule 2 (bluer than both sides) is stopped** by the plan's rule: it finds nothing the primary does not, and adds
  one wrong box on No-correction (held out as well). It changes nothing on With-correction.
- **In the color step instead of add-only** the gain is the same on No-correction (4 / 0, 18 frames' boxes move, boxes
  off a barrel 3.80 to 3.55) and on With-correction one barrel is lost (0 / 1). The add-only pass is the form proposed.

| version | found, judge's (of 219) | found, in scope (of 219) | against its base: gained / lost | boxes off a barrel | clean-empty / cluttered-empty boxes | found per frame: warm 6 wood, warm 3 wood, warm tile, warm ottoman, warm glass | held out |
|---|---|---|---|---|---|---|---|
| No-correction (base) | 187.00 | 192.50 | | 3.80 | 0 / 0.00 | 15 of 21, 15 of 21, 14 of 15, 13 of 15, 15 of 15 | |
| **No-correction+light-following-blue** | 187.44 | 193.17 (+0.67) | 4 / 0 | 3.80 | 0 / 0.00 | 16, 16, 14, 13, 15 | yes |
| No-correction+light-following-blue-no-size-guard | 187.69 | 193.42 (+0.92) | 5 / 0 | 4.55 | 0 / 0.00 | 16, 16, 14, 13, 15 | yes |
| No-correction+light-following-blue-in-color-step | 187.44 | 193.17 (+0.67) | 4 / 0 | 3.55 | 0 / 0.00 | 16, 16, 14, 13, 15 | yes |
| No-correction+light-following-blue+bluer-than-sides | 187.44 | 193.17 (+0.67) | 4 / 0 | 3.97 | 0 / 0.00 | 16, 16, 14, 13, 15 | yes: the same counts with the wood desk's frames from the fit without it |
| With-correction (base) | 192.61 | 198.50 | | 2.83 | 0 / 0.45 | 17 of 21, 16 of 21, 14 of 15, 13 of 15, 15 of 15 | |
| With-correction+light-following-blue | 192.61 | 198.50 (+0.00) | 0 / 0 | 2.83 | 0 / 0.45 | 17, 16, 14, 13, 15 | yes |
| With-correction+light-following-blue-no-size-guard | 192.61 | 198.50 (+0.00) | 0 / 0 | 2.83 | 0 / 0.45 | 17, 16, 14, 13, 15 | yes |
| With-correction+light-following-blue-in-color-step | 192.36 | 198.25 (-0.25) | 0 / 1 | 2.83 | 0 / 0.45 | 17, 16, 14, 12, 15 | yes |
| With-correction+light-following-blue+bluer-than-sides | 192.61 | 198.50 (+0.00) | 0 / 0 | 2.83 | 0 / 0.45 | 17, 16, 14, 13, 15 | yes: the same |

Gained / lost are barrels per frame, brightness 1 out. "Held out: yes" for rule 1 because every leave-one-place-out
fit gives the numbers the named version carries. Clean photos only: no noise copy, no gate, no flicker run.

**Against Current** (the judge's count, 168.08; `clean_vs_Current`): every version reads PASS, as its base does.
`No-correction+light-following-blue` 187.44 (+19.37; 53 gained, 1 lost; boxes off a barrel 3.02 to 3.47; no box on
an empty frame); without the guard 187.69 (54 / 1; 4.05); in the color step 187.44 (53 / 1; 3.22); with rule 2 187.44
(53 / 1; 3.58). `With-correction+light-following-blue`, without the guard and with rule 2: 192.61 (+24.53; 69 / 5;
2.72; cluttered-empty boxes 0 to 0.45), the base's own numbers; in the color step 192.36 (69 / 6). For reference the
bases alone: No-correction 187.00 (49 / 1), With-correction 192.61 (69 / 5).

## Step 1, measured before any rule existed (`results/2026-12-20_m1b_warm_color/measure.md`, `misses.md`)

`misses.py` reads the stored clean boxes; `cache.py` keeps the two bases' masks; `pixels.py` makes one pixel table of
the 231 in-scope frames (every pixel of every barrel part, every fourth pixel off the barrels); `tables.py` makes the
page. Nothing was judged.

**What the bases miss under the lamps.** Stored clean boxes: Current 172.47, No-correction 192.50, With-correction
198.50 of 219, brightness 1 out. Under the five warm-lamp sets No-correction misses 12 barrels per frame and
With-correction 11; one of them is a plain barrel. The rest are hidden, cut by the frame or held at the lens. The
ones whose paint is missing are blue: the lid held at the lens on the wood desk (five lamp settings; With-correction
finds all five, No-correction none), a blue barrel behind a bag (five settings; With-correction finds two), a hidden
blue barrel on the ottoman, a blue close-up. The missed orange ones have 44 to 72 % of their middle painted already.

**Where the paint sits** (plain barrels, medians):

| blue paint (upper body) | hue | saturation | painted by the fixed colors |
|---|---|---|---|
| window and overhead sets (the black table apart: glare) | 107 to 111 | 215 to 233 | 94 to 99 % |
| cool lamp (wood 3 and 6, tile, ottoman) | 102 to 104 | 96 to 206 | 23 to 62 % |
| mid lamp (wood 3 and 6, tile 3 and 6, ottoman 6) | 100 to 105 | 50 to 124 | 0 to 56 % |
| warm lamp, ottoman | 101 | 64 | 0 % |
| warm lamp, wood 3 and 6, tile | 55 to 83 | 22 to 34 | 0 % |

Lit orange: lid hue 16 to 21, upper body 12 to 17, saturation 145 to 215, on every lamp-lit table, cool lamp included.

**Where everything else sits, and how well each way separates.**

| way | on the paint | off the barrels | verdict |
|---|---|---|---|
| A lower blue floor everywhere (hue 95 to 119, saturation from 25) | 47 to 81 % of mid-lamp blue (wood, tile, ottoman 6) | window and overhead places: 2,900 to 214,000 px a frame (walls, white tables, the glass table; 837 on the black table); cool lamp 760 to 175,000; mid and warm lamp off the glass table: 2 to 442 px | unsafe in daylight, safe under a lamp |
| **Limits that follow the light** (rule 1) | with the fixed colors, mid lamp: tile 59 and 88 %, ottoman 81 %, wood at brightness 6 50 %, wood at brightness 3 only 4 % (it reads 0.12, where the limits have barely moved); warm lamp: ottoman 56 %, wood and tile 11 to 16 % (no hue left); the lid held at the lens 74 to 98 % under the mid and warm lamp | at most 392 px in any one frame | built |
| **Bluer than both sides**, per pixel (rule 2) | the only way that reaches hue-less warm-lamp blue: 25 % of the target paint at a step of 0.8 | before the guard, lamp frames: step 0.5 over 400 px in 10 of 59; step 0.8 none over, 54 px at the 90th percentile | built, second |
| Orange hue limit raised to 16 | lid 14 to 28 % on the wood desk under the mid and warm lamp | 11,000 to 56,000 px of table a frame there; lid and wood read the same in stage 11's channel (1.15 to 1.44 against 1.26 to 1.52 under the warm lamp) | not built: lit orange IS the wood's color |
| A saturation floor that depends on brightness | under the mid and warm lamps blue is pale below brightness 130 (median 53 to 120) | in daylight blue keeps saturation 158 and more in shade (10th percentile at brightness 40 to 59) | not built: the loss comes from the lamp, not from shade |
| Only barrel-sized things (rule 3, the guard) | | | built as a switch on rules 1 and 2 |

**The light can be read, and it is the lamp, not the table.** (R - B) / (R + G + B) of the brightest pixels, the
smaller of "above row 50" and "the whole picture", set medians: every window and overhead set -0.10 to 0.00 (pale
wood -0.01, the gray table 0.00); cool lamp 0.03 to 0.07; mid lamp 0.12 to 0.22 (the dark ottoman at brightness 3:
0.07); warm lamp 0.17 to 0.34. The picture correction's own reading follows the table instead: 0.73 on the wood desk
under the COOL lamp, 0.42 on the pale wood in daylight. The glass table under the lamp reads as daylight (medians
-0.06 to 0.00, one frame 0.09; window light leaks in) and needs nothing. A close-up that fills the top rows reads
low whatever the lamp (0.01 to 0.08 on the wood desk close-ups): there the rule stays off.

## The rules (`src/barrels/warmcolor.py`, 6 unit tests; spec key `warm`, absent = nothing runs)

- **Rule 1, blue follows the light** (`"light": true`, numbers `w0`, `h1`, `s1`). Up to a reading of 0.10 the fixed
  blue limits stay (hue from 103, saturation from 113). From 0.10 to 0.15 they go down on a straight line to hue from
  80 and saturation from 25. Only blue, only downward.
- **Rule 2, bluer than both sides** (`"relative": true`, numbers `w_rel` 0.15, `delta` 0.8). Where the light reads 0.15
  or more, a pixel is blue when its neighbourhood is bluer in q than the barrel-wide boxes to its left and to its
  right by 0.8 each, and it does not read reddish.
- **Rule 3, the size guard** (`"patch": true`, the default; `false` switches it off). New paint is kept only in
  patches at most 1.3 barrel-widths wide and 1.5 tall for their row that fill 0.4 of their box (N10S1's patch rule).
- **How the paint is used** (`"where"`): `"pass"` (default) = an add-only pass after the version's whole answer: the
  paint goes into the version's color mask, stages 1 to 10 run, a box on no box of the version is added
  (`overlap.blocked`). `"color"` = painted in the color step, before everything else.

**The numbers** (`fit.py`, `results/.../fit.md`; pixels only, no detector). A setting is allowed when no training
frame gets more than 400 px of new blue paint off the label boxes; the allowed setting that paints the most blue
paint wins. Rule 1: w0 0.10, hue 80, saturation 25 on all ten places and in every one of the ten leave-one-place-out
fits; held out, no frame of the place left out goes over 400 px (worst 392). Rule 2: step 0.8 on all ten places and
in nine folds, 0.6 without the wood desk. So rule 1's versions are their own held-out runs; a rule 2 version's
held-out result takes the wood desk's frames from the 0.6 run.

## How each rule is switched on, and how it composes

- `"warm": {"light": true, "w0": 0.1, "h1": 80, "s1": 25}` = rule 1 with the guard, as an add-only pass. Add
  `"patch": false` for no guard, `"where": "color"` for the color step, `"relative": true, "w_rel": 0.15, "delta": 0.8`
  for rule 2. Any spec without the key `warm` runs exactly as before (`arms.make` only looks the key up).
- The pass is the LAST thing a version does: after stack, stage 12, the body proposer (`body`), inside the still
  camera (`avg`: it reads the median picture, as the body proposer does). It reads the photo itself, never the
  corrected picture, and paints on the version's own color mask (`arms.color_mask`: under `sized` and K that is the
  corrected picture's mask with the patches). It uses the version's `det` numbers, so `det.x_overlap` (the
  already-there rule) applies to its boxes; the touching boundary (`cutout`) does not reach it.
- It does not run stage 11 on its paint, does not feed stage 12 and has no memory between frames. The sticky color
  step (`x_mask`) does not apply to its paint.
- With `"where": "color"` the paint is in the mask every later step reads (stage 11, stage 12, the body proposer's
  mask), so boxes of the version can change.
- The gallery does not know the key: it will say so on the tab; the boxes it draws are right.

## The judged runs (`results/2026-12-20_m1b_warm_color/compare.md`; stage 1 only)

`check.py --clean` against No-correction, against With-correction and against Current, each in one call through the
slot wrapper. The bases' boxes in these runs equal the boxes stored on 2026-12-13 on 261 of 261 frames each; Current
is `pipeline.detect_frame` (checked by `check.py`) at 168.08; `python -m pytest` 1109 passed.

**No-correction.**
- `+light-following-blue` (the primary): boxes differ on 4 of 261 frames. Each is one new blue box, drawn by the
  pass, on the held lid (`lampmid3_wood_held_01`, `lampmid6_wood_held_01`, `lampwarm3_wood_held_01`,
  `lampwarm6_wood_held_01`). The lid's median reads hue 99 to 101 at saturation 96 to 118 under the mid lamp and hue 85
  to 90 at saturation 33 to 52 under the warm lamp; the rule paints 29,000 to 42,000 px of it, and stages 1 to 10
  box it as a close-up (a piece whose stripe is below the frame). Under the cool lamp the same lid stays missed: the light reads 0.05, the
  limits do not move, and its hue (99 to 102) is just under the fixed 103. Wood desk 11.00 to 11.44 in the judge's
  count; no other place moves.
- `-no-size-guard`: 10 frames differ. One more barrel (`lampmid3_bathtile_occl_02`, a half-hidden orange barrel whose
  blue stripe gets paint), the first blue barrel of the touching pair on the warm ottoman gets a box that is off
  (one box across both), and 4 new boxes that are not the one box on their barrel: three orange boxes on blue
  barrels that already have their box (`lampmid6_wood_core_01`, `lampwarm6_bathtile_touch_01`,
  `lampwarm6_wood_core_01`; in the one looked at, the far blue barrel of `lampmid6_wood_core_01`, the already-there
  rule let a box of the other color in beside the barrel's own) and one on nothing (`lampmid6_wood_touch_02`). The
  guard removes all of this, the one extra barrel included.
- `-in-color-step`: 18 frames differ, 27 boxes are drawn by other steps than before (stages 1 to 10 where stage 11
  drew them); the same 4 barrels gained, none lost, one box off a barrel fewer (`lampwarm6_ottoman_core_01`).
- `+bluer-than-sides`: the primary's 4 barrels and one wrong orange box (`lampwarm6_wood_cluster_01`; with the wood
  desk held out, one box on nothing at `lampmid6_wood_occl_01`). Stopped.

**With-correction.**
- The primary and `+bluer-than-sides`: no box differs on any frame. The held lid is found by the base (the corrected
  picture reads it at hue 105 to 108, saturation 107 to 196, inside the patches' windows), and the pass's paint
  elsewhere leads to no new box.
- `-no-size-guard`: one new box, off, on the hidden blue barrel of `lampwarm6_ottoman_clutter_01` (missed to off).
- `-in-color-step`: 3 frames differ; `lampwarm6_ottoman_edge_01`'s cut blue barrel goes from found to off. Lost 1.

**By the plan's rules.** The primary is a candidate on No-correction and not on With-correction (no gain). Rule 2 is
stopped on both bases. No version puts a box on a clean or a cluttered empty frame. No variant is proposed beyond
the primary; `-in-color-step` also meets the entry rule on No-correction but moves 18 frames' boxes for the same four
barrels and loses a barrel on With-correction.

**What the gain rests on.** One arrangement at one place: the blue barrel held at the lens on the wood desk, 4 frames
of its 6 in-scope lamp settings (0.67 of a placement). The fit never saw a number from the detector, and the four
frames are the wood desk's, which the leave-one-place-out fit without the wood desk also finds with the same
numbers. Still: one barrel, one place.

## Dave's two frames (looking only; `results/2026-12-20_m1b_warm_color/dave.md`)

Looked at after every number was fixed. They chose nothing.

- **`robot_snap0`** (the orange close-up on the dark table): the light reads 0.075 (above row 50; the whole picture
  reads 0.20), under rule 1's start of 0.10. Nothing is painted and no box changes in any version. The full lamp
  limits would paint 156 px there.
- **`robot_snap2`** (the blue barrel at the left, the orange one, the hand): the light reads 0.21, so the limits are
  fully down (hue from 80, saturation from 25). Rule 1 paints 12,733 px, all of them the lit lid of the blue barrel and
  nothing else: not the hand, not the table. **The size guard then refuses it** (44 px kept). The likely reason, not
  checked further because these frames may not steer anything: the patch is the lid alone, and the guard sizes a
  patch from its lowest row, which for a lid is far above the barrel's foot. Rule 2 paints nothing there.
- Boxes on `robot_snap2`: No-correction keeps its wrong orange close-up box on the blue barrel in every variant; the
  add-only pass cannot add a blue box on a box that is already there. With-correction keeps its blue box. Only
  `With-correction+light-following-blue-in-color-step` changes: a blue box from stages 1 to 10 and a second, wrong
  orange box on the same barrel. No version boxes the orange barrel.

## Cautions

- **Clean photos only.** No noise copy, no gate, no flicker run from this item. The light reading is one number per
  frame; a frame that reads near 0.10 to 0.15 changes its blue limits with the reading. The ramp makes that gradual;
  whether boxes come and go there is not measured.
- **Three places carry all of the lamp light** (wood desk, bath tile, ottoman). The fit is stable when any one is left
  out, but it has never seen a lamp-lit place with something bluish and big in it. The glass table under the lamp
  reads as daylight only because window light leaked in.
- **Rule 1's start sits at the edge of its budget:** `lampmid6_ottoman_neg_02` reads 0.107 and gets 392 px of the 400
  allowed. 0.12 is the next cautious value.
- **The light reading can be fooled** by a yellow thing that is also the brightest thing in the whole picture.
- **Warm-lamp blue on wood and tile has no hue.** Rule 1 reaches 11 to 16 % of it. Stage 11 paints it today where a
  stripe is readable.
- **Lit orange is not solved and cannot be by color:** it is the color of the lamp-lit wood and tile.
- The parts come from label boxes and the camera geometry, not from part labels; a hidden barrel's box also holds
  what hides it.
- The measuring page reads every fourth pixel off the barrels; `fit.py` reads every pixel.
- `PREREG.md` quotes a few measuring numbers from a first pass of the pixel table (for example "17,000 to 50,000"
  pixels of table for the orange limit, where the page now says 11,000 to 56,000 with the table band added). The
  rules and their numbers are unchanged; the page `measure.md` is the reference.

## Paths

- Code: `src/barrels/warmcolor.py`, `tests/test_warmcolor.py`; the key `warm` in
  `experiments/2026-12-04_color/arms.py` (`_with_warm`, and two lines in `make` and `color_mask`).
- Experiment: `experiments/2026-12-20_m1b_warm_color/` (`PREREG.md`, `misses.py`, `cache.py`, `pixels.py`, `tables.py`,
  `fit.py`, `make_specs.py`, `compare.py`, `look.py`, `dave.py`, `common.py`).
- Results: `results/2026-12-20_m1b_warm_color/` (`measure.md`, `misses.md`, `fit.md`, `fit.json`, `compare.md`,
  `compare.json`, `dave.md`, and the `check.py --clean` folders `clean_vs_No-correction`, `clean_vs_With-correction`,
  `clean_vs_Current`). `cache/` is not committed.
- Versions: `experiments/versions/specs/No-correction+light-following-blue*.json` and
  `With-correction+light-following-blue*.json` (ten files).
