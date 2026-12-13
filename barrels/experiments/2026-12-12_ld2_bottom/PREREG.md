# L-d2: the bottom edge of barrels the frame cuts (plan, 2026-12-12)

Written and committed before any run with the rule on, and before the census's tables 4 to 6 were seen. Branch
`wip/exp-ld2-bottom` from `wip/versions` (bb1583f). Train frames only. No new data, no learned part, no label edit.
Brightness 1 is out of every number. Dave's two frames are for looking only. The eval is not changed. `today` stays
`pipeline.detect_frame`.

## What step 1 found (measuring only, before this plan)

Scripts: `diagnose.py`, `geometry_check.py`, `stripe_profile.py`, `seam_noise.py`. Results:
`results/2026-12-12_ld2_bottom/diagnose.json`, `geometry_check.md`, `seam_noise.md`.

**The premise was off.** The four barrels of the L-d finding are not cut by the bottom of the frame. They are cut by
its left or right **side**. Their labels end at rows 247, 260 and 309 of 480. The frame's last row is not their bottom.

**Barrels that the frame bottom does cut are fine already.** From the stored boxes of the L-d census: 34 such barrels
in scope. `today` and `C1s` have a box on 24 of them, 23 with the box bottom on the frame's last row and one 3 rows
short (found). `N10S1`: 31 of 31 on the last row. So "when the paint reaches the last rows, the bottom is the frame
edge" is what the detector does today (`read_edges`, `resolve_bottom`, the close-up rule), and it would fix nothing.

