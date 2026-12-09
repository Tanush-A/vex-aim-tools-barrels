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
