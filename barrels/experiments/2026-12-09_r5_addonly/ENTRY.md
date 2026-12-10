# R5: image correction, add-only (2026-12-09), branch `wip/exp-r5-addonly`

Asked by Tanush (TODO R5, DECISIONS 2026-12-09): correction may only ADD boxes. Today's colors keep every box. Find
the light where correction helps and use it only there. Judge the wider color windows in barrel-sized patches on top.

Plan: `PREREG.md`, committed in four steps before each judged run (d85859d parts 1, 3, 4; e7017fc the control and the
two halves; 7a461be the light rule). Train frames only. No test frame was opened. No new data. Dave's two frames were
looked at once, for diagnosis only. Nothing is merged. `pipeline.detect_frame` is unchanged (check.py asserts it).
Tests: `tests/test_r5_addonly.py` (12) plus the whole suite.

## How it works (plain English)

One frame goes through the detector twice.

1. **The base pass.** The base version (`today` or `R1`) runs on the photo as it is. Every box it draws is kept,
   exactly: not moved, not removed, not recolored.
2. **The add pass.** The same version runs again, on its own, but its color step reads the corrected photo (the
   correction of 2026-12-02: brighten so the brightest pixels reach 200, then half of a gray-world white balance).
   Stage 11, the frame-edge rule and stage 12 still read the original photo (mode K). In mode W they read the
   corrected photo too.
3. **Merge.** A box of the add pass is added only when it is on no kept box. "On" is the rule stage 11 and stage 12
   already use: half of the smaller box lies inside the other. Color is not looked at, so the add pass can never put
   a second box, of either color, on a barrel the base already boxed.

So a barrel the base finds can never be lost or moved (checked: all 1827 runs, 261 frames times 7, for R1A and
todayA, `where_*.md`). The price: every stray box of the base stays, and the add pass can add its own.

Code: `addonly.py` (the merge, the light numbers, an optional disk memo for the experiment), one hook in
`experiments/2026-12-04_color/arms.py` (`_r5`, does nothing for a spec without `"addonly"`), specs written by
`mkspecs.py`. One small fix in `experiments/versions/check.py`: the gate patched `pl.detect_frame` and a version that
itself calls `pl.detect_frame` (anything built on `today`) recursed forever; now the inner call gets the original.

## Part 1. Add-only against replace

Found = strict, per placement, of 219. Stray = boxes not on their barrel, per arrangement. "Seeds" = mean of the six
photo-noise seeds. Clean-empty = boxes on clean empty frames over the clean run and the six seeds.

