# R6 ranks 1 and 3: the stripe as a three-channel ratio, and the light's line (plan, written before any frame is read; 2026-12-09)

**Asked by:** the navigator's R6 shortlist (`docs/reports/RESEARCH-2026-12-09.md`, section 6, ranks 1 and 3; in the
main checkout only). Branch `wip/exp-r6-ratio`, made from `wip/versions`. Train frames only (`judge.train_frames()`);
no test frame, no Dave frame, no new data, no learned model, no pixel changed.

**Brightness 1** (`lampcool1_wood`, `lampmid1_wood`, `lampwarm1_wood`) is out: no number is fitted or picked on it.
Every table that pools conditions is shown with brightness 1 left out; where it matters, also with it (report only).

## Part 0: one measuring script, measuring only (`measure13.py`)

Nothing is judged in part 0. The script reads each train frame once.

### Shared definitions

- **Band means.** For a barrel standing with its stripe's middle on image row y, the bands are exactly those of
  `contrast.row_bands` (the stripe band and the upper and lower body bands) over the middle 60 % of the predicted
  width (as `contrast.measure` reads them). In each band: the mean of R, of G and of B over the usable pixels
  (`contrast.usable`: brightest channel at least 25, no channel at 250 or above). A band is readable when at least
  half its pixels are usable. Means first, then logs (no per-pixel log).
- **The ratio vector (rank 1).** v = log(stripe means) - (log(upper means) + log(lower means)) / 2, three numbers;
  remove their mean (that removes shading and exposure, a common factor). Two coordinates remain:
  `a` = v . (1, 0, -1) / sqrt 2 (red against blue) and `b` = v . (1, -2, 1) / sqrt 6 (red + blue against green).
  Length |v| and direction (angle in the a-b plane, degrees) are reported.
- **Boxed barrels.** Every label box on a train frame. Its row y: among the rows `row_bands` accepts, the one whose
  predicted top and bottom are nearest the box's (sum of the two distances); for a box flagged `occluded`, the top
  alone. Its column: the box's middle. A barrel is "clean" when not occluded, not touching the frame's side, and its
  predicted box matches the label (top + bottom distance at most 25 % of the height); only clean, readable barrels
  enter the stop numbers (the rest are in the CSV with their flags).
