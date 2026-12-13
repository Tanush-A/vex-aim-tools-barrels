# 2026-12-12: L-g, the table from the bottom rows, after the close-up check (draft entry for EXPERIMENTS.md)

**Branch** `wip/exp-lg-table` (from `wip/versions`), pushed, not merged. Plan: `PREREG.md`. The reader's numbers and the
measuring definitions were committed (`6d10e0e`) before anything was measured; Amendment 1 (`6eb8eed7`) before
`switch.py` ran; Amendment 2 (`17d387ea`) before any judged run; Amendments 3 (`6a90309d`) and 4 (`12f10b9e`), the
coordinator's two compute changes, before any stage 1 number was read. Train frames only; no test frame; no new data;
nothing learned; no pixel changed. Brightness 1 is out of every number. Dave's two frames were looked at only.

**The idea (Tanush, 2026-12-12).** The camera looks down, so the bottom rows are table unless a barrel is close. Read the
table's color there, with found barrels and close-ups masked out, and only when enough clean table is left. Use it (1)
as a frame-level safety switch for wider color ranges and (2) as the "table" of the body-against-table proposer.

**Hypothesis.** (a) With the detector's boxes the bottom rows give the table's color on nearly every frame, where the v1
prior without boxes failed on close-ups. (b) How close that color is to the barrel colors tells the frames where wider
windows are dangerous. (c) The same color can stand in for the side boxes of the proposer.

**Answer in one line.** (a) Yes: right on 96.5 to 99.5 % of the frames where it answers, and it answers on 96 to 98 %.
(b) No: the reading follows how much the wide windows paint, not the boxes they cause, and no rule fitted on nine
places picks the safe frames of the tenth. (c) No, on the clean photos: as the proposer's table the bottom rows add
stray boxes, as an extra check they remove one true barrel and no stray box. Only clean photos were run.

## The reader (`src/barrels/tablerow.py`, 14 unit tests in `tests/test_tablerow.py`)

`read(rgb, boxes, cam, cfg) -> TableRead`. The band is the bottom 96 rows. Every box is masked out, grown by a quarter of
its width at the sides and above and by half its height below. A close-up (a box reaching the band, or over 1.5 barrel
widths wide for its bottom row) takes its columns out of the whole band. Glare (a channel at 250 or more) is not read.
`ok` when a quarter of the band is left. It returns `ok`, `n`, the median color in RGB and HSV, the spreads, the number
of close-ups, the color of eight column blocks and how uneven they are, and the mask of the pixels used. A pure
function; inputs are the picture and the detector's boxes, never labels. Every number was fixed before a frame was read.

## Step 2a: is the reader right? (`measure.py`, `results/2026-12-12_lg_table/measure.md`)

Truth for measuring only: the same rules with the label boxes. 231 frames (brightness 1 out); the truth is ok on 221.
WRONG = the reader says ok and the truth is not ok, or the colors differ by more than 0.10 in (log R/G, log B/G) or
by more than 15 in saturation. LOST = the truth is ok and the reader is not.

| boxes from | reader ok | WRONG | WRONG of ok | LOST | what the wrong readings are |
|---|---|---|---|---|---|
| none (the v1 prior) | 231 | 23 | 10.0 % | 0 | 23 close-ups read as table, at 7 places |
| stages 1 to 10 on the fixed colors, `today`, `C1s` (the same readings) | 227 | 8 | 3.5 % | 2 | 6 = one scene, the barrel at the lens on the wood desk under six lamp settings; 1 the same scene on the black table; 1 harmless (below) |
| `N10S1` | 222 | 1 | 0.5 % | 0 | the harmless one |
| stages 1 to 10 on the corrected picture (what N10S1's color step has) | 224 | 3 | 1.3 % | 0 | 2 barrels at the lens, 1 harmless |

- **Where reader and truth are both ok the color is the same**: distance 0.000 at the median and at the 90th
  percentile, 0.083 at most; saturation within 8 (13 on the corrected picture).
- **The one real failure is a barrel at the lens that the detector does not box** (`held_01`: the lid fills the lower
  half of the frame; label flag `held`). The reader then reads lid and table together: on `lampcool6_wood_held_01`
  saturation 172 against the true 124. N10S1 boxes those barrels, so its readings are right. This is one arrangement on
  the wood desk (six lamp settings) and one on the black table: two scenes, not eight independent failures. It is also
  the scene a robot carrying a barrel sees all the time.
- The harmless one, `campus_light_top_01`: the reader keeps 27 % of the band, the truth 22 % (under the quarter). The
  color is right (distance 0.011).
- LOST, 2 frames with `today`'s boxes: a close-up box wider than its barrel (`lampwarm6_wood_close_01`, 4 % left
  against 41 %) and a detector box that reaches the band where no barrel is that close (`overheaddim_palewood_core_01`).
