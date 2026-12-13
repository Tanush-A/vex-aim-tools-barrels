# 2026-12-12: L-f, warm indoor light like Dave's living room. What each rule paints, and the asymmetric sandwich (branch `wip/exp-lf-warm`)

**Draft entry for `docs/EXPERIMENTS.md`** (the logic chat does not edit `docs/`). Plan: `PREREG.md`, committed (6d3b999)
before any judged run. Train frames only. No test frame, no new data, no learned part. Brightness 1 was never opened;
brightness 3 is in. Dave's two frames were looked at only; no number comes from them. Nothing merged. Every new
behaviour is behind `ContrastConfig.x_asym` (off by default); `today` is still `pipeline.detect_frame`.

## Short answer

- **Which part each rule paints under a warm lamp.** The fixed colors paint the unlit orange (lower body 94 %, a blue
  barrel's stripe 80 %) and almost no blue (10 to 13 %: saturation about 40 against a floor of 113). Lit orange goes
  over hue 13 (lid 18 %, upper body 57 %). Stage 11 paints most of the rest (78 to 98 % of a part; the lid 43 to 66 %).
  Stage 12 adds lit orange only. N10S1's wider windows hold lit orange and not blue; its image correction does more for
  blue than its windows.
- **The asymmetric sandwich in the form Dave's frames suggest does not survive the train frames.** Dave's orange
  barrels read about 1.5 above the stripe and 0.3 to 0.5 below. No plain train barrel looks like that. Things that are
  not barrels do: a tube on a clean empty campus frame, the jar, the blister packs, a dark pouch on the warm wood desk.
  The stop condition (a candidate on a clean empty frame) removes every setting with the lower side at 0.65 or less.
- **What the train frames allow is a slight form:** upper side at stage 11's bar (1.15), lower side down to 0.95.
  Judged, it is **not a candidate**. On today it finds 9 more barrels on single frames (+1.4 placements, far inside
  the margin of 5.7) and adds 2 boxes on cluttered empty frames (a pill blister pack, a dark tin). On C1s it finds 1
  more barrel, adds the same 2 boxes, and turns the flicker clause from PASS to FAIL. On N10S1 it finds 6 more
  barrels, adds the same 2 boxes, and two noise seeds fail against today on boxes on empty frames.
- **It does nothing on Dave's two frames.** No version boxes the orange barrel of `robot_snap2`, with or without it.

## Step 1: what each rule paints, per barrel part (`results/2026-12-12_lf_warm/parts.md`, `parts.csv`)

`measure.py` reads the 231 in-scope train frames once. A barrel's parts (lid, body above the stripe, stripe, body
below it) come from its label box and the camera geometry. The table reads the 337 plain barrels the geometry fits.
Numbers are the share of a part's pixels painted in the part's own color, pooled over the five warm-lamp sets
(60 barrels).

| barrel, part | fixed colors | what refuses the rest | + stage 11 | R1 final (stage 12's share) | N10S1 final | wider windows, every pixel |
|---|---|---|---|---|---|---|
| orange, lid | 18 % | hue (80 %; median hue 17) | 43 % | 63 % (20) | 50 % | 68 % |
| orange, body above the stripe | 57 % | hue (42 %) | 82 % | 89 % (7) | 76 % | 97 % |
| orange, stripe (blue) | 13 % | hue and saturation (58 %), too dark (11 %) | 78 % | 78 % (0) | 52 % | 21 % |
| orange, body below the stripe | 94 % | | 98 % | 98 % (0) | 95 % | 99 % |
| blue, lid | 10 % | hue and saturation (64 %), hue (21 %) | 66 % | 66 % (0) | 57 % | 11 % |
| blue, body above the stripe | 12 % | hue and saturation (71 %; median saturation 36) | 88 % | 88 % (0) | 87 % | 23 % |
| blue, stripe (orange) | 80 % | hue (18 %) | 92 % | 97 % (4) | 87 % | 98 % |
| blue, body below the stripe | 12 % | hue and saturation (67 %), too dark (12 %) | 85 % | 85 % (0) | 67 % | 14 % |

- **Fixed colors.** They paint orange paint that is not lit: the lower body (94 %) and a blue barrel's stripe (80 %).
  Lit orange goes over hue 13 (lid median 17, upper body 11 to 16). They paint almost no blue paint: its saturation is
  about 40 against a floor of 113, and its hue drifts out of 103 to 119 (the medians read 20 to 80, a gray-brown).
- **Stage 11** paints most of what is missing on every part (78 to 98 %), least on the lit lid (43 % orange, 66 % blue).
- **Stage 12** adds to lit orange only (lid +20, upper body +7; on the ottoman +51 and +23) and no blue at all.
- **N10S1's wider windows in patches** add little on the original problem parts (orange lid 15 -> 19, blue upper body
  69 -> 78 on the corrected picture). The image correction does more for blue than the windows do (blue upper body
  12 % fixed -> 69 % corrected). As plain per-pixel windows they hold lit orange (68 and 97 %) and not blue (11 to 23 %):
  the wider blue floor of 60 is still above the warm-lamp blue.
