# HOW-IT-WORKS, the short version — start here

**Updated:** 2026-12-01 (scoring: every condition judged, every place protected, new margins). One page to understand, or re-explain, the detector. The long form with worked numbers is `HOW-IT-WORKS.md`; every check with its number is in `DETECTOR-MAP.md`; how the files fit is in `ARCHITECTURE.md`.

## The chain

**Photo (640 × 480) → class mask → barrels → plus the barrels found by contrast → photo with boxes.** One call does it all: `pipeline.detect_frame(frame)`. Every caller uses it: `tools/detect_image.py`, the live programs, the `b` key in the camera viewer, `report.py`, `judge.py` and the gate.

```
python barrels/tools/detect_image.py barrels/data/raw/4A8B_window_light_touch_02.png
```

Nothing is learned from the photo being looked at, and no pixel is changed. The only fitted numbers are a hue range and a saturation floor per color, fit once on the home frames. Everything else is physics: barrel size, camera height, tilt.

## Stage by stage: what uses OpenCV, what is our code, what draws a box

In the order `detect_frame` runs them. "OpenCV" names the exact call; everything else is our code in numpy and plain Python. "Boxes" is the number of final boxes each stage drew on the 154 train frames judged on 2026-11-30 (288 in all; checked 2026-11-30 by tracing every run).

| # | stage (function) | what it does, in one line | OpenCV or our code | draws a box? | boxes |
|---|---|---|---|---|---|
| — | color step (`pipeline.segment`) | each pixel becomes orange, blue or other: below row 50, brightness at least 40, hue and saturation inside the color's range | `cv2.cvtColor(BGR2HSV)` for hue and saturation; the tests are our code (numpy) | no | — |
| — | sandwiches (`detector.sandwiches`) | prepares stages 2 and 8: where each color has the other color right above and right below it | `cv2.morphologyEx(MORPH_CLOSE, 3 × 3)` to fill 1-px gaps; the rest our code (numpy) | no | — |
| 1 | pieces (`find_pieces`) | blobs of barrel color; a blob two barrels wide is cut at its waist; size checks | `cv2.morphologyEx(MORPH_CLOSE, 3 × 3)`, `cv2.connectedComponentsWithStats` (8-connected); the cutting and checks our code | no, keeps pieces for stage 4 | — |
| 2 | stripes (`find_stripes`) | a band of one color with the other color right above and below, at the stripe size its row predicts; read again at the seams if too thin | `cv2.connectedComponentsWithStats`; the checks our code | no, makes stripes | — |
| 3 | one box per stripe (`boxes_from_stripes`) | the stripe's row gives the distance, the distance the full box; seen edges used when they agree | our code (numpy) | **yes**, most boxes | 196 |
| 4 | close-ups (`closeup_pieces`) | a stage-1 piece with no stripe is a barrel only when its stripe is below the frame | our code | **yes** | 19 |
| 5 | verify (`drop_seen_through`) | drops a box read from a nearer barrel's own picture | our code (numpy) | no, deletes | 3 dropped |
| 6 | caps (`caps_behind`) | a barrel-wide top showing above a found nearer barrel is a barrel behind it | `cv2.morphologyEx(MORPH_CLOSE, 3 × 3)`, `cv2.connectedComponentsWithStats`; the checks our code | **yes** | 5 |
| 7 | pairs (`post_pairs`) | two thin slices at the same rows, one barrel apart, are one barrel behind a post | our code | **yes** | 0 here |
| 8 | half stripes (`half_stripes`) | a stripe with body on one side only is a barrel hidden from above or below | `cv2.connectedComponentsWithStats`; the checks our code | **yes**, may replace a stage-3 box | 2 |
| 9 | verify again (`drop_seen_through`) | stage 5 again, on every box | our code (numpy) | no, deletes | 0 dropped |
| 10 | verify the readings (`drop_single_reading`) | a box placed from a guessed side needs a seen top, bottom or full width | our code | no, deletes | 3 dropped |
| 11 | stripe by contrast (`contrast.add_boxes`) | finds a band redder or bluer than the body above and below it, paints that barrel in its own colors, runs stages 1–10 again on the painted mask, adds the new boxes | our code (numpy), no OpenCV of its own; the re-run of stages 1–10 uses their calls above | **yes**, adds only | 66 |

