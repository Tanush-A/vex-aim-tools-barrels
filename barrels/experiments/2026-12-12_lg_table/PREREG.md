# L-g: the table from the bottom rows, after the close-up check (plan, written before anything was measured; 2026-12-12)

**Asked by:** `docs/TODO.md`, "Next logic block", row L-g (Tanush's idea, 2026-12-12). Branch `wip/exp-lg-table`, from
`wip/versions`. Not merged.

**The idea.** The camera looks down at the table, so the bottom rows of a frame are table unless a barrel is close. The
v1 table prior read those rows blindly and was dropped because a close-up fills them (DECISIONS 2026-10-20, EXPERIMENTS
2026-10-22: harmless at k 1.5, catastrophic at k 3 on the close frames). Here the rows are read **after** the detector
has its boxes: found barrels and close-ups are masked out, and the reading counts only when enough clean table is left.
Two uses: (1) a frame-level safety switch for wider color ranges; (2) the "table" of the body-against-table proposer.

**Rules kept.** Train frames only (the judge's lists; `judge.load_frame` refuses the rest). No new data, nothing
learned. Brightness 1 (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out of every number; brightness 3 is in.
Dave's two frames (`~/Downloads/robot_snap0.png`, `robot_snap2.png`) are for looking only: no number is chosen from
them. Defaults unchanged: `today` stays 168.08 and identical to `pipeline.detect_frame`; `python -m pytest` passes.

## 1. The reader (`src/barrels/tablerow.py`, commit `3236e8d`, before anything was measured)

`read(rgb, boxes, cam, cfg) -> TableRead`. Inputs: the picture and the detector's boxes. Never labels. Every number was
picked before any frame was read, for the reason beside it:

| number | value | why |
|---|---|---|
| `band_rows` | 96 | the bottom fifth of the frame: the table 33 to 48 mm ahead of the camera |
| `margin` | 0.25 | a box is grown by a quarter of its width at the sides and above (the side-box gap of `bodytable`) |
| `below` | 0.5 | and by half its height below: shadows and reflections lie under a barrel |
| `big` | 1.5 | a box over 1.5 barrel widths wide for its bottom row is a close-up (a held barrel, a bottom drawn too high) |
| `clip` | 250 | glare is not read (stage 11's own limit) |
| `min_share` | 0.25 | "enough clean table": a quarter of the band (160 of 640 columns) |
| `cells`, `cell_min` | 8, 0.25 | eight column blocks, to say how uneven the table is; descriptive only |

A close-up (a box reaching the band, or big for its row) takes its columns, grown by the margin, out of the whole
band. `ok` = at least `min_share` of the band is left. The color: the median R, G, B; the median hue (around the
circle), saturation and brightness in OpenCV units; spreads (half the 16th to 84th percentile distance).

## 2. Step 2: measure, no change (`measure.py`, `danger.py`)

### 2a. Is the reader right?

- **Truth, for measuring only:** the same band and the same masking rules, but with the LABEL boxes in place of the
  detector's. Its median color is the true table color of that frame. "Truth ok" = it keeps `min_share` of the band.
  Things that are not barrels (a hand, clutter) have no label, so they count as table in the truth as well.
- **Box sources:** `none` (no boxes: the v1 prior's reading, the reference for what the close-up check buys), `b10`
  (stages 1 to 10 on the fixed colors, `detector.detect(pipeline.segment(frame))`: the boxes a color-step switch can
  have), `today`, `C1s`, `N10S1` (the stored clean boxes `results/versions/<name>/boxes.json`, checked against a
  fresh run on six frames each).
- **Per frame and source:** reader ok or not; truth ok or not; the distance between the two colors:
  `d_ab` = the distance in (log R/G, log B/G) of the two median colors (offset 8, as `bodytable`), `dS` and `dV` =
  the differences in median saturation and brightness, `dH` = the hue difference around the circle (reported only
  where the true saturation is at least 30).
- **A reading is WRONG** when the reader says ok and one of: the truth is not ok; `d_ab` > 0.10; `dS` > 15. (0.10 is
  a fifth of stage 11's margin 0.5; 15 saturation units is about a third of the gap between the fixed and the wide
  blue floor, 113 and 60.) A reading is LOST when the truth is ok and the reader is not.
- **Cause of each wrong reading**, by rule, then by eye: "close-up missed" (a label box that the close-up rule takes
  has at least half of its band columns still in the reader's mask); "barrel part read" (label-box pixels are at least
  2 % of the pixels read); otherwise "other", looked at one by one (a shadow, a table edge, clutter).
- **Stop condition for the reader (fixed now).** With brightness 1 left out: if the reader is WRONG on more than 5 %
  of the frames where it says ok, with the boxes a use would have (`b10` for use 1; the base version's boxes for use
  2), that use stops. If the reader says ok on under half of the frames with `b10`, use 1 stops.

### 2b. The table's color by place

Per place and condition: the true table's median hue, saturation and brightness (median over the frames, and the
range), and the reader's with `today`'s boxes, next to the color windows: fixed orange hue 3 to 13, S at least 140;
fixed blue hue 103 to 119, S at least 113; wide (N10S1's `sized.win`) orange hue 3 to 20, blue hue 95 to 119, blue S at
least 60. Also `in_wide`: the share of the read table pixels the wide windows paint.

### 2c. Does the table reading predict danger?

**Danger, per frame**, in two families (the wide windows are N10S1's: `o_hi` 20, `b_lo` 95, `b_s` 60):

- family N (the color step reads the corrected picture): `N_core` = N10S1 without `sized`; `N_patch` = N10S1;
  `N_wide` = N10S1 with the wide windows frame-wide (spec key `color`) in place of `sized`.
- family C (the color step reads the original picture): `C_core` = C1 (C1s on one clean photo); `C_patch` = C1 +
  N10S1's `sized`; `C_wide` = C1 + the wide windows frame-wide.
- `px_wide`: pixels under the gate row that the wide windows paint and the fixed ones do not, on the picture the
  family's color step reads, outside every label box grown as the reader grows a box. `px_patch`: the same for the
  pixels the patch rule keeps.
- `box_patch` = boxes off a barrel (`counting`: wrong color, second, on nothing) of `X_patch` minus `X_core`;
  `box_wide` = of `X_wide` minus `X_core`. `found_patch`, `found_wide`: the same differences for barrels found (the
  benefit side).
- A frame is **unsafe for the patches** when `box_patch` > 0, **unsafe for frame-wide** when `box_wide` > 0.

**Nearness of the table to the barrel colors, from the reading** (reader with `b10` boxes, on the picture the
family's color step reads; no label is used):

- `in_wide`: the share of the read table pixels that the wide windows paint (either color). The primary measure.
- `S`: the table's median saturation.
- `hue_gap`: the distance around the circle from the table's median hue to the nearer wide window (0 inside one).

**The table:** per place and condition, the medians of the three nearness measures beside the sums of the four danger
numbers and the two benefit numbers. Over the frames (brightness 1 out, reader ok): Spearman's rank correlation of each
nearness measure with `px_wide`, `px_patch`, `box_patch`, `box_wide`. Whether this is good enough for a switch is
decided by the rule of step 3, written before any judged run.

### 2d. The bottom rows against the table beside a barrel (for use 2)

For every labelled barrel whose side boxes can be read (`bodytable.read_box` on the label box, the other label boxes
as neighbours): the side boxes' `q` = log((R+8)/(B+8)) minus the bottom-row table's `q` (reader with `today`'s boxes),
by place and condition: median, 10th and 90th percentile. And the barrel's score against the bottom-row table beside
its score against the side boxes. If the bottom rows are lit differently from the table beside the barrels, this shows
it before anything is judged.

### 2e. Dave's two frames, looking only

What the reader returns on `robot_snap0.png` and `robot_snap2.png` with the boxes of `today`, `C1s` and `N10S1` and
with no boxes: ok, share, color, `in_wide`. Printed in the entry. No number is chosen from them and they are in no
table that decides anything.

## 3. The two uses

Written as an amendment below, after step 2 and before any judged run: the rule of each use, its numbers (chosen on
train leaving one place out), the pass rule and the stop conditions.

---

## Amendment 1 (2026-12-12, after step 2; written before `switch.py` ran and before any judged run): how the two uses are decided

### What step 2 showed (tables: `results/2026-12-12_lg_table/measure.md`, `table_by_place.md`, `danger.md`, `dave.md`)

- **The reader.** 231 frames with brightness 1 out. With no boxes (the v1 prior) it is WRONG on 23 frames (10 %), every
  one a close-up read as table. With the boxes of stages 1 to 10, of `today` or of `C1s`: ok on 227, WRONG on 8 (3.5 %).
  With N10S1's boxes: ok on 222, WRONG on 1 (0.5 %). On the corrected picture (`b10c`): ok on 224, WRONG on 3 (1.3 %).
  Where reader and truth are both ok the two colors are the same to within 0.083 (saturation within 8 to 13). The
  reader's stop condition (5 %) is not hit for either use.
- **The patches are already safe on the train frames.** N10S1's wide windows in barrel-sized patches add a box off a
  barrel on 0 of 231 frames in family C and on 2 of 231 in family N (and remove one on 2). Frame-wide, the same windows
  add boxes on 38 frames in each family (+48 and +56 boxes).
- **The table reading follows the paint, not the boxes.** Rank correlation of `in_wide` with the pixels the wide windows
  add off a barrel: 0.76 (C), 0.46 (N); with the boxes frame-wide windows add: 0.27 and 0.08.

### Use 1: the switch is chosen and tested by `switch.py`, on the step 2 numbers only (no detector is run)

Three switches. A frame's **gain** is barrels found minus boxes off a barrel, of the "on" side against the "off" side
(per frame, not per placement; `danger.json`):

| switch | when the table says safe | otherwise | gain per frame |
|---|---|---|---|
| `N_patch` (the wide ranges exist: N10S1) | N10S1's patches | fixed colors only | `found_patch` - `box_patch`, family N |
| `C_patch` (they do not: C1s + patches) | N10S1's patches on C1 | fixed colors only (C1) | `found_patch` - `box_patch`, family C |
| `N_wide` (more than the patches, where the table allows) | the wide windows frame-wide | N10S1's patches | (`found_wide` - `found_patch`) - (`box_wide` - `box_patch`), family N |

**The rule's shape:** one limit on one number of the reading. Safe = the reader says ok and: `in_wide` at most t (the
primary measure of 2c), or `S` at most t, or `V` at most t (a dark table, as Dave's), or `hue_gap` at least t. No
reading (not ok) = not safe. The limits tried: every value between two neighbouring values seen on the fitting frames,
plus "never safe" and "always safe".

**Leaving one place out.** For each of the 10 places: on the frames of the other 9 (brightness 1 out), the limit with
the largest summed gain; ties go to the limit that calls fewer frames safe. That limit is then applied to the held-out
place. The held-out total = the sum over the 10 places of the gain on the frames the held-out limit calls safe. Beside
it: "always" (the sum of every frame's gain) and "never" (0).

**Stop condition (a number, fixed now).** A switch GOES ON only when, for its best measure, the held-out total is at
least 3 above "always" AND at least 3 above "never" (3 barrels-or-boxes: below that nothing could show against the
judge's margins). Otherwise the switch STOPS: the reading does not separate safe from unsafe places held out. The
measure is the one with the best held-out total; a tie goes to `in_wide`. Four measures are tried for each switch, so a
GO by one measure only, by under 5, is reported as weak.

**If a switch goes on:** its judged version uses the limit fitted on all 10 places, and the entry says how far the ten
held-out limits are from it. Versions: `N10S1_tg` (N_patch), `C1s_tg` (C_patch: C1s + `sized` with the rule),
`N10S1_tw` (N_wide). The reader reads the picture the color step reads, with the boxes of stages 1 to 10 on the fixed
colors (`tablegate.py`).

### Use 2: the bottom-row table in the body-against-table proposer (`bodytable.ProposeConfig.x_table`)

Nothing is fitted, so nothing is left out: the floor stays the proposer's own 0.5, and the reader's numbers are those
of section 1. The table is `tablerow.read(picture, the version's boxes)`; when the reader has too little clean table
the proposer runs as it does today (side boxes alone). Two rules, each judged on its own:

- **`ref`, the reference:** the body must stand out by 0.5 from the bottom-row table, in place of the two side boxes.
  Hypothesis: it adds barrels that have no readable side box (step 2d: 66 of the 79 labelled barrels without a side box
  have a bottom reading) and barrels beside a darker or redder patch of table; it may add boxes where the table near
  the robot is lit differently from the table beside the barrel (2d: the side boxes read 0.16 to 0.27 lower in q than
  the bottom rows on the wood desk, the pale wood, the white and gray tables, and 0.16 to 0.20 higher on the bath tile).
- **`also`, the extra check:** the body must stand out by 0.5 from the side boxes AND from the bottom-row table.
  Hypothesis: fewer weak proposals, so fewer boxes that come and go under noise, at the price of a few barrels.

Versions: `C1s_tr`, `C1s_ta` (C1s with `body.x_table` = `ref` / `also`; base C1s), `N10S1b_tr`, `N10S1b_ta` (N10S1 + the
proposer, `N10S1_q2p`, with the same; base N10S1, and `N10S1_q2p` is run beside them as the like-for-like reference).

**Stop conditions for use 2.** The reader's (section 2a): not hit (3.5 % with C1s's boxes, 0.5 % with N10S1's). None
other: both rules are judged once. No round 2 unless its reason is written here, dated, before it runs.

### The pass rule (both uses), by `experiments/versions/check.py`, under the old and the camera-matched noise

A version **passes** when all hold, under both noise models:

- against `today`: clean PASS; no noise seed FAIL; the count gate PASS; the flicker clause PASS; no box on a clean
  empty frame in any run;
- against its base (C1s or N10S1): clean not FAIL and no noise seed FAIL (PASS on the clean frames and on every seed =
  "better than its base"; otherwise "no clear difference from its base", with the barrels gained and lost).

**Honest outcomes that are not "better than its base":** for `also` and for a gate, which mostly remove things, "no
clear difference from its base with fewer boxes off a barrel and fewer stray boxes that come and go" is the good
outcome, and is reported as that. For `ref`, "no clear difference with barrels gained, none lost and no rise in boxes
off a barrel" is reported as promising, not as a pass.

---

## Amendment 2 (2026-12-12, after `switch.py`, before any judged run): use 1 stops; use 2 is judged as registered

### Use 1: every switch hits the stop condition of Amendment 1 (`results/2026-12-12_lg_table/switch.md`)

| switch | always on: gain (barrels, boxes off a barrel) | best measure, held out | against always | against never | verdict |
|---|---|---|---|---|---|
| `N_patch` (N10S1's patches, gated) | +14 (+14, +0) | `in_wide`: +14 | +0 | +14 | STOP |
| `C_patch` (C1s + patches, gated) | +9 (+7, -2) | `hue_gap`: +8 (the rule is "always safe") | -1 | +8 | STOP |
| `N_wide` (frame-wide where the table is safe, else patches) | -54 (+2, +56) | `in_wide`: +0 (the rule is "never safe" in every fold) | +54 | +0 | STOP |

- **The patches need no switch on these frames.** They add a box off a barrel on 0 (C) and 2 (N) of 231 frames, and
  both of those frames have a table the reader calls safe (`in_wide` 0.000). The barrels the patches gain are mostly on
  the wood desk (+7 of +14 in N, +7 of +7 in C) and the black table (+5 in N): the wood desk is the table nearest to
  orange. A switch that turns the patches off on a table near the barrel colors would remove those gains and no box.
  Held out, the best rule is "always safe" or one frame short of it.
- **Frame-wide wide windows are not made safe by the table reading.** They add boxes on 38 frames; on 15 of those the
  table reads as far from the barrel colors as a table can (`in_wide` 0.000: the white tables, the bath tile on the
  corrected picture, the glass table's jar frames): the boxes come from walls, doors, jars and tiles above the bottom
  rows. Fitted on all ten places the best rule is "a dark table, V at most 32.5" (+5), which is the ottoman alone; with
  the ottoman held out no rule is found, and the held-out total is 0.

So **no version of use 1 is judged** (`N10S1_tg`, `C1s_tg`, `N10S1_tw` are not built). The measuring tables are the
result. The switch code (`tablegate.py`, the `table` key of `sized`) stays in the branch, off by default.

### Use 2: judged as registered in Amendment 1, nothing changed

Versions (specs committed with this amendment): `C1s_tr`, `C1s_ta`, `N10S1b_tr`, `N10S1b_ta`; `N10S1_q2p` is run beside
them. One command per noise model (`run_checks.py old`, `run_checks.py cal`), each three calls of `check.py`:
the five versions against `today` (pass rule, six seeds, count gate, flicker clause), the two C1s versions against C1s
and the three N10S1 versions against N10S1 (`--skip gate,flicker`). Results: `results/2026-12-12_lg_table/versions_old`,
`versions_cal`, `vs_C1s_old`, `vs_C1s_cal`, `vs_N10S1_old`, `vs_N10S1_cal`.

---

## Amendment 3 (2026-12-13, before the next judged run): the checks are staged. Reason: compute, not results

**Why.** The coordinator's compute triage of 2026-12-13: with one OpenCV thread a frame costs 2 to 3 times the planning
figure, and a three-version full check under one noise took 5.6 hours of a shared slot. The five-version full check of
Amendment 2 (`run_checks.py old`) waited 5.5 hours for a slot, ran 4 minutes and was stopped on the coordinator's
instruction before it wrote any result. **No judged number of this experiment existed when this amendment was written.**
The pass rule of Amendment 1 can no longer be run in full for every version. This replaces Amendment 2's commands:

- **Stage 1, every version, clean photos only** (`check.py --clean`: the pass rule on the clean photos; no noise
  seeds, no count gate, no flicker clause), against its base. Against today no second run is made: found is set beside 168.08 and boxes off a barrel beside 3.02, from the same run.
- **Stage 2, ONE finalist for the whole item:** the full check under the old noise (six seeds, the count gate, the
  flicker clause).
- **Stage 3, only if the finalist passes stage 2:** the camera-matched noise, its seeds only (no gate, no flicker).

**Dropped, for compute only:** the six noise seeds, the count gate and the flicker clause for every version but the
finalist; the camera-matched noise for every version (for the finalist: seeds only, and only after a stage 2 pass);
`N10S1_q2p` beyond the clean photos. A version without stage 2 and 3 is reported as "clean photos only", never as
passed or failed.

**Versions at stage 1.**

- Use 2, as registered: `C1s_tr`, `C1s_ta` (base C1s); `N10S1b_tr`, `N10S1b_ta` (base N10S1), with `N10S1_q2p` beside them.
- Use 1: the coordinator asks for every version of both uses on the clean photos. **The verdict of Amendment 2 stands**
  (STOP: no table rule separates safe from unsafe places held out). For the record only, the versions that verdict
  would have built, each with the limit fitted on all ten places (`switch.json`):
  `N10S1_tg` = N10S1's patches only when `in_wide` is at most 0.62265 (base N10S1);
  `C1s_tg` = C1s + N10S1's patches whenever the reader says ok (its best rule held out was "always safe"; base C1s);
  `C1s_p` = C1s + the patches with no switch at all, the reference that shows what the switch itself does.
  `N10S1_tw` is not run: its rule is "never safe", so it is N10S1 itself.

**The finalist (fixed now, before stage 1 runs).** Eligible: against its own base on the clean photos a version gains
more barrels than it loses, has no box on a clean empty frame, and its boxes off a barrel are not up by more than 1.0.
A use 1 version must also find more than its reference without the switch (`C1s_p` for `C1s_tg`; N10S1 for
`N10S1_tg`): otherwise its gain is the patches' own, which is item L-e, not the table's. Among the eligible versions
the finalist is the one with the largest change in found against its base. If none is eligible there is no stage 2,
and that is the result.

---

## Amendment 4 (2026-12-13, written before the stage 1 results were read): no stage 2 or 3 for this item

**Why.** The coordinator's second change of plan, for compute and not for any result: every item of the block hands back
its stage 1 results; the coordinator combines the pieces that pass stage 1 into two finalists (C2 on C1s; N2 on N10S1 +
body proposer + touching boundary + still camera) and gives those two the one full check under both noise models. That
plan and its rule are registered on `origin/wip/exp-c2`, `barrels/experiments/2026-12-13_c2/PREREG.md`.

**So for L-g:** stage 1 only. No version of this item gets noise seeds, the count gate, the flicker clause or the
camera-matched noise here. No version is reported as passed or failed; each is "clean photos only".

**What is reported per version, against its own base on the clean photos:** found, barrels gained and lost, boxes off
a barrel, boxes on clean empty frames, boxes on cluttered empty frames. Two rules are read off those numbers and both
are shown:

- the finalist rule of Amendment 3 (kept as written, though no finalist is run);
- **the coordinator's rule for a piece that adds barrels to enter a combination:** found up by 0.5 or more, gained at
  least three times lost, no box on a clean empty frame, boxes off a barrel up by at most 0.5, boxes on cluttered empty
  frames not up.

The verdict of Amendment 2 on use 1 (STOP) stands whatever its clean-photo numbers are.
