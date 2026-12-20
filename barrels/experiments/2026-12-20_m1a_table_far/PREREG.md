# M1a: wider colors only far from the table's own colors (plan, written after the measuring step and before any judged run; 2026-12-20)

**Asked by:** `docs/TODO.md`, "Now (2026-12-19)", row M1 (Tanush's idea). Branch `wip/exp-m1a-table-far`, from
`wip/versions`. Not merged. Another worker (M1b) looks at other ways; this item stays on the table distance.

**The idea.** Under a warm lamp the lit blue of a barrel keeps its hue and falls to saturation 40 to 50 (floor 113),
and lit orange goes past hue 13. Plain wider ranges paint them, and also walls, jars and tiles. So: read the table's
own colors from the bottom rows of the frame (the reader of L-g, `tablerow.read`), and let a pixel take the wider
range only when its color is far from every color the table shows.

**Rules kept.** Train frames only (`judge.load_frame` refuses the rest). No test frame is opened and
`results/2026-12-20_test_look/` is not read. No new data, nothing learned. Brightness 1 is out of every fitted number
and every headline; brightness 3 is in. Dave's two frames are looked at afterwards and choose nothing. Defaults
unchanged: `Current` equals `pipeline.detect_frame` and finds 168.08 of 219; `python -m pytest` passes; no `DetConfig`
field is added. Stage 1 only (the clean train photos); no full check from this item.

## 0. What was already known when this was written (said plainly)

The order was: measure, then write this. So this plan is not blind to the pixel tables.

- **Seen before writing:** `results/2026-12-20_m1a_table_far/measure.md` and `fit.md` (step 1: pixels only, no
  detector version run, nothing judged).
- **Also run before writing:** a smoke test of the new code on three train frames (`lampwarm6_wood_core_01`,
  `lampwarm6_ottoman_touch_01`, `window_light_neg_01`), to see that it runs. Its boxes were printed. Nothing below
  was chosen from them.
- **Not run before this was committed:** any version over the train frames, any count, any judge.
- The numbers of the table cloud (section 1) were in the code before the measuring step ran.
- The two pixel-level stop conditions (section 3) are the coordinator's two examples taken literally. Their
  thresholds were typed after the tables were seen. Section 3 says why the outcome does not depend on them.

## 1. The table's colors and the distance (`src/barrels/tablefar.py`)

1. The fixed colors' mask of the picture the color step reads; stages 1 to 10 on it. These are the boxes the
   detector has at that point.
2. `tablerow.read` on the same picture with those boxes masked: the bottom 96 rows, close-ups taken out, glare not
   read. No answer when under a quarter of the band is left.
3. **The cloud.** The read pixels that are bright enough to be painted at all (brightness at least 40, the color
   step's own gate) are counted in a small map: hue in cells of 2 steps (around the circle) against saturation in
   cells of 8 steps. A cell is a table color when it holds at least 0.05 % of the read pixels (and at least 2).
4. **The distance** of a pixel = how far its own cell is from the nearest table cell, in hue steps, where 4
   saturation steps count as 1 hue step (about the ratio of the camera noise in the two). A table with no cell at
   all (a black table) is far from everything.
5. **Far** = distance at least T. T is the one fitted number.

| number | value | chosen |
|---|---|---|
| cell size | 2 hue steps, 8 saturation steps | before measuring: about twice the camera noise of a mid-bright pixel |
| saturation against hue | 4 to 1 | before measuring: the noise ratio (`maskx.py`: hue moves 40 x sigma / chroma, saturation 255 x sigma / brightness) |
| brightness gate of the cloud | 40 | the color step's own `v_min` |
| a cell is a table color | 0.05 % of the read pixels, at least 2 | before measuring: about 30 pixels of a full band, so stray pixels are not a color and a glare streak or a tile's grout is |
| the wider window | orange hue to 20, blue hue from 95, blue S from 35 | With-correction's patch window with the blue floor at 35 (the task's two windows; 35 is the wider one) |
| T | 4 (2 with the glass table left out, 6 with the wood desk left out) | fitted, section 2 |

**When the reader gives no answer:** no pixel is far. No reading, no wider colors.

Three other distances were measured beside this one (the same cloud in log R/G against log B/G; the distance to the
table's median color; that over the table's spread). None separates better where it matters (`fit.md`, section 3), so
the one in the window's own units is kept.

## 2. How T is chosen (mechanical; `fit.py`)

T can only do one thing: take the table itself out of the wider window. So it is read where the window paints the
table: every (family, place, class) with at least 1,000 added pixels per frame in the band (9 such pairs: wood desk,
bath tile, pale wood, glass, and on the corrected picture also the ottoman and the ABP white table). There
J(T) = the share of the wanted pixels on labelled barrels at distance at least T, minus the share of the mid-zone
pixels (the table farther away) at distance at least T. The score of T is the mean of J over the pairs. Grid 2, 4, 6,
8, 12. The highest score wins, the smaller T on a tie. Leaving a place out = dropping its pairs.

Result: all places together pick **4**. Eight folds pick 4; without the glass table the pick is 2; without the wood
desk it is 6. So the held-out result is assembled: the glass table's frames from the version with T = 2, the wood
desk's from T = 6, every other frame from T = 4. The in-sample version (T = 4 everywhere) is reported beside it.

## 3. The rule as stated, per pixel: stopped

**The rule:** every pixel inside the wider window, not painted by the version's own color step, and far from the
table, is painted. No other test.

**Stop conditions** (the coordinator's two examples, taken literally), each place at its held-out T:

1. The rule keeps under half of the wanted pixels on the barrels the base version misses (pooled, per family).
2. At some place over half of everything else (the added pixels off every barrel, above the band) survives, and that
   is at least 1,000 pixels per frame.

**Outcome (`fit.md`, section 4): both hit.**

- Stop 2 is hit at 7 of 10 places on the original picture and at 8 of 10 on the corrected one. At the home white
  table 100 % of 41,646 blue pixels per frame survive; at the ABP white table 94 % and 99 %; at the campus table
  93 %. This does not depend on the share I typed: a wall, a coat or a jar is simply not the table's color, so nearly
  all of it is far. Any share under 90 % gives the same answer.
- Stop 1 is hit on the original picture (16 % kept) and not on the corrected one (71 %). The 16 % is mostly four huge
  close-ups (the held blue barrel at the wood desk): the detector does not box them, so the reader takes them for
  the table and their own color becomes a table color. Barrel by barrel it is milder: of 51 missed barrels with
  added pixels, 33 keep at least half and 13 keep none.

**So the per-pixel rule is stopped on both bases.** It cannot enter whatever it shows. One clean run of it per base
is made as a **reference** (`<base>+table-far-colors`, T = 4), only to put a box count beside the pixel tables.

## 4. The close variant that goes on: far from the table, in barrel-sized patches

**Why this one.** The measuring step shows the distance does its one job. Where the table is inside the window it
takes the table out and keeps most barrel pixels (wood desk, orange: 2 % of everything else survives, 51 % of the
wanted pixels on the original picture and 82 % on the corrected one; bath tile: the chance that a wanted pixel is
farther than another is 0.95). It does nothing about things that are not the table. The existing guard against
those is the patch rule of the 2026-12-04 block: a wider-window pixel is kept only in a patch the size of a barrel.
The patch rule alone fails on a table inside the window, because the barrel's added pixels and the table's are one
giant patch. So the two are put together: the table distance first, then the patch rule.

**The rule.** After the version's own color step: the pixels of the wider window that the version did not paint and
that are far from the table are candidates. They are kept only in barrel-sized patches, by `colorx.sized` with the
version's mask as its core and With-correction's own patch numbers (`mode` nodown, `link` 10, `fill` 0.4). Adds only:
no pixel the version painted changes. No answer from the reader: nothing is added.

**Fixed now:** the window (section 1), the patch numbers (With-correction's, unchanged), T (section 2). Nothing else
is tried. No second window, no second distance, no other patch numbers.

**Where it may enter.**

- **With-correction:** stop 1 is not hit. `With-correction+table-far-colors-in-patches` is the candidate.
- **No-correction:** stop 1 is hit, so by this item's own rule the variant is stopped there as well. It is still run
  once (`No-correction+table-far-colors-in-patches`) and reported as a **reference that cannot enter by this plan**.
  The coordinator sees the numbers and the reason. (Where the table shows no paintable color, at the ottoman and the
  black table, the distance is open and the variant is the plain patch rule; C1s with the plain patches gained 13
  and lost 6 on 2026-12-13.)

**What the distance itself adds** is read against a second reference on each base: the same step with no table test
(`<base>+wider-colors-in-patches`, T = 0).

## 5. The versions and the judged runs (stage 1: the clean train photos)

Spec key: `table_far` (`experiments/2026-12-04_color/arms.py`), default absent. Every existing version has no such
key and runs the code it ran before.

| version (spec file name) | base | `table_far` | role |
|---|---|---|---|
| `With-correction+table-far-colors-in-patches` | With-correction | T 4, patches | candidate, in-sample T |
| `With-correction+table-far-colors-in-patches-T2`, `-T6` | With-correction | T 2, T 6, patches | the held-out frames of the glass table and the wood desk |
| `With-correction+wider-colors-in-patches` | With-correction | no table test, patches | reference: what the distance adds |
| `With-correction+table-far-colors` | With-correction | T 4, every pixel | reference: the stopped per-pixel rule |
| `No-correction+table-far-colors-in-patches`, `-T2`, `-T6` | No-correction | as above | reference (stop 1), held-out assembled the same way |
| `No-correction+wider-colors-in-patches` | No-correction | no table test, patches | reference |
| `No-correction+table-far-colors` | No-correction | T 4, every pixel | reference: the stopped per-pixel rule |

Runs, each through the shared slot wrapper with `--jobs 3`:

1. `check.py "No-correction" <its five> --base "No-correction" --clean --out results/2026-12-20_m1a_table_far/clean_vs_No-correction`
2. the same for With-correction;
3. once against Current (`--base today`): the two T = 4 patch versions and the two bases.
4. `heldout.py`: the held-out result per base, assembled from the stored clean boxes of runs 1 and 2 (glass table from
   T 2, wood desk from T 6, the rest from T 4), judged by `judge.compare` against the base's boxes of the same run;
   found over the 231 in-scope frames by `counting.tally`; the five warm-lamp sets one by one.

**The pass rule** is the coordinator's entry rule, fixed in
`origin/wip/exp-color-block-finalists:barrels/experiments/2026-12-20_color_block_finalists/PREREG.md`: against its
own base on the clean photos, found up by at least 0.5 placements, gained at least three times lost, no box on a
clean empty frame, boxes off a barrel up by at most 0.5, boxes on cluttered empty frames not up. Brightness 1 out of
the count. **The held-out result is what counts.** A version that passes in-sample and not held-out does not pass.

**Stops in the judged step.** A box on a clean empty frame, or found below the base: that version is out. No number
is changed after a run. If the candidate fails, the result is "the idea adds nothing safe on top of the patches",
and the tables of step 1 say why.

## 6. Not done here

No noise copies, no count gate, no flicker run (the coordinator's finalists get those). No walkthrough. No doc under
`barrels/docs` is edited. The gallery does not know the key `table_far`: a tab of these versions would show the
boxes and a note that the step view may miss its paint.

## 7. Open details decided here

- **Which boxes the reader gets:** stages 1 to 10 on the fixed colors of the picture the color step reads, with the
  version's own detector numbers (as L-g's table gate). The version's later boxes do not exist yet at the color step.
- **With the still camera** (`x_mask`, both bases): the wider window is segmented through the same sticky step as
  the fixed colors, with its own memory. On one clean photo there is no memory and it is the plain window.
- **The body proposer** paints into the version's color mask (`arms.color_mask`); the new step is in that mask too.
- **Live hints** are not passed to the new step.
- **In scope:** the 231 train frames without brightness 1. check.py's "found of 219" still averages brightness 1 in;
  both are reported.
