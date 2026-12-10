# R4: stage 11 on half-hidden barrels, made safe (2026-12-09), branch `wip/exp-r4-half`

Tanush asked (TODO R4): keep the barrels that `x_pass_mean` gained on 2026-12-04, and drop its boxes on the tins and
on cluttered empty frames with geometry and stripe checks. The jar on the glass table is accepted.
Train frames only. No test frame opened. Dave's two frames looked at, no number chosen on them. Nothing merged.
Plan, written before each judged run: `PREREG.md`. Every new behaviour is a switch, off by default
(`detect_frame` unchanged: `check.py` asserts it on every run; unit tests pass).

## Short answer

- **The candidate is `HP`: "the half pass, only for a stripe seen in part".** Stage 11 itself is not changed. After
  it, one more pass takes the stripes that pass on part of their window only, keeps those whose passing columns are
  narrower than 0.7 of a barrel, paints them as stage 11 does, and adds at most one box each.
- **On the clean frames it is safe:** no barrel lost, no box on a clean empty frame, no box on a tin or the
  lozenges. Its only new boxes off a barrel are on the jar (accepted). The gate passes on all three bases.
- **But it is not a clear gain:** +5.08 placements on today (margin +5.70), +4.00 on R1, +1.50 on N10S1. All three
  verdicts are NO CLEAR DIFFERENCE. Leaving one place out gives the same (+5.1, +4.0, +1.5).
- **Under noise:** no clean empty frame gets a box. Two kinds of new box appear that are not the jar: a box on the
  purple marker pin beside a found blue barrel (2 of 6 seeds, all bases) and one on the Vaseline tin
  (1 of 6 seeds, N10S1 only).
- **Flicker:** the barrels found before are as steady as before (one extra jump on N10S1). The barrels the half
  pass newly finds are less steady: shown jumps +11, +10, +8 on the three bases, all but one on the new barrels.
- **The tins:** no check from the brief separates them. What does is that they are whole stripes (0.80, 0.89 W) and
  the half pass is only for stripes seen in part. That is a rule about the stripe, not about tins.

## What `x_pass_mean` really did (look first)

`x_pass_mean` averaged the stripe's strength over the passing columns only. As one switch it did three things:

1. it took stripes seen in part (what was wanted);
2. it re-ranked every stage 11 candidate, so a different one of two overlapping candidates won. This is where its
   4 lost barrels and its wrong-color box came from;
3. it let whole stripes just under stage 11's floor (1.12 to 1.15) through.

On R1, 16 of its 26 new false boxes were stage 12's: stage 12 learns colors from every found box, and a new stage 11
box made it paint the bathroom wall.

The 24 barrels it gained on today, by kind: cut by the frame side 8, hidden at one side by a thing 6, a stripe that
passes on one side only because the other side is dark or glares 6, whole width just under the floor 4.
Pictures: `results/2026-12-09_r4_half/look_P_clean/`, `look_P_noise/` (git-ignored; `sheet.py` makes them).

## The half pass (`contrast.half_pass`, switch `ContrastConfig.x_half`)

Run after stage 11 (and in a stack after the frame-edge rule and stage 12, so stage 12 never learns from its boxes):

1. candidates whose strength over their passing columns is at least 1.15, whose strength over the whole window is
   under 1.15 (stage 11 did not take them), and whose stripe point is in no found box and no stage 11 candidate's box;
2. the structure checks (below);
3. stage 11's own two checks (reddish orange part, the barrel ends where its row says) and its paint;
4. stages 1 to 10 once more on the painted mask; per candidate at most one box: its color, holding its stripe point,
   on no box found so far, the one nearest the candidate's predicted box.

It only adds: on 261 frames x 7 runs x 3 bases, the version's boxes minus the half boxes are the base's boxes.

## The checks of the brief, measured

Counted on every box the half pass adds with no check (`whatif.py`; today, clean frames / sum over 6 noise seeds):

| check | barrels kept | lozenges | tins | jar | pin |
|---|---|---|---|---|---|
| none | 20 / 106 | 1 / 6 | 1 / 8 | 4 / 13 | 0 / 2 |
| passing columns are one unbroken run | 18 / 94 | 1 / 6 | 1 / 6 | 0 / 3 | 0 / 0 |
| stripe run at most 1 W | 20 / 106 | 0 / 0 | 1 / 8 | 4 / 13 | 0 / 2 |
| the color step sees the body above or below (10 %) | 12 / 60 | 0 / 0 | 0 / 3 | 0 / 3 | 0 / 2 |
| a reason for the hidden part at one end | 17 / 90 | 1 / 6 | 1 / 8 | 1 / 4 | 0 / 2 |
| **stripe run under 0.7 W (seen in part)** | **16 / 87** | **0 / 0** | **0 / 0** | 4 / 13 | 0 / 2 |