- **By set.** The glass table under the warm lamp is no problem (every part 87 to 100 % by the fixed colors; window
  light leaks in). The wood desk and the bath tile lose all blue to hue and saturation. The ottoman also loses the
  lower blue body to darkness (61 % under brightness 40).
- **Mid and cool lamps, for contrast.** Blue comes back as the lamp cools (blue upper body fixed: warm 12 %, mid 28 %,
  cool 52 %); lit orange stays out (upper body 57, 60, 42 %). Under window and overhead light the fixed colors paint
  80 to 89 % of both bodies.

## Step 2: how asymmetric are real barrels (`sides.md`)

Per labelled barrel: stage 11's two differences at its stripe, each side on its own (window means; the bar is 1.15).

- On plain lamp-lit barrels the lower side is the weaker one on nearly every blue barrel (8 of 8 at each wood set, 6 of
  6 at the bath tile), but by little: medians 1.75 above against 1.46 below at `lampwarm6_wood`. Orange barrels are
  even (3 of 6).
- Of the 95 barrels today misses: 20 have both sides at the bar (missed for another reason), 15 the lower side weak,
  8 the upper side weak (7 under window or overhead light, mostly the black table), 45 no side at the bar, 7 cut by
  the frame. C1s (62 missed): 8 and 2. N10S1 (52 missed): 13 and 3.
- The "lower side weak" barrels are of two kinds. Plain barrels just under the bar (1.04 to 1.12 below, 1.19 to 1.69
  above; the wood desk at brightness 3, the ottoman). And barrels half hidden from below by another barrel (0.17 to
  0.37 below). **No plain train barrel has a strong upper side and a lower side at half of it.** The train lamp stands
  close and lights the whole barrel; Dave's room light does not.
- **The risk.** With the weak side allowed down to 0.5 or less, things that are not barrels pass stage 11's two checks:
  a small tube with an orange base on a clean empty campus frame, the red jar with the teal label (glass table and bath
  tile), the pill blister packs, a dark pouch lying on the warm wood desk, the far edge of that desk. At the loosest
  setting 45 places off a barrel against 16 missed barrels (today). `sides.md` lists every one; named from crops
  (`look.py`).

## The numbers, and the stop (`fit.md`)

The rule of `fit.py` (written before it was run): a setting is allowed only with no candidate on a clean empty frame;
score = missed barrels with a candidate minus candidates off a barrel, summed over today, C1s and N10S1; ties to the
stricter. The weak side must be the lower one (decided by the mechanism, not fitted).

- **Pick: upper side 1.15, lower side 0.95.** 19 missed barrels with a candidate (today 10, C1s 2, N10S1 7) against 6
  places off a barrel (the same 2 in each version: a pill blister pack, a dark tin; both on cluttered empty frames).
- Nine leave-one-place-out folds pick the same; without the wood desk the rule picks 1.3 and 0.8.
- **The Dave-like form is stopped before judging.** Every setting with the lower side at 0.65 or less puts a candidate
  on the clean empty campus frame, and with the upper side at 1.5 or more at most 1 missed barrel per version is left.

