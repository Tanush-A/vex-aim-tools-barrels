# HOW-IT-WORKS.md — the main code, in plain English

Updated: 2026-12-01 (section 4: every condition judged, every place protected, new margins)

**Now (2026-11-30).** One function runs the default path, `pipeline.detect_frame(frame)`: the color step (section 1, the hs model `eb863d84`), the detector (section 3: ten stages, 18 numbers, no switches, with the seam reading of a thin stripe), and stage 11, the stripe by contrast (section 3b, adopted 2026-11-27). Every caller goes through it: the photo tool, the live programs, the `b` key in Dave's camera viewer, `report.py`, the never-regress check and the pass rule. Results are counted per placement (section 4) and judged by `tools/judge.py`. Nothing below describes code that is not merged.

Written for Tanush, so he can explain the main program to Dave without help. One section per **main** module: color step, camera geometry, the detector, the stripe by contrast, the eval, the live feed. Side tools (labelers, importers) are black boxes. The one-page version is `HOW-IT-WORKS-SHORT.md`; file diagrams are `ARCHITECTURE.md`; the detector check by check is `DETECTOR-MAP.md`. Rule since 2026-11-02 (`DECISIONS.md`): a commit that changes main code updates its section here and gets a walkthrough in chat first.

Every number here is a real number from the code or from a real frame. The worked example throughout is `4A8B_window_light_touch_02` (three touching barrels, orange–blue–orange, about 18 cm away).

## 0. The whole thing in one paragraph

A photo comes in (640 × 480). **Section 1** looks at every pixel and says "barrel orange", "barrel blue" or "other", producing a *class mask*: an image the same size holding 0, 1 or 2 per pixel. **Section 3** groups the barrel pixels, finds each barrel's stripe, and draws one full-size box per barrel, using the camera geometry of **section 2** whenever an edge cannot be seen. **Section 3b** then looks at the photo itself for barrels the fixed colors missed: a stripe bluer or redder than the body above and below it. It paints that barrel in its own colors and adds its box. Out comes a list of barrels, each with a color and a box, and the photo with the boxes drawn on it. **Section 4** scores that against hand-drawn boxes. The one command:

```
python barrels/tools/detect_image.py barrels/data/raw/4A8B_window_light_touch_02.png
```

Nothing in this chain learns from the photo it is looking at. The only fitted numbers are the two color ranges of section 1, fit once on labeled home frames; everything else is geometry (barrel size, camera height, tilt) or a fixed number in `DetConfig` / `ContrastConfig`.

## 1. Color step — `src/barrels/pipeline.py` (hs model, config `eb863d84`, adopted 2026-11-09)

**What it does.** Labels every pixel barrel-orange (1), barrel-blue (2) or other (0). The detector works on these labels, not on the photo. (A fourth value, 255 = "ignore", exists only in hand-painted label masks.) The same file holds `detect_frame`, the whole default path (section 3b, end).

**The idea.** Describe a barrel color by two numbers that do not change with brightness, read once off labeled frames:

- **Hue** (position on the color circle, OpenCV units 0–179). Orange barrels sit at about 5–12, blue at 104–118, at home and on campus alike. Hue comes from the ratios of R, G and B, so a lit face and a shaded face of one barrel have the same hue. Orange sits next to the wrap at 0/180, so its hue is shifted by +30 before percentiles are taken (`pipeline.HUE_SHIFT`).
- **HSV saturation**, S = (max − min) / max, 0–255: how far from gray a color is *relative to its brightness*. A navy shaded face (RGB 12, 45, 85) has S = 219; a bluish-gray wall (about 160, 150, 140) stays under 110. This is what separates a dark barrel from a gray wall.

A pixel is a class when it is below row 50, brighter than 40 (brightest channel), inside that class's hue sector and above its S floor. In both → the redder one is orange. **No per-image floor, no wall model**: nothing is estimated from the image being segmented.

**The numbers** (fit on the 16 home train frames; `hs_s_pct=(5, 15), hs_h_pct=(5, 95), hs_h_margin=2`; saved in `results/2026-11-09_hs_candidate/config.json`): **orange hue 3–13, S ≥ 140; blue hue 103–119, S ≥ 113.** Per class: the S floor is that percentile of the labeled pixels' S; the sector is the hue percentiles of the labeled pixels above the floor, widened by 2 each side. Orange wants a low floor (the small dull stripe of a far blue barrel); blue a higher one (the bluish home wall enters the blue sector below S ≈ 110).

*Worked cases.* The campus `room_01` blue body (RGB ≈ 12, 45, 85; hue 108, S 219) passes. The home wall in the blue sector (S ≤ 110) does not. Skin on the campus hand (hue 13, S ≈ 149) passes in places and is kept out of the boxes by the detector's stripe requirement. An orange glue-stick cap (hue 9, S 222) passes and is refused by the detector: nothing sandwiches a band in it.

**Where it lives.** `worldmap_bridge.DEFAULT_MODEL` → the model file (`BARRELS_MODEL` in the environment overrides it; `worldmap_bridge.V1_MODEL` is the old one). `Config(color_model="hs", hs_s_pct, hs_h_pct, hs_h_margin)`; `Frame.hs(shift)` (hue/saturation planes, cached); `fit_hs` (called by `fit`); the `"hs"` branch of `segment`. Fields at their defaults are left out of the config hash, so `afd85483` (v1) is unchanged. How it was chosen (18 configurations, rule written first): `EXPERIMENTS.md` 2026-11-08, `DECISIONS.md` 2026-11-09.

**What can go wrong.** Hue is noise where S is low, so dark gray pixels are removed by the floor, not by hue. The orange sector touches skin and wood. A bright blue object (a jacket, a chair) is labeled blue; only the detector's stripe and size checks keep it from becoming a barrel. Under a warm lamp blue paint loses saturation and drops below 113: section 3b exists for that.

### Two rules in the code that are OFF

Both are kept in `segment` behind an empty-by-default `Config` field (left out of the config hash) and are not adopted. Pixels are never changed by either; only the color ranges move, per frame.

- **The adaptive rule** (`Config.hs_adapt`, `src/barrels/adaptive.py`, 2026-11-23). `threshold(frame) = fixed + b · (feature(frame) − home's feature)`, clipped, the feature read off this frame's own hue × saturation histogram. Worked example: with b = 1, home's blue p90 = 100, a frame reading 151 gets a blue floor of 113 + 51 = 164. Failed its pre-registration (`EXPERIMENTS.md` 2026-11-23/24).
- **The blue range follows the light** (`Config.hs_light`, `src/barrels/lightcolor.py`, 2026-11-25). The light's warmth = median (R − B) / (R + G + B + 1) over the brightest pixels; the warmer, the lower the blue S floor and hue low end. Worked example: bathroom mid lamp `core_01`, brightest pixels (222, 186, 96), warmth 0.25 → floor 113 → 40, hue low 103 → 92. Failed (`EXPERIMENTS.md` 2026-11-25).

### v1 — the `rgb_box` model (config `afd85483`; front end until 2026-11-09)

