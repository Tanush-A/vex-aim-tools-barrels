# ENTRY: L-d2, the bottom edge of barrels the frame cuts (2026-12-12 to 2026-12-13)

Branch `wip/exp-ld2-bottom` (from `wip/versions` bb1583f, plus `check.py --clean` cherry-picked from ae053da7). Plan:
`PREREG.md` with amendment 1, both committed before any run with the rule on. Train frames only, brightness 1 out, no
label touched, no new data, nothing fitted. Defaults unchanged: `today` is still `pipeline.detect_frame` and finds
168.08. Not merged anywhere. `barrels/docs` not edited.

## Short answer

**The bottoms are too high because the barrels are cut by the frame's side, not its bottom.** With the middle of the
barrel out of view, what is left of the stripe is its flank. The flank is farther away and so higher in the picture.
The stripe's row then says "a farther, smaller barrel", and the bottom predicted from it is 12 to 20 px too high. That
predicted bottom is either drawn as it is, or the edge blend pulls a good seen bottom up towards it.

**The rule I tried fixes all four barrels and breaks more than it fixes. It does not pass.** The rule: read each
stripe twice (its middle row, and its lowest row as the bottom seam) and believe the nearer reading. On the clean
photos, against `C1s`: 7 barrels gained, 9 lost per frame (+1.11 placements, NO CLEAR DIFFERENCE). The plan asked for
more gained than lost before the expensive check. So `C1s_low` stopped at stage 1. Its seeds, its count gate and its
flicker numbers were **not run**.

## Step 1: what draws the bottom too high (no change; `diagnose.py`, `geometry_check.py`)

**The premise was off.** The four barrels of the L-d finding end at rows 247, 260 and 309 of 480. The frame's last row
is not their bottom. They touch the left or the right side of the frame.

| frame, barrel (C1s) | cut | label bottom | allowed | predicted from the stripe | seen | drawn | set by |
|---|---|---|---|---|---|---|---|
| `both_abpgray_edge_01`, blue | right | 260 | 11.0 | 240.9 | 251 | 245 | the edge blend at 0.25 |
| `window_black_clutter_02`, orange | right | 247 | 10.3 | 234.9 | 275, a reflection | 235 | predicted |
| `lampcool6_wood_core_01`, orange | left | 309 | 14.1 | 288.8 | 310 | 289 | predicted (seen is 21 px off, the tolerance 18.7) |
| `lampwarm3_wood_core_01`, orange | left | 309 | 14.1 | 288.8 | 306 | 291 | the edge blend |

One cause, shown two ways. The frame-edge rule, the close-up row and the frame's last row play no part. The pinhole
camera alone (no photo) gives 5 to 9 px of the error from the bearing (these barrels stand 34 to 40 degrees to the
side) and 5 to 8 px more from the cut. Another 3 to 7 px is not explained. The same mechanism was written down on
2026-11-26 (`wip/exp-bottom`).

**Class D, "bottom edge off", by case** (placements in scope, barrels per frame in brackets; from `misses.json`):

| case | today | C1s | N10S1 |
|---|---|---|---|
| cut by the frame's side, bottom too high | 1.42 (3) | 2.33 (4) | 1.33 (3) |
| hidden barrel, label bottom estimated by hand | 1.67 (5) | 1.67 (5) | 2.17 (3) |
| inside the frame, bottom too high | 1.25 (2) | 0.25 (1) | 1.50 (3) |
| inside the frame, bottom too low (a seen bottom that runs on) | 1.87 (6) | 0 | 0.17 (1) |
| another box sits on it, or overlap only | 1.00 (6) | 0.33 (2) | 0.17 (1) |
| **class D** | **7.20 (22)** | **4.58 (12)** | **5.33 (11)** |

So the side cut is about a fifth of `today`'s class D and a quarter of `N10S1`'s. `today`'s largest group is the
opposite error: a seen bottom 5 to 8 px too low, drawn as seen (the wood desk and the black table).

