# ENTRY: M4, hidden barrels in normal light (2026-12-20)

Branch `wip/exp-m4-hidden` (from `wip/versions` b5d1dbbc). Plan: `PREREG.md`, committed and pushed (589206a5) before
any run with the new rule on. Train frames only; no test frame opened; `results/2026-12-20_test_look/` not read. No
label touched, no new data, nothing fitted. Defaults unchanged (`results/2026-12-20_m4_hidden/same_boxes.md`).
Not merged anywhere.

Tables: `results/2026-12-20_m4_hidden/compare.md` (the judged versions), `census.md` (the rules), `find.json` (every
barrel's state and trace per version).

## Short answer

**No-correction does not find seven barrels in normal light. They have six causes. One cause has a fix that is safe
on the clean train photos, and it is small: +1 placement, or +2 with one more number.**

- The count is 7 of 127 barrels, and 6 of the 30 flagged hidden. The brief's "7 of 52" is not reproduced (section 1).
- **A, hidden at one side by a thing that is not a barrel (2 barrels):** stage 3 has no reason for the hidden side.
  Fix: the occluder's straight edge in the photo, the rule of 2026-11-27, numbers unchanged. It finds one of the two;
  with the slack of 0.1 both. Nothing lost, no new box off a barrel, no box on an empty frame, on all three bases.
- **B, a box is there, bottom 6 px off (1):** the hand-estimated label is the doubtful one. No fix.
- **C, behind a barrel of its own color (1):** `cap/height`. Taking the limit away finds nothing and adds 7 wrong boxes. Stopped.
- **D, a wedge between two barrels (1):** `cap/both_sides`, and `verify: front` drops a phantom. Both checks are right
  more often than wrong (1 hit against 3 wrong; 0 against 4). Stopped.
- **E, behind clear plastic, in front of orange wood (1):** no stripe is painted. A color problem.
- **F, cut by the frame's side, not hidden (1):** the bottom of a frame-cut barrel, L-d2's case.

The gain rests on one barrel (two with the slack), both at one table behind one black box, on frames the rule was
shaped on in November. It is safe as far as the clean photos show. It is not evidence that the rule works elsewhere.

## 1. The seven, and how I counted

Normal light = `window_light`, `campus_light`, `window_abpwhite`, `both_abpgray`, `window_glass`: 60 train frames, 127
labelled barrels, 30 flagged `occluded`. One light per place, so a barrel is a placement.

**The count is 7 of 127, and 6 of 30 hidden, not 7 of 52.** No-correction does not find seven barrels in normal
light. Six are among the 30 flagged `occluded`. The seventh is cut by the frame's side. I found no way of counting
that gives 52 on the train frames: flag `occluded` 30; every barrel of an `occl` or `occlx` scene 39; any label flag
39; a label that touches another label 51. Close-ups (flag `truncated`): 10, of which No-correction finds 9.

| # | frame, barrel | what is seen, what is painted | the stage and check that stops it | cause |
|---|---|---|---|---|
| 1 | `window_abpwhite_occlx_02`, orange | the right quarter, beside a black box. That part is painted whole, body and stripe (19 % and 21 % of the label box, which is all that shows) | stage 3, a thin slice: `barrel/outline_unknown`. No reason for a hidden side; the outline test asks a cost of 0.05 or less on exactly one end and reads 0.08 and 0.19 | A |
| 2 | `window_abpwhite_occlx_03`, orange | the left 44 %, beside a black box; painted whole (23 % and 23 %) | stage 3: `barrel/side_unexplained`. No reason, the outline says neither end (0.11, 0.10), and the stripe is 0.28 W wide, under the 0.4 W the centred guess asks | A |
| 3 | `window_abpwhite_occlx_06`, orange | upper body and stripe above a black thing (body 79 %, stripe 71 % after stage 11) | nothing refuses. A box is drawn (stage 11's paint, then stage 3); its bottom is 6 px below the label's, the strict rule allows 4.5 | B |
| 4 | `window_abpwhite_occlx_10`, orange | its top, behind an orange barrel; 3 px of stripe | stage 6: `cap/height`. The front barrel's box takes the lower rows of the cap; what is left outside is 7 rows, the check asks 0.4 of an upper body = 9.9 | C |
| 5 | `window_light_cluster_01`, orange | a wedge between two blue barrels, 82 % covered by their labels; body 43 %, stripe 6 % | stage 6: `cap/both_sides` (a wedge between two nearer barrels has no width and no place). Stage 5 `verify: front` also drops a box here: 3 own pixels of 20, 98.9 % explained by the blue barrel in front. That box was read from the blue barrel's own upper body and would be 10 px high | D |
| 6 | `window_abpwhite_occlx_19`, orange | behind a clear plastic box, in front of orange wood; body 53 %, stripe 6 % | no stripe is painted, so stage 4 says `piece/stripeless`; the body is one 145 px blob with the wood (`cap/width`); stage 11 has no candidate | E |
| 7 | `both_abpgray_edge_01`, blue | cut by the frame's right side; body 45 %, stripe 26 % | nothing refuses. Stage 3 (`hidden_side`, the frame) draws a box whose bottom is 15 px high, the strict rule allows 11 | F |

**The other versions on the same seven.** With-correction: the same seven, the same states, the same checks.
Current: the same six hidden ones (on number 4 its front barrel's box starts at the back barrel's top row, so no cap
is left to offer at all). It finds number 7: it draws the seen bottom, row 251 against the label's 260. The edge blend
of the two candidates pulls the bottom toward the row the stripe's flank predicts (245 and 247), which is too high on
a barrel the frame's side cuts (L-d2).
Current also has a box that does not count on two more hidden barrels that both candidates find
(`both_abpgray_clutter_01` orange, `window_glass_occl_02` blue).

So this is not the picture the L-d census gave from its quarter threshold ("painted under a quarter, never proposed").
Numbers 1 and 2 are painted completely in the part that shows. The label box is the whole barrel, so a quarter of it
is all there is to paint.

## 2. The census of each cause's rule (`census.md`; No-correction, 231 in-scope frames, a refusal counted once per frame)

"If taken away" = the box the check would let in, judged against the labels and the version's own answer.

| cause | check, its number | refusals | strict hits on missed barrels | on a missed barrel, still loose | wrong (on nothing, other color, second box) | no box at all |
|---|---|---:|---:|---:|---:|---:|
| A | no reason for a hidden side (`side_unexplained` 7, `outline_unknown` 10), the right side given | 17 | 6 | 0 | 7 | 0 (4 more are a found barrel's own box) |
| C | `cap/height`, lower limit 0.4 of an upper body | 291 | 0 | 2 | 7 | 282 |
| D | `cap/both_sides`, a centred box instead | 6 | 1 | 2 | 3 | 0 |
| D | `verify: front`, 20 own pixels | 5 | 0 | 1 | 4 | 0 |
| | `verify: readings` (stage 10) | 6 | 0 | 2 | 4 | 0 |

- **A:** six barrels if the right side were always known: `occlx_02`, `occlx_03` (normal light), `overheaddim_palewood_occl_02`,
  `window_black_occl_02`, `window_black_occl_03`, `lampmid3_ottoman_clutter_01` (harsh). Seven refusals are right: five
  stripes on the tin's label at the glass table (`glass_occl_02` under three lamp settings), one on a cluttered empty
  frame (`lampwarm6_glass_neg_02`), one on a blue barrel.
  The outline's cost does not tell the sides apart: on `occlx_02` the barrel's own end costs 0.19 and the cut end 0.08.
  So the check cannot be loosened; something has to say which end is cut. The mask cannot (2026-11-20, 2026-11-26).
  The photo can, sometimes (2026-11-27).
- **C:** taking the lower limit away finds nothing. `occlx_10` would get a box whose bottom is 8 px high. It adds five
  second boxes on found barrels.
- **D:** a centred box on a wedge is right once (`lampwarm6_wood_close_01`, a sixth of a placement) and on nothing three
  times. On `cluster_01` it would be 10 px low. `verify: front` is right in all five cases.
- **B, where the label is the doubtful one.** `occlx_06`: the label is 48 px wide and 45 tall. A barrel is taller than
  wide in this camera (51 by 55 at 20 cm). From the label's own top row the camera puts the bottom at row 166, from its
  width at 167. The label says 160, the box 166. The hand-estimated bottom is about 6 px high. `cluster_01` (label 39
  wide, 46 tall; the top row says 49 wide) is also doubtful. No label was touched.
- **F:** boxes that are there and do not count, all lights (No-correction): 10 barrels per frame. Four are cut by the
  frame's side (bottom 12 to 20 px high: L-d2). Four are one wood-desk arrangement (`occl_04`, an orange barrel behind
  a blue one, bottom 6 to 48 px low against a hand-estimated bottom). Then `occlx_06` and one ottoman barrel.

## 3. The one fix, and what it did

**The occluder's edge in the photo** (cause A). Stage 3 has no reason for a hidden side when the thing in front is not
a barrel: a box or a book is "other" in the mask. The rule looks in the photo for a straight, near-upright edge that
runs on past the barrel, above its top or below its bottom, at exactly one end of what is seen. Then the box is one
barrel wide from the other end. It is the rule of 2026-11-27 (`wip/exp-occl-photo`, arm `cut`), carried over with every
number unchanged. `src/barrels/sidecut.py`; the photo reaches stage 3 through `sidecut.photo(frame.rgb)`, which
`arms.make` opens only for a spec that has the key.

**Spec keys.** `"det": {"x_side_photo": 1.0}` switches the rule on. `"det": {"x_side_photo": 1.0, "x_side_slack": 0.1}`
is the second form (the arm `slack` of 2026-11-27). Both `DetConfig` fields are 0 by default; `DetConfig` now has 32
fields (`tests/test_report.py`).

Clean train photos, each version against its own base (`compare.md`; `check.py --clean`):

| version | found, the judge's (of 219) | found in scope (231 frames) | hidden, normal light (of 30) | all, normal light (of 127) | hidden, harsh light, per frame (of 60) | against its base: found in scope, gained / lost | boxes off a barrel, the judge's | clean-empty | cluttered-empty, the judge's |
|---|---:|---:|---:|---:|---:|---|---|---:|---|
| `Current` | 168.08 | 172.47 | 22 | 119 | 25 | | 3.02 | 0 | 0 |
| `Current+occluder-edge` | 169.33 | 173.72 | 23 | 120 | 26 | +1.25, 2 / 0 | 3.02 | 0 | 0 |
| `Current+occluder-edge-slack` | 170.33 | 174.72 | 24 | 121 | 26 | +2.25, 3 / 0 | 3.02 | 0 | 0 |
| `No-correction` | 187.00 | 192.50 | 24 | 120 | 33 | | 3.47 | 0 | 0 |
| `No-correction+occluder-edge` | 188.00 | 193.50 | 25 | 121 | 33 | +1.00, 1 / 0 | 3.47 | 0 | 0 |
| `No-correction+occluder-edge-slack` | 189.00 | 194.50 | 26 | 122 | 33 | +2.00, 2 / 0 | 3.47 | 0 | 0 |
| `With-correction` | 192.61 | 198.50 | 24 | 120 | 41 | | 2.72 | 0 | 0.45 |
| `With-correction+occluder-edge` | 193.86 | 199.75 | 25 | 121 | 42 | +1.25, 2 / 0 | 2.72 | 0 | 0.45 |
| `With-correction+occluder-edge-slack` | 194.86 | 200.75 | 26 | 122 | 42 | +2.25, 3 / 0 | 2.72 | 0 | 0.45 |

The judge's verdict is NO CLEAR DIFFERENCE for all six (its margin for "found" is 5.7). No brightness-1 frame changes,
so the change is the same of 219 and in scope. Boxes off a barrel per frame, raw, in scope: 13, 15 and 13 for the
three bases, the same with the rule on.

- **What it gains.** `occlx_02` in every version. `occlx_03` only with the slack (its cut end reads "crossed in 27 % of
  the rows" against the 10 % allowed; with the slack 0 %).
- **What it moves.** `lampcool6_ottoman_occl_02`: the base's box there was a centred guess, made in the body
  proposer's pass. The rule now places it in the first pass from the barrel's own end (`thin_photo_cut`), and its
  overlap with the label goes from 0.66 to 0.91 (found before and after; Current did not have it, so there it is a gain of a
  quarter placement). With the slack, one more found box moves by 1 px (`overheaddim_palewood_core_01`). **On
  With-correction one found box gets worse:** `lampmid3_wood_core_01` blue moves 3 px and its overlap with the label
  falls from 0.85 to 0.69 (still found). So the rule can replace a centred guess, not only add a box, and it is not
  always the better guess.
- **The one harsh-light gain is thin.** With-correction gains `lampwarm6_ottoman_clutter_01` blue (a quarter
  placement). Its box overlaps the label by 0.58; the limit is 0.5.
- **What it leaves alone** (`rule_look.md`, No-correction): on the 15 frames where the base had a stripe with no
  reason for a hidden side, it was asked about 19 stripes and placed 2 boxes (3 with the slack). (The listing covers
  those frames only. The rule is also asked before a centred guess; those cases show up as moved boxes in `compare.md`.) The five stripes on the tin's label and the one on the cluttered empty glass frame got
  none. A line is there on most of them (0.67 to 0.86 of the rows). What refuses them is the crossing test: barrel
  color lies beyond the line in 21 to 79 % of the barrel's rows, against 10 % allowed. The nearest trap that passes
  everything else reads 39 % (31 % with the slack). The real cut end of `occlx_03` reads 27 % without the slack and 0 %
  with it. So the slack separates the two (0 against 31), and a looser crossing limit would not (27 against 39).
- **What it cannot reach.** The four harsh-light barrels of the census's ceiling: `overheaddim_palewood_occl_02` (the
  line it finds is the charger's rim, 17 px from the barrel), `window_black_occl_02` and `occl_03` (dark on dark, no
  line), `lampmid3_ottoman_clutter_01` (no line). Hidden barrels in harsh light, per frame of 60: No-correction 33 and
  33, With-correction 41 and 42, Current 25 and 26.

## 4. Reading

- **One cause of six has a fix, and it is small.** Side occlusion by a thing that is not a barrel: +1 placement, or +2
  with the slack. It passes the entry rule for a piece on each base: +1.00 on No-correction, +1.25 on With-correction and on
  Current; with the slack +2.00, +2.25, +2.25; nothing lost, boxes off a barrel and boxes on empty frames unchanged.
- **The gain rests on one barrel, two with the slack, both at the ABP white table, both hidden by the same black box.**
  The rule and its numbers were shaped on these very frames on 2026-11-27. Nothing here is held out. The slack's only
  extra barrel is `occlx_03`; on 2026-11-27 the leave-one-place-out fit did not pick the slack with that table held out.
  The judge calls every one of these runs NO CLEAR DIFFERENCE (the gain is under its margin of 5.7).
- **The other five are not for the detector to fix now.** Two are checks that are right far more often than wrong
  (C, D). One is a label (B). One is paint through clear plastic in front of orange wood (E). One is the bottom of a
  frame-cut barrel (F), measured in L-d2.
- **What would move this.** More real side cuts at more tables, by boxes, books and chargers (the shoot list already
  asks for "a barrel half behind a box or a book" at every place). Then the rule can be judged held out.

## 5. Cautions

- Clean photos only. No noise copy, no gate, no flicker run: the coordinator runs those on finalists. The rule reads
  edges in the photo, so its answer may come and go with noise; that is not measured here.
- The count "7 of 52" of the brief is not reproduced; see section 1.
- "Painted" shares are of the label box, which is the whole barrel. For a half-hidden barrel they understate the paint.
- `x_side_photo` does nothing unless the caller hands the photo over (`sidecut.photo`). `pipeline.detect_frame` does
  not do that by itself; `arms.make` does. A version built another way would run with the rule silently off.
- The new spec files are full copies of their base's spec plus the key (`make_specs.py`). If C2.json or N2.json
  changes, run it again.
- `steptrace.py` and the gallery's step view do not know the new key.

## 6. Files

| what | where |
|---|---|
| plan | `experiments/2026-12-20_m4_hidden/PREREG.md` |
| step 1, the trace | `find.py`, `groups.py`, `look.py`; `results/2026-12-20_m4_hidden/find.json`, `look/` |
| step 2, the census | `census.py`; `census.json`, `census.md` |
| the rule | `src/barrels/sidecut.py`; `detector.py` (`_cut_in_photo`, two fields); `experiments/2026-12-04_color/arms.py` (`_with_photo`); `tests/test_sidecut.py` |
| the versions | `make_specs.py`; `experiments/versions/specs/<base>+occluder-edge[-slack].json` (six files) |
| the judged runs | `results/2026-12-20_m4_hidden/clean_vs_<base>/<name>/` (`summary_vs_<base>.md`, `judge_vs_<base>/`, `boxes.json`) |
| the tables | `compare.py` -> `compare.md`; `rule_look.py` -> `rule_look.md`; `same_boxes.md` |
