# L-e and L-c: the combinations never run, and a close-up path (result, 2026-12-13)

Plan: `PREREG.md` (b5e582c, before any judged run), with three amendments, each committed before the run it governs.
Branch `wip/exp-lce-closeup`. Train frames only. Tables: `results/2026-12-12_lce_closeup/compare.md`.

## What was run and what was not

**Run: stage 1 only.** The pass rule on the clean photos (261 train frames, 219 placements), against today and
against each version's own base.

**Not run, for every version here:** the six noise seeds, the count gate, the flicker clause, and everything under
the camera-matched noise. So no version here is called a candidate, and nothing below says how a box behaves under
camera noise.

**Why.** Compute, not results. The first run (six versions, the full check against three bases, one noise model)
held a slot for 6 hours 20 minutes and was stopped on the coordinator's order before it wrote anything. The
coordinator then set a staged protocol (Amendment 1) and later took the full check away from this experiment
(Amendment 3): two combined finalists across the whole block get it instead.

## Part 1, L-e: the combinations

### Do the spec keys compose?

Yes, without a code change. `sized`, `cutout`, `body`, `yield`, `x_closeup_two`, `avg` and the sticky `x_mask` all
sit at different places in `arms.make` and `versions.make`, and each pair had been registered together before
(`R3k_N10S1`, `N10S1_q2p`, `N10S1_med3stick`). Order for `N10S1_Cs`: median of 3 frames, then correction, sticky
pixels inside the patches, the boundary, stages 1 to 12 with the yield, then the body proposer.

Proof that nothing existing moved: `today`, `C1s` and `N10S1` give their stored boxes on 261 of 261 frames
(`same_boxes.py`), checked before and after the one-sided build of part 2.

### Stage 1, clean photos

| version | found of 219 | against its base | boxes off a barrel | clean-empty | cluttered-empty | close-ups found of 35 |
|---|---|---|---|---|---|---|
| today | 168.08 | | 3.02 | 0 | 0.0 | 25 |
| C1s | 184.81 | | 3.72 | 0 | 0.0 | 25 |
| N10S1 | 189.17 | | 2.72 | 0 | 0.45 | 32 |
| `N10S1_C` | **190.86** | N10S1 +1.69, 9 gained / 0 lost, NO CLEAR DIFFERENCE | 2.72 | 0 | 0.45 | 32 |
| `N10S1_Cs` | 190.86 | the same boxes as N10S1_C (one clean photo is read unchanged) | 2.72 | 0 | 0.45 | 32 |
| `C1s_Y` | 184.81 | C1s +0.00, 0 / 0 | 3.72 | 0 | 0.0 | 25 |
| `C1s_T` | 184.81 | C1s +0.00, 0 / 0 | 3.72 | 0 | 0.0 | 25 |
| `C1s_YT` | 184.81 | C1s +0.00, 0 / 0 | 3.72 | 0 | 0.0 | 25 |
| `C1s_P` | 186.33 | C1s +1.53, 13 gained / 6 lost, NO CLEAR DIFFERENCE | 3.41 | 0 | 0.0 | 29 |

Every version is a clean PASS against today. Against C1s, `N10S1_C` is a clean PASS (+6.06, 27 / 7).

### Which pieces add up and which overlap

- **C1s's pieces on N10S1 add a little and lose nothing.** The body proposer and the touching boundary gain 9
  barrels on 8 frames: the wood desk clutter scene under 3 lamps (brightness 3), the ottoman half-hidden scene under
  3 lamps, the ottoman touching pair under 2 lamps. That is 5 placements at 2 places. By place: wood desk
  11.67 to 12.11, ottoman 9.25 to 10.5. As planned (+1.7 expected, +1.69 found).
- **They mostly overlap with what N10S1 already has.** On R1 the same two pieces gain 18 barrels. N10S1 already
  finds 9 of those 18 (black table, with correction and patches). `N10S1_C` holds every barrel N10S1 finds and 9 of
  the 16 that only C1s finds. The other 7 stay lost on N10S1's color step.
- **The still camera changes nothing on a clean photo**, by construction. What it does to seeds and flicker on
  N10S1 was not measured here. The coordinator's second finalist is built on `N10S1_Cs` and answers it.
- **N10S1's close-up rules add nothing on C1s on the train frames.** The two-color close-up changes no box. The
  yield changes one box on one frame by a few pixels (`lampwarm6_ottoman_core_01`: a barrel stage 12 drew is drawn
  by stage 11 instead, found both times). The yield matters only together with the one-sided stripe (part 2), and
  on Dave's frame (below).
- **The patches without correction add less on C1s than on R1** (+1.53 against +5.53) and lose 6 barrels
  (`lampcool3_wood_occl_04`, `lampcool6_wood_core_01`, `lampmid3_ottoman_close_01`, `lampmid6_ottoman_edge_01`,
  `lampmid6_wood_occl_04`, `window_black_held_01`). The patches and the body proposer overlap at the black table.
  It does find the held blue barrel at the wood desk (close-ups 25 to 29). Below what I expected (+2 to +5).