**The hidden barrels.** `window_abpwhite_occlx_06` and `lampwarm6_wood_occl_02`: the box bottom is a seen bottom, 6 to
7 px below a hand-estimated label bottom that allows 4.5 px. The label is the doubtful one. `wood_occl_04` (four
lights): the box is the doubtful one, a cap box or a box on the wrong barrel. That is the L-a frame, not a bottom-edge
question. `window_black_occl_02` (N10S1): a cap box of stage 12, 8 px high against 5.6 allowed, label estimated. No
label was touched.

## Step 2: the census of the risk (no rule on; `census.py`, `results/.../census.md`)

- **Barrels the frame bottom cuts: no problem.** 34 in scope. `today` and `C1s`: 24 have a box, 23 on the frame's last
  row, one 3 rows short and found. `N10S1`: 31 have a box, all on the last row. The example rule "paint in the last
  rows means the bottom is the frame edge" is what the detector does already.
- **Boxes on the last row though the barrel is not:** 3 in `today` and `C1s` (one on a barrel that ends 3 rows higher
  and is found; two close-up boxes on no barrel, at the ottoman and the pale wood), 1 in `N10S1`.
- **Barrels a frame side cuts:** 29 per frame set, 14 placements. Found: 6.75 (`today`), 10.08 (`C1s`, `N10S1`).
- **The predicted bottom against the label** (stripe boxes on barrels with a seen label bottom; share of the label's
  height; the scorer allows 10 %):

| how the stripe is seen | predicted bottom, median error | beyond 10 % |
|---|---|---|
| the frame side cuts it, near barrel | -10.4 to -11.4 % | 11 of 11, 14 of 14, 13 of 13 (today, C1s, N10S1) |
| the frame side cuts it, farther | -6.8 to -7.5 % | 0 of 4, 0 of 10, 0 of 7 |
| whole, near barrel | -5.8 % | 1 of 41, 1 of 41, 0 of 42 |
| whole, farther | -2.7 % | 1 of 200, 0 of 204, 1 of 160 |

  Even a near barrel seen whole is predicted about 6 % short. The side cut adds 5 % and pushes every near one past
  the scorer's limit.
- **Which reading sets the bottom** (C1s, the same boxes): seen 124, blend 167, predicted 34. The drawn bottom passes
  on 124, 165 and 32 of them.