**What sets the bottom of the four** (C1s; rows; the scorer allows a tenth of the label's height):

| frame, barrel | cut | label bottom | allowed | predicted from the stripe | seen bottom | drawn | set by |
|---|---|---|---|---|---|---|---|
| `both_abpgray_edge_01`, blue | right | 260 | 11.0 | 240.9 | 251 | 245 | the edge blend (0.25) of seen and predicted |
| `window_black_clutter_02`, orange | right | 247 | 10.3 | 234.9 | 275 (a reflection) | 235 | predicted (seen is 40 px off) |
| `lampcool6_wood_core_01`, orange | left | 309 | 14.1 | 288.8 | 310 | 289 | predicted (seen is 21 px off, the tolerance is 18.7) |
| `lampwarm3_wood_core_01`, orange | left | 309 | 14.1 | 288.8 | 306 | 291 | the edge blend |

**One cause, shown two ways.** In all four the bottom **predicted from the stripe's row is 12 to 20 px too high**.
Either it is drawn as it is (the seen bottom is beyond the tolerance, or is a reflection), or the edge blend pulls a
good seen bottom up towards it. The seen bottom is right in three of the four (within 3 px on the wood desk, 9 px
high at ABP gray). The frame-edge rule, the close-up row and the last row of the frame play no part.

**Why the predicted bottom is too high.** The detector reads a stripe at the median row of its pixels and takes that
row for the stripe's centre at the barrel's near side. A stripe is an arc. Its flanks are farther from the camera than
its middle, so higher in the picture. These barrels stand 34 to 40 degrees to the side and the frame cuts their middle
away. What is left of the stripe is the flank. The barrel reads 4 to 8 mm too far and too small. The pinhole camera
alone (`geometry_check.py`, no photo) gives 5 to 9 px of the error from the bearing and 5 to 8 px more from the cut.
Another 3 to 7 px is not explained by it. The same was noted on 2026-11-26 (`wip/exp-bottom`: "with the middle cut
away, the stripe reads high").

**The hidden barrels.** `window_abpwhite_occlx_06` and `lampwarm6_wood_occl_02`: the box bottom is a seen bottom, 6 to
7 px below a hand-estimated label bottom whose allowance is 4.5 px. The label is the doubtful one. `wood_occl_04`
(four lights): the box is the doubtful one, a cap box or a box on the wrong barrel, 6 to 48 px off with overlap under
0.5 in three lights. That is the L-a frame and not a bottom-edge question. No label is touched.

## The rule (one, general, no fitted number)

**Stage 3 reads a stripe's barrel twice and believes the nearer reading.**

1. Today's reading: the stripe's median row is the stripe's centre, 12 mm up, at the near side.
2. The second reading: the stripe's **lowest row** is its bottom seam, 9 mm up, at the near side
   (`BarrelAt.from_seam_row`, the reading stage 8 already uses).

The lowest point of an arc is its nearest point, whatever the bearing. Hiding part of a stripe can only make it read
too far, never too near. So the nearer of the two is the barrel. On a barrel straight ahead and seen whole the two
agree and nothing changes. The nearer reading then gives the predicted top, the predicted bottom, the tolerance and the
width inside `box_from_stripe`, and nothing else is changed: the edge logic, the blend, the sides and every other
stage read as today.

Switch: `DetConfig.x_low_seam` (0 = off = today; appended last). The 9 mm is the barrel's own size. Nothing is fitted,
so no leave-one-place-out is needed.

**Why not a rule at the frame edge.** "When the stripe touches the frame side, do X" is a hard switch. On the re-shot
photos the stripe of `window_black_clutter_02` touches the frame side in 8 of 11 copies (old noise) and 5 of 11
(camera-matched); `lampmid6_ottoman_edge_01` in 1 and 7 of 11 (`seam_noise.md`). A rule that hangs on that would
flicker (R2). The nearer of two readings has no switch: both readings move smoothly with the paint.

**Why not "no blend when the seen bottom is lower".** It would put a jump of a whole tolerance (14 to 19 px on these
barrels) where the seen bottom crosses the tolerance, it does nothing for `today` (no blend there), and it leaves the
two barrels whose bottom is drawn as predicted.

## What is run

Versions `today_low`, `C1s_low`, `N10S1_low` (their base plus `x_low_seam`), with `experiments/versions/check.py`:
against `today` (the pass rule on clean photos, six noise seeds, the count gate, the flicker clause) and against each
one's own base (`--base C1s`, `--base N10S1`; the pass rule and the seeds), under the old noise and the camera-matched
noise. `python -m pytest`. One round.

## Stop conditions

- **A, before any judged run.** `census.py` runs the three base versions with no rule on and computes, for every box
  of the stripe step on a barrel whose label has a seen bottom, the predicted bottom with today's reading and with the
  nearer of the two (`census.md`, section 6). "In" = within the scorer's tolerance of the label's bottom. **Stop, and
  judge nothing, if over the three versions the nearer reading moves more predicted bottoms out than in.**
- **B.** Stop if the cause is the labels. Step 1 says it is not, for the four side-cut barrels.
- **C.** One round. No second rule, no number added after the results.

## The pass rule

Size first. The four barrels are 2.33 placements on C1s. The standard rule calls a gain only above +5.70 placements.
So against its base no version can reach PASS, and "NO CLEAR DIFFERENCE" is the expected verdict. This is written here
so that it is not read as a failure later. The rule **works** on a version when all of these hold, under both noises:

1. **Clean photos, against its base:** found does not fall, and the verdict is not FAIL. For `C1s_low`, at least two
   of the four barrels in the table above become found. Every barrel gained and every barrel lost is listed by frame.
2. **Noise seeds, against its base:** no seed is FAIL.
3. **Against today:** no more FAIL seeds than the base has; the count gate PASS; no box on a clean empty frame.
4. **Flicker:** the share of barrels whose box edge moves over 10 % of the height (`edge_share`, gated frames) is not
   above the base's by more than the stored margin (0.0225 old noise, 0.016 camera-matched). Bases: C1s 55 of 427 and
   75 of 432, N10S1 98 of 427 and 179 of 448, today 107 of 399 and 175 of 404. And the flicker clause fails on no
   measure that passes for the base.

One item failing on one version: the rule does not work there, and the report says which item. `today_low` is judged
the same way, but the defaults do not change whatever it shows.

## Decisions made before the run

- The versions are named `_low`, not `_fb`: the rule is not about the frame bottom.
- The switch sits in `box_from_stripe` only. `Stripe.at`, the stripe checks of stage 2, the order of stage 3 and the
  verify stages keep today's reading. A smaller change, and every existing version gives identical boxes.
- A gain here rests on four barrels on three arrangements. The report will say so.
- `barrels/docs` is not edited (the block's rule); the write-up is `ENTRY.md` and `results/2026-12-12_ld2_bottom/compare.md`.

## Amendment 1 (2026-12-13): fewer checks, in stages. Written before any run with the rule on

**Reason: the coordinator's compute triage, not a result.** A full check of three versions under one noise took 5.6
hours of a shared slot tonight, and other workers waited 3 to 5 hours. No judged run of this experiment had started:
the full run was still waiting for a slot and was killed there. What had been read by then: the census with no rule on,
and its stop check A (44 predicted bottoms moved in, 16 moved out, so no stop).

The runs are now staged (`check.py --clean`, cherry-picked from `wip/versions` ae053da7: no seeds, no gate, no flicker):

1. **Stage 1, clean photos only, all three versions:** `today_low`, `C1s_low`, `N10S1_low` against `today`, and
   `C1s_low` against `C1s`, `N10S1_low` against `N10S1`.
2. **Stage 2, the full check under the old noise (six seeds, the count gate, the flicker run), for `C1s_low` only, and
   only if stage 1 shows a real gain against `C1s`:** item 1 of the pass rule holds (found not lower, not FAIL, at
   least two of the four barrels found), more barrels are gained than lost, and no box appears on a clean empty frame.
3. **Stage 3, the camera-matched noise, for `C1s_low` only, and only if it passes stage 2:** its six seeds against
   today (`--skip gate,flicker`).
4. `today_low` and `N10S1_low` stay at stage 1.

**What is dropped from the plan above, and what that does to the pass rule:**

- `today_low` and `N10S1_low`: items 2, 3 and 4 (the seeds, the gate, the flicker run) are not run under either noise.
  They can only be reported as "clean photos only". Neither can be said to work.
- `C1s_low`, item 2 (the seeds against its base): not run as its own call. It is read from the stage-2 run against
  today and the stored run of `C1s` on the same re-shot photos (`results/versions/C1s/judge_vs_today.json`): per seed,
  found is not lower than the base's by more than 4.75 placements and boxes off a barrel are not higher by more than
  6.17. The per-place clauses of the judge are not checked for the seeds against the base.
- `C1s_low` under the camera-matched noise: no gate and no flicker run. Item 4 (edge moves, the flicker clause) is
  judged under the old noise only. Item 3 under that noise is the seeds only, and only at stage 3.
- Items 1 and 3 and 4 under the old noise are as written, for `C1s_low`.

So the most this round can say is: the rule works on `C1s` under the old noise, with its seeds under the
camera-matched noise, and its flicker under that noise not measured.