What the pictures said about each:

- *"Starts at one end of the window":* wrong. Stage 11 moves every candidate to the middle of its run, so a real
  half-hidden stripe sits in the middle of its window.
- *"One unbroken run":* true for barrels except two on the black table in glare. It drops most jar boxes and the
  pin. It does not touch the tins or the lozenges (their run is one piece).
- *"The hidden part has a reason":* does not work. The barrel behind the Vaseline tin has no reason the photo shows
  (the tin's side reads like the floor), and dark or glaring columns give a reason almost everywhere.
- *"The body bands hold the fixed body color":* drops every false box on the clean frames, but also 8 of 20
  barrels. Under a lamp a blue barrel's body is not the fixed blue at all; only its orange stripe is seen.
- *"After painting, the box's rule and its outline must fit":* true and false boxes come from the same rules
  (`body_span`, `whole_stripe`, `hidden_side`, `centred`), and the body's edge at the box sides reads the same on
  both (0.01 to 0.47 d). Not built. Kept from it: the box must hold its candidate's stripe point, one box each.

**Why "seen in part" works.** The run widths of the boxes on barrels fall in two groups with nothing between:
0.27 to 0.59 W (a stripe seen in part: 16 of 20) and 0.76 to 0.83 W (a whole stripe a little under the floor:
4 of 20, all on the wood desk). The lozenges (1.13 W) and the tins (0.80, 0.89 W) are whole stripes. A whole stripe
that fails the floor is stage 11's own question: its floor 1.15 was set on 2026-11-27 against the jar (1.09); the
lozenges read 1.13. So the half pass leaves whole stripes alone. The 4 wood-desk barrels are the price.

## Results (each version against its own base; 219 placements, 261 train frames)

| version | clean | found | gained / lost | boxes off a barrel | clean-empty | cluttered-empty | noise seeds: change min / mean / max | noise verdicts | gate |
|---|---|---|---|---|---|---|---|---|---|
| `today_H0` (no check) | NO CLEAR DIFF. | 168.08 -> 173.61 (+5.53) | 20 / 0 | 3.02 -> 5.82 | 0 | 0 -> 2.4 | +3.06 / +5.08 / +6.31 | 2 PASS, 4 NCD | PASS |
| `today_HW` | NO CLEAR DIFF. | +5.53 | 20 / 0 | 3.02 -> 4.82 | 0 | 0 -> 1.4 | +3.06 / +5.08 / +6.31 | 2 PASS, 4 NCD | PASS |
| **`today_HP`** | NO CLEAR DIFF. | **168.08 -> 173.16 (+5.08)** | **16 / 0** | 3.02 -> 3.82 | 0 | 0 -> 0.4 | +2.72 / +4.72 / +5.97 | 2 PASS, 4 NCD | PASS |
| `today_HPR` | NO CLEAR DIFF. | +3.08 | 14 / 0 | 3.02 -> 3.02 | 0 | 0 -> 0 | +2.22 / +3.47 / +4.97 | 6 NCD | PASS |
| `today_HPB` | NO CLEAR DIFF. | +2.83 | 10 / 0 | 3.02 -> 3.02 | 0 | 0 -> 0 | +1.47 / +2.80 / +3.97 | 6 NCD | PASS |
| `R1_H0` | NO CLEAR DIFF. | 177.67 -> 182.11 (+4.44) | 14 / 0 | 3.72 -> 6.32 | 0 | 0 -> 2.4 | +1.83 / +3.68 / +5.33 | 6 NCD | PASS |
| **`R1_HP`** | NO CLEAR DIFF. | **177.67 -> 181.67 (+4.00)** | **10 / 0** | 3.72 -> 4.32 | 0 | 0 -> 0.4 | +1.50 / +3.33 / +5.00 | 6 NCD | PASS |
| `R1_HPR` | NO CLEAR DIFF. | +2.00 | 8 / 0 | 3.72 -> 3.72 | 0 | 0 -> 0 | +1.25 / +2.33 / +4.00 | 6 NCD | PASS |
| `R1_HPB` | NO CLEAR DIFF. | +2.50 | 7 / 0 | 3.72 -> 3.72 | 0 | 0 -> 0 | +1.00 / +2.17 / +3.50 | 6 NCD | PASS |
| `N10S1_H0` | NO CLEAR DIFF. | 189.17 -> 190.89 (+1.72) | 8 / 0 | 2.72 -> 5.52 | 0 | 0.45 -> 2.85 | +1.25 / +2.12 / +4.36 | 6 NCD | **FAIL** (glass: boxes off a barrel 0.6 -> 2.8) |
| `N10S1_HW` | NO CLEAR DIFF. | +1.72 | 8 / 0 | 2.72 -> 4.52 | 0 | 0.45 -> 1.85 | same | 6 NCD | **FAIL** (glass) |
| **`N10S1_HP`** | NO CLEAR DIFF. | **189.17 -> 190.67 (+1.50)** | **6 / 0** | 2.72 -> 3.52 | 0 | 0.45 -> 0.85 | +1.25 / +2.08 / +4.25 | 6 NCD | PASS |
| `N10S1_HPR` | NO CLEAR DIFF. | +1.50 | 6 / 0 | 2.72 -> 2.72 | 0 | 0.45 -> 0.45 | +1.25 / +1.62 / +3.25 | 6 NCD | PASS |
| `N10S1_HPB` | NO CLEAR DIFF. | +1.25 | 5 / 0 | 2.72 -> 2.92 | 0 | 0.45 -> 0.45 | +1.00 / +1.83 / +4.00 | 6 NCD | PASS |

Margins: found better above +5.70, worse below -4.75; boxes off a barrel worse above +6.17. The gate is always
against today's stored baseline. Leave one place out (`lopo.py`; the number re-picked per held-out place from the
run widths of the other places, no labels): 0.675 at nine places, 0.694 (N10S1: 0.667) without the wood desk.
Results: today +5.1, R1 +4.0, N10S1 +1.5, all NO CLEAR DIFFERENCE, the same barrels.