- **The stop check of the plan** (the nearer reading against today's, predicted bottoms only): 44 moved inside the
  scorer's tolerance, 16 moved out, over the three versions. No stop. The 16 were a warning: 13 of them are far
  barrels with a whole stripe.

## The rule (`DetConfig.x_low_seam`, off by default)

Stage 3 reads a stripe's barrel twice and believes the nearer: the median row as the stripe's centre (today), and the
lowest row as the stripe's bottom seam, 9 mm up at the near side. The lowest point of an arc is its nearest, whatever
the bearing. No number is fitted. The switch sits in `box_from_stripe` only (`_nearer_reading`).

A rule switched on by "the stripe touches the frame side" was ruled out before the run: on re-shot photos that
contact comes and goes (8 and 5 of 11 copies on `window_black_clutter_02`, 1 and 7 of 11 on
`lampmid6_ottoman_edge_01`; `seam_noise.md`).

## Step 5: the judged runs (`results/.../compare.md`)

| version | noise | found, clean (today 168.08) | against its base, clean | seeds PASS | count gate | flicker clause | edge moves |
|---|---|---|---|---|---|---|---|
| `today_low` | none, stage 1 only | 168.06 | -0.02; 2 gained, 7 lost; NO CLEAR DIFFERENCE | not run | not run | not run | not run |
| `C1s_low` | old | 185.92 | +1.11 (184.81 before); 7 gained, 9 lost; NO CLEAR DIFFERENCE | not run | not run | not run | not run |
| `C1s_low` | camera-matched | the same photos | the same | not run | not run | not run | not run |
| `N10S1_low` | none, stage 1 only | 190.66 | +1.49 (189.17 before); 7 gained, 6 lost; **FAIL** (found at the glass table 15.0 to 13.8) | not run | not run | not run | not run |

**Against its own base, clean photos, with the entry rule of the C2 plan** (`origin/wip/exp-c2`,
`experiments/2026-12-13_c2/PREREG.md`: found +0.5 or more, gained at least three times lost, no clean-empty box, boxes
off a barrel up by at most 0.5, cluttered-empty boxes not up):

| version | base | found | gained / lost (per frame) | boxes off a barrel | clean-empty boxes | cluttered-empty boxes | enters C2? |
|---|---|---|---|---|---|---|---|
| `today_low` | today | 168.08 to 168.06 (-0.02) | 2 / 7 | 3.02 to 3.13 | 0 | 0.00 to 0.00 | no: found under +0.5, gained under three times lost |
| `C1s_low` | C1s | 184.81 to 185.92 (+1.11) | 7 / 9 | 3.72 to 3.83 | 0 | 0.00 to 0.00 | no: gained under three times lost |
| `N10S1_low` | N10S1 | 189.17 to 190.66 (+1.49) | 7 / 6 | 2.72 to 2.22 | 0 | 0.45 to 0.00 | no: gained under three times lost |

**The rule enters neither finalist.** It fails the entry rule on every base, on "gained at least three times lost".

**What it fixes** (C1s_low): all four barrels of the table in step 1. Bottom errors -15, -12, -20, -18 px become -10,
-9, -2, -4. It also finds the same wood-desk barrel under two more lamps (`lampmid6_wood_core_01`,
`lampwarm6_wood_core_01`, missed before) and one ottoman barrel (`lampmid3_ottoman_clutter_01`). 2.69 placements.

**What it breaks** (C1s_low, 9 barrels per frame, 1.58 placements). Every one is a stripe seen whole whose lowest
painted row lies far below the true seam. The barrel then reads too near and its bottom is drawn 7 to 21 px too low:

- `glass_core_01`, orange, under four lamps (cool 6, mid 3, mid 6, warm 6): the stripe's paint is 22 to 25 rows tall
  where a stripe is about 10. Bottom +2 px before, +12 to +13 after, 4.0 allowed.
- `wood_cluster_01`, orange, two lamps (mid 6, warm 3): +3 before, +18 and +19 after.
- `lampcool3_wood_occl_04`, `lampmid3_bathtile_touch_01`, `window_glass_clutter_01`: +21, +8, +7 after.

**The rule is not local.** On C1s it moves 130 of 428 boxes on 99 of 231 frames; 105 bottoms go down, by a median of
1 px. `today`: 47 boxes on 37 frames. `N10S1`: 93 boxes on 76 frames.

**The moved bottoms, right and wrong** (barrels with a box before and after whose bottom row changed; label bottom
seen, not estimated; "in" = within the scorer's tolerance):

| version | bottoms moved | nearer the label | farther | out to in (right) | in to out (wrong) | in before and after |
|---|---|---|---|---|---|---|
| `today_low` | 19 | 8 | 10 | 2 | 6 | 11 |
| `C1s_low` | 95 | 63 | 30 | 4 | 8 | 83 |
| `N10S1_low` | 74 | 61 | 13 | 5 | 6 | 62 |

  On the two blend versions two thirds to four fifths of the moved bottoms end nearer the label. But the ones that
  cross the scorer's line go the wrong way more often than the right way, on every version. On barrels with a
  hand-estimated bottom: 2, 4 and 2 more moved, 1, 1 and 0 of them from in to out.

**The gain rests on three arrangements:** one barrel at the wood desk (`core_01`, four lights), one at ABP gray
(`edge_01`), one at the black table (`clutter_02`), plus one ottoman barrel under one lamp.

## Verdict against the plan

- Stop check A (before the run): passed, 44 in and 16 out.
- Stage 1, `C1s_low`: found not lower (yes), not FAIL (yes), at least two of the four (four of four), no box on a clean
  empty frame (yes), **more gained than lost: no (7 against 9)**. So no stage 2 and no stage 3.
- `N10S1_low`: FAIL against `N10S1` on the clean photos (the glass table).
- `today_low`: no gain.
- One round. No second rule was tried.
- After stage 1 the coordinator moved every full check to two combined finalists (C2 on C1s, N2 on N10S1). This rule
  does not meet their entry rule (table above), so by that plan it is in neither.

## Not run (amendment 1, the coordinator's compute triage, not a result)

- For every version: the six noise seeds under both noises, the count gate, the flicker run, so **no flicker number
  and no edge-move number exists for this rule**.
- The full check was planned for `C1s_low` only, and only after a real clean gain. Stage 1 did not give one.
- Against the bases, only the clean photos were judged.

## What this leaves open

The gains and the losses come from different stripes: the gains from stripes the frame side cuts, the losses from
whole stripes whose paint runs below the seam (the glass table most of all). A reading that uses the lowest row only
where it is safe would keep the first and drop the second. Two cautions for whoever tries: "the stripe touches the
frame side" flips under noise, and the lowest row of a blob is one stray pixel away from wrong. A steadier form might
be the lowest row that holds a fair share of the stripe's columns. That is a second rule with a number in it, so it was
not run here. The other honest reading: the side cut is 2.33 placements on C1s and 1.4 on the others, and the four
barrels sit on three arrangements.

## Flicker: not measured. What I expect, and why

Flicker was the main risk of this rule and no flicker run exists for it. What there is:

- **For "about the same":** the rule has no switch of its own. The nearer of two readings moves smoothly with the
  paint. On four side-cut frames, eleven re-shot copies each (`seam_noise.md`; a fifth frame showed no stripe), the bottom predicted from the lowest row
  moved about as much as the one from the median row: ranges of 0.0, 1.1, 3.3 and 4.5 px against 0.0, 1.2, 5.4 and 8.5
  (old noise), and 1.1, 4.4, 6.7 and 13.6 against 0.0, 4.8, 6.0 and 17.0 (camera-matched). In the blend versions a seen
  bottom within half the tolerance still carries 75 % of the drawn row.
- **For "a little better" on side-cut barrels:** the predicted bottom now lies near the seen one. On the wood-desk
  barrel they were 21 px apart with a tolerance of 18.7, right on the seen-or-predicted switch. Now they are about 10
  apart.
- **For "worse":** the lowest row is an extreme of a blob. One stray pixel moves it a row, and the predicted bottom 1.5
  to 2 rows on a near barrel. The rule changes the reading on 35 to 46 % of stripe boxes (136 of 300, 150 of 325, 114
  of 323 in the census), so its noise reaches many barrels, not four. And where paint runs below the seam, as on the
  glass table, the lowest row is set by exactly the pixels that come and go between copies. There a bottom can jump
  10 px on a 40 px barrel, which is an edge move.

**My expectation:** edge moves about level on most barrels, a few more on barrels with ragged stripe paint, a few
fewer on side-cut ones. A small net rise, with low confidence. If the rule is ever carried into a full check, the
number to read is the edge share against the base plus the stored margin (0.0225 old noise, 0.016 camera-matched).

## How to switch it on, and how it composes

- **Switch:** the spec key `"det": {"x_low_seam": 1.0}`, which is the field `DetConfig.x_low_seam`. Any value above 0
  is on. It is on or off, not a strength. By name: `today_low`, `C1s_low`, `N10S1_low`; each is its base's spec plus
  that one key.
- **Where it acts:** in `box_from_stripe` (stage 3) only: one line after `at = _at(s, cam)`, and the helper
  `_nearer_reading`. It acts in every pass of stages 1 to 10 that gets the version's `DetConfig`: the first pass, stage
  11's second pass, the frame-edge pass, stage 12's pass, the body proposer's pass. The cut-out (`cutout`) copies the
  `DetConfig` and keeps the field.
- **With the edge blend (`edge_mix`):** the blend mixes the seen edge with the new predicted row, and the tolerance is
  the nearer barrel's, so a little larger. That is why tops and bottoms shift by a pixel or two on every stripe whose
  reading changes (130 boxes on C1s). Without the blend (`today`) fewer boxes move (47): a seen edge is drawn as seen
  unless it crosses the tolerance, and the wider W moves the sides of partly seen boxes.
- **With the side blend (`x_side_mix`) and "seen whole":** the width W comes from the nearer reading, so the 0.8 W line
  between "seen whole" and "partly seen" moves a little. No loss here traces to it; it was not checked by itself.
- **Close-ups (`x_closeup_two`, the close-up yield, stage 4):** untouched. A piece without a stripe never goes through
  `box_from_stripe`.
- **Caps, pairs, half stripes, the verify stages, `Stripe.at`, the order of stage 3:** keep today's reading.
- **The still camera (`avg`, sticky `x_mask`), `sized`, `stack`, `body`:** upstream of it or beside it. Nothing to set.
- **Merging:** other items may edit `read_edges` or `box_from_stripe` (the close-up path, the one-sided stripe). The
  conflict surface is that one line, the new field at the end of `DetConfig`, and the field count in
  `tests/test_report.py` (29).
- **Cost:** one geometry call per stripe.

## Checks

- `today` identical to `pipeline.detect_frame` on the 40 frames `check.py` compares; found 168.08.
- The bases recomputed on this branch: `C1s` 184.81, `N10S1` 189.17, as stored.
- `python -m pytest`: 1073 passed. `tests/test_report.py` now counts 29 `DetConfig` fields.
- No box on a clean empty frame in any version.

## Decisions made on the way

- The versions are named `_low`, not `_fb`: the rule is not about the frame bottom.
- The rule's form was fixed on principle before the census's tables 4 to 6 were seen; the census served as its stop check.
- Item 2 of the pass rule (seeds against the base) was to be read from the stored run of `C1s`; it never came to that.
- The census ran through the shared gate and waited over five hours for a slot. pytest ran outside it, as the
  coordinator allowed.

## Files

| file | what |
|---|---|
| `PREREG.md` | the plan, the rule, the stop check, the pass rule, amendment 1 (the stages and what is dropped) |
| `diagnose.py` | which reading set each loose bottom of the census's class D (`diagnose.json`) |
| `geometry_check.py` | what a side cut does to the stripe's row, pure geometry (`geometry_check.md`) |
| `stripe_profile.py`, `seam_noise.py` | the painted stripe on the side-cut barrels; its lowest row and its frame contact under photo noise (`seam_noise.md`) |
| `census.py` | the census with no rule on (`census.md`, `census.json`, `census_rows4.json`) |
| `run_judged.py` | the judged runs by stage (only stage 1 was run) |
| `compare.py` | the one page from the runs (`compare.md`, `moved_<version>.json`) |
| `src/barrels/detector.py` | `DetConfig.x_low_seam` (0 = off), `_nearer_reading`, one line in `box_from_stripe` |
| `experiments/versions/specs/` | `today_low.json`, `C1s_low.json`, `N10S1_low.json` |

```zsh
cd barrels
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld2_bottom/diagnose.py
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld2_bottom/geometry_check.py
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld2_bottom/census.py --jobs 3        # through the shared gate
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld2_bottom/run_judged.py --stage 1   # through the shared gate
PYTHONPATH=$PWD/src python experiments/2026-12-12_ld2_bottom/compare.py
```
