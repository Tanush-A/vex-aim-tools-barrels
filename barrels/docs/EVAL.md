# EVAL.md — how the detector is scored

Foundation doc: the rules change only through a logged decision in `DECISIONS.md`. **Updated:** 2026-12-01 (every condition judged, every place protected, margins re-measured with the contrast numbers and photo noise).

## Now (2026-12-01)

1. **Truth** = one box per physical barrel, the full barrel as if occluders were transparent, clipped to the frame (`DATA.md`, box labels).
2. **A box is right ("strict")** when it has the same color, IoU ≥ 0.5 with the true box, and its bottom edge within **max(3 px, 10 % of the true height)**. Greedy class-aware matching, highest IoU first. Every true barrel counts (hidden, frame-cut, held). Unchanged since 2026-11-02.
3. **Counting (2026-11-26).** Each physical barrel in one arrangement (a **placement**) counts once, by the share of its lights in which it is found. A box on its barrel that fails the strict rule is charged once ("found, box off"), not as a miss plus a false box. Boxes not on their barrel count once per arrangement.
4. **Empty frames.** A box on a *clean* empty frame (nothing orange or blue in it) always fails, in every tool.
5. **Judging a change:** `python barrels/tools/judge.py` gives PASS / FAIL / NO CLEAR DIFFERENCE against today's default, on the ordinary train conditions, with margins measured from changes that mean nothing (below). **Never regress:** `python barrels/tools/report.py --gate` on ten protected sets, one per place.
6. **Test frames** (78 in `data/splits.json`) are opened only in a look planned in advance, with one configuration chosen before. The last look: 2026-11-27 (`results/2026-11-27_test_look/summary.md`). Nothing is tuned on them.

**What is judged (since 2026-12-01).** Every condition is ordinary (Tanush: "the judge should count those now, especially since we are now also comparing against vendor"). The black table, the wood desk lamp ladder (brightness 1 included) and the very dark ottoman are judged with the rest. The classes `extreme` and `excluded` still exist in the code for a condition somebody sets aside later; none uses them today. Judged: 28 conditions, 261 train frames, 219 placements at 10 places (home_white, campus_study, abp_gray, home_wooddesk, home_bathtile, home_glass, home_ottoman, uc_palewood, abp_white, home_black).

**What is measured today** (`pipeline.detect_frame`: hs colors `eb863d84`, the collapsed detector, stripe by contrast). Default: **168.1 of 219 placements** (362 of 537 per frame), boxes not on their barrel 3.0 (`results/2026-12-01_noise_contrast/summary.md`). Until 2026-11-30 the judged set was 17 conditions at 8 places, 154 frames, 172 placements (default then 156.6); verdicts before 2026-12-01 were given on that set, under the margins of their day.

**Current margins** (`results/baseline/margins.json`, made 2026-12-01 at git 30ae402 by `experiments/2026-12-01_noise_contrast/run.py`):

| what | better when | worse when |
|---|---|---|
| found, all places together (placements) | up by more than **5.70** | down by more than **4.75** |
| found, at any one place | — | down by more than **1.00** (all 10 places) |
| boxes not on their barrel (per arrangement) | down by more than **1.60** | up by more than **6.17** |
| boxes on empty frames with clutter | — | up by more than **3.60** |
| boxes on clean empty frames | — | any new one |
| never-regress, each protected set (found / boxes) | — | found **1.00** for all ten; boxes **1.00**, except GLASS 2, PALEWOOD 2, ABPGRAY 3 |

The margins are wider than on 2026-11-27 (+1.00 / −2.79, boxes +2.10) because the noise now also moves the contrast stage and the photo itself. Re-shooting the same photo moves found by +0.2 to +5.7 placements, always up: more than any one-step number change (section 5).

Commands (train frames only; test frames are refused unless a planned look passes `--split test`):

```zsh
python barrels/tools/report.py --places              # every placement once, by place; baseline = "previous" (today without contrast)
python barrels/tools/report.py --places --vendor     # beside the vendor's saved boxes
python barrels/tools/report.py --gate                # never-regress against results/baseline/
python barrels/tools/judge.py --help                 # the pass rule; candidate as model, DetConfig override, callable or fit
```

The sections below are the full statement.

---

## 1. The strict rule (v2, decided 2026-11-02)

A prediction is a `Barrel` (color, box in 640 × 480).

