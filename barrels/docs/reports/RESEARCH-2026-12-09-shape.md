# Research: shape, the camera and frame averaging (TODO R6, second round)

**Written:** 2026-12-09 by Claude (the research chat) for Tanush. Follow-up to `RESEARCH-2026-12-09.md`, which covered color only. Reading only: no code ran on project frames, no detector change, no test frame opened, no robot connected. Five subagents read the sources; their full reports, with every reference and a note on which papers were opened in full, are in `research-2026-12-09-shape/` (parts 1 to 5). This page is the summary and the shortlist.

How to read it: "Inference" marks our own reasoning about the barrels, not something a paper says. "Checked here" marks what I verified myself in this repo or on this laptop after the agents reported. Costs are for one 640 × 480 frame on this laptop (M1 Pro, OpenCV 5.0.0, numpy), timed on synthetic frames, one set on a heavily loaded machine. They are rough, and they are not timings of the pipeline. "Decision only" means no pixel of the picture is rewritten.

## 0. The short version

**Three ideas cover the five topics.**

- **Color proposes, shape at the predicted size verifies.** No robot team we found searched the whole picture for a free shape. A cheap cue proposed a place, and the outline the camera model predicts for that place was checked there (B-Human's ball contour "as it would appear in this part of the image given the intrinsic parameters of the camera and its pose"; Gavrila's one search region per template from the flat-world assumption). Shape alone always boxed look-alikes and needed a second cue.
- **Use the direction of an edge, not its strength.** This is "compare, do not name" for edges. The direction of the image gradient is close to unchanged by the lamp, the exposure and the white balance (Chen, Belhumeur, Jacobs 2000; Steger 2002). Its strength is not. Everything that starts from a thresholded edge map (Canny as OpenCV ships it, then Hough, ellipse fits, plain chamfer) inherits a contrast threshold, which is the problem we already have with color.
- **A stopped robot has time, and nothing else comes free.** The camera cannot be locked (section 5). What a still robot can do is wait until the exposure has settled and then average a few frames. The soccer teams could not: we found no team report that averages frames.

**Four facts that prune the list** (checked here).

- **The lid is not an ellipse we can fit.** The lid is 18 mm across and the camera sits about 19.5 mm above it (`constraints.md`). So at 20 cm the lid is about 36 px wide and 3 to 4 px tall, and at 40 cm about 18 px by 1 px (inference). Published ellipse detectors state their own limit at a height-to-width ratio of 0.25 (Jia et al. 2017); the lid's is about 0.10 at 20 cm. In a synthetic test, OpenCV's three fitters failed on 88 to 99 % of 40 cm lids. Only the close-up `top` scenes show a lid large enough.
- **The barrel is bulged, not a straight cylinder.** It is 18 mm across at the lid and base and 25.5 mm at the middle. The agents were briefed with a straight cylinder, so their "two near-vertical sides" is not exact: each side is an arc that leans 15 to 30 degrees near the lid and base (inference from the tape measurements). A Hough search limited to near-vertical lines loses most of the side. An outline template has to be drawn from the real profile. The bulge may also be the one outline feature that a tin of the same width does not have. That has to be measured.
- **This OpenCV build has no learned-detector classes.** `cv2.HOGDescriptor`, `cv2.CascadeClassifier`, `cv2.ml` and `cv2.ximgproc` are absent in 5.0.0; scikit-learn and scikit-image are not installed. Canny, the Hough calls, the three ellipse fitters, `distanceTransform`, `matchTemplate` and the line segment detector are present. A learned verifier would be about 40 lines of numpy, or a new package.
- **No public call locks exposure or white balance.** The vendor library's image socket takes one byte, start or stop. Its 42 named commands include none for the camera. In a public issue a VEX collaborator on that repository answers Dave's report of unreliable detection with "I don't think there's much we can do about it".

**The shortlist** (section 7 has one experiment paragraph each):

| rank | experiment | aimed at | changes the image? | cost |
|---|---|---|---|---|
| 1 | Burst audit on the recordings we own, then a guarded mean of four frames | flicker; dim light; whether our noise margins match the real camera | yes, a mean of frames (a decision-only arm exists) | about 1 ms, plus the wait for three more frames |
| 2 | Outline support per part, from the photo's edge directions | a band with no barrel around it, hand, figure, long edges; lets the proposers be looser | no | about 2 ms per frame, 0.03 to 2.3 ms per box |
| 3 | What is around and inside the box: the outline running on, and the stripe layout on the photo | jar and tube (running on); tin, package, tall label (layout) | no | under 1 ms |
| 4 | The camera: one short robot session, a settle gate, four questions for VEX | frames taken while the exposure moves; warm light, if white balance is set at power-on | no (the LEDs would change the scene) | none per frame |
| 5 | A linear template on edge-direction histograms as a verifier, with learning curves | the same traps as 2 and 3, learned; answers the over-fitting worry with our own data | no | about 10 ms for 30 boxes |

## 1. What already counts as tried

| In the literature | Here |
|---|---|
| Size against the ground plane (Hoiem, Efros, Hebert 2006; every RoboCup team) | The detector's core: a row gives the distance, the distance gives width, height and stripe height |
| Two-color landmark checks on blobs (the AIBO beacons: equal parts, one above the other, density, proportions) | Stage 2, "a stripe sandwiched in body color", and the size checks around it. All on the mask |
| Region descriptors on the mask (solidity, extent, aspect) | 2026-11-27: paint solidity and "a label taller than a stripe" separated the logged traps. Width, height, top and bottom edges, a ring measure and the bulge did not, "in a mask this ragged" |
| The object's own outline against a cut | `own_end_by_outline` (rounded corners on the mask); the side-bulge rule of 2026-11-26, which worked in simulation and failed on real frames at the ragged mask edge |
| A straight occluder edge in the photo | 2026-11-27: strongest left-right step row by row, a line fit. +1.3 placements, only where the photo shows a clear edge |
| An edge check for weak stripes | 2026-12-02, weak stripes fix 2: +7.4, then stopped by a box on a red-and-white package on a clean empty frame |
| Decision smoothing over frames | The tracker: shown after 3 of the last 4 frames, hold of 3 |
| Smoothing boxes over time | Dropped 2026-12-04 for lag |
| A noise model for re-shooting | 2026-12-01: one gain per frame from 0.97 to 1.03 plus Gaussian noise of sigma 2 per pixel and channel. The judge's margins come from it |

**Not tried, and so the ground of this report:** any gradient of the photo for the barrel's own outline (Canny, Hough, chamfer, direction templates); any learned classifier; averaging pixels over frames; measuring the camera's real frame-to-frame noise; any test of the camera's exposure, white balance or LEDs.

