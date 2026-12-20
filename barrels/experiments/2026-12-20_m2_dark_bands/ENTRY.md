# 2026-12-20: M2, stage 11's comparison on dark bands (branch `wip/exp-m2-dark-bands`)

**Draft entry for `docs/EXPERIMENTS.md`** (the logic chat does not edit `docs/`). Plan: `PREREG.md`, committed (137eaea4)
after the measuring step (8c0868ab) and before the detector half was built (22f4a08c) or any judged run. Train frames
only. No test frame; `results/2026-12-20_test_look/` was not used. No new data, no learned part. Brightness 1 was
never opened; brightness 3 is in. Dave's two frames were opened after the plan and the build were committed and the
judged run was launched (it was still waiting for a job slot); no number comes from them. Nothing merged. Every new behaviour is behind `ContrastConfig.x_dark` (off by default). `python -m pytest`:
1110 passed (1103 before, 7 new in `tests/test_contrast_dark.py`).

## Short answer

- **Does the + 8 squeeze dark stripes on real frames?** Yes, but less than the note's arithmetic, and it is not the
  main thing. From 25 up it takes 12 to 14 % off every reading, whatever the light. Under 25 it takes 30 % (1.03
  against 1.45). What blinds stage 11 on a dark barrel is its brightness floor: it leaves the pixels out and reads 0.
- **Only one train place is a dark-band place:** the ottoman, mostly at brightness 3 (one touching pair under the warm
  lamp at 6). The black table's missed stripes are bright (glare), and lamp 3 at the wood desk, glass and bath tile is
  not dark (auto exposure).
- **Does the fixed channel find more barrels safely?** It finds them: +2.00 placements on Current and on
  No-correction, +1.50 on With-correction, 8 / 8 / 6 barrels gained, none lost, no box on a clean empty frame. Not
  safely enough: on all three bases it also boxes the jar on the glass table under the warm lamp. Boxes off a barrel
  rise by 0.60 (limit 0.5; 1.60 on With-correction) and a cluttered empty frame gets a box. **No version enters.**
- **The floor in noise units is sound arithmetic and decides nothing.** The formula matches re-shot copies, but dark
  barrels and dark things that are not barrels are both 5 to 16 spreads strong. What tells them apart is brightness
  between the bands, and that guard was chosen in sample and leaked at the jar.
- The gain rests on four frames of one place (three of them one light). It is a result worth a second, planned
  round, not a piece for the finalists as it stands.

## Step 1: measured, no change (`results/2026-12-20_m2_dark_bands/measure.md`)

`measure.py` read the 231 in-scope train frames once (474 labelled barrels, 30 empty frames, 7 clean). Two readings of
stage 11's three bands. TODAY: per pixel `log((R + 8) / (B + 8))`, pixels darker than 25 left out. SUMS at offset o: R
and B averaged over the band and the window first, dark pixels read, then `log((mean R + o) / (mean B + o))`.

**The research note's arithmetic on real stripes.** Plain barrels, one point read at every offset, medians:

| darkest band | barrels | today | sums, offset 8 | 4 | 2 | 1 | 0 | offset 8 as a share of offset 0 | a side's noise at offset 0 | offset 0 reading in noise units |
|---|---|---|---|---|---|---|---|---|---|---|
| under 25 | 12 | 0.00 | 1.03 | 1.20 | 1.31 | 1.38 | 1.45 | 0.70 | 0.24 | 5.4 |
| 25 to 50 | 25 | 1.57 | 1.69 | 1.80 | 1.89 | 1.93 | 1.96 | 0.86 | 0.13 | 16 |
| 50 to 100 | 161 | 1.68 | 1.70 | 1.78 | 1.83 | 1.86 | 1.89 | 0.88 | 0.10 | 19 |
| 100 and up | 126 | 3.27 | 3.26 | 3.49 | 3.63 | 3.70 | 3.78 | 0.87 | 0.09 | 39 |

- The + 8 takes 12 to 14 % off a reading at every brightness from 25 up. That part does not grow as the light falls:
  it comes from the darker channel of a paint (the blue in orange paint is about 25 to 35 even in good light).