Then the boxes are drawn with `cv2.rectangle` (`detector.draw`, 1 px; 2 px in the camera viewer). Loading a photo from disk is `cv2.imread`; on the robot the frame comes from the camera stream.

So OpenCV does four jobs: color conversion, closing small gaps, grouping touching pixels into blobs, and drawing. Every decision about what is a barrel and where its box goes is our code. Six stages can draw a box (3, 4, 6, 7, 8, 11); three only delete (5, 9, 10).

## 1. Color step (`pipeline.py`, the hs model `eb863d84`)

A pixel is a barrel color when it is below row 50, brighter than 40, its **hue** is inside the class's range and its **HSV saturation** is above the class's floor. Orange: hue 3–13, S ≥ 140. Blue: hue 103–119, S ≥ 113. Two experimental switches exist and are off: `hs_adapt` (thresholds that follow the frame's histogram) and `hs_light` (blue follows the light). Both failed their tests (`EXPERIMENTS.md` 2026-11-24, 2026-11-25).

## 2. Camera geometry (`geometry.py`)

A pinhole camera 43.47 mm above the table, tilted down 22.25°, focal length 400 px, horizon row 76 (`AIM_4A8B6118_BOXFIT`). The barrel is 24 mm tall, 25.5 mm wide at the bulge, with a 6 mm stripe at mid-height. For a barrel at any distance the geometry gives its top row, stripe rows, bottom row and width (`barrel_rows`); seeing any one of them gives the distance, and so all the others. At 20 cm: 51 px wide, 55 px tall, bottom at row 174.

## 3. The detector (`detector.py`, stages 1–10)

One idea: *what is seen fixes the distance; the distance fixes the full size; the box is the full barrel, placed where the seen part allows.* A rule needs a reading that gives the distance, a second reading that agrees, and something that pins the place. Without those there is no box: a miss is allowed, a box in the wrong place is not. 18 numbers in `DetConfig`, no on/off switches. The stripe needs body color right above and below it (stage 2); a stripe that comes out too thin is read again from the seams, where mixed pixels belong to neither color. A barrel partly hidden at the side gets a box only for a reason (the frame edge, a nearer found barrel, body and stripe ending apart, then its outline). `detect(mask, log=[])` lists every candidate dropped and why; it never changes the answer.

**Works:** single barrels at any distance; touching rows; barrels hidden up to about half from the side, from above, from below, by a post or by another barrel; a barrel behind another, from its top; close-ups; frame-cut barrels; empty frames. **Doesn't yet:** a barrel three quarters hidden by a thing that is not a barrel; a same-colored barrel straight in front.

## 3b. Stage 11, the stripe by contrast (`contrast.py`)

**Why.** Under a warm or dim lamp one of a barrel's colors leaves its fixed range and stages 1–10, which need both, see nothing. **The question instead:** is this band bluer (or redder) than what is right above it and right below it, at the size its row predicts? Per pixel, `log((R + 8) / (B + 8))`; a change of light shifts every pixel about the same, and the difference between two bands removes it. A candidate needs half of a 0.8-barrel-wide window to agree and a mean difference of at least 1.15. Two checks: the part that should be orange reads reddish at all, and what is just above the predicted top and just below the bottom is not the body color (a band that goes on is not a barrel's end). Then that barrel is painted in its own colors, only inside its predicted box and only where the fixed colors painted nothing; stages 1–10 run again and a box on no existing box is added. A barrel found by stages 1–10 is never lost or moved. 23 numbers in `ContrastConfig`; every check in `DETECTOR-MAP.md`, "Stage 11".

**Numbers** (2026-11-27, on the 172 placements judged then): 135.4 → 156.6 found, 63 gained, none lost, no box on an empty frame. **Cannot:** a barrel with no visible stripe, very dark scenes, a real orange thing with a blue band at barrel size.

