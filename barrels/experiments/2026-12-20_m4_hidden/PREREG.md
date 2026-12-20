# PREREG: M4, hidden barrels in normal light (2026-12-20)

Branch `wip/exp-m4-hidden` (from `wip/versions` b5d1dbbc). Written before any run with a new rule switched on.

**What existed when this was written.** Two measuring runs, no detector change in either: the step-1 trace
(`find.py`, `results/2026-12-20_m4_hidden/find.json`) and the step-2 census (`census.py`, `census.json`, `census.md`).
The code of the one switch below was already ported from `wip/exp-occl-photo` and was not yet run on any frame.
Train frames only (`judge.load_frame` refuses the rest). No test frame was opened and
`results/2026-12-20_test_look/` was not read.

## 1. What step 1 found

Normal light = `window_light`, `campus_light`, `window_abpwhite`, `both_abpgray`, `window_glass`: 60 train frames,
127 labelled barrels, 30 of them flagged `occluded`. Each of these conditions has one light, so a barrel is a placement.

**My count differs from the brief's "7 of 52".** No-correction does not find **7 of the 127** barrels in normal
light. Six of the seven are among the **30** flagged `occluded` (24 found, 1 with a box that does not count, 5 with no
box). The seventh is cut by the frame's side, not hidden. I could not find a way of counting that gives 52 on the train
frames (flag `occluded` 30; every barrel of an `occl` or `occlx` scene 39; any label flag 39; a label that touches
another label 51).

| # | frame, barrel | what is seen and painted | what stops it | cause |
|---|---|---|---|---|
| 1 | `window_abpwhite_occlx_02` orange | the right quarter beside a black box; that part is painted whole (body and stripe) | stage 3, thin slice: `barrel/outline_unknown` (no reason for a hidden side; the outline test says neither end) | A |
| 2 | `window_abpwhite_occlx_03` orange | the left 44 % beside a black box; painted whole | stage 3: `barrel/side_unexplained` (no reason, no outline answer, stripe 0.28 W under the 0.4 W of `centred`) | A |
| 3 | `window_abpwhite_occlx_06` orange | upper body and stripe above a black thing; a box is drawn, bottom 6 px below the label (tolerance 4.5) | nothing refuses; the strict rule's bottom edge | B |
| 4 | `window_abpwhite_occlx_10` orange | the top behind an orange barrel; no stripe (3 px) | stage 6: `cap/height`, the cap left outside the front barrel's box is 7 rows, the check asks 0.4 of an upper body = 9.9 | C |
| 5 | `window_light_cluster_01` orange | a wedge between two blue barrels, 82 % covered, no stripe | stage 6: `cap/both_sides`; stage 5 `verify: front` drops a phantom box read from the blue barrel's own picture | D |
| 6 | `window_abpwhite_occlx_19` orange | behind a clear plastic box, in front of orange wood; body 53 %, stripe 6 % | no stripe is painted (`piece/stripeless`); the body is one blob with the wood (`cap/width`, 145 px wide); stage 11 has no candidate | E |
| 7 | `both_abpgray_edge_01` blue | cut by the frame's right side; a box is drawn, bottom 15 px high (tolerance 11) | the bottom is the one the stripe's flank row predicts (L-d2), pulled there by the edge blend; Current, without the blend, finds it | F |

With-correction: the same seven, the same states. Current: the same six hidden ones, finds number 7, and has a box
that does not count on two more hidden barrels (`both_abpgray_clutter_01` orange, `window_glass_occl_02` blue).

## 2. What the census says about each cause's rule (`census.md`, No-correction, 231 in-scope frames)

The stop rule used here: **a check is not relaxed when taking it away would let in more wrong boxes (on nothing, on a
barrel of the other color, a second box on a found barrel) than strict hits on barrels the version misses.**

| cause | check | refusals | strict hits on missed barrels if taken away | wrong boxes if taken away | decision |
|---|---|---:|---:|---:|---|
| A | no reason for a hidden side (`side_unexplained`, `outline_unknown`), with the right side given | 17 | 6 (2 in normal light) | 7 | not taken away. A rule that picks the side: the fix below |
| C | `cap/height`, the lower limit (0.4 of an upper body) | 291 | 0 (`occlx_10` would get a box 8 px high, still loose) | 7 | **stop, no fix** |
| D | `cap/both_sides` (a wedge), a centred box instead | 6 | 1 (a sixth of a placement) | 3 | **stop, no fix** |
| D | `verify: front` (20 own pixels) | 5 | 0 (the box it drops on `cluster_01` is 10 px high) | 4 | **stop, no fix**: the check is right |
| B | none: the strict rule against a hand-estimated bottom | | | | **no fix.** The label is the doubtful one: it is 48 px wide and 45 tall; the camera gives a barrel with that top row a bottom at row 166 (from its width: 167); the label says 160, the box 166. No label is touched |
| E | none: paint | | | | **no fix here** (a color and clutter problem) |
| F | the edge blend on a barrel the frame's side cuts | | | | **no fix here**: not a hidden barrel; L-d2 measured it (`x_low_seam`, more lost than gained) |

