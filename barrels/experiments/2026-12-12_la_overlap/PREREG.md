# L-a: the add-only "already there" rule looks at color and depth (plan, 2026-12-12)

Written after steps 1 and 2 (confirming and measuring; no box changed) and before any judged run of the rule. Branch
`wip/exp-la-overlap` from `wip/versions` (8344a00). Train frames only; no test frame, no new data, no learned part;
brightness 1 out of every number; Dave's two frames for looking only, never to choose anything.

## Steps 1 and 2, what was measured (no judged claim)

**The cause, confirmed from the reason log (`confirm.py`).**

- `4A8B_lampcool3_wood_occl_04` (train). Stages 1 to 10 box the back orange barrel, (186, 126, 239, 185). Stage 11
  paints the front blue barrel (4465 pixels) and stages 1 to 10 box it on the painted mask, (186, 149, 268, 246), a
  strict hit. `contrast.add_boxes` then drops it at `if not any(ct.is_on(b, o) for o in boxes)`: 61 % of the orange
  box lies inside the blue one, so the blue box counts as "already there". Nothing writes this drop to a log.
- Dave's `robot_snap2` (looking only). Stages 1 to 10 draw a wrong orange close-up box, (30, 269, 205, 480), on the
  blue barrel's orange stripe. Stage 11's blue candidate has its stripe point (98, 328) inside that box, so
  `contrast_mask` marks it `found_already` and never paints it. The rule below does not fix this frame: the wrong box
  claims to stand nearer than the candidate. It needs the close-up to give way (N10S1's yield rule, item L-c).
- A train frame of the second family exists: `4A8B_lampcool6_wood_occl_04`. Stages 1 to 10 draw one orange box over
  both barrels, the blue candidate's stripe point lies inside it, `found_already`.

**The census (`census.py`, `results/2026-12-12_la_overlap/census.md`, `ceiling.md`).** 231 clean train photos, four
versions. The call sites now go through `overlap.blocked`, which with the rule off is `counting.is_on`: every
version gives its stored boxes on 231 of 231 frames.

| earlier box of the OTHER color | today | R1 | C1s | N10S1 |
|---|---|---|---|---|
| new box dropped: on a missed barrel (a loss) / anything else | 1 / 0 | 4 / 0 | 4 / 0 | 1 / 1 |
| stage 11 candidate left alone, candidate nearer: loss / anything else | 3 / 0 | 3 / 0 | 3 / 0 | 0 / 0 |
| stage 11 candidate left alone, earlier box nearer: loss / anything else | 0 / 4 | 0 / 4 | 0 / 4 | 0 / 7 |

- With an earlier box of the SAME color: 219 correct drops against 5 losses (today), about 600 against 2 (R1), 0
  losses in C1s. Color cannot tell these apart. The rule leaves them alone.
- Every loss with an other-color earlier box is two barrels, one in front of the other, except one frame where the
  earlier box is a wrong-color box on the same barrel (`lampcool6_wood_cluster_01`).
- The one "anything else" among dropped boxes (N10S1, `both_abpgray_close_01`) is a blue sliver on an orange close-up,
  2 mm from it on the table and level with it.
- At stage 11's test the two cases separate by depth: a candidate in front of the earlier box is a missed barrel
  (3 of 3); a candidate behind the earlier box, whose stripe point would be hidden by it, is never one (0 of 4, 0 of 7).

**Ceiling and risk of the rule below** (`ceiling.py`): today 4 barrels in 4 frames (0.44 placements), R1 and C1s 5
barrels in 5 frames (1.44 placements), N10S1 1 barrel (1.00 placement); boxes it would let in that are not on a
missed barrel: 0 in every version. The four wood-desk frames are one arrangement family under the cool lamp
(`lampcool3_wood_occl_04`, `lampcool6_wood_occl_02`, `_occl_04`, `_cluster_01`), each 1 of 9 lights; the fifth is
`window_black_occl_04`. The stop test of the task (fewer real losses than new second boxes) is not met: go on.

## Hypothesis

A later step refuses a box on an earlier box because both are taken for one barrel. Two barrels of different colors
are never one barrel. When the picture also says they stand at different places on the table, the earlier box is no
reason to refuse the new one.

## The rule (`src/barrels/overlap.py`, behind `DetConfig.x_overlap`, 0 = off = today)

No fitted number. It reuses `counting.ON_SHARE` (0.5, through `counting.is_on`, unchanged) and the barrel's width
(25.5 mm, `geometry.BARREL_BULGE_DIAMETER_MM`, a measured size of the barrel).

1. **At every add test** (stage 11, the frame-edge rule, stage 12, the body proposer, the half pass, the gray pass):
   a new box is "already there" when it is on an earlier box by `counting.is_on`, as today, EXCEPT when all three hold:
   - the two boxes have different colors;
   - they are staggered: the box with the higher bottom edge also has the higher top edge (a barrel farther away is
     higher in the picture at both ends);
   - their barrels stand at least one barrel width (25.5 mm) apart on the table, each placed by its box's
     bottom-middle point (`geometry.barrel_axis_xy`). A box whose bottom is at or above the horizon has no place on
     the table and blocks as today.
2. **At stage 11's `found_already` test** (`contrast.contrast_mask`): a candidate whose stripe point lies inside an
   earlier box is left alone, as today, EXCEPT when that box has the other color and the candidate's predicted box
   stands in front of it: its top edge and its bottom edge are both lower in the picture. Then the candidate is
   measured and painted like any other (only pixels the fixed colors left free), and a box it leads to still has to
   pass test 1.

A box of the same color always blocks, as today. No earlier box is ever moved or removed.

Decided, and why:

- **Which form.** Four forms were written into `census.py` before it ran (A color only; B color and one barrel width
  apart; C color and staggered; D both). B, C and D let in the same boxes; A also lets in the blue sliver. The
  strictest is taken (D). At stage 11's test the "in front" form is taken from the census's own nearer / farther
  split. **The form was chosen on these train frames** (5 missed barrels, 4 to 7 candidates behind). That is a
  selection on few frames; the noise seeds and both flicker runs are the check on it.
- `stack.py` line 103 (a close-up box that gave way comes back when no new box took its place) keeps
  `counting.is_on`: it is not an add test, and the new rule there would bring back the box the yield rule removed.
- The "stripe point inside a found box" tests of the frame-edge rule, the half pass and the body proposer are not
  changed: they were not measured.
- R1 is not judged: the census gives it the same five barrels as C1s.
- `counting.is_on`, `counting.classify_frame`, the judge, the gate and the flicker code are not touched.

## Versions (`experiments/versions/specs/`)

`today_ov`, `C1s_ov`, `N10S1_ov`: the base's spec with `"det": {"x_overlap": 1.0}` added. Nothing else differs.

## Runs (through the shared slot wrapper, `--jobs 3`, one at a time; `run.sh`)

```
check.py today_ov C1s_ov N10S1_ov --noise old --out results/2026-12-12_la_overlap/versions_old
check.py today_ov C1s_ov N10S1_ov --noise cal --out results/2026-12-12_la_overlap/versions_cal
check.py C1s_ov   --base C1s   --skip gate,flicker --noise old|cal --out results/2026-12-12_la_overlap/vs_C1s_<noise>
check.py N10S1_ov --base N10S1 --skip gate,flicker --noise old|cal --out results/2026-12-12_la_overlap/vs_N10S1_<noise>
```

`today_ov` against its base is the first two runs. Nothing is fitted, so no leave-one-place-out fold.

## Pass rule (each version against its own base, under BOTH noise models)

The ceiling (0.44, 1.44 and 1.00 placements) is far under the judge's margin (+5.70), so the verdict against the base
will be NO CLEAR DIFFERENCE. The rule is judged as a repair: frames fixed against frames broken.

1. Clean photos, against its base: no placement the base finds is lost. The barrels gained (per frame) are more than
   the new boxes that are not on their barrel (wrong color + second + on nothing, per frame). No box on a clean empty
   frame.
2. The train example: `today_ov` and `C1s_ov` find the front blue barrel of `lampcool3_wood_occl_04` (N10S1 finds
   it already).
3. Noise seeds, against its base: no seed is FAIL (6 old, 6 calibrated).
4. Against today: the clean verdict is not below its base's (`today_ov`: not FAIL; `C1s_ov`, `N10S1_ov`: PASS), and
   no more seed FAILs than its base has under the same noise (the stored runs of the base).
5. The count gate: PASS.
6. The flicker clause against today's stored run: the same verdict as its base under that noise. Against its base's
   own flicker run: no gated measure worse by more than that measure's stored margin.

A version that meets all six: the rule is safe to carry on that version. Reported for each: found, gained and lost by
frame, boxes off a barrel, seeds, count gate, flicker clause, and how many of the census's barrels it finds.

## Stop conditions

One round. A coding mistake may be fixed; the rule and its form are not changed after a judged result. If clause 1
fails on a version (a found barrel lost, or new boxes off a barrel at least as many as the barrels gained), that
version fails and the report says so. If the rule fixes fewer barrels than the census's ceiling, the difference is
reported frame by frame, not repaired.

## Amendment 1 (2026-12-13): the checks are staged, and some are dropped

**Reason: the coordinator's compute triage, not any result.** With one OpenCV thread a frame costs 2 to 3 times the
estimate; a three-version full check under one noise took 5.6 hours of a job slot for another worker. The first run
of this plan (`run.sh old`) waited 3.4 hours for a slot, ran 2 minutes and was stopped on the coordinator's word. It
wrote no result. When this was written no judged number of the rule existed; the only thing seen was the build check
of `look.py` on the seven frames the census names (commit fa9eb531: `today_ov` finds 3 of its 4, `C1s_ov` 5 of 5,
`N10S1_ov` 1 of 1).

The rule, its form, the versions and the six clauses are unchanged. What changes is which clauses get run:

| stage | what runs | for | when |
|---|---|---|---|
| 1 | `check.py ... --clean`: the pass rule on the clean photos only (no seeds, no gate, no flicker), against today and against its own base | `today_ov`, `C1s_ov`, `N10S1_ov` | always |
| 2 | the full check under the old noise: six seeds, the count gate, the flicker clause; one candidate per call | `C1s_ov` only | only if stage 1 shows a real gain against C1s: more barrels gained than lost, no new box on a clean empty frame, boxes off a barrel not up by as much as the barrels gained |
| 3 | the six seeds under the calibrated noise (`--noise cal --skip gate,flicker`) | `C1s_ov` only | only if it passes stage 2 |

`today_ov` and `N10S1_ov` stay at stage 1 unless they tell a different story from `C1s_ov`.

```
check.py today_ov C1s_ov N10S1_ov C1s N10S1 --clean --out results/2026-12-12_la_overlap/stage1
check.py C1s_ov   --base C1s   --clean --out results/2026-12-12_la_overlap/stage1_vs_C1s
check.py N10S1_ov --base N10S1 --clean --out results/2026-12-12_la_overlap/stage1_vs_N10S1
check.py C1s_ov --noise old --out results/2026-12-12_la_overlap/stage2_old                       (stage 2)
check.py C1s_ov --noise cal --skip gate,flicker --out results/2026-12-12_la_overlap/stage3_cal   (stage 3)
```

`C1s` and `N10S1` are named in the first call only so that their boxes are written: with the rule off they must equal
the stored `results/versions/<name>/boxes.json` on every frame (the second switch, in `contrast_mask`, came after the
census's own check).

**Which clause is judged where, and what is dropped:**

- Clauses 1 and 2, and the clean half of clause 4: stage 1, all three versions, as planned.
- Clause 3 (seeds against its own base): no run of its own. For `C1s_ov` it is read from stage 2 and the stored run of
  C1s, both against today on the same re-shot photos: seed by seed, found not lower than C1s's by more than the margin
  (4.75) and boxes off a barrel not higher by more than the margin (6.17). The judge's per-place clauses against the
  base on the seeds are **not checked**. For `today_ov` and `N10S1_ov`: **not run**.
- Clause 4, the seeds: `C1s_ov` under the old noise at stage 2, under the calibrated noise at stage 3 if it gets
  there. `today_ov`, `N10S1_ov`: **not run**.
- Clause 5 (count gate): `C1s_ov` at stage 2 (the counts are on the photo itself and do not depend on the noise).
  `today_ov`, `N10S1_ov`: **not run**.
- Clause 6 (flicker): `C1s_ov` under the old noise at stage 2, against today's stored run and against C1s's stored
  run. Under the calibrated noise: **not run** for any version (C1s itself fails that clause on stray boxes).
  `today_ov`, `N10S1_ov`: **not run** under either noise.

So "meets all six" can be said for no version. The most that can be said: `today_ov` and `N10S1_ov` pass or fail stage
1; `C1s_ov` passes or fails the stages it reached, with the calibrated flicker clause open. The stop conditions stand:
one round, nothing changed after a judged result.

## Amendment 2 (2026-12-13): this item stops after stage 1

**Reason: the coordinator's plan, not any result.** Written while the stage 1 run was under way (the first of its
three steps had just ended, as the slot log showed afterwards), before any of its numbers was read. Stages 2 and 3 of amendment 1 are not run here, for any version. The coordinator
combines the pieces that pass stage 1 into two finalists and gives those the one full check under both noise models
(`origin/wip/exp-c2`, `experiments/2026-12-13_c2/PREREG.md`). Its rule for a piece that adds barrels, against its own
base on the clean photos: found up by 0.5 placements or more, gained at least three times lost, no box on a clean
empty frame, boxes off a barrel up by at most 0.5, cluttered-empty boxes not up. `compare.py` prints that test beside
this plan's own clauses.

So for `today_ov`, `C1s_ov` and `N10S1_ov`: clauses 1 and 2 and the clean half of clause 4 are judged. **Not run, for
every version: the noise seeds (clauses 3 and 4), the count gate (clause 5), the flicker clause (clause 6), anything
under the calibrated noise.** Nothing here says the rule is safe under noise.