- The close-up check does what it was meant to: of the 35 frames with a close-up label the reader with `today`'s boxes
  is ok on 32 and wrong on 8 (the seven `held` readings and the harmless one); without boxes it says ok on all 35 and
  is wrong on 23.
- The stop condition (wrong on more than 5 % of ok frames; ok on under half) is not hit for either use.
- Cost: 27 ms a read on an idle core (median of 240 reads), a third of today's 81 ms a frame. Nothing was done about
  it; reading every fourth pixel would be the obvious first step.
- Not registered, seen afterwards: the six wrong wood readings have `uneven` 0.81 to 1.39; right readings have a
  median of 0.13 and a 90th percentile of 0.25 (one reaches 0.90). A limit on `uneven` might catch the barrel at the
  lens. Not tried.

## Step 2b: the table's color by place (`results/2026-12-12_lg_table/table_by_place.md`)

Hue 0 to 180, saturation and brightness 0 to 255. Fixed windows: orange hue 3 to 13, S from 140; blue hue 103 to 119, S
from 113. Wide windows (N10S1's): orange hue up to 20; blue hue from 95, S from 60. `in_wide` = the share of the true
table's pixels the wide windows paint, on the original picture; in brackets on the corrected picture N10S1's color
step reads.

| table | hue / S / V | `in_wide` | reads as |
|---|---|---|---|
| campus white | 73 / 26 / 170 | 0.000 (0.000) | far from both colors |
| home white, ABP white | 40 / 48 / 124, 30 / 54 / 143 | 0.000 (0.000) | far |
| ABP gray | 174 / 77 / 106 | 0.000 (0.000) | far (hue 8 from orange, S too low) |
| black table, dark ottoman | S 0, V 10 to 26 | 0.000 (ottoman warm lamp 0.09) | too dark to paint |
| bath tile, cool lamp | 33 / 85 / 174 | 0.000 (0.000) | far |
| bath tile, mid lamp 3 and 6 | 22 / 144 to 152 / 191 to 200 | 0.015, 0.062 (0.000) | orange-like saturation, hue 2 outside |
| bath tile, warm lamp | 21 / 200 / 211 | 0.465 (0.001) | half inside the wide orange window |
| glass table, window light | 105 / 70 / 172 | 0.839 (0.198) | inside the wide blue window |
| glass table, cool lamp | 99 / 58 / 178 | 0.282 (0.000) | at the edge of the wide blue window |
| glass table, mid and warm lamp | S 11 to 35 | 0.000 to 0.007 | far |
| wood desk, cool lamp 3 and 6 | 22 to 23 / 136 to 152 | 0.03 (0.00) | hue 2 to 3 outside orange |
| wood desk, mid lamp 3 / 6 | 19 / 160, 19 / 194 | 0.62, 0.81 (0.005, 0.08) | inside the wide orange window |
| wood desk, warm lamp 3 / 6 | 19 / 192, 18 / 208 | 0.86, 0.98 (0.10, 0.38) | inside the wide orange window |
| pale wood | 10 / 120 / 136 | 0.16, up to 0.43 (0.04) | orange hue, saturation just under the floor; one frame 0.31 inside the FIXED windows |

So the reading does say what Tanush expected of the tables themselves: the warm wood, the warm tile and the glass
table in daylight are near the barrel colors; the white, gray and black tables are not.

## Step 2c: does the reading predict danger? (`danger.py`, `results/2026-12-12_lg_table/danger.md`)

Six detectors a frame: fixed colors only, the wide windows in barrel-sized patches (N10S1's rule), and the wide windows
frame-wide, each in N10S1's stack (family N, corrected picture) and in C1 (family C, original picture).

| | family C | family N |
|---|---|---|
| patches: frames with a new box off a barrel | 0 of 231 | 2 of 231 (and one box fewer on 2) |
| patches: barrels found, against fixed colors | +7 | +14 |
| frame-wide: frames with a new box off a barrel | 38 | 38 |
| frame-wide: boxes off a barrel, against fixed colors | +48 | +56 |
| frame-wide: barrels found, against fixed colors | -21 | +16 |
| rank correlation of `in_wide` with the pixels the wide windows add off a barrel | 0.76 | 0.46 |
| ... with the boxes frame-wide windows add | 0.27 | 0.08 |
| frames where frame-wide adds a box although the table reads `in_wide` 0.000 | 5 of 38 | 17 of 38 |

- **The patch rule already does the switch's job.** A wood table, a tile floor or a wall is bigger than a barrel, so it
  keeps the fixed colors. On the train frames the patches add no box that a table switch could remove.
- **The patches' gains are on the tables the switch would call unsafe.** Of N10S1's +14 barrels, 7 are on the wood
  desk and 5 on the black table; in family C all 7 are on the wood desk.
- **The table predicts paint, not boxes.** A table near orange means many more painted pixels (0.76), but the boxes that
  frame-wide windows add come as often from what is above the bottom rows: the wall and door behind the white table,
  the jars on the glass table, the tiles further away. (Amendment 2 said "15 of those 38 frames"; the exact count is 17
  in family N and 5 in family C.)

## Use 1, the safety switch: STOPPED before any judged run (`switch.py`, `results/2026-12-12_lg_table/switch.md`)

The registered test: one limit on one number of the reading (`in_wide`, saturation, brightness, hue gap), fitted on
nine places, applied to the tenth; gain = barrels found minus boxes off a barrel. A switch goes on only if its held-out
total beats both "always" and "never" by 3.

| switch | always on (barrels, boxes) | best rule held out | verdict |
|---|---|---|---|
| N10S1's patches only when the table is safe | +14 (+14, +0) | +14: "always safe", or one frame short of it | STOP |
| C1s + patches only when the table is safe | +9 (+7, -2) | +8: "always safe" | STOP |
| frame-wide where the table is safe, patches elsewhere (N10S1) | -54 (+2, +56) | 0: "never safe" in every fold | STOP |

Fitted on all ten places the third switch finds "a dark table, brightness at most 32.5" (+5), which is the ottoman
alone; held out it finds nothing. So no version of use 1 was built or judged. The code (`tablegate.py`, the `table`
key of `sized` in `arms.py`) stays in the branch, off by default.

## Step 2d: the bottom rows against the table beside a barrel

For 474 labelled barrels: `q` = log((R+8)/(B+8)) of the side boxes minus that of the bottom rows. Median distance 0.12;
by place the side boxes read 0.14 to 0.27 lower than the bottom rows on the wood desk, the pale wood and the white and
gray tables, and 0.16 to 0.20 higher on the bath tile. The proposer's floor is 0.5. The two scores (body against side
boxes, body against bottom rows) rank the barrels alike (0.92); 82 % of barrels reach 0.5 either way; 6 reach it only
with the side boxes and 11 only with the bottom rows. 66 of the 79 barrels with no readable side box have a bottom
reading.

## The versions: clean photos only (use 2, and use 1 for the record)

### What was run and what was not

**Run: stage 1 only.** Every version on the clean photos against its own base (`check.py --clean`; `run_clean.py`).
**Not run, for any version of this item:** the six noise seeds, the count gate, the flicker clause, the camera-matched
noise, and the judge against `today`. The reason is the coordinator's compute triage of 2026-12-13 (a full check costs
hours of a shared slot; the one full check goes to two combined finalists, `wip/exp-c2`), not any result (PREREG
Amendments 3 and 4, both committed before a stage 1 number was read). So no version here is "passed" or "failed".
The use 1 versions were run on the clean photos at the coordinator's request although their registered verdict is STOP.

