# R5: image correction, add-only (plan, written before the first judged run; 2026-12-09)

**Asked by:** Tanush, `docs/TODO.md` R5 and `docs/DECISIONS.md` 2026-12-09: "correction is add-only. Today's colors
keep every one of their boxes; the corrected picture may only add a box where no box was found. Find the light where
correction helps and use it only there. The wider windows in patches are judged on top of it."

Train frames only. No test frame is opened. Dave's two frames are not read for any number. Brightness 1
(`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out of scope: the judge still counts it, and every table
also gives the numbers without it.

The correction is unchanged from 2026-12-02 (`corr.exposure_then_half_gray`): one exposure gain so the 99th
percentile of the brightest channel below row 50 reaches 200 (gain between 1 and 4), then half of a gray-world white
balance. No number of the correction is touched here.

## Part 1. Add-only correction

**The mechanism** (`addonly.py`). For a base version X and one frame:

1. X runs on the picture as it is. Its boxes are kept exactly.
2. X runs a second time, on its own, with the corrected picture for the color step (mode K: stage 11, the frame-edge
   rule and stage 12 read the original picture; mode W: they read the corrected picture too).
3. A box of the second run is added only when it is on no kept box (`counting.is_on`: half of the smaller box inside
   the other, color not looked at; the rule stage 11 and stage 12 already use).

**Versions** (all in `experiments/versions/specs`, written by `mkspecs.py`):

| name | what |
|---|---|
| `today`, `R1` | the two bases (existing) |
| `todayK`, `todayW`, `R1K`, `R1W`, `S3F` | references: the correction REPLACES the picture for the color step (K) or everywhere (W). `todayK` and `todayW` are the arms D-K and D-W of 2026-12-02 (173.97 and 175.44 then) |
| `todayA`, `R1A` | add-only, mode K |
| `todayAW`, `R1AW` | add-only, mode W |

Nothing is fitted in part 1: no leave-one-place-out run.

**Hypotheses.**

- H1. Add-only loses no barrel of its base, by construction (lost against its base = 0, on every frame and seed).
- H2. Most of the replace gain survives. The replace versions gain where the base saw nothing, and lose about 10
  barrels where the corrected colors paint a barrel worse. Add-only keeps the first and avoids the second. It gives
  up the barrels where the base has a box that fails the strict rule and the corrected run has a better box.
  Expected: `R1A` within 3 placements of `R1K`, `todayA` within 3 of `todayK`.
- H3. Stray boxes. Add-only cannot remove a stray box of its base, and the replace versions removed some (S3F 2.53
  against today 3.02). So add-only should end with more stray boxes than replace, by 1 to 2. Tanush's worry
  ("correction adds false barrels") is tested by the count of stray boxes the add pass adds, per place, on
  cluttered empty frames and under noise.

**Measured with** `python experiments/versions/check.py NAME --jobs 4` against `today`, and with `--base R1` /
`--base today` against its own base: the pass rule on the clean frames, six noise seeds, the gate, flicker on still
frames. Plus `where.py`: per place, per condition and per frame, barrels gained and stray boxes added by the add
pass (clean and the six seeds).

**The test** (`tests/test_r5_addonly.py`, and `study.py` on every train frame, clean and six seeds): every box of X
is in the output of X + A, unchanged; every other box is on no box of X.

**An add-only version passes when all of these hold:**

1. the test above, on every frame and seed (hard);
2. no box on a clean empty frame in any run (clean, six seeds, the eleven flicker runs);
3. against `today`: clean PASS; no noise seed FAIL; the gate PASS;
4. against its own base: clean not FAIL and no noise seed FAIL (PASS = the add pass is worth its cost; NO CLEAR
   DIFFERENCE = it is harmless but not shown to help);
5. flicker on still frames, brightness 1 left out: the share of flickering barrels, shown on/off and shown jumps not
   above `today`'s (R1's own rule). Reported against the base as well.

**K or W** (rule fixed now): of the two add-only modes that pass 1 and 2, the one with fewer stray boxes (mean of the
clean run and the six seeds). If they are within 0.25 of each other, the one with more found (mean of the six seeds).

**What "the gain survives" means in the report:** found of X + A minus found of X, as a share of found of the
replace version minus found of X, on the clean frames and as the mean of the six seeds; and the same for stray
boxes (added by the add pass against added or removed by replacing).

## Part 1b. A control and two ablations (added 2026-12-09, before any judged run)

Added after the first diagnosis on the clean frames only (`where.py R1 R1A --seeds 0-0`, no verdict; the memo was
filled for the clean frames, no check.py run yet). What it showed: the add pass gains 4 barrels on the black table in
daylight, where the correction changes almost nothing (gain 1.00, color cast 1.02 to 1.05). The noise floor of
2026-12-01 already says that re-shooting a photo with camera noise finds 0.2 to 5.7 barrels MORE. An add-only pass is
a second look, and two looks find more than one whatever the second look is. So part of the add-only gain may not be
the correction at all.

| name | what |
|---|---|
| `todayA0`, `R1A0` | THE CONTROL: X + an add-only pass of X itself on the same picture shot again (one gain from 0.97 to 1.03, Gaussian noise sigma 2: the judge's photo noise, seeded by the picture). No correction |
| `todayAex`, `R1Aex` | X + an add-only pass on the picture with the exposure gain only |
| `todayAgw`, `R1Agw` | X + an add-only pass on the picture with the half gray world only |

The two ablations run the whole pass on the altered picture, so they compare with mode W (`XAW`), not with mode K.

**Hypotheses.** H4: the control gains something (1 to 5 placements) and adds few stray boxes. H5: in the light that
is in scope, the half gray world carries the gain (the exposure gain is 1.00 on most frames in scope); the exposure
gain matters at brightness 1 and on the dark ottoman only.

**How it is used.** The gain of the correction that counts is the gain of X + A above the control X + A0, not above
X. An add-only correction "is worth its second pass" only when, against the control as the base
(`check.py XA --base XA0`), it is not FAIL and its found is higher on the clean run and on the mean of the six
seeds. If the control is as good as the correction, that is the finding, said plainly: what helps is a second look,
not the correction, and the cheaper and more general fix lies in the thresholds, not in the light.

## Part 3. The barrel-sized color patches on top (the C10 setting of 2026-12-04, unchanged)

Wider windows (orange hue up to 20, blue hue down to 95, blue S down to 60) accepted only inside a solid patch the
size of a barrel (link 10 px, fill 0.4, nothing below the lowest core pixel). No number is changed here. Forms, for
X = `today` and X = `R1`, the correction in the mode part 1 picks (the names below are written for K):

| name | form |
|---|---|
| `XAP_a` | (a) patches only in the add pass, on the corrected picture: X + add[corrected + patches] |
| `XAP_b` | (b) patches also on the original picture as their own add pass: X + add[patches] + add[corrected + patches] |
| `XAP_b0` | (b, split) X + add[corrected] + add[patches on the original]: correction and patches never in one pass |
| `XAP_c` | (c) patches in the base pass, not add-only: (X with patches) + add[corrected + patches] |
| `XP`, `XKP` | references: patches replacing the color step, without and with the correction replacing too |

Forms (a), (b), (b0) keep every box of X (the test applies). Form (c) keeps every box of X-with-patches, not of X.

**Hypothesis.** On 2026-12-04 the patches gave +6 on top of the replace correction and +2.4 without. Most of the
patch gain needs the corrected picture, so (a) should carry most of it. (b) adds what the patches find on the
original picture (about +2) and its stray boxes. (c) can lose barrels of X (the patches change the base's masks).

**Safest** (rule fixed now): among the forms with no box on a clean empty frame in any run, the one whose add passes
add the fewest stray boxes (mean of clean and six seeds, against X), cluttered-empty boxes reported beside it. A
form is recommended only if, against X + A, it is not FAIL on the clean run or any seed, and its stray boxes (same
mean) are not more than 1.0 above X + A's. Otherwise the answer is "the patches are not safe on top of add-only
yet", said plainly.

## Part 2. Where correction helps (the plan for the rule is added below BEFORE its first judged run)

First a diagnosis only (`where.py`, no verdict): per frame the two numbers the correction itself computes from the
picture (the exposure gain; the size of the color cast the half gray world removes) beside the barrels gained and
the stray boxes added by the add pass. Then the rule, its one number, how the number is chosen and the
leave-one-place-out judge are written in the section "Part 2, the rule" below and committed before that judge runs.

### Part 2, the rule (added 2026-12-09, after the diagnosis and before any judged run of the rule)

**What the diagnosis showed** (`where_R1A.md`, `where_todayA.md`; clean run and six seeds; per frame counts; seen
before this section was written, so the rule below is shaped on the train frames and says so):

- The exposure gain is under 1.05 on 194 of the 231 frames in scope. Where it is 1.05 or more (the ottoman, part of
  the lamp-3 wood desk) the add pass gains 3 barrels of its 16 on the clean run.
- The gain sits where the light has a color: the lamp-lit wood desk (cast 1.3 to 2.0) carries 11 of the 17 barrels
  gained on the clean run and 15.5 of 20 as the mean of the seeds.
- The stray boxes the add pass adds are at the glass table (cast 1.03 to 1.12; the jar, the blue tube), the
  bathroom (cast 1.2 to 2.1; the tile floor, the jar) and the pink book at the wood desk (cast 1.8, 2.0).
- So no number of the light separates the wood desk (helps) from the bathroom (stray boxes only): both have a
  strong cast. A cast rule can only switch the pass off where the light has no color: the glass table, the black
  table in daylight, the white tables.

**The rule.** The add pass runs only when `cast >= C`. `cast` is what the half gray world would do to this picture:
the largest of its three channel gains over the smallest, read after the exposure gain (1 = the mean color is gray).
It is computed from the picture alone, by the correction's own arithmetic (`addonly.light`). One number, C.

**The physical reason.** The fixed color windows were fit in daylight. A colored light moves hue and saturation out
of them, and the half gray world moves them part of the way back. Where the light has no color the correction
changes no pixel by more than a few percent, and a second pass on such a picture is only a second look.

**A second candidate, reported only:** the same with the exposure gain (`gain >= G`, "the picture is dark"). The
diagnosis says it cannot carry the gain in scope.

**How C is chosen** (`lit_fit.py`): from the grid 1.0 (always), 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5, never; the
C with the most (found minus stray boxes), in the judge's units, as the mean of the clean run and the six seeds, on
the frames it is fitted on; ties go to the larger C. Expected in-sample: 1.15 or 1.2 (the knee of the table: 15.3 of
17.7 barrels kept, stray boxes added 7.5 to 3.7, noise means in scope).

**Judged leave one place out:** `tools/judge.py --cand-fit lit_fit.py:fit__X__XA__cast`, against X
(`--base-callable fns.py:X`) and against today, for X = `R1` and X = `today`. C is fitted on the other nine places
and applied to the held-out place. The in-sample C is reported separately and registered as `XA_lit` (then
`check.py`: six seeds, gate, flicker); its number is in-sample and the table says so. `lit_fit.py` also prints the
held-out composition on each of the six seeds (not a verdict; the same counting).

**The rule passes when, held out:** it is not FAIL against X and against today, there is no box on a clean empty
frame, and it is worth having over "always": it keeps at least 80 % of the found gain of X + A over X (clean run and
mean of the seeds) and its stray boxes are at least 1.0 lower than X + A's (clean run or mean of the seeds). If most
folds pick 1.0 (always) or the stray boxes do not drop, the finding is "there is no light rule on these frames",
said plainly.

## Part 4. Cost

`timing.py`: every version on the same frames in the same process, one frame after the other, the memo off; reported
as ms per frame and as a multiple of `today` in the same run (other agents share the laptop). A profile of where the
time goes for `R1A`. Whether stage 11's photo-only work (the contrast response, the features, the candidates, the
frame-edge response) can be shared between the two passes of mode K without changing a box: measured if cheap,
otherwise noted.

## Not part of R5

Close-up yield and the two-color close-up (Tanush decides later). No new data. No learned model. No change to the
correction's own numbers, to the patch numbers, or to any detector number.

## A note on how the runs are made cheap

The detector is a pure function of (version spec, picture). `addonly.py` can keep each (spec, picture) result on
disk (`R5_MEMO`, off by default) so that the clean judge, the six seeds, the gate, the flicker runs and every add-only
combination of the same passes read the same stored boxes. The test checks that the memo changes no box. Timing
runs with the memo off.
