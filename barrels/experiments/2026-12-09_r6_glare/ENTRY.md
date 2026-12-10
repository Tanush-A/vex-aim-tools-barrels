# 2026-12-09 — R6 rank 5, a contrast that glare cannot fake: STOPPED at step 1 (branch `wip/exp-r6-glare`)

Draft entry for `docs/EXPERIMENTS.md` (not edited from this branch). Plan: `PREREG.md` (committed before any frame was
read). Numbers: `results/2026-12-09_r6_glare/summary.md` (made by `measure.py`), per barrel `barrels.csv`.

**Question.** Glare adds about equal R, G and B. Today's stage 11 channel `log((R + 8)/(B + 8))` is a ratio, and an added
amount pulls every ratio toward 1. A difference of channels is not changed by it. Does a stripe statistic built from
channel differences (split into a glare part, a shading part and a paint part) separate barrels from glare patches and
reflections better, and bring back the barrels missed at the black table?

**The statistic (`src/barrels/glareproof.py`).** Per band (stripe, body above, body below): mean R, G, B → two opponent
channels `R - B` and `R + B - 2G` (both zero for an equal amount added to R, G, B). Shading moves a color along its own
direction, so what no shading of the body explains, in both directions, is the paint difference. **G2** = the smaller
paint difference of the two body bands, divided by the largest chroma of the three bands (at least 20). **G1** = the same
divided by brightness (the report's own wording); reported only, because glare raises brightness as much as it lowers
the log ratio.

**Stop condition (written first).** S1: summed over the black table, glass and glossy gray, the barrels above their
place's strongest glare-or-smear point must rise by at least 3 under G2. S2: at least 3 barrels missed today at those
places must pass with the threshold fitted on every place.

**Result: both fired. No judged run, no version registered.**

| place | barrels | readable | strongest glare or smear: LR | above | G2 | above | G1 | above |
|---|---|---|---|---|---|---|---|---|
| black table | 26 | 20 | none passes the share test | 20 | none | 20 | none | 20 |
| glass | 75 | 70 | 1.42 | 70 | 0.52 | 63 | 0.40 | 70 |
| glossy gray | 16 | 14 | 1.14 | 14 | 0.33 | 13 | 0.31 | 14 |

S1: LR 104, G2 96, G1 104 → G2 minus LR = **−8** (stop under +3). S2: threshold fitted on every place (brightness 1
left out) **0.62**; barrels missed today that it admits at the three places: **0** (at any place: 0).

**What the tables say.**

1. **At the black table, telling barrels from glare is not the problem.** No point off a barrel passes today's share
   test there at all: no glare patch and no reflection. Under every statistic every readable barrel is above everything
   else on that table. The barrels are lost to two things set elsewhere: the single strength floor (1.15, set by a red
   jar with a teal label and similar things at other places) and the check "the orange part reads reddish"
   (`orange_min`, a fixed number on the log ratio, the part of stage 11 that glare does weaken).
2. **That check refuses 10 of the 17 readable barrels missed at the black table** (7 of them blue barrels: glare pulls
   their orange stripe's log ratio under 0.8). Of the rest, 4 have a candidate that passes every check but is too weak
   under both statistics (G2 0.48 to 0.58 against a threshold of 0.62); 4 are unreadable; 2 have no candidate; 1 is
   inside a box already drawn.
3. **G2 is worse than the log ratio away from the black table.** Dividing by chroma (to be blind to glare) makes weakly
   colored things as strong as paint: a teal band between two brown bands at the bath tile (empty frame) reads 0.81,
   above every barrel there (0 of 60 above, against 50 of 60 for the log ratio); at the wood desk under the lamp 35 of
   126 barrels are above everything else (log ratio 92). The threshold 0.62 is set by an orange-sign point inside a blue
   barrel at the wood desk (`lampcool3_wood_occl_01`; log ratio 1.13, just under today's floor too).
4. **Known limits.** Clipped glare: confirmed. 4 barrels at the three places have at least 20 % clipped pixels in their
   box, and 3 of them are unreadable (clipped pixels are left out, so their bands are empty). Mirror image in glass:
   **not seen**. The reflections never pass the share test (the camera model predicts a larger barrel lower in the
   picture, so a reflection's bands do not line up), so they are not where trouble comes from on these frames.

**Takeaway.** The idea is sound as arithmetic (a synthetic barrel with glare 120 added: log ratio 3.19 → 0.97, G2 0.76
→ 0.99, `glareproof.py` tests) but it aims at the wrong thing for our frames. Glare on the black table weakens the
barrel, yet nothing off a barrel competes there. What drops those barrels is one floor shared by every place, and the
absolute `orange_min` check on the log ratio. G2 also costs separation on textured warm tables.

**Cautions.** One measuring definition of "glare-like" (bright and nearly gray pixels, a quarter of the bands); the
black-table result does not depend on it (nothing at all passes there). The chroma floor 20 was chosen before measuring,
not fitted; a higher floor would lower the bath-tile point but also the dim barrels. The black table is one light and 10
frames. Nothing was fitted on brightness 1. `fit.py` and `lopo_seeds.py` were written for step 2 and **never run**.

**Code left on the branch.** `glareproof.py` (new), and in `contrast.py` the switches `x_glare_min` (0 = off) and
`x_glare_c0` at the end of `ContrastConfig`, plus an optional `glare` field at the end of `Response`. With the switch
off `today` finds 168.08 of 219 and draws the same boxes on all 261 train frames (`identity.py`); tests pass. Nothing
needs merging; the code can stay on the branch as a record.

**Next (a suggestion, not run).** A separate, pre-registered experiment on the `orange_min` check asked without the
ratio (for example: the orange part has R above B by a share of its own chroma). Caution: on these frames it can reach
at most the 2 black-table blue barrels whose stripe strength is above 1.15 (`window_black_clutter_02`, `window_black_far_01`);
the others are also under the floor.
