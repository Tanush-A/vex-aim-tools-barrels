# STATUS.md — where we are

**Updated:** 2026-11-29 (navigator). Read `meetings/MEETING-2026-11-27.md` (the week, brief) and `reports/REPORT-2026-11-27.md` (the two days of review and experiments). The history below this block is from before 2026-11-26 and is out of date in places (doc cleanup is on the TODO).

## Now (2026-11-29)

- **Roles:** this chat is the navigator; a separate logic chat does code and experiments. Tasks are handed over by Tanush (paste).
- **From the meeting with Dave (2026-11-27):** P1 our boxes on/off in the camera viewer; P2 frame rate per stage; P3 OpenCV vs our code, stage by stage; P4 the seg view tells orange-by-contrast from blue-by-contrast; P5 contrast under dim, warm and glare light (no longer parked); P6 later a seg mode in the camera viewer. Details and order: `TODO.md`, top.

## Now (2026-11-27)

- **What runs:** fixed hs colors `eb863d84` → the collapsed detector (ten named stages, 18 numbers, no switches; `DETECTOR-MAP.md`) with the slack rule (merged 2026-11-27), then **stripe by contrast** (the default since 2026-11-27, `pipeline.detect_frame`).
- **Numbers:** train, ordinary, 172 barrels counted once: 156.6 (135.4 before contrast). **Test look 2026-11-27:** frames with vendor files ours 18, vendor 23 of 32; home 9/9, campus 22/24. Vendor comparison (6 places, 108): today 70.8, contrast 92.3, vendor 83.3.
- **Measuring:** `tools/judge.py` (one pass rule), `tools/report.py --places` (each barrel once), `--gate` (never-regress with a margin; six protected sets).
- **Boxes in Dave's camera viewer (2026-11-29):** press `b` in the normal viewer under plain `simple_cli` (`RUNBOOK.md`). Small upstream change in its own commit, for Dave to approve. Tested offscreen on saved frames; **live check on the robot with Tanush still to do**.
- **Frame rate (2026-11-30, Dave):** `detect_frame` 105 ms mean, 86 median, 168 p90, 287 worst on the laptop (154 ordinary train frames): about 9.5 frames a second with the detector on every frame; boxes 0.1 to 0.25 s behind. Contrast is half of it (`respond` 31 %), then `find_pieces` 15 %. Robot stream not measured yet: `camview.measure_rate(robot)` (`EXPERIMENTS.md`).
- **Open:** live check of the `b` key and the live frame rate; walkthrough of contrast; the test look; a new warm-light place; the home white table with vendor files; questions for Dave (`meetings/MEETING-2026-11-27.md` section 9).

## (history) What runs

hs color model `eb863d84` (orange hue 3–13, S ≥ 140; blue hue 103–119, S ≥ 113; fit on the 16 home frames) → stripe detector, hardening a–g, with the reason log, `stripe_join` and `cap_behind` (2026-11-18); side-occlusion fix in the code but switched off → provisional camera `AIM_4A8B6118_BOXFIT`. Live: `BarrelViewer`, `BarrelTracker`, `tm seg` with a second window. Eval: `python barrels/tools/report.py`.

## Numbers (train frames, v2 rule)

| set | found | note |
|---|---|---|
| home (white, window) | 28 of 29 | the miss is the wedge barrel in `cluster_01` |
| campus (white) | 35 of 35 | |
| black table | 2 of 26 | parked as extreme (glare) |
| wood, bright lamp | 7 of 126 | parked as extreme |
| Dave's office | 11 of 34 (0.47) | indicative, his boxes group barrels |

No false box on any clean empty frame. Test frames (47) untouched.

## What we know (2026-11-16, `EXPERIMENTS.md`)

- Barrel colors move between settings: hue by about half a range, blue loses saturation under a warm lamp; the black table shifts them as much as a lamp does.
- One fixed color range for every table fails (wide paints the wood table and the home wall, tight misses the barrels).
- Thresholds read from each frame's labels reach about two thirds on black and cool-lit wood, almost nothing under mid and warm lamps: thresholds alone are not enough there; many misses are stripes that come out in pieces.
- Given perfect home masks the detector finds 28 of 29; with medium simulated damage 64 of 145. Left on the white tables: 1 hidden at the side (campus `occl_02`; A2) and 2 in home `cluster_01` (A3). Expected sizes are right; bottoms inferred from the top row are 4–7 px low for far barrels (A4).

