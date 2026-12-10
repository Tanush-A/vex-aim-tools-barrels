# R3: cut a barrel out of a bigger blob by its stripe (2026-12-09), branch `wip/exp-r3-cutout`

Tanush, `TODO.md` R3: "stripe position and width → the barrel's outline → check it fits. Meant to fix touching
same-color pairs and the patch rule refusing barrels that touch their own color."

Train frames only. No test frame was opened. Dave's two frames were looked at to diagnose; no number was chosen on
them. Brightness 1 is left out of every count below unless a line says "all 261 frames". Nothing is merged. The new
switch is off by default (`DetConfig.x_cuts = ()`; a version has the cutout only with `"cutout"` in its spec).
The plan was committed before the first judged run (`PREREG.md`, commit `e188f5e`).

Tools in this folder: `look.py` (zoomed pictures), `refused.py`, `ceiling.py` (the look phase); `cutout.py` (the
mechanism); `make_specs.py`, `run_check.py` (check.py's own functions, several bases in one pass), `collect.py`,
`by_scene.py`, `touch.py` (the judging). Pictures: `results/2026-12-09_r3_cutout/look1`, `look2`, `look3`, `dave`, `dave2`.

## 1. Looking first

Each picture has four panels: the photo with boxes; the color step (strong = today's windows, pale = wider windows
accepted, dark = wider windows refused or not used); the mask after stage 11 with the stripes stage 2 found (green);
the stage-11 score (blue = a band bluer than above and below, red = redder).

**The four named touching frames.**

| frame | what the pictures show | what a stripe-first cut would need | is it there? |
|---|---|---|---|
| `lampmid3_ottoman_touch_01` (0 of 3, every version) | almost black. A quarter to a half of each barrel's pixels are brighter than 25. A few orange specks | a stripe | no. No stripe in the colors, even the wide ones. The contrast score is at most 0.09 on the three (floor 1.15). No stripe rule can reach it |
| `lampwarm6_ottoman_touch_01` (1 of 3) | the two blue barrels: lids in specks, orange stripes half painted, lower body not painted | a stripe with body above and below | not for the two blue barrels. The contrast score shows a red band on each, strength 0.98 and 1.04, under the floor of 1.15. The orange barrel reads 1.26 and is found |
| `lampmid6_ottoman_touch_01` (2 of 3) | the stripes of the two blue barrels are specks. Stage 2 joins specks of both into one stripe at columns 248 to 318. The true boundary is at 262 | a stripe per barrel | yes. Stage 11 sees all three stripes (1.27, 1.37, 1.76). The left barrel is painted by stage 11, and the second run joins the same specks again |
| `lampmid3_wood_touch_02` (N10S1: boxes wrong by eye) | N10S1 paints the two blue stripes in specks. The patch rule refuses the rest: the two stripes together are two barrels wide. Specks of both become one stripe 1.16 W wide. Boxes at 179..258 and 206..284 for barrels at 170..232 and 230..289 | the two stripes apart | yes. Two contrast candidates, well centred. Their points lie inside the wrong boxes, so stage 11 leaves them alone |

**The patch rule** (`refused.py N10S1`). 182 of 474 true barrels have refused wider-color pixels on at least a tenth
of their box: wood desk 100, ottoman 36, bathroom 25, black table 14, elsewhere 7. Three kinds, by eye:

| kind | example | what is refused |
|---|---|---|
| an orange barrel on the wood desk | `lampwarm3_wood_clutter_01`, `lampwarm3_wood_core_01` | the barrel's lit orange (hue 14 to 20) joins the desk into one patch as big as the desk |
| two touching barrels of one color | `lampmid3_wood_touch_02`, `lampcool6_ottoman_touch_01` | the joined stripes are two barrels wide |
| a barrel on the black ottoman or black table with a blue haze around it | `lampwarm6_ottoman_core_01`, `window_black_cluster_01` | blue at S 60 paints the table's sheen around the barrel into one big patch |

Do these 182 barrels have a stripe in the photo to cut along, and are they found anyway?

| place | refused barrels | a photo stripe sits on it | found by today | by R1 | by N10S1 |
|---|---|---|---|---|---|
| wood desk | 100 | 69 | 67 | 74 | 79 |
| ottoman | 36 | 22 | 19 | 21 | 22 |
| bathroom | 25 | 23 | 23 | 24 | 23 |
| black table | 14 | 3 | 2 | 6 | 13 |
| elsewhere | 7 | 6 | 7 | 7 | 7 |
| all | 182 | 123 | 118 | 132 | 144 |

Two thirds have a stripe to cut along. Most are found anyway, by stage 11 or stage 12. On the black table in daylight
the stripe mostly does not show by contrast (11 of 14 have no candidate). `lampwarm3_wood_held_01` (a held barrel
filling the frame bottom) has no stripe in view at all.

**The ceiling** (`ceiling.py`, 231 frames, 474 barrels). "A stripe seen in the photo" = a stage-11 candidate that
passes stage 11's two checks.

| | today | R1 | N10S1 |
|---|---|---|---|
| not found (missed or box off), a photo stripe sits on the barrel | 22 | 12 | 8 |
| not found, a candidate there but refused by stage 11's checks | 5 | 3 | 1 |
| not found, no candidate at all | 85 | 75 | 53 |

So a cut anchored on the photo stripe can reach 22, 12 or 8 barrels at the very most, counted per frame. Most misses
have no stripe to anchor on. Of 351 passing candidates, 347 sit on a true barrel of their color, 3 on a barrel of the
other color, 1 on the glass table, none on a clean empty frame. Their predicted boxes sit well: centre error median
0.02 W, 90th percentile 0.14 W. 57 of 58 on touching frames would score as found by themselves.

**Dave's two-barrel frame (diagnosis only).** The orange barrel's stripe reads 0.49 by contrast (floor 1.15): it is
gray. No outline, so nothing here can help it. On today and R1 with the cutout the blue barrel still gets an orange
box. On N10S1 with the cutout it keeps its blue box. The single-barrel frame does not change.

## 2. The mechanism, in plain words (`cutout.py`)

It runs before stages 1 to 10, on every frame. It adds no new evidence. It uses the stripe stage 11 already sees, earlier.

1. **Find the stripes in the photo.** Stage 11's own finder: a band bluer (or redder) than what is right above and
   right below it, over the width its row predicts, and passing stage 11's two checks (the orange part is reddish; the
   barrel ends where its row says). No candidate is skipped, because no box exists yet.
