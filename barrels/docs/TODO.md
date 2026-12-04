# TODO.md — what is next

**Updated:** 2026-12-04 (the color + logic + flicker block, on `wip/exp-color`; 2026-12-03: flicker part (b) and the stack with the edge blend, on branches; `wip/speed` and `wip/eval-contrast` merged; `b` key checked live; earlier: 2026-11-30 doc cleanup; the full list of 2026-11-18 to 2026-11-29 is `archive/TODO-2026-11-18-to-11-29.md`). Rule: updated whenever a task starts, finishes or changes priority, together with `STATUS.md`. Roles since 2026-11-29: the navigator chat plans and owns this order; the logic chat builds, measures and records.

## Now: from the meeting with Dave, 2026-11-27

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

## Waiting on a decision

| what | where | needs |
|---|---|---|
| Side occlusion by the occluder's straight edge in the photo: weak PASS, +2 barrels, 0 lost | `wip/exp-occl-photo` | more real side cuts (shoot), then judge again |
| Contrast gaps (close-ups, frame-cut, touching): +8 in-sample, each fix at one place | `wip/exp-contrast-gaps` | frames of those cases at other places |
| The viewer's `b` key | `viewer/`, `qml/` (commit `0c5f52d`) | Dave's approval |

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

- **2026-12-02:** `wip/speed` and `wip/eval-contrast` merged (every condition judged, 261 frames, 219 placements, 10 places; margins +5.70 / −4.75; every place protected; N7 done); the `b` key checked live; vendor boxes hidden under `b`.
- **2026-11-30:** frame rate per stage measured; speed-up built on `wip/speed`; doc cleanup (meetings and reports in their own folders, TODO and STATUS rewritten); P3 OpenCV table.
- **2026-11-29:** the `b` key in Dave's camera viewer.
- **2026-11-27:** stripe by contrast adopted (`125aed7`); test look 2 (vendor frames ours 15 → 18 of 32, vendor 23); slack rule merged; contrast gaps and side occlusion by photo measured; the second pass of the collapse (18 numbers).
- **2026-11-26:** the review; `wip/final` merged; detector map; measurement fixed (placements, gate with margins, `judge.py`); the collapse (51 settings → 20 numbers, identical boxes); experiments C1–C4, E6–E9.
- **Before:** the week of 2026-11-18 (`archive/TODO-2026-11-18-to-11-29.md`).