| version | what | found | vs today | vs its base | gained / lost vs today | stray clean | stray seeds | found seeds | verdict vs today: clean; seeds | clean-empty |
|---|---|---|---|---|---|---|---|---|---|---|
| today | | 168.08 | | | | 3.02 | 5.17 | 171.82 | | 0 |
| todayK | correction replaces, mode K | 173.97 | +5.89 | +5.89 | 33 / 14 | 1.63 | 4.17 | 175.56 | PASS; 2 P, 4 n | 0 |
| todayW | correction replaces, mode W | 175.44 | +7.37 | +7.37 | 41 / 15 | 3.63 | 5.14 | 176.09 | PASS; 2 P, 3 n, **1 F** | 0 |
| **todayA** | add-only, mode K | 173.33 | +5.25 | +5.25 | 17 / **0** | 3.69 | 7.33 | 175.72 | n; 6 n | 0 |
| todayAW | add-only, mode W | 174.80 | +6.72 | +6.72 | 24 / 0 | 5.69 | 8.80 | 177.19 | PASS; 3 P, 3 n | 0 |
| R1 | the liked package | 177.67 | +9.59 | | 23 / 1 | 3.72 | 6.21 | 178.72 | PASS; 5 P, 1 n | 0 |
| R1K (= S3F's color step on R1) | correction replaces, K | 182.89 | +14.81 | +5.22 | 47 / 10 | **2.53** | 5.21 | 183.33 | PASS; 6 P | 0 |
| R1W | correction replaces, W | 184.47 | +16.39 | +6.81 | 56 / 11 | 4.64 | 6.18 | 183.76 | PASS; 6 P | 0 |
| **R1A** | add-only, mode K | 183.39 | +15.31 | +5.72 | 40 / 1 | 5.09 | 8.88 | 183.32 | PASS; 6 P | 0 |
| R1AW | add-only, mode W | 184.86 | +16.78 | +7.19 | 47 / 1 | 7.20 | 10.37 | 184.66 | PASS; 5 P, **1 F** (stray) | 0 |

(R1K gives exactly S3F's numbers: 182.89. The one barrel "lost" by R1, R1A, R1AW against today is R1's, not the add
pass's.) Against its own base: R1A PASS clean (+5.72, 17 gained, 0 lost), seeds 2 PASS 4 n (+2.69 to +7.42, mean
+4.60). todayA n clean (+5.25), seeds 6 n (mean +3.90).

**What happened.**

- **The gain survives in full.** R1A over R1: +5.72 clean, +4.60 seeds; replace (R1K) over R1: +5.22, +4.61. todayA
  over today: +5.25 / +3.90; todayK: +5.89 / +3.73. Add-only finds as much as replace (89 to 110 %).
- **Add-only loses nothing.** R1K loses 11 barrels of R1 (box moved off, a pair read as one) and gains 26; R1A loses 0.
- **But add-only has more stray boxes than replace, not fewer.** R1A 5.09 clean / 8.88 seeds; R1K 2.53 / 5.21; R1
  3.72 / 6.21. The reason: replacing the colors also removes stray boxes of the base (warm light pushes a wood or
  tile floor into the orange window; the corrected photo pulls it back out). Add-only keeps all of the base's stray
  boxes and adds its own. Tanush's worry "correction adds false barrels" is real for add-only (+1.4 clean, +2.7
  under noise, all inside the +6.17 margin) and false for replace (-1.2 / -1.0).
- **Mode K over mode W.** The rule fixed in advance: fewer stray boxes wins. K: 5.09 / 8.88; W: 7.20 / 10.37 (W
  adds wrong-color boxes on the brightness-1 wood desk and a box on a blue tube on a cluttered empty frame; R1AW
  fails seed 2 on stray boxes). **K is the pick.**
- **What the add pass adds** (R1A, clean; `where_R1A.md`): 24 boxes, 17 on a barrel, 7 stray: an orange box beside
  the jar on the glass table (2, one on a cluttered empty frame), the bathroom tile floor (2, from stage 12 on the
  add pass), the pink book at the wood desk (2, wrong color on a blue barrel), one second box on the ottoman. No box
  on a clean empty frame in any run.
- **Where it gains:** the lamp-lit wood desk 11 of 17 (clean), the black table in daylight 4, ottoman 1, bathroom 1.
  Five of them are the hand-held blue close-ups at the wood desk.

### The control: is it the correction or just a second look?

The noise floor of 2026-12-01 says that re-shooting a photo finds 0.2 to 5.7 more barrels. An add-only pass is a
second look, so part of its gain could come from looking twice. Control `R1A0`: the add pass sees the same photo
shot again with camera noise, no correction.

| version | add pass sees | found | vs base: clean; seeds mean | stray clean / seeds |
|---|---|---|---|---|
| R1A0 | the photo shot again (control) | 180.50 | +2.83; +1.19 (6 n) | 6.32 / 8.41 |
| R1Aex | exposure gain only | 179.61 | +1.94; +2.02 (6 n) | 4.61 / 7.33 |
| R1Agw | half gray world only | 183.39 | +5.72 (PASS); +4.14 | 5.84 / 9.13 |
| R1A | the whole correction (K) | 183.39 | +5.72 (PASS); +4.60 | 5.09 / 8.88 |
| todayA0 | the photo shot again (control) | 171.66 | +3.58; +0.79 (6 n) | 4.82 / 6.12 |
| todayAex / todayAgw / todayA | | 169.66 / 173.08 / 173.33 | +1.58 / +5.00 / +5.25 | 3.79 / 4.44 / 3.69 clean |

R1A against the control R1A0: +2.89 clean (n), seeds +2.47 to +5.83, mean +3.41 (2 P, 4 n). todayA against todayA0:
+1.67 clean, seeds mean +3.10 (1 P, 5 n). So:

