# PREREG: M2, stage 11's comparison on dark bands (2026-12-20)

Written after step 1 (measuring only, no detector changed) and before any judged run; the detector half of
`src/barrels/contrast_dark.py` (`extend`) and the switch did not exist when this was written. Branch
`wip/exp-m2-dark-bands` from `wip/versions` (b5d1dbbc). Train frames only. No test frame, and
`results/2026-12-20_test_look/` was not used for a frame, a place or a number. No new data, no learned part.
Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) was never opened; brightness 3 is in. Dave's two
frames were not opened before this was written; they are looked at afterwards and choose nothing.

## What was measured (no judged claim)

`measure.py` read the 231 in-scope train frames once (474 labelled barrels, 30 empty frames, 7 of them clean);
`tables.py` wrote `results/2026-12-20_m2_dark_bands/measure.md`. Two readings of stage 11's three bands:
TODAY (per pixel `log((R + 8) / (B + 8))`, pixels darker than 25 left out) and SUMS at offset o (R and B averaged over
the band and the window first, dark pixels read, then `log((mean R + o) / (mean B + o))`), o = 8, 4, 2, 1, 0.

1. **The + 8 does squeeze, but only a little above the brightness floor.** On plain barrels read at one point, the
   reading at offset 8 is 86 to 88 % of the reading at offset 0 in every brightness class from 25 up. It is 70 % where
   the darkest band is under 25 (12 barrels, most of them on the ottoman at brightness 3: 1.03 against 1.45). The
   research note's example (0.95 against 2.12 at a sixteenth of the light) is not what real stripes do: a dark stripe
   read with no offset is 1.45, not 2.1.
2. **What blinds stage 11 on the dark ottoman is its brightness floor, more than the offset.** On the ottoman at
   brightness 3 today's reading is 0.00 at the median (6 of 10 plain barrels have under half of the window readable);
   the sums read 1.00 at offset 8, 1.29 at offset 2, 1.43 at offset 0.
3. **The black table and the lamp-3 sets are not dark-band cases.** Darkest band, median: black table 209 (glare),
   lamp 3 at the wood desk, glass and bath tile 60 (the camera's exposure makes up for the lamp). With no condition
   added, the new reading gives a candidate to no missed barrel at the black table and to 0 or 1 at lamp 3, for
   No-correction at any offset (Current: 0 or 1, and 4 to 8).
4. **The noise formula is right.** The spread of a side under the camera-matched model, by arithmetic
   (`contrast_dark.side_sigma`), against ten re-shot copies of every fourth frame: seen over predicted is 0.85 to 1.00
   at the median in every scene and brightness class. A side on a band under 25 has a spread of 0.07 to 0.13 at
   offset 8 and 0.10 to 0.24 at offset 0 (medians, by scene class and on the barrels); on a band of 100 and up
   0.005 to 0.07.
5. **A floor in noise units does not decide anything.** 3 spreads or 5 spreads give the same candidates within one
   or two. The dark stripes of the ottoman are 5 to 9 spreads strong on their weaker side; the dark places that are
   not barrels are 5 to 16.
6. **Reading dark pixels lets black things in.** At stage 11's own floor (1.15), for No-correction: 7 missed barrels
   get a candidate at offset 8 and 12 at offset 2, against 23 and 33 candidates on places that are not barrels. None
   on a clean empty frame. Almost all of them are at the glass table (`look.py`): a small orange box with a pale blue
   label standing in front of a black bag, the dark band under the jar's gold lid, a blue pen on an orange card. A
   black band reads as neutral (R equals B), and neutral is "bluer" than orange, so black over orange over anything
   pale reads as a blue barrel's three bands. A dim blue barrel reads the same way (its body is R 9, B 9 on the
   ottoman). The difference is how far apart the bands are in brightness.

## What this does to the item's plan (said plainly)

The item's rule was: a smaller offset and a floor per side in noise units, both sides passing. Measured, that rule
alone fails the example stop condition of the brief (it adds more places that are not barrels than barrels, at every
offset). Two conditions were added, **after looking at the train tables**:

- **DARK:** the new reading is used only where the darkest of the three bands is under 25, stage 11's own brightness
  floor (`v_min`). Those are the windows stage 11 mostly cannot read. Everywhere else stage 11's own reading stands,
  untouched. No new number.
