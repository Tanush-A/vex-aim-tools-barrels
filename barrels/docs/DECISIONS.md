# DECISIONS.md — dated decision records

Short records: decision, why, who, alternatives. Newest first.

## Standing decisions — what is in force now (2026-11-09)

| rule | since | entry |
|---|---|---|
| **Image correction is on the table** (white balance, exposure gain, local contrast), judged like any other candidate; it may correct the picture the color step reads (With-correction) or only add boxes (the add-only limit of 2026-12-09 was lifted 2026-12-20); until one is adopted the default path changes no pixel. Was "never correct the image" (2026-10-07) | 2026-12-02 / 2026-12-20 | 2026-12-02, 2026-12-20 |
| **Front end = the hs model** `eb863d84` (hue sector + HSV-saturation floor per class, fit once on the home frames); v1 `afd85483` is history | 2026-11-09 | 2026-11-09 |
| **The stripe is the barrel anchor**; stripeless pieces only where a stripe could not be seen; hardening a–g in force | 2026-11-05 / 2026-11-09 | 2026-11-05, 2026-11-09 |
| **Score = the v2 rule** (IoU ≥ 0.5 + bottom within a tenth of the height, every barrel counts, clean-negative box disqualifies); width ratio reported alongside | 2026-11-02 / 2026-11-09 | 2026-11-02 |
| **Test frames are looked at only when planned in advance**; this week twice (TODO 9b, 10b); nothing tuned on them | 2026-10-19 / 2026-11-09 | 2026-10-19, 2026-11-09 |
| **Scope: any table incl. wood, any light, clutter; upright barrels; frames may be empty**; world map / aivision spec out until Dave says | 2026-10-30 / 2026-11-09 | 2026-11-02, 2026-11-09 |
| **Selection rules are written before a sweep runs**; a rule that picks a regressing config is reported as a rule flaw, not re-picked | 2026-10-19 / 2026-11-08 | 2026-11-08 |
| **Main code is explained before it lands** (pipeline, geometry, detector, eval): plain-English walkthrough Tanush acknowledges; HOW-IT-WORKS in the same commit | 2026-11-02 | `CLAUDE.md` |
| **Docs first, repo is the single source of truth**; every claim from a committed script + `results/` + an `EXPERIMENTS.md` entry; small data in git | 2026-10-14 | 2026-10-14 |
| **Display-only persistence in the live view is allowed** (`BarrelTracker`). **A candidate may read the last three frames of a stopped robot** (the still camera); the default path answers from one image. Was "nothing temporal feeds the per-image answer" | 2026-11-06 / 2026-12-20 | 2026-11-06, 2026-12-20 |

Dated entries below, newest first.

## 2026-12-21 — After the catch-up: both lines stay alive, the empty-frame check and a second try at M3's near miss are a go, the gentler still camera is dropped

Tanush, in the catch-up chat, on the open list of `reports/OVERNIGHT-2026-12-20.md`. Things to note; nothing was run and no code changed.

- **Both lines stay alive.** From now on every new piece is tested on both No-correction and With-correction, even if only one of them is adopted in the end ("keep them both like alive, even if we only adopt one").
- **The occluder edge and the light-following blue:** try them and add them if they work, on both lines. Tanush has not been walked through either yet.
- **The box on a clean empty frame under noise copies: go** (item 4 of the report): many noise copies of the train frames' empty scenes, to find the failure there; no test frame is reopened. For the logic chat, with its own plan.
- **The gentler still camera: dropped.** No second round.
- **M3's near miss: a second try is a go** ("it seems like it might be useful"): No-correction with stage 12's background test at one noise unit, and by the rule above the same on With-correction. Its own plan; the report recommends a stricter bar, since it is a second look at the same frames.
- **The walkthrough:** Tanush has "enough of a walkthrough" from the catch-up for now. No merge was asked for; the rule that main code is explained and acknowledged before it lands is unchanged.
- **Not decided, explained in chat the same day:** the close-up yield on No-correction (what it does, below) and stray boxes as a count or a share (the flicker clause counts stray boxes that come and go against a fixed number taken from Current; a version that finds more barrels also draws more boxes, so the other reading, as put to Tanush in chat, is strays as a share of all the boxes a version draws; the docs name the question and do not define the share; it decides one verdict, `With-correction+occluder-edge`, 48 against a limit of 47).
- **The two close-up rules, read from the code** (`experiments/2026-12-02_stack/stack.py`, `src/barrels/detector.py` on `wip/versions`). *Close-up yield:* before stage 11 runs, the close-up boxes of stage 4 are not given to it as "found already"; when stage 11 paints a stripe of the OTHER color inside such a box, the box is taken out, and it comes back if stages 1 to 10 on the painted mask draw nothing in its place. *Two-color close-up:* in stage 4, a stripeless piece whose body ends inside the frame is still kept as a close-up when, in at least 0.4 of its columns, the other color runs from the body's bottom down to the frame bottom and fills at least half of those rows; its box is then drawn down to the frame bottom.
- **New frames:** Tanush will try to shoot, especially more of Dave's frames.
- **For looking:** a side-by-side page Current / No-correction / With-correction / vendor built from the gallery's pictures (`results/versions/gallery/side_by_side.html` in the versions worktree, not committed).
- **Who:** Tanush, 2026-12-21; logged by Claude Code. **Alternatives:** carry only No-correction forward (rejected: both stay alive); a second round for the gentler still camera (dropped).

## 2026-12-20 — Docs brought in line with the candidates: correction in the color step is allowed, a stopped robot may read three frames