- **About half of the add-only gain on the clean frames is just a second look** (R1A0 gets +2.83 of +5.72). Under
  noise the control keeps little (+1.19), the correction keeps more (+4.60). The correction is worth about +3
  barrels over a second look: real but under the +5.70 margin by itself.
- **The white balance is the half that works.** The half gray world alone gives the whole gain (183.39, the same as
  R1A). Caution: that pass ran whole on the altered photo (like mode W), with more stray boxes (5.84 clean, 9.13
  seeds, 1.2 on cluttered empty frames); a half-gray-only pass in mode K was not tried. The exposure gain alone is no better than the control (R1Aex against R1A0: FAIL on the clean run, -0.89, 6
  lost). In the light that is in scope the exposure gain is 1.00 on most frames; it only matters at brightness 1.

## Part 2. Where does it help, and a rule for when to correct

Two numbers read off the photo alone, by the correction's own arithmetic (`addonly.light`): **gain** (the exposure
gain: 1 = bright enough) and **cast** (how much the half gray world would tilt the colors: the largest of its three
channel gains over the smallest; 1 = no color cast).

| place | gain | cast | barrels gained by R1A (clean / seeds mean) | stray added (clean / seeds mean) |
|---|---|---|---|---|
| wood desk, lamp | 1.90 (brightness 1: 3.6) | 1.40 | 11 / 15.5 | 2 / 0.7 |
| black table, daylight | 1.00 | 1.05 | 4 / 1.8 | 0 / 0 |
| ottoman, lamp | 1.64 | 1.18 | 1 / 0.8 | 1 / 0.5 |
| bathroom tile, lamp | 1.00 | 1.62 | 1 / 1.3 | 2 / 2.7 |
| glass table | 1.00 | 1.08 | 0 / 0 | 2 / 2.8 |
| the five white / gray / pale tables | 1.00 | 1.04 to 1.23 | 0 / 0.5 | 0 / 0.8 |

Correction helps where the light has a color (the warm lamp on the wood desk). But the bathroom has a stronger cast
(1.6, up to 2.1) and gives mostly stray boxes, and the black table gains 4 barrels with almost no cast (1.05). So no
number of the light separates "helps" from "adds stray boxes".

**The rule tried** (planned before its judged run): run the add pass only when cast >= C. C chosen from a grid by
found minus stray boxes, mean of the clean run and six seeds.

- **In-sample, C = 1.0, that is "always"**, for R1A and for todayA. (With brightness 1 left out, todayA picks 1.2;
  R1A still picks 1.0.) The gain rule (gain >= G) also picks "always" in-sample.
- **Leave one place out** (`tools/judge.py --cand-fit lit_fit.py:fit__R1__R1A__cast`): 9 of 10 folds pick 1.0; the
  black-table fold picks 1.2 and so throws away the black table's 4 barrels. Held out: R1A_lit against R1 is
  **NO CLEAR DIFFERENCE** (+1.7, 177.7 -> 179.4; stray 3.7 -> 5.1); against today PASS (+11.3). It keeps 30 % of
  the add pass's gain on the clean run, 60 % under noise, and removes no stray box. todayA's rule held out: n
  against today (+2.1, keeps 41 % / 62 %; 3 of 10 folds pick 1.2).
- **Verdict by the rule written in advance: the light rule fails.** There is no light on these frames where the add
  pass should be off. `R1A_lit` was not registered: its in-sample number is "always", so it would be R1A itself.

Numbers chosen in-sample here: none in R1A or todayA. The cast threshold was chosen in-sample and is reported only
as a failed rule. (The patch numbers C10 and the correction's numbers were chosen in earlier experiments, on these
same train frames.)

## Part 3. The barrel-sized color patches on top (C10, unchanged)

