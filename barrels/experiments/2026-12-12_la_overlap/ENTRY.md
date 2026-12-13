# ENTRY: L-a, the add-only "already there" rule looks at color and depth (2026-12-12 to 12-13)

Branch `wip/exp-la-overlap` (from `wip/versions` 8344a00). Plan: `PREREG.md`, committed (1a7c588) after the measuring
steps and before any judged run; amendments 1 and 2 (the staging) committed before any stage 1 number was read. Train
frames only; no test frame, no new data, nothing learned, no fitted number; Dave's frames for looking only. Default
path untouched: `today` still finds 168.08 of 219 and is `pipeline.detect_frame` (check.py's own check); with the rule
off C1s and N10S1 give their stored boxes on 261 of 261 frames; `python -m pytest` passes. Not merged anywhere.

## Short answer

**The cause is confirmed, both cases.** In `4A8B_lampcool3_wood_occl_04` stage 11 paints the front blue barrel,
stages 1 to 10 box it as a strict hit, and `contrast.add_boxes` drops it (line 636 at the base commit:
`if not any(ct.is_on(b, o) for o in boxes)`), because 61 % of the back orange barrel's box lies inside it. On Dave's
`robot_snap2` the blue candidate's stripe point lies inside a wrong orange close-up box, so `contrast_mask` marks it
`found_already` (line 607) and paints nothing.

**The rule works on the clean photos. It fixes 5 frames on C1s, 3 on today, 1 on N10S1, and breaks none.** On every
version the only frames whose boxes differ at all from the base are the fixed ones.

**Only the clean photos were judged.** The noise seeds, the count gate, the flicker clause and everything under the
calibrated noise were **not run**, for any version. Reason: the coordinator's compute triage (a full check costs
hours of a shared slot; the coordinator runs it once on two combined finalists). Nothing here says the rule is safe
under noise.

| version | noise | found, of 219 | against its base | gained / lost | boxes off a barrel | clean-empty / cluttered-empty boxes | seeds PASS | count gate | flicker clause |
|---|---|---|---|---|---|---|---|---|---|
| today | clean | 168.08 | | | 3.02 | 0 / 0.0 | | | |
| **today_ov** | clean | 168.41 | +0.33 | 3 / 0 | 3.02 (same) | 0 / 0.0 | not run | not run | not run |
| C1s | clean | 184.81 | | | 3.72 | 0 / 0.0 | (stored: 6 old, 4 cal) | (stored: PASS) | (stored: PASS old, FAIL cal) |
| **C1s_ov** | clean | 186.25 | +1.44 | 5 / 0 | 3.72 (same) | 0 / 0.0 | not run | not run | not run |
| N10S1 | clean | 189.17 | | | 2.72 | 0 / 0.45 | (stored: 6 old, 6 cal) | (stored: PASS) | (stored: FAIL old, FAIL cal) |
| **N10S1_ov** | clean | 190.17 | +1.00 | 1 / 0 | 2.72 (same) | 0 / 0.45 (same) | not run | not run | not run |

The judge's verdict of each version against its base is NO CLEAR DIFFERENCE, as the plan said it would be: the gains
are far under the margin of +5.70. Against today: `C1s_ov` PASS (+18.17), `N10S1_ov` PASS (+22.09), `today_ov` NO
CLEAR DIFFERENCE.

**The gain rests on few frames.** Four are one scene family at the wood desk under the cool lamp
(`lampcool3_wood_occl_04`, `lampcool6_wood_occl_02`, `lampcool6_wood_occl_04`, `lampcool6_wood_cluster_01`), each 1 of
9 lights of its placement. The fifth is `window_black_occl_04` at the black table, one full placement. N10S1's whole
gain is that one frame. The rule's form was chosen on the census of these same frames.

**The coordinator's entry rule** (`origin/wip/exp-c2`: against its own base, found +0.5 or more, gained at least three
times lost, no clean-empty box, boxes off a barrel up by at most 0.5, cluttered-empty boxes not up): `C1s_ov` yes;
`N10S1_ov` yes, on one frame; `today_ov` no (+0.33).

## 1. The cause (`confirm.py`, measuring only)

| frame | what happens | where |
|---|---|---|
| `4A8B_lampcool3_wood_occl_04` (train) | stages 1 to 10 box the back orange barrel, (186, 126, 239, 185). Stage 11 paints the front blue barrel (4465 pixels); stages 1 to 10 box it on the painted mask, (186, 149, 268, 246). That box is on the orange box (share 0.61) and is not added. No log line said so | `contrast.add_boxes`, the add test |
| `4A8B_lampcool6_wood_occl_04` (train) | stages 1 to 10 draw one orange box over both barrels, (186, 141, 266, 214). The blue candidate's stripe point (226, 202) lies inside it: `found_already`, never painted | `contrast.contrast_mask` |
| Dave's `robot_snap2` (looking only) | stages 1 to 10 draw an orange close-up box, (30, 269, 205, 480), on the blue barrel's orange stripe. The blue candidate's stripe point (98, 328) lies inside it: `found_already` | `contrast.contrast_mask` |