- **Correct** when it has the same color as a true box, overlaps it with **IoU ≥ 0.5**, **and** its bottom edge is within **max(3 px, 10 % of the true box height)** of the true bottom. The bottom edge is what the world map will use; a tenth of the height is a few pixels on a far barrel and about 15 px on a near one. (Tanush 2026-11-02; adjustable only by a logged decision.)
- **Matching:** greedy, class-aware, among eligible pairs, highest IoU first; deterministic.
- **Every true barrel counts.** Hidden barrels are scored on their inferred full box (Dave 2026-10-30), frame-cut ones on their clipped box, held ones like any other. Flags (`occluded`, `truncated`, `held`, `bottom_estimated`) are used only to report errors by case.
- **Reported beside it:** matched IoU; bottom-edge error (px, signed, + = predicted lower; and as a fraction of the height), split by `bottom_estimated`; box width / true width (median and worst: the IoU match alone passes a box 15 % too thin; reported since 2026-11-09); count error; color confusions.
- **Per-frame F1** (mean over the two colors of F1, pooled over frames) is still computed by `eval_det.py` and `tools/eval_boxes.py`; the judged numbers since 2026-11-26 are the placement counts below.
- **Floor:** the connected-components baseline (`detect_cc.py`), never tuned.

Code: `src/barrels/eval_det.py` (`evaluate_frame(..., rule="v2")`, `match_best_first`). `tools/eval_boxes.py --pred DIR --split train --gt-boxes --rule v2` (its default is still `--rule v1`, IoU only, so that October numbers reproduce).

## 2. Counting what was shot (2026-11-26)