So what was judged is the least asymmetric corner: the upper side at stage 11's bar, the lower side 0.2 under it.

## The build

`src/barrels/contrast_asym.py` (new). Fields `x_asym`, `x_asym_strong`, `x_asym_weak`, `x_asym_lower` appended last in
`ContrastConfig`. Two switches: the end of `contrast.add_boxes` and the end of `stack.run`. The pass runs last and only
adds: candidates by `contrast.find` on the asymmetric score, stage 11's own checks and paint, stages 1 to 10 once
more, at most one box per candidate on no existing box. `tests/test_contrast_asym.py` (5 tests).
Versions: `today_asym`, `C1s_asym`, `N10S1_asym` (1.15, 0.95) and the fold versions `*_asymW` (1.3, 0.8).

## Judged (one round; `results/2026-12-12_lf_warm/compare.md`)

**What was run, and what was not.** Run: the standard check of the three versions against today under the OLD noise
(clean judge, six seeds, count gate, flicker on still frames). It took 5.6 hours of a shared slot. The coordinator then
cancelled the rest as compute triage (PREREG.md, "Amendment"). **Not run:**

- the camera-matched noise (`--noise cal`): no seeds, no flicker run, no gate under it, for any version;
- each version against its own base with seeds (`C1s_asym` against C1s, `N10S1_asym` against N10S1). The clean
  comparison with the base below is read from the base's stored run;
- the wood desk fold (`*_asymW`, 1.3 and 0.8), so there is **no leave-one-place-out result**. The numbers are the
  all-places pick, in-sample at the wood desk, which is where most of the gain is. At the candidate level the fold
  admits 3 missed wood desk barrels for today where the pick admits 7, so the held-out gain would be smaller.

`compare.md` says "not run" in those cells.