| version | form | found | vs today; seeds mean | vs its add-only base (R1A / todayA): clean; seeds | gained / lost vs base | stray clean / seeds | cluttered-empty clean |
|---|---|---|---|---|---|---|---|
| R1P | patches in R1, no correction (reference) | 183.19 | +15.12; +9.87 | vs R1A: -0.19; **6 F** | 9 / 15 | 3.41 / 6.12 | 0.0 |
| R1KP | correction and patches both replace (reference, = N10S1 minus its close-up pieces) | **189.17** | +21.09; +13.16 | +5.78 PASS; 3 P, 1 n, **2 F** | 21 / 9 | **2.72** / 4.98 | 0.45 |
| R1AP_a | (a) patches only in the corrected add pass | 188.08 | +20.01; +14.19 | +4.69 n; 6 n | 11 / 2 | 5.48 / 8.84 | 0.45 |
| R1AP_b | (b) (a) plus patches on the original as their own add pass | 188.33 | +20.26; +14.85 | +4.94 n; 6 n | 12 / 2 | 5.23 / 8.89 | 0.45 |
| **R1AP (= b0)** | correction pass without patches, then patches on the original as their own add pass | 186.64 | +18.56; +14.83 | +3.25 n; 1 P, 5 n | 4 / **0** | **5.09** / 8.96 | 0.2 |
| R1AP_c | (c) patches in the base pass, not add-only | 188.06 | +19.98; +13.46 | +4.67 n; 6 n | 17 / 7 | 4.92 / 8.71 | 0.45 |
| todayP | patches in today, no correction | 170.49 | +2.42; -1.50 (**4 F**) | vs todayA: **6 F** | | 2.91 | 0.0 |
| todayAP_a / _b / **todayAP (b0)** / _c | | 173.30 / 174.30 / 174.33 / 174.27 | | -0.03 / +0.97 / +1.00 / +0.94; _c: **4 F** | | 3.83 / 3.83 / 3.69 / 3.72 | 0.45 / 0.45 / 0.2 / 0.45 |

(Forms a and b add the 2 "lost" against R1A because their add pass changes which box lands first on a barrel; no
barrel of R1 is lost by any add-only form.)

- **Safest: b0 (`R1AP`, `todayAP`).** The patches run on the original photo as their own add pass and never meet the
  correction in one pass. On top of R1A it adds 4 barrels (the black table close-ups and the dim ottoman) and **no
  stray box on the clean run** (0.5 per run under noise, `where_R1AP.md`); every box of R1A is kept in all 1827 runs.
  On top of todayA: +1.0, no stray box. By the rule written in advance it is recommended: not FAIL against R1A or
  todayA on any run, stray within 1.0 of R1A's.
- (a) and (b) find 1.5 more but add a stray box (the jar). (c) loses barrels: 7 of R1A's, and on today it FAILs 4
  seeds against todayA. **Patches in the base pass are not safe.**
- **Patches without correction are not safe on `today`** (todayP: 4 seeds FAIL against today), but are fine on R1
  (R1P +5.53 n against R1). The patches lean on stage 12 and the corrected colors.