- **Image correction may correct the picture the color step reads, not only add boxes.** With-correction (N2) is built on N10S1, whose correction replaces the color step's picture (`"stack": ["K", ...]` with no add-only wrapper in `experiments/versions/specs/N2.json` on `wip/versions`), and Tanush sent it to the test look on 2026-12-19. That lifts the add-only limit of 2026-12-09 and its rejection of "N10S1 as it is". Both forms stay candidates, judged like any other: pre-registered, `judge.py`, `--gate`, a walkthrough and "understood" before a merge. The default path still changes no pixel.
- **A candidate may read the last three frames of a stopped robot** (the still camera: the median of the last 3 frames with sticky pixels, in No-correction and With-correction). That lifts "nothing temporal feeds the per-image answer" (2026-11-06) for a stopped robot (Dave, meeting 2026-12-04, as logged 2026-12-09: the detector is off while the robot moves). Unchanged: `BarrelTracker`'s persistence is display only, and Current answers from one image. When reading numbers: on a single photo the still camera has one frame and does nothing, so the photo numbers of a test look do not test it; it acts in the noise copies and on recordings.
- **Not a disagreement, noted so it is not read as one:** the train totals come in two counts, of 219 placements. With brightness 1 averaged in (the judge's headline until 2026-12-19): Current 168.1, No-correction 187.0, With-correction 192.6. With brightness 1 out (every headline since 2026-12-19): 172.5, 192.5, 198.5.
- **Docs changed with this entry:** `CLAUDE.md` (the "no image correction" rule, the scope paragraph, the current facts), `PROBLEM.md` (the "Now" block, the v2 method and out-of-scope lines), the standing table above, `STATUS.md`, `TODO.md` (the hidden-barrel count in normal light is M4's: 7 of 127 barrels missed, 6 of them among the 30 flagged hidden; "45/52" was not reproduced). The lines that describe the default path as changing no pixel and answering from one image (`README.md`, `HOW-IT-WORKS-SHORT.md`, `ARCHITECTURE.md`) stay: they are true of Current. The v1 record at the end of `PROBLEM.md` and the dated entries below stay as written.
- **Who:** Tanush, 2026-12-20, after a catch-up read of the docs ("use the recent versions as like the correct ones, especially with correction and with reading 3 frames"); logged by Claude Code. **Alternatives:** hold the candidates to the older rules (add-only correction; one image only), which would rule out With-correction as built and the still camera in both.

## 2026-12-19 — Plain names, speed parked, brightness 1 out of the headline, one test look on both candidates, noise-copy failures do not block

- **Plain names** (Tanush: the codes are hard to recall; names must say what the version is). **Current** = today's detector (`pipeline.detect_frame`); **No-correction** = C2 (the best version that changes no pixel: frame edge, stage 12, box smoothing, body against the table, touching boundary, still-camera filter, the overlap fix, the one-sided stripe, the clump-size rule); **With-correction** = N2 (No-correction's pieces on top of picture correction and wider colors in barrel-sized patches, with the close-up rules). Older codes stay in `EXPERIMENTS.md` as history; a new version gets a name that says what it adds.
- **Speed is not a constraint for now** (Tanush): no candidate is held back for its time per frame until the detector works well enough; speed comes back later.
- **Brightness 1 is left out of every headline number** (it was already out of scope; the judge's headline still averaged it in).
- **One planned test look on both No-correction and With-correction**, Current and the vendor beside them.
- **A failing noise copy does not block a candidate** when the base version fails it too; it goes on the fix list.
- **Who:** Tanush; logged by the navigator.

## 2026-12-09 — After the meeting with Dave (2026-12-04): normal places, add-only correction, versions side by side

- **Goal:** as many normal places as possible; extreme ones out (a very orange, brightly lit table). Most of what is left is the color step: open exploration, plus research into color constancy, adaptive thresholds and classic non-neural methods (Dave: people adapt, so there is a way; the adaptive thresholds we tried were shallow).
- **Image correction is add-only:** today's colors keep their boxes; the corrected picture only adds where nothing was found (Tanush is skeptical of correction: it adds false barrels). Replaces "correction for the color step" (S3F's mode K) as the way correction may be adopted. *(Lifted 2026-12-20: With-correction corrects the picture the color step reads; see the entry of that date.)*
- **Versions side by side:** every judged detector version stays runnable by name with its own gallery tab; new ideas are tried on more than one version.
- **Flicker** is judged on still frames only (Dave: the detector is off while the robot moves) and becomes part of the gate.
- **Light in scope:** brightness 1 out for now; brightness 3 in (corrected by Tanush the same day). Updates 2026-11-29, which had put dim light in scope.
- **No new data for now** (Tanush's time). The logic chat triages its own work from one message.
- **Who:** Tanush with Dave; logged by the navigator. **Alternatives:** adopt N10S1 as it is (rejected: its main gain rests on correction replacing the colors).

## 2026-12-02 — Image correction is on the table; a long logic block

- **Decision (Tanush, 2026-12-02):** "the whole thing abt image correction, its on the table now. dave js said it as an initial thing super long ago cuz it was too complex for the time when we had other ideas." Correcting the picture before the color step (white balance, exposure gain, local contrast) is now a candidate like any other: pre-registered, judged with `judge.py` (leave one place out when anything is fitted), `--gate`, no test frames, merged only on Tanush's "understood". **To tell Dave** in the next email.
- **Still out:** learned models (a depth map from one picture would need one).
- **Same day, the block Tanush asked for** ("go crazy, come back with what works"): four experiment branches, each pre-registered: contrast-gaps re-judged under the 2026-12-01 eval; image correction on today's detector; stage 12, a round after stage 11 that paints with the colors of barrels found in the same frame (the close-up and hidden cases); weak stripes painted and checked by the stage 1-10 re-run (fix 2, Tanush's version).
- **Alternatives:** keep the rule (it cost about 4 barrels on 2026-11-27, before contrast; unknown since).

---

## 2026-11-29 — Dim, warm and glare light are ordinary places, not parked extremes (Dave, meeting 2026-11-27)

**Decision:** light that is a little dark (dark, but a person sees fine), too warm, or has glare is now a place the detector should work. The parked list (orange wood under a lamp, black-table glare, brightness 1, ottoman mid 3) is reopened and judged like any other place. The stripe by contrast is the main tool for it. **Unchanged:** never correct the image; never regress on the protected sets beyond the noise margin; no false boxes.
**Why:** Dave: these are places someone might work. **Who:** Dave with Tanush; logged by the navigator. **Alternatives:** keep them parked (rejected by Dave).

## 2026-11-27 — Stripe by contrast is the default's last stage; the slack rule is plain code

- **Decision:** the default path is `pipeline.detect_frame`: fixed colors, the detector (with the seam reading of thin stripes), then stripe by contrast (a band redder or bluer than the body above and below it at the size its row predicts; that barrel's own colors painted inside its predicted box; boxes only added).
- **Why:** held out by place it found 155.3 of 172 against 133.8, 64 gained, none lost; combinations with the other passing ideas added nothing above the noise. Test look 2: vendor frames 15 → 18 of 32 (vendor 23).
- **Who:** Tanush, 2026-11-27 ("we're go on adopting stripe by contrast"; "understood" on the slack rule).
- **Alternatives:** painting contrast into the fixed mask (failed on boxes); fusion of all methods (+1.8, inside the noise); white balance (forbidden by the 2026-10-07 rule; measured for Dave only).

## 2026-11-26 — How results are counted and judged (merged 2026-11-26 while Tanush is away, on his word to do the measurement step without a go; the walkthrough is still owed)

- **Proposed** (each follows a decision Tanush took on 2026-11-26; the numbers and definitions are the new part):
  1. **Counting.** Results are reported per placement and by place, with the placements each number rests on. The
     count per frame stays beside it. The strict v2 rule is unchanged.
  2. **A misplaced box counts once.** A box is on a barrel when at least half of the smaller of the two boxes lies
     inside the other. Strict hits first; then found with the box off; boxes left are wrong color, second box or on
     nothing. The same for ours and for the vendor.
  3. **The vendor on white tables** is shown as an ASSUMED row (home, campus), never inside a measured total.
  4. **Margins are measured, not chosen:** the largest change, per direction, that a change which means nothing (one
     step of one color number, or several at once) produced at that level; never less than one whole unit. Stored in
     `results/baseline/margins.json`; re-measured when the default changes.
  5. **Never-regress with a margin.** Protected sets judged on totals; a set fails only beyond its margin (1 placement
     and 1 box; the cool-lamp bathroom 5 placements); every changed barrel listed; a new box on a clean empty frame
     still fails outright. Protected from now on: HOME, CAMPUS, the glass table, pale wood, the ABP white occlusion
     set, the bathroom under the cool lamp. The stored baseline is not replaced by a lower run without `--force`.
  6. **One pass rule for experiments** (`tools/judge.py`): PASS / FAIL / NO CLEAR DIFFERENCE from the four clauses of
     `EVAL.md`; fitted candidates leave one place out.
- **Why.** The review: sample sizes 3 to 5 times smaller than they looked; a comparison with the vendor that depended
  on a double charge; a gate and pass rules tighter than one hue unit.
- **Alternatives, and what was not taken.**
  - *"On a barrel" by IoU ≥ 0.5:* keeps the double charge for a box around the visible half of a hidden barrel.
    *By center distance:* depends on the true width and is not nested with the strict rule. On today's frames the
    chosen test and the center test agree on every box.
  - *One margin for both directions* (as first registered: 10.92 placements). Not taken, because no change that means
    nothing gained more than 4.00. **This choice changes one verdict** (the light rule C2: PASS instead of NO CLEAR
    DIFFERENCE). If you prefer the cautious version: one line in `margins.json` (`found_gain`), or use the block
    `as_first_registered`.
  - *The 90th percentile instead of the maximum:* a rule with four clauses would then call one or two changes that
    mean nothing in every clause.
  - *Not extending the protected list* (the review's advice: these sets were picked where we beat the vendor under a
    contested rule, and a list that only grows makes every change harder). Extended anyway, as the final report of
    2026-11-25 proposed and as this task asked; the two objections are answered by the form: a set under five lights
    counts 15 placements, not 75 barrels, and a set fails only beyond a margin. To drop a set, delete its line in
    `protected.json`.
- **Known weak points.** 172 placements at 8 places: a gain under 4 placements is invisible. The ABP gray table has a
  margin of 6 of 16. The rule called 2 of 12 unseen changes that mean nothing. The neighbours of the fixed model are
  small real changes, not random noise.
- **Who.** Proposed by Claude (measurement session, 2026-11-26) on the lines Tanush set that day. Awaiting the
  walkthrough.

## 2026-11-26 — After the review: the order of work, labels, never-regress, the vendor on white, calibration

- **Decision:**
  1. **Order of work:** merge `wip/final`, then the detector map, the measurement fixes, the collapse of the detector, then the experiments; while Tanush is away no step waits for a go, and every experiment sits on its own branch.
  2. **The verify step is understood** (both checks); `wip/final` is merged into `barrels`.
  3. **Labels:** Claude proposes every box and every threshold label from the picture (never from a detector's output); Tanush reviews briefly and adjusts.
  4. **Never-regress is a principle with a margin**, not a strict rule: a change may not make the protected sets worse by more than the amount a meaningless change moves them.
  5. **Pass rules for experiments are loosened** to above that same noise.
  6. **The vendor counts as 100 % on a white table under window or overhead light.** An assumption, not a measurement; every table that uses it says so.
  7. **A calibration step is allowed for data collection only** (a shot with known barrels that tells us the light of a place); not as a step of the robot's run.
  8. **Accepted as an edge case:** one tall box around a same-colored barrel standing straight behind another (`occlx_10`).
- **Why:** the review (`TODO.md`, "Now") found that the detector's logic could no longer be followed check by check, that the pass rules rejected changes smaller than their own noise (one barrel is about 0.03 of a condition's score against a 0.02 limit; the hand thresholds, with 70 more barrels found, failed), and that lamp settings had been counted as samples (243 train barrels are 108 placements at 6 places).
- **Who:** Tanush, 2026-11-26 (reviewer session).
- **Alternatives:** keep the strict never-regress rule (rejected: it turned down a better camera calibration over one barrel); measure the vendor on a white table first (postponed: no shoot this week).

## 2026-11-24 — Labels may start from Claude's proposals; Tanush checks every frame

- **Decision:** box labels and slider labels may start from values a Claude session proposes by looking at the picture (and, for slider labels, at renders of the painted pixels under a few settings). Tanush checks and corrects every frame before it counts. Never from our detector or the vendor's (both are scored against these labels). Proposals live in `_boxes_proposed.json` / `_hs_proposed.json`, which no eval reads; the saved label records that it started from a proposal and whether he changed it.
- **Why:** labeling is the slowest step of the week; a Claude labeler's mistakes are independent of the detector's, so the scoring stays fair as long as each frame is checked. Replaces the rule "never pre-fill labels" (2026-10, which was about the detector).
- **Risk, stated:** accepting a proposal at a glance would make the labels partly Claude's. Accuracy of the proposals is measured on frames Tanush already boxed before they are used (`results/2026-11-24_box_proposals/`).
- **Who:** Tanush, 2026-11-24 ("Claude is smart enough to draw the boxes and I'll just check").

---

## 2026-11-24 — Close-up fix merged; which new conditions are ordinary

- **Decision:** (1) `closeup_side` and `closeup_stripe` are merged and on (the fruit box on the trap shot `occlx_15` is gone; pale wood `close_01` is found; nothing else moves; gate passes). (2) The gray table and the ottoman under the cool 6, mid 6 and warm 6 lamp settings are ordinary conditions; `lampmid3_ottoman` is extreme (too dark: no thresholds find more than 1 of 15). The vendor beats the fixed color model on the ordinary ones, so they are targets for the adaptive thresholds.
- **Who:** Tanush, 2026-11-24.

---

## 2026-11-23 — A cut stripe is filled; a sliver at the frame edge gets a box; the own-side sliver waits for real frames

- **Decision:** merge `wip/occl-sliver` with `thin_span`, `stripe_bridge` and `thin_frame` on and `own_close` off.
- **Why:** `stripe_bridge` failed the A8 rule only on harsher-than-real damage (scorecard wrong boxes 45 → 48, old "medium" 3 → 4) while at "bad day" it goes 547 found / 5 false → 563 / 0 and never joined two barrels' stripes (0 of 114 pairs). `thin_frame` failed only "too big", boxes 2–3 px past hand boxes clipped at the frame; frame edge at 75 % hidden 29 → 88 of 100. Gate after the switch: home 28 of 29, campus 35 of 35, no row worse, nothing on an empty frame; report only, one more false box on a wood `touch` frame and one more barrel found on Dave's frames. `own_close` is fooled when a back barrel's cut end follows the round outline of the barrel in front; it waits for the real occlusion shots.
- **Who:** Tanush ("follow ur rec", 2026-11-23); Claude.

---

## 2026-11-20 — The occlusion work is merged; what stays off; realistic damage levels judge new rules

- **Decision:** (1) `wip/occl-combined` is merged into `barrels`: `side_hidden`, `seam_height`, `cap_seen_bottom`, `edge_check`, `cap_same`, `half_stripe`, `half_thin`, `post_pair`, `stripe_wide`, `cap_low`, `pin_outline`, `pin_thin` are on by default. (2) Off: the full-size cover box (`slice_box`, `cover_unpinned`, `stripe_two`; Tanush 2026-11-19), `slice_behind`, the stencil as a checker. (3) New detector rules are judged on the damage levels measured from real white-table segmentation (`degrade.REALISTIC`); the old "medium" and the "bad day" level with its stripe patch are reported, not decisive. (4) Postponed work is listed in `TODO.md` under "Later" with P1 / P2. (5) Camera calibration is closed: no box on home or campus depends on the top-row bottom.
- **Why:** eval table home 27 → 28 of 29, campus 34 → 35 of 35, no false box, nothing on a negative frame; never-regress check passed against the stored baseline (re-saved after the merge); occlusion scorecard 2153 → 2737 of 3888 with boxes where no barrel is 88 → 45. Tanush: no false positives; as many cases as possible. Every occlusion number is simulated until the 16-shot occlusion set (`DATA.md`) exists.
- **Alternatives:** the cover box on (finds three quarters hidden, oversized boxes: rejected by Tanush); the stencil as the detector (fails never-regress).
- **Who:** Tanush ("understood", 2026-11-20); Claude Code.

---

## 2026-11-19 — The vendor comparison and the never-regress check are part of the eval tooling

- **Decision:** `tools/report.py --vendor` (the vendor's saved boxes scored by the same v2 rule on the same frames, with two looser counts shown beside it) and `tools/report.py --gate` (compares the eval table with `results/baseline/baseline.json`; fails when a HOME or CAMPUS scenario row loses a found barrel or gains a false box, or any set gains a box on an empty frame) are merged. `EVAL.md` gets a pointer paragraph; the rule for what counts as a hit is unchanged. The gate is run before every merge of main code; the baseline is re-saved when a change that passes is merged. A new ordinary condition becomes protected by adding it to `results/baseline/protected.json`.
- **Why:** the week's goal is "at least as good as the vendor" and "never regress"; both are now a command instead of a reading by eye.
- **Who:** Tanush ("vendor column with never regress is ok", 2026-11-19); Claude Code.

---

## 2026-11-18 (later) — `stripe_join` and `cap_behind` on by default; calibration un-parked

- **Decision:** (1) The two new detector parts are on by default and merged: `cap_behind` (a barrel behind a found barrel, from its visible top) and `stripe_join` (stripe pieces that share rows and fit in one barrel's width are one stripe). (2) The two boxes on which the pre-registered rule failed do not block it: black `occl_04` boxed 7 px below a hidden, hand-estimated bottom, and one wrong box in the wood clip. (3) The ruler calibration is un-parked, using the 12 frames already shot (no new shots).
- **Why:** eval table home 25 → 27 of 29 with no false box, campus unchanged, no scenario row worse, nothing on any negative; perfect home masks 25 → 28 of 29 (`EXPERIMENTS.md` 2026-11-18). Tanush: 7 px on a hidden bottom is fine; the orange wood table is disregarded for now. The size check showed bottoms inferred from the top row 4–7 px low for far barrels.
- **Alternatives:** keep both off until the rule passes by the letter (rejected by Tanush); adopt the side-occlusion switches with them (not yet: two boxes half off the barrel on a black-table clip; A2).
- **Who:** Tanush ("understood, the two boxes dont block it", 2026-11-18); Claude Code (experiment, implementation).

---

## 2026-11-18 — The week's plan after the meeting with Dave: match the vendor, ordinary conditions, thresholds from hand labels

- **Decision:** (1) Goal: at least as good as the vendor detector in its conditions, plus more ordinary conditions; never regress (no scenario row of the eval table on home or campus may drop). (2) Extreme conditions are parked: the orange wood table under a lamp, glare on the black table, lamp brightness 1; they stay as report-only rows. (3) "Good segmentation in, every barrel out" becomes a test of the detector (perfect masks, then realistic ones); occlusion is fixed inside that. (4) Adaptive thresholds come from evidence: Tanush sets hue and saturation thresholds by hand on three frames per condition (criterion: as much barrel painted as needed to detect it, as little else as possible), and a relation between the frame's histogram and his settings, tested by leaving whole conditions out, becomes the rule. (5) New data is conditions-first: 9 shots per condition, ten or more conditions; the vendor's detections are saved with every frame. (6) One planned look at the test frames, at the end of the week (replaces 9b / 10b). (7) The 2026-11-09 list is closed; `TODO.md` is rewritten.
- **Why:** Dave and Tanush, 2026-11-16: the work of the last days chased extreme cases; the vendor detector works only in narrow lighting, so matching it there and adding ordinary conditions is the win. The 2026-11-16 experiments showed thresholds alone do not solve the extreme sets and that painted barrels can still be missed.
- **Alternatives:** keep going on wood (parked); per-image thresholds from peaks or an overall histogram shift designed by hand (replaced by the label-then-correlate route, which tests the idea before building it).
- **Who:** Tanush with Dave (2026-11-16), plan agreed with Claude 2026-11-18.

---

## 2026-11-16 (later) — Occlusion fix merged switched off; general case first; brightness 1 out

- **Decision:** (1) `wip/occlusion` is merged with the defaults unchanged (`stripe_w_min` 0.4, `occl_body_side` False); the reason log (`detect(..., log=[])`) is in. (2) `wip/tm-seg` and `wip/eval-report` are merged. (3) Direction: make the general case work first (other tables, ordinary lights); orange barrels on a wood table under a warm lamp are the extreme case and are parked; lamp brightness 1 is unrealistic and is not a target. (4) First method to try: the same hs recipe fit on all train tables instead of home only; per-image thresholds from the frame's histogram only if that is not enough.
- **Why:** the pre-registered narrow-stripe rule failed its by-eye condition on wood (2 false boxes), so it stays off. The histogram look (`EXPERIMENTS.md` 2026-11-16) shows blue and the black table are a threshold-placement problem (ceiling 99–100 %) while orange on warm wood overlaps the table. Tanush wants few moving parts and a method he can explain in a sentence.
- **Alternatives:** table color as the reference for adaptation (rejected by Tanush: clutter hides the table); the frame's blue peak as the hue-shift estimate (kept in reserve, Tanush unsure).
- **Who:** Tanush (2026-11-16: "seg looks good", "understood" on the eval table, "merge with switch off"); Claude Code.

---

## 2026-11-16 — The wood lamp ladder is split by scene; the step-3 frames get their splits

- **Decision:** (1) A set in which one arrangement is shot under several lights is split by **arrangement** (`{surface}_{scene}_{nn}`): all lights of an arrangement share a split; one arrangement per scene tag with ≥ 2 arrangements goes to test (`splits.assign_holdout_by_scene`, `make_splits.py --v2 --by-scene`, seed 0). Wood ladder: test = `neg_01`, `occl_03`, `touch_01` under all 9 lights (27 frames), train = the other 10 arrangements (90). (2) The black-table set uses the normal v2 rule: 5 test, 10 train. (3) The 12 ruler frames are in no split. (4) `EVAL.md` "v2 splits" gets the by-scene paragraph. Totals: train 137, test 47.
- **Why:** within a wood scene nothing moved but the lamp, so a per-light split puts the same arrangement in train and test and inflates the test score (raised by the shooting session's hand-off, 2026-11-16). The rule is the existing one ("one per scene tag with ≥ 2") with the arrangement as the unit, so the test share stays comparable (27 of 117 against 10 of 31 on campus).
- **Alternatives:** split per light as the tool did (rejected: leakage); hold out whole lights instead (rejected for the test split: it tests an unseen lamp setting but still leaks arrangements; holding out a light is available as a cross-validation fold inside train); hold out a whole table as the test (that is the black table's role only in part: it has its own 5 test frames).
- **Assigned before any method saw the frames:** the splits were written before the detector, the color model or any histogram was run on the new frames by Claude (Tanush saw the live view on wood while shooting; nothing was tuned).
- **Who:** hand-off from the shooting session + Tanush ("keep cooking", 2026-11-16); Claude Code (rule, implementation, test).

---

## 2026-11-09 — The hs color model is the front end; hardening a–g merged; wood in scope; two planned test looks

- **Decision:** (1) `pipeline.Config(color_model="hs", hs_s_pct=(5, 15), hs_h_pct=(5, 95), hs_h_margin=2)`, config `eb863d84`, fit once on the 16 home train frames and saved as `results/2026-11-09_hs_candidate/config.json`, is `worldmap_bridge.DEFAULT_MODEL`: what `detect_image.py`, `segment_image.py` and both live programs run. v1 `afd85483` stays loadable (`V1_MODEL`, `--model`, `BARRELS_MODEL`). (2) The detector hardening (a)–(g) (`DetConfig` fields `dark_stripe`, `stripe_mode`, `body_min`, `height_min/max`, frame-edge hidden side, `body_width`, `cover_rows`) is merged: `barrels` fast-forwarded to `wip/redesign`. (3) The selection rule proposed in `reports/OVERNIGHT-2026-11-08.md` (home LOSO v2 ≥ 0.91, zero false detections on every negative of both sessions, then campus v2, then home v2, then the lower blue percentile) is accepted as the rule that picked it. (4) **Wood tables are in scope** (Tanush: "generalize to everything"); `PROBLEM.md`'s out-of-scope line is amended, Dave hears it in the next email. (5) **Two looks at the test frames this week**, planned in advance: after the extreme-occlusion work (TODO 9b) and after the adaptive thresholding (10b); nothing is tuned on them in between.
- **Why:** campus train v2 0.99 vs 0.41 for the v1 front end, home 0.93 unchanged, nothing on any real negative of either session or on Dave's desk (`EXPERIMENTS.md` 2026-11-08 later, 2026-11-09 ×2). The live run with Dave on 2026-11-09 ran this front end via `BARRELS_MODEL` and found two detector bugs (thin boxes (f), the close-up under a far barrel (g)), both fixed and measured the same day. Walkthrough: Tanush read `reports/OVERNIGHT-2026-11-08.md` §6 and the (f) paragraph and acknowledged ("understood", 2026-11-09); (g) is reviewed at TODO step 4.
- **Alternatives:** keep v1 and add a third per-image stage (rejected: the per-image stages are what failed in a real room); a per-image hue correction (deferred to TODO 8/10, after the histograms show whether hue actually moves); a single S percentile for both classes (rejected: `s15` loses the far blue barrels' orange stripes, `s5` lets the home wall into blue).
- **Open:** a barrel touching the kicker got no box live (no frame saved); a bright blue object at the frame edge above the table gets a persistent false box (TODO 9); the fixed thresholds under a strong color cast (TODO 8/10).
- **Who:** Tanush (decisions 1–5, 2026-11-09); Claude Code (measurements, implementation).

---

## 2026-11-08 — Segmentation first; the redesign candidate and the detector hardening wait on a branch for the walkthrough

- **Decision:** (1) The campus attribution (`EXPERIMENTS.md` 2026-11-07) settles the order: the segmentation redesign (TODO P0-4) comes before anything else, with the detector hardening (P0-3) alongside, because 14 of 21 campus train frames fail in the front end and none in the detector alone. (2) The candidate front end is the **"hs" color model**: per class a hue sector and a floor on HSV saturation, both read off the labeled home frames once, no stage estimated from the image being segmented (`pipeline.Config(color_model="hs")`). (3) The hardened detector: stripes found from their own colored pixels with body color required right above and below every pixel; a dark gap is not a stripe; a box must hold body color; a stripeless piece must be barrel-tall (`DetConfig` fields, each reversible). (4) **Neither is adopted yet.** Both live on branch `wip/redesign` (one commit on top of `barrels`, fast-forward when merged) until Tanush has boxed the campus frames, heard the walkthrough (`HOW-IT-WORKS.md` §1 last subsection and §3 "The hardening") and agreed a selection rule for the final sweep. `DEFAULT_MODEL` and the live programs are unchanged on `barrels`.
- **Why:** the "main code is explained before it is committed" rule (2026-11-02) — Claude Code worked unattended overnight, so the code could not land on `barrels`. The branch keeps the work reproducible and the experiments honest while the decision waits. The hs model is proposed because every v1 stage that adapted to the image assumed a plain wall above the table; the campus room and Dave's office both break that, and hue + HSV saturation are the two numbers a barrel keeps when the light changes (the probe and the sweep show it: home 0.93 vs v1's 0.93, campus 17 of 21 vs 8, Dave's pink desk unlabeled for the first time).
- **Pre-registration lesson, recorded:** the sweep's selection rule (campus count first, home score as a tie-break) picked a configuration that regresses at home from 0.93 to 0.69, because the home wall shows up on the positive frames and not on the two home negatives the rule looked at. The result is reported as the rule said and not adopted; the next rule is to be written with Tanush and must bound the home score (proposed: home LOSO v2 ≥ 0.91, zero boxes on every negative of both sessions, then the campus v2 score once the labels exist).
- **Who:** Claude Code (proposal, 2026-11-08 overnight); Tanush decides after the walkthrough.
- **Alternatives:** keep v1's adaptive stages and fit a second RGB box set on the campus frames (rejected: the stages themselves fail in any room with a dark or cluttered background, Dave's included; a new box set would fail on the next table); a barrel-referenced re-fit per image (parked: needs confident seed pixels, which is what the hs model now provides — it can sit on top later); commit the code to `barrels` behind flags with the defaults unchanged (rejected: the rule says explained first, and a flag-off commit would still be unexplained main code).

## 2026-11-06 — The live view gets a multi-frame variant; raw-frame capture from the live programs; the order of the next work

- **Decision:** two live programs in `barrels/live/`: `BarrelViewer` (per frame, once a second) stays the spec's answer; `BarrelTracker` (five frames a second) shows a barrel only once it has been seen in 3 of the last 4 frames, keeps it through a miss, forgets it after 4 misses in a row, and draws the per-edge median of its recent boxes (`src/barrels/tracker.py`). Display only: the detector, the photo path and the eval are untouched; `PROBLEM.md`'s out-of-scope line now says so (temporal tracking that feeds anything downstream stays out; persistence for display is in). Both programs get `tm save` / `tm rec` (`src/barrels/capture.py`): raw frames in the camera viewer's naming, ten-second recordings with `frames.json`. The first live run is recorded as a diagnostic experiment (`experiments/2026-11-06_live_first_run/`). Order of the next work: campus capture session → attribution on the real frames → detector hardening → segmentation redesign (the last two swapped if attribution says the segmentation is most of it); both live programs tried on the new scenes.
- **Why:** the first live run (Tanush, 2026-11-06): the controls work; off the training table the segmentation labels the edge of the laptop lid he used as a backdrop, the glow a barrel throws on the table and skin as orange and misses the orange barrel's shaded side, and the stripe step then accepts a dark gap as a shadowed stripe and rejects the real stripe (its band, shadow included, taller than three stripe heights). Many false boxes lasted a frame; a persistence rule removes those without touching the per-image answer, and two separate programs let Tanush compare the two behaviours side by side (his ask). Raw frames are needed because screenshots are approximate: the resized hand-scene screenshot segments to nothing through the real path while the live window had segmented it.
- **Who:** Tanush (ask: separate programs, 3 of 4; the order), Claude Code (build), 2026-11-06. Dave to be told by email.
- **Alternatives:** persistence inside the detector (rejected — the spec and the eval are per image, and the photo path must stay the same code); only the tracker program (rejected — the per-frame view is also the debugging view, and Tanush wants both); a velocity model / Kalman filter (not needed at five frames a second on a slow robot; revisit if the boxes lag on a pan); fixing the detector before capturing (rejected — no raw frames of the failure, so no eval to judge a fix by).

## 2026-11-05 — Doc cleanup (doc update): `PROBLEM.md` records the display-only live view; stale write-ups archived; the bridge defaults to the current detector

- **Decision:** no scope change beyond what the 2026-11-03 entry already logged; the docs now say it. `PROBLEM.md` has a "this is the spec" banner, marks its v1 section as the record of the frozen front end, notes that the segmentation redesign is in v2.0 (it costs every detection on Dave's frames, Dave's own condition) and that a display-only live view on the robot is in scope while world-map wiring stays out; its milestone list matches `TODO.md`. `meetings/MEETING-2026-10-28.md`, the two `OVERNIGHT-*.md`, `Post-v1-SUMMARY.md` and the v1 capture plan from `DATA.md` moved to `docs/archive/`. `STATUS.md` is one screen; `HOW-IT-WORKS-SHORT.md` is the entry page; `ARCHITECTURE.md` (diagrams) and `barrels/README.md` are new. `worldmap_bridge.BarrelDetectorHook` now defaults to the current detector (`detector.detect`, `DetConfig()`) and camera (`AIM_4A8B6118_BOXFIT`) instead of the CC floor and the October preset, with `BarrelDetectorHook.default()` loading the frozen v1 model; `detect_image.py` and the live feed share that one definition.
- **Why:** Tanush, 2026-11-04: everything human-readable and clean before new code lands; the live feed needs one place that defines "the detector as it stands" so the photo path and the robot path cannot drift apart.
- **Who:** Tanush (ask), Claude Code (edits), 2026-11-05.
- **Alternatives:** leave the bridge on the CC floor and configure the detector in the `.fsm` (rejected — two definitions of the default); delete the old write-ups (rejected — they are the record of October; archived instead).

## 2026-11-05 — The stripe step is the detector; the live feed lives in `barrels/live/`

- **Decision:** `DetConfig.require_stripe=True` is the default: `detector.detect` = every stripe is a barrel, plus the stripeless pieces that could not show a stripe (frame bottom reached, or the expected stripe under 4 px). Steps 1–3 alone stay available (`require_stripe=False`, `detect_image.py --step1`) and the two earlier experiments are pinned to them. The v2 scoring rule (`eval_det.py rule="v2"`, decided 2026-11-02) is the number we report; the v1 rule stays as the default of the tools so every earlier number reproduces. The robot-side program for the live feed is `barrels/live/BarrelViewer.fsm`, run from that folder with `genfsm` / `simple_cli`.
- **Why:** on the 16 train frames against Tanush's boxes the stripe step beat steps 1–3 under both rules (overlap 0.97 vs 0.86; v2 0.91 vs 0.71), with nothing drawn on the empty frames (`EXPERIMENTS.md` 2026-11-03 evening, re-run 2026-11-05 with identical numbers). Walkthrough acknowledged by Tanush 2026-11-05. For the `.fsm`: `simple_cli` imports the program from the current directory, so any folder works; `barrels/live/` keeps every piece of barrel work in `barrels/` (decision 2026-10-14) and off Dave's repo root, and `setup.zsh` puts `aim_fsm`, `genfsm` and `simple_cli` on the path from anywhere.
- **Who:** Tanush (ack + location), 2026-11-05; Claude Code proposed.
- **Alternatives:** keep the stripe step opt-in until a test run (rejected — the test run comes after the hidden-stripe fix, and the demo should show the better detector); the repo root next to `Celeste.fsm`, Dave's convention (rejected — Dave's territory; works, so it can move later); `barrels/tools/` (rejected — `genfsm` drops a generated `.py` beside the source, better kept apart from the CLI scripts).

## 2026-11-03 — After the meeting with Dave: live feed first, then segmentation, then the rest of the boxes

- **Decision:** order of work after the step-2 commit: (1) clean up the docs; (2) **a live feed on the robot** — a state machine that grabs `robot.camera_image` once a second (or on a key), runs segmentation + detector, draws the boxes with OpenCV and shows them with `imshow`, with a segmentation view too; (3) the segmentation redesign; (4) the remaining box work (hidden stripe, calibration, the one test run). Doc cleanup first was Tanush's addition (everything human-readable before new code lands).
- **Why:** Dave wants to see the boxes on the robot's own camera, live, before more offline work; the pattern is his `ImageChomper.fsm` (lecture 1, cognitive robotics): `genfsm X.fsm` → `simple_cli X`. The meeting confirmed the boxes work on the simple data, so the bottleneck moves to the front end on real scenes, which the live feed exposes directly.
- **Who:** Dave (meeting 2026-11-03), order set by Tanush 2026-11-04.
- **Alternatives:** segmentation redesign first (rejected — the live feed is a day's work and is the tool for judging the segmentation on new scenes); shoot more one-table frames (rejected — the simple data already works).

## 2026-11-03 — Provisional camera preset from labeled boxes; detector step 1 is the demo

- **Decision:** `geometry.AIM_4A8B6118_BOXFIT` (f 400, tilt 22.25°, horizon 76) — tilt re-fit from the 24 fully visible labeled barrels on the train frames with f held at 400 — is the detector's default camera until the `calib` session measures f and tilt directly. The October preset stays in the code for comparison. `constraints.md` #2/#3 annotated (doc update). The first detector (`detector.py`, step 1: blobs → count by expected width → bottom from the top row) is committed after Tanush's walkthrough as the thing to show today; the stripe anchor is step 2.
- **Why:** with the preset every predicted bottom was ≈ 20 px too low and the detector scored 0.52; with the re-fit, 0.78 and bottoms within 1 px (`EXPERIMENTS.md` 2026-11-03). Fitting on train frames is allowed (no test frame used); it is a 1-parameter physical fit, labeled provisional.
- **Who:** Claude Code, 2026-11-03; Tanush to acknowledge in the walkthrough.
- **Alternatives:** free (f, tilt) fit (rejected — degenerate ridge; f = 298 is outside every measurement); wait for the calib frames (rejected — nothing to show today).

---

## 2026-11-03 — v2.0 data = one table, one background; demo today; generalisation deferred

- **Decision (1) data:** v2.0 is built and tested on one table and one background (Tanush's choice), with varied arrangements, positions and clutter — the 19-shot list in `DATA.md`, twice if time allows — plus the 12-frame `calib` session and a `horizon` frame. The three-table plan and the unseen-table hold-out move to v2.1.
- **Decision (2) splits:** the locked 5-frame test stays; new frames are assigned at import by `make_splits.py --v2` (`splits.assign_holdout_per_scene`): one frame per scene tag with ≥ 2 frames → test, the rest → train, dev empty; tuning by scene-held-out CV as before.
- **Decision (3) box labels:** the 21 v1 frames were converted from their instances (`box_tool.py --from-inst`, `reviewed: false`); Tanush's five partly reviewed instance files are committed as they are. `truncated` is derived (the box touches a frame edge), not a key. Boxes are not pre-filled from the detector on new frames: that would anchor the ground-truth bottom edge on the thing being measured.
- **Decision (4) today:** Tanush has ≈ 1 h 45 (16:15–18:00) to have something to show and to understand it fully. So the first detector is built on the 21 existing frames, kept to three explainable steps (barrel-colored blobs → how many barrels by the expected width at that row → hidden bottom from the top row via the geometry), with a one-image CLI, and scored provisionally against the instance ground truth with the existing eval (IoU rule) on the 16 train frames next to the CC floor. The stripe anchor, the v2 eval rule and the new data follow.
- **Why:** Tanush 2026-11-03: the timeline was pushed forward significantly; his data collection is the bottleneck, so everything that can run on the existing frames runs now, in parallel with shooting.
- **Who:** Tanush (scope, timeline), Claude Code (plan), 2026-11-03.
- **Alternatives:** three tables with fewer frames each (rejected — one session is all the time allows; arrangements matter more than surfaces for the detector logic); shoot and label today (rejected — would use the whole window on data with nothing to show); pre-fill labels from the detector (rejected, above).

---

## 2026-11-02 — v2.0 = draw boxes on a still image; stripe-anchored detection; box labels; three-table data; code must be explainable

- **Decision (1) scope:** v2 takes one 640×480 image and returns the same image with one box per barrel in the barrel's color, on the laptop. Nothing downstream of the boxes (ground positions, world map, aivision spec, running on the robot) is touched; it is assumed correct. The box is the full barrel — as if occluders were transparent — clipped to the frame. All four hidden-bottom cases (below the frame, shadow, behind a barrel, behind clutter) are in scope; occluded barrels are reported with their inferred full box; a held barrel is detected like any other. Confidence and inferred distance are kept internally, not shown. (Dave meeting 2026-10-30, relayed by Tanush; details settled 2026-11-02.)
- **Decision (2) method:** the stripe is the barrel anchor (color says "orange thing", the stripe says "barrel"); one reliably measured feature (top edge, stripe, width) plus the known shape and fixed camera gives every other edge; stripeless candidates must pass a size-and-shape check for their row; the seen bottom is used when it agrees with the predicted size, else inferred (top edge → stripe → width). Dave's "lookup table" for close barrels is built as a geometry calibration from known-distance frames, so it is computable for any robot.
- **Decision (3) segmentation:** v1 (`afd85483`) stays the front end. Its two fixed RGB boxes may be re-fit once on training frames from all v2 tables (same method, new numbers, logged); nothing is fit per image or per table at run time. If the segmentation is the bottleneck on an unseen table, fixing it becomes v2.1 (Dave: only if its flaws actually cost detections).
- **Decision (4) ground truth and eval:** per-barrel **boxes** (`<stem>_boxes.json`, amodal, clipped, flagged) replace the instance masks as detection ground truth; the 21 v1 frames are converted from their instances and fixed in the box tool, so the instance review stops (5 of 21 had been reviewed). A box is correct at IoU ≥ 0.5 **and** bottom edge within max(3 px, 10 % of GT height); every GT barrel counts (no VOC-style ignores); negatives pool into the score and a false barrel on a clean negative disqualifies. Primary = mean F1 over colors (`EVAL.md`).
- **Decision (5) data:** white, beige and black tables under whatever light is available; Tanush's own varied clutter with some orange/blue distractors as negatives; ≈ 19 frames per table (`DATA.md` v2 capture plan); one whole table × light session held out as the unseen table (planned: beige); old frames keep their splits. The ten-frame `measured` set is deferred — a 12-frame known-distance `calib` session (0–300 mm from the bumper) replaces it for calibrating the geometry.
- **Decision (6) workflow:** Tanush must be able to explain the main code (pipeline, geometry, detector, eval) himself (Dave, 2026-10-30). From v2 on: `docs/HOW-IT-WORKS.md` has a plain-English section per main module, kept current with the code, and every commit to main code is preceded by a walkthrough that Tanush acknowledges. Side tools (labelers, importers) are exempt.
- **Why:** Dave's redirection (10/24, 10/30): the goal is barrel detection with a correct bottom edge; pixel polish only matters if it costs detections. Tanush (11/02): the program must work on a frame from a table it has never seen, without re-fitting when the image is shown; the stripe is what proves an orange thing is a barrel once orange/blue clutter is allowed.
- **Who:** Dave (direction), Tanush (scope answers), Claude Code (spec), 2026-10-30 → 2026-11-02.
- **Alternatives:** output ground positions now (rejected — Dave: just boxes; the world map is separate and assumed correct); keep instance masks as ground truth (rejected — boxes are ≈ 10× faster to label and are the deliverable); keep VOC-style ignores for occluded barrels (rejected — Dave wants the inferred full box); hold out scenes only (rejected — would not test an unseen table); a learned detector (out of scope).

## 2026-10-28 — Pixel cleanup flags not adopted (tie); v1 stays `afd85483`

- **Decision:** `min_blob_px`, `open_px`, `fill_holes` stay in `Config` (default off) but v1 ships without them: every variant was within the 0.02 tie band (best +0.010), opening hurt. Per the pre-registered rule the simplest config wins. Config hashes are preserved by omitting the new fields at their defaults.
- **Who:** Claude Code, 2026-10-28 (`EXPERIMENTS.md` 2026-10-28).

## 2026-10-28 — constraints.md geometry table regenerated from `barrels.geometry` (doc update)

- **Decision:** the nominal geometry table in `constraints.md` is now produced by `python -m barrels.geometry` with the measured barrel (24 mm tall, 25.5 mm bulge, 18 mm ends; silhouette = lid far edge to base near edge). The old table used 25 × 22 mm and no edge offsets (e.g. 126 px wide at 70 mm; it is ≈ 146 px). No scope change.
- **Who:** Claude Code, 2026-10-28 (v1.5 M1).

## 2026-10-28 — v1.5 = detection infrastructure (no detector); instance ground truth; `measured` split

- **Decision (1) scope:** v1 is frozen at config `afd85483`. v1.5 builds what v2 (barrel detection) needs and stops short of a detector: per-barrel instance ground truth, a camera-geometry module, a detection evaluation, cheap pixel-cleanup flags, a connected-components reference detector (a labeled baseline, never tuned), a ruler-measured capture set, and a world-map integration stub. Dave (2026-10-24): accurate barrel detection is the goal, not pixel labeling; use the known barrel size and fixed camera to infer bottom edges in shadow; wood tables are out of scope. The 10/22 v2 proposal (wood data, hue test, seed-and-grow, table-prior cap) is withdrawn.
- **Decision (2) instance labels:** per-barrel ground truth is derived from the existing class masks by an automatic split (stripe-seeded watershed on the distance transform) plus click edits recorded by image point so they can be replayed; stored as `<stem>_inst.png` (uint8 ids) + `<stem>_inst.json` (per-barrel color, box, flags, the class mask's sha1). Tanush chose auto-split + fix over fully manual boxes (2026-10-27).
- **Decision (3) measured split:** frames with ruler-measured barrel positions (`meas` scene) form a fourth split, `measured`, never used for fitting or selection; positions are the barrel axis in the robot base frame (x forward, y left), distance measured to the near edge of the 18 mm base. The wood-desk `calib` frames stay geometry-only (Tanush, 2026-10-27).
- **Why:** jumping straight to a detector was rejected because there is no ground truth or metric to judge one by; the reference detector exists only to prove the harness and set the floor.
- **Who:** Tanush + Claude Code, 2026-10-27/28 (plan approved 2026-10-28).
- **Alternatives:** manual boxes (slower, rejected); detection scored on box overlap only without a measured set (rejected — the planner cares about mm).

## 2026-10-20 — v1 saturation floor is derived per image from the above-horizon rows (band mode); second test evaluation logged

- **Decision:** v1 final config becomes `afd85483` = `ee36a1e9` with `s_min_mode="band"` (floor = 99.5th percentile of the saturation of rows 0–50 + 10, clamped to [20, 120], computed per image; source = above-horizon rows only, never the table rows). The brightness gate stays a fixed constant (40): it guards against sensor noise in near-black pixels, which is a property of the camera, not of the scene. The per-class RGB boxes stay fixed from labels (something must encode what barrel orange/blue look like); adapting them per image is v1.5's job. Because this changes the shipped config after the first test run, the test set was evaluated a **second** time, with the reason recorded in `results/2026-10-20_v1_test_adaptive/config.json`; both numbers are reported (0.844/0.811 fixed, 0.843/0.813 band).
- **Why:** Tanush (2026-10-20): the intent is "see any random photo and classify it", so thresholds should be set from the image, not memorised from a training set. On the real data the two tie exactly (the band floor derives 44–55 by itself); on the synthetic cool-cast probe the fixed floor floods the negatives with blue (7.7 %) and the band floor does not. Table rows are excluded as a source because a close barrel sits in them (top-only frames).
- **Who:** Tanush (intent), Claude Code (implementation + evidence), 2026-10-20.
- **Alternatives:** keep the fixed 50 (rejected — same score, worse robustness, one more hand-set number); include the table rows in the source (rejected — poisoned by close barrels); adapt the brightness gate too (rejected — physical constant); adapt the boxes now (deferred to v1.5 with real multi-light data).

## 2026-10-20 — v1 final config chosen by CV; two documented departures from the mechanical rule

- **Decision:** v1 ships config `ee36a1e9` (`results/2026-10-20_v1_sweep2_pair/configs/`): horizon gate row 50, saturation floor 50, brightness gate 40, **table prior off**, wall prior k = 2.5 (rows 0–50, low-sat fit), RGB box 1–99 % (fit after gates, 3000 px/frame cap), R > B tie rule. LOSO-CV primary 0.810. Two judgment calls on top of the pre-registered rule, both recorded in `EXPERIMENTS.md` 2026-10-20: (1) **horizon_row = 90 not adopted** although it scored +0.022 — the gain comes only from masking the hand in two frames, and 90 is inside the measured horizon band (55–100), so it would be tuning to a confuser at the cost of a physical constraint; (2) **"simplest among ties" means fewest active stages in the ablation round and "unchanged" in the parameter rounds** — otherwise the parameter sweep would switch off the brightness gate (v_min = 0 ties exactly) just because it is a no-op on this table, while the data analysis predicts it matters on dark tables. The stage stays, at 40.
- **Why:** both choices favour the physically motivated setting over a score difference that is either an artifact (the hand) or exactly zero (v_min).
- **Who:** Claude Code, unattended block 2026-10-20; Tanush to confirm.
- **Alternatives:** take the rule literally (horizon 90, v_min 0) — rejected for the reasons above; keep the table prior (base config) — rejected, it is redundant on this table and destroys the top-only frames.

## 2026-10-20 — constraints.md unknowns #4/#5 marked measured for the v1 table (doc update)

- **Decision:** record the pool-frame color analysis (`EXPERIMENTS.md` 2026-10-20) against unknowns #4/#5 in `constraints.md`; they stay open for other surfaces/lights. No scope change.
- **Who:** Claude Code, unattended block, 2026-10-20.

## 2026-10-19 — v1 evaluation protocol: 5-frame test set locked; leave-one-scene-out CV replaces dev; pre-registered selection rule

- **Decision:** (1) **Test set = 5 frames**, picked deterministically by `splits.pick_test` (seed 0: one frame from each of the two largest scene groups, `core` and `neg`, then one from three of the six two-frame scenes): `core_04, edge_02, far_01, neg_03, touch_01`. `top_01` and `topstripe_01` are excluded from test (the close/top-only case is out of v1 scope); they stay in the pool, are predicted and reported, but are **excluded from the headline score**. (2) The **dev split is empty**; all tuning uses **leave-one-scene-out (LOSO) cross-validation over the 16 pool frames** (10 scene groups → 10 folds; every pool frame is predicted exactly once by a model that never saw its scene). (3) **Pre-registered selection rule**, fixed before any sweep: primary score = mean of pooled orange IoU and pooled blue IoU over in-scope positive pool frames; any config with pooled negative-frame false-positive rate > 0.5 % for either class is disqualified; differences < 0.02 in the primary score count as "no difference" unless the sign is consistent across ≥ 6 of the 7 positive folds, in which case prefer the simplest setting; at most two coordinate-descent passes. The test set is evaluated **once**, with the single chosen config.
- **Why:** with 16 tuning frames a single 4-frame dev split is a noisy judge (Tanush's k-fold suggestion). Frames of one scene were shot seconds apart and are near-duplicates, so folds must be grouped by scene or the CV score leaks. Selecting a config by CV and then reporting that same CV score is biased (Varma & Simon 2006; Cawley & Talbot 2010), so the untouched test set is the only headline number. The 0.02 / 0.5 % thresholds are written down in advance so the sweep can't be read selectively afterwards.
- **Who:** Tanush chose "5 fixed test + k-fold on 16" on 2026-10-19; details by Claude Code.
- **Alternatives:** leave-one-out over all 21 with no fixed test (rejected — violates EVAL.md and leaks between same-scene frames); per-frame k-fold (rejected — same leak); keep a 4-frame dev split (rejected — too noisy).

## 2026-10-14 — Dave's reply to the first update (logged 2026-10-18)

- **Decision / facts:** (1) **Horizon gating stays in v1** — Dave: fine to include, probably little effect in practice. Kept as a config flag. (2) **Focal length 400 is an estimate**, no official value, likely varies per camera — calibration of AIM-4A8B6118 stands (N-002). (3) **Frames with no barrels are a required case** — "you should not assume that an image always contains some orange or blue barrel pixels." Added to `PROBLEM.md` Input and to the v1.5 fallback rule; `constraints.md` scene assumptions; already covered by `neg` frames in the capture plan and the negative-frame FP-rate metric in `EVAL.md`.
- **Why:** Dave's email 2026-10-14 (he will review the repo in detail once back in Pittsburgh).
- **Who:** Dave; logged by Tanush/Claude Code.

## 2026-10-17 — v1 base set = light campus table under white light; warm black table = stress set

- **Decision:** the v1 "simple scene" data is shot on a light-colored matte table under normal white overhead light at CMU (tags `overhead_light`), 21 scene frames + 5 calib + 1 ruler. The home black table is only available under warm yellow overhead light; that set (21 frames, tags `overheadwarm_black`) is shot too, but as the first stress condition, not the v1 base.
- **Why:** under the yellow light the camera (no auto-WB) renders the glossy black table as dark orange-brown and the blue barrel as gray — the warm-light failure mode from 10/7, worse. That is not a "simple scene." Daylight on the black table isn't possible before Tanush leaves CA (2026-10-18). A matte light table under white light is the easiest case for the saturation floor and keeps the blue stripe saturated.
- **Who:** Tanush, 2026-10-17.
- **Alternatives:** black table + yellow light as the v1 base (rejected — would make v1 a stress test).
- **Update 2026-10-17:** Tanush skipped the black-table/warm-light set entirely; only the CMU set is shot. A warm-light stress set can be captured in Pittsburgh later.

## 2026-10-14 — Doc updates from the navigator review (N-003 + review notes)

- **Decision:** documentation updates, no scope change. `constraints.md`: barrel size attributed to Dave's draft spec + `worldmap.py` and marked unverified; new "Known confusers" section (wood under warm light, skin, orange cardboard, glossy-table reflections, warm-light blue stripe, expected black-table behavior). `PROBLEM.md`: table band default = bottom 80 rows, a config parameter to revisit after tilt/focal length are measured. `EVAL.md`: stripes scored as their own color; negative-frame false-positive-rate metric. `STATUS.md`: new step to measure tilt + focal length before the v1 experiment (N-002).
- **Why:** confusers are exploitable constraints and belong in the constraints doc even though v1 scenes exclude them. A stated band default makes v1 reproducible. The stripe rule prevents label drift between docs. Negative frames need their own metric because IoU is undefined without positives. Measuring the geometry first moves the horizon gate from the safe row (~25) to its real row (~70).
- **Who:** Tanush, 2026-10-14, on navigator suggestions.
- **Alternatives:** keep confusers only in `EXPERIMENTS.md` (rejected — the lab notebook is not what experiments cite); leave the band size to the config only (rejected — the spec should name the default).

## 2026-10-14 — v1 method details, approved by Tanush (N-004)

- **Decision:** v1 adds (1) a **saturation floor** `max(R,G,B) − min(R,G,B) ≥ s_min`, (2) a **minimum-brightness gate** `brightness ≥ v_min`, (3) a **box-fullness report** alongside the RGB box (fraction of box volume occupied by labeled barrel pixels + 3D scatter), and (4) **data-capture guidance**: shoot v1 black-table frames under indirect/bounced light, tag direct/overhead-light frames for later stress tests. `s_min`, `v_min` are config parameters fit on train/dev.
- **Why:** from Dave's vision-pipeline slides (`NAVIGATOR.md` K-1): saturation is the CMVision-era test for "is this colored at all," and the RGBK map gates color classes on minimum Y because chroma is noise in dark pixels. Black table, gray wall, and white glare are all low-saturation, so these two gates do cheap, safe work before the box. Both are pixel thresholds, not image correction. Box fullness answers Dave's box-vs-diagonal question with a number. Indirect light keeps glare (out of scope) out of the v1 data.
- **Who:** Tanush approved 2026-10-14 (via navigator, N-004).
- **Alternatives:** RGB box alone (rejected — the box would have to be stretched to cover dark/desaturated barrel pixels and would swallow the table); direct lamp light for v1 data (rejected — glare is out of scope and would contaminate labels).

## 2026-10-14 — Horizon gating is in v1

- **Decision:** v1 rejects every pixel above the horizon row as non-barrel, regardless of color. Gate at the conservative row (~25) until tilt and focal length of AIM-4A8B6118 are measured, then move to the computed row.
- **Why:** it's one comparison per pixel and geometrically sound (barrel height 25 mm < camera height 43.47 mm, so no barrel pixel can be above the horizon). The conservative row protects against a wrong horizon estimate (plausible range ≈ row 26–126) erasing real barrels. Other geometry (expected size by row) stays deferred.
- **Who:** Tanush, 2026-10-14. To confirm with Dave in the first update email.
- **Alternatives:** keep all geometry out of v1 (rejected — leaves an easy, safe constraint unused); gate at the nominal row 70 now (rejected — too risky until measured).

## 2026-10-14 — Fork is named `vex-aim-tools-barrels`

- **Decision:** origin = `github.com/Tanush-A/vex-aim-tools-barrels` (public fork of `touretzkyds/vex-aim-tools`), not `Tanush-A/vex-aim-tools` as originally planned. Keep the name.
- **Why:** that's how the fork was created; it's a true GitHub fork of upstream, so PRs and syncs work the same. Renaming buys nothing.
- **Who:** Tanush (setup), noted during repo verification.

## 2026-10-14 — Docs-first research workflow; repo is the SSOT

- **Decision:** write all foundation + running docs (`PROBLEM.md`, `constraints.md`, `EVAL.md`, `EXPERIMENTS.md`, `DECISIONS.md`, `STATUS.md`, `DATA.md`, `RUNBOOK.md`, `NOTES-INBOX.md`) before any algorithm code; send `constraints.md` + `PROBLEM.md` + an update/directions email to Dave first, then one email per finished task. The repo is the single source of truth; the claude.ai Project mirrors `CLAUDE.md` + `barrels/docs/` via manual sync. Commit + push docs every session.
- **Why:** Dave's meta-strategy (AI proposes/implements/evaluates algorithms) needs a very solid problem spec with every exploitable constraint, plus reproducible experiment logs.
- **Who:** Tanush, 2026-10-14.
- **Alternatives:** code-first with docs later (rejected — the spec IS the research artifact Dave asked for); claude.ai Project as SSOT (rejected — git history + review beat a chat mirror).

## 2026-10-14 — Repo layout: everything in `barrels/`, data in git

- **Decision:** all barrel work in a separate `barrels/` subfolder, independent of `aim_fsm` for now, on branch `barrels`. Small hand-taken image sets committed to git under `barrels/data/`.
- **Why:** clean separation from Dave's upstream code; datasets are small, hand-made, and need to travel with the repo for reproducibility and the claude.ai mirror.
- **Who:** Tanush, 2026-10-14.
- **Alternatives:** integrate into `aim_fsm` now (rejected — premature until there's a working detector); external data storage (rejected — overkill for ~dozens of PNGs).

## 2026-10-14 — v1 data: black table at home, then Pittsburgh tables

- **Decision:** v1 dataset = simple scenes on a black table at Tanush's home (CA, ordinary home light), no distractors; then Pittsburgh with different tables. Goal: table-agnostic.
- **Why:** start with the easiest controlled surface; the 10/7 baselines showed the hard failure modes (warm light + wood) — walk before running.
- **Who:** Tanush, 2026-10-14.

## 2026-10-07 — v1 = color segmentation only, no bounding boxes

- **Decision:** step 1 is per-pixel color segmentation: one 640×480 frame in → orange image + blue image out (flat (255,128,0) / (0,100,255) on gray (128,128,128)). Bounding boxes, geometry checks, close-range top-only barrels, glare/shadow handling, learned classifiers: all deferred.
- **Why:** nail the core pixel question first; everything downstream depends on it.
- **Who:** Dave (meeting 10/7), scope finalized by Tanush 10/14.
- **Alternatives:** go straight to boxes like the old Claude detector (rejected — that's what failed: merged barrels, background FPs, missed close barrels).

## 2026-10-07 — Adaptive thresholding; NO image correction

- **Decision:** adjust thresholds per image; **never white-balance or otherwise correct the image.** Use the table prior (bottom rows = non-barrel samples) and background prior (top rows = non-barrel) to adapt. Planned v1.5: barrel-referenced thresholds (use high-confidence barrel pixels as the in-image color reference, re-fit iteratively).
- **Why:** Dave's call (10/7). Also empirically: gray-world WB fixed the warm-light failures but over-corrected when the table dominated the scene (wood-dominated → grays go blue). Per-image adaptation is necessary; a global "average is gray" assumption fails on a dominant table color.
- **Who:** Dave (meeting 10/7).
- **Alternatives:** gray-world / other WB (rejected, above); stored reference table color (rejected — no ground truth in a new setting).

## 2026-10-07 — v1 threshold shape: axis-aligned RGB box

- **Decision:** v1 thresholds = an axis-aligned box in RGB. First plot labeled barrel pixels in 3D RGB to see the cluster shape. If elongated/diagonal, move to fancier functions or other color spaces (HSV, YUV, Lab) after v1.
- **Why:** simplest thing that can work; the cluster-shape plot tells us if/why it can't.
- **Who:** Dave (meeting 10/7).

## 2026-11-29 — a `b` key in Dave's camera viewer for our boxes (upstream change, Tanush's call)

Dave wants our boxes on and off in his normal camera viewer. Tanush: Dave runs plain `simple_cli` and the normal viewer, so the switch belongs there, as a key. **Decided:** add `b` to the viewer (`qml/ui/CamKeymap.qml`, `qml/CamView.qml`, `viewer/cam_viewer.py`, `viewer/camera_provider.py`, `viewer/help_texts.py`, 54 lines), which imports `barrels.camview` only when pressed. This breaks the "don't modify upstream" rule on purpose, with Tanush's go; the change is in its own commit so Dave can take it or drop it. **Alternatives:** a program in `barrels/live/` drawing through `user_annotate` with `tm on` / `tm off` (built, then reverted: Dave would have to run our program instead of his own); the viewer's own `m` key (hides the vendor's overlays too).

## 2026-11-30 — Doc layout: meetings and reports in their own folders; TODO and STATUS short

Tanush asked for a big cleanup ("a lot of outdated stuff and a lot of unnecessary stuff"). **Decided:** `docs/` keeps only the living docs; `docs/meetings/` holds every `MEETING-<date>.md`; `docs/reports/` holds overnight notes, reports, the 2026-11-26 review, the histograms and Dave's zip notes; `docs/archive/` keeps superseded docs (now also the TODO of 2026-11-18 to 11-29 and the STATUS before today). TODO and STATUS were rewritten to one screen each; the long docs were checked against the code and condensed. No experiment entry or decision was rewritten. **Alternative:** move everything dated into `archive/` (rejected: meetings and reports are still read, the archive is for what is superseded).

## 2026-12-01 — The judge counts every condition; margins from contrast and photo noise

Tanush: the hard-light sets (black table, wood desk under the lamp incl. brightness 1, the very dark ottoman) are judged, "especially since we are now also comparing against vendor", and the eval rules are rebuilt around the stripe by contrast. **Decided:** every condition ordinary in `data/conditions.json`; every place protected by the gate; the margins measured from color, contrast-number and photo-noise changes (`experiments/2026-12-01_noise_contrast`); the clean-empty-frame hard line stays at 0; `report.py` compares today with today without contrast by default. **Alternatives:** keep the hard-light sets report-only (rejected: P5 made them ordinary places); widen the margins by hand (rejected: margins are measured, never chosen). Branch `wip/eval-contrast`, merges on Tanush's "understood".