- **RATIO:** the brightest of the three bands is at most r times as bright as the darkest (brightness = the mean of
  the band's R mean and B mean). A barrel's bands are two paints in one light. r is not fitted to the traps or to the
  missed barrels: it is **the largest ratio among the plain barrels Current finds** (278 barrels, all places): 2.93.

What is in-sample about them, so nobody has to guess:

- The form of both conditions was chosen with the train traps in view (they sit at the glass table and at ABP white;
  the missed barrels sit on the ottoman). Leave one place out cannot test the form: the two kinds are at different places.
- The brightness measure of RATIO was chosen after seeing two. With the brightest channel instead, found barrels reach
  4.18 and two of the five dim ottoman barrels read 4.25 and 4.32 (out by a hair); with the mean of R and B found
  barrels reach 2.93, the five read 1.79 to 2.66 and the nearest place that is not a barrel 3.88.
- A third guard was looked at and dropped: "only in a dim scene" (the noise model's scene class). It separates the
  clean train photos perfectly and is worthless: a re-shot copy of a bright frame reads as dim (38 of 38 copies under
  the judge's noise, 30 of 38 under the camera-matched noise; `scene_flip.py`), so it would switch off in every noise copy.

## Hypothesis

A barrel in weak light (every band dim, the darkest under stage 11's brightness floor) keeps a stripe that differs
from both body bands by stage 11's own margin once the bands are read as sums with a small offset, and by at least 5
times the camera's noise. Stage 11 misses it because it leaves the dark pixels out and because the + 8 takes about a
third off a reading that dark. A black thing beside bright things is told apart by the brightness ratio of its bands.

## The rule (`ContrastConfig.x_dark`, default off; fields `x_dark_*` appended last)

After stage 11's own candidates are measured and painted (and after the one-sided stripe, where a version has it), in
`contrast.contrast_mask`, so every version gets it through the same switch:

1. Per stripe point: R and B averaged over each band's rows and the counting window's columns, no pixel left out for
   being dark (clipped pixels are); `log((mean R + o) / (mean B + o))` per band; the two sides = body band minus
   stripe band.
2. Per column, the same reading and stage 11's margin (0.5) give the width share, as in stage 11.
3. A point is strong when both sides have the barrel color's sign, each side is at least `strength_min` (1.15) and at
   least k times its own spread under the camera-matched noise model, the window is DARK and passes RATIO.
4. `contrast.find` picks candidates exactly as for stage 11 (width share 0.5, strongest first, a weaker one inside a
   stronger one's box dropped). A candidate whose stripe point lies in a found box or in a stage 11 candidate's
   predicted box (painted or refused) is left alone.
5. Stage 11's own checks (`contrast.measure`: readable, the extent above and below) with dark pixels read. The
   "orange part is reddish at all" check keeps its number (0.8) and is read in this reading's channel (cell means at
   offset o), because the per-pixel offset-8 channel squeezes a dark orange under 0.8.
6. Stage 11's own paint (`contrast.paint`), dark pixels paintable, into the mask stage 11 painted. Stages 1 to 10 then
   run on that mask as they do for stage 11, and a box is only added.

Both sides must pass. Nothing is asymmetric.

## The numbers

| number | value | where it comes from |
|---|---|---|
| offset o (`x_dark_offset`) | 2 | the camera's black level: 1 to 2 counts, neutral (measured 2026-12-09, R6 color 4). With a noise floor per side the offset no longer has to keep noise out. Not fitted. Candidate counts at the other offsets are in `measure.md` (missed barrels for No-correction under the rule: offset 8: 1, 4: 4, 2: 5, 1: 5, 0: 4) |
| spreads k (`x_dark_k`) | 5 | fixed beforehand (the same 5 as R6); 3 gives the same candidates |
| the fixed floor | 1.15 | stage 11's `strength_min` |
| DARK | 25 | stage 11's `v_min` |
| RATIO r (`x_dark_ratio`) | 2.93 | the largest band ratio among the plain barrels Current finds (`tables.found_ratio`); without each place in turn 2.93, except without the pale wood table 2.63 |
| the orange check | 0.8 | stage 11's `orange_min` |

**Leave one place out.** r is the only number read from data. Held out, every place but the pale wood table gets
the same 2.93; the pale wood table gets 2.63 and has no dark candidate under either. So the leave-one-place-out
result is the all-places run, and it is reported as such. This says nothing about the two conditions' form (above).

## At the candidate level, before any build (`measure.md`, "Where the new reading is used")

At offset 2, floor 1.15, 5 spreads, DARK and RATIO: **missed barrels with a candidate / candidates on clean empty
frames / on cluttered empty frames / off a barrel**: Current 5 / 0 / 0 / 0, No-correction 5 / 0 / 0 / 0,
With-correction 4 / 0 / 0 / 0. All of them are on three frames of one place under one light:
`lampmid3_ottoman_core_01` (2 blue), `lampmid3_ottoman_touch_01` (2 blue), `lampmid3_ottoman_clutter_01` (1 orange;
not for With-correction). A barrel on the ottoman is shot under four lights, so five barrels are at most **1.25
placements**. A candidate is not a box: the paint and stages 1 to 10 still have to make one.

## Versions (spec files; the switch is `"contrast": {"x_dark": true}`)

| version | what |
|---|---|
| `Current+dark-band-channel` | Current plus the rule |
| `No-correction+dark-band-channel` | No-correction plus the rule |
| `With-correction+dark-band-channel` | With-correction plus the rule |
| `No-correction+dark-band-channel-offset8` | reference, not a candidate: the same with the offset left at 8 (is it the offset, or the dark pixels?) |
| `No-correction+dark-band-channel-no-ratio` | reference, not a candidate: the same without RATIO (`x_dark_ratio` 0); expected to draw boxes on the glass table's clutter |

## Runs (one heavy command at a time, through the slot wrapper, `--jobs 3`)

```
check.py "Current+dark-band-channel" --clean --out results/2026-12-20_m2_dark_bands/clean_vs_Current
check.py "No-correction+dark-band-channel" "No-correction+dark-band-channel-offset8" "No-correction+dark-band-channel-no-ratio" --base "No-correction" --clean --out results/2026-12-20_m2_dark_bands/clean_vs_No-correction
check.py "With-correction+dark-band-channel" --base "With-correction" --clean --out results/2026-12-20_m2_dark_bands/clean_vs_With-correction
experiments/2026-12-13_c2/seed_empty.py SEED cal <base> <base>+dark-band-channel        # seeds 1, 2, 3: the empty train frames only
```

`compare.py` then writes `compare.md`: found as the judge counts it (219 placements, brightness 1 averaged in) and
over the 231 in-scope frames (`counting.tally`), gained and lost against the base, boxes off a barrel, clean-empty and
cluttered-empty boxes, the dark places apart. No full check here (six noise copies, gate, flicker): the coordinator
runs those on the finalists.

## Pass rule

The entry rule of the finalists' plan (`origin/wip/exp-color-block-finalists`, PREREG of 2026-12-20), against the own
base on the clean photos, brightness 1 out of the count: found up by at least 0.5 placements; gained at least three
times lost; no box on a clean empty frame; boxes off a barrel up by at most 0.5; boxes on cluttered empty frames not
up. Plus the noise look: under the camera-matched noise, on seeds 1, 2 and 3, no box on a clean empty frame, and not
more boxes on the empty frames than the base on two of the three seeds.

## Stop conditions

- **Before the build:** a candidate on a clean empty frame under the rule, or as many candidates that are not on a
  missed barrel as missed barrels with one, on any base. Measured: 0 and 0 against 5, 5 and 4. Go.
- **After the build, before judging:** with the switch off every existing version must give its stored boxes
  (`Current` equals `pipeline.detect_frame` and finds 168.08; `python -m pytest` passes). If not, fix the build, not
  the rule.
- **On the clean photos:** a box on a clean empty frame, or a barrel lost that the base finds, stops that version. It
  is reported as it is.
- **One round.** No number and no condition is changed after a judged run. If the result suggests a change, it is
  written down as a next step, not made.

## What would count as an answer

- Yes: a version passes the pass rule on its base. It then rests on at most five barrels in three frames at the
  ottoman under one light, and that is said next to the number.
- No: no version passes. Then the measuring tables are the result: the offset is a small part of the dark-band
  problem, the brightness floor is the larger part, and lifting it needs a guard against black things that the train
  frames can only fit in sample.