- **The honest comparison:** R1KP (replace) finds more (189.17) with half the stray boxes (2.72) of R1AP (186.64,
  5.09). Add-only buys "no barrel of the base is ever lost" (R1KP loses 9 of R1A's barrels, wins 21) at the cost of
  about 2.4 more stray boxes per 219 placements.

## Gate, flicker, cost

**Gate** (`report.py --gate`, against the stored baseline of today): **PASS for R1A, todayA, R1AP, todayAP and R1K**
(and R1). No clean empty frame gained a box. Lower inside the margin for R1A and R1AP: glass, bathroom, ottoman,
wood desk and boxes on cluttered empty frames; for todayA and todayAP: glass, ottoman, wood desk, cluttered empty.

**Flicker on still frames** (11 runs a frame: clean + 10 noise seeds; brightness 1 left out; through the live
tracker for "shown"):

| version | flickering barrels / ever found | share | boxes with an edge moving over 10 % | shown on/off | shown jumps | found, mean of 11 runs | stray, mean | stray boxes that blink | clean-empty boxes, 11 runs |
|---|---|---|---|---|---|---|---|---|---|
| today | 60 / 391 | 15.3 % | 103 | 17 | 89 | 367.9 | 16.7 | 22 | 0 |
| R1 | 45 / 406 | 11.1 % | 70 | 23 | 51 | 386.1 | 21.3 | 38 | 0 |
| R1K | 62 / 425 | 14.6 % | 111 | 20 | 65 | 404.5 | 17.6 | 33 | 0 |
| **R1A** | 47 / 424 | 11.1 % | 83 | 19 | 63 | 403.4 | 29.4 | 54 | 0 |
| R1AP | 49 / 427 | 11.5 % | 84 | 22 | 63 | 406.9 | 29.9 | 56 | 0 |
| todayA | 68 / 413 | 16.5 % | 118 | 28 | 99 | 384.4 | 22.0 | 33 | 0 |
| todayAP | 69 / 414 | 16.7 % | 118 | 30 | 99 | 384.7 | 22.5 | 35 | 0 |

By the flicker condition written in advance (share, shown on/off and shown jumps not above today's), **no version
passes**: R1A and R1AP are better than today on share and jumps but above it on shown on/off (19 and 22 against 17;
R1 itself has 23). **todayA and todayAP are worse than today on all three:** the add pass finds barrels that it then
finds only in some runs. Against R1, R1A is a little steadier in on/off (19 against 23) and a little worse in jumps
(63 against 51). Stray boxes that come and go rise most: R1A 54 against R1's 38 and today's 22.

**Cost** (`timing.py`, 29 frames, memo off; the laptop ran at load 150 to 400 with other agents, so read the
multiple of today, roughly): today 1.0, R1 2.5, R1K 3.7, **R1A 7.7**, R1As 5.8, R1AW 6.7, todayA 3.2, R1AP 9.0. An
add-only version costs its base plus a whole second pass (R1A = R1 + R1K), plus a third for R1AP. Where the time
goes in R1A (`profile_R1A.md`, cProfile): stage 12 33 % (24 % its paint), stages 1-10 27 % (3.1 runs a frame), the
contrast response 24 % (computed 4 times a frame), the frame-edge response 9 %, the color step 6 %, the correction 5
%. **Reuse:** the contrast response and the frame-edge response read only the original photo, so in mode K they are
the same in both passes. Computing them once (`R1As`, `"share": true`) gives the same boxes (test) and saved about a
quarter here. Stage 12 and stages 1-10 cannot be shared: they read each pass's own mask. Not optimized further
(R8).

## Dave's two frames (diagnosis only, no number chosen)

Both have no exposure gain (1.00) and a warm cast (1.28, 1.41). Every version, add-only included, gives the same one
orange box as today on each (on the two-barrel frame it is the known orange box on the blue barrel). The add pass
neither fixes nor worsens them.

## Cautions

- Everything is on the train frames that shaped the correction (2026-12-02), the patches (2026-12-04) and stage 12.
- About half of the clean gain of add-only is the second look itself (the control). The correction's own share is
  about +3 barrels, under the found margin.
- The per-frame stray lists name the same traps as before: the jar on the glass table, the bathroom tile, the pink
  book. Add-only cannot remove a trap the base already has.
- The disk memo (`R5_MEMO`) was used for all judged runs except timing; the test checks it changes no box.
- `check.py` was changed (the gate recursion); other agents use it.

## Recommendation

1. **If correction is adopted, add-only R1A (mode K) is the safe form of it:** +15.3 against today, +5.7 against R1,
   PASS on all six seeds against today, no barrel of R1 ever lost, gate PASS. Its cost is stray boxes (3.7 -> 5.1;
   under noise 6.2 -> 8.9; blinking stray boxes 38 -> 54) and twice R1's time. It fails the flicker condition on
   shown on/off (19 against today's 17), as R1 does (23). On `today` add-only is not worth it: todayA is NO CLEAR
   DIFFERENCE on every run and flickers more than today.
2. **Next to try: the white-balance half only, in mode K.** The exposure gain adds nothing in scope; the half gray
   world alone (whole pass) found the same barrels. A simpler add pass, not yet judged in mode K.
3. **No light rule.** Correct every frame (in the add pass). The one rule with a physical reason (cast) does not
   hold up held out.
4. **Patches on top: form b0 (`R1AP`).** +3.3 over R1A, no stray box added on clean frames. Never patches in the
   base pass.
5. **Tell Tanush plainly:** replacing the colors (R1KP) is better on both counts than add-only (more found, fewer
   stray boxes); add-only's only advantage is the guarantee that no barrel of the base is lost or moved. And about
   half of what add-only finds, a second look with no correction would find too.
