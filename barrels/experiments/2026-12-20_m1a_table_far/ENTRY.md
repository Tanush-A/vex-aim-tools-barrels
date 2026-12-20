# 2026-12-20: M1a, wider colors only far from the table's own colors (draft entry for EXPERIMENTS.md)

**Branch** `wip/exp-m1a-table-far` (from `wip/versions`), pushed, not merged. Plan: `PREREG.md`, committed (`9705fca4`)
and pushed before any version was run over the train frames. Train frames only; no test frame; no new data; nothing
learned; no pixel changed by the new step. Brightness 1 is out of every number. Dave's two frames were looked at
only. Stage 1 only: the clean photos. No full check.

**The idea (Tanush).** Under a warm lamp lit blue keeps its hue and falls to saturation 40 to 50, and lit orange goes
past hue 13. Wider ranges paint them, and also walls, jars and tiles. So read the table's own colors from the bottom
rows (the reader of L-g) and let a pixel take the wider range only when its color is far from every table color.

**Answer in one line.** The distance does one job well and only that job. It takes the table itself out of a wider
window (the wood desk, the tile, the glass). It does nothing about a wall, a coat or a jar, because those are not the
table's color either. As a rule on its own it adds many stray boxes and loses barrels. Put in front of the barrel-sized
patch rule it adds nothing on With-correction (held-out +0.00, 2 gained, 2 lost) and loses on No-correction (−0.92).
No version passes the entry rule. No box on a clean empty frame anywhere.

## What was built

- `src/barrels/tablefar.py` (new; 7 unit tests in `tests/test_tablefar.py`). The table's colors as a cloud: the clean
  bottom-row pixels bright enough to be painted, counted in a map of hue (2 steps a cell) against saturation (8 steps
  a cell). A cell is a table color when it holds 0.05 % of the read pixels. The distance of a pixel is how far its
  cell is from the nearest table cell, in hue steps (4 saturation steps = 1 hue step). A black table has no cell and
  is far from everything. No answer from the reader: nothing is far.
- **Spec key `table_far`** in `experiments/2026-12-04_color/arms.py`, absent by default:
  `{"win": the wider window, "t": the distance (0 = no table test), "patch": null or the patch numbers}`. It runs
  after the version's own color step and only adds paint. It composes with `sized` (runs after it, with that mask as
  its core), `stack` (reads the picture the color step reads), `x_mask` (the wider window goes through the same
  sticky step), `cutout`, `body` (the same mask in `arms.color_mask`). Live hints are not passed to it.
- Every existing version is unchanged: No-correction and With-correction give the boxes stored on 2026-12-13 on 261
  of 261 frames; `today` equals `pipeline.detect_frame`; Current finds 168.08; `python -m pytest` passes (1110).

## Step 1, measured before any rule was fixed (`results/2026-12-20_m1a_table_far/measure.md`, `fit.md`)

