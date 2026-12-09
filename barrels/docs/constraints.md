# constraints.md — the physical facts we exploit

Foundation doc: every exploitable constraint. Update when a fact is measured; scope changes go through `DECISIONS.md`. **Updated:** 2026-11-30 (doc cleanup: facts from the experiments of 2026-11-16 to 2026-11-27 added, each with its source). **Read "Now" and stop unless you need the derivation.**

## Now (2026-11-30)

| what | value in use | source |
|---|---|---|
| camera preset | **`AIM_4A8B6118_BOXFIT`: f = 400 px, tilt = 22.25°, horizon row ≈ 76**, height 43.47 mm, 27 mm ahead of the robot's center, principal point (320, 240), 640 × 480 | `src/barrels/geometry.py`. Kept after the ruler calibration (2026-11-18, not adopted; closed 2026-11-20) |
| how sure | f 355–405, tilt 21.5–25.5° (2026-10-19, methods disagree); the labeled boxes pin the horizon row (76), not f and tilt separately (2026-11-03); the 12 ruler frames fit a lower camera (tilt 20.4°, height 40.2 mm, horizon 91) that misplaces the train boxes; each session wants a tilt about 0.3° from the others | `EXPERIMENTS.md` 2026-10-19, 2026-11-03, 2026-11-18 |
| horizon gate | nothing above **row 50** is a barrel (safe across every fit) | `pipeline.Config.horizon_row` |
| brightness floor | V ≥ **40** for the fixed colors | `pipeline.Config.v_min` |
| barrel | **24 mm tall, 18 mm at lid and base, 25.5 mm at the bulge, 6 mm stripe** at mid-height; orange body + blue stripe, or blue body + orange stripe | measured 2026-10-19 |
| expected size by distance | 7 cm: ≈ 146 px wide; 15 cm: ≈ 68; 20 cm: ≈ 51 wide, 55 tall, bottom row ≈ 174; 30 cm: ≈ 34. The bottom edge leaves the frame when the base is nearer than ≈ 28 mm | `python -m barrels.geometry` |
| barrel colors, fixed model | orange hue 3–13, S ≥ 140; blue hue 103–119, S ≥ 113 (OpenCV units), fit once on the home frames | config `eb863d84` (2026-11-09) |
| how the colors move with the light | below, "Barrel colors under other lights" | `EXPERIMENTS.md` 2026-11-16 to 2026-11-27 |
| scene | upright barrels on the surface the robot drives on; frames may be empty; clutter incl. orange/blue objects; any table, wood included (2026-11-09); any light a person works in, dim, warm and glare included (2026-11-29) | `PROBLEM.md` |
| other robots | cameras differ (color response, maybe geometry); calibrate per robot with `calib` frames | unknowns #2, #3 |

Everything below is the derivation and the record.

---

## Camera / robot