## 2. Edge and outline methods (part 1)

| Method | Assumes | With two known colors and known geometry | Fails when | Cost | Image or decision |
|---|---|---|---|---|---|
| Canny plus contour following (Canny 1986) | Step edges stronger than the noise; two thresholds | The edge map that feeds the rows below. Canny's paper sets thresholds from the image's noise; OpenCV's call takes fixed numbers | Contrast under the threshold: dim light, a table as bright as the barrel. In a synthetic test a band 10 gray levels from its surround was lost at every setting; a 4 px band survived, so the 7 px stripe is not too small | 0.3 to 1.0 ms | Decision |
| Ellipse fit for the lid (Fitzgibbon, Pilu, Fisher 1999; Fornaciari et al. 2014; Jia et al. 2017) | A clean, mostly complete ellipse, not too flat | Poor: the lid is 3 to 4 px tall at 20 cm. The fit "always returns an ellipse", so a fit alone proves nothing | Flat or small ellipses, partial arcs. A 120 degree arc failed at every size tried | 0.5 to 1.3 ms | Decision |
| Hough lines, standard and probabilistic (Duda & Hart 1972; Matas et al. 2000) | Straight edges with enough pixels | B-Human 2015 found goal posts with a Hough search within 3 degrees of vertical, only where the model predicts a post. Our sides are arcs, so only the middle third votes (inference) | Sides under about 15 px; straight clutter edges vote too | 0.5 ms near vertical | Decision |
| Circle Hough, radial symmetry (Kimme et al. 1975; Loy & Zelinsky 2003) | Something that images as a circle | Nothing on a barrel seen from 2 cm above its lid does | Not applicable | 2 to 21 ms | Decision |
| Generalized Hough (Ballard 1981) | A fixed shape and accurate edge directions | One table per row band, position voting only | Needs "extremely accurate" directions (Steger), not available at 25 px | 1 to 2 ms per size | Decision |
| Chamfer matching (Barrow et al. 1977; Borgefors 1988) | A binary edge map | One outline per row band, no pyramid | Clutter: with many edges every place is "near an edge". One score cannot tell a missing object from missing edges | 1.4 ms map, 3 ms scoring | Decision |
| Oriented chamfer (Gavrila & Philomin 1999; Shotton et al. 2008; Liu et al. 2010) | Edge orientation is reliable | The same with an orientation term, which removes most clutter matches | No edge pixel at all in low contrast | 13 to 45 ms | Decision |
| Gray template, normalized cross-correlation (Lewis 1995) | Appearance and background as in the template | One gray template per row band | The template holds table pixels, so every new table changes the score; glare; occlusion | 21 to 33 ms for 18 bands | Decision |
| Gradient-direction template (Steger 2002; Hinterstoisser et al. 2012; B-Human's contrast-normalized Sobel) | Direction survives where strength does not | The outline the row predicts, as points with normals and no gray values. Score = mean agreement of direction. Steger: the score "roughly corresponds to the portion of the model that is visible" | Gradient under the noise floor; the sign of an outer edge depends on the table | 2 to 3 ms for 200 candidates; 11 to 27 ms over every row band | Decision |
| Line segment detector (von Gioi et al. 2010) | Straight runs of pixels with one gradient angle, validated against chance | A better source for the occluder's edge than our row-by-row step fit | Segments under about 10 px; curves split | 11 to 20 ms | Decision |
| Paired sides at the row's width (inference; precedent in the stroke width transform, Epshtein et al. 2010) | Two opposite side edges at the spacing the row predicts | Direct use of the geometry. Gives x and width from gradients in place of the mask | A hidden side; a table edge right behind the barrel | 3 to 4 ms | Decision |

**What depends on the light.** A fixed-threshold edge map changes with exposure and contrast, and so does everything fitted to it. Steger says of binarized edges that they make recognition "invariant only against a narrow range of illumination changes". Cross-correlation removes gain and offset only. Direction scores remove more, but they need a noise floor, since under it directions are random. A gray gradient also vanishes when barrel and table are equally bright, so the stripe borders should be read in the log ratio channel the contrast stage already uses. A white-balance gain adds a constant to that channel, and a gradient removes a constant (inference).

**What the robot teams did once color coding went away.** B-Human matched the ball's expected contour in a contrast-normalized Sobel image and still reported that "several false positives per game cannot be avoided". HTWK used gradients just above and below the field border and 14 features "independent of color and brightness". Berlin United worked on oriented brightness jumps along scan lines. By 2017 most of them ended with a learned classifier, which this project excludes.

## 3. Classic learned detectors (part 2)

| Method | Assumes | With two known colors and known geometry | Examples needed | Fails when | Cost | Image or decision |
|---|---|---|---|---|---|---|
| Histograms of oriented gradients plus a linear classifier, HOG (Dalal & Triggs 2005) | Shape shows as local edge directions in a fixed window; contrast normalized per block | As a verifier: the geometry gives the box, the box is resized to one fixed patch, one template per barrel kind | 1239 people in the paper; a template saturates near 100 (Zhu et al. 2012); about 1000 for a ball verifier (UT Austin Villa 2017) | Edges vanish in glare, blur or dark noise; a shadow edge adds false gradients; a new venue | 3 ms for 10 boxes, 10 ms for 30 (numpy); 115 to 250 ms as a sliding window with one scale per row; 2 s with a full pyramid | Decision |
| The same trained on all sub-windows, dlib (King 2015) | As above | Not installed | 112 images in the paper; the "18 faces" claim is from the library's example, not the paper | As above; boxes smaller than the window cannot be learned | Not measured | Decision |
| Channel features (Dollár et al. 2009, 2014) | Rectangle sums over color and gradient channels, picked by boosting | The natural feature for a two-colored object | 113 to 370 traffic signs per class (Mathias et al. 2013) | The color channels are raw, so a warm lamp moves them; worse at night; 2048 small trees to explain | 41 ms for the channels (numpy) | Decision |
| Haar cascade (Viola & Jones 2001; Lienhart & Maydt 2002) | A fixed gray pattern of bright and dark rectangles | Poor: gray only, the two colors are lost | 4916 faces; 1100 balls | Backlight; clutter; few positives. Training tools disabled since OpenCV 4.0 | Class missing here | Decision |
| Local binary pattern cascade, LBP (Ojala et al. 2002; Liao et al. 2007) | The local order of gray values is stable | As Haar | 2728 balls (SPQR 2017) | Noise in flat regions; shadows and highlights; "faster, but less accurate" than Haar | Class missing here | Decision |
| One-example templates (Malisiewicz et al. 2011; Hariharan et al. 2012) | One positive against very many negatives defines a template | One closed-form template from the mean barrel: inverse background covariance times (barrel mean minus background mean) | One positive; no hard-negative rounds for the closed form | Each template is narrow | As HOG | Decision |

**What normalization removes, with evidence.** Dalal and Triggs tested it: dropping block normalization cost 27 %; gamma and color space moved the result by 1 to 2 %. So gain and offset are handled. Nothing in these features corrects a color cast, glare, a shadow edge across the object or noise. The clearest measurement is from faces: local binary patterns scored 44 % on the hardest lighting subset of Extended Yale-B and 87.5 % only after extra preprocessing (Tan & Triggs 2007). No source tested any of these detectors under colored light, glare or JPEG artifacts.

**The over-fitting evidence is about places, not counts.** UT Austin Villa trained a linear HOG verifier at one venue and tested at another: accuracy fell from 0.893 to 0.595, recall from 0.655 to 0.325. Traffic-sign detectors fell from 92 to 100 % to 76 to 91 % across two countries' datasets. Torralba and Efros saw 53 % fall to 27 % across datasets. Their conclusion in each case was to retrain on site. **Is 537 instances at 10 places enough?** The count is enough for a linear verifier by every number found. The 10 places are the limit, and the gap between within-place and held-out-place scores is the thing to measure first.

**Explainability.** A linear template on HOG is one weight per cell and direction and can be drawn as a picture: gradient, histogram, normalize, weighted sum, threshold. A cascade is thousands of tests chosen by boosting. Used as a verifier on a geometry-normalized patch, the problem is also far easier than sliding-window detection, and that is how NimbRo (2015 to 2017) and UT Austin Villa used it.

## 4. Shape as a verifier after the color step (part 3)

| Check | Assumes | With two known colors and known geometry | Should reject (expected, not measured) | Fails when | Cost per box | Depends on |
|---|---|---|---|---|---|---|
| A. Outline support by gradient direction, per part (Steger 2002; Lowe 1987; B-Human 2016) | The outline is known from the row; edges above the noise | Project sides, base arc, top edge and the two stripe borders; score each part | A band with no barrel, hand, figure, floor edge, laptop edge. Not a tin or box of barrel size | Table as bright as the barrel; a shared side between touching barrels; dim noise; a box off by more than the search | 0.03 ms; 2.3 ms with a ±3 px search; gradient maps 1.6 ms per frame | Direction only |
| B. Chamfer distance of the outline (Borgefors 1988) | A clean edge map | Mean distance from outline points to the nearest edge | As A, weaker | Clutter scores well anywhere; occlusion scores badly | 0.03 ms; maps 5 ms per frame | An edge threshold |
| C. Side pair at the predicted width (Epshtein et al. 2010; Haddon & Forsyth 1998) | Two side edges of opposite sign | Column sums of the left-right gradient over the body rows | Hand, figure, band alone, a lying tube, long edges | Half-hidden or touching barrels; a jar or tin of barrel width passes | 0.005 ms | Relative |
| D. Stripe layout on the photo (rUNSWift 2003 and CMPack-02 beacons; GermanTeam 2004) | The stripe at a fixed fraction of the height; the same color above and below | Two borders of opposite sign in the log ratio channel at the predicted rows; upper and lower body agree; the stripe ends at the sides | Tin (no border pair), package (wrong sign or size), tall label | Glare on the stripe; a hidden lower body | 0.01 to 0.03 ms (estimate) | Relative color |
| E. Surround and continuation (B-Human 2013; CMPack-02; Alexe et al. 2012; Zitnick & Dollár 2014) | A barrel stands alone and its outline closes | Is the ring outside the box the inside's color? Do the side edges run on past the top or base? Do long edges cross the border? | Jar (neck), tube, laptop edge, floor edge, hand with its arm | A barrel behind or beside a barrel; shadows | 0.001 to 0.008 ms | Relative |
| F. Mirror symmetry (Zielke et al. 1992) | Object and light roughly symmetric | Even against odd energy of each row about the box's axis | Hand, figure, an angled package | Side light, glare, a half-hidden barrel | 0.012 ms | Relative |
| G. Lid ellipse fit | Lid edge points; a lid big enough | Close-ups only | A jar neck, a box top | Lid under about 3 px tall | 0.017 ms | An edge threshold |
| H. Mask descriptors: Hu moments, convexity defects, Fourier descriptors (Hu 1962; Zahn & Roskies 1972) | A clean mask | Compare with a barrel silhouette | Little that is new | A ragged mask, our own result | 0.023 ms | The color step |
| I. Shading across the body (Haddon & Forsyth 1998) | One main light, a matte surface | Brightness across the body is smooth with one peak | A flat label or package | Two lamps, glare, the stripe, noise | 0.005 ms (estimate) | Relative brightness |
| J. One soft score from several checks (Menashe et al. 2013; CMPack-02; Kittler et al. 1998) | The spread of each number is known for barrels | A sum of clipped log-likelihood ratios, or a Gaussian fitness, with one threshold | What its parts reject, with fewer flips | Correlated checks; too few traps | 0.001 ms | Nothing new |

All rows change the decision only.

**The closest thing to a barrel in the literature is the four-legged league's beacon,** two colored sections stacked on a post. rUNSWift 2003 checked equal size of the two parts, one straight above the other within 30 degrees, solidity ("beacon blobs are much more solid than noise of the same colour", our speckle check), proportions and height above the ground. It removed its "green around the beacon" check because the beacon's own shadow made it discard real beacons. That is a warning for check E. Those checks ran on blobs, as ours run on the mask. The new step would be the same layout checks on the photo.

**A fixed threshold on "how much of the outline is supported" is the wrong test in clutter.** Grimson and Huttenlocher (1991) argue the threshold must depend on how likely chance matches are. Translated here (inference): compare the outline's score with decoy outlines in the same patch, at 0.7 and 1.4 times the width or shifted half a width. That is a relative test with no edge threshold, in the spirit of the first report.

**A caution from the same sources.** Steger's sign-free score reads about 0.64 on pure noise, so each part should use a signed score where the sign is known (the stripe borders) and the absolute value of the part's sum where it is not (the outer edges). And Menashe et al. replaced chained cut-offs by one soft score and found it only "comparable in effectiveness", so a soft score is no promise of less flicker.

**Our trap sample is small.** The 2026-11-27 study logged 24 boxes off a barrel: 12 on the jar, 4 on the tin, 2 on the figure, mostly at one place. The usual rule of about ten examples of the rarer class per fitted number would want 50 to 100. So spreads should come from the barrels, of which there are hundreds, and the threshold from candidates on empty frames. Zero accepts on n clean frames only bounds the rate near 3 / n.

## 5. Can the camera's exposure and white balance be locked? (part 4)

**No, in everything public.**

| Where | What it shows |
|---|---|
| `aim_fsm` (checked here) | No exposure, gain or white-balance setting anywhere. It uses `get_camera_image`, `tag_detection` and the LEDs |
| The vendor library, the checkout beside this repo (checked here) | The image socket takes one binary byte: 1 starts the stream, 0 stops it. No resolution, quality or exposure parameter. 42 named commands, none for the camera. The status message carries no exposure or gain read-back |
| VEX's AIM Python and WebSocket pages; the VEXcode AIM color utility | Hue and saturation ranges for the vendor's color signatures. No camera control |
| VEX's older sensors | The V5 Vision Sensor had brightness, exposure and white-balance calls. The V5 AI Vision Sensor has one, a "start auto white balance" call, and VEX's troubleshooting article says its white balance "activates each time the device is powered on" |
| Dave's issues 15, 16 and 19 on VEX's library repository (16 and 19 checked here) | Issue 15, "camera image color is inconsistent" across robots: no answer. In 16 a VEX collaborator on the repository speaks of "a very low light situation causing the camera gain to be high". In 19: "I don't think there's much we can do about it", and the talk moves to a Slack channel |
| Hardware | Sensor and processor not found. The FCC filing exists but its internal photos were refused |

Two leads are open as questions only. The firmware answers `cmd_unknown` to names it does not know, so hidden commands could exist; guessing them blind against closed firmware is not something to do without VEX or Dave. And white balance may be set once at power-on, as on the V5 sensor. That would fit our own measurement that the camera "does NOT fully auto-WB" (mean blue 134 to 73 under warm light). It is unproven and takes ten minutes to test.

**What RoboCup teams gained from fixed settings, and what it cost.**

- AIBO teams, B-Human indoors and the Small Size League's shared vision fixed white balance, gain and exposure. The gain: the color table stays valid, less motion blur, a stable frame rate. B-Human: auto white balance "should always be disabled since a change in the white balance can change the color and mess up the color calibration. On the other hand, a real change in the color temperature of the environment will have the same result."
- The cost was calibration per venue, per field, sometimes per time of day. rUNSWift 2005 fixed a fast shutter and dimmed the room: ball, beacon and goal detection went from 100 / 80 / 100 % to 0 / 0 / 0 %. A fixed camera is only as good as the light it was fixed for.
- When the league moved to window light (2016 to 2017), the strong teams went back. B-Human kept auto exposure and steered its metering with a table of weights; white balance stayed one-shot, then frozen. rUNSWift dropped color tables for thresholds against the local average, turned auto exposure on, and no longer calibrated by hand. Its stated cost: "the loss of colour information".
- The closest case is CAMBADA (Neves, Trifan, Cunha 2014): a white and a black patch on the robot's body, always in view, drive the camera settings and converge in under 100 frames. The measuring half needs no camera control.

So fixing the camera was a means to keep a fixed color table valid. Teams that could not fix the light stopped relying on a fixed table, which is where the stripe by contrast already is.

**Workarounds that need no camera control.**

| Method | Assumes | Here | Fails when | Cost | Image or decision |
|---|---|---|---|---|---|
| Wait for the exposure to settle | The loop converges in a known time | Good: the robot is stopped. Our settle time is not measured. For scale, the Raspberry Pi camera manual waits 2 s in ordinary light and 30 s in low light | The light keeps changing | 1 to 3 s per stop (estimate) | Decision |
| Detect that the exposure is still moving, from frame means | On a still robot a change of mean brightness means the camera is adjusting | Good. The Dutch Aibo Team took the median of a 10 × 10 pixel grid, averaged over 5 frames | A moving object changes the mean too; then waiting is right anyway | About 100 pixels per frame | Decision |
| Flood the scene with the robot's LEDs | The LED light reaches the barrel and beats the room light up close | Unknown. Six color LEDs sit around the body; none is documented as a headlight | Far barrels; glare; the exposure reacts, so it needs the settle wait | Battery | The scene, so the image |
| A gray or white card, or a patch on the robot, in view | Card and barrels get the same light | CAMBADA's idea. Whether any part of the robot is in our frame is not checked | A card in shadow; a card out of view | One patch mean per frame | Decision, or a correction |
| The table as the reference | The table is neutral or its color is known | Gray world, already measured here | Colored or glossy tables | One region mean | Decision, or a correction |
| Power on under the working light | White balance is set once at power-on | Free if true | White balance is continuous | One restart per place | The image |
| Exposure bracketing, a software exposure loop | The exposure can be commanded | Not possible | Not applicable | Not applicable | The image |

## 6. Averaging frames on a stopped camera (part 5)

| Method | Assumes | Here | Fails when | Cost, plus the wait | Image or decision |
|---|---|---|---|---|---|
| One frame (today) | Nothing | The baseline | A pixel near a threshold is a coin flip | 0 | Neither |
| Mean of N frames in R, G, B (EMVA 1288; Healey & Kondepudy 1994) | Scene, camera and exposure still; noise independent between frames | The main candidate, N = 4 | Motion leaves ghosts; exposure drift; repeated frames | 0.6 / 1.1 / 2.4 ms for 4 / 8 / 16 frames; the wait is 3 / 7 / 15 frame times | Image |
| Median, trimmed mean, sigma clipping (the astronomy stacking literature) | As the mean, but a few frames may be wrong | When a hand may cross. Dropping the lowest and highest of 4 acts like a mean of 3.3 | Too few frames to out-vote the bad one | 0.2 to 3 ms with the right code (`np.median` takes 34 to 103 ms) | Image |
| Running average with weight alpha | As the mean; old frames still valid | No buffer, but it must restart at every stop, and then it is no better than a plain mean | Frames from before the stop leak in. The lag that got box smoothing dropped | 0.1 ms per frame | Image |
| A stillness check with a fall back to one frame (Hasinoff et al. 2016) | Motion shows as a frame difference | The guard in front of any average | Slow drift under the limit | 0.1 to 3 ms | Guard |
| A vote per pixel over the masks | Masks are independent tries | Changes no pixel | A pixel just on the wrong side loses every vote | 3.5 to 6 ms | Decision |
| A vote over boxes, the tracker today | Detections are independent | In use, 3 of 4 | A barrel that is marginal in every frame | The detector N times | Decision |
| The mean of a soft score, such as the log ratio channel | The score is near-linear in the pixel values | Feeds the contrast stage only and leaves the frames alone | As the mean | 5 to 20 ms | Decision |
| Pick the settled frame | One frame is better than the rest | Skip frames while the exposure moves | All frames equally noisy | Under 1 ms | Selects |
| Blur inside one frame (Tomasi & Manduchi 1998) | Neighbours share the true value | For comparison only | A 5 × 5 blur reaches 2 px into a 7 px stripe from each side | 0.1 to 2.5 ms, no wait | Image |
| Non-local means, one or several frames | Self-similar patches | Too slow | Not applicable | 0.6 to 1.7 s | Image |

**What averaging does and does not do.** It cuts the random part of the noise by the square root of N: four frames halve it. It leaves the fixed part: fixed-pattern noise, the JPEG and demosaic structure, lens shading, any color bias. The fixed part is the same in every frame, so it biases the answer but does not make it flicker. Averaging attacks flicker and noise near thresholds. It does nothing for a wrong color.

**These frames are not raw sensor data.** After the camera's tone curve, sharpening and JPEG, noise is no longer the simple sensor model. Nam et al. (2016) averaged 500 JPEG frames per scene and found the noise becomes correlated across channels and depends on the content of the 8 × 8 block. Liu et al. (2008) show it becomes correlated between neighbouring pixels. The dataset builders who average many frames still had to remove frames with a brightness jump, align brightness and correct drift, even on a tripod (Plötz & Roth 2017; Abdelhamed et al. 2018). On a synthetic JPEG test the gain against the true scene ended at 4 to 8 frames, while the frame-to-frame part, the one that causes flicker, kept falling.

**Average the picture or the decision?** For an item whose true value sits d noise-widths inside a threshold, the chance it passes:

| d | one frame | mean of 4 | mean of 8 | vote 3 of 5 | vote 3 of 4 |
|---|---|---|---|---|---|
| 0.25 | 0.60 | 0.69 | 0.76 | 0.68 | 0.47 |
| 0.5 | 0.69 | 0.84 | 0.92 | 0.83 | 0.64 |
| 1.0 | 0.84 | 0.98 | 1.00 | 0.97 | 0.88 |

Averaging first is the most stable, which matches the general result that averaging scores beats voting (Kittler et al. 1998). The table also says something about today's tracker: 3 of 4 is harder to pass than a single frame for a marginal barrel. That is good against false boxes and bad for weak barrels. Voting's real advantage is that a frame with a hand in it costs one vote and leaves no ghost.

**Never average hue.** Hue is an angle, and orange sits at the wrap. It is also the noisiest quantity at low brightness and saturation (Gevers & Stokman 2004). Average R, G and B and convert once. In a simulated dim orange pixel the gate passed 69 % of single frames, 84 % and 91 % after averaging R, G, B over 4 and 8 frames, and only 59 % and 39 % when hue and saturation were averaged directly.

**Four things could break it here, all unknown.** The exposure may still be moving. Frames may repeat over WiFi. Lamp bands from mains flicker may stand still between frames, in which case averaging does not remove them. The camera may already blend frames, in which case they are not independent. And the wait depends on the stream's real rate, which is the open `camview.measure_rate(robot)` check: four frames are about 270 ms at 15 frames a second and about 670 ms at the 6 a second of our recordings.

**A point for the judge (inference).** Our simulated photo noise is independent from pixel to pixel. Real JPEG noise is correlated between neighbours (+0.70 in the synthetic test). Independent noise averages away inside a band mean much faster than correlated noise does. So the simulator may misstate how much a real re-shot moves a stripe reading, in either direction, and the margins of 2026-12-01 rest on it. A real burst settles this.

## 7. The shortlist: five experiments

Every one follows the house rules: train frames only, a measuring table before any judged run, the plan written before running, fitted numbers judged leave one place out with `tools/judge.py`, then `tools/report.py --gate`, no box on a clean empty frame, Dave's frames untouched. Ranks 2 and 3 share their measuring script. Rank 1 changes the picture the detector sees and falls under the image-correction rule of 2026-12-02; ranks 2 to 5 change no pixel.

**1. A burst audit on the recordings we own, then a guarded mean of four frames.** We found on 2026-12-01 that "the photo itself is the biggest noise", with a simulator, and nobody has measured the camera's real frame-to-frame noise. *Measure first, with no new data:* on the still recordings on the laptop (the static campus clip, the wood and black-table clips, and the hand clip for the exposure's reaction): whether consecutive frames are identical; each channel's mean per frame, and after the hand leaves how many frames pass until it is steady; the per-pixel spread over time by brightness and channel, after removing the frame means; how much a pixel's deviation agrees with its neighbour's and with the next frame's; and today's detector on every frame of the still clips, counting barrels that come and go. Compare that count with what the simulator predicts from one of those frames. *Then, if the noise is mostly independent between frames:* after a stop take four distinct frames. If a channel mean moves more than the limit just measured, or a region's range is far above the noise, use the newest frame alone. Otherwise average R, G and B as floats, convert once, and run the unchanged pipeline once. A second arm changes no pixel: the mean of the log ratio channel, fed to stage 11 only. Compare both with the box vote the tracker already does. *Hypothesis:* the random noise halves, so about half of the barrels that flicker under noise stop flickering, the count found does not drop, and dim frames gain a little. *Stop if:* frames repeat, or are already correlated in time, or the exposure never settles, or flicker on the real clips does not fall by more than the margin. *Two limits to state in the plan.* The recordings are about 6 frames a second, so they cannot show whether lamp bands move between consecutive frames; a 30-frame burst at the robot would. And the 261 train frames are single photos, so found per placement cannot be judged on real bursts: the judged run is flicker on the clips plus the noise seeds at half sigma, until there are bursts for the train conditions, which is a data decision. Sources: EMVA 1288; Healey & Kondepudy 1994; Nam et al. 2016; Abdelhamed et al. 2018; Hasinoff et al. 2016; Kittler et al. 1998; Gevers & Stokman 2004.