**Where the stray boxes are.** For `HP`, on the clean frames, boxes off a barrel change at one place only: the glass
table (the jar), per frame on nothing 3 -> 7 (today), 4 -> 7 (R1), 5 -> 9 (N10S1). Every other place is unchanged.

**False boxes of `HP` by kind** (clean frames; sum over noise seeds 1 to 6):

| base | jar (accepted) | tins | lozenges | pin beside a found barrel | anything else | clean empty |
|---|---|---|---|---|---|---|
| today | 4; 13 | 0; 0 | 0; 0 | 0; 2 | 0; 0 | 0 |
| R1 | 3; 11 | 0; 0 | 0; 0 | 0; 2 | 0; 0 | 0 |
| N10S1 | 4; 16 | 0; 1 | 0; 0 | 0; 2 | 0; 0 | 0 |

The pin (`campus_light_clutter_02`, seeds 1 and 5): an orange-by-contrast band on the purple marker pin next to a
found blue barrel; the box covers the pin and the barrel's left half. The tin (`lampwarm6_bathtile_clutter_01`,
N10S1, seed 3): a 17 x 21 px box on the Vaseline tin's printing. `HPR` (one unbroken run) drops both, and all but
3 of the jar boxes, at the cost of 2 more barrels.

**Flicker on still frames** (11 runs a frame, brightness 1 left out):

| version | flickering / ever found | share | edges moving over 10 % | shown on/off | shown jumps | found, mean of 11 | off a barrel, mean | clean-empty |
|---|---|---|---|---|---|---|---|---|
| `today` | 60 / 391 | 15.3 % | 103 | 17 | 89 | 367.9 | 16.7 | 0 |
| `today_HP` | 67 / 408 | 16.4 % | 114 | 17 | 100 | 382.6 | 19.2 | 0 |
| `R1` | 45 / 406 | 11.1 % | 70 | 23 | 51 | 386.1 | 21.3 | 0 |
| `R1_HP` | 51 / 417 | 12.2 % | 76 | 19 | 61 | 395.0 | 23.5 | 0 |
| `N10S1` | 60 / 433 | 13.9 % | 98 | 31 | 57 | 411.1 | 17.6 | 0 |
| `N10S1_HP` | 61 / 439 | 13.9 % | 101 | 28 | 65 | 418.0 | 20.3 | 0 |