Code: `src/barrels/counting.py`. Decision: `DECISIONS.md` 2026-11-26 (merged; Tanush's walkthrough still owed).

- A **place** is a table in a room (`data/conditions.json`). An **arrangement** is one scene at one place, shot under one or more lights (`{scene}_{nn}`). A **placement** is one barrel in one arrangement.
- **A placement counts once.** Shot under k lights and found under j, it counts j / k. Why: the boxes of a scene were copied across its lamp settings and every copy counted as a barrel; the 243 new-condition train barrels were 108 placements at 6 places.
- The count per frame is printed beside it. Every table says what it rests on (lights, frames, barrels, placements).
- Which label box is which placement is read from the labels alone: in every light a box takes the number of the same-colored box it overlaps most in the first frame of its arrangement.
- No winner is named for a single condition (most are 15 placements at one place).

## 3. A misplaced box counts once (2026-11-26)

The strict rule is kept and printed first. Beside it:

- Each true barrel is **found** (strict hit), **found, box off** (a box of its color is on it and fails the strict rule) or **missed**.
- Each box is **on its barrel**, **wrong color on a barrel**, a **second box on a barrel**, or **on nothing**. Boxes on empty frames are "on nothing" and are also counted on their own, clean empty frames apart.
- **On a barrel** = at least half of the smaller of the two boxes lies inside the other. The same test for our boxes and the vendor's. Every pair with IoU ≥ 0.5 passes it, so the states are nested.
- Order: strict hits first (so "found" is always the strict number); then a same-colored box on a barrel takes it, highest overlap first, one per barrel; what is left is a second box, wrong color or on nothing.
- Why not "IoU ≥ 0.5 without the bottom": it keeps the double charge for a box around the visible half of a hidden barrel. Why not "centres within half the true width": it depends on the true width and is not nested with the strict rule. (On the 2026-11-26 frames the centre test agreed on every box: `results/2026-11-26_measure/sensitivity.md`.)

## 4. The vendor (2026-11-18, 2026-11-26)

- `report.py --vendor` scores the robot's built-in detector from the boxes saved with each frame (`DATA.md`, vendor files), by the same rules, on the frames that have a vendor file. Two looser counts (overlap alone; position) are printed beside it and are not the score.
- **On a white table under window or overhead light the vendor is ASSUMED to find every barrel** (Tanush, 2026-11-26). These conditions (home, campus) are marked `vendor_assumed` in `data/conditions.json`, shown as rows of their own with a star on every assumed number, and never put inside a measured total. The mark is ignored as soon as such a condition has a vendor file. The only measured white table is the ABP occlusion set: vendor 24 of 32 strict, 3 more with the box off.

## 5. The noise floor and the margins (2026-12-01)

`python barrels/experiments/2026-12-01_noise_contrast/run.py`; plan in its `PREREG.md` (written before the run); numbers in `results/2026-12-01_noise_contrast/summary.md`. Re-run whenever the default color model, detector or contrast stage changes, or a place is added.

- **The changes that mean nothing.** **A:** the fixed color model with one number moved one step (a hue edge by 1, a saturation floor by 3, the brightness floor by 2; 14 neighbours). **D:** the contrast stage's ten deciding numbers moved one step each way (20). **E:** the photo re-shot: every frame with camera-like noise (one gain from 0.97–1.03 per frame, Gaussian noise of sigma 2 per channel; 6 seeds). This changes the measurement, never the detector: the detector still never changes a pixel. **C:** a check set (12 joint moves of the A and D numbers, 4 more noise seeds).
- **A margin** is the largest change, in that direction, that a neighbour produced at that level, never less than one whole unit (one barrel flipping is the smallest thing that can happen). Levels: all places together, each place, each protected set.
- **Rule 2 fired.** 11 of 16 check neighbours broke the A+D+E margins (more than the 2 allowed), so the margins come from A, D, E and C together.
- **What moves most.** Found, all places: A −1.33 / +2.11, D −1.08 / +2.08, E +0.16 / +5.33, C −4.75 / +5.69. Re-shooting the photo moves found by +0.2 to +5.7 placements, always up: more than any one-step number change. One place moves by at most 1.
- **Clean empty frames stay at 0.** Two joint moves (`check05`, `check10`) put a box on a clean empty frame. The hard line of 2026-11-26 is kept anyway: a deviation from PREREG rule 1, stated in the summary.
- **History.** The first noise floor (`experiments/2026-11-26_noise_floor/run.py`) used only color moves (sets A, B, C). Its margins: 2026-11-26 −10.92 / +4.00 placements; after the slack rule −9.42 / +4.00; with contrast (2026-11-27) +1.00 / −2.79, boxes +2.10. Experiments up to 2026-11-30 were judged with the margins of their day, on 17 conditions / 172 placements.

## 6. The never-regress check (2026-11-18; with a margin since 2026-11-26)

`python barrels/tools/report.py --gate`; code `src/barrels/gate.py`.

- **Protected sets** (`results/baseline/protected.json`): every place since 2026-12-01, ten sets: HOME, CAMPUS, GLASS (5 lights), PALEWOOD, ABPWHITE, BATHROOM (4 lamps), OTTOMAN (4), ABPGRAY, BLACK, WOODDESK (9). One table under several lights is one set, counted per placement. History: HOME and CAMPUS since 2026-11-18; glass, pale wood, ABP white and the cool-lamp bathroom since 2026-11-26.
- **A protected set fails** when its found (strict, per placement) is lower than the stored baseline's by more than its margin, or its boxes not on their barrel are higher by more than its margin. Margins: `margins.json`, `gate` block (today found 1.00 everywhere; boxes 1.00, except GLASS 2, PALEWOOD 2, ABPGRAY 3).
- **Clean empty frames stay strict:** a new box on one fails, in any set. Empty frames with clutter: their boxes, once per arrangement over all train sets, may rise by 3.60.
- **Every changed barrel and box is listed**, pass or fail; a set lower inside its margin is named in the result line.
- **The stored baseline** (`results/baseline/baseline.json`, one line per frame) is replaced with `--save-baseline`, which refuses a run that is lower anywhere, even inside a margin, unless `--force` is given. Re-saved 2026-12-01 (273 frames), gate PASS.
- Run before every merge of main code. To protect another set: add it to `protected.json`, re-run the noise floor, `--save-baseline`.

## 7. The standard pass rule (2026-11-26)

One rule for every experiment (a color idea, a detector idea, a new pipeline): `python barrels/tools/judge.py`, code `src/barrels/judge.py`. No experiment writes its own pass rule.

**What is compared.** A candidate against a baseline (today's default unless said otherwise), both on the ordinary train conditions (`data/conditions.json`: `class` ordinary, the default). Since 2026-12-01 every condition is ordinary. A condition marked extreme or excluded would be run and printed, never judged; none is today. Test frames are refused before any image is opened.

**The clauses** (candidate minus baseline; found = strict, per placement; boxes once per arrangement; margins as in "Now"):

| # | what | worse when | better when |
|---|---|---|---|
| 1 | found, all ordinary places together | down by more than `found_loss` | up by more than `found_gain` |
| 2 | found, place by place | down at one place by more than its margin | (not used) |
| 3 | boxes not on their barrel (on nothing, second box, wrong color) | up by more than `extra_rise` | down by more than `extra_fall` |
| 4 | boxes on empty frames | any more on clean empty frames; with clutter, up by more than `cluttered_empty` | (not used) |

**Verdict.** **FAIL**: any clause worse. **PASS**: nothing worse and clause 1 better; or nothing worse, clause 3 better and found not lower. **NO CLEAR DIFFERENCE**: everything else. It does not mean "no effect"; it means not larger than what a one-step color change does.

**A candidate with fitted numbers is judged leave one place out:** the caller gives `fit(train_stems, held_place)`; for each place it is fitted on the other places and run on the held-out one; the clauses apply to held-out results.

**Output:** `results/<date>_judge_<name>/judge.md`, `judge.json`, `changes.csv`: per place and overall, for both arms, found per placement and per frame, box off, missed, boxes not on their barrel, boxes on empty frames; per condition; the extreme conditions; every barrel gained or lost by name; each clause; the verdict.

**Sanity checks when it was written** (2026-11-26, first-run margins −10.92 / +4.00; `results/2026-11-26_judge/summary.md`): the detector against itself, NO CLEAR DIFFERENCE (required); Tanush's hand thresholds per condition, PASS +23.0 placements (required); 12 unseen joint moves, 10 NO CLEAR DIFFERENCE, 1 PASS, 1 FAIL.

**What it cannot do.** It sees 219 placements at 10 places (172 at 8 until 2026-11-30). A change that helps at one place only can never pass leave one place out (the 2026-11-27 contrast-gaps fixes). A verdict within one unit of a margin is "at the margin": read the list of changed barrels.

## 8. Splits

- **The test set is fixed early and never used for tuning**: no threshold fitting, no sweeps, no "just checking". It is opened only in a look planned in advance (written down first, one configuration), at most once per milestone unless a decision says otherwise (2026-11-09: two looks that week; 2026-11-18: one look at the end of the week).
- **v1 (2026-10-19):** test = 5 home frames (`core_04, edge_02, far_01, neg_03, touch_01`), locked.
- **v2 frames** are assigned **at import, before any method sees them**: `tools/make_splits.py --v2 --filter <robot>_<light>_<surface>` (`splits.assign_holdout_per_scene`): one frame per scene tag that has ≥ 2 frames goes to test, the rest to train; dev stays empty. A stem never moves once assigned.
- **A set where one arrangement is shot under several lights** (since 2026-11-16): the unit is the arrangement `{surface}_{scene}_{nn}`; all its lights share a split (`--by-scene`, `splits.assign_holdout_by_scene`); one arrangement per scene tag with ≥ 2 arrangements goes to test. Otherwise the same barrels in the same places would sit in train under one lamp and in test under another.
- **Tuning** inside train holds out whole places (the judge's leave one place out; earlier, whole scenes).
- **An unseen place** (a whole table × light used for nothing but evaluation) is the generalisation check. The next new place (`TODO.md`, "Next shoot") is the first that no method was shaped on.
- Calibration frames (`calib`, `ruler`, `horizon`) are in no split. Counts per condition: `DATA.md`.
- The `measured` split (mm ground positions, defined 2026-10-28) is deferred with the world map (2026-11-02).

## 9. Protocol

1. Every claim comes from a committed experiment script in `experiments/` with an explicit config, its plan (`PREREG.md`) committed before the first judged run.
2. Outputs go to `results/<date>_<name>/` (small summaries committed, big artifacts ignored).
3. The result is logged in `EXPERIMENTS.md` immediately.
4. Comparisons use the same frames and the same label version; if labels change, re-run the baseline (and the noise floor).

## 10. Implementation

`src/barrels/eval_det.py` (strict rule, matching), `counting.py` (placements, the second accounting), `report.py` + `tools/report.py` (tables, `--places`, `--vendor`, `--gate`), `gate.py` (never-regress), `judge.py` + `tools/judge.py` (the pass rule), `conditions.py` (`data/conditions.json`: place, light, class, `vendor_assumed`), `splits.py` + `tools/make_splits.py`, `eval.py` + `cv.py` + `tools/eval_masks.py` (v1 pixel metrics). Unit tests in `barrels/tests/` cover metric computation, label parsing and IO: eval numbers mean something only if the harness is right; algorithms are judged by the numbers, not by unit tests.

## 11. Record: the v1 pixel metrics (2026-10)

How the first front end was judged. Per pixel, per class (orange, blue) against the masks (`DATA.md`); stripes count as their own color. Precision, recall, IoU; pixels labelled 255 (glare) excluded; reported per condition and micro-averaged; negative frames report the fraction of pixels flagged. v1 selection rule (2026-10-19): mean pooled IoU over in-scope pool frames, leave-one-scene-out over the 16 home pool frames, negative-frame FP rate ≤ 0.5 %, differences < 0.02 = no difference. Superseded for v2 by the strict rule, and for judging changes by the pass rule (decision 2026-11-26).