**2. Outline support per part, from the photo's edge directions.** Every shape check so far read the mask, and the mask is ragged. The photo's gradients are not. *Measure first (an edge census):* for every boxed train barrel, draw the outline its row predicts from the real profile: the two bulged sides, the top edge, the base arc and the two stripe borders. For each part take the mean agreement between the outline's normal and the photo's gradient direction, with pixels under a noise floor counted as zero. Use the gray picture for the outer parts, with the absolute value of each part's sum, since the table's brightness is unknown. Use the log ratio channel for the stripe borders, signed, since the order of the colors is known per barrel kind. Do the same for three decoy outlines (0.7 and 1.4 times the width, and shifted half a width), for the logged traps, and for stage 11 candidates on empty frames. One table by light, distance band and occlusion. *Then:* a soft rule that wants the stripe pair plus at least one side clearly above the decoys, and rejects only when both sides and the base are at decoy level. Apply it first to the boxes that looser proposers add (the wider windows in patches, stage 11 on half-hidden barrels, which is R4's open problem), not to today's boxes. *Hypothesis:* a band with no barrel around it, the hand, the figure and long floor or laptop edges separate from barrels, so the looser proposers keep their gains without their clutter boxes. A jar or tin of barrel width will pass; that is rank 3. *Stop if:* the barrels the color step loses also show under about 40 % support on every part (then edges cannot see them either), or barrels under about 20 px wide score like noise, or half-hidden and touching barrels overlap the traps. Sources: Steger 2002; Chen, Belhumeur, Jacobs 2000; B-Human 2016 and 2017; Lowe 1987; Grimson & Huttenlocher 1991; Shotton et al. 2008.

**3. What is around and inside the box.** Two measurements from the same script as rank 2, aimed at the traps an outline cannot reject. *Measure first, the outline running on:* the strength of the side edges in strips above the predicted top and below the base; whether a top edge exists at the predicted row; the ring's color against the inside in the log ratio channel; long edges that cross the border. Split by barrels alone, barrels in front of or beside barrels, and traps. *Measure first, the stripe layout on the photo:* the sign and strength of both stripe borders; stripe height over the side pair's width; whether the body above and below the stripe agree; whether the stripe reaches both sides. *Then:* reject when the sides run on above the top and no top edge is found, unless another accepted box sits there; and one layout score. If ranks 2 and 3 both hold, combine their numbers into one soft score and count flips under the noise seeds, since R2 is turning hard switches into gradual ones. *Hypothesis:* the jar (it has a neck), the tube and a hand with its arm fall to the first; the tin, the package and tall labels fall to the second, including shapes the two mask checks would pass. *Stop if:* barrels in rows or against furniture are lost (rUNSWift removed its surround check for a like reason), or the two mask checks of 2026-11-27 already remove every logged trap this removes. *Limit:* 24 logged trap boxes, mostly one jar at one place, is a thin held-out test. The planned gray-table shoot with the tin and the jar (`DATA.md`, S1) is what would test it properly. Sources: rUNSWift 2003; CMPack-02; GermanTeam 2004; B-Human 2013; Alexe, Deselaers, Ferrari 2012; Zitnick & Dollár 2014; Menashe et al. 2013.

**4. The camera: one short robot session, a settle gate, and four questions for VEX.** Nothing can be locked, so measure what the camera does on its own. *At the robot, three measurements, no dataset:* (a) Is white balance set at power-on? Under the warm lamp with white paper in view, save frames with the robot already on; power-cycle it under the same lamp; save again. If the paper's red-to-blue ratio moves clearly toward neutral, "power on under the working light" goes into the runbook. (b) Settle time: record with `tm rec` while a hand enters and leaves and while the lamp is stepped, and count frames until the mean gray stays within 3 % of its final value. The hand clip of rank 1 gives a first number without the robot. (c) The LEDs: in a dim place, a barrel at 15 cm and at 40 cm, LEDs white against off, after settling. *Then:* a settle gate in the live path, decision only: while the grid-median brightness or the red-to-blue ratio of the last five frames is still moving, keep the previous boxes and do not detect. It joins R2 and comes before any averaging. *Ask VEX, through Dave:* is there any command to lock or trigger exposure or white balance, or can one be added; when does white balance run on AIM; which sensor, and what does the exposure meter; is the JPEG stream what the on-board model sees. And ask Dave whether issue 15 was answered on Slack, since cameras that differ between robots would need a per-robot color fit whatever VEX says. *Hypothesis:* some of the frames that fail in the live view were taken while the exposure was moving, and the gate removes those at no cost in noise. *Stop if:* each measurement has its own: the ratio does not move after the power cycle; the exposure is steady within a frame or two; the barrel's mean changes less than the frame noise with the LEDs on. Sources: the vendor library and VEX's pages (part 4); Neves, Trifan, Cunha 2014; B-Human 2016 to 2019; rUNSWift 2018; Dutch Aibo Team 2005.

**5. A linear template on edge-direction histograms as a verifier, with learning curves.** The learned version of ranks 2 and 3, and the cheapest way to answer "are we over-fitting to the train places" with our own data. *Measure first:* per held-out place, how many wrong boxes there are to veto. That is the most a verifier can win, because it cannot add a barrel. *Then:* cut each box with a margin, resize it to 40 × 40, compute HOG with 4-pixel cells in numpy. Start with the closed-form template of Hariharan et al. (mean barrel minus mean background, times the inverse background covariance): no solver, and the weights can be drawn as a picture. Positives: the labelled train boxes and their mirrors. Negatives: a loose proposer's boxes on empty and clutter frames, plus random boxes of the size their row predicts. Judge leave one place out and also leave one light out. Then draw two learning curves: the held-out score against the number of instances (50, 100, 200, 400) and against the number of places (3, 5, 7, 9). *Hypothesis:* the instance curve is flat and the place curve still rises. If so, more frames at the same places will not help and new places will, which is worth knowing whatever becomes of the verifier. *Stop if:* the held-out place score is far below the within-place score, as at UT Austin Villa, or any place loses true boxes beyond the margin. *A decision before building:* today the detector's only fitted numbers are two color ranges. A learned weight picture is explainable, but it is a new kind of part, so it needs Tanush's and Dave's yes first. Sources: Dalal & Triggs 2005; Hariharan, Malik, Ramanan 2012; Zhu et al. 2012; Menashe et al. 2017; Farazi, Allgeuer, Behnke 2015; Torralba & Efros 2011.

## 8. Runner-ups, and what not to spend time on

**Runner-ups.**

- **Paired sides for the box's x and width.** Set a partly seen stripe's box from the two strongest opposite side edges at the row's spacing, in place of the mask-based outline rules. 36 of the 60 flickering barrels flicker because the box jumps between rules; edges read from gradients may be steadier (inference). Measure the x error against the labels first.
- **A per-row template search as a second proposer.** Slide the outline over each row band (11 to 27 ms for the direction score; 115 to 250 ms for a learned template). It is the only idea here that could find a barrel with no color evidence. Only after rank 2's census shows edges survive where color fails.
- **The occluder's edge from the line segment detector,** in place of the row-by-row step fit. The present rule gained +1.3, so expect little.
- **A mean of 8 frames with a lower brightness floor,** for the dark ottoman. It pairs with rank 4 of the first report (weighted evidence for dim light) and should be run with it.
- **Mirror symmetry and the shading profile** as weak extra terms in a soft score.
- **A warm and a dim color range set chosen from a reference region,** as the Dutch Aibo Team switched tables. It belongs to the "pick among fixed windows per frame" family that failed leave one place out here twice.

**Not recommended.**

- **Fitting an ellipse to the lid,** circle Hough and radial symmetry: the lid is 1 to 4 px tall beyond close-ups.
- **The generalized Hough transform and plain chamfer matching:** the first needs edge directions more exact than 25 px objects give; the second matches everything in clutter.
- **A gray cross-correlation template:** it contains table pixels, so it is fitted to the tables it was cut from.
- **Fixed-threshold Canny on the gray picture as the edge source:** it fails where the color step fails, on low contrast.
- **Hu moments and Fourier descriptors on the mask:** a tin's silhouette is close to a barrel's, and the mask is ragged.
- **Haar and local binary pattern cascades:** gray only, thousands of positives in every report found, tools gone from OpenCV, thousands of tests to explain.
- **Non-local means denoising** (0.6 to 1.7 s per frame), **exposure bracketing** (the exposure cannot be commanded), and **guessing hidden firmware commands**.

## 9. What was not verified

- **Nothing ran on project frames.** Every "should reject the jar" is an expectation. Every cost is from synthetic frames, and one agent timed on a heavily loaded machine.
- **The outline sizes are inferences.** The lid and bulge numbers come from the tape measurements in `constraints.md` and the provisional camera fit. The side profile's exact curve is not measured.
- **The camera.** The sensor and processor were not found. Whether AIM's white balance is one-shot or continuous is unknown. The firmware was not inspected and no command was sent. Whether any part of the robot is visible in the frame was not checked. Part 4 cites the runbook for a settle time of "about three seconds"; I did not find that sentence in the project's docs, so the settle time counts as unmeasured. The VEX function lists for the V5 sensors were read from page summaries.
- **Averaging.** This camera's JPEG quality, sharpening, any built-in frame blending and the true frame rate are unknown. The lamp-band arithmetic and "averaging removes JPEG artifacts only as far as the input noise varies" are inferences with a synthetic test, not sourced. No RoboCup report was found that averages frames; that is not proof none exists.
- **Papers read only as abstract or not opened:** Huttenlocher & Ullman 1990; Grimson & Huttenlocher 1991; Borgefors 1988 (two pages); Kimme, Ballard, Sklansky 1975; the EDCircles and EDLines papers; Ballard 1981 (in fragments); Khan et al. 2012; Tan & Triggs 2010 (the 2007 version was read); Treptow & Zell 2004; Poplin 2006; Mertens et al. 2007; Hanbury 2003; Mardia & Jupp; Buades et al. 2005; Mayer, Utz, Kraetzschmar 2003. Several team reports (Nao Devils, NUbots, Northern Bites, Tech United, UT Austin Villa 2003) were not read. Each part's reference list marks every entry as read, abstract or not opened.
- **Gaps in the literature itself.** No classic paper was found that verifies a standing cylinder by its projected outline on a known ground plane. No source measures HOG, Haar or local binary pattern detectors under colored light, glare or JPEG artifacts. No classic-vision paper was found comparing early and late fusion over frames for color segmentation.

## 10. Key references

Edges, outlines, templates
- Canny (1986). A computational approach to edge detection. IEEE PAMI 8(6). https://www.andrew.cmu.edu/course/42-731/handouts/canny1986.pdf
- Fitzgibbon, Pilu, Fisher (1999). Direct least square fitting of ellipses. IEEE PAMI 21(5). https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ellipse-pami.pdf
- Jia, Fan, Luo, Song, Qiu (2017). A fast ellipse detector using projective invariant pruning. IEEE TIP. https://arxiv.org/pdf/1608.07470
- Duda, Hart (1972). Use of the Hough transformation to detect lines and curves in pictures. CACM 15(1). https://www.cse.unr.edu/~bebis/CS474/Handouts/HoughTransformPaper.pdf
- Ballard (1981). Generalizing the Hough transform to detect arbitrary shapes. Pattern Recognition 13(2). https://www.cs.utexas.edu/~dana/HoughT.pdf
- Barrow, Tenenbaum, Bolles, Wolf (1977). Parametric correspondence and chamfer matching. IJCAI. https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/classes/cs294_people_places_things/2004sp/cs294/chamfer77.pdf
- Gavrila, Philomin (1999). Real-time object detection for "smart" vehicles. ICCV. https://www.cs.berkeley.edu/~malik/cs294/gavrila99.pdf
- Liu, Tuzel, Veeraraghavan, Chellappa (2010). Fast directional chamfer matching. CVPR. https://www.merl.com/publications/docs/TR2010-045.pdf
- Shotton, Blake, Cipolla (2008). Multi-scale categorical object recognition using contour fragments. IEEE PAMI 30(7). https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/pami07.pdf
- Steger (2002). Occlusion, clutter, and illumination invariant object recognition. ISPRS Archives XXXIV-3A. https://www.isprs.org/proceedings/XXXIV/part3/papers/paper006.pdf
- Chen, Belhumeur, Jacobs (2000). In search of illumination invariants. CVPR. https://www.cs.columbia.edu/~belhumeur/conference/invariants-cvpr00.pdf
- von Gioi, Jakubowicz, Morel, Randall (2012). LSD: a line segment detector. Image Processing On Line. https://www.ipol.im/pub/art/2012/gjmr-lsd/article.pdf
- Lewis (1995). Fast normalized cross-correlation. http://scribblethink.org/Work/nvisionInterface/nip.pdf

Learned detectors
- Dalal, Triggs (2005). Histograms of oriented gradients for human detection. CVPR. https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf
- Dollár, Tu, Perona, Belongie (2009). Integral channel features. BMVC. https://pdollar.github.io/files/papers/DollarBMVC09ChnFtrs.pdf
- Mathias, Timofte, Benenson, Van Gool (2013). Traffic sign recognition: how far are we from the solution? IJCNN. https://rodrigob.github.io/documents/2013_ijcnn_traffic_signs.pdf
- Viola, Jones (2004). Robust real-time face detection. IJCV 57(2). https://www.face-rec.org/algorithms/Boosting-Ensemble/16981346.pdf
- Tan, Triggs (2007). Enhanced local texture feature sets for face recognition under difficult lighting conditions. AMFG, LNCS 4778.
- Hariharan, Malik, Ramanan (2012). Discriminative decorrelation for clustering and classification. ECCV. https://www.cs.cmu.edu/~deva/papers/who.pdf
- Zhu, Vondrick, Ramanan, Fowlkes (2012). Do we need more training data or better models for object detection? BMVC. https://www.ics.uci.edu/~fowlkes/papers/zvrf-bmvc12.pdf
- King (2015). Max-margin object detection. https://arxiv.org/abs/1502.00046
- Torralba, Efros (2011). Unbiased look at dataset bias. CVPR. https://people.csail.mit.edu/torralba/publications/datasets_cvpr11.pdf
- Menashe, Kelle, Genter, Hanna, Liebman, Narvekar, Zhang, Stone (2017). Fast and precise black and white ball detection for RoboCup soccer. https://www.cs.utexas.edu/~AustinVilla/papers/LNAI17-jmenashe.pdf
- Farazi, Allgeuer, Behnke (2015). A monocular vision system for playing soccer in low color information environments. https://arxiv.org/abs/1809.11078

Verification
- Lowe (1987). Three-dimensional object recognition from single two-dimensional images. Artificial Intelligence 31(3). https://www.cs.ubc.ca/~lowe/papers/aij87.pdf
- Grimson, Huttenlocher (1991). On the verification of hypothesized matches in model-based recognition. IEEE PAMI 13(12). Memo: https://dspace.mit.edu/handle/1721.1/6028
- Hoiem, Efros, Hebert (2006). Putting objects in perspective. CVPR. https://www.cs.princeton.edu/courses/archive/fall07/cos597B/papers/hoiem-objects-perspective.pdf
- Chen, Chung, Edwards, Wong (2003). Rise of the AIBOs III (rUNSWift report). https://cgi.cse.unsw.edu.au/~robocup/2003site/report2003.pdf
- Veloso, Lenser, Vail, Roth, Stroupe, Chernova (2002). CMPack-02: CMU's legged robot soccer team. https://www.cs.utexas.edu/~pstone/Courses/395Tfall05/readings/cmu_teamdesc.pdf
- Röfer et al. (2004). GermanTeam RoboCup 2004. https://www.informatik.uni-bremen.de/kogrob/papers/GT2004.pdf
- Röfer et al. (2013). B-Human team report and code release 2013. https://b-human.de/downloads/publications/2013/CodeRelease2013.pdf
- Röfer et al. (2016). B-Human 2016: robust approaches for perception and state estimation under more natural conditions. https://www.informatik.uni-bremen.de/kogrob/papers/RC-Roefer-etal-16.pdf
- Menashe, Barrett, Genter, Stone (2013). UT Austin Villa 2013: advances in vision, kinematics, and strategy. https://www.cs.utexas.edu/~AustinVilla/papers/HUMANOIDS13-menashe.pdf
- Epshtein, Ofek, Wexler (2010). Detecting text in natural scenes with stroke width transform. CVPR. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/201020CVPR20TextDetection.pdf
- Zielke, Brauckmann, von Seelen (1992). Intensity and edge-based symmetry detection applied to car-following. ECCV. https://rd.springer.com/content/pdf/10.1007/3-540-55426-2_100.pdf
- Alexe, Deselaers, Ferrari (2012). Measuring the objectness of image windows. IEEE PAMI. https://calvin-vision.net/wp-content/uploads/Publications/alexe12pami.pdf
- Zitnick, Dollár (2014). Edge boxes: locating object proposals from edges. ECCV. https://pdollar.github.io/files/papers/ZitnickDollarECCV14edgeBoxes.pdf

The camera
- VEX. AIM Python API, AI Vision. https://api.vex.com/aim/home/python/AI_Vision.html
- VEX. AIM WebSocket differences. https://api.vex.com/aim/home/websocket/websocket_api/api_differences.html
- VEX-Robotics/AIM_Websocket_Library, and its issues 15, 16 and 19. https://github.com/VEX-Robotics/AIM_Websocket_Library
- VEX KB. Troubleshooting the AI Vision Sensor with VEX V5. https://kb.vex.com/hc/en-us/articles/31349473074708
- Neves, Trifan, Cunha (2014). Self-calibration of colormetric parameters in vision systems for autonomous soccer robots. RoboCup 2013, LNAI 8371. https://sweet.ua.pt/an/publications/2014d.pdf
- Röfer et al. B-Human team reports and code releases 2016 to 2019. https://b-human.de/downloads/publications/2018/CodeRelease2018.pdf and https://b-human.de/downloads/publications/2019/CodeRelease2019.pdf
- rUNSWift (2019). Team report, section 3.1, and the camera settings page. https://runswift.readthedocs.io/en/2019/game_preparation/calibration/calibration_camera_settings.html
- Sturm, Visser, Wijngaards (2005). Dutch Aibo Team: technical report RoboCup 2005. https://staff.fnwi.uva.nl/a.visser/publications/DAT2005TechReport.pdf
- Zickler, Laue, Birbach, Wongphati, Veloso (2009). SSL-Vision. https://www.cs.cmu.edu/~mmv/papers/09robocup-sslvision.pdf
- RoboCup SPL rule book 2017, section 1.3. https://spl.robocup.org/wp-content/uploads/downloads/Rules2017.pdf

Noise and averaging
- EMVA (2021). Standard 1288, release 4.0 linear. https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf
- Healey, Kondepudy (1994). Radiometric CCD camera calibration and noise estimation. IEEE PAMI 16(3). https://cs.nyu.edu/~fergus/drafts/Healey94.pdf
- Liu, Szeliski, Kang, Zitnick, Freeman (2008). Automatic estimation and removal of noise from a single image. IEEE PAMI 30(2). https://people.csail.mit.edu/celiu/pdfs/denoise_TPAMI.pdf
- Nam, Hwang, Matsushita, Kim (2016). A holistic approach to cross-channel image noise modeling. CVPR. https://www.cv-foundation.org/openaccess/content_cvpr_2016/papers/Nam_A_Holistic_Approach_CVPR_2016_paper.pdf
- Plötz, Roth (2017). Benchmarking denoising algorithms with real photographs. CVPR. https://arxiv.org/abs/1707.01313
- Abdelhamed, Lin, Brown (2018). A high-quality denoising dataset for smartphone cameras. CVPR. https://www.eecs.yorku.ca/~mbrown/pdf/sidd_cvpr2018.pdf
- Hasinoff et al. (2016). Burst photography for high dynamic range and low-light imaging on mobile cameras. ACM TOG 35(6). https://hdrplusdata.org/hdrplus.pdf
- Kittler, Hatef, Duin, Matas (1998). On combining classifiers. IEEE PAMI 20(3). https://people.cs.pitt.edu/~chang/231/y14/combineclassifier.pdf
- Gevers, Stokman (2004). Robust histogram construction from color invariants for object recognition. IEEE PAMI 26(1). https://staff.science.uva.nl/th.gevers/pub/GeversPAMI03.pdf
- Piccardi (2004). Background subtraction techniques: a review. IEEE SMC. https://zenodo.org/records/891536/files/article.pdf
- Tomasi, Manduchi (1998). Bilateral filtering for gray and color images. ICCV. https://users.soe.ucsc.edu/~manduchi/Papers/ICCV98.pdf
