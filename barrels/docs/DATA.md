# DATA.md — the frames, their labels, the splits, what to shoot

**Updated:** 2026-12-01 (every condition ordinary, so judged; every place protected). 2026-11-30: doc cleanup, the shoot logs condensed into one table of conditions, counted from `data/` and `data/splits.json`. Before capturing or using data, read "Now". New frames get their split at import, before any method sees them.

## Now (2026-12-01)

- **396 frames** in `data/raw/`; **261 train, 78 test** (`data/splits.json`; dev and `measured` empty). 155 frames have a vendor file (`data/vendor/`).
- **Ordinary (judged) conditions:** since 2026-12-01 every condition: 28 conditions at 10 places, 261 train frames, 219 placements. The black table, the wood lamp ladder (brightness 1 included) and the very dark ottoman were `extreme` or `excluded` until then; the classes stay in the code for a condition set aside later, and none uses them. (Until 2026-11-30: 17 conditions at 8 places, 154 train frames, 172 placements.)
- **Labels:** every split frame has box labels; slider labels (`_hs.json`) on 3 train frames of each of the 15 new conditions (45). No test frame is ever opened outside a planned look.
- **Next:** the shoot in "Open shot requests" below. After it: import, split, Claude proposes boxes, Tanush reviews, then score.

## Open shot requests

The data session reads this at the start of every sitting and tells Tanush what is open. Tick a request here (date, condition) when its frames are imported. Shoot order in every list: **clutter last** (all clutter shots in one run).

| # | request | why | from |
|---|---|---|---|
| **S1** | **A new place: the gray wood table (low gloss) under a warm lamp.** The 9-shot list below, clutter last, with **the tin and the jar** among the clutter (the shape traps), **vendor files on every frame**. If it is the same glossy gray table as ABP (`abpgray`), say so: the lamp would be new but not the surface. Optionally a calibration shot first (below). | The first place no method was shaped on: the fair test of stripe by contrast against the vendor. A new place counts; a new lamp on an old table does not. | `TODO.md` "Next shoot" and N3 (agreed 2026-11-27) |
| **S2** | **Side cuts by things that are not barrels:** a barrel hidden at the side by a box, a book, a charger, at about a half and three quarters hidden, left and right; also a slanted edge. On two or more tables. Keep one free barrel in view. Scene names: agree them with the data session before the import. | The photo-edge rule (`wip/exp-occl-photo`) and the bulge rule rest on 3 and 2 real barrels. | `EXPERIMENTS.md` 2026-11-27 (occlusion by photo), 2026-11-26 (side cut); `TODO.md` N10, E7 |
| **S3** | **Close-ups, frame-cut and touching barrels at a new place:** a barrel 1–2 cm from the bumper (stripe at or below the frame bottom), a barrel cut by the left or right frame edge, two blue barrels touching, two orange barrels touching. | The contrast-gap fixes each work at one place only, so leave-one-place-out cannot see them; a second place with these cases lets the judge test them. | `EXPERIMENTS.md` 2026-11-27 (contrast gaps); `TODO.md` N8 |
| **S4** | **The home white table with vendor files:** the 9-shot list under window light; ideally each shot three times without moving anything. | Makes the ASSUMED vendor rows on white tables measured; the repeats give a shot-to-shot noise floor (a second source of noise for the margins, `TODO.md` N7). | `TODO.md` "Data and Dave"; `STATUS.md` |
| **S5** | **Dim, too warm, glare** at ordinary places (a person still sees fine). Shot list to come from the navigator (task L5). | Decision 2026-11-29: these are ordinary places now. | `TODO.md` P5 |
| R2 | (optional) The 19-shot occlusion set (R1, below) on a second table. | R1 rests on one table. | 2026-11-20 |

**Before the next shoot:** find a plain orange block and a plain blue block (the R1 clutter for shots 13, 15, 19 was makeshift).

**Calibration shot (allowed for data collection only, 2026-11-26):** at the start of a place, free-standing barrels of both colors, near to far, with the usual clutter in view. It may tell us the light of the place later (`TODO.md` C7); agree its scene name before the import.

## How to shoot and import a condition

A **condition** = one table under one light. Names `4A8B_{light}_{surface}_{scene}_{nn}.png`; one short lowercase tag per light and per table, no underscores, reused across sessions. **The 9 shots, in this order** (clutter last, 2026-11-20):