- VEX AIM camera: **640×480 color**.
- Camera height above the ground plane: **43.47 mm** (`aim_fsm/aim_kin.py`). The camera sits **27 mm ahead of the robot's center** (`camera_from_origin`); distances in this doc are horizontal distances from the camera unless stated.
- Tilt of AIM-4A8B6118: **21.5–25.5°** (measured 2026-10-19, three methods disagree; `experiments/2026-10-19_camera_geometry/`). **2026-11-03:** the labeled barrels on the v1 frames pin the **horizon row at ≈ 76** (the preset's 66 put predicted bottoms ≈ 20 px too low); with f = 400 that is tilt **22.25°** — the provisional preset `AIM_4A8B6118_BOXFIT` until the `calib` session (`EXPERIMENTS.md` 2026-11-03). Dave's "18–25°, assume 23°" holds. **2026-11-18 (ruler calibration, 12 `calib` frames 0–300 mm):** they fit only with a lower camera, tilt 20.4° and height 40.2 mm (horizon row 91, 3 px rms against 14 for the preset), but that camera puts the train boxes' bottoms 4–8 px off and their sizes 5–7 % large; a second round (height 40.2, tilt 20.95°) broke never-regress. The preset stays; a bottom inferred from the box width is right to 1–2 px with any of these cameras (`EXPERIMENTS.md` 2026-11-18; calibration closed 2026-11-20). `aim_kin.py` has other robots: 25.4° (AIM-5A888218), 23.7° (AIM-32A57C18); the design spec says 18°. Measurement procedure used there: abut a ruler to the robot's front edge, read the distance d to the horizontal crosshair on the ruler surface, then `camera_tilt = atan2(43.47, d + 3) * 180/pi`.
- Focal length of AIM-4A8B6118: **≈ 355–405 px** (measured 2026-10-19). Barrel width at 5 distances gives 356 with the measured 25.5 mm diameter (very consistent across distances); the ruler-mark fit prefers 405–420 unless the tape zero was ~8 mm off; barrel bottom rows give 388. `aim_fsm/camera.py`'s hardcoded 400 is in range (Dave: an estimate; 2026-10-30: it should not differ much between robots — calibrate once per robot with the v2 `calib` frames); its 70°×50° FOV figures (f ≈ 457/515) are not. Principal point assumed **(320, 240)**.
- The vendor detector (aivision) runs **on the robot at 320×240**; `worldmap.py` scales its boxes ×2 to the 640×480 frame.
- Tanush's robot: **AIM-4A8B6118**. Another seen: AIM-627D8818. **Cameras differ between robots** (color response, possibly geometry).

## Barrels

- Two types: **orange** (orange body, blue center stripe) and **blue** (blue body, orange stripe). Identical size/shape, always upright on the ground plane. (A barrel held in the robot's kicker is a separate case — unknown #8.)
- Bulged barrel shape, **not a true cylinder**. Lid has an embossed "VEX" logo. In a close-range top-only view the lid shows as a large ellipse filling the lower frame (`data/raw/4A8B_upmid_wood_top_01.png`).
- Size (**measured with a tape 2026-10-19**): **24 mm tall; 18 mm diameter at the lid and base; ≈ 25.5 mm at the widest point** (circumference 80 mm, ± ~1 mm); **6 mm stripe**. Dave's draft spec / `worldmap.py` say 25 tall × 22 diameter — the 22 sits between the end and bulge diameters; the planners' obstacle radius should use the bulge (12.7 mm).
- **Barrel height (24 mm) is less than camera height (43.47 mm).** The horizon rule below depends on this.

## Geometry

Pinhole model: tilt θ below horizontal, focal length f, principal-point row c_y = 240, camera height h = 43.47 mm, ground plane = the surface the robot drives on.

- **Horizon (definition):** the image row where the ground plane projects at infinite distance — equivalently, the row of exactly horizontal rays: `horizon_row = c_y − f·tan(θ)`. It is a property of the camera pose, **not a visible scene feature.** In particular, **the visible far edge of a table is not the horizon.** The table edge is at a finite distance, so it sits below the horizon row, and a barrel standing near the far edge of the table rises above the edge line and is seen against the wall (visible in `data/raw/4A8B_atcool_wood_core_01.png`). Rows above the table edge can contain barrel pixels; rows above the horizon cannot.
- **Nothing above the horizon can be a barrel.** Every point of a barrel standing on the ground plane is at most 24 mm up, i.e. below the camera's 43.47 mm, so it projects below the horizon row at any distance. Assumes the barrel is on the ground plane and the robot is level (not pitched by driving over something).
- **Row ↔ ground distance:** a ground point at distance d appears at row `c_y + f·tan(atan(h/d) − θ)`. A barrel at distance d is ≈ `f·25.5/d` px wide at the bulge, with its top at row `c_y + f·tan(atan((h − 24)/d) − θ)`. So every row has an **expected barrel pixel size.**
- Numbers below use the nominal θ = 23°, f = 400 and the **measured** barrel (24 mm tall, 25.5 mm bulge, 18 mm ends; silhouette = lid far edge to base near edge), regenerated by `python -m barrels.geometry` (2026-10-28); the measured camera ranges move them by up to ~10 %:

| | value (tilt 23°, f 400 px, barrel 24 × 25.5 mm) |
|---|---|
| horizon row | ≈ 70 (**55–100 measured range**; best single fits 66, 74, 88) |
| bottom row (480) sees the ground at | ≈ 32 mm from the camera |
| barrel axis at 70 mm (the `close` scene) | rows ≈ 176–328, ≈ 146 px wide |
| barrel axis at 150 mm (`core`) | rows ≈ 125–199, ≈ 68 px wide |
| barrel axis at 300 mm (worldmap's max range) | rows ≈ 99–137, ≈ 34 px wide |
| ground at 0.5 m / 2 m | ≈ 40 px / ≈ 10 px below the horizon |

- **Sensitivity:** with f = 400 the horizon row is ≈ 50 at 25.4° tilt and ≈ 110 at 18°. For AIM-4A8B6118 the measured fits put it between rows 55 and 100. **Gate/band at row 50** for this robot (safe across every fit). To tighten: a direct measurement — a mark at camera height (43.47 mm) on a vertical surface ≥ 1 m away lands on the horizon row, independent of f and barrel size.
- Uses: size sanity check when top + bottom are both visible; infer the bottom from the top row + width when the bottom is occluded/off-frame; occlusion reasoning; choosing the prior bands.
- **Close zone (computed 2026-11-02 with `barrels.geometry` over the measured f/tilt range):** the bottom edge leaves the frame when the near edge of the barrel's base is closer than **≈ 28 mm (23–31) past the bumper** — about one barrel diameter of travel. In that zone the top edge sits at rows **≈ 255 (base 20 mm out) → ≈ 303 (10 mm) → ≈ 383 (touching)**, i.e. it moves ≈ 13 px per mm, so the top row alone pins the distance; the stripe is below the frame when touching and visible from ≈ 10 mm out. This replaces the Lab 6 working assumption ("top-only only when the top is in the bottom half of the image"): nominal geometry agrees; the v2 `calib` frames (0–30 mm in 5 mm steps) check it directly.

## Scene assumptions

- "Table" = the ground plane the robot drives on (a table or a floor). The lower frame is mostly table unless a barrel is very close: under nominal geometry, rows below ~400 are table unless a barrel is within ≈ 45 mm of the camera. The top-only case fills the bottom of the frame with barrel and breaks this prior.
- Rows above the horizon: wall/background, never a barrel. Rows between the horizon and the visible table edge **can** contain barrels (seen against the wall).
- **Frames may contain no barrels** (Dave, 2026-10-14). Every prior and every adaptive step must work on a barrel-free frame; `neg` scenes are in every capture set.
- **Clutter is expected (v2):** ordinary objects, hands, and a few orange/blue objects used as distractors; all are negatives (must not be boxed). Nothing is placed specifically to fool the detector. The stripe is what distinguishes a barrel from another orange/blue object.
- Data today: 8 ordinary places (two white tables at home and on campus, glass, a bathroom floor, a black ottoman lid, pale wood, a glossy gray table, a second white table for occlusion) plus the black table and the home wood desk; per condition in `DATA.md`. Wood is in scope since 2026-11-09; dim, warm and glare light since 2026-11-29. Goal: works on a table never seen in training.
- Barrels are upright (knocked-over barrels: question for Dave). A barrel held in the robot's kicker sits barely off the ground (Tanush 2026-11-02) and is treated as on the ground; on real frames it is boxed like any other (kicker check passed 2026-11-20, `DATA.md`).
- The camera's auto exposure evens out the lamp settings: at lamp mid 3 the glass table and the bathroom floor read mean gray 123–138, like brightness 6; only the black ottoman under mid 3 stays dark (mean gray 9–18). It reacts strongly to a hand entering the frame (`DATA.md`, as-shot notes 2026-11-19, 2026-11-23).

## Barrel colors under other lights (measured 2026-11-16 to 2026-11-27)

| condition | what the camera does | source |
|---|---|---|
| lamp ladder, black table (histograms) | hue drifts 3–5 units (orange) and 4–11 (blue) toward yellow/green; blue loses saturation under warm light, orange does not; the black table under window light shifts colors as much as a lamp does | `EXPERIMENTS.md` 2026-11-16 |
| black ottoman lid under the lamp | orange body reads hue 14–19 (16–17 at the barrel), just above 3–13 | `DATA.md` 2026-11-19; `EXPERIMENTS.md` 2026-11-27 contrast gaps |
| dark ottoman (lamp mid 3) | 80–100 % of a blue barrel's body and of an orange barrel's stripe have V under 25; the stripe contrast is still about 10× the pixel noise, so the brightness floor, not the signal, is the limit | `EXPERIMENTS.md` 2026-11-27 contrast gaps |
| bathroom floor, warm lamp | blue paint reads hue 20–55, gray-olive (saturation about 94 against the floor of 113 at lamp mid 6); the floor itself reads hue 16–24 | `EXPERIMENTS.md` 2026-11-26 place ceiling, 2026-11-27 contrast gaps; `DATA.md` 2026-11-23 |
| glossy gray table (ABP), window + yellow overhead | orange paint reads very red, hue 0–4 (stripe 0–2 and 178) | `DATA.md` 2026-11-20 |
| pale wood (UC), weak overhead | the bare table reads hue 8–13, S 104–188: inside the orange range in places | `DATA.md` 2026-11-20 |
| glass table | a mirror image of every barrel in the table under it | `DATA.md` 2026-11-23 |
| the light itself | the brightest pixels that are not barrel-colored track the blue paint's saturation (r −0.96); no reading predicts the orange hue; under a yellow lamp the nearly colorless pixels are the blue barrels | `EXPERIMENTS.md` 2026-11-26 light |
| image correction (numbers for Dave, not used) | gray world at half strength recovers 38 barrels, 34 of which stripe by contrast finds without touching a pixel | `EXPERIMENTS.md` 2026-11-27 white balance |

**What a fixed range cannot do:** one range for every table fails (wide paints the wood table and the home wall, tight misses the barrels; 2026-11-16). What rescues most ordinary cases is relative color: a stripe band redder or bluer than the body above and below it (stripe by contrast, 2026-11-27).

## Known confusers

Things that look like barrels or barrel colors. Nothing is placed to fool the detector, but ordinary clutter includes these.

- **Wood under warm light** falls inside orange thresholds (H ≈ 15, S ≈ 170 vs. barrel orange H ≈ 2–7, S ≈ 225 on 2026-10-07). On the home wood desk under the lamp, orange barrels overlap the table in color (2026-11-16); parked then, reopened 2026-11-29.
- **Printed labels and striped clutter:** a jar's label on the glass table, a tin's red-and-blue label, an orange thing with a blue band, a fruit-printed wrapper (the vendor boxed it on `occlx_15`). The mask alone cannot tell a printed band from a stripe (`EXPERIMENTS.md` 2026-11-26 near-miss, 2026-11-27 bluer-than-light; `TODO.md` N6).
- **Skin** (Lab a* ≈ 29) and **orange cardboard** (a* ≈ 33) sit near barrel orange (a* ≈ 50); cardboard and wrappers are painted orange on wood (2026-11-16).
- **Reflections on glossy tables** (black table, glass) make orange/blue smears *below* the barrel's ground contact. They are never labeled as barrels.
- **Glare** on the black table under window light blows the wall and white objects out to white (2026-11-16).
- **Real side cuts:** a barrel's own side bulges about half of what the camera model predicts, so a bulge test reads real edges weakly; a straight edge of the occluder in the photo is the better cue (`EXPERIMENTS.md` 2026-11-26 side cut, 2026-11-27 occlusion by photo).

## How barrels feed the robot (context for the eventual drop-in)

- `aim_fsm/worldmap.py::make_new_aiv_objects()`: per aivision box → **bottom-edge midpoint** assumed to be the floor contact → `robot.kine.project_to_ground(cx, cy)` (uses tilt + focal length) → + half the barrel diameter → world (x, y) via the odometry pose.
- Barrel height padded to `max(h, 1.1*w)` (occlusion hack). Detections more than **300 mm** away are dropped as spurious.
- Path planners (wavefront, RRT) treat barrels as obstacles: RRT uses a circle of radius 11 mm + planner inflation (15 mm "skinny" / 40 mm "fat"), i.e. 26 mm in the skinny setting.
- The eventual detector should emit boxes in the same spec shape (`OrangeBarrel`, `originx, originy, width, height`) so it can drop in. **Not v1.**

## Unknowns to measure

| # | Unknown | How to measure |
|---|---------|----------------|
| 1 | ~~Barrel dimensions~~ **done** (2026-10-19): 24 tall, 18 ends, 25.5 bulge, 6 stripe | — |
| 2 | Focal length: **355–405 px** (2026-10-19, methods disagree); the ruler set (2026-11-18) did not settle it (it wants a lower camera). Principal point assumed (320, 240) | Direct horizon measurement (mark at camera height, far wall) + a cleaner ruler frame with the tape zero clearly at the front edge |
| 3 | Camera tilt: **21.5–25.5°** (2026-10-19); ruler fit 20.4° with height 40.2 mm (2026-11-18, not adopted) | Same as #2 |
| 4 | Barrel RGB distribution — **measured for the white table / window light** (2026-10-20, `EXPERIMENTS.md`): both clusters are brightness-elongated smears (PCA linearity 0.59 orange / 0.47 blue, axis ≈ gray axis), 1–99 box fullness ≈ 0.3 at voxel 8; a box alone admits 55–86 % of table/wall. Under other lights and tables: how hue and saturation move is measured ("Barrel colors under other lights"); full RGB clusters were not re-measured | Re-run `experiments/2026-10-19_data_analysis/analyze.py` on each new labeled set |
| 5 | Table + background distributions — **measured for white table / window light**: table sat 95th pct 32, wall band 38, but the wall between horizon and table edge keeps 26 % at sat ≥ 40 (bluish); see `EXPERIMENTS.md` 2026-10-20. Other surfaces: per-place notes in `DATA.md`; not measured as distributions | From labeled data, same script |
| 6 | How much auto-exposure/auto-white-balance shifts colors. Known: the camera does NOT fully auto-WB (mean blue 134 → 73 under warm light, 2026-10-07); auto exposure evens out the lamp's brightness steps (2026-11-23) | Question for Dave: can exposure and white balance be locked (`TODO.md`). **2026-12-09: no public call does it** (the vendor library's image socket only starts and stops the stream; no camera command among its 42; VEX's pages show none; `reports/RESEARCH-2026-12-09-shape.md` section 5). Still open: whether white balance is set once at power-on, and the settle time after a scene change |
| 7 | Horizon row: **55–100** (2026-10-19; ruler fit 91, 2026-11-18); gate at 50 | Direct check: a mark at camera height (43.47 mm) on a vertical surface ≥ 1 m away projects onto the horizon row |
| 8 | ~~Does the kicker break detection of a held barrel?~~ **done** (2026-11-20): a blue barrel seated in the kicker on the ABP gray table was boxed by ours and by the vendor | — |