| version | noise | found | warm-lamp sets, found per frame | barrels gained / lost | seeds against today | count gate | flicker clause | boxes off a barrel |
|---|---|---|---|---|---|---|---|---|
| `today_asym` | old | 168.08 -> 169.49 (+1.41), NO CLEAR DIFFERENCE | 62 -> 64 of 87 | 9 / 0 | 6 of 6 no clear difference (+1.06 to +1.31) | PASS | PASS (strays 22 -> 27, inside the margin) | 3.02 -> 5.02 |
| `C1s_asym` | old | 184.81 -> 184.92 (+0.11) | 71 -> 71 of 87 | 1 / 0 | 6 of 6 PASS (as C1s) | PASS | **PASS -> FAIL** (strays 26 -> 30) | 3.72 -> 5.72 |
| `N10S1_asym` | old | 189.17 -> 190.11 (+0.94) | 71 -> 73 of 87 | 6 / 0 | 4 PASS, **2 FAIL** (boxes on empty frames; N10S1 itself 6 PASS) | PASS | FAIL (strays 38; N10S1's own old-noise run predates the clause) | 2.72 -> 4.72 |

- **Against the pass rule (old noise only).** `today_asym`: rules 1, 2 and 4 hold, 9 barrels against 2 new boxes off a
  barrel, verdict NO CLEAR DIFFERENCE: safe by the counts, not a candidate. `C1s_asym`: fails rule 4 (the flicker
  clause that C1s passes turns into a fail). `N10S1_asym`: two seeds fail against today where N10S1 has none. Rule 3
  (seeds against the own base) was not run for C1s and N10S1.
- **Where the gain is (today).** All of it is lamp light: wood desk +0.66 placements (6 barrels on single frames, all
  at brightness 3), ottoman +0.5 (2 barrels), bath tile +0.25 (1 barrel). **Warm lamp: 2 barrels**, one at
  `lampwarm3_wood_clutter_01`, one at `lampwarm6_ottoman_touch_01`. Nothing at the window or overhead places.
- **It rests on few frames.** Five of the nine barrels are in the wood desk clutter scene: three in
  `lampmid3_wood_clutter_01`, and one of those three again under the cool and the warm lamp. Seven frames in all.
- **The empty frames.** No box on a clean empty frame in any run (clean, seeds, the eleven flicker runs). Cluttered
  empty frames: 0 -> 2 boxes in today and C1s, 2 -> 4 in N10S1. Always the same two: the pill blister pack on
  `both_abpgray_neg_02` and a dark tin on `window_glass_occlx_16`. The fit had listed both.
- **In C1s the pass mostly takes barrels the body proposer already took** (11 boxes added, 1 barrel newly found): it
  runs before the proposer. So C1s gets the two wrong boxes and the extra strays for one barrel.
- **Flicker.** Barrels are as steady as before (today 331 -> 340 steady, share 15.4 -> 14.8 %). Stray boxes that come
  and go rise in every version (+5, +4; N10S1 38).

## Dave's two frames (looking only; `dave.md`, `dave_boxes.md`, `dave_cands.md`)

- **What the colors read** (centre columns, by eye and by number). Lit orange: hue 14 to 17 on the lid, 10 to 13 on the
  upper body. Shadowed orange (the body below the stripe): hue 3 to 9, saturation 83 to 152, brightness 50 to 80. The
  lit blue lid: hue 98 to 116, saturation 25 to 63. Shadowed blue: gray, brightness 28 to 51. The stripe of the orange
  barrels reads as dark gray (brightness about 40), not blue.
- **The fixed colors** paint the upper orange body (76 to 84 %), almost none of the orange lid (2 to 7 %; hue), none of
  the blue (saturation about 45 to 50), and the blue barrel's orange stripe (85 %).
- **The wider windows, every pixel,** hold all of the lit orange (64 to 100 %) and a quarter of the blue lid.
  N10S1's corrected picture paints 26 to 38 % of the blue; its final mask has the blue barrel (95 %), by stage 11.
- **Stage 11's two sides.** Blue barrel of `robot_snap2`: 1.36 above, 1.22 below; stage 11's strength 1.21, a
  candidate. Orange barrel of `robot_snap2`: 1.44 above, 0.49 below. Orange barrel of `robot_snap0`: 1.46 above, 0.33
  below. So the orange barrels are the asymmetric case, and their lower side is at a third of the upper.
- **A caution on those readings.** The camera geometry puts the stripe 15 to 30 rows too high on these close-ups
  (the true stripe of `robot_snap0` is rows 410 to 462, the predicted band is about 395 to 425). The predicted "below"
  band lies partly on the dark stripe. Read by hand at the true rows the numbers are about the same (upper body 1.5
  to 1.6, stripe 0.0, lower body 0.5), so the asymmetry is real, but stage 11's bands are not on the right rows there.
- **Boxes.** `robot_snap0`: every version boxes the orange barrel as a close-up. `robot_snap2`: today and C1s draw an
  orange close-up box on the BLUE barrel (from its orange stripe; stage 11's blue candidate is then "found already");
  N10S1 draws the blue barrel correctly. No version boxes the orange barrel of `robot_snap2`.
- **The asymmetric pass with the train numbers** (1.15, 0.95; also 1.3, 0.8) has no candidate on either frame. A
  lower-side bar of about 0.3 to 0.5 would be needed, which is the form the train frames forbid.

## Cautions

- The pick was made on candidates, not boxes, and on all train places; the leave-one-place-out fold changes only the
  wood desk.
- The parts come from label boxes and the geometry, not from part labels. Lids of far barrels are one or two pixels.
- "Missed" was read from the stored clean runs of today, C1s and N10S1.
- In C1s the pass runs before the body proposer (which wraps the stack). A barrel the proposer took may get the
  pass's box instead.
- The pass computes stage 11's response once more per picture (about 20 ms), on top of the four times R8 counted.

## Paths

`experiments/2026-12-12_lf_warm/`: `PREREG.md`, `measure.py`, `tables.py`, `fit.py`, `look.py`, `dave.py`, `compare.py`.
`results/2026-12-12_lf_warm/`: `parts.md`, `parts.csv`, `sides.md`, `fit.md`, `compare.md`, `dave*.md`, `measure.json`,
`versions_old/` (the one judged run). `run_judged.sh` holds the runs that were cancelled. Crops: `look/` (made by
`look.py`, not committed).