## 4. Scoring

- **Strict rule** (`eval_det.py`, v2): same color, IoU ≥ 0.5, bottom edge within a tenth of the height.
- **Counting** (`counting.py`, `report.py --places`): each physical barrel once (one placement, however many lamp settings); a box *on* a barrel (half of the smaller box inside the other) is never a false box.
- **What is judged** (since 2026-12-01): every condition, the black table, the wood lamp ladder and the dark ottoman included. 28 conditions, 261 train frames, 219 placements at 10 places. Today: 168.1 found (362 of 537 per frame), 3.0 boxes not on their barrel.
- **Never-regress** (`gate.py`, `report.py --gate`): every place is a protected set, ten in all (home, campus, glass, pale wood, ABP white, bathroom, ottoman, ABP gray, black table, wood desk), against `results/baseline/` (re-saved 2026-12-01), each with a measured margin; a new box on a clean empty frame always fails.
- **The pass rule** (`judge.py`, `tools/judge.py`): any candidate against today on all 261 train frames, PASS / FAIL / NO CLEAR DIFFERENCE, leave one place out for fitted candidates. Margins in `results/baseline/margins.json`: found better above +5.70 placements, worse below −4.75; boxes off a barrel worse above +6.17. `EVAL.md` has the full rule. Test frames are refused unless asked for by name.
- **Where the margins come from** (`experiments/2026-12-01_noise_contrast/`): changes that mean nothing: a color number one step, a contrast number one step, and the photo re-shot with camera-like noise. Re-shooting moves found the most (up to +5.7). The older margins (+1.00 / −2.79, color moves only) are history.
- **The one table** (`tools/report.py`): with no arguments, today against `previous` (today without the contrast stage); `--base-model v1` still gives the v1 front end.

## 5. On the robot

- `cd barrels/live && simple_cli BarrelViewer` (once a second) or `BarrelTracker` (a barrel shown after 3 of the last 4 frames), in their own windows; `tm seg`, `tm boxes`, `tm save`, `tm rec`.
- In Dave's normal camera viewer under plain `simple_cli`: press **`b`** to turn our boxes on or off (`src/barrels/camview.py`; checked on the robot 2026-12-02). The vendor's boxes are hidden while ours are on, and ours are steadied by the 3-of-4 rule of `BarrelTracker`.
- About 81 ms per frame on the laptop since the speed-up (was 105; same boxes), about 12 frames a second with the detector on every frame (`EXPERIMENTS.md` 2026-11-30); `camview.measure_rate(robot)` measures it live. Commands: `RUNBOOK.md`.

## What code to read, in order

| file | read | what you'll see |
|---|---|---|
| `src/barrels/pipeline.py` | `detect_frame`, then `segment` (the `"hs"` branch), `Frame.hs` | the whole chain in one function; the color step |
| `src/barrels/geometry.py` | `barrel_rows`, `horizon_row`, the presets | the two formulas and the barrel table |
| `src/barrels/detector.py` | with `DETECTOR-MAP.md` beside it: the top docstring, `DetConfig`, `detect`, then the stages in order; `draw` | the detector in the order it runs |
| `src/barrels/contrast.py` | with `DETECTOR-MAP.md` "Stage 11": `ContrastConfig`, `add_boxes` → `contrast_mask` → `respond` → `find` → `measure` → `paint` | stage 11 |
| `src/barrels/counting.py`, `judge.py`, `gate.py` | the docstrings | how anything is judged |
| `src/barrels/worldmap_bridge.py`, `camview.py`, `live/*.fsm` | `BarrelDetectorHook`, `BarrelOverlay` | the live feed |

Side tools you can treat as black boxes: `tools/box_tool.py`, `tools/hs_slider.py`, `tools/import_snaps.py`, `tools/import_dave_zip.py`, `tools/make_splits.py`, `tools/hs_hist.py`, `tools/segment_image.py`, `src/barrels/capture.py`.