2. **Draw the barrel that stripe must belong to.** The stripe's row gives the distance. The distance gives the
   barrel: W wide, H tall, stripe at its known height, rounded corners (`detector.Outline`). This is the outline.
3. **Check that it fits the colors.** Lay the wide color windows over the outline (no patch rule). Three questions:
   - do more colored pixels agree with the barrel's layout than clash with it? (Stripe color in the body rows clashes.)
   - is there body color in the body rows at all? (`body_min`, 0.1, the detector's own number.)
   - is the stripe one barrel wide? If the stripe through the outline is wider than 1.2 W and goes on past a side of
     the outline, a second outline of the same color must begin there. If not, the outline sits across two barrels
     and is not used.
4. **Part a, colors.** Inside a fitting outline, an unpainted pixel takes its wide-window color where the layout says
   that color belongs: body color in the body rows, either color near the stripe. The patch around the barrel may be
   any size: a desk, a hand, a neighbour. The outline cuts the barrel out of it. Nothing already painted is changed.
5. **Part b, boundaries.** Between two neighbouring fitting outlines of the same color, the middle column between
   their stripe points is a boundary. Stage 2 does not join pieces of stripe across it.

Then the version runs as before: stages 1 to 10 on that mask, stage 11, and the rest.

**Numbers.** None is new. None was fitted here. Reused unchanged: stage 11's numbers; the wide windows of N10S1 (orange
hue to 20, blue hue from 95, blue S from 60; chosen on train frames on 2026-12-04); `body_min` 0.1; `body_width` 1.2;
the edge tolerance (15 %, at least 4 px); gaps of 2 columns; "more agree than clash".