Kept because `report.py`'s default baseline arm uses it (`--model results/2026-10-20_v1_test_adaptive/config.json` selects it elsewhere). A pixel had to pass a chain: the horizon gate (row 50), a saturation floor (max − min) set per image from the top rows, a wall model fit per image on the same rows, a brightness gate (40), then two RGB boxes (orange R 74–211, G 14–121, B 4–104; blue R 0–127, G 11–110, B 36–185). The per-image parts assumed the top rows are a plain wall; in a dark, cluttered room they rejected the barrels themselves (campus 0.41). Code: `Config` defaults, `effective_s_min`, `priors.py`, `boxfit.py`. History: `EXPERIMENTS.md` 2026-10-20 and 2026-11-07.

## 2. Camera geometry — `src/barrels/geometry.py`

**What it does.** Converts between image rows and real distances for this robot's camera, and says how big a barrel looks anywhere in the image.

**The idea.** The camera is a pinhole at a known height (h = 43.47 mm), tilted down by θ, with focal length f (pixels per radian, ≈ 400). A point on the table at distance d is seen atan(h / d) below horizontal; subtract the tilt:

    row = 240 + f · tan( atan(h / d) − θ )

and backwards:

    d = h / tan( atan((row − 240) / f) + θ )

A point at height z (a barrel's top) uses h − z instead of h. Rows near the horizon are far away (one row = many mm); rows near the bottom are close (one row = a fraction of a mm). The **horizon row**, where infinity lands, is 240 − f · tan θ = **row 76** for our camera. Nothing on the table appears above it.

**The barrel.** 24 mm tall, 25.5 mm across at the bulge, 18 mm at the ends, stripe 6 mm tall at mid-height. The box's top is the *far* edge of the lid (9 mm beyond the axis), its bottom the *near* edge of the base (9 mm in front). `barrel_rows(d_axis)` returns top row, stripe rows, bottom row and width:

| barrel axis distance | top row | stripe rows | bottom row | width px | height px |
|---|---|---|---|---|---|
| 50 mm | 212 | 348–390 | 422 | 204 | 210 |
| 100 mm | 154 | 211–235 | 263 | 102 | 109 |
| 150 mm | 131 | 166–183 | 204 | 68 | 73 |
| 200 mm | 118 | 143–156 | 174 | 51 | 55 |
| 300 mm | 105 | 121–130 | 142 | 34 | 37 |
| 400 mm | 98 | 110–116 | 126 | 26 | 28 |

Seeing *any one* of top row, stripe, width or bottom gives the distance, and the distance gives every other number in that row. That is the whole trick the detector uses. Inverses: `bottom_row_from_top_row`, `bottom_row_from_stripe_row`, `bottom_row_from_width`, `expected_barrel_width_px(bottom_row=…)`, `expected_barrel_height_px(bottom_row=…)`.

**Worked example.** In `touch_02` the left orange barrel's top row is 122. Backwards with z = 24 mm: the lid's far edge is 191 mm away, so the axis is 182 mm, so the base's near edge is 173 mm, which lands on row 182.6. The mask's bottom is at row 175: 7.6 px higher, inside the tolerance, so the seen bottom is believed.

**The preset.** `AIM_4A8B6118_BOXFIT` (f 400, tilt 22.25°, horizon row 76) is the default. It was re-fit on 2026-11-03 from 24 fully visible labeled barrels because the October measurement (`AIM_4A8B6118`, f 404, tilt 23.3°, horizon 66) put every predicted bottom about 20 px too low; with BOXFIT predicted bottoms land within about 5 px. The boxes pin down the horizon row, not f and tilt separately (f 356 / tilt 24.75° fits as well). Also: `NOMINAL` (Dave's 23° / 400), `AIM_4A8B6118_RANGE`. `EXPERIMENTS.md` 2026-11-03.

**Where it lives.** `CameraModel(f, tilt_deg, height_mm)` with `horizon_row()`, `row_to_ground_distance(row)`, `point_row(d, z)`, `barrel_rows(d_axis)`, the inverses, and `image_to_ground(u, v)` (the robot's own ground projection; for the world map, not used now). `python -m barrels.geometry --tilt 22.25 --f 400` prints the table.

**What can go wrong.** Tilt and f are known to a few percent; close to the robot small tilt errors move rows a lot (at 5 cm, 1° ≈ 7 px). A known-distance calibration session would measure them properly. The bottom edge leaves the frame when the base is within ≈ 28 mm of the bumper; there the top edge moves ≈ 13 px per mm.

## 3. The detector — `src/barrels/detector.py` (ten stages, 18 numbers, no switches)

**What it does.** Takes the class mask and returns a list of barrels. Each is a `Barrel` (`detect_types.py`): `color` (orange or blue: the *body* color), `bbox` = `(x0, y0, x1, y1)` half-open, `confidence` (0–1), `flags` (`bottom_inferred` / `top_inferred` when that edge was computed, not seen; `occluded` when partly hidden and the full box drawn anyway; `truncated` when the box reaches a frame edge), `area` and `source` (`"det2"` found from its stripe, `"det1"` a close-up with no stripe in view, `"det3"` a top behind another barrel; section 3b adds `"contrast"`). `detect(mask, cfg, cam)` is the entry point, mask in, barrels out, left to right. `draw(image, barrels)` paints a 1-px rectangle per barrel, yellow for orange, green for blue.

Nothing is remembered between images and nothing is fit per image. `DetConfig` holds 18 numbers and no switch: every rule always runs. The detector was collapsed from 30 switches to this on 2026-11-26 with identical boxes; the old section is `archive/HOW-IT-WORKS-detector-before-collapse-2026-11-26.md`, when each rule was added is `archive/DETECTOR-HISTORY.md`. **Every check, its number and the frame it exists for: `DETECTOR-MAP.md`.**

**The one idea.** *What is seen fixes the distance; the distance fixes the full size; the box is the full barrel, placed where the seen part allows; a rule acts only when what is seen could not be anything else.* Every rule has three parts: a **reading** that gives the distance (the stripe's row, a seam, a top row), a **second reading that agrees** (a seen edge where the first predicts it), and a **place** (where the seen part pins a box W wide and H tall). No second reading, or nothing that pins the place: no box. A miss is allowed; a box in the wrong place is not.

### The ruler (`BarrelAt`, `edge_tol`)

`BarrelAt` is section 2 as one record: the distance, the rows (top, stripe top, stripe bottom, bottom), the width W, the height H, the stripe's height. Three readings give the distance: the stripe's row (`from_stripe_row`), the top row (`from_top_row`), the seam of a half stripe (`from_seam_row`).

"A seen edge agrees with the predicted one" always means: within 15 % of the height, at least 4 px (`edge_tol`). *A barrel 20 cm away is 55 px tall: 8.3 px. At 40 cm, 28 px tall: 4.2 px.*

### The ten stages (`detect`)

```
pieces            = find_pieces(mask)                    # 1  blobs of barrel color, barrel-shaped. No box yet
stripes, leftover = find_stripes(mask)                   # 2  one color with the other right above and below
found, unplaced, lost = boxes_from_stripes(stripes)      # 3  one box per stripe
found += closeup_pieces(pieces, found)                   # 4  a piece with no stripe: only as a close-up
found  = drop_seen_through(found)                        # 5  verify: not read from a nearer barrel's picture
found += caps_behind(found, lost)                        # 6  a top showing above a found nearer barrel
found += post_pairs(leftover + unplaced, found)          # 7  two thin slices, one barrel apart
found  = half_stripes(found)                             # 8  a stripe with body on one side only
found  = drop_seen_through(found)                        # 9  verify again
found  = drop_single_reading(found)                      # 10 a guessed side needs a seen edge
```

The first boxes are drawn in stage 3. Later stages only add boxes, except that the verify stages delete and a half stripe may replace a stage-3 box. On the 261 real train frames, 201 of the 239 boxes came from stage 3, 28 from stage 4, 6 are caps, 4 half stripes (counted at the collapse, 2026-11-26).

### Stage 1 — pieces (`find_pieces`: `find_blobs`, `split_blob`, `resolve_bottom`)

Take every pixel that is orange *or* blue (so a barrel's body and stripe land in one blob). Close gaps up to 3 px. Find 8-connected blobs; drop those under 20 px.

*`touch_02`:* 3409 orange and 2337 blue pixels form **two** blobs: x 149–237, y 122–178 (88 px wide; the orange *and* the blue barrel merged, because the orange barrel's blue stripe touches the blue body), and x 240–288 (the right orange barrel alone).

**How many barrels is a blob?** Its width ÷ one barrel's width at its bottom row, rounded. Two or more: cut at the *narrowest column* near each equal cut (barrels bulge, so two touching barrels have a waist). Since 2026-11-30 each piece is cut out inside the blob's own box, not the whole frame: the same pieces, faster on large blobs. *`touch_02`, first blob:* bottom row 178 → one barrel is 53.4 px wide. 88 ÷ 53.4 = 1.65 → **2**, cut at x = 193: piece A, 1301 orange / 335 blue → **orange**; piece B, 462 orange / 1549 blue → **blue**.

**The bottom edge.** The top row gives the distance, the distance the base row. A seen bottom that agrees is kept; else the predicted bottom is drawn (`bottom_inferred`). *`touch_02`, piece A:* predicted 182.6, seen 175, tolerance 9.1 → **seen kept**. *`far_02`, the middle orange barrel:* predicted 144.4, seen 136 (shaded lower face not painted), tolerance 5.8 → **replaced by 144**.

Then four checks: on the table (at least 16 px wide at its bottom row; the hand at the horizon in `far_02` fails), its top below the horizon, barrel-wide (0.4 to 1.6 ×), not far too short (at least 0.5 × the height for its bottom row).

**The horizon check.** The camera (43 mm up) looks down on every lid of a 24 mm barrel, so a barrel's top is always below row 76. *Campus `core_01`:* a blue jacket above the table edge, 24 × 45 px, bottom just under the horizon, top above it: refused. (Before 2026-11-26 an upper height limit did this job by accident; it is gone, `DETECTOR-MAP.md` section 5, B13.)

No box is drawn in stage 1. A barrel with a stripe gets its box in stage 3; a piece is used only in stage 4.

### Stage 2 — stripes (`find_stripes`, `sandwiches`)

A stripe is a patch of the *other* color with body color right above **and** right below it, pixel by pixel in its own column, within 3 stripe heights. Only the stripe's own pixels are measured, so shadow around it changes nothing.

*`touch_02`:* three stripes: blue between orange at x 152–191, orange between blue at 189–235, blue between orange at 241–288. Three barrels, and no width rule was needed to separate them.

Per stripe: big enough (20 px), on the table, as tall as a stripe (0.45 to 1.6 × the expected height), not a speck sideways, not wider than one barrel (else cut). Three repairs:

- **A stripe in pieces is one stripe** (`_join_pieces`). A highlight cuts a stripe in two. Pieces at the same rows that together fit in one barrel's width are joined, when each is stripe-shaped or body color bridges the gap.
- **A stripe too thin or too small is read again at the seams, when the barrel is seen whole** (`read_at_seams`, `rest_of_barrel_agrees`; adopted 2026-11-27, experiment `2026-11-26_slack`). Mixed pixels at the two seams belong to neither color, so the stripe loses rows at its edges and the body loses the same rows next to it. With h the stripe's own height and g the gap between body above and body below, each color lost e = (g − h) ÷ 4 px per seam (at most 3); given back, the stripe is h + 2e tall, the mean of h and g. Asked only when the barrel is seen whole: a stripe of 20 px or more may show it by its width (eaten pixels given back, at least 0.8 W) or by the rest of the barrel; a smaller one only by the rest of the barrel. "The rest of the barrel agrees" = the body above and below ends where the stripe's row puts top and bottom (edge tolerance); neither end lies against the other barrel color; and on at least one side body and stripe end together. Then the seam height must be a stripe's height (0.45 to 1.6), and a small stripe's pixels, scaled by seam height ÷ own height, must reach 20.
  *Worked example, a barrel 50 cm away, two pixels eaten off every color* (`test_a_thin_stripe_is_read_at_the_seams_when_the_rest_of_the_barrel_agrees`). W = 20.5 px, stripe expected 5.5 px. What is left is 2 rows tall (floor 0.45 × 5.5 = 2.5) and 16 px wide (just under 0.8 W = 16.4): refused on its own. Gap 10 rows: e = (10 − 2) ÷ 4 = 2, seam height (2 + 10) ÷ 2 = 6, a stripe's height; width 16 + 2 × 2 = 20. One box, (310, 90, 330, 108), on the barrel (310, 88, 330, 110).
  *Real frame, `4A8B_lampmid6_ottoman_core_01`* (fixed colors): a blue barrel at (77, 133, 155, 208). Orange stripe 39 px wide of W 72, 5 rows tall where 18 are expected (floor 8.1). Gap 23: e = 4.5, capped at 3; seam height (5 + 23) ÷ 2 = 14. Width with 6 px given back is 45, under 0.8 W = 58, but the rest of the barrel agrees. Box (78, 136, 150, 203), a strict hit.
  *Real frame, `4A8B_lampcool6_bathtile_clutter_01`:* orange barrel at (410, 108, 442, 141). Blue stripe 3 rows tall where 9 are expected (floor 4.0), 26 px wide of W 34 (0.8 W = 27.3). Gap 8: e = 1.25, seam height 5.5; width 28.5 with pixels given back. Box (411, 110, 441, 141), a strict hit.
  *Why a small stripe needs the rest of the barrel:* by width alone, four boxes appeared on nothing on the train frames with hand-set colors. *Why one side must be the barrel's own:* a blue sliver between two fingers has skin running past both ends.
- **A stripe wider than a barrel is two barrels.** Over 1.4 W, or over 1.2 × the width of a barrel as tall as the body seen above and below it.

A piece narrower than a stripe is tall is **thin**: maybe a barrel three quarters hidden, but only as a slice seen top to bottom. Thin pieces and specks are kept as **left-over pieces** for stage 7.

### Stage 3 — one box per stripe (`boxes_from_stripes`, `box_from_stripe`)

The stripe's middle row gives the distance, the distance the full box.

**Top and bottom** (`read_edges`). The body is walked up and down from the stripe. A seen end that agrees with the prediction is the edge; else the predicted edge is drawn and flagged. A candidate with neither edge where predicted, whose top ends against the other barrel color, is not a barrel.

**Left and right** (`place_sides`).

- *Stripe at least 0.8 W wide:* the box is as wide as the body joined to the stripe, at most 1.2 W. (The stripe's outer pixels curve away and go dark, so the stripe alone runs about 15 % narrow; campus `core_02`.)
- *Narrower: partly seen* (`partly_seen`). In order: (1) the body joined to the stripe shows the whole width → that is the box. (2) Exactly one side has a **reason** to be hidden (the frame edge, a found barrel standing nearer, or body and stripe ending apart there) → W wide from the seen end of the other side. (3) Exactly one end of what is seen has a barrel's rounded corners (`own_end_by_outline`) → W wide from that end. (4) The stripe is at least 0.4 W wide → centred on what is seen. Else no box.
- *Thin* (`thin_slice`): the body shows the whole width; or the slice touches the frame on one side; or the outline knows its own end. Else no box.

*Campus `occl_02`:* a blue barrel behind the robot, stripe 16 px wide where W = 53.6 (0.3 W). The robot's edge slants, so the blue body below the stripe shows almost the whole width; box placed by what is seen, overlap with the hand box 0.82.

**The box must hold body color** (`holds_body`). *Campus `core_01`:* a blue body between its own orange stripe below and an orange neighbour above is "a blue stripe between orange", but its columns hold more blue than orange outside the stripe rows: not an orange barrel.

**Duplicates.** Two boxes of one color overlapping by more than half are one barrel; the surer stays.

### Stage 4 — close-ups (`closeup_pieces`)

A stage-1 piece no box covers is kept only when a stripe could not be seen: its box reaches the frame bottom, or its top row puts the stripe's bottom edge below the frame.

- *`4A8B_overheaddim_palewood_close_01`:* top row 241 → stripe rows 434–483, base 508. The frame cuts the stripe. Box (292, 241, 568, 477) against the label (291, 243, 566, 480).
- **A close-up that the frame's side also cuts** must be seen from its top row down to where that row puts the stripe. *The printed fruit on the empty frame `occlx_15`:* top row 286, must reach row 451, its pixels end at 368 → no box.

### Stages 5, 9 and 10 — verify (`drop_seen_through`, `drop_single_reading`)

- **A barrel cannot be seen through a nearer barrel.** Boxes are taken nearest first. Each box knows its evidence (its stripe, cap piece or band). Evidence pixels inside a nearer kept barrel's outline, in that barrel's colors there, belong to the nearer barrel. Fewer than 20 own pixels left (a seam-read stripe: fewer than its own count): dropped. *ABP white `occlx_17`:* the far blue barrel (144, 117, 185, 160) has orange clutter above it; its upper body between the clutter and its own stripe read as the blue stripe of an orange barrel (161, 105, 196, 143). That "stripe" lies wholly inside the blue barrel: dropped. Runs before the caps (stage 5) and at the end (stage 9).
- **A guessed side needs a second reading.** A partly seen stripe's box with top **and** bottom both predicted, whose seen span is under 0.8 W, rests on the stripe's row alone: dropped. *Glass `lampmid3_glass_neg_02`:* a tin with an orange lid and a blue label; a piece of the label (560, 144, 580, 155) made a box from one side → dropped.

### Stage 6 — caps (`caps_behind`)

A barrel behind one of the other color shows only its top. A piece of one color, barrel-wide and as tall as an upper body for its **top row**, with a found nearer barrel hiding the rest, is a barrel.

*`occl_01`:* blue cap at x 386–430, rows 115–135. Top row 115 → W 46.7, H 50.7, upper body 22.6. It is 44 wide (0.94 W) and 20 tall: a cap. A barrel 44 wide is 47.8 tall → bottom 163; blue in those columns ends at 160 → bottom 160. Box (386, 115, 430, 160); hand-drawn (386, 115, 430, 161). A narrower cap needs exactly one hidden side (*`cluster_01`:* 37 wide where W is 49.3; the found blue barrel is on its right → widened right).

### Stage 7 — pairs (`post_pairs`); stage 8 — half stripes (`half_stripes`)

- **Pairs.** Two thin slices at the same rows, each seen top to bottom, outer edges one barrel apart: one barrel behind a post. Simulated scenes only; no real train frame forms a pair.
- **Half stripes.** A stripe with body on one side only, seen in its whole width, is a barrel hidden from above or below when the body's far edge is where the seam predicts. The seam is 9 mm or 15 mm above the table, so it gives the distance.

### The reason log, the numbers, how to run

`detect(mask, log=[])` appends one note per candidate: stage, reason refused (or "kept"), box and the numbers compared. Diagnostics only: the boxes are the same with or without it (tested). Reason names are the quoted words in `DETECTOR-MAP.md`.

`DetConfig`: 18 numbers, table in `DETECTOR-MAP.md` section 4. `report.py --cand-det name=value` (and `judge.py --cand-det`) runs with one number changed; naming a removed switch stops with a message naming the git tag `pre-collapse-2026-11-26`, where experiments dated before the collapse run.

`tools/detect_image.py <photo>` writes `results/detect_image/<stem>_boxes.png` and prints one line per barrel: color, box, how its edges were decided ("bottom seen" / "bottom inferred", "top inferred", "partly hidden, full box drawn", "cut by frame") and where it came from. `--json` writes `<stem>_det.json` for `tools/eval_boxes.py --pred DIR --rule v2`.

### What it cannot do

A barrel whose stripe is completely hidden, with no top showing above a found barrel. Three quarters hidden from above, below, both sides or by a slanted edge: in the class mask a thing in front that is not a barrel looks exactly like empty table. A same-colored barrel straight in front hiding half or more. What is still not clean in the code: `DETECTOR-MAP.md` section 6.

## 3b. The stripe by contrast — `src/barrels/contrast.py` (stage 11; adopted 2026-11-27)

**What it does.** Finds barrels the fixed colors missed and adds their boxes to the detector's. It runs after section 3, on the photo, inside `pipeline.detect_frame`. It never moves or drops a section-3 box. Every check and number: `DETECTOR-MAP.md`, "Stage 11".

**Why.** The fixed colors ask "is this the home orange, the home blue?". Under the bathroom's mid lamp an orange barrel's blue stripe is still bluer than the body, but no longer the home blue; the detector needs both colors, so it sees nothing. Before contrast: 1 of 15 placements on that floor, 3.3 of 15 on the ottoman, 11 of 16 on the gray table.

**The idea.** Ask a question the light mostly cancels out of: *is this band bluer (or redder) than what is right above it AND right below it, by a margin, at the size its row predicts?*

1. **The channel.** Per pixel, red against blue without brightness: `log((R + 8) / (B + 8))`. Gray is 0, orange about +1.8, home blue about −1. A warm lamp adds a constant everywhere; the difference between two bands removes it. Pixels darker than 25, or with a channel ≥ 250 (glare), are left out.
2. **What the row predicts** (`row_bands`). For every row taken as a stripe's middle, section 2 gives the barrel that would stand there. Three bands: the middle 0.6 of the stripe rows; the body above and below, each starting a quarter stripe height out and 0.9 stripe heights tall, never past the barrel's top and bottom. Rows above 50, stripes under 4 px and barrels under 16 px wide are not searched. Pure geometry, computed once per camera.
3. **The sandwich** (`band_means`, `sandwich`). Per column, the mean channel over each band. Score = the smaller of (above − stripe) and (below − stripe) when both have the same sign, else 0. Positive: a band bluer than both neighbours (an orange barrel's blue stripe); negative: redder (a blue barrel's orange stripe).
4. **Candidates** (`find`). In a window 0.8 of the predicted width, at least half the columns score past 0.5, and the mean score (the *strength*) is at least 1.15. Strongest first, at most 20 a frame. Each is moved to the middle of its stripe; touching same-colored barrels sharing one long stripe are cut into barrel-wide slots. A weaker candidate inside a stronger one's predicted box is dropped.
5. **Already found?** A candidate whose stripe point lies in a section-3 box is left alone.
6. **Its own colors, and two checks** (`measure`). Body color from the body bands, stripe color from the stripe band, as (log R/G, log B/G, half the log brightness); `d` = how far apart they are. *Absolute check:* the part that should be orange reads at least 0.8 in the channel (a blue tin's "orange body" does not). *Extent check:* just above the predicted top and below the predicted bottom differ from the body by at least 0.15 d (a band of color running past where the barrel should end is not a barrel).
7. **The paint** (`paint`). Inside the predicted box grown 8 %, only where the fixed colors painted nothing, a pixel becomes body when this barrel's body color is nearest (of body, stripe, and the clearly different things around the box) and nearer than 0.6 d; stripe likewise, near the stripe rows only.
8. **The boxes** (`add_boxes`). If anything was painted, `detector.detect` runs again on the painted mask with the same `DetConfig`. Each of its boxes on no first-run box (half the smaller box inside the other) is added, source `"contrast"`. The rest are dropped.

**Worked example — `4A8B_lampmid6_bathtile_core_01`** (train; bathroom floor, mid lamp; two orange and two blue barrels). The fixed colors give the detector nothing. Contrast finds four:

| candidate | stripe point (row, column) | strength | orange part | above / below the box, × d | painted px | box added | hand box |
|---|---|---:|---:|---|---:|---|---|
| orange | 142, 246 | 2.07 | 1.81 | 0.39 / 0.44 | 377 | (218, 112, 271, 168) | (223, 115, 270, 165) |
| blue | 188, 416 | 1.81 | 1.66 | 0.74 / 0.67 | 4206 | (379, 140, 450, 225) | (374, 140, 457, 226) |
| blue | 129, 493 | 1.75 | 1.74 | 0.61 / 0.62 | 769 | (477, 111, 512, 146) | (475, 110, 513, 147) |
| orange | 123, 343 | 1.69 | 1.75 | 0.42 / 0.45 | 162 | (324, 104, 360, 139) | (328, 106, 358, 138) |

All four pass both checks, are painted, boxed on the painted mask, and found under the strict rule.

**Where it runs: `pipeline.detect_frame(frame, model, cam, det_cfg)`.** `segment` (section 1) → `detector.detect` (section 3) → `contrast.add_boxes`. The photo tool, the live hook, the viewer's `b` key, `report.py` (and so `--gate`) and `judge.py` all call it, so they cannot drift apart. `contrast=False` stops after section 3 (the default until 2026-11-27), kept for comparisons: `judge.py --base-previous`, `report.py --cand-no-contrast / --base-no-contrast`. `mask=` passes a class mask already computed (the live hook keeps it for the seg view); `log=` collects the reason log plus one line per contrast candidate.

**The numbers.** 23, fixed, in `ContrastConfig` (`DETECTOR-MAP.md` section 4.4), chosen by the experiment's fold rule. Leave one place out: 133.8 → 155.3 of 172 placements, 64 gained, none lost. As adopted, in-sample: 135.4 → 156.6 placements (214 → 277 per frame), 63 gained, 0 lost, no box on an empty frame (`EXPERIMENTS.md` 2026-11-27). Time (2026-11-30, laptop): `detect_frame` 105 ms mean, 86 median on the 154 train frames judged then; contrast is about half of it. **Speed (2026-11-30):** the counting-window mean (`_hmean`) sums only rows that have any score and reads each window width's columns once for all its rows; the same numbers bit for bit; with the blob cut of section 3 the whole frame went 105 → 81 ms mean.

**Why add and not merge.** Taking the detector's whole answer on the painted mask failed its judge: second boxes on barrels already found, boxes on a jar. Adding keeps every section-3 box as it is.

**What it cannot do.** A barrel with no visible stripe (close-ups cut by the frame, tipped barrels). Very dark scenes (on the black ottoman the pixels are under 25). A thing that really is orange with a blue band at barrel size: the jar with an orange lid and blue label on the glass table under the warm lamp gets two boxes. A barrel inside a wrong section-3 box is left alone.

## 4. The eval — `eval_det.py`, `report.py`, `counting.py`, `gate.py`, `judge.py`

Five layers, each on top of the last: **a hit** (`eval_det`), **the one table** (`report`), **counting per placement** (`counting`), **the never-regress check** (`gate`), **the pass rule** (`judge`). All refuse test frames before an image or vendor file is opened.

### A hit — `src/barrels/eval_det.py`

**The idea.** A prediction and a true box *match* when they have the same color and IoU ≥ 0.5 (the overlap is at least half the area the two cover together). **The v2 rule** (`EVAL.md`, `rule="v2"`, the one used everywhere) also wants the predicted bottom edge within max(3 px, a tenth of the true box height), and **every** true barrel counts: occluded, truncated, held. Matching takes the highest-overlap eligible pair first (`match_best_first`), each barrel used once. Left over: a *false* box or a *miss*. Per color: precision = matches ÷ boxes, recall = matches ÷ true barrels, F1 = 2PR ÷ (P + R); the headline score is the mean of orange and blue F1. A false box on an empty frame marked `clean` disqualifies the configuration. (The v1 rule, `match_greedy`, ignored occluded / truncated barrels and checked no bottom edge.)

**Where it lives.** `evaluate_frame(name, preds, gts, cam, rule, clean)`; `bottom_tol_px` / `bottom_within_tol`; `aggregate` (per condition, scene, overall); `write_results` (`summary.md/csv`, `per_image.csv`, `per_barrel.csv` with IoU, bottom error and `width_ratio`); `score` (one dict for sweeps). CLI: `tools/eval_boxes.py --pred DIR --split train --gt-boxes --rule v2`.

**What can go wrong.** The true bottom of a hidden base is a human estimate, so bottom error is reported separately for `bottom_estimated` boxes. The test frames (HOME 5, CAMPUS 10) are few: one miss moves recall a lot. They have been looked at only as planned: 2026-11-25 and 2026-11-27 (`EXPERIMENTS.md`).

### The one table — `src/barrels/report.py`, `tools/report.py`

**What it does.** One table: rows are data set × scenario, columns the same numbers for a *candidate* and a *baseline* side by side, then the difference. It changes nothing about a hit: every count comes from `evaluate_frame(rule="v2")`.

1. *Which frames* (`labeled_stems`, `select_frames`). Every `data/labels/<stem>_boxes.json`. The stem `{robot}_{light}_{surface}_{scene}_{nn}` splits into the **data set** (first three fields: `4A8B_window_light` = HOME, `4A8B_campus_light` = CAMPUS, Dave's = `DAVE*`, any other under its own name) and the **scenario**. Kept: train frames, and Dave's (indicative, `*`: his boxes group touching barrels). Left out: test frames, `calib` / `ruler` / `horizon` frames, frames not yet in a split (listed in the footer).
2. *The test-frame guard* (`refuse_test_frames`). Raises `TestFrameError` before any image is opened. Only `--split test` on the command line passes, for a planned look.
3. *An arm* (`Arm`, `parse_det_overrides`, `run_arm`). A color-model file plus `DetConfig` fields changed, written `field=value`, plus whether the contrast stage runs. Each frame goes through `pipeline.detect_frame` and is scored. **Home is special:** the color model was fit on the home frames, so each home scenario is segmented by a model re-fit (`pipeline.fit`) on the *other* home scenarios (leave one scene out). `--home-protocol fixed` turns that off.
4. *One cell* (`summarize`). found, missed, false, width (median box width ÷ true width over found barrels), bot (median |bottom error|), and per set the score, false boxes on empty frames and the disqualifier.
5. *Rows and out* (`build_rows`, `delta`, `format_text`, `write_all`). One row per scenario, a subtotal per set, an ALL row of counts (no pooled score). `--out` writes `report.md/csv/json` to `results/<date>_<name>/`.

**How to run.** `python barrels/tools/report.py` = today (hs model + `DetConfig()` + contrast) against **`previous`**: the same model and detector without the contrast stage (the default until 2026-11-27), so the plain table shows what contrast adds. Since 2026-12-01; until then the baseline was the v1 front end, still there as `--base-model v1`. `--cand-det field=value` or `--cand-model results/<x>/config.json` for a candidate; `--base-model default` to compare with today; `--sets HOME,CAMPUS` limits the rows. A full `python -m pytest` prints the default table at the end (`BARRELS_NO_REPORT=1` skips it).

**Today (2026-11-30, git 8650b52, train):** HOME 28 of 29 found, score 0.98; CAMPUS 35 of 35, score 1.00; no box on an empty frame. (The published 0.93 / 0.99 of 2026-11-09 were before the detector hardening and contrast.)

**What can go wrong.** A scenario row is one or two frames: read rows for *where*, subtotals for *how much*. Width and bottom medians are over found barrels only.

### The vendor next to ours — `tools/report.py --vendor`

Since 2026-11-18 `tm save` stores, with every frame, what the robot's own detector ("aivision", the vendor) reported at that instant (`data/vendor/<stem>_vendor.json`, `DATA.md`). `--vendor` (= `--base-model vendor`) makes the vendor the baseline arm.

1. *Which frames were measured* (`vendor_coverage`). A file with `available: true` is measured, even with an empty object list (every barrel there is a vendor miss). No file, `available: false` or an unreadable file → the frame is **left out for both arms** and counted in the footer. A fair comparison uses the same frames on both sides.
2. *The vendor's boxes* (`io.vendor_barrels`). `OrangeBarrel` / `BlueBarrel` objects, converted from its 320×240 units to our 640×480 (× 2, done when the file was written). Balls, robots and tags are ignored and counted.
3. *Scoring* (`score_boxes`). The same `evaluate_frame(rule="v2")` for both arms. A home frame is still segmented by the model re-fit without its scene, learning from every other home scene whether or not it has a vendor file, so a frame's score does not depend on which frames the vendor was measured on.
4. *Two looser counts* (`loose_counts`, `--loose`), reporting only: **overlap** = same color and IoU ≥ 0.5, bottom not checked; **place** = same color and box centers at most half the true width apart. Our labels are the whole barrel through occluders; the vendor may box only what it sees. *Worked example (the unit test):* true box 50 × 60. A vendor box 30 × 40 on the same center has IoU 0.4: strict miss, overlap miss, place found. A box over the top two thirds has IoU 0.67 but its bottom is 20 px high (tolerance 6): strict miss, overlap found, place found.

**Checked on the real files** (2026-11-23, `experiments/2026-11-24_vendor/run.py`, 106 vendor boxes): the conversion is right (centers fit slope 1.99 across, 2.03 down, offset about 1 px); on free-standing barrels the vendor's box is a little larger than the hand box (median IoU 0.82); on hidden barrels it boxes only the part it sees. Not yet seen: whether its list lags a moving barrel.

### Counting per placement — `src/barrels/counting.py`, `tools/report.py --places`

**What it does.** Fixes two counting faults without touching the rule for a hit (which is now called **strict**). (1) One arrangement shot under five lamps counted as five times the barrels. (2) A box on the right barrel that fails the strict rule (usually by its bottom edge) was charged twice, a miss and a false box.

1. *One frame* (`classify_frame`). First the strict hits, by the eval's own call. Then a same-color box **on** a leftover barrel takes it, highest overlap first: **found, box off**. Every box still left: **second box** or **wrong color** if on a barrel, else **on nothing**. Barrels left: **missed**. Output: a `FrameCount`.
2. *On a barrel* (`is_on`, `on_share`). At least half of the smaller box lies inside the other. Any IoU ≥ 0.5 pair passes, so strict hit ⊂ on the barrel. *Worked example:* glass table `occl_02`, cool lamp. True box (254, 114)–(300, 163), 46 × 49. Vendor box (246, 102)–(308, 172) holds it, IoU 0.52, but its bottom is 9 px low (tolerance 4.9): strict = a miss and a false box; second accounting = found, box off.
3. *Which barrel is which* (`build_placements`). A **place** is a table in a room (`data/conditions.json`); an **arrangement** one scene at one place, one frame per light; a **placement** one barrel in one arrangement. Boxes in each light take the number of the same-colored box they overlap most in the first light. Different barrels across lights raise `ArrangementMismatch` naming the frames.
4. *The tally* (`tally`). A placement in k frames found in j adds j / k to found. A box not on its barrel adds 1 / k. *Worked example:* the glass table, 15 placements × 5 lights = 75 barrels; finding 74 of 75 is 14.8 of 15.
5. *The rows* (`group_stems`, `report.place_tables`, `format_places`). One row per place over the ordinary conditions, then one per condition. Since 2026-12-01 every condition is ordinary; a condition marked extreme would appear in the by-condition table only, marked.
6. *The vendor where it was not measured* (`report.assumed_vendor_stems`, `counting.assumed_perfect`). Decision 2026-11-26: on a white table under window or overhead light (conditions marked `vendor_assumed`) the vendor counts as finding every barrel. Those rows are marked ASSUMED and starred; the measured total never holds them.

`--places` adds this view under the table; `--vendor` always prints it; `--out` writes `places.md/json`.

**Numbers** (train). Since 2026-12-01 every condition is judged: 28 conditions, 261 frames, 219 placements at 10 places; today 168.1 found (362 of 537 per frame), boxes not on their barrel 3.0. Until 2026-11-30 the judged set was 172 placements at 8 places (156.6 found). Against the vendor on the six measured places, 2026-11-27 (108 placements): ours 92.3, vendor 83.3; ours still behind at the gray table (15.0 against 16.0) and the ottoman (10.0 against 12.3) (`EXPERIMENTS.md` 2026-11-27).

**What can go wrong.** A small box inside a barrel's box counts as on it wherever it sits (only one box per barrel gets that credit). Lights are weighted equally. The ASSUMED rows are an assumption: on the only white table with vendor files (ABP occlusion) the vendor found 24 of 32.

### The noise floor — `experiments/2026-12-01_noise_contrast/run.py` → `results/baseline/margins.json`

**What it does.** Measures how much the counts move under a change that means nothing, so the gate and the pass rule can tell a real difference from noise.

**The idea.** Four sets of neighbours, each run on every train frame. **A**: the fixed color model's seven numbers, one moved by one step (one hue unit, three S units, two brightness units): 14. **D**: the contrast stage's ten deciding numbers (`margin`, `width_share`, `window`, `strength_min`, `orange_min`, `extent`, `match`, `distinct`, `v_min`, `offset`), each one step down and up: 20. **E**: the photo re-shot, as the camera would: one gain from 0.97–1.03 for the whole frame, plus Gaussian noise of sigma 2 per channel: 6 seeds. That changes the measurement, never the detector. **C**: 12 joint moves of A and D numbers and 4 more noise seeds, a check. Each margin = the largest change in that direction a neighbour produced at that level, never less than one whole unit. If more than 2 of the 16 check neighbours break the A+D+E margins, C is used too (plan: `PREREG.md`, written before the run).

**The numbers** (2026-12-01, git 30ae402; `results/2026-12-01_noise_contrast/summary.md`). 11 of 16 check neighbours broke the A+D+E margins, so the margins come from all four sets. Over all places found moves by up to 4.75 placements down and 5.69 up. Re-shooting the photo moves it by +0.2 to +5.7, always up: more than any one-step number change. At one place, at most 1. Two joint moves (`check05`, `check10`) put a box on a clean empty frame; the hard line is kept anyway (a deviation from the plan, stated in the summary). Margins written: pass rule found +5.70 / −4.75, boxes not on their barrel +6.17 / −1.60, empty frames with clutter 3.60, clean empty frames 0, every place 1.00; gate found 1.00 for every set, boxes 1.00 except GLASS 2, PALEWOOD 2, ABPGRAY 3.

**History.** The first noise floor (`experiments/2026-11-26_noise_floor/run.py`) moved only the color numbers. With contrast in the default (2026-11-27) it gave +1.00 / −2.79, boxes +2.10: contrast repaints most barrels a color move loses, so those moves barely moved the counts. Older verdicts were judged under the margins of their day, on 17 conditions / 172 placements.

**How to run.** `python barrels/experiments/2026-12-01_noise_contrast/run.py --jobs 8 --write`. Re-run when the default color model, detector or contrast stage changes, or a place is added, and commit `margins.json`.

### The never-regress check — `src/barrels/gate.py`, `tools/report.py --gate` / `--save-baseline`

**What it does.** A change may not make a protected set worse by more than a change that means nothing would (Tanush, 2026-11-26: a principle, not a strict rule). Prints every barrel and box that changed and ends in `RESULT: PASS` (exit 0) or `RESULT: FAIL` (1).

1. *The stored run* (`snapshot`, `save_baseline`). `results/baseline/baseline.json`: one line per frame with its data set, arrangement, which placement each true barrel is, and one letter per barrel and box (F found, O box off, M missed; W wrong color, S second box, N on nothing). A change is a one-line diff.
2. *What is protected* (`load_protected`, `results/baseline/protected.json`): every place, since 2026-12-01. Ten sets: HOME, CAMPUS, GLASS (5 lights), PALEWOOD, ABPWHITE (the occlusion set), BATHROOM (4 lamps; until then only the cool lamp), OTTOMAN (4), ABPGRAY, BLACK, WOODDESK (9). One table under several lights is one set.
3. *The margins* (`load_margins`): the `gate` block of `margins.json`. Today found 1.00 for every set; boxes 1.00, except GLASS 2, PALEWOOD 2, ABPGRAY 3. Without the file: one unit.
4. *Set by set* (`compare`, `SetChange`). Tallied per placement in baseline and run. **WORSE** = found lower, or boxes not on their barrel higher, by more than the margin; **lower, within the margin**; **better**; **same**; **cannot be compared** (other frames or labels than the baseline). Changed barrels are listed whatever the state.
5. *Empty frames.* Any new box on a clean empty frame fails, in any set. Boxes on empty frames with clutter may rise by their margin (3.60).
6. *Pass or fail* (`GateResult.passed`). Fail: a protected set WORSE or not comparable; a new box on a clean empty frame; clutter-frame boxes up by more than the margin. Other sets are printed for information.
7. *The reference does not slide.* A run lower within a margin passes, but `--save-baseline` refuses to store it without `--force`; otherwise ten changes losing one barrel each would all pass.

**How to run.** `python barrels/tools/report.py --gate` before every merge that touches the pipeline, detector or geometry; `--cand-det` / `--cand-model` for a change not yet default; `--save-baseline` after a merge that changed the numbers on purpose (commit the file; last re-saved 2026-12-01, 273 frames, gate PASS). To protect another condition: add it to `protected.json`, re-run the noise floor, save the baseline, commit the three files. (The first version of 2026-11-18 compared scenario rows of home and campus with no margin; replaced 2026-11-26, `DECISIONS.md`.)

**What can go wrong.** A margin of one placement on a set of 15 is 7 %. HOME is scored leave one scene out here, while its margin was measured with the model as it is.

### The pass rule — `src/barrels/judge.py`, `tools/judge.py`

**What it does.** Says whether a candidate is better than a baseline: PASS, FAIL or NO CLEAR DIFFERENCE. One rule for a color idea, a detector idea or a whole new pipeline.

1. *A detector is a function* `detect_frame(stem, frame) -> list[Barrel]`. `model_detector(model, det_overrides)` wraps a model file and `DetConfig` fields; `fixed_detector()` is today's default; `previous_detector()` is today's without the contrast stage. Anything else can be handed in as it is.
2. *Which frames* (`train_frames`). Every train frame with a box label, by the class of its condition in `data/conditions.json`: ordinary, extreme, excluded, unlisted. Since 2026-12-01 every condition is ordinary: 261 frames, 219 placements, 10 places (until then 154 frames, 8 places). Dave's and the geometry frames are left out.
3. *The guard* (`require_train`, `load_frame`). A test frame, or a frame in no split, raises before any image is opened. Pictures are handed out read-only.
4. *Run and compare* (`run_many`, `compare`). Each image is read once for both detectors; boxes go through `counting.classify_frame`. Tallies per place, per condition and over all ordinary conditions (extreme ones reported apart). Every barrel gained or lost is listed.
5. *The verdict* (`decide`). Four clauses, candidate minus baseline, margins from `margins.json` (today's values):
   - found over all ordinary places: up by more than 5.70 = better; down by more than 4.75 = worse;
   - found at any one place: down by more than that place's margin (1.00 everywhere) = worse;
   - boxes not on their barrel: up by more than 6.17 = worse; down by more than 1.60 = better;
   - empty frames: any new box on a clean one = worse; with clutter, up by more than 3.60 = worse.
   FAIL if any clause says worse. PASS if none does and found is better (or boxes are better and found is not lower). Else NO CLEAR DIFFERENCE.
6. *Fitted numbers* (`leave_one_place_out`). A candidate that learns from frames is given as `fit(train_stems, held_place) -> detect_frame`; it is called with the ordinary train frames of the other places, and its result used for the held place only.

**How to run.**

```
python barrels/tools/judge.py --cand-det stripe_merge=1.68               # a detector number changed, against today
python barrels/tools/judge.py --cand-model results/<x>/config.json        # a color model file against today
python barrels/tools/judge.py --cand-callable path/to/idea.py:detect_frame
python barrels/tools/judge.py --cand-fit path/to/idea.py:fit              # leave one place out
python barrels/tools/judge.py ... --base-previous                         # against the default before contrast
```

From Python: `judge.judge(detect_frame)` or `judge.judge(fit=fit)` → a `Judgement`. One run takes about 50 s (2026-11-30). Exit 0 = PASS, 1 = FAIL, 3 = NO CLEAR DIFFERENCE. Example candidates: `experiments/2026-11-26_judge/example_candidate.py`. *Today against itself:* NO CLEAR DIFFERENCE, 156.6 → 156.6 of 172, nothing changed. *Contrast against the previous default:* PASS, 135.4 → 156.6 (2026-11-27). Both on the 172 placements judged then, under the margins of that day.

**What can go wrong.** NO CLEAR DIFFERENCE is not "no effect": a gain under one placement cannot be told from noise. A PASS close to the margin is weak. A candidate's `fit` is handed train frames of other places only, and `load_frame` refuses the rest.

## 5. The live feed — `live/`, `worldmap_bridge.py`, `tracker.py`, `capture.py`, `camview.py`

**What it does.** Shows the default path's boxes on the robot's camera, on the laptop. Display only: the world map still runs on the vendor detector. Three ways in: `BarrelViewer` (every frame on its own), `BarrelTracker` (boxes that persist over frames), and the `b` key in Dave's normal camera viewer.

**The hook** (`worldmap_bridge.BarrelDetectorHook`). Holds the color model, the `DetConfig` and the camera preset (`AIM_4A8B6118_BOXFIT`); `default()` builds today's combination, so "the detector as it stands" is defined in one place (`BARRELS_MODEL` in the environment names another model file, for trying a candidate on the robot; `RUNBOOK.md`). `on_image(rgb)` converts RGB → BGR, runs `pipeline.detect_frame`, keeps the class mask as `last_mask` and returns the barrels. `view(rgb, mode)` = `on_image` + `render`: the boxes (`"boxes"`), the dimmed frame (`"seg"`), or both; then BGR → RGB for `imshow`. A test checks that `view` gives pixel-for-pixel what `detect_image.py` writes.

**The two programs.** aim_fsm programs are state machines: *nodes* act when entered, *transitions* move between them on events. `BarrelViewer`'s node `ShowFrame` reads `robot.camera_image` (skipped when no new frame arrived), hands it to the hook and shows the result; a one-second timer (`=T(1)=>`) re-enters it. `BarrelTracker` runs every 0.2 s. The shared nodes are in `live/barrel_live.py`: `SetMode`, `Save`, `Record`, each reached by a text message (`tm seg` fires `=TM('seg')=>`) and returning at once. `genfsm` turns the `.fsm` into the committed `.py`.

**The seg view** (`tm seg`). Main window: every pixel not classified orange or blue multiplied by 0.3 (`wb.SEG_DIM`), the classified ones unchanged. Second window (`<title> seg`): only the classified pixels, in their class color on black. `tm both` adds the boxes; `tm boxes` goes back and closes the second window. Display only; no pixel the detector sees is changed. The arithmetic is `wb.seg_views(image, mask, dim, colors)` with its own test.

**The tracker** (`tracker.Tracker`). Each frame's barrels are matched to tracks by color and IoU ≥ 0.3, best first. A track is shown once seen in 3 of the last 4 frames, stays through one miss, is hidden at two, forgotten after four in a row. The box drawn is the per-edge median of the last three. *At 5 fps:* a barrel entering is drawn after 0.6 s; missing one frame it stays; missing two it disappears. It cannot hide a mistake that is there frame after frame. `tm raw` overlays each frame's own answer in white.

**The `b` key in Dave's camera viewer** (`src/barrels/camview.py`, 2026-11-29; not yet checked live). Pressing `b` makes a `BarrelOverlay`: a background thread runs the hook's `on_image` on each new frame, and `draw` puts the last boxes (2 px, since the viewer shows its annotated picture at 65 % opacity) on the viewer's picture. The boxes lag by one detector run. The upstream side is a small change in `viewer/cam_viewer.py` and `viewer/camera_provider.py` (an extra overlay slot), for Dave to review. `camview.measure_rate(robot)` measures the live stream: frames per second, detector answers per second, the share skipped and the lag.

**Saving frames** (`capture.py`). `tm save` writes `snapshots/robot_snapN.png` under `barrels/live/` (the camera viewer's naming), plus the vendor's answer for that frame (`robot_snapN_vendor.json`); `tools/import_snaps.py` brings both in. `tm rec` records ten seconds, at most ten frames a second, with a `frames.json`, on the image thread so it costs the detector loop nothing.

**How to run.** `RUNBOOK.md`: `cd barrels/live && simple_cli BarrelViewer` or `BarrelTracker`; `tm seg` / `boxes` / `both`; `tm save` / `rec`; Ctrl+\ to quit; or `b` in the camera viewer. On the laptop a frame takes about 105 ms mean (2026-11-30); the rate on the robot stream is not measured yet.

**What can go wrong.** The camera preset is fit for Tanush's robot; on another robot predicted bottoms are off by the tilt difference. If the window never appears, no frame has arrived; if it freezes, `restart img_thread`. The first live run (2026-11-06) and what it taught: `EXPERIMENTS.md` 2026-11-06.