Best combination on the clean photos: `N10S1_C` / `N10S1_Cs`, 190.86. With the one-sided stripe: `N10S1_Cs_O`,
191.61 (part 2).

## Part 2, L-c: a close-up path

### Measuring step (before the rule was written)

A labelled close-up barrel: the label's bottom edge within 2 px of the frame's, or its top within 2 px of the
frame's top, or at least 40 % of the frame's height. In scope: 35 barrels on 35 frames, **15 placements**
(brightness 1 out: 6 more). today finds 25, C1s 25, N10S1 32 (`closeups.py`).

What stops the misses (`why.py`, `results/.../why.md`):

| missed by | frames | what stops it |
|---|---|---|
| C1s (6) | the held blue barrel at the wood desk, 3 lamps at brightness 3 and 6 | No stripe is in view at all (label flag `no_stripe`). The fixed colors paint 0 to 13 % of it, in specks too narrow to be a piece. Not a stripe problem: N10S1 finds all 6 with the wider blue |
| C1s (3) | the ottoman close-up under the cool, mid and warm lamp at brightness 6 | The fixed colors paint 7 to 12 % of the body. The stripe is in view but lower than any row stage 11 reads (it reads stripe rows up to 438; the stripe is read at row 468), because the frame cuts the body below it |
| C1s (1) | the wood desk close-up, warm lamp, brightness 6 | The same frame cut, and C1s draws a wrong orange close-up box there (the wood painted orange), which covers the barrel's own piece |
| N10S1 (3) | the ottoman close-up, mid lamp at 3 and 6, warm at 6 | The corrected colors paint the orange body (38 to 67 %) but not the blue stripe. The body ends above the frame bottom, so it is "stripeless": not a close-up by the rules |

The one-sided reading (stage 11's response, the stripe against the upper body alone, stage 11's numbers) on 231
in-scope frames (`oneside_census.py`):

| where it is allowed | candidates | pass the two checks | on a labelled close-up | on another barrel | on nothing | on empty frames |
|---|---|---|---|---|---|---|
| rows the frame cuts (stripe rows 439 to 479) | 10 | 9 | 10 | 0 | 0 | 0 of 30 |
| rows stage 11 reads, tall barrels | 9 new | 3 | 0 | 9 (other color) | 0 | 0 |
| rows stage 11 reads, far | 219 new | 109 | 0 | 56 | 163 | 52 (27 pass, 1 on a clean empty frame) |

So the reading is safe only where the frame cuts the other side. It reads 4 of the close-ups C1s misses and 3 of
the 3 N10S1 misses. The stop condition (fewer than 3, or a candidate on a clean empty frame) is not hit.

### The rule and the build (Amendment 2, written before the build)

On the 41 stripe rows where the frame's bottom edge cuts the lower body band to under half, a stripe is read against
the upper body band alone, then measured and painted by stage 11's own code. No number is new and none is fitted.
A candidate inside a found box or inside a stage 11 candidate's box is left alone. Boxes are only added.

- `src/barrels/contrast_oneside.py` (new): `cut_bands` (the row bands, with the upper band in the place of the
  lower one) and `extend`.
- `src/barrels/contrast.py`: one field at the end of `ContrastConfig`, `x_oneside_cut` (off by default), and one
  call at the end of `contrast_mask`.
- `tests/test_contrast_oneside.py`: the rows are the ones right below stage 11's and never one of them; a cut close
  barrel is painted only with the switch on; a barrel stage 11 reads is not read twice.
- `python -m pytest`: 1077 passed. today is still 168.08, with its stored boxes.

### Stage 1, clean photos

| version | found of 219 | against its base | boxes off a barrel | clean-empty | cluttered-empty | close-ups found of 35 |
|---|---|---|---|---|---|---|
| `C1s_O` | 185.56 | C1s +0.75, 3 / 0 | 3.72 | 0 | 0.0 | 28 |
| `C1s_YTO` | 185.67 | C1s +0.86, 4 / 0 | 3.61 | 0 | 0.0 | 29 |
| `N10S1_O` | 189.92 | N10S1 +0.75, 3 / 0 | 2.72 | 0 | 0.45 | **35** |
| `N10S1_Cs_O` | **191.61** | N10S1_Cs +0.75, 3 / 0; N10S1 +2.44, 12 / 0 | 2.72 | 0 | 0.45 | **35** |

Every one is NO CLEAR DIFFERENCE against its base on the counts, as planned: the gain is far inside the margin
(+5.70). The numbers are exactly the ones written down before the build.

Every frame the rule changes (all boxes are `found` by the strict rule; nothing is removed except the wrong box):