| # | scene | shot |
|---|---|---|
| 1 | `neg_01` | the empty table |
| 2 | `core_01` | four barrels spread near to far, nothing else |
| 3 | `touch_01` | two or three touching, mixed colors |
| 4 | `close_01` | one barrel about 2 cm from the bumper |
| 5 | `edge_01` | one barrel cut by the left or right frame edge, one fully in view |
| 6 | `occl_01` | a barrel about half hidden behind a barrel of the other color, clutter behind |
| 7 | `occl_02` | a barrel about half hidden at the side by a clutter object |
| 8 | `clutter_01` | barrels among clutter, an orange or blue non-barrel next to a barrel |
| 9 | `neg_02` | clutter only, with one orange and one blue non-barrel |

Several lights on one arrangement: cycle the lights inside each scene without touching the robot or the table, and split by scene. Every shot is saved with the vendor's answer (`tm save`).

```zsh
python barrels/tools/import_snaps.py --src barrels/live/snapshots --light <tag> --surface <tag> --scenes neg,core,touch,close,edge,occl,occl,clutter,neg --dry-run   # then without --dry-run
python barrels/tools/make_splits.py --v2 --filter 4A8B_<light>_<surface>     # at once, before anything runs on them; add --by-scene for several lights
python barrels/tools/box_look.py --todo <light>_<surface>                     # Claude proposes boxes (below)
python barrels/tools/box_tool.py --filter <light>_<surface> --proposed        # Tanush checks every frame
python barrels/tools/hs_slider.py --filter <light>_<surface> --scenes core_01,clutter_01,occl_02   # slider labels, train frames only
```

Then add the condition to `data/conditions.json` the same day (place, light kind, `class` if not ordinary), and commit `data/raw`, `data/labels`, `data/vendor`, `data/splits.json`, `data/conditions.json`. Retake a bad shot at once and delete its `robot_snapN.png` before importing (the importer pairs files with the scene list in order).

## Conditions (counted 2026-11-30)

Every set in `data/raw/`. Place, light and class from `data/conditions.json`. Frames / train / test from `data/splits.json`; vendor = frames with a vendor file; hs = slider labels. Every split frame is boxed.

| condition `{light}_{surface}` | place | class | shot | frames | train / test | vendor | hs | test frames |
|---|---|---|---|---:|---|---:|---:|---|
| `window_light` (HOME) | home_white | ordinary, vendor assumed | 2026-10-19 | 21 | 16 / 5 | 0 | 0 | `core_04, edge_02, far_01, neg_03, touch_01` (locked 2026-10-19) |
| `campus_light` (CAMPUS) | campus_study | ordinary, vendor assumed | 2026-11-07 | 31 | 21 / 10 | 0 | 0 | one per scene tag with ≥ 2 frames |
| `lamp{warm,mid,cool}6_ottoman` | home_ottoman | ordinary | 2026-11-19 | 27 | 21 / 6 | 27 | 9 | `neg_01`, `occl_01` × 3 lights |
| `lampmid3_ottoman` | home_ottoman | ordinary (very dark; extreme until 2026-11-30) | 2026-11-19 | 9 | 7 / 2 | 9 | 3 | `neg_01`, `occl_01` |
| `overheaddim_palewood` | uc_palewood | ordinary | 2026-11-20 | 9 | 7 / 2 | 9 | 3 | `neg_01`, `occl_01` |
| `both_abpgray` | abp_gray | ordinary | 2026-11-20 | 10 | 8 / 2 | 10 | 3 | `neg_01`, `occl_01` |
| `window_abpwhite` (R1 occlusion set) | abp_white | ordinary | 2026-11-21 | 18 | 17 / 1 | 18 | 0 | `occlx_12` |
| `lamp{warm,mid,cool}6_glass`, `lampmid3_glass` | home_glass | ordinary | 2026-11-23 | 36 | 28 / 8 | 36 | 12 | `neg_01`, `occl_01` × 4 lights |
| `window_glass` (+ `occlx_16`) | home_glass | ordinary | 2026-11-23 | 10 | 8 / 2 | 10 | 3 | `neg_01`, `occl_01` |
| `lamp{warm,mid,cool}6_bathtile`, `lampmid3_bathtile` | home_bathtile | ordinary | 2026-11-23 | 36 | 28 / 8 | 36 | 12 | `neg_01`, `occl_01` × 4 lights |
| `window_black` | home_black | ordinary (glare; extreme until 2026-11-30) | 2026-11-16 | 15 | 10 / 5 | 0 | 0 | `close_01, clutter_01, neg_02, occl_01, touch_01` |
| `lamp{warm,mid,cool}{3,6}_wood` | home_wooddesk | ordinary (orange wood under a lamp; extreme until 2026-11-30) | 2026-11-16 | 78 | 60 / 18 | 0 | 0 | `neg_01`, `occl_03`, `touch_01` × 6 lights |
| `lamp{warm,mid,cool}1_wood` | home_wooddesk | ordinary (brightness 1, nearly black; excluded until 2026-11-30) | 2026-11-16 | 39 | 30 / 9 | 0 | 0 | the same × 3 lights |
| **total in splits** | | | | **339** | **261 / 78** | 155 | 45 | |