- Under 25 it takes 30 %. But a dark stripe read with no offset is 1.45, not the 2.1 of the note's example. Real
  dark paint loses color: on the ottoman at brightness 3 a blue barrel's body reads R 9, B 9.
- **The brightness floor is the larger part.** Under 25, today's reading is 0.00 at the median: stage 11 leaves the
  pixels out. On the ottoman at brightness 3, 6 of 10 plain barrels have under half of their window readable.

**The dark places are not all dark.** Darkest band, median: ottoman at brightness 3: 16. Ottoman under lamp 6: 57.
Lamp 3 at the wood desk, glass table and bath tile: 60 (the camera's exposure makes up for the lamp). Black table:
209 (glare). So only the ottoman at brightness 3 is a dark-band place. With no condition added, the new reading gives
a candidate to no missed barrel of No-correction at the black table and to 0 or 1 at lamp 3.

**The noise of a band mean.** `contrast_dark.side_sigma` works out the spread of a side from the camera-matched
model (pixel noise by scene and brightness, how alike neighbours and channels move). Against ten re-shot copies of
every fourth frame, seen over predicted is 0.85 to 1.00 at the median in every scene and brightness class (10th to
90th percentile 0.64 to 1.37). A side on a band under 25: 0.07 to 0.13 at offset 8, 0.10 to 0.24 at offset 0. On a
band of 100 and up: 0.005 to 0.07.

**A floor in noise units decides nothing** (as R6 color 4 found with the judge's noise). 3 or 5 spreads give the same
candidates within one or two. The ottoman's dark stripes are 5 to 9 spreads strong on their weaker side. The dark
places that are not barrels are 5 to 16.

**Reading dark pixels lets black things in.** New candidates at stage 11's own floor (1.15), each side at least 5
spreads, stage 11's checks passing. Each cell: missed barrels that get one / candidates on clean empty frames / on
cluttered empty frames / off a barrel in frames with barrels.

| offset | Current | No-correction | With-correction |
|---|---|---|---|
| 8 | 17 / 0 / 11 / 13 | 7 / 0 / 11 / 12 | 6 / 0 / 11 / 14 |
| 4 | 22 / 0 / 14 / 17 | 11 / 0 / 14 / 16 | 9 / 0 / 14 / 18 |
| 2 | 24 / 0 / 16 / 18 | 12 / 0 / 16 / 17 | 9 / 0 / 16 / 19 |
| 1 | 25 / 0 / 18 / 20 | 12 / 0 / 18 / 18 | 9 / 0 / 18 / 21 |
| 0 | 26 / 0 / 20 / 20 | 12 / 0 / 20 / 18 | 8 / 0 / 20 / 21 |

For No-correction and With-correction the places that are not barrels outnumber the barrels at every offset. Nearly
all of them are at the glass table (`look.py`): a small orange box with a pale blue label in front of a black bag, the
dark band under the jar's gold lid, a blue pen on an orange card. Black reads as neutral (R equals B), and neutral is
"bluer" than orange, so black over orange over anything pale reads as a blue barrel's three bands. A dim blue barrel
reads the same way. What differs is how far apart the bands are in brightness.

## The rule that was pre-registered, and what was added to the item's plan

The item's rule (a smaller offset, a floor per side in noise units, both sides passing) fails on the table above. Two
conditions were added **after looking at the train tables**, and `PREREG.md` says so:

- **DARK:** the new reading is used only where the darkest band is under 25 (stage 11's own `v_min`). Elsewhere stage
  11's reading stands.
- **RATIO:** the brightest band is at most 2.93 times as bright as the darkest (mean of R and B). 2.93 is the largest
  ratio among the 278 plain barrels Current finds. Held out by place it stays 2.93, except 2.63 without the pale wood
  table (which has no dark candidate either way).

Fixed numbers: offset 2 (the camera's black level, measured 2026-12-09), 5 spreads, the floor 1.15, the orange check
0.8. Both sides must pass. A guard "dim scenes only" was looked at and dropped: a re-shot copy of a bright frame reads
as dim (38 of 38 copies under the judge's noise, 30 of 38 under the camera-matched noise; `scene_flip.py`).

What is in-sample: the form of both conditions (the traps are at the glass table and ABP white, the barrels on the
ottoman, so leave one place out cannot test the form), and the brightness measure of RATIO (with the brightest channel
instead, two of the five ottoman barrels fall out by a hair).

## The build

`src/barrels/contrast_dark.py` (new): `sums`, `read`, `side_sigma`, `gammas` (the measuring half), `dark_window`,
`orange_part`, `extend` (the detector half). `ContrastConfig`: `x_dark` (False), `x_dark_offset` (2.0), `x_dark_k`
(5.0), `x_dark_ratio` (2.93), appended last. One switch, at the end of `contrast.contrast_mask`, so every version gets
it the same way: dark-band candidates are found after stage 11's own, go through stage 11's checks and paint (dark
pixels readable), and stages 1 to 10 then run on the mask as they do for stage 11. Boxes are only added.
**Spec key: `"contrast": {"x_dark": true}`.**

## Judged: the clean train photos, one round (`results/2026-12-20_m2_dark_bands/compare.md`)

With the switch off, Current, No-correction and With-correction drew their stored boxes on 261 of 261 frames each;
Current is `pipeline.detect_frame` and finds 168.08. "In scope" = the 231 frames without brightness 1, each placement
once. The base's number, then the version's.

| version | found, judge's count | found, in scope (of 219) | gained / lost | boxes off a barrel | clean-empty boxes | cluttered-empty boxes | ottoman (of 15) | black table (of 26) | lamp 3 elsewhere (of 51) | enters |
|---|---|---|---|---|---|---|---|---|---|---|
| `Current+dark-band-channel` | 168.08 -> 170.08 | 172.47 -> 174.47 (+2.00) | 8 / 0 | 3.35 -> 3.95 (+0.60) | 0 | 0.00 -> 0.20 | 8.00 -> 10.00 | 5 -> 5 | 41 -> 41 | no |
| `No-correction+dark-band-channel` | 187.00 -> 189.00 | 192.50 -> 194.50 (+2.00) | 8 / 0 | 3.80 -> 4.40 (+0.60) | 0 | 0.00 -> 0.20 | 10.75 -> 12.75 | 18 -> 18 | 46 -> 46 | no |
| `With-correction+dark-band-channel` | 192.61 -> 194.22 | 198.50 -> 200.00 (+1.50) | 6 / 0 | 2.83 -> 4.43 (+1.60) | 0 | 0.45 -> 0.85 | 11.25 -> 12.75 | 22 -> 22 | 45.67 -> 45.67 | no |
| reference: `No-correction+dark-band-channel-offset8` | 187.00 -> 187.75 | 192.50 -> 193.25 (+0.75) | 3 / 0 | 3.80 -> 4.00 (+0.20) | 0 | 0.00 -> 0.20 | 10.75 -> 11.50 | 18 -> 18 | 46 -> 46 | |
| reference: `No-correction+dark-band-channel-no-ratio` | 187.00 -> 190.25 | 192.50 -> 195.75 (+3.25) | 10 / 0 | 3.80 -> 4.60 (+0.80) | 0 | 0.00 -> 0.20 | 10.75 -> 13.00 | 18 -> 18 | 46 -> 46 | |

Against Current the judge still says PASS for both stacked versions (189.00, 57 gained / 1 lost; 194.22, 76 / 5).

- **It finds the dark barrels.** Every gain is on the ottoman, no barrel is lost anywhere, and no box lands on a clean
  empty frame. No-correction: 8 barrels on 4 frames. `lampmid3_ottoman_core_01` 0 -> 4 of 4 (three by the new reading;
  the fourth by stage 12, which now has found barrels to learn its colors from). `lampmid3_ottoman_touch_01` 0 -> 2 of
  3 (the third gets a loose box from stage 12). `lampmid3_ottoman_clutter_01` +1. `lampwarm6_ottoman_touch_01` +1 (the
  touching blue pair, re-cut). A barrel on the ottoman is shot under four lights, so 8 barrels are 2.00 placements.
- **It does not enter.** Two clauses of the entry rule fail on all three bases, both because of one thing: **the jar
  on the glass table under the warm lamp gets an orange box** (its gold lid, the dark band under the lid, the red
  label). Three frames: `lampwarm6_glass_neg_02` (a cluttered empty frame: 0 -> 0.20), `lampwarm6_glass_clutter_01`,
  `lampwarm6_glass_occl_02`. Boxes off a barrel rise by 0.60 against a limit of 0.5. On With-correction the jar is
  boxed under the mid lamp too (five more boxes on four frames, three of them drawn by stage 12), cluttered-empty
  boxes go 0.45 -> 0.85, and boxes off a barrel rise by 1.60.
- **Why the band-ratio condition let the jar through.** `PREREG.md` counted candidates with the two conditions asked
  of the point the search had picked: at the jar that point reads a ratio of 3.89 and is refused. The built rule asks
  them of every point before the search, as the rule text says. Two columns to the side and one row up
  the stripe band holds a few brighter rows, the ratio is 2.63, and the search settles there. So the count in the
  plan (no candidate off a barrel) was too kind to the rule. Counted the way the build works
  (`built_cands.py`, `built_cands.md`, on Current's color mask): 8 missed barrels get paint, and so do **8 places that
  are not barrels**: the jar in seven glass-table frames (always at row 120, x 603 to 610; warm, mid 6 and mid 3 lamps)
  and one blue candidate on `window_glass_occl_02`. Three of the eight are on cluttered empty frames, none on a clean
  one. Three of them become boxes on the clean photos of Current and No-correction (the warm lamp); the others are
  painted and stages 1 to 10 make no box. **My mistake:** the plan's stop condition "as many candidates that are not
  on a missed barrel as missed barrels with one" reads 8 places against 8 barrels when counted this way. Counted
  correctly before the build, the item would have stopped there. The same count for the two references: offset left
  at 8, 1 place against 3 barrels; no band ratio, 25 places against 10 barrels.
- **Is it the offset?** Partly. With the offset left at 8 the same rule gains 3 barrels (+0.75) where offset 2 gains 8
  (+2.00). That fits step 1: reading the dark pixels makes the bands readable at all (offset 8: 1.00 at the median on
  the ottoman at brightness 3), and the smaller offset lifts them over 1.15 (offset 2: 1.29). It is one comparison on
  one place, not a proof of the cause.
- **The black table and lamp 3 do not move** in any version. Their missed barrels are not dark-band cases (step 1).
- **Brightness 1 (out of scope, in the judge's count only):** the new reading draws three blue boxes at the wood desk
  (`lampcool1_wood_clutter_01`, `lampcool1_wood_occl_02`, `lampmid1_wood_clutter_01`). On every base the judge counts
  all three as the wrong color (With-correction also gains one orange barrel there). Nothing there was measured or
  fitted; it is a warning for anything darker than brightness 3.

## The noise look (`seed_empty.py`, camera-matched noise, seeds 1 to 3, the empty train frames)

Raw boxes on the 33 empty train frames the script reads (the 30 in scope and the 3 at brightness 1), base -> version.
No box is on a clean empty frame in any copy.

| seed | Current | No-correction | With-correction | the new boxes |
|---|---|---|---|---|
| 1 | 3 -> 5 | 3 -> 5 | 6 -> 7 | the jar: `lampwarm6_glass_neg_02` (all three), `lampmid3_glass_neg_02` (Current, No-correction) |
| 2 | 1 -> 4 | 4 -> 6 | 6 -> 8 | the jar: `lampwarm6_glass_neg_02` (all three), `lampmid6_glass_neg_02` (Current, two boxes); a blue box on `lampwarm1_wood_neg_02`, a brightness-1 frame (No-correction, With-correction) |
| 3 | 2 -> 6 | 5 -> 7 | 6 -> 7 | the jar: `lampwarm6_glass_neg_02` (all three; two boxes on Current), `lampmid6_glass_neg_02` (Current), `lampmid3_glass_neg_02` (No-correction, drawn by stage 12); a blue box on `lampwarm1_wood_neg_02` (Current) |

The pre-registered noise look asks for no clean-empty box (holds on all three copies) and not more boxes than the
base on two of the three copies (**fails on every base**: more on all three). Under noise the jar is boxed under the
mid lamp too, not only under the warm one, and a brightness-1 empty frame gets a blue box in two copies.

## Dave's two frames (looking only; `dave.md`)

Nothing changes on either frame, for any base. About a tenth of the stripe points are dark windows (11 % and 10 %),
and the strongest dark-band reading in them is 0.43 and 0.48 against the floor of 1.15: no candidate. Dave's missed
orange barrel is lit above and shaded below; its bands are not under the brightness floor. This item does not touch it.

## Verdict against the plan

One round, nothing changed after the judged run. **No version passes the pass rule,** and the noise look fails on
every base. The pre-build stop condition was passed on a count that was too kind (above); the judged numbers are
reported as they came out and say the same thing the corrected count does. The gain is real and clean on
the barrels (+2.00, +2.00, +1.50 placements; 8, 8 and 6 barrels gained, none lost; no clean-empty box) and rests on
four frames of one place, three of them under one light (`lampmid3_ottoman_core_01`, `_touch_01`, `_clutter_01`, and
`lampwarm6_ottoman_touch_01`; on With-correction three frames, without `_clutter_01`). It fails on boxes off a barrel (+0.60 against 0.5; +1.60 on
With-correction) and on one box on a cluttered empty frame, all on the jar at the glass table.

## Next (not done; each needs its own plan)

1. Ask DARK and RATIO of a neighbourhood, not of a point: a point counts only when the strongest reading within the
   predicted box also passes RATIO. On the stored candidates that leaves no place off a barrel; it has to be
   pre-registered and judged, and the jar is the frame to watch.
2. Stage 12 on With-correction learns from the new boxes on the glass table. Any second round should be judged on
   No-correction first.
3. The dim-light gain is one place. The next shoot could add a second dim place (a dark table under the dim lamp)
   before any number here is trusted.

## Cautions

- **Small and local.** 8 barrels, 4 frames, the ottoman. 5 to 9 noise spreads strong on the weaker side: under noise
  they will come and go. Only the clean photos and three noise copies of the empty frames were run here; no full check.
- **The two added conditions were chosen in sample** (`PREREG.md`), and the build showed the count they were chosen
  on was too kind.
- The noise model's scene class is read per frame (`camnoise.scene`); a re-shot copy of a bright frame reads as dim,
  which makes the noise floor higher there, not lower.
- The new reading adds about 125 ms a frame to stage 11's mask step (27 -> 152 ms, the median of six frames, timed
  while other jobs were running). Speed was not a constraint.
- `contrast_dark.py` imports `camnoise` (an eval module) for the noise model's numbers.
- **The branch is behind `wip/versions`.** It was cut at b5d1dbbc; `wip/versions` has since taken five commits (M1a,
  M6), which change `experiments/2026-12-04_color/arms.py` and do not touch `contrast.py` or `stack.py`. Every number
  here is from the tree at b5d1dbbc plus this item. Nothing was run on the merged tree, and nothing was merged.

## Paths

`experiments/2026-12-20_m2_dark_bands/`: `PREREG.md`, `measure.py`, `tables.py`, `look.py`, `scene_flip.py`,
`run_clean.sh`, `compare.py`, `built_cands.py`, `dave.py`. `results/2026-12-20_m2_dark_bands/`: `measure.md`,
`measure.json`, `noise.json`, `compare.md`, `built_cands.md`, `dave.md`, `seed_empty_cal_{1,2,3}.txt`,
`clean_vs_Current/`, `clean_vs_No-correction/`, `clean_vs_With-correction/`. Code: `src/barrels/contrast_dark.py`,
`ContrastConfig.x_dark*` in `src/barrels/contrast.py`, `tests/test_contrast_dark.py`. Versions:
`experiments/versions/specs/*+dark-band-channel*.json`.