**Shaped on train frames, said plainly.** The third question of step 3 was written after I saw
`window_black_touch_02` in the look phase: its one candidate sits 0.35 W off, across the two barrels, and accepting
colors there split the left barrel's stripe. The question was in the idea as given (the stripe must match the barrel's
width), but that frame is why it is there. It was fixed before any judged run.

## 3. What was judged

Nine versions first, then three more after a bug was found (each written into `PREREG.md` before it was judged).

| version | what it adds to its base |
|---|---|
| `R3_<base>` | the cutout, parts a and b |
| `R3c_<base>` | part a only (colors inside the outline) |
| `R3j_<base>` | part b only (boundaries), first build |
| `R3k_<base>` | part b only, fixed: a boundary only between two ADJACENT outlines (no fitting outline of any color between them), and it holds only for stripes on that body color |

Bases: `today`, `R1`, `N10S1`. Measured with `run_check.py` (check.py's own functions: the pass rule, six noise seeds,
the gate, flicker on still frames). Every version is in `experiments/versions/specs/` and runs by name.

**The bug in `R3j`.** The plan says "between two neighbouring outlines". The code only asked that no third outline of
the SAME color lie between them, and the boundary held for both colors' stripes. So two blue barrels with an orange
barrel between them got a boundary through the orange barrel's stripe. Under noise that made a second box on
`lampmid3_wood_cluster_01` and `lampmid6_wood_cluster_01`. `R3k` is the plan as written. It was the last change.

## 4. Results

**The pass rule, each version against its own base** (219 placements; clean frames; six photo-noise seeds; NCD = NO
CLEAR DIFFERENCE).

| version | clean verdict | found | gained / lost | off a barrel | clean empty | seeds: min / mean / max | seed verdicts | off a barrel, mean of seeds | gate |
|---|---|---|---|---|---|---|---|---|---|
| R3_today | NCD | 168.08 → 167.27 (−0.81) | 10 / 14 | 3.02 → 3.02 | 0 | −1.01 / +0.49 / +1.33 | 6 NCD | 5.17 → 5.17 | PASS |
| R3_R1 | NCD | 177.67 → 177.42 (−0.25) | 10 / 11 | 3.72 → 3.22 | 0 | −0.78 / +0.25 / +2.61 | 6 NCD | 6.21 → 6.13 | PASS |
| R3_N10S1 | NCD | 189.17 → 188.39 (−0.78) | 5 / 4 | 2.72 → 3.37 | 0 | −1.00 / +0.32 / +1.61 | 6 NCD | 5.65 → 6.21 | PASS |
| R3c_today | NCD | −0.81 | 10 / 14 | 3.02 → 3.02 | 0 | −1.01 / +0.34 / +1.33 | 6 NCD | 5.17 → 5.29 | |
| R3c_R1 | NCD | −0.25 | 10 / 11 | 3.72 → 3.22 | 0 | −0.81 / +0.14 / +2.61 | 6 NCD | 6.21 → 6.17 | |
| R3c_N10S1 | NCD | −0.78 | 5 / 4 | 2.72 → 3.62 | 0 | −1.11 / +0.30 / +1.61 | 6 NCD | 5.65 → 6.29 | |
| R3j_today | NCD | +0.72 | 4 / 0 | 3.02 → 3.02 | 0 | −0.25 / +0.25 / +0.47 | 6 NCD | 5.17 → 5.13 | PASS |
| R3j_R1 | NCD | +0.47 | 3 / 0 | 3.72 → 3.72 | 0 | −0.25 / +0.13 / +0.47 | 6 NCD | 6.21 → 6.25 | PASS |
| R3j_N10S1 | NCD | +0.25 | 1 / 0 | 2.72 → 2.72 | 0 | 0.00 / +0.24 / +0.61 | 6 NCD | 5.65 → 5.66 | PASS |
| **R3k_today** | NCD | **168.08 → 168.80 (+0.72)** | **4 / 0** | 3.02 → 3.02 | 0 | 0.00 / +0.21 / +0.47 | 6 NCD | 5.17 → 5.17 | PASS |
| **R3k_R1** | NCD | **177.67 → 178.14 (+0.47)** | **3 / 0** | 3.72 → 3.72 | 0 | 0.00 / +0.21 / +0.47 | 6 NCD | 6.21 → 6.29 | PASS |
| **R3k_N10S1** | NCD | **189.17 → 189.42 (+0.25)** | **1 / 0** | 2.72 → 2.72 | 0 | 0.00 / +0.23 / +0.61 | 6 NCD | 5.65 → 5.65 | PASS |