The rule does not fix `robot_snap2`, by design: the wrong box claims to stand nearer than the candidate. That frame
needs the close-up box to give way (N10S1's yield rule; item L-c).

## 2. The census (`census.py`, `results/2026-12-12_la_overlap/census.md`, `ceiling.md`)

231 clean train photos (brightness 1 out), four versions. Every new box a later step did not add because it lies on
an earlier box, and every stage 11 candidate left alone because its stripe point lies inside one. Each set against the
labels and the version's final boxes. The first table counts barrels (a barrel dropped at two call sites counts
once); the second counts records, because it is only there to show the proportion.

| earlier box of the OTHER color | today | R1 | C1s | N10S1 |
|---|---|---|---|---|
| new box dropped: on a missed barrel / anything else | 1 / 0 | 4 / 0 | 4 / 0 | 1 / 1 |
| stage 11 candidate left alone, candidate nearer: missed barrel / anything else | 3 / 0 | 3 / 0 | 3 / 0 | 0 / 0 |
| stage 11 candidate left alone, earlier box nearer: missed barrel / anything else | 0 / 4 | 0 / 4 | 0 / 4 | 0 / 7 |

| earlier box of the SAME color | today | R1 | C1s | N10S1 |
|---|---|---|---|---|
| new box dropped: on a missed barrel / a duplicate or on nothing | 2 / 18 | 3 / 318 | 0 / 319 | 2 / 377 |
| stage 11 candidate left alone: missed barrel / already found | 3 / 199 | 1 / 202 | 0 / 200 | 0 / 311 |

- By call site (C1s): stage 12 drops 4 of these barrels, stage 11's add test 1, the body proposer 1, stage 11's
  `found_already` 3; several barrels are dropped at more than one site. The frame-edge rule drops only same-color
  duplicates (17).
- By depth, dropped boxes: in 4 of the 5 barrels the new box is the nearer one; in `window_black_occl_04` the new box
  is the back barrel.
- Same color is the opposite picture: hundreds of true duplicates against a handful of losses (touching pairs). Color
  cannot separate them. The rule leaves the same-color test as it is.
- Ceiling of the rule: today 4 barrels (0.44 placements), R1 and C1s 5 (1.44), N10S1 1 (1.00). Boxes it would let in
  that are not on a missed barrel: 0 in every version. The stop test (fewer real losses than new second boxes) was
  not met.
- The L-d census, made independently, finds the same four dropped boxes on C1s. It counts them as 1.50 placements
  because it leaves brightness 1 out of the lights (1 of 6); the judge's 219 placements count 1 of 9.

## 3. The rule (`src/barrels/overlap.py`; off by default)

No fitted number: `counting.ON_SHARE` (through `counting.is_on`, unchanged) and the barrel's width, 25.5 mm.

1. **The add test** (`overlap.already_there`). A new box is "already there" when it is on an earlier box, as today,
   except when the two have different colors, are staggered (the box with the higher bottom edge also has the higher
   top edge) and their barrels stand at least one barrel width apart on the table (each placed by its box's
   bottom-middle point).
2. **Stage 11's `found_already` test** (`overlap.found_already`). A candidate whose stripe point lies inside an earlier
   box is left alone, as today, except when that box has the other color and the candidate's predicted box stands in
   front of it (top edge and bottom edge both lower). It is then painted like any candidate, and its box still has to
   pass test 1.

A same-color box always blocks. No earlier box is moved or removed. `counting.is_on`, the judge, the gate and the
flicker code are untouched.

## 4. Stage 1, the clean photos (`run.sh stage1`, `results/2026-12-12_la_overlap/compare.md`)

| version | frames fixed (missed to found, all strict hits) | frames broken | the census's barrels found |
|---|---|---|---|
| `today_ov` | `lampcool3_wood_occl_04` blue, `lampcool6_wood_cluster_01` blue, `lampcool6_wood_occl_04` blue | none | 3 of 4 |
| `C1s_ov` | the same three, `lampcool6_wood_occl_02` blue, `window_black_occl_04` orange | none | 5 of 5 |
| `N10S1_ov` | `window_black_occl_04` orange | none | 1 of 1 |

- By place, against the base: `today_ov` wood desk 8.78 to 9.11; `C1s_ov` wood desk 10.56 to 11.0, black table 17 to
  18; `N10S1_ov` black table 21 to 22.
- Boxes off a barrel, boxes on clean empty frames and cluttered-empty boxes: unchanged on every version. Frames whose
  boxes differ at all from the base: 3, 5 and 1, the fixed frames only.
- The one barrel `today_ov` does not find (`lampcool6_wood_occl_02`): the candidate is now painted and boxed, but the
  earlier orange box there is itself too tall, and the two stand 25.3 mm apart, 0.2 mm under one barrel width. By the
  plan this is reported, not repaired.
- N10S1 already finds the front blue barrel of the three wood desk frames (its wider colors and its yield rule), so
  the rule adds nothing there.
- Clauses of the plan judged here: clause 1 (nothing lost, more barrels gained than new boxes off a barrel, no box on
  a clean empty frame) yes for all three; clause 2 (the train example) yes; clause 4, the clean half, yes.

## 5. What was not run, and why