Split by barrel: every added jump, every added flickering barrel and every new "ever found" barrel is one the half
pass newly finds (today: jumps 1 -> 12 on those, 88 -> 88 on all others; R1 0 -> 10 and 51 -> 51; N10S1 0 -> 7
and 57 -> 58). So the half pass makes almost nothing that worked before less steady, but its own boxes jump more than the
others. Likely cause (not traced): they are placed from a partly seen stripe (`hidden_side`, `centred`,
`body_span`), and which rule wins changes with the noise.

## Against the plan's conditions (`PREREG.md`, Part 2) for `HP`

| condition | today | R1 | N10S1 |
|---|---|---|---|
| 1 clean: not FAIL, no barrel lost, no clean-empty box | yes | yes | yes |
| 2 noise: no FAIL, no clean-empty box | yes | yes | yes |
| 3 gate PASS | yes | yes | yes |
| 4 clean: every box off a barrel is on the jar | yes | yes | yes |
| 5 noise: the same, others named | pin x2 | pin x2 | pin x2, tin x1 |
| 6 flicker: shown on/off and jumps not above the base | on/off yes; jumps no (+11) | on/off yes; jumps no (+10) | on/off yes; jumps no (+8) |
| worth adopting on found alone (clean PASS) | no (+5.08) | no | no |

## Dave's two frames (diagnosis only)

The half pass adds nothing on either frame, on any base (`dave.py`): it finds no half candidate there at all. So it neither
fixes nor breaks the two-barrel frame.

## Numbers and where they come from

- **0.7 W** (`x_half_part`): chosen by me, in-sample, in the empty gap 0.59 to 0.76 of the run widths. Judged
  leaving one place out as well: the same picks (0.67 to 0.69) and the same result.
- **1.0** (one unbroken run, `x_half_run`) and **1.0 W** (`x_half_wmax`): not fitted (a stripe is one piece and not
  wider than its barrel).
- **0.1** (`x_half_body`): the detector's own `body_min`, not fitted.
- Every other number is stage 11's own (window 0.8 W, share 0.5, margin 0.5, floor 1.15, its two checks, its paint).
- `kinds.json` (what each false box is on) was written by me from the pictures.

## What I recommend

1. **Do not adopt the half pass now.** On every base it is NO CLEAR DIFFERENCE, clean and under noise. On today it
   misses the margin by 0.6 placements; on R1 and N10S1 the barrels it would find are mostly found already (the
   frame-edge rule, the wider colors).
2. **If Tanush wants it anyway** (it is safe on the clean frames, and the jar is accepted), take `HP` on top of R1
   (`R1_HP`): +4.0, no loss, gate PASS, only jar boxes clean. Take `HPR` instead if the pin box under noise is not
   acceptable: +2.0, no box off a barrel added at all on the clean frames.
3. **What would make it worth it:** steadier boxes for the barrels it finds (their side is a guess; R2's work on
   hard switches applies here), and the 4 whole stripes just under the floor on the wood desk, which are stage 11's
   own question, not the half pass's.
4. **The tins:** I found no general check that tells a tin from a barrel when both show a whole stripe. The rule
   that keeps them out here is "the half pass is only for a stripe seen in part". A tin seen in part would get
   through (the Vaseline tin did once under noise). The shape checks of `wip/exp-shape-checks` are the next try.

## Cautions

- Everything was shaped on the train frames; the test look is the honest check.
- The half pass sits after stage 12 in a stack. In `pipeline.detect_frame` (today) it runs inside
  `contrast.add_boxes`, after stage 11.
- `check.py`'s gate called itself for a version without a stack; fixed here the same way as on `wip/exp-r2-mask`
  (commit `5666e94`).

## Files

`PREREG.md` (the plan, three parts, each committed before its runs), `half_look.py`, `collect.py`, `sheet.py`,
`table.py` (looking at `x_pass_mean`), `collect_half.py`, `whatif.py`, `kinds.json`, `sheet_half.py` (looking at the
half pass), `mkspecs.py` + `arms_r4.json` (the versions), `lopo.py`, `run_judged.py`, `summarize.py`, `dave.py`.
Results: `results/2026-12-09_r4_half/` (`summary.md`, `half_*.json`, `collect_*.json`, `lopo_*`, `logs/`) and
`results/versions/<base>_<arm>/`. Code: `src/barrels/contrast.py` section 9 (`half_pass`, `half_candidates`,
`half_checks`, `stripe_run`, `pass_response`) and the `x_half*` fields of `ContrastConfig`; one line in
`experiments/2026-12-02_stack/stack.py` (the half pass after stage 12).