## 3. The one fix: the occluder's edge in the photo (cause A)

A box, a book or a charger in front of a barrel is "other" in the class mask, like bare table, so stage 3 has no
reason for the hidden side. The rule is the one of experiment 2026-11-27_occl_photo (`wip/exp-occl-photo`, arm `cut`),
**carried over with every number unchanged**: a thing in front has a straight, near-upright edge in the photo that runs
on past the barrel, above its top or below its bottom. In a band of rows above the barrel (0.1 H to 0.5 H) and one
below, the strongest left-right step near each seen end is found row by row and a straight line fitted. An end is cut
when 0.6 of a band's rows lie on the line, it leans at most 0.5 px a row, barrel color lies beyond it in at most 0.1 of
the barrel's rows, and it meets the seen part within max(3 px, 0.15 W). Exactly one end cut: the box is one barrel wide
from the other end. It is asked only for a partly seen stripe that no reason and no outline places, before the centred
guess; like the outline it never takes the place of a found box.

- Code: `src/barrels/sidecut.py`; `DetConfig.x_side_photo` (0 = off, today) and `x_side_slack` (0). The photo reaches
  stage 3 through `sidecut.photo(frame.rgb)`, opened by `arms.make` only for a spec whose `det` has `x_side_photo`.
- **No number is fitted now.** But the rule and its numbers were shaped on 2026-11-27 on these same train frames
  (`occlx_02`, `occlx_03`, the ottoman's `occl_02`), so every gain on those frames is in-sample. That entry's own
  caution stands: it rested on 3 real barrels.
- Second form, reported, not the one that counts: `x_side_slack` 0.1 (the arm `slack`: barrel color counts as beyond
  the line only when more than 2 px + 0.1 px per row beyond it). On 2026-11-27 the leave-one-place-out fit did not pick
  it with the ABP white table held out, and its only extra barrel is `occlx_03` at that table. So its gain is in-sample
  by construction and it is listed as such.

## 4. The versions (spec files, `make_specs.py`)

| name | spec |
|---|---|
| `No-correction+occluder-edge` | C2's spec + `det.x_side_photo` 1.0 |
| `With-correction+occluder-edge` | N2's spec + `det.x_side_photo` 1.0 |
| `Current+occluder-edge` | `det.x_side_photo` 1.0 (stage 3 is in Current) |
| `…+occluder-edge-slack` (three) | the same + `det.x_side_slack` 0.1; reported as in-sample |

## 5. Runs, in this order

0. **Nothing existing moves.** `python -m pytest` passes. The boxes of Current, No-correction and With-correction on
   the 261 clean train photos equal those stored in `find.json` before the code change; Current finds 168.08 of 219.
   If not: stop and repair before anything else.
1. **Clean photos** (`check.py … --clean`), each version against its own base, and the Current one against `today`.
2. `find.py` on the new versions, for the counts by kind of barrel and the frames that changed.

No full check (noise copies, gate, flicker): the coordinator runs those on finalists.

## 6. The pass rule (the coordinator's entry rule, fixed in the finalists' PREREG)

Against its own base on the clean photos, brightness 1 out of the count: found up by at least 0.5 placements; barrels
gained at least three times barrels lost; no box on a clean empty frame; boxes off a barrel up by at most 0.5; boxes on
cluttered empty frames not up.

**Stop conditions for the fix, per base:** a box on a clean empty frame; or more new boxes off a barrel (per frame:
on nothing, wrong color, second box) than barrels gained per frame; or step 0 fails. A stopped fix is reported with
its list of frames. Nothing is changed after a result is seen; a second round, if any, would be a new entry.

## 7. What is reported

Per version: found (the judge's of 219, which averages brightness 1 in; and over the 231 in-scope frames); barrels
found in normal light of 127 and hidden ones (flag `occluded`) of 30; hidden barrels in harsh light (60 per frame, 19
placements); gained / lost against its base with the frames; boxes off a barrel; clean-empty and cluttered-empty boxes.

## 8. Details decided here

- "Hidden" = the label flag `occluded`. Other counts are given beside it.
- A full copy of the base's spec goes into each new spec file (`versions.py` has aliases, not "base plus keys").
- The photo handed to the rule is the frame as shot, also in With-correction (whose color step reads a corrected copy).
- The arm `cut+bulge` of 2026-11-27 (no clear difference then) is not carried over.
- `steptrace.py` and the gallery's step view do not know the new key; nothing here needs them.