| frame | place | C1s_O | C1s_YTO | N10S1_O and N10S1_Cs_O |
|---|---|---|---|---|
| `lampcool6_ottoman_close_01` | ottoman | orange box added | orange box added | (N10S1 finds it already) |
| `lampmid6_ottoman_close_01` | ottoman | orange box added | orange box added | orange box added |
| `lampwarm6_ottoman_close_01` | ottoman | orange box added | orange box added | orange box added |
| `lampmid3_ottoman_close_01` | ottoman | (C1s finds it already) | (found already) | orange box added |
| `lampwarm6_wood_close_01` | wood desk | nothing: the wrong orange box holds the stripe point | the wrong orange box gives way, blue box added | (N10S1 finds it already) |

No box is added on any other frame: none on a far barrel, none on an empty frame, clean or cluttered.

**Where the gain rests.** On C1s: 3 frames of one placement (the ottoman close-up, 3 of its 4 lamp settings), plus
1 frame of one placement at the wood desk when the yield is on. On N10S1: 3 frames of the same ottoman placement.
**One or two placements at two places.** It is a real fix for that case and too few frames to call a general result.

### Dave's two frames (looking only; no number was chosen there)

- `robot_snap2`, the blue barrel: C1s draws a wrong orange close-up box on it. The **yield** alone (`C1s_Y`)
  replaces it with the blue box N10S1 draws. The one-sided stripe does nothing there: the barrel's lower body is in
  the frame, in shadow. That is the asymmetric sandwich's case (L-f), not this rule's.
- `robot_snap2`, the orange barrel: missed by C1s, C1s_YTO, N10S1 and N10S1_O alike.
- `robot_snap0`: the same close-up box in every version.

So of N10S1's two close-up rules, the yield earns its place on C1s through Dave's frame and through the wood desk
close-up with the one-sided stripe. The two-color close-up changed nothing anywhere I looked.

## Verdict against the plan

- Part 1: the pieces compose. C1s's pieces add a little on N10S1 (9 barrels, none lost). N10S1's close-up rules
  add nothing on C1s alone. The best combination on the clean photos is `N10S1_Cs` (190.86). It is not a candidate
  by this experiment: seeds, gate and flicker were not run.
- Part 2: the one-sided stripe reads the cut close-ups and, on the clean photos, makes no other box. With it N10S1
  finds all 35 labelled close-ups in scope. Whether it is safe under camera noise is not known.

## Cautions

1. **Stage 1 only.** No seeds, no count gate, no flicker clause, no camera-matched noise. A one-sided box could
   blink under noise: its stripe is read at the frame's last rows, against one side only.
2. **Few frames.** One-sided: 1 to 2 placements at 2 places. C1s's pieces on N10S1: 5 placements at 2 places.
3. **The box is wider than the barrel on the ottoman.** 317 px against the label's 252. The stripe is read at row
   468, lower than its true middle, and the barrel that row predicts is bigger. It still meets the strict rule
   (overlap about 0.8).
4. **The held barrel with no stripe in view** is 6 of C1s's 10 close-up misses. No stripe rule can read it; the
   wider colors do (N10S1, and `C1s_P` on 4 of the 6).
5. **Cost.** With the switch on, stage 11's response is computed once more per picture (about 70 ms more on the
   loaded machine; 153 against 83 ms for `contrast_mask`). Only 41 rows are used, so it can be made cheap later.
6. **Main code.** `contrast.py` is touched (one field, one call) and `contrast_oneside.py` is new main code. The
   walkthrough and the docs (`HOW-IT-WORKS`, `DETECTOR-MAP`) are owed before any merge; I was told not to edit
   `barrels/docs`.
7. `check_multi.py` is my driver around `check.py` (one run, several bases). Same worker code, same judge.

## Combining the one-sided stripe with other pieces

- Turn it on with `"contrast": {"x_oneside_cut": true}` in a spec. It acts in `contrast.contrast_mask` only, so it
  reaches both `pipeline.detect_frame` and `stack.run`. The body proposer, the cutout, the frame-edge rule and
  stage 12 call stage 11's parts directly and are not changed by the switch. Stage 12's own guard builds a default
  config, so it never sees it.
- **It needs the yield on C1s** to fix a close-up that already has a wrong close-up box of the other color: without
  `yield` the wrong box holds the stripe point and the candidate is left alone.
- **With L-a's overlap rule** (`wip/exp-la-overlap`): that branch changes the "found already" test inside
  `contrast_mask` and the "on no box" test in `add_boxes`. My call sits right after that loop, so expect a small
  text conflict (keep both sides). `contrast_oneside.extend` still uses the plain test (`_inside` a found box); to
  follow L-a's rule it must be given `found` and `overlap` too. L-a's rule may also fix the wood desk close-up
  without the yield.
- **With an asymmetric sandwich** (`x_asym_*`): no clash by design. The one-sided rows are exactly the rows stage
  11 skips (`x_low_keep`), and both read that number. If another piece changes `x_low_keep`, the one-sided rows
  move with it.
- It ignores live hints. With `x_weighted` it is untested.
