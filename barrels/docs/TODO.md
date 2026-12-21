# TODO.md — what is next

**Updated:** 2026-12-21 (catch-up chat: Tanush's decisions on the waiting list, `DECISIONS.md` 2026-12-21) · 2026-12-20 (catch-up chat: docs brought in line with the candidates, `DECISIONS.md` 2026-12-20; the hidden-barrel count below corrected) · 2026-12-20 (logic: the test look T and the color block M1 to M6 done, `reports/OVERNIGHT-2026-12-20.md`) · 2026-12-13 (logic: block L-a to L-g done, `reports/OVERNIGHT-2026-12-13.md`) · 2026-12-11 (navigator: next logic block L-a to L-e) · 2026-12-10 (logic block R1 to R6 done, `reports/OVERNIGHT-2026-12-10.md`; lead candidate C1s) · 2026-12-09 (logic: R1 to R5 running on branches; navigator: the plan after the 2026-12-04 meeting, R1–R8) · 2026-12-04 (the color + logic + flicker block, on `wip/exp-color`; 2026-12-03: flicker part (b) and the stack with the edge blend, on branches; `wip/speed` and `wip/eval-contrast` merged; `b` key checked live; earlier: 2026-11-30 doc cleanup; the full list of 2026-11-18 to 2026-11-29 is `archive/TODO-2026-11-18-to-11-29.md`). Rule: updated whenever a task starts, finishes or changes priority, together with `STATUS.md`. Roles since 2026-11-29: the navigator chat plans and owns this order; the logic chat builds, measures and records.

## Now (2026-12-19): the test look, then the color block

**T. One planned test look** on **No-correction** (C2) and **With-correction** (N2), with **Current** and the vendor beside them. **Done 2026-12-20** (logic; `results/2026-12-20_test_look/summary.md` on `wip/versions`): in scope, of 61 placements, Current 44.95, No-correction 47.95, With-correction 47.98; the gain is in harsh light only; on the vendor's 31 frames ours 18, 20, 21 of 32 against 23; under noise each candidate puts a box on a clean empty frame in some copies. Waiting for Tanush: which candidate goes to the walkthrough. Pre-registered before any test frame is opened; one configuration each; nothing changed afterwards. Brightness 1 out of every headline.

**Then the color block** (two thirds of what No-correction misses is never painted; in normal light close-ups 8/8, touching 21/21; hidden: 7 of 127 barrels missed, 6 of them among the 30 flagged hidden, by M4's count of 2026-12-20, the earlier "45/52" was not reproduced):

| # | what | state |
|---|---|---|
| **M1** | Warm-light color: the lit blue lid (hue right, saturation 40–50 against 113) and lit orange past hue 13. Paint them without the walls, jars and tiles that plain wider ranges paint. One idea: a pixel may take the wider range only if its color is far from the table's own colors (the bottom-rows reader of L-g, per pixel, not per frame) | M1a done 2026-12-20: "far from the table" does not separate barrels from walls, jars and tiles (they are far from the table too); no version adopted. M1b done 2026-12-20: blue limits that follow a reading of the light separate lamp-lit blue (same numbers in every held-out fit; +0.67 on No-correction, one barrel under four lamps); lit orange is the color of lamp-lit wood, not separable |
| **M2** | Stage 11's channel for dark bands (research 2026-12-12, rule C): smaller offset than +8, a floor per side scaled by its own noise, the symmetric rule kept | done 2026-12-20: the offset is a small part, the brightness floor is what hides dark stripes; the fixed channel gains 2 placements on four ottoman frames and boxes the jar; not adopted |
| **M3** | Stage 12 in noise units: paint only pixels nearer the barrel's color than the camera noise at that brightness allows (the dim-scene strays) | done 2026-12-20: stopped at the pre-registered bar on both bases; noise units do not separate stage 12's barrels from its strays (both are dark on dark); not adopted |
| **M4** | Hidden barrels in normal light: 7 of 52 missed, a detector problem, not color | done 2026-12-20: 7 of 127 barrels in normal light (6 of the 30 flagged hidden), six causes; one small fix (the occluder's edge from the photo, +1 placement, one barrel) goes to the finalists; the count "7 of 52" was not reproduced |
| **M5** | The two failing noise copies: the still-camera filter loses thin slivers of half-hidden barrels (median of 3 drops pixels painted in only one copy); stage 12 blue boxes on the cluttered glass frame | done 2026-12-20. First half (M5a): the still camera loses the two barrels by adding paint (its memory), not by dropping it; a gentler rule fixes the failing copy on No-correction (in its finalist) and fails its plan on With-correction. Second half (with M3): the glass-frame boxes are not noise; nothing adopted |
| **M6** | Dave's orange barrel (look only): lit body half painted, the blue stripe reads gray (saturation about 0), the lower body in shadow. Every route fails: stripe uncolored, contrast 1.52 above / 0.52 below, no close-up. Diagnose what a fix would need | done 2026-12-20 (diagnosis): it misses on stage 11's lower side only (0.48 against 1.15); the train frames do not hold the case, so a fix needs new frames (shot list in `EXPERIMENTS.md`) |

**Block done 2026-12-20** (`reports/OVERNIGHT-2026-12-20.md`). The finalists: `No-correction+occluder-edge+light-following-blue` passes every check (+1.44 over No-correction, two physical barrels, "no clear difference" by the judge); the gentler still camera fails against its own base at the black table; `With-correction+occluder-edge` fails the flicker clause by one stray box under the camera-matched noise. The decisions wait in "Waiting on a decision" below.

## Next logic block (navigator, 2026-12-11, from looking at the C1s gallery)

| # | what | state |
|---|---|---|
| **L-a** | The add-only "already there" rule (`counting.is_on`, half the smaller box inside the other) ignores color and depth: in `lampcool3_wood_occl_04` the front blue barrel, painted by stage 11, is dropped because the back orange barrel's box overlaps it. Compare color and which barrel is nearer; count the occlusion frames it fixes | done 2026-12-13 on the clean photos: cause confirmed; the color-and-depth rule fixes 5 frames on C1s, 3 on today, 1 on N10S1, breaks none; noise checks ride on C2 / N2 |
| **L-b** | Stage 12 paints wood grain and dark furniture as specks that sometimes clump into boxes: paint only solid, barrel-shaped clumps, or skip it where the table is close to the barrel color | done 2026-12-13: solid against specks does not separate; dropping the paint of clumps that cannot fit one barrel cuts C1s's strays under the camera-matched noise 54 → 42 with no barrel lost (flicker clause PASS); the table-color skip removes nothing |
| **L-c** | A close-up path: the one-sided stripe and N10S1's close-up yield and two-color close-up, tried on C1s (Dave's `robot_snap2` blue barrel; `lampcool6_ottoman_close_01`) | done 2026-12-13 on the clean photos: the one-sided stripe on frame-cut rows finds 3 more close-ups per base, nothing on empty frames; the held blue barrel has no stripe to read; noise checks ride on C2 / N2 |
| **L-d** | For every miss: did the color step paint the barrel? Painted but no box = a logic bug; not painted = a color problem. One table by place | done 2026-12-12: most misses are color (C1s: 19.8 of 28.9 not painted; logic 4.5; a box that does not count 4.6); follow-up L-d2 (bottom edge of frame-cut barrels, 2.3) done 2026-12-13: the cause is the frame's side cutting the stripe; the lowest-row rule fixes 7 and breaks 9, not adopted |
| **L-e** | The full combination never run: C1s's pieces (body proposer, touching boundary, still camera) on N10S1, and N10S1's close-up rules on C1s | done 2026-12-13 on the clean photos: C1s's pieces on N10S1 +1.69 (9 / 0); N10S1's close-up rules add nothing on C1s; with everything 191.61 (N10S1_Cs_O) |
| **L-f** | **Dave-like warm indoor light.** On Dave's frames lit orange straddles hue 13, shadowed orange is under the saturation floor, the lit blue lid has the right hue but saturation about 50, shadowed blue is near-black, skin is inside the orange range. The stripe comparison still carries it: blue barrel's stripe +1.24 against −0.20 above / 0.00 below; orange barrel 1.52 above but only 0.52 below (lower body in shadow). Try an asymmetric sandwich (one side clearly above the bar, the shaded side weaker but the same sign); measure per barrel part what each rule paints on the warm-lamp sets | done 2026-12-13: per-part tables made; the asymmetric sandwich is not a finalist (today +1.4, C1s +0.1, N10S1 +0.9; the Dave-like form fires on a clean empty frame) |
| **L-g** | **The table from the bottom rows, after the close-up check** (Tanush 2026-12-12; the v1 table prior was dropped because a close-up fills the bottom rows). Read the table's color from the bottom rows with found barrels and close-up boxes masked out, only when enough clean table remains. Use it to decide whether wider color ranges are safe in this frame (danger depends on the table: Dave's dark table, saturation 35, is safe; the warm wood and tile are not), and as the "table" for body-against-table | done 2026-12-13 on the clean photos: the reader works (wrong on 0.5 to 3.5 % of frames; fails on a held barrel the detector does not box); the reading does not predict where wider colors are safe; neither use adopted |
| **C2 / N2** | The block's pieces combined (logic 2026-12-13; `wip/exp-c2`): C2 = C1s + L-a + L-c + L-b's shape rule; N2 = N10S1 + C1s's pieces + still camera + L-a + L-c | judged 2026-12-13: 187.0 and 192.6; judge's noise all PASS; camera-matched noise count gate and flicker clause PASS, 5 of 6 seeds each. Waiting for Tanush: which goes to a test look (`reports/OVERNIGHT-2026-12-13.md`) |

Dave (2026-12-11 meeting) is trying adaptation on the detector's numbers from whole-photo statistics, as opposed to adapting the color step; his result may change L-f and L-g.

Reading for L-f, L-g and Dave's idea (research chat, 2026-12-12, nothing run on frames): `reports/RESEARCH-2026-12-12.md`. L-f: the asymmetric sandwich has support (shading cannot flip the sign); part of the lopsided reading is our own `+ 8`; measure the offset first, then strong side + same sign + a shadow check. L-g: histogram peaks of the masked bottom band with a "no table" answer, never a median with a spread box; a wider range is safe when almost no clean table falls in its added part. Dave's idea: no source tested such switching at a new place; a strength floor tied to measured noise is the one adaptation with a physical reason.


## Now: the plan after the meeting with Dave, 2026-12-04 (agreed with Tanush 2026-12-09)

**How we work from here:** exploration. Get as many **normal** places working as possible (a living room like Dave's, ordinary light, some dim). Extreme places are out (a very orange, brightly lit table; "make your room brighter" is not an answer). **No new data for now** (Tanush has no time; a new place comes later). **Detector versions side by side:** every version we judge stays runnable by name (today, S3F, N10S1, the liked package, ...), with a gallery tab each, and a new idea is tried on more than one earlier version, not only the newest. The logic chat gets one message and triages, runs its own subagents and decides when to move on; it records results in `EXPERIMENTS.md` and reports in `STATUS.md`.

| # | what | state |
|---|---|---|
| **R1** | **The liked package without correction:** frame-edge rule, stage 12, edge blend, side blend, horizon clip. Judge it together; if it passes, it is the first candidate for a test look and walkthrough. Close-up yield and the two-color close-up: Tanush decides later | done 2026-12-09: PASS weak (+9.6); R1_live meets its plan; fails the new flicker gate on blinking stray boxes |
| **R2** | **Flicker, structurally,** on still frames only (Dave: the detector is off while the robot moves). Why noise changes the mask (pixels near a threshold), why a small mask change moves a box a lot (hard switches: seen vs predicted edge, side rules, the close-up row). Turn hard switches into gradual ones. **Flicker becomes part of `--gate`** for every future detector. Also: average a few frames while the robot is stopped (navigator 2026-12-09) | flicker gate built; switches traced (blends already in R1); mask cause found (hue limits), median of 3 + sticky pixels works on R1 (in C1s); guarded mean of four: −25 to −33 % flickering, shown on/off unchanged; camera-matched noise: today flickers about twice as much, C1s fails the flicker clause on dim-scene stray boxes. Open: a still lamp recording; strays as count or share |
| **R3** | **Cut a barrel out of a bigger blob by its stripe** (stripe position and width → the barrel's outline → check it fits). Meant to fix touching same-color pairs and the patch rule refusing barrels that touch their own color | done 2026-12-09: part b small, no loss; part a dropped |
| **R4** | **Stage 11 on half-hidden barrels, made safe:** keep the 24 barrels, drop the tins and the cluttered-empty boxes with the geometry and stripe checks after painting. The jar is accepted | done 2026-12-09: no clear difference; shape checks on its boxes stopped at measuring |
| **R5** | **Image correction, add-only:** today's colors keep every box; the corrected picture only adds boxes where none was found. The wider windows in patches are judged on top of it. Find the light where correction helps and use it only there | done 2026-12-09: R1A +5.7 over R1 PASS; no light rule. 2026-12-20: the add-only limit is lifted, With-correction corrects the picture the color step reads (`DECISIONS.md`) |
| **R6** | **Research → experiments.** Color (`reports/RESEARCH-2026-12-09.md`, section 6): all five to the logic chat, measuring step first. Shape and camera (`reports/RESEARCH-2026-12-09-shape.md`, section 7): to the logic chat now: (1) burst audit on our recordings, then a guarded mean of four frames (joins R2); (2) outline support from the photo's edge directions; (3) what is around and inside the box, both as verifiers after the color step, first on the boxes looser proposers add (R4, the patch windows). Waiting: (4) a 15-minute robot session (white balance at power-on, settle time, LEDs) needs Tanush at the robot; (5) the learned edge-direction verifier (HOG template): **done 2026-12-09, not adopted** (`wip/exp-r6-hog`): it loses about as many true boxes as it removes wrong ones, the jar scores more barrel-like than most barrels, FAIL at the wood desk on N10S1; flat learning curves, so no over-fitting to places, but a gray-edge template cannot see the difference. Ask VEX through Dave: camera locks, when white balance runs | color 1, 3, 4, 5 stopped at measuring; color 2: proposer clean PASS, seeds no clear difference; shape 1 done (calibrated noise built: count verdicts hold, C1s and N10S1_live lose the flicker clause); shape 2 and 3 stopped at measuring (cost half-hidden barrels); 4 and 5 wait |
| **R7** | Before any merge: a pre-registered test look, then a walkthrough, then Tanush's "understood" | C1s: plan drafted (`experiments/2026-12-10_test_look/PLAN-DRAFT.md`), not run; after the lamp recording |
| **R8** | Speed (candidate 311 ms against 89; stage 12 is 40 %) | measured 2026-12-10: C1s 298 ms against 79; first step: stage 11's response once per picture (computed 4 times now), then stage 12's colour distance. Not built. 2026-12-13, quiet laptop: today 68 ms, C1s 253, N10S1 243, C2 272, N2 380 |

**Scope of light (Tanush 2026-12-09):** brightness 1 is **out for now**; brightness 3 is **in** (the dim end of normal). Dave's two frames (`robot_snap0`, `robot_snap2`) are a private test: diagnose there, never tune there.

## Earlier: from the meeting with Dave, 2026-11-27

| # | what | who | state |
|---|---|---|---|
| **P1** | Our boxes on and off in Dave's camera viewer | logic | **checked live 2026-12-02**: on/off, 2 px visible, lag fine, `S` snapshot. Same day, on Tanush's ask: the vendor's boxes are hidden while ours are on (not yet seen live). Upstream commits for Dave to approve |
| **P2** | How fast is the detector, live? Time per stage | logic | **laptop measured 2026-11-30**: 105 ms mean, 86 median, 168 p90, 287 worst; contrast half of it. Speed-up (same boxes, 105 → 81 ms) **merged 2026-12-02**. **Live rate open**: `camview.measure_rate(robot)` |
| **P3** | Tanush explains the main program: per stage, OpenCV or our code, which stage draws a box | logic writes, Tanush reads | **table done 2026-11-30** (`HOW-IT-WORKS-SHORT.md`); walkthrough in chat |
| **P4** | The seg view shows the stripe by contrast: orange-by-contrast and blue-by-contrast look different from each other and from the fixed colors, with a legend | logic | open |
| **P5** | Contrast in ordinary hard light: dim, too warm, glare (no longer parked; navigator decision 2026-11-29) | Tanush shoots, logic measures | shoot list first, then experiments |
| **P6** | Later: a seg mode in the camera viewer | logic | after P1 and P4 |

## Tanush, at the robot (one sitting)

1. ~~The `b` key~~ done 2026-12-02. Look once that the vendor's boxes go away with `b`.
2. `from barrels import camview; camview.measure_rate(robot)`: the live frame rate.
3. Then the logic chat records it and drafts the email to Dave (approve the viewer change).

## Next shoot

**One new place: the gray wood table (low gloss) under a warm lamp.** It is the first place none of our methods were shaped on, so it is the fair test of contrast against the vendor. The 9-shot list (`DATA.md`), clutter last, with the tin and the jar among the clutter; vendor files on every frame. Claude boxes the frames (Claude proposes, Tanush reviews) and makes the split before running anything.

**Add at every place from now on** (the two unadopted experiments below need them): a close-up, a barrel cut by the frame side, a touching pair of the same color, a barrel half behind a box or a book. **Also asked:** the home white table with vendor files (makes the ASSUMED vendor rows measured). **Added 2026-12-02 (Tanush):** barrels off the table (on a book, held above the table), with vendor files, to see who copes when the geometry's "stands on the table" fails; vendor files at the wood desk and the black table under the dim lamp (is "too dark" a miss for the vendor too?); the backlit black table outdoors (F2).

**Added 2026-12-20 (from M6, M2 and M1b):** a dark table under one warm lamp with an orange barrel at 5 to 12 cm, with and without a hand (Dave's case; the train frames hold none); a second dark-band place besides the ottoman; lamp-lit orange barrels on a table that is not wood or tile.

## Waiting on a decision

| what | where | needs |
|---|---|---|
| Side occlusion by the occluder's straight edge in the photo: weak PASS, +2 barrels, 0 lost | `wip/exp-occl-photo` | more real side cuts (shoot), then judge again |
| Contrast gaps (close-ups, frame-cut, touching): +8 in-sample, each fix at one place | `wip/exp-contrast-gaps` | frames of those cases at other places |
| The viewer's `b` key | `viewer/`, `qml/` (commit `0c5f52d`) | Dave's approval |
| Which line goes to the walkthrough (recommended: No-correction, then the occluder edge; the light-following blue optional) | `reports/OVERNIGHT-2026-12-20.md` | 2026-12-21 (Tanush): both lines stay alive and every new piece is tested on both; the occluder edge and the light-following blue are tried on both and added if they work; he has enough of a walkthrough from the catch-up for now, no merge asked for |
| The gentler still camera: fixes the failing copy at the home white table, loses the black table against its own base | `experiments/2026-12-20_m5a_still_camera/`, the finalists' `ENTRY.md` (`wip/versions`) | **dropped 2026-12-21** (Tanush) |
| A box on a clean empty frame under noise copies, seen on the test frames only | `results/2026-12-20_test_look/summary.md` (`wip/versions`) | **go, 2026-12-21** (Tanush): the logic chat, with its own plan; many noise copies of the train frames' empty scenes, on both lines; no test frame reopened |
| M3's near miss: No-correction with stage 12's background test at one noise unit (strays 43 → 31, one barrel short of the bar) | `experiments/2026-12-20_m3_stage12_noise/ENTRY.md` | **go for a second try, 2026-12-21** (Tanush): its own plan (the report recommends a stricter bar), on both lines |
| The occluder edge on With-correction: flicker clause FAIL by one stray box under the camera-matched noise | the finalists' `ENTRY.md` | strays as a count or a share: explained to Tanush 2026-12-21, not decided |
| The close-up yield on No-correction: fixes Dave's blue barrel; on train one frame, together with the one-sided stripe (`lampwarm6_wood_close_01`) | `reports/OVERNIGHT-2026-12-13.md`, "Decisions" | Tanush; explained 2026-12-21, not decided |

## Open (logic)

| # | what | note |
|---|---|---|
| **F1** | Boxes flicker live under very small changes (Tanush 2026-12-02, black table outdoors) | **Display half done 2026-12-02** (3-of-4). **Logic half done 2026-12-03** (`wip/exp-flicker`): the box edges switched between seen and predicted at the tolerance; the edge blend F1 and live hysteresis F2 fix most of it (flickering 60 → 39 barrels, black-table recording gaps 7 → 0). **2026-12-04** (`wip/exp-color`): on the new candidate N10S1 with the side blend, hints in stage 11, the color patches and stage 12, and a tracker hold of 3 frames: flickering share 15.3 → 13.5 %, shown jumps under noise 89 → 29, recordings gaps 12 → 3, shown on/off 38 → 23. A flicker gate exists as an experiment (`flick_gate.py`), not yet in `report.py --gate`. **Waiting for Tanush:** pick, walkthrough and "understood" before merging |
| **F2** | Strong backlight: barrels in shadow, bright background, black table outdoors; the vendor finds them fairly well (Tanush 2026-12-02) | a good new place: shoot it with `tm save` (vendor files) and `tm rec` |
| **N9** | Dave's office: contrast adds 7 boxes | looked at 2026-11-27: mostly correct single barrels inside his grouped labels; one real wrong-color duplicate on snap 07 |
| **N6** | A photo-based check for near-barrel traps | the mask cannot tell a printed label from a barrel; the safe shape checks caught 2 of 24 |
| **B10** | A box with no stripe on bad paint near the frame bottom | only with wide orange thresholds (`lampmid6_ottoman_occl_02`, `lampwarm6_ottoman_core_01`); `closeup_pieces` tests the box bottom, not where the paint ends, and no fill check. Try: the paint must reach the frame bottom and fill at least half the box (`DETECTOR-MAP.md` B10) |
| **D3** | The barrels the hand thresholds still miss | which are the detector's, which no threshold could paint |

## Back seat (keep; resurface when the topic comes up)

- **Parallel, inside one frame (Tanush 2026-11-30):** contrast's `respond` reads only the photo, so it could run on a second core while the color step and stages 1–10 run. Maybe 10 to 20 ms less per frame; same boxes; changes how `detect_frame` is put together.
- **Parallel, across frames (Tanush 2026-11-30):** two detector processes on the live stream, each frame to whichever is free. About twice the answers per second, same lag; live code only.
- **Use more of the photo (C6):** how close a pixel came to passing; the barrel's outline against the table; what is at the unpainted places.
- **Calibration per place (C7):** one shot with known barrels at the start of a session; fine for data collection only. One frame was too narrow; keeping the fixed colors where they already find every barrel reached the hand level, as a hypothesis.
- **Adaptive thresholds (C5):** parked; failed four rounds.
- **Not adopted, on branches:** near-miss colors (`wip/exp-nearmiss`, PASS +13.7), self-calibration (`wip/exp-selfcal`, +13.8), peaks (`wip/exp-peaks`, +14.0), bluer than the light (`wip/exp-bluer-geom`, +13.25), white balance (`wip/exp-whitebalance`, numbers only). Contrast does their work; combined they add nothing above the noise (`wip/exp-combined`).
- **Older ideas:** a barrel with only its top or bottom showing; the stencil as a checker; the full-size cover box and `slice_behind` (built, off); "medium damage" realism on the new lights; lens height and auto exposure / white balance lock.
- **Tools:** the `hs_slider` sliders are hard on frames with orange or blue clutter.

## Ask Dave

- Approve the `b` key in his camera viewer (upstream change)?
- Can the camera's exposure and white balance be locked?
- Is a calibration shot per place allowed in data collection?
- Does reading a barrel's colors from a barrel already found count as image correction?
- Open questions in `meetings/MEETING-2026-11-27.md`, section 9.

## Done (newest first; details in `EXPERIMENTS.md` and `DECISIONS.md`)

- **2026-12-20:** the planned test look on Current, No-correction and With-correction (44.95 / 47.95 / 47.98 of 61 placements; both candidates not worse than Current); the color block M1 to M6 and its finalists (`reports/OVERNIGHT-2026-12-20.md`); the plain names as aliases in `wip/versions`; the gallery with nine tabs.
- **2026-12-02:** `wip/speed` and `wip/eval-contrast` merged (every condition judged, 261 frames, 219 placements, 10 places; margins +5.70 / −4.75; every place protected; N7 done); the `b` key checked live; vendor boxes hidden under `b`.
- **2026-11-30:** frame rate per stage measured; speed-up built on `wip/speed`; doc cleanup (meetings and reports in their own folders, TODO and STATUS rewritten); P3 OpenCV table.
- **2026-11-29:** the `b` key in Dave's camera viewer.
- **2026-11-27:** stripe by contrast adopted (`125aed7`); test look 2 (vendor frames ours 15 → 18 of 32, vendor 23); slack rule merged; contrast gaps and side occlusion by photo measured; the second pass of the collapse (18 numbers).
- **2026-11-26:** the review; `wip/final` merged; detector map; measurement fixed (placements, gate with margins, `judge.py`); the collapse (51 settings → 20 numbers, identical boxes); experiments C1–C4, E6–E9.
- **Before:** the week of 2026-11-18 (`archive/TODO-2026-11-18-to-11-29.md`).