Dropped by the coordinator's compute triage (amendments 1 and 2 of `PREREG.md`), not by any result:

- the six noise seeds, against today and against the base (clauses 3 and 4);
- the count gate (clause 5);
- the flicker clause, against today's stored run and against the base's (clause 6);
- everything under the calibrated noise.

So "meets all six clauses" can be said for no version. The first full run (`run.sh old`) waited 3.4 hours for a slot,
ran 2 minutes and was stopped; it wrote no result. R1 was not judged (the census gives it C1s's five barrels).

## 6. How to switch it on, and how it composes

- **The switch:** `DetConfig.x_overlap` (a number, the last field; 0 = off, above 0 = on). In a version spec:
  `"det": {"x_overlap": 1.0}`. In code: `pipeline.detect_frame(frame, det_cfg=DetConfig(x_overlap=1.0))`. No other
  key. `today_ov`, `C1s_ov` and `N10S1_ov` are their base's spec plus this key and run by name.
- **Where it acts** (each a one-line call to `overlap.blocked` or `overlap.found_already`): stage 11's add test
  (`contrast.add_boxes`; `stack.run`), stage 11's `found_already` test (`contrast.contrast_mask`, two new keyword
  arguments `found`, `overlap`, passed by `add_boxes`, `stack.run` and `stage12.base`), the frame-edge rule's add test
  (`stack.run`), stage 12's add test (`Stage12.run`, from its own `det_cfg`), the body proposer's add test
  (`bodytable.propose`), the half pass and the gray pass.
- **The body proposer, the cutout, the still camera:** all three are in `C1s_ov` and work together with the rule. The
  cutout builds its config with `dataclasses.replace`, so the field survives. The still camera never reads it.
- **Stage 12 filters:** a class given through `s12_make` (such as `Persist12`) gets the same `det_cfg`, so the rule is
  on inside `Stage12.run`. A filter that rewrites the add-test line in `stage12.py` (line 422) will conflict with the
  one-line switch there: keep `ov.blocked(nb, b.boxes, self.det_cfg, self.cam, "stage12")`.
- **Yield (N10S1):** a box that gives way is not among the earlier boxes stage 11 is shown, so the rule never meets
  it. `stack.py` line 104 (a box that gave way comes back when no new box took its place) keeps `counting.is_on` on
  purpose.
- **Not switched:** the "stripe point inside a found box" tests of the frame-edge rule, the half pass and the body
  proposer (not measured); R5's merge test in `experiments/2026-12-09_r5_addonly/addonly.py` (a spec with `"addonly"`
  gets the rule inside each pass, not at the merge); `persist.py`'s own test (same color by design).
- **Merge points:** `contrast.py` (the signature of `contrast_mask`, its `found_already` line, two lines in
  `add_boxes`, one in `half_pass`), `stage12.py` (one import, lines 121 and 422), `bodytable.py` (line 286),
  `stack.py` (lines 95 to 96, 102, 132, 143; line 104 left as it was), `detector.py` (the new last field), `tests/test_report.py` (the field
  count, now 29: another new field has to raise it again).

## 7. Cautions

- **In-sample and small.** Five barrels, chosen form and judged result on the same train frames. No test frame, no
  second place for the wood desk case.
- **No noise check.** A noisy frame can move a bottom edge by a few pixels. At 40 cm one barrel width is about 3
  pixels of bottom edge, so far away the "apart" test is weak in both directions. Not measured.
- **Two fixes sit at the limit.** On `today_ov`, `lampcool6_wood_occl_04` passes at 26.4 mm and `_occl_02` fails at
  25.3 mm (limit 25.5). On `C1s_ov` the same frames pass at 30 to 32 mm (its edge blend draws the orange box lower).
  Under noise these may blink.
- **It can keep two boxes where one is wrong.** In `lampcool6_wood_cluster_01` the earlier orange box is a wrong-color
  box on the blue barrel. The blue box is now added and the wrong orange box stays (it was counted before too). The
  rule never removes anything.
- **The reverse risk:** a wrong-color box at another depth than a correct earlier box now gets in. The census found
  none on the clean photos; under noise it is open.
- **Stage 11 boxes of the base can move a few pixels** in a frame where one more candidate is painted
  (`lampcool6_wood_cluster_01`: two orange boxes moved by 4 pixels, both still found).
- **Same-color pairs are untouched:** today still loses 5 barrels to a same-color earlier box (touching pairs); C1s
  none (its touching boundary handles them).

## 8. Files

- `src/barrels/overlap.py` (the rule), `tests/test_overlap.py` (7 tests).
- `experiments/2026-12-12_la_overlap/`: `PREREG.md`, `confirm.py` (step 1), `census.py`, `ceiling.py` (step 2),
  `look.py` (a build check on a few frames), `run.sh` (the judged runs by stage), `compare.py`.
- `experiments/versions/specs/today_ov.json`, `C1s_ov.json`, `N10S1_ov.json`.
- `results/2026-12-12_la_overlap/`: `census.md`, `census.json`, `ceiling.md`, `compare.md`, `stage1/`,
  `stage1_vs_C1s/`, `stage1_vs_N10S1/`.