Against `today`: R3k_R1 PASS +10.06 (26 gained / 1 lost; seeds +5.54 to +10.71, five PASS, one NCD); R3k_N10S1 PASS
+21.34 (58 / 6; all six seeds PASS, +9.76 to +20.07). Their bases alone: R1 +9.59, N10S1 +21.09.

No version puts a box on a clean empty frame, clean or under any seed. Every gate passes; the places "lower inside
the margin" are the same as for the bases (glass and bathroom for R1; glass, bathroom, ottoman and cluttered empty
frames for N10S1; R3_today adds the wood desk). All tables, with per place: `results/2026-12-09_r3_cutout/tables.md`.

**Boxes off a barrel, per place.** R3k: no place changes on the clean frames, on any base. Under the seeds the only
change is R3k_R1 on `lampmid3_bathtile_core_01`, seeds 1 and 5: one stage-12 box beside the far orange barrel (a
boundary between two orange barrels that do not touch kept a piece of stage 12's paint apart). R3 (both parts) on
N10S1: home white 0.00 → 0.50 under the seeds, glass 1.0 → 1.4 on the clean frames, black table found 21 → 20.

**Flicker on still frames** (11 runs a frame, brightness 1 left out).

| version | flickering / ever found | share | edges moving over 10 % | shown on/off | shown jumps | clean empty, 11 runs |
|---|---|---|---|---|---|---|
| today | 60 / 391 | 15.3 % | 103 | 17 | 89 | 0 |
| R3_today | 65 / 392 | 16.6 % | 104 | 19 | 59 | 0 |
| R3j_today | 55 / 391 | 14.1 % | 101 | 19 | 86 | 0 |
| **R3k_today** | 55 / 391 | **14.1 %** | 101 | **14** | **86** | 0 |
| R1 | 45 / 406 | 11.1 % | 70 | 23 | 51 | 0 |
| R3_R1 | 58 / 410 | 14.2 % | 80 | 26 | 35 | 0 |
| R3j_R1 | 42 / 406 | 10.3 % | 67 | 26 | 45 | 0 |
| **R3k_R1** | 41 / 406 | **10.1 %** | 67 | **20** | **45** | 0 |
| N10S1 | 60 / 433 | 13.9 % | 98 | 31 | 57 | 0 |
| R3_N10S1 | 40 / 431 | 9.3 % | 56 | 32 | 31 | 0 |
| R3j_N10S1 | 57 / 433 | 13.2 % | 97 | 28 | 49 | 0 |
| **R3k_N10S1** | 57 / 433 | **13.2 %** | 97 | **28** | **54** | 0 |

R3k is a little steadier than its base on all three bases, on all three numbers. Part a makes today and R1 flicker
more and N10S1 much less (share 13.9 → 9.3 %, shown jumps 57 → 31).

**Found by scene kind** (per frame, 231 frames, brightness 1 left out; `by_scene.md`, `by_scene_r3k.md`).

| scene | frames | today | R3k_today | R3_today | R1 | R3k_R1 | R3_R1 | N10S1 | R3k_N10S1 | R3_N10S1 |
|---|---|---|---|---|---|---|---|---|---|---|
| all (wrong boxes) | 231 | 362 (13) | 366 (13) | 358 (13) | 384 (16) | 387 (16) | 383 (14) | 412 (13) | 413 (13) | 413 (16) |
| touch, of 64 | 24 | 51 | **55** | 54 | 56 | **59** | 61 | 58 | **59** | 59 |
| occl, of 88 | 57 | 52 | 52 | 49 | 55 | 55 | 53 | 62 | 62 | 63 |
| clutter, of 91 | 23 | 73 | 73 | 70 | 75 | 75 | 73 | 81 | 81 | 80 |
| core, of 93 | 25 | 81 | 81 | 80 | 84 | 84 | 82 | 84 | 84 | 84 |
| edge, of 32 | 17 | 25 | 25 | 24 | 28 | 28 | 27 | 28 | 28 | 27 |

R3k changes only touching frames. Every other scene keeps its counts.

## 5. The touching frames, one by one (clean frames; found of the barrels; box off and wrong boxes in brackets)

| frame | barrels | today | R3k_today | R3_today | R1 | R3k_R1 | R3_R1 | N10S1 | R3k_N10S1 | R3_N10S1 |
|---|---|---|---|---|---|---|---|---|---|---|
| lampcool6_ottoman_touch_01 | 3 | 2 | **3** | 3 | 2 | **3** | 3 | 3 | 3 | 3 |
| lampcool6_wood_touch_02 | 2 | 0 (1 off) | **2** | 2 | 0 (1 off) | **2** | 2 | 2 | 2 | 2 |
| lampmid3_ottoman_touch_01 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| lampmid3_wood_touch_02 | 2 | 1 (1 off) | 1 (1 off) | 1 (1 off) | 2 | 2 | 2 | 2, wrong by eye | **2, right by eye** | 2, right by eye |
| lampmid6_ottoman_touch_01 | 3 | 2 | **3** | 3 | 3 | 3 | 3 | 2 | **3** | 3 |
| lampwarm6_ottoman_touch_01 | 3 | 1 | 1 | 1 | 1 | 1 | 3 | 1 | 1 | 1 |
| lampmid3_bathtile_touch_01 | 3 | 3 | 3 | 3 (+1 wrong) | 3 | 3 | 3 (+1 wrong) | 3 | 3 | 3 |
| lampmid6_bathtile_touch_01 | 3 | 3 | 3 | 2 (1 off) | 3 (+1 wrong) | 3 (+1 wrong) | 3 | 3 | 3 | 3 (+1 wrong) |
| lampmid6_wood_touch_02 | 2 | 1 (1 off) | 1 (1 off) | 1 (1 off, +1 wrong) | 2 | 2 | 2 (+1 wrong) | 2 | 2 | 2 |
| the other 15 touching frames | 40 | R3 changes none of them | | | | | | | | |
| **all 24** | 64 | 51 | **55** | 54 | 56 | **59** | 61 | 58 | **59** | 59 |

By eye (`look6_r3k`): on `lampmid3_wood_touch_02` N10S1 draws boxes at 179..258 and 206..284 for barrels at 170..232
and 230..289; with the boundary they are 171..230 and 230..287. On `lampmid6_ottoman_touch_01` stage 2 no longer joins
the stripe specks of the two blue barrels, and the left one gets its box from stage 11 (208..272 for a barrel at
198..262). `lampmid3_ottoman_touch_01` is too dark for any stripe. The two blue barrels of `lampwarm6_ottoman_touch_01`
have a stripe by contrast under stage 11's floor (0.98 and 1.04 against 1.15): no outline, so part b cannot help.
R3_R1 finds them through part a; I did not trace why on R1 only.

**Normal light** (window, campus, gray, white, glass by day): no touching frame changes in any version. They were
already all found.

## 6. What part a does wrong (pictures `look4_losses`)

Part a gains 10 barrels on today and loses 14. On the losing frames a barrel that stage 11 found, with its box from
the geometry, is now found by stages 1 to 10 on the more-painted mask, from its body pixels, and that box is smaller
or shifted (box off). Stage 11 then counts the barrel as "found already" and does not draw its own better box. On
`lampmid6_wood_occl_02` the wide blue paints the near blue barrel's lid, a stripe of the orange barrel behind appears
inside the blue barrel, and the verify step drops the orange barrel. So painting more color is not free even inside
a correct outline: it changes which stage draws the box.

## 7. Dave's two frames (diagnosis only, no number chosen on them)

The single orange barrel is found by every version. On the two-barrel frame the orange barrel's stripe reads 0.49 by
contrast (floor 1.15): it is gray in the photo, so it has no outline and nothing in R3 can reach it. R3k does not
change either frame. R3 on today and R1 still draws an orange box on the blue barrel; on N10S1 the blue barrel keeps
its blue box.

## 8. Cautions

- In-sample: the third fit question (the stripe must be one barrel wide) was written after seeing
  `window_black_touch_02` in the look phase, before any judged run. The R3k fix was written after seeing the R3j
  results under noise; it makes the code match the plan and has no number, but it was found on train frames.
- The wide windows were chosen on train frames on 2026-12-04 (in-sample then). In R3k they only decide whether an
  outline fits.
- Nothing was fitted here, so leaving one place out would give the same numbers: not run.
- The gain is small: 1 to 4 barrels of 64 touching barrels, all under the lamp. Every verdict against its own base is
  NO CLEAR DIFFERENCE. It is a structural fix, not a measured improvement.
- Strictly by the pre-registered lines, R3k_R1 fails one: boxes off a barrel under the seeds 6.21 → 6.29 (one stage-12
  box on one frame in two of six seeds). R3k_today and R3k_N10S1 hold every line. R3 (both parts) fails "found not
  below its base" on all three bases.
- Speed: R3k runs stage 11's contrast response once more per frame. Measured on 21 frames with the laptop heavily
  loaded: today 154 ms, R3k_today 212 ms, R3_today 226 ms (about +40 %).
- `DetConfig.x_cuts` is a tuple field; `to_dict()` writes it as lists so a saved baseline round-trips (the gate test).

## 9. What I recommend

1. **Keep part b (R3k) as a candidate piece**, on any base. It does what Tanush asked for touching pairs: a stripe
   seen in the photo says where one barrel ends and the next begins, and stage 2 stops joining stripe specks across
   that line. It changes only touching frames, loses no barrel on any base, clean or under noise, and is a little
   steadier. It is general: no new number, only the geometry and the stripe. It is small (+1 to +4 barrels) and not a
   measured gain by the pass rule.
2. **Do not keep part a.** Accepting wider colors inside the outline loses as many barrels as it gains on every base,
   adds boxes off a barrel on N10S1 (2.72 → 3.37; home white under noise 0 → 0.5) and fails "found not below its base"
   on all three. The patch rule's refusals are mostly harmless: on N10S1, 144 of the 182 barrels with refused colors are
   found anyway (by stage 11 or 12), and on the black table the refused ones mostly have no stripe to cut along.
3. The touching misses that remain are not a cutting problem: no stripe is visible (`lampmid3_ottoman_touch_01`, too
   dark) or it is under stage 11's floor (`lampwarm6_ottoman_touch_01`; Dave's gray stripe). That is color and
   contrast work (R5, R6), not R3.
4. Before any merge: a test look, and a walkthrough of `cutout.py` (outlines, fit, cuts) and the one line of
   `find_stripes` that reads `x_cuts`.