## New data (data session, 2026-11-19; details in `DATA.md`, "Conditions shot this week")

- **2026-11-23: 9 more conditions in (15 in all), R1 complete.** Glass table at home (white back-painted, mirror reflections of every barrel) under lamp warm 6 / mid 6 / cool 6 / mid 3 and window (45 frames + `occlx_16`, split by scene 36 / 10), and the bathroom tile floor under the four lamp settings (36 frames, split 28 / 8); vendor files on all. On the bathroom test frame **ours found neither barrel, the vendor both** (blue washed out by the yellow light, saturation about 94 against the floor of 113). Boxed (Claude's proposals by looking, accepted unchanged by Tanush; test frames by hand; copies checked); slider labels on all 27. White table skipped this week (Tanush: assume the vendor perfect there; not measured). Ready for F and the vendor comparison.
- **2026-11-21: the occlusion set shot** (R1, 18 of 19, `4A8B_window_abpwhite_occlx_*`, white table at ABP under window light, vendor files on all; split 17 / 1; not boxed). These are the first real occlusion frames. `occlx_16` is open. On a heavy-overlap test frame (not imported, kept locally) ours boxed all four barrels and the vendor drew a duplicate.
- **2026-11-20, later: condition 6 in**, the glossy gray table at ABP on campus under window light plus a weak yellow overhead (10 frames with vendor files incl. `held_01`, split 8 / 2, not boxed). The table does not read as a barrel color. On the first test frame **our detector missed the orange barrel** (the orange paint reads very red here, hue 0–4, on or below the lower edge of 3–13); the vendor found it. **The kicker check passed** (ours and the vendor boxed a barrel seated in the kicker), so the close-up check is done. The occlusion set was not shot (the window light was changing).
- **2026-11-20: condition 5 in**, pale wood under weak overhead light on campus (9 frames with vendor files, split 7 / 2, not boxed). The table itself reads orange to the camera, and on a test frame our detector drew one false box on bare table: another case for the adaptive thresholds. **The close-up check passed** there (ours boxed near and far barrels on all three test frames; the vendor missed the near one on two); a barrel seated in the kicker is still unchecked.
- **2026-11-19: 4 conditions in.** The black ottoman lid at home under the lamp aimed down at it, at warm 6, mid 6, cool 6 and mid 3: 36 frames, every one with the vendor's saved answer, split by scene 28 train / 8 test. Not boxed yet, no slider labels yet (Tanush, after a later shoot).
- **The vendor save works** (the first real vendor files; `report.py --vendor` can run on them once the frames are boxed).
- **First look, no score:** with the lamp at mid 6 the barrels are plain to see and the vendor reports them, but our fixed color ranges miss them (orange reads hue 14 to 19 against our 3 to 13; blue sits on the lower edge of its range), and our detector drew no box on the three check frames. `lampmid3` is very dark (barrels around the brightness floor of 40) and the vendor still names barrels on it. This is the kind of case the adaptive thresholds (F) are for.
- **Boxes done 2026-11-21** on all 73 new frames (Tanush); **slider labels done** on `core_01`, `clutter_01`, `occl_02` of all six conditions (18 frames): they paint 2–3 × more barrel than the adopted values on the ottoman lid and a quarter of the outside paint on pale wood (`DATA.md`). Ready for F. `tests/test_labels_consistency.py` fails on `occlx_15` (a no-barrel shot by design, not named `neg`): the label is right, the test needs the exception (main session).
- **Open:** slider labels and slider labels for the ottoman frames; the 16-shot occlusion set (R1 in `DATA.md`); no white-table condition has a vendor file yet.

## Now

`TODO.md`: Claude on A2, A3, A4, H, I now; Tanush shoots and labels as tables come up; F as data arrives; G on Sunday.

## Tanush's part

Shoot and label (E) with the data session (`HANDOFF.md` has its prompt); live-check B and the close-up fix; read A's walkthrough when it is ready.

## Open questions

Can the camera's auto exposure / white balance be locked (not asked yet)? The vendor save works on the robot (checked 2026-11-19, `RUNBOOK.md`); its moving-barrel timing and stream-speed checks were not done.
