# STATUS.md — where we are

**Updated:** 2026-11-30. One screen. The plan is `TODO.md`; the week's story for Dave is `meetings/MEETING-2026-11-27.md`; the history before today is `archive/STATUS-before-2026-11-30.md`.

## What runs

`pipeline.detect_frame(frame)`: the fixed hs colors `eb863d84` (orange hue 3–13, S ≥ 140; blue hue 103–119, S ≥ 113), then the detector (ten stages, 18 numbers, no switches, with the slack rule), then stage 11, the stripe by contrast (default since 2026-11-27). Camera `AIM_4A8B6118_BOXFIT`. Stage by stage, what is OpenCV and what is our code: `HOW-IT-WORKS-SHORT.md`. Every check: `DETECTOR-MAP.md`.

## Numbers

| what | ours | vendor |
|---|---|---|
| ordinary train frames, 172 placements (each barrel once) | 156.6 (135.4 before contrast) | — |
| 6 measured places, 108 placements (train) | 92.3 | 83.3 |
| test look 2026-11-27: frames with vendor files, barrels found | 18 of 32 | 23 of 32 |
| test look: home / campus | 9 of 9 / 22 of 24 | assumed perfect |
| boxes on an empty frame (train and test) | none | — |
| time per frame, laptop (154 ordinary frames) | 105 ms mean, 86 median, 287 worst (about 9.5 a second) | — |

## Live

`BarrelViewer` and `BarrelTracker` in their own windows; the `b` key in Dave's camera viewer (built 2026-11-29, **not yet checked on the robot**); `camview.measure_rate(robot)` for the live rate (**not yet run**). Commands: `RUNBOOK.md`.

## Open

- **Tanush, at the robot:** the `b` key check and the live rate (`TODO.md`).
- **Tanush, reading:** `wip/speed` (same boxes, 105 → 81 ms) and the OpenCV table walkthrough.
- **Shoot:** the gray wood table under a warm lamp; side cuts, close-ups, touching pairs at every place.
- **Dave:** approve the viewer's `b` key; the questions in `TODO.md`, "Ask Dave".
- **Logic, next:** P4 (the seg view shows contrast), N7 (a new noise source for the pass rule).

## Measuring

`tools/judge.py` (the one pass rule), `tools/report.py --places` (each barrel once), `--vendor`, `--gate` (never-regress, six protected sets, measured margins in `results/baseline/margins.json`). Test frames only in a pre-registered planned look.
