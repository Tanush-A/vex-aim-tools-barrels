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