### Stage 1 (`results/2026-12-12_lg_table/compare.md`; frame by frame in `changes.md`)

| version | what | base | found | gained / lost | boxes off a barrel | clean-empty boxes | cluttered-empty boxes | enters a combination (coordinator's rule) |
|---|---|---|---|---|---|---|---|---|
| `C1s_tr` | use 2, table = bottom rows | C1s 184.81 | 184.81 (+0.00) | 1 / 1 | 3.72 -> 5.22 | 0 | 0.00 -> 0.00 | no |
| `C1s_ta` | use 2, side boxes AND bottom rows | C1s | 184.56 (-0.25) | 0 / 1 | 3.72 -> 3.72 | 0 | 0.00 -> 0.00 | no |
| `N10S1_q2p` | reference: N10S1 + the proposer as it is | N10S1 189.17 | 190.61 (+1.44) | 8 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 | yes (it is R6's piece, not this item's) |
| `N10S1b_tr` | use 2, table = bottom rows | N10S1 | 190.61 (+1.44) | 8 / 0 | 2.72 -> 4.42 | 0 | 0.45 -> 0.65 | no |
| `N10S1b_ta` | use 2, side boxes AND bottom rows | N10S1 | 190.36 (+1.19) | 7 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 | yes, but see below |
| `N10S1_tg` | use 1 (stopped), patches gated | N10S1 | 189.17 (+0.00) | 0 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 | no |
| `C1s_p` | reference: C1s + patches, no switch | C1s | 186.33 (+1.53) | 13 / 6 | 3.72 -> 3.41 | 0 | 0.00 -> 0.00 | no (gained under 3 x lost) |
| `C1s_tg` | use 1 (stopped), C1s + patches gated | C1s | 186.22 (+1.42) | 12 / 6 | 3.72 -> 3.41 | 0 | 0.00 -> 0.00 | no |

Found is out of 219 placements; gained / lost are barrels per frame. Every judge verdict against the base is NO CLEAR
DIFFERENCE. No version puts a box on a clean empty frame.

- **The bottom rows as the proposer's table (`ref`) add stray boxes and no barrels.** On C1s: one barrel gained, one
  lost, three new boxes on nothing. On N10S1 against the proposer as it is (`N10S1_q2p`): found the same (one barrel
  gained on the bath tile, one lost on the ottoman), four new boxes on nothing, one of them on a cluttered empty frame
  of the glass table. The new boxes are on the gray table, the bath tile and the glass table: places where step 2d
  showed the bottom rows are lit differently from the table beside the barrels. One comparison against a far-away
  patch of table is weaker than "stands out from both sides".
- **The bottom rows as an extra check (`also`) remove one true barrel and no stray box.** On both bases the only
  change against the proposer as it is: the blue barrel of `lampwarm6_ottoman_touch_01`, which the proposer finds, is
  refused. `N10S1b_ta` enters by the coordinator's rule only because the proposer itself does: against `N10S1_q2p` it is
  -0.25 found, boxes unchanged. Its hypothesis was fewer boxes that come and go under noise; that needs the flicker
  run, which was not made.
- **The switch does nothing useful (use 1, as the stop predicted).** On N10S1 the gated patches give the same counts as
  the patches (8 frames differ in a box edge, by 1 to 37 px; no count changes). On C1s the patches bring +1.53 without the switch and
  +1.42 with it: the switch costs the one barrel of `lampwarm6_wood_close_01`, where the reader has too little table.
- **Recommendation for the combinations:** take the proposer with `"body": {}` (no `x_table`) and the patches with no
  `table` rule. Neither L-g key earns a place on the clean photos. If the stray boxes of the proposer under noise
  turn out to matter, `x_table: "also"` is the one to try, at the cost of one ottoman barrel.
- Every difference above rests on 1 to 4 frames. The proposer's own +1.44 on N10S1 is 7 frames from three
  arrangements at two places (wood desk `clutter_01` under three lamps, ottoman `occl_02` under three lamps, ottoman
  `touch_01`).

### How each use is switched on, and how it composes

- **Use 2: `"body": {"x_table": "ref" | "also" | "fallback"}`** (`bodytable.ProposeConfig.x_table`; `""` or absent =
  off). It needs the `body` key (the proposer). It reads the same picture the proposer reads: the ORIGINAL picture
  (never the corrected one, also under image correction K), and under the still camera (`avg`) the median picture. The
  boxes it masks are the version's final boxes, whatever made them (`sized`, stage 12, cutout). When the reader has too
  little table the proposer runs as without the key. `fallback` (bottom rows only when no side box can be read) runs
  but was never judged.
- **Use 1: `"sized": {..., "table": {"max": {...}, "min": {...}, "not_ok": false}}`** (`tablegate.py`). It needs the
  `sized` key. Measures: `in_wide`, `S`, `V`, `hue_gap`, `uneven`. It reads the picture the color step reads: the
  corrected picture under K, the original otherwise, with the boxes of stages 1 to 10 on the fixed colors of that
  picture (one extra run of stages 1 to 10 and one table read a frame). The limit 0.62265 was fitted on corrected
  pictures; for a spec without K the fit was "always safe". With the sticky color step (`x_mask`) the gate calls the
  color step twice a frame, which gives the same mask (checked by reasoning, and the counts of `N10S1_tg` and `C1s_tg`
  agree with it). The body proposer's paint mask (`arms.color_mask`) applies the same gate.
- Both keys together with `sized`, `body`, K, the touching boundary (`cutout`) and the still camera (`avg`, `x_mask`)
  were run on three train frames (one frame and three frames of a still scene): they run and give boxes. That is a
  smoke test, not a judged run.
- Every version runs by name through `versions.make`: `C1s_tr`, `C1s_ta`, `N10S1b_tr`, `N10S1b_ta`, `N10S1_tg`,
  `C1s_tg`, `C1s_p` (and the existing `N10S1_q2p`).

## Dave's two frames (looking only; `results/2026-12-12_lg_table/dave.md`)

No number was chosen from these and they are in no table that decides anything.

- **`robot_snap0`** (one orange close-up in the middle of a dark table). `today`, `C1s` and `N10S1` all box the close-up
  (stage 4). The reader takes its columns out, keeps 47 % of the band and says ok: R, G, B 41 / 40 / 40, saturation 0,
  brightness 41, nothing inside the wide windows. Without boxes the reading is saturation 27, hue 3, and 6.5 % of the
  band inside the orange window: the barrel read as table, the v1 prior's mistake.
- **`robot_snap2`** (a blue barrel at the left, an orange one in the middle, a hand above). `today` and `C1s` draw one
  orange box at the left where the blue barrel stands; `N10S1` draws a blue box there. No version boxes the orange
  barrel in the middle, and its foot reaches into the band. The reader keeps 61 to 63 % of the band and says ok:
  R, G, B 49 / 44 / 41, hue 13, saturation 34, brightness 49, 0.6 % inside the wide orange window. So here a missed
  barrel is read as table; the median stays close to the table because the barrel's foot is a small part of the band.
- On both frames the reading agrees with the note in the brief: a dark table, saturation 0 to 34, far from the barrel
  colors. On the corrected picture (what N10S1's color step reads) the same table reads bluish: hue 104 to 108,
  saturation 48 to 53, and on `robot_snap2` 8.8 % of the band is inside the wide blue window.

## Cautions

- **Clean photos only.** Nothing here was run under noise. A piece that looks harmless on clean photos can still add
  boxes that come and go; a piece that looks useless (`also`) could still steady things. Neither is known.
- **Few frames, few places.** The reader's one real failure is two arrangements (the barrel at the lens on the wood
  desk and on the black table). The version differences are 1 to 4 frames each. The table colors are 10 places, and
  the three "near the barrel colors" tables are one wood desk, one bath floor and one glass table.
- **The truth for the reader is the label boxes.** A hand, a jar or a table edge has no label and counts as table in
  the truth too, so "the same as the truth" does not mean "only table".
- **A missed barrel in the bottom rows is read as table.** The median hides a small one (Dave's `robot_snap2`); a big
  one moves the reading (the barrel at the lens). A robot carrying a barrel sees the big case all the time.
- **The switch test** counted barrels and boxes per frame, not per placement, on clean photos, with one limit on one
  number. A richer rule was not tried. The danger of the patches under noise was not measured.
- **Speed:** 27 ms a read; a version with the switch also runs stages 1 to 10 once more.
- **Dave's frames** were looked at only. Brightness 1 is out of every number.
- **Two slips, neither touched a test frame.** A smoke script of mine named `4A8B_window_black_close_01`, which is a
  test frame; `judge.load_frame` refused it before the file was opened. And I looked at two pictures picked by file
  name before checking their split (`lampwarm6_wood_close_01`, `lampwarm6_bathtile_close_01`); both are train frames
  (checked afterwards against the train-only measurement file).
- The stored old-noise run of N10S1 (2026-12-09) has no flicker verdict in its `gate.md`; `compare.md` says so.
- Setup checks: `today` identical to `pipeline.detect_frame` and C1 and N10S1 equal to their stored boxes on seven
  frames with the new keys off; the specs built for step 2c equal the stored N10S1 and C1 boxes on 261 of 261 frames;
  `python -m pytest` 1087 passed.

## Paths

- Reader: `src/barrels/tablerow.py`; tests `tests/test_tablerow.py`.
- Switches, both off by default: `bodytable.ProposeConfig.x_table` ("ref", "also", "fallback"); `sized.table` in
  `experiments/2026-12-04_color/arms.py` through `experiments/2026-12-12_lg_table/tablegate.py`.
- Experiment: `experiments/2026-12-12_lg_table/` (`PREREG.md` with four amendments, `measure.py`, `danger.py`,
  `step2.py`, `dave.py`, `switch.py`, `run_clean.py`, `compare.py`, `changes.py`, `lg.py`; `run_checks.py` is the
  full-check runner that was stopped and never produced a result).
- Results: `results/2026-12-12_lg_table/` (`measure.md`, `table_by_place.md`, `danger.md`, `switch.md`, `dave.md`,
  `compare.md`, `changes.md`, and the `check.py --clean` folders `clean_vs_C1s`, `clean_vs_N10S1`).
- Versions: `experiments/versions/specs/C1s_tr.json`, `C1s_ta.json`, `N10S1b_tr.json`, `N10S1b_ta.json`,
  `N10S1_tg.json`, `C1s_tg.json`, `C1s_p.json`.