231 in-scope train frames, on the original picture (family C, what No-correction's color step reads) and on the
corrected one (family N, With-correction's). The reader answers on 227 and 224 of them. The wider window: orange hue
to 20, blue hue from 95, blue S from 35. Each pixel it adds was sorted: on a labelled barrel part in the right color
(wanted), or off every barrel: in the bottom band (table), below the horizon (farther table and what stands on it),
above the horizon (walls).

**The table is taken out.** Five warm-lamp sets, original picture, orange, pixels per frame: 901 wanted against
27,356 in the band and 81,674 above it. At distance 4 none of the band survives and 6 % of the rest. At the wood desk
2 to 4 % of everything else survives; the wanted orange pixels kept are 51 % (original) and 82 % (corrected). At the bath
tile the chance that a wanted pixel is farther from the table than another added pixel is 0.95.

**Everything else is not.** Where the table is not inside the window nearly every added pixel is far from it:

| place | class | everything else, pixels per frame | far from the table |
|---|---|---|---|
| home white table | blue | 41,646 | 100 % |
| ABP white table | orange / blue | 11,045 / 3,770 | 94 % / 99 % |
| campus table | blue | 6,356 | 93 % |
| pale wood | blue | 2,162 | 100 % |
| ottoman | orange | 2,999 | 97 % |
| glass table | blue | 63,601 | 52 % (at its held-out distance 2) |
| bath tile | orange | 67,560 | 21 % (13,862 pixels left; on the frame looked at, the wooden door behind) |
| wood desk | orange | 84,512 | 1 % (at its held-out distance 6) |

**Two things the rule takes away that we wanted.** Lit orange on the wood desk is the wood's own color (lid hue 17,
S 203; table hue 18, S 208). And a close-up the detector does not box fills the bottom rows, so the reader takes the
barrel for the table: the held blue barrel at the wood desk keeps 0 to 4 % of its added pixels.

**The one fitted number.** T = 4 with every place; 4 in eight folds, 2 without the glass table, 6 without the wood
desk. The held-out result uses each place's own fold.

**Stop conditions for the per-pixel rule** (the coordinator's two examples, taken literally; typed after the tables
were seen, see Cautions). (1) Keeps under half of the wanted pixels on the barrels the base misses: **hit** on the
original picture (16 %; barrel by barrel 33 of 51 keep at least half and 13 keep none), not hit on the corrected one
(71 %). (2) Over half of everything else survives at some place: **hit** at 7 of 10 places (original) and 8 of 10
(corrected). The per-pixel rule was stopped. It was run once per base as a reference.

## The judged step (clean train photos; `results/2026-12-20_m1a_table_far/compare.md`)

Found: the judge's count (of 219, brightness 1 averaged in) and in scope (231 frames, brightness 1 out). The rest of
each row is in scope, against the version's own base. Gained and lost are barrels per frame.

| version | role | found, judge's | found, in scope | against its base | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | entry rule |
|---|---|---|---|---|---|---|---|---|---|
| Current | | 168.08 | 172.47 | | | 3.35 | 0 | | |
| **No-correction** | base | 187.00 | 192.50 | | | 3.80 | 0 | 0.00 | |
| `No-correction+table-far-colors-in-patches`, held-out | reference (stop 1) | 186.31 | 191.58 | −0.92 | 4 / 9 | 3.80 → 3.55 | 0 | 0.00 | fail |
| the same, T 4 everywhere | in-sample | 186.53 | 191.92 | −0.58 | 4 / 7 | 3.80 → 3.38 | 0 | 0.00 | fail |
| `No-correction+wider-colors-in-patches` | reference, no table test | 186.86 | 192.42 | −0.08 | 9 / 9 | 3.80 → 3.58 | 0 | 0.00 | fail |
| `No-correction+table-far-colors` | reference, the stopped per-pixel rule | 182.66 | 187.72 | −4.78 | 9 / 22 | 3.80 → 14.08 | 0 | 0.00 → 2.80 | fail |
| **With-correction** | base | 192.61 | 198.50 | | | 2.83 | 0 | 0.45 | |
| `With-correction+table-far-colors-in-patches`, held-out | **the candidate** | 192.61 | 198.50 | +0.00 | 2 / 2 | 2.83 → 2.83 | 0 | 0.45 | **fail** |
| the same, T 4 everywhere | in-sample | 192.61 | 198.50 | +0.00 | 3 / 3 | 2.83 → 2.83 | 0 | 0.45 | fail |
| `With-correction+wider-colors-in-patches` | reference, no table test | 191.61 | 197.50 | −1.00 | 1 / 2 | 2.83 → 2.83 | 0 | 0.45 | fail |
| `With-correction+table-far-colors` | reference, the stopped per-pixel rule | 189.53 | 195.03 | −3.47 | 15 / 16 | 2.83 → 29.85 | 0 | 0.45 → 5.22 | fail |

Against Current the two patch versions are a PASS (186.53 and 192.61 against 168.08), as their bases are.

**The five warm-lamp sets, barrels found per frame of 87** (boxes off a barrel beside it):

| version | wood 6 | wood 3 | ottoman | glass | bath tile | all five |
|---|---|---|---|---|---|---|
| No-correction | 15 of 21 | 15 of 21 | 13 of 15 | 15 of 15 | 14 of 15 | 72 (4) |
| + table-far colors in patches (held-out) | 15 | 14 | 12 | 15 | 14 | 70 (3) |
| + wider colors in patches, no table test | 16 | 14 | 12 | 15 | 14 | 71 (2) |
| + table-far colors, per pixel | 15 | 14 | 12 | 15 | 14 | 70 (10) |
| With-correction | 17 of 21 | 16 of 21 | 13 of 15 | 15 of 15 | 14 of 15 | 75 (4) |
| + table-far colors in patches (held-out) | 17 | 16 | 13 | 15 | 14 | 75 (4) |
| + wider colors in patches, no table test | 17 | 16 | 13 | 15 | 14 | 75 (4) |
| + table-far colors, per pixel | 18 | 18 | 14 | 14 | 14 | 78 (9) |

**What happened, version by version.**

- **The per-pixel rule.** On No-correction 29 more boxes off a barrel on 25 frames (4 of them cluttered empty
  frames), on With-correction 56 more on 35 frames (9 cluttered empty frames): the bath tile, the glass table, the
  home white table, ABP gray, the pale wood. It also loses 22 and 16 barrels; 15 and 8 of them still have a box, but
  the added paint moved it off the strict rule (found to box off). On With-correction it does find 3 more barrels
  in the warm sets (75 to 78 of 87), which is the paint the idea was after, at the price above.
- **In patches, No-correction.** The plain patches gain 9 and lose 9. Five of the 9 gains are close-ups at the wood
  desk: the held blue barrel under four lamp settings and `lampwarm6_wood_close_01`. The table test loses exactly
  those five (the barrel fills the bottom rows and is read as the table) and keeps the 9 losses, so 9 / 9 becomes
  4 / 9.
- **In patches, With-correction.** The plain wider patches lose one barrel net (1 / 2). With the table test it is
  2 / 2: gained `lampmid3_wood_occl_02` orange and `window_abpwhite_occlx_06` orange, lost `lampcool3_wood_core_01`
  orange (found to box off) and `window_black_occl_04` orange. Four frames. Nothing in the warm sets changes.

## Dave's two frames, looking only (`results/2026-12-20_m1a_table_far/dave.md`)

- `robot_snap2`, original picture: the wider window adds 10,645 blue pixels, the blue barrel's lid and body, and all
  of them are far from the dark table. On the corrected picture the table itself reads bluish (hue 104, S 48) and
  falls inside the window: 90,307 blue pixels, of which the rule keeps 10,715, again the barrel. This is the case the
  idea was made for and it works there.
- Boxes: every No-correction version with the wider window (with or without the table test) draws the blue barrel
  of `robot_snap2` and keeps the wrong orange close-up box below it. With-correction had the blue box already. The
  orange barrel of `robot_snap2` is missed by every version: its blue stripe stays unpainted.
- `robot_snap0`: no new box; on No-correction the box top moves from row 248 to 225.

## Takeaway

"Far from the table" does not tell barrel pixels from walls, jars and tiles. It tells them from the table. Where the
table is the problem (wood desk, bath tile, glass, Dave's dark table after correction) it removes the table cleanly.
The stray boxes of wider colors do not come from the table, which is what L-g found per frame and this finds per
pixel. With the patch rule as the guard, the table test neither adds barrels nor removes stray boxes on With-correction, and
on No-correction it costs the close-ups. Nothing enters. The module and the key stay as tools; the measuring tables
are the result. What is still unpainted under warm light needs something that knows a barrel from a wall, not
something that knows the table.

**Cautions.**

- The plan was written after the pixel tables were seen. The two pixel-level stop thresholds were typed then. The
  outcome of stop 2 does not hinge on the share (93 to 100 % survive at four places). Stop 1 on the original picture
  does hinge on how it is counted: 16 % by pixels, 33 of 51 by barrels.
- A smoke test on three train frames printed boxes before the plan was committed. Nothing was chosen from it.
- "Everything else" has no labels. It is sorted by rows (band, below the horizon, above it), and by eye on eight
  frames. The mid zone holds table and things together.
- The candidate's result rests on 4 barrels on 4 frames. The fold numbers (2, 4, 6) change one barrel.
- The patch numbers are With-correction's own and were not tuned. One window, one distance, one T were run.
- The reader cannot know a close-up the detector missed. The rule then protects the barrel's own color from paint.
- Clean photos only. No noise copies, no count gate, no flicker run.
- `measure.json.gz` (1 MB) is not committed: `results/.gitignore` keeps only md, csv and json. `measure.py` makes it
  again in about a minute of a job slot.
- The gallery does not know the key `table_far`; a tab would show the boxes and a note on the step view.

**Paths.** `experiments/2026-12-20_m1a_table_far/` (`PREREG.md`, `measure.py`, `tables.py`, `fit.py`, `specs.py`,
`heldout.py`, `look.py`, `dave.py`); `results/2026-12-20_m1a_table_far/` (`measure.md`, `fit.md`, `compare.md`,
`dave.md`, `clean_vs_No-correction/`, `clean_vs_With-correction/`, `clean_vs_today/`); `src/barrels/tablefar.py`;
`tests/test_tablefar.py`; ten spec files `experiments/versions/specs/{No,With}-correction+*.json`.