- **Stage 11 candidates.** `contrast.find` with the strength floor lowered to 0.6 (the low end of the "signal too
  weak" group of 2026-12-02), everything else today's `ContrastConfig`, on every train frame. A candidate is "on a
  barrel" when its stripe point lies inside a label box of its own color, "wrong color" when inside a box of the
  other color only, else "off a barrel". Its ratio vector is read at its own row and column.
- **The traps** (logged in `docs/EXPERIMENTS.md` and the weak-stripe ENTRY on `wip/exp-weak-stripe`): the red-and-white
  package (`campus_light_neg_04`, clean empty), the jar with the gold lid and dark band on the bathroom floor
  (`lampmid3_bathtile_clutter_01`, `lampmid3_bathtile_occl_02`, `lampmid6_bathtile_occl_02`), the cardboard edge
  (`lampwarm3_wood_occl_01`), the cream tin with the blue lid (`window_abpwhite_occlx_15`), the red jar with the teal
  label and the jar with the orange lid on glass (`lampwarm6_glass_occl_02` and the glass frames where an off-barrel
  candidate sits on it), the blue tin. A trap is an off-barrel candidate on one of these objects; which candidate is
  which object is decided by looking at its crop, before any angle is read for the table. Each object counts once
  per frame (its strongest candidate).
- **The daylight reference direction** for barrel color c: the mean of the unit vectors of the clean, readable boxed
  barrels of color c on the home daylight frames (`window_light`), made unit length. A blue barrel's vector is
  expected to point roughly opposite an orange barrel's (the same two paints, the other way round); each color has
  its own reference. The **angle error** of anything of color c is its angle to that reference (0 to 180 degrees).

### Rank 1 table

Per barrel color, per condition (and pooled by light kind): the number of clean readable boxed barrels, the median
and 90th percentile of their angle error, the median length. The same for the on-barrel candidates. Then the
angle error and length of: each trap; the candidates on clean empty frames; on cluttered empty frames; off-barrel
candidates on frames with barrels. Strength is shown beside each.

**Stop condition for rank 1, as a number (fixed now):** with S = the 90th percentile of the angle error of the clean,
readable boxed barrels at the lamp-lit conditions (light kind `lamp` or `mixed`, brightness 1 out; both colors pooled,
each against its own reference), and G = the median angle error of the traps (each object once per frame), **rank 1
stops if S >= G.** Reported beside it (not part of the rule): the package's own angle error against S, and the
share of empty-frame candidates whose angle error is below S.

### Rank 3 table

Per condition: the mean position in the plane (x = log R/G, y = log B/G, logs of band means) of the boxed orange
paint (orange barrels' body bands and blue barrels' stripe bands), of the blue paint (the other way round), and of
the bare table (per frame, the median R, G, B of the usable pixels in rows 240 to 479 outside every label box grown by
15 %; then the mean of the frames' logs per condition). Clean readable barrels only.

The common direction: pool the condition means, brightness 1 out, after centring each paint on its own mean over
all conditions (the paint is the same paint at every place) and each table on its own place's mean (a table is a
surface of its own; only places with at least two conditions). The first principal direction of the pooled points
is the light's line. Reported: (a) the share of each surface's centred variance along the line (orange paint, blue
paint, every table; and per place for the paints, the ottoman's orange named), (b) the angle between the line and
the orange-to-blue direction (blue paint minus orange paint under home daylight, and its median over conditions),
(c) the coordinate across the line: per wood-desk condition, how well a single threshold on it tells orange-paint
pixels from wood-table pixels (the smaller error of the best threshold, both classes weighted equally), and the same
on the orange and wood means.

**Stop condition for rank 3, as a number (fixed now):** **rank 3 stops if the share of the pooled centred variance
along the line is under 0.80, or the share for orange paint or for blue paint (pooled over places) is under 0.70.**

Rank 3's follow-on is not run on this branch (a second agent forks from the `R6 measure 1+3:` commit).

## Part 1: rank 1's follow-on (only if rank 1's stop condition did not fire)

**The rule `q1`** (one rule, fixed now; a version per base, registered as `specs/<base>_q1.json`):

1. Stage 11 also takes candidates of strength 0.6 to 1.15 ("weak"; the floor 1.15 stays the floor for every other
   candidate). Weak candidates come after every strong one (they are weaker), so the strong candidates and their
   paint are today's; a weak candidate paints only pixels still unpainted.
2. **A weak candidate must point along the daylight reference direction of its color**: angle error at most T
   degrees (strict), **and be long enough**: |v| at least L (loose, because the camera's tone curve scales length).
   Its ratio vector is read at its own row and column, as in part 0. A weak candidate failing either is refused
   (reason `direction` or `length`) and paints nothing.
3. Today's guards (`orange_min`, `extent_top`, `extent_bottom`) still apply to every candidate. **The direction test
   replaces no existing guard** and is not applied to strong candidates: one change at a time, and a strong
   candidate is today's answer. Part 0's table reports, for information, how many of today's strong candidates on
   and off barrels would fail the direction test.

**The fitted numbers, and how** (from barrels only, never from traps or empty frames):
- the reference directions: the home daylight frames (`window_light`), as in part 0; in the fold that holds out
  the home white table, the daylight (`window`) frames of the other places;
- T = the 95th percentile of the angle error of the on-barrel candidates (strength 0.6 and up) at the training
  places, brightness 1 out;
- L = half the 5th percentile of their length.

**Judged:** leave one place out with `tools/judge.py --cand-fit` (against `today`; and for `R1_q1` and `N10S1_q1`, a fit
function on top of that version against that version as `--base-callable`). The fit reads part 0's per-candidate CSV,
restricted to the training places' stems. The registered spec carries the numbers fitted on all places, and
`check.py <base>_q1 --base <base> --jobs 3` gives the six noise seeds, the gate (against today) and flicker. Bases:
`today` and `R1`; `N10S1` if time allows.

**Hypothesis (from the report).** With the direction test, the floor of 1.15 can drop and bring back the "signal too
weak" group of 2026-12-02 (26 misses: black table 12, wood 6, ottoman 5, bathroom 3) without the package box on
`campus_light_neg_04` that stopped the weak-stripe line.

**A version passes when all hold:** the clean verdict leave one place out is PASS; no noise seed FAILs (six PASS =
strong, PASS and NO CLEAR DIFFERENCE mixed = weak, said so); the gate PASS; no box on a clean empty frame in any run;
flicker with brightness 1 left out (share of flickering barrels, shown on/off, shown jumps) not above its base's.

**Round 2** at most one, its reason written here before it runs.