Not in any split (57 frames): the ruler set `4A8B_lampmid6_wood_calib_01–12` (boxed; geometry only); Dave's 20 office frames (12 with his boxes; outside check); the 25 home wood-desk frames of 2026-10-07/19 (unlabeled: 19 lamp-color baselines `{up,at,away}{cool,mid,warm}_wood_*`, and `upcool_wood_calib_01–05` + `ruler_01` for the first camera measurement).

The ordinary set (since 2026-12-01): every condition above = 28 conditions at 10 places, 261 train frames, 219 placements. Protected by the never-regress check: every place, ten sets: HOME, CAMPUS, GLASS, PALEWOOD, ABPWHITE, BATHROOM, OTTOMAN, ABPGRAY, BLACK, WOODDESK (`results/baseline/protected.json`). Until 2026-11-30 the ordinary set was 17 conditions, 154 train frames, and six sets were protected.

Recordings (gitignored, on Tanush's laptop): `data/recordings/2026-11-07_campus/{r1_static,r2_pan,r3_enter_leave,r4_hand_occlusion}/` (54–63 frames each, about 6 a second); `data/recordings/2026-11-16_wood/rec_2026-11-16_121306` (49), `data/recordings/2026-11-16_black/rec_2026-11-16_131933` (51); the 2026-11-09 live frame from Dave's desk, `data/recordings/LIVE-1109_robot_snap0.png`. Originals and check frames of every 2026-11-19 to 2026-11-23 shoot: `live/snapshots/{shot,check}_<date>_<surface>/` (local, not imported).

### What each set is (as-shot notes, condensed)

- **HOME** `window_light`: the v1 base set, white matte table, window light, 21 frames with masks, instances and boxes (boxes converted from instances 2026-11-03, fixed by Tanush). `conditions.json` places it at home; `DECISIONS.md` 2026-10-17 says the v1 set was shot at CMU. The hs colors were fit on its 16 train frames.
- **CAMPUS** `campus_light`: a glass-walled study room, daylight + ceiling lights, white table, four barrels (two of each). Part A (12): `room` 3 (the open room behind), `hand` 2 (a laptop and a hand behind), `plain` 3 (the laptop lid right behind), `window` 2 (a bright window behind), `neg` 2. Part B (19): the standard list (`core` 2, `far`, `close`, `topstripe`, `top`, `touch` 2, `occl` 2, `cluster` 2, `edge`, `clutter` 2, `neg` 3, `held`). Boxed 2026-11-08.
- **Ottoman** (2026-11-19): black woven fabric lid, matte, a raised rim at the far side; the lamp the only light, aimed down at the lid; lights cycled warm6, mid6, cool6, mid3 in each scene. Mid 3 is very dark (mean gray 9–18; barrels around the brightness floor of 40), yet the vendor names barrels on every mid-3 frame with barrels except `occl_02`. `occl_02`: a barrel half hidden by an eraser.
- **Pale wood** (2026-11-20, UC third floor): weak ceiling light, mean gray 115–143. The bare table reads orange (hue 8–13). `occl_02`: a barrel behind a black device. The vendor reports no barrel on `close_01`.
- **ABP gray** (2026-11-20): glossy gray table, window daylight + a weak yellow ceiling light, the window light changing; 9 shots + `held_01` (a blue barrel seated in the kicker: the kicker check passed, ours and the vendor boxed it). Orange paint reads very red here (hue 0–4). `occl_02`: a blue barrel half hidden by a purple stand. People in the background.
- **ABP white, the occlusion set R1** (2026-11-21, window light; `occlx_16` shot 2026-11-23 on the glass table): shot in clutter-last order and imported under the R1 numbers below. No free reference barrel in `occlx_10`, `occlx_11`. `occlx_15` and `occlx_16` have no barrels by design; on `occlx_15` the vendor boxed a fruit-printed wrapper (score 96).
- **Glass** (2026-11-23, home): white back-painted glossy glass by a window; a mirror image of every barrel in the table. Lamp warm6, mid6, cool6, mid3 with blinds closed (some window light leaks in), then window with the lamp off. Mid 3 is not dark (auto exposure; mean gray 123–131). Boxes: Claude proposed the 7 mid-6 train frames and `occlx_16`, Tanush accepted them unchanged, boxed the test frames by hand; copied to the other lights (view shift < 0.3 px) and checked.
- **Bathroom floor** (2026-11-23, home): beige stone-look tile, the lamp the only light, aimed down. Under the warm lamp the blue paint loses its color (hue 20–55, gray-olive). Boxed as for glass.
- **Wood lamp ladder** (2026-11-16, home wood desk): 13 scenes × 9 lamp settings (`lamp{warm,mid,cool}{1,3,6}`: color step, then brightness step), the lamp at the ceiling, the only light. `held_01` is the 0 mm close-up (the barrel seats in the kicker), `close_01` is 20 mm. Brightness 1 is nearly black (mean gray ≈ 20). Small view shifts in `neg_02` (warm3/6) and `occl_04` (cool3/6) after robot restarts. Boxed under `lampmid6` and copied to the other lights, each copy checked.
- **Black table** (2026-11-16, home, window daylight): strong glare (wall and a white object blown out), a reflection under each barrel. `held_01` = in the kicker, `close_01` ≈ 10 mm, `close_02` ≈ 20 mm (by eye); two barrels cut by the left edge in the close shots.
- **Ruler set** (2026-11-16): one orange barrel straight ahead at 0 (seated in the kicker), 10, 10, 15, 20, 25, 30, 50, 100, 150, 200, 300 mm from the robot's front edge to the near edge of the base (`data/calib.csv`); no 5 mm (the magnet seats the barrel), no `horizon` frame. The lamp was re-tilted that day: do not use these frames as `lampmid6` color data.
- **Wood-desk geometry frames** (2026-10-19): `upcool_wood_calib_01–05` at 50, 100, 150, 200, 300 mm (138, 78, 55, 42, 28 px wide); the camera sits ≈ 3 mm behind the front edge. These widths give f ≈ 356, the ruler marks ≈ 405 (`constraints.md` #2).
- **Dave's office** (barrels.zip, 2026-09-28; imported 2026-11-03): `DAVE_office_speckle_snap_00–11` (speckled gray-pink desk; his boxes recovered pixel-exactly, `source: dave_gt`, `clean: false`; his boxes sometimes group barrels, so indicative only) and `DAVE_office_dark_snap_12–19` (dark table, warm dim light, no truth). `tools/import_dave_zip.py`; notes in `reports/DAVE-barrels-zip-notes.md`. Never tuned on.

### R1 — the occlusion set (19 shots; complete 2026-11-23)

What each `occlx_NN` frame is. "Box" = a matte box or book that is not orange or blue. One free barrel in view except in 15, 16 (and, as shot, 10, 11).

| # | shot | # | shot |
|---|---|---|---|
| 1 | behind a box's straight upright edge, about half hidden | 11 | a barrel of the other color straight in front, hiding a quarter to a half |
| 2 | the same, about three quarters hidden | 12 | a pen or marker stand in front of the middle |
| 3 | the same from the other side, about a third showing | 13 | next to a plain orange or blue block |
| 4 | the box edge tilted, about half hidden | 14 | a hand resting on a barrel, down to just above its stripe |
| 5 | seen through an off-centre gap between two boxes | 15 | NO barrels: striped-looking clutter |
| 6 | a book lying flat in front, hiding the lower third | 16 | NO barrels: an orange thing on a blue thing, both barrel-wide |
| 7 | the same, hiding the lower half | 17 | only a quarter inside the left or right frame edge |
| 8 | a book or ruler held level in front, hiding the upper half | 18 | a pencil in front of the stripe near one end |
| 9 | two of the same color side by side, the back one half hidden | 19 | a blue block hiding three quarters of an orange barrel, its top lower than the barrel's |
| 10 | two of the same color, one nearer, half hiding the other | | |

## Storage and naming

Small hand-taken sets are **committed to git**: images in `data/raw/`, labels in `data/labels/`, the vendor's answers in `data/vendor/`, splits in `data/splits.json`, place and light per condition in `data/conditions.json`.

`{robot}_{light}_{surface}_{scene}_{nn}.png`, e.g. `4A8B_window_light_touch_02.png`.

- **robot:** `4A8B` (= AIM-4A8B6118); `DAVE` for Dave's snapshots.
- **light:** `window`, `overhead`, `overheaddim`, `both` (window + weak overhead), `campus`, the lamp ladder `lamp{warm,mid,cool}{1,3,6}`, the older home-lamp tags `{up,at,away}{cool,mid,warm}`; new tags as needed (`dim`, `sun`, …).
- **surface:** `light` (white matte table), `black`, `wood` (home wood desk), `ottoman`, `palewood`, `abpgray`, `abpwhite`, `glass`, `bathtile`; extend as needed.
- **scene:** `core`, `far`, `close`, `top` (lid only), `topstripe` (lid + stripe, bottom below the frame), `touch`, `occl`, `occlx` (R1), `cluster`, `edge`, `glare`, `shadow`, `clutter`, `held` (in the kicker), `neg` (no barrels), `calib`, `ruler`, `horizon` (a mark at camera height on a far wall), and the 2026-11-07 backdrops `room`, `hand`, `plain`, `window`.
- **nn:** a two-digit counter per (robot, light, surface, scene).

**Capture:** `tm save` in the live programs (`RUNBOOK.md`), or the camera viewer's `s` (no vendor file); both write `snapshots/robot_snapN.png`. Import right away with `tools/import_snaps.py` (it renames in shooting order; do not mix the two capture paths in one session). `tm rec` writes ten-second sequences to `snapshots/rec_<stamp>/` for replay.

**Vendor detections** (since 2026-11-18, checked on the robot 2026-11-19): `tm save` also writes `robot_snapN_vendor.json`, what the robot's built-in detector reported when that frame arrived; `import_snaps.py` moves it to `data/vendor/<stem>_vendor.json` (`io.vendor_path`, `io.load_vendor`, `io.vendor_barrels`). It is a measurement of the vendor, **never a label**. Schema, version 1:

```json
{"version": 1, "available": true, "error": "", "time": 1763480000.1, "frame_count": 412, "read_at": "frame",
 "image_size": [640, 480], "source_size": [320, 240], "classnames": ["SportsBall", "BlueBarrel", "OrangeBarrel", "Robot"],
 "objects": [{"name": "OrangeBarrel", "class_id": 2, "bbox": [200, 120, 250, 180], "raw": {"type": 4, "id": 2, "type_str": "aiobj", "originx": 100, "originy": 60, "width": 25, "height": 30, "score": 90, "name": "OrangeBarrel"}}]}
```

`bbox` = `[x0, y0, x1, y1]` in our 640 × 480 pixels, half-open (the vendor's 320 × 240 box × 2, clipped; `null` if unusable); `raw` is the vendor's item untouched; `objects` lists everything it reported. `available: false` (reason in `error`) means "not measured", not "saw nothing". `read_at`: `frame` or `save`. Scored by `tools/report.py --vendor` (`EVAL.md` §4).

## Labels

**Boxes are the truth** the detector is scored against. Slider labels are hand-set color thresholds. Masks are the v1 segmentation truth. Instances are superseded.

### Box labels — `<stem>_boxes.json` (since 2026-11-02)

```json
{"version": 1, "stem": "4A8B_window_light_touch_01", "image_sha1": "…", "reviewed": true,
 "negative": false, "clean": true,
 "barrels": [{"id": 1, "color": "orange", "bbox": [212, 160, 290, 262], "flags": ["occluded", "bottom_estimated"], "note": ""}]}
```

- `bbox` = `[x0, y0, x1, y1]`, half-open, clipped to the frame. `color` = the body color.
- `negative` = no barrels. `clean` = nothing orange or blue besides barrels; a box on a clean empty frame always fails (`EVAL.md`).
- `flags` ⊆ {`occluded`, `truncated` (frame edge; set automatically), `held`, `bottom_estimated`, `no_stripe`}.
- `source` = `manual` | `from_inst` | `from_inst+manual` | `dave_gt` | `claude_proposal` (then each barrel has `moved`, `proposed_bbox` / `proposed_color`, and the file a `proposal` summary).

**Rules.** Draw the **full barrel**: lid top to where the base meets the table, bulge to bulge. Draw **through occluders** as if transparent, flag `occluded`; if the bottom cannot be seen, estimate it from the size and flag `bottom_estimated`. A frame-cut barrel's box **stops at the edge**. A shadowed bottom you can see is the bottom. Reflections are not barrels. Other orange/blue objects get no box; set `clean: false`. A held barrel is boxed normally, flag `held`. 1–2 px is enough (the tolerance is a tenth of the height).

**Tool:** `python barrels/tools/box_tool.py [--filter <light>_<surface>] [--unlabeled] [--proposed]`. Drag on empty space to draw; click a box to select; drag an edge or corner to move it; an edge within 2 px of the right or bottom frame edge snaps onto it. `o`/`b` color; `x`/`h`/`e`/`s` toggle occluded / held / bottom_estimated / no_stripe; `c` clean; `d` delete; `u` undo; `g` the expected barrel size at the cursor row; `v` raw view; `w` save; `n`/`p` save and move; `q` save and quit. `copy_boxes.py --from-light <light> --surface <tag>` copies one light's boxes to the others of the same arrangement (`reviewed: false` until checked; never overwrites).

### Box proposals — `<stem>_boxes_proposed.json` (since 2026-11-24)

**Claude proposes every box by looking at the picture; Tanush reviews every frame** (decisions 2026-11-24, 2026-11-26). Never from our detector or the vendor's (both are scored against these labels). Nothing that scores, reports or splits reads `_boxes_proposed.json` (a test guards it). Train frames and no-split frames only; a test frame or an unsplit frame is refused.

Format: a box label plus `"proposed_by": "claude"`, a `note` per barrel where it is not obvious, a frame `note`, no `reviewed`. In `box_tool.py` proposed boxes show **dashed**: `a` accepts, fix boxes with the usual keys (a changed box turns solid), `r` deletes all (`u` brings them back); on an untouched proposal `n`/`p`/`q` move on without saving.

Accuracy (2026-11-24, 12 train frames already boxed by Tanush, proposed blind; `results/2026-11-24_box_proposals/summary.md`): 27 of 27 barrels, 0 extra, 0 color mistakes; IoU median 0.89 (worst 0.80); edges median 1 px, worst 5 px; proposals sit about 2 px inside on the left and top; check edges, `occluded` and `clean`.

**Procedure, after `make_splits.py`:**

1. `python barrels/tools/box_look.py --todo <light>_<surface>` lists the frames to propose (train, no label, no proposal).
2. Per frame: `box_look.py <stem> --out /tmp/look.png`; zoom on each barrel with `--zoom x0,y0,x1,y1 --grid 10` and read the four edges; for a hidden bottom or side, `--expect x,y` draws the expected barrel; flag and note it.
3. Draft `/tmp/<stem>.json`, check it with `box_look.py <stem> --boxes /tmp/<stem>.json --out /tmp/check.png`, then `--save` writes the proposal.
4. Commit, and tell Tanush: `box_tool.py --filter <light>_<surface> --proposed`.

### Slider labels — `<stem>_hs.json` (since 2026-11-18)

The hs color model's numbers set by hand on one frame: per color a hue range and a saturation floor, and since 2026-11-25 the label's own brightness floor and horizon row.

```json
{"version": 1, "stem": "4A8B_window_black_core_01", "image_sha1": "…",
 "orange": {"h_lo": -3, "h_hi": 16, "s_lo": 120}, "blue": {"h_lo": 100, "h_hi": 122, "s_lo": 90},
 "hue_units": "opencv 0-179; h_lo may be negative across the red wrap (-3 = 177)",
 "v_min": 40, "horizon_row": 50, "base_model": "eb863d84", "detector_git": "2b6ca83", "boxes_drawn": 4,
 "criterion": "as much barrel painted as needed to detect it, as little else as possible",
 "reviewed": true, "note": ""}
```

- Hue in OpenCV units, both ends included; orange's hue runs on a line from −30 to 149 across the red wrap (−3 = 177), blue's 0 to 179; `h_lo ≤ h_hi`. `s_lo` = HSV saturation floor. All ints.
- `v_min`, `horizon_row`: the label's gates (`hslabel.gates_of`); every label before 2026-11-25 holds today's 40 and 50. `detector_git`, `boxes_drawn`: the detector that drew the boxes on screen and how many. `io.load_hs` refuses the label if the image changed.
- The segmentation a label stands for: `pipeline.segment(frame, hslabel.model_from_thresholds(hslabel.adopted_model(), io.load_hs(stem)))`.
- Labels saved from a proposal also carry `proposed`, `proposed_by` (`claude` / `computed` / null), `moved`, `proposal`, `ranges`.

**Criterion:** as much barrel painted as needed to detect it, as little else as possible. Paint every barrel first, keep everything else dark second; stop where outside paint climbs faster than barrel paint. **Every stripe must be painted** (accept a little outside paint for a shaded stripe). Clutter in the barrels' own colors cannot be separated by these numbers: ignore it.

**Which frames:** three per condition, train only. The tool's default is `core_01, occl_01, clutter_01`; where `occl_01` is a test frame (every condition since 2026-11-19) use `--scenes core_01,clutter_01,occl_02`. Test, geometry-only and unsplit frames are always refused.

**Tool:** `python barrels/tools/hs_slider.py [--filter …] [--scenes … | all] [--unlabeled] [--scale 1] [--list]`. Left the raw frame; right the painted pixels and the boxes today's detector draws from them; eight sliders (1–6 the hue and saturation numbers, 7 the V floor 0–150, 8 the horizon row 0–150; blue hue reaches 0–179). A frame opens with its saved label, else Claude's proposal (`<stem>_hs_proposed.json`), else the computed proposal (`hsrange.py`, from your boxes), else the adopted values. Each slider shows its feasible range as a green band. Keys: `1`–`8` select, `-`/`=` step 1, `[`/`]` step 5; `b` detector boxes; `t` your boxes; `m` flat or own color; `r` reset; `c` copy the previous frame's; `u` undo to loaded; `w` save (nothing is saved without it); `n`/`p`; `q`. `--render-grid out.png --try adopted --try computed --try "o:…;b:…;v:NN"` writes a comparison picture; `--save-proposal "o:…;b:…" --reasoning "…"` writes Claude's proposal; `--no-propose` turns proposals off. Proposals are never labels.

### Pixel masks — `<stem>_mask.png` (v1) and instances (superseded)

Masks: one channel, **0** other, **1** barrel orange (body or stripe), **2** barrel blue, **255** ignore (glare). Painted with `tools/label_tool.py`; all 21 HOME frames have one. Instances (`<stem>_inst.png` + `.json`, `instances.py`, `tools/instance_tool.py`) were the source of the HOME box labels and are no longer edited.

## Splits

`data/splits.json` is written by `tools/make_splits.py`: seeded, append-only, a stem never moves. Test is **never used for tuning** (`EVAL.md` §8).

- **HOME (v1):** test locked 2026-10-19, the 5 frames in the table above.
- **Every later set:** assigned at import, before any method sees the frames. `make_splits.py --v2 --filter 4A8B_<light>_<surface>`: one frame per scene tag with ≥ 2 frames to test. **One arrangement under several lights:** `--by-scene` (since 2026-11-16): the unit is `{surface}_{scene}_{nn}`, all its lights share a split, one arrangement per scene tag with ≥ 2 arrangements to test.
- **In no split:** `calib`, `ruler`, `horizon` (geometry only), Dave's frames, the 2026-10 wood-desk frames.
- **`measured`** (mm ground positions, defined 2026-10-28): never shot; deferred with the world map (2026-11-02).
- Totals today: train 261, test 78 (counts per condition in "Conditions").
