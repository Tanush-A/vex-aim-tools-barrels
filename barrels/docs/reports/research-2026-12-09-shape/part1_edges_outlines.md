# Edge and outline methods as a way to find or place the barrel

> Part of `../RESEARCH-2026-12-09-shape.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some of what it calls new may already be tried here; the summary page sorts that out. One thing to know when reading it: the agent was briefed with a straight cylinder. The barrel is bulged (18 mm at the lid and base, 25.5 mm at the middle; `constraints.md`), so "two near-vertical sides" is not exact and the lid is narrower and flatter than its section 0 says. The summary page corrects this.

Research date 2026-12-09. Web research plus timing on a synthetic image. No repository file was changed and no project photo was used.

**Source tags.** [R] full text read. [P] read in part (pages named in section 6). [A] abstract or index page only. [N] not opened. **Inference:** marks my own reasoning about the barrels.

**Costs.** "Measured" = timed here on one synthetic 640x480 JPEG (eight drawn striped cylinders, boxes, lines, noise), Apple M1 Pro, OpenCV 5.0.0, numpy 2.5.3, 10 threads, given as minimum to median. These are not timings of the barrel pipeline. "Paper" = the authors' number on their machine. "Estimate" = my guess.

**What this OpenCV build has.** `Canny`, `findContours`, the three `fitEllipse` variants, `HoughLines`, `HoughLinesP`, `HoughCircles` (with `HOUGH_GRADIENT_ALT`), `createGeneralizedHoughBallard`, `distanceTransform`, `matchTemplate` and `createLineSegmentDetector` are present and ran. `cv2.ximgproc` is absent: no `EdgeDrawing` (ED, EDLines, EDCircles [10]) and no `findEllipses` (the Jia detector [6]). `cv2.linemod` is absent too.

## 0. One fact that decides the lid question

**Inference from the brief's numbers** (51 px wide, 55 px tall, stripe centre at row 150 at 20 cm; f 400; tilt 22.25 degrees): the camera sits about 4.5 cm above the table and only about 2.2 cm above the lid. So the lid is seen almost edge-on.

| Distance | Lid ellipse (width x height) | Height / width | Bottom rim bulge |
|---|---|---|---|
| 10 cm | about 102 x 22 px | 0.21 | |
| 20 cm | about 51 x 5.6 px | 0.11 | about 5.6 px |
| 40 cm | about 25.5 x 1.4 px | 0.055 | about 1.4 px |

Check these against the project's geometry module before use. If they hold, "fit an ellipse to the lid" is not a real option beyond about 20 cm. The lid is a slightly curved line. What the barrel does have at every distance is: two near-vertical sides at a known spacing, a top arc, a bottom arc, and two stripe edges, all at known rows.

## 1. Summary table

| Method | Assumes | Use with known colors and geometry | Fails when | Cost per frame | Image or decision |
|---|---|---|---|---|---|
| Canny + contour following [1][2] | Step edges stronger than noise; two thresholds | Edge map as input to everything below; thresholds from the noise level, not fixed | Contrast below the threshold (dim light, same-colored table); glare adds edges | Measured 0.3 to 1.0 ms, blur 0.1 to 0.4, contours 0.3 | Decision only (works on a blurred copy) |
| Free ellipse fit [3][2] | A clean, mostly complete elliptical contour | Poor fit here: lid is 5.6 px tall at 20 cm | Flat or small ellipses, partial arcs, ragged contours | Measured 0.5 to 1.3 ms for 43 contours | Decision only |
| Arc-based ellipse detectors [4][5][6][10] | Long curved arcs; authors' stated limits on size and flatness | Out of range for the lid; possible only under about 9 cm | Axes ratio near 0, few pixels, clutter arcs | Paper: 5.6 to 10 ms [4], 8.5 ms [5], 0.4 s [6]; not in this build | Decision only |
| Hough lines, standard and probabilistic [11][14][15] | Straight edges with enough pixels | Only near-vertical angles, only where the row predicts a side | Short sides (few votes); straight clutter edges vote too | Measured 0.5 ms (within 10 degrees of vertical), 1.3 to 1.8 ms all angles | Decision only |
| Circle Hough [11][12][13][2] | Round outline, good gradient direction | Not applicable: nothing on the barrel images as a circle | Small circles, direction noise | Measured 1.7 to 5.6 ms | Decision only |
| Generalized Hough [16][2] | Fixed shape; accurate edge directions | One R-table per row band, scale known, so position-only voting | Direction errors at small sizes [19]; clutter votes | Measured 1.2 to 2.4 ms for one size | Decision only |
| Chamfer matching [17][18][20] | A binary edge map; a good start or a full scan | One outline template per row band; no pyramid | Clutter (many edges make every place "near an edge"); missing edges | Measured 1.4 ms distance map + 3.3 ms (64 points, 18 bands) | Decision only |
| Oriented chamfer [20][21][22] | Edge orientation is reliable | Same, plus orientation term; kills most clutter matches | Low contrast (no edge pixel at all) | Measured 13 to 45 ms for six orientation maps; scoring about 20 ms (estimate) | Decision only |
| Normalized cross-correlation [23][2] | Appearance and background as in the template | One grey template per row band | Background change, occlusion, glare, clutter [19] | Measured 21 to 33 ms for 18 bands | Decision only |
| Gradient-direction template [19][24][25] | Edge direction survives where strength does not | Rendered outline per row; scored on candidates or everywhere | Gradient below noise; polarity unknown on the sides | Measured 2 to 3 ms for 200 candidates; 11 to 27 ms everywhere | Decision only |
| Line segment detector [8][10] | Straight runs of pixels with one gradient angle | Edge source for the sides and for occluder edges | Very short segments (fail the chance test); curved edges split | Measured 11 to 20 ms | Decision only (works on a 0.8 scaled copy) |
| Radial symmetry [9] | Circular shape in the image | Not applicable to a side view | Non-circular shapes | Measured 21 ms (numpy, 4 radii) | Decision only |
| Paired sides at the row's width (Inference; precedent [27]) | Two opposite near-vertical edges, spacing known from the row | Direct use of the geometry; gives x and width | Side hidden; table edge behind the barrel | Measured 3.4 to 3.9 ms | Decision only |

## 2. Notes per method

### 2.1 Canny and contours

Canny derived the detector for a step edge in Gaussian noise and found "a natural uncertainty principle between detection and localization" [1]. A wider filter detects weaker edges and places them worse. The paper's thresholds are not fixed numbers: they are "set according to the amount of noise in the image, as determined by a noise estimation scheme", using a global histogram where the low percentiles ("say less than 80 percent") are taken as noise, and two thresholds with hysteresis to stop "streaking" [1]. OpenCV's `Canny` keeps only the two thresholds; you pass absolute gradient values and smooth the image yourself [2]. So the OpenCV call depends on absolute contrast unless the thresholds are set per image. Fornaciari et al. use Canny "with automatic thresholding" [4].

Measured on synthetic bands (noise sigma 3, 5x5 blur): a band 4 px tall or more keeps both of its edges, so the 6.8 px stripe at 40 cm is not too small. What loses the band is contrast: a 20 grey-level band needs thresholds (10, 30); a 10 grey-level band is lost at every setting tried. JPEG blocks were not the problem: on a smooth noisy ramp at quality 40 to 95 the block borders gave a mean Sobel response under 4 and no Canny pixel even at (10, 30).

**Inference:** Canny on the grey image will fail exactly where the HSV step fails on a same-luminance table. Run it on the project's log((R+8)/(B+8)) channel as well.

### 2.2 Ellipse fitting for the lid

Fitzgibbon, Pilu and Fisher minimize the algebraic distance under 4ac - b^2 = 1, so the answer is always an ellipse, from one eigenproblem; the fit is "biased towards low eccentricity" [3]. OpenCV has three fitters: `fitEllipse` ("the first algorithm described by" Fitzgibbon 1995), `fitEllipseAMS` (Taubin) and `fitEllipseDirect` (the 4ac - b^2 = 1 constraint); all need at least 5 points [2].

The fast detectors work on arcs. Fornaciari et al. group Canny pixels into arcs by gradient direction and convexity, drop arcs shorter than 16 px and straight arcs, and report about 10 ms per image [4]. They state the limits: methods "fail when the axes ratio is near to 0, thus when ellipses degenerate into straight lines" and "have difficulties detecting small ellipses" [4]. Jia et al. prune with a projective invariant (8.5 ms) and say it works "on ellipses whose major axis is longer than 10 and axes ratio is larger than 0.25" [5]. ELSD needs no parameters but took 0.4 s on 640x480 [6]. EDCircles finds ellipses only "up to a level of eccentricity" [10]. The lid's ratio is 0.11 at 20 cm (section 0), below Jia's stated 0.25, which it reaches only under about 9 cm.

Measured, synthetic points (0.5 px noise, rounded to pixels, 300 trials). Full outline: all three fitters are fine at the 20 cm lid size (0 % bad fits), poor at 30 cm (6 to 58 %), and fail at 40 cm (88 to 99 %). Half an outline: 1 to 26 % bad at 20 cm. A 120 degree arc: 53 to 97 % bad at 20 cm and still 23 to 97 % at 10 cm. "Bad" = long axis off by 25 %, short axis off by 50 %, or centre off by more than 1.5 px.

**Known geometry in the literature.** RoboCup teams do not search five ellipse parameters when the camera pose is known. B-Human searches for the ball contour "as it would appear in this part of the image given the intrinsic parameters of the camera and its pose relative to the field plane", so that "only the 2-D plane of the field is searched for the ball to appear in the expected size" [28][29]. For the centre circle it projects line spots to the field and fits a circle there, not an ellipse in the image [29]. HTWK and HULKs do fit an ellipse, to the much larger centre circle [30][35]. Hoiem et al. give the general relation: with camera height and horizon known, an object's image height follows from its row [26]. **Inference:** the barrel version is a fixed arc per row inside a template (2.5), not a fit.

### 2.3 Hough transforms

Duda and Hart introduced the angle-radius form for lines and note that circles need a three-parameter array [11]. Kimme, Ballard and Sklansky built the first circle finder on it [12]; using each pixel's edge direction limits its vote to a small part of that array [13]. OpenCV's `HOUGH_GRADIENT` is "basically 21HT" [2]: votes along each edge normal find centres in a 2-D array, then a radius histogram. Yuen et al. found it "very sensitive" to the assumed direction error, and false centre peaks get costly "especially if a low threshold is used to detect small circles" [13]. OpenCV's own note: it "may fail to find correct radii", so give the radius range [2]. Ballard's generalized transform stores, per edge orientation, the offsets to a reference point (the R-table). It still works when the outline is broken by noise or occlusion; scale and rotation are extra accumulator dimensions [16]. OpenCV's Ballard class finds position only [2]. Steger's warning: it "requires extremely accurate estimates for the edge directions", not obtainable "even in low noise images" [19].

Random versions cut cost, not failure modes: Xu and Oja map n random pixels to one cell [14]; Kiryati et al. vote with a small random sample (2 % in their example) [14]; Matas et al. stop as soon as a line is certain, which is `HoughLinesP` [15][2].

**Known scale.** With the size fixed by the row, a circle search is 2-D and the generalized transform needs one R-table per row band. B-Human 2015 found white goal posts this way: Sobel only where the goal model predicts a post, then a Hough transform limited to 3 degrees around vertical, with a fixed or Otsu edge threshold [27]. **Inference:** for a barrel side the vote collapses further: a near-horizontal gradient at (x, row) votes for a centre at x plus or minus half the row's width. That is the "paired sides" row of the table.

### 2.4 Chamfer matching

Barrow et al. match edge points to a distance map of the image edges, "at a cost proportional to linear dimension, rather than area", and already use a camera model to predict where landmarks appear. They note that "discrimination is poor in textured areas" [17]. Borgefors adds the root-mean-square score and a resolution pyramid. It tolerates noise and gaps, but "when the match can be bad either because the object is missing or because segments of the edge is missing, then the algorithm often fails. The matching measure, being one single number, cannot distinguish between these two cases" [18]. Gavrila and Philomin add a template tree and eight edge-orientation types with eight distance maps (pedestrians at 1 to 5 Hz on a 450 MHz machine). Their false positives sat "on trees or windows". "Using the flat-world assumption and knowledge about camera geometry" they set a search region per template, which excluded such errors and sped matching "greatly" [20].

Liu et al. state the clutter failure plainly: "Chamfer matching becomes less reliable in the presence of background clutter". Edge orientation in the cost fixes it, and their version is up to 45 times faster [22]. Shotton et al. add an orientation-mismatch term and cap the distance. They take orientation modulo 180 degrees because the gradient sign "depends on the intensity of the background" [21].

**Inference:** the jar label, tin and package give dense edges, the case where plain chamfer matches everything. Use orientation, cap the distance, and score the parts separately (Borgefors' "one single number" problem).

### 2.5 Template matching

Normalized cross-correlation removes gain and offset but is "not invariant with respect to imaging scale, rotation, and perspective distortions" [23]. Steger: it is "invariant to linear brightness changes but is very sensitive to clutter and occlusion as well as nonlinear contrast changes" [19]. For a barrel the template would contain table pixels, so every new table changes the score.

Steger's measure compares only directions: the mean dot product between the model's unit normals and the image's unit gradients at the model points. "Because of the normalization of the direction vectors, this similarity measure is additionally invariant to arbitrary illumination changes", and a missing part contributes random directions that average to nothing, which is the robustness to occlusion and clutter [19]. Variants take the absolute value of the whole sum or of each term, for reversed contrast. Gradients below a noise threshold are set to zero. He reports 22 ms and 95.6 % recognition on 500 images of a partly hidden chip [19]. LINE-2D (Hinterstoisser et al.) starts from Steger's measure. Using orientation and not strength "makes the measure robust to contrast changes"; the absolute cosine means it "will not be affected if the object is over a dark background, or a bright background"; each pixel takes the color channel with the largest gradient; weak gradients are dropped; and quantized orientations are spread over a few pixels so small shifts still match [24][25]. B-Human's contrast-normalized Sobel is the same family: the Sobel response along the contour normal divided by a local variance [36][29].

**Scale known per row.** No pyramid is needed. With 15 % width steps, 18 templates cover widths 14 to 150 px (my choice of step). **What a rendered template is (Inference):** outline points with unit normals only, no grey values: two sides, a top arc bulging about 0.11 x half-width at 20 cm, a bottom arc about twice that, and two stripe edges. On the sides use the per-term absolute value (table color unknown). On the stripe edges keep the sign in the log(R/B) channel, since orange-over-blue or blue-over-orange is known per barrel kind.

### 2.6 Line segment detectors

LSD grows regions of pixels whose gradient angle agrees within 22.5 degrees, fits a rectangle, and accepts it only if chance would produce it less than once per image; it is "designed to work on any digital image without parameter tuning" [8]. It first scales the image to 80 %, which "helps to cope with aliasing and quantization artifacts", and it drops pixels with small gradient because their angle is unreliable [8]. EDLines claims "up to 11 times faster than" LSD with the same kind of validation, but is not in this build [10]. **Inference:** LSD is the better edge source for the occluder's straight edge than the present row-by-row step fit, because it validates the line against chance.

### 2.7 Symmetry

Loy and Zelinsky's transform lets each gradient pixel vote at a set distance along its direction; cost is linear in pixels times radii, and "if the scale of a radially symmetric feature is known a priori" one radius is enough [9]. It finds circles. A barrel seen from 2 cm above its lid is not one. Loy and Eklundh find mirror symmetry by pairing feature points with mirrored descriptors [9]; a smooth 25 px object has too few such points (**Inference**). The useful symmetry is the simple one: left side and right side at equal distance from a centre column.

### 2.8 RoboCup and small-robot practice after color coding went away

- **B-Human 2015, white goals:** edge map only where the goal model predicts a post, Hough near vertical, fixed or Otsu threshold [27].
- **B-Human 2016 and 2017, black-and-white ball:** candidates from scan lines; the expected contour is matched in a contrast-normalized Sobel image; the radius must match the one expected at that position; then a surface pattern check. Even so "several false positives per game cannot be avoided due to the similarity between the ball's shape and surface and some robot parts" [28][29].
- **HTWK:** goal posts from "vertical gradients just above and below the field border", then 14 geometric features that "are independent of color and brightness"; the final decision is a neural network [30].
- **rUNSWift 2018:** adaptive threshold, then a circle fit on the ball's white pixels plus pattern checks [31].
- **Berlin United 2016:** lines are graphs of "edgels - oriented jumps in the brightness channel" [32].
- **NimbRo 2015:** Canny on the V channel ("quite robust to changes in lighting conditions") plus probabilistic Hough for lines [33].
- **Middle Size League:** Hanek et al. fit a curve using local color statistics on both sides, with no threshold, from a rough start; it holds under "heavily changing illumination, strong clutter, specularity, partial occlusion" [34]. Coath and Musumeci fit arcs to edge pixels for a partly hidden ball and use size limits and color to drop false arcs [34].

Three lessons. Nobody searched the whole image for a free shape: a cheap cue proposes, the shape at the expected size verifies. Shape alone gave false positives on look-alikes and needed a second cue (pattern or color). Several teams ended with a learned classifier [30][32][37], which this project excludes.

## 3. Lighting: what depends on what

- **Absolute gradient strength (changes with exposure, lamp, contrast):** fixed-threshold Canny and everything fed by its binary edge map: contours, ellipse fits, Hough, chamfer. Hinterstoisser et al.: "if the image contrast is lowered, the number of extracted edge pixels progressively decreases which has the same effect as increasing the amount of occlusion" [24]. Steger says the same [19].
- **Invariant to gain and offset only:** normalized cross-correlation [23][19]; contrast-normalized Sobel [36].
- **Gradient direction only:** Steger's measure [19], LINE-2D [24], LSD's angle test [8], HTWK's features [30]. Chen, Belhumeur and Jacobs show that no exact illumination invariant exists for Lambertian objects, but "the direction of the image gradient is insensitive to changes in illumination direction" [7].
- **Limits of direction-only methods.** They still need a noise floor: below it directions are random [19][8][9]. The sign of an outline edge depends on the background [21][24]. A grey gradient vanishes when barrel and table are equally bright; LINE-2D therefore takes the strongest color channel at each pixel [24]. **Inference:** the project's log(R/B) channel does that job, and a white-balance gain only adds a constant to it, which a gradient removes. Glare makes real edges at wrong directions; a direction score treats them as occlusion.

## 4. Experiment suggestions, ranked

**1. Edge census (measure only, decides the rest).** For every labelled train barrel, place the rendered outline at the labelled row. For each of six parts (left side, right side, top arc, bottom arc, two stripe edges) record the share of outline points whose gradient is above the noise floor and within 22.5 degrees of the template normal. Do it on grey and on log(R/B), per light condition, and for the labelled trap objects. Expected: sides and stripe edges survive warm and dim light better than hue does. Stop condition: if the barrels the color step loses also show under about 40 % support on every part, edges cannot find them and only suggestion 2 remains.

**2. Outline-direction verifier on existing boxes.** Score each box the detector already draws with the per-part direction score of 2.5. Rule to try: keep a box only if both sides and at least one stripe edge pass. Expected gain: fewer wrong boxes on the jar, tin, package and hand, which lack two vertical sides at the row's spacing around a stripe. Cost about 2 to 3 ms for 200 candidates (measured, synthetic). Stop: if the threshold that removes half the trap boxes also removes any train barrel.

**3. Paired sides for box placement.** For stripe-by-contrast hits and partly seen stripes, set x and width from the two strongest opposite near-vertical edges at the row's spacing (3.4 to 3.9 ms measured). This replaces the mask-based outline and side-bulge rules with gradients. Measure box x-error against labels first. Stop: no better than the current rule on train.

**4. Per-row template search as a proposer.** Slide the outline over each row band (direction score or oriented chamfer, 64 points; 3 to 27 ms measured) to propose barrels with no color evidence; each proposal must then pass stripe-by-contrast and suggestion 2. Expected gain: a few of the placements still missed in warm and dim frames. Stop: more than a handful of proposals per clutter frame, or no new placement after verification.

**5. Occluder edge from LSD or near-vertical Hough.** Swap the row-by-row step fit for validated segments (0.5 to 20 ms). Expected gain small (the present rule gave +1.3). Stop after one judged run.

Not suggested: free ellipse or circle detection for the lid, radial symmetry, the generalized Hough transform, grey cross-correlation.

## 5. Not verified

- Abstract or index entry only: Kimme et al. [12]; the EDCircles and EDLines journal papers [10].
- Read in part: Ballard [16] (scrambled scan; fragments of abstract, introduction, conclusions); Borgefors [18] (pages 849 and 864); Xu and Oja [14] (first page); the team reports (the sections named).
- Other versions read: Loy and Zelinsky ECCV 2002, not PAMI 2003; Matas et al. BMVC 1998, not CVIU 2000; OpenCV documentation from the 4.x header, local build 5.0.0.
- Not opened, not used: Martins, Neves and Pinho 2008 (Canny plus circle Hough, Middle Size League); Treptow and Zell 2004; Mitri et al. 2005.
- Section 0 sizes are my derivation. All timings and fit tests are synthetic. Hardware behind the papers' timings differs or is unstated.

## 6. References

1. [R] J. Canny, "A Computational Approach to Edge Detection", IEEE PAMI 8(6), 1986. https://www.andrew.cmu.edu/course/42-731/handouts/canny1986.pdf
2. [R] OpenCV 4.x `imgproc.hpp` documentation comments and `hough.cpp`. https://raw.githubusercontent.com/opencv/opencv/4.x/modules/imgproc/include/opencv2/imgproc.hpp
3. [R] A. Fitzgibbon, M. Pilu, R. Fisher, "Direct Least Square Fitting of Ellipses", IEEE PAMI 21(5), 1999. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ellipse-pami.pdf
4. [R] M. Fornaciari, A. Prati, R. Cucchiara, "A fast and effective ellipse detector for embedded vision applications", Pattern Recognition 47(11), 2014. https://gyao96.github.io/Elliptical-Traffic-Sign-Recognition/Ref/TSR.pdf (third-party copy; DOI 10.1016/j.patcog.2014.05.012)
5. [R] Q. Jia, X. Fan, Z. Luo, L. Song, T. Qiu, "A Fast Ellipse Detector Using Projective Invariant Pruning", IEEE TIP 2017. https://arxiv.org/pdf/1608.07470
6. [R] V. Patraucean, P. Gurdjos, R. Grompone von Gioi, "A Parameterless Line Segment and Elliptical Arc Detector with Enhanced Ellipse Fitting", ECCV 2012. http://ubee.enseeiht.fr/vision/ELSD/eccv2012-ID576.pdf ; OpenCV `find_ellipses.hpp` [R] https://raw.githubusercontent.com/opencv/opencv_contrib/4.x/modules/ximgproc/include/opencv2/ximgproc/find_ellipses.hpp
7. [R] H. Chen, P. Belhumeur, D. Jacobs, "In Search of Illumination Invariants", CVPR 2000. https://www.cs.columbia.edu/~belhumeur/conference/invariants-cvpr00.pdf
8. [R] R. Grompone von Gioi, J. Jakubowicz, J.-M. Morel, G. Randall, "LSD: a Line Segment Detector", Image Processing On Line, 2012 (PAMI 2010 method). https://www.ipol.im/pub/art/2012/gjmr-lsd/article.pdf
9. [R] G. Loy, A. Zelinsky, "A Fast Radial Symmetry Transform for Detecting Points of Interest", ECCV 2002. https://rd.springer.com/content/pdf/10.1007/3-540-47969-4_24.pdf ; [P] G. Loy, J.-O. Eklundh, "Detecting Symmetry and Symmetric Constellations of Features", ECCV 2006. https://rd.springer.com/content/pdf/10.1007/11744047_39.pdf
10. [R] C. Topal, C. Akinlar, ED_Lib README (ED, EDPF, EDLines, EDCircles). https://github.com/CihanTopal/ED_Lib ; [A] C. Akinlar, C. Topal, "EDCircles", Pattern Recognition 46(3), 2013, DOI 10.1016/j.patcog.2012.09.020; [A] "EDLines", Pattern Recognition Letters 32(13), 2011, DOI 10.1016/j.patrec.2011.06.001; [R] C. Akinlar, C. Topal, "EDLines: Real-Time Line Segment Detection by Edge Drawing (ED)", ICIP 2011, archived copy: https://web.archive.org/web/2020id_/https://projet.liris.cnrs.fr/imagine/pub/proceedings/ICIP-2011/papers/1569406487.pdf
11. [R] R. Duda, P. Hart, "Use of the Hough Transformation to Detect Lines and Curves in Pictures", CACM 15(1), 1972. https://www.cse.unr.edu/~bebis/CS474/Handouts/HoughTransformPaper.pdf
12. [A] C. Kimme, D. Ballard, J. Sklansky, "Finding circles by an array of accumulators", CACM 18(2), 1975, DOI 10.1145/360666.360677
13. [R] H. Yuen, J. Princen, J. Illingworth, J. Kittler, "A Comparative Study of Hough Transform Methods for Circle Finding", Alvey Vision Conference 1989. https://www.bmva-archive.org.uk/bmvc/1989/avc-89-029.pdf
14. [P] L. Xu, E. Oja, P. Kultanen, "A new curve detection method: Randomized Hough Transform (RHT)", Pattern Recognition Letters 11, 1990. https://www.cse.cuhk.edu.hk/~lxu/papers/journal/xuoprl90.pdf ; [R] P. Kultanen, L. Xu, E. Oja, MVA 1990. https://www.mva-org.jp/Proceedings/CommemorativeDVD/1990/papers/1990173.pdf ; [P] N. Kiryati, Y. Eldar, A. Bruckstein, "A Probabilistic Hough Transform", Pattern Recognition 24(4), 1991. https://freddy.cs.technion.ac.il/wp-content/uploads/2018/01/A-PROBABILISTIC-HOUGH-TRANSFORM.pdf
15. [R] J. Matas, C. Galambos, J. Kittler, "Progressive Probabilistic Hough Transform", BMVC 1998 (journal version CVIU 78, 2000). http://cmp.felk.cvut.cz/~matas/papers/matas-bmvc98.pdf
16. [P] D. Ballard, "Generalizing the Hough Transform to Detect Arbitrary Shapes", Pattern Recognition 13(2), 1981. https://www.cs.utexas.edu/~dana/HoughT.pdf
17. [R] H. Barrow, J. Tenenbaum, R. Bolles, H. Wolf, "Parametric Correspondence and Chamfer Matching", IJCAI 1977. https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/classes/cs294_people_places_things/2004sp/cs294/chamfer77.pdf
18. [P] G. Borgefors, "Hierarchical Chamfer Matching: A Parametric Edge Matching Algorithm", IEEE PAMI 10(6), 1988. https://www.cs.berkeley.edu/~malik/cs294/borgefors88.pdf
19. [R] C. Steger, "Occlusion, Clutter, and Illumination Invariant Object Recognition", Int. Archives of Photogrammetry and Remote Sensing XXXIV-3A, 2002. https://www.isprs.org/proceedings/XXXIV/part3/papers/paper006.pdf
20. [R] D. Gavrila, V. Philomin, "Real-Time Object Detection for 'Smart' Vehicles", ICCV 1999. https://www.cs.berkeley.edu/~malik/cs294/gavrila99.pdf
21. [R] J. Shotton, A. Blake, R. Cipolla, "Multi-Scale Categorical Object Recognition Using Contour Fragments", IEEE PAMI 30(7), 2008. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/pami07.pdf
22. [R] M.-Y. Liu, O. Tuzel, A. Veeraraghavan, R. Chellappa, "Fast Directional Chamfer Matching", CVPR 2010. https://www.merl.com/publications/docs/TR2010-045.pdf
23. [R] J. P. Lewis, "Fast Normalized Cross-Correlation", expanded from Vision Interface 1995. http://scribblethink.org/Work/nvisionInterface/nip.pdf
24. [R] S. Hinterstoisser, C. Cagniart, S. Ilic, P. Sturm, N. Navab, P. Fua, V. Lepetit, "Gradient Response Maps for Real-Time Detection of Texture-Less Objects", IEEE PAMI 34(5), 2012, DOI 10.1109/TPAMI.2011.206. Archived author copy: https://web.archive.org/web/2019id_/http://campar.in.tum.de/pub/hinterstoisser2011pami/hinterstoisser2011pami.pdf
25. [R] OpenCV contrib `linemod.cpp`. https://raw.githubusercontent.com/opencv/opencv_contrib/4.x/modules/rgbd/src/linemod.cpp
26. [P] D. Hoiem, A. Efros, M. Hebert, "Putting Objects in Perspective", IJCV 80(1), 2008. https://www.ri.cmu.edu/pub_files/2008/10/ijcv2008ObjectsInPerspective.pdf
27. [P] T. Röfer et al., "B-Human Team Report and Code Release 2015", section 3.3.1. https://www.b-human.de/downloads/publications/2015/CodeRelease2015.pdf
28. [R] T. Röfer et al., "B-Human 2016 - Robust Approaches for Perception and State Estimation Under More Natural Conditions", RoboCup 2016. https://www.informatik.uni-bremen.de/kogrob/papers/RC-Roefer-etal-16.pdf
29. [P] T. Röfer et al., "B-Human Team Report and Code Release 2017", sections 4.2 and 4.3. https://b-human.de/downloads/publications/2017/coderelease2017.pdf ; code `CNSSSE.h` [P] https://github.com/bhuman/BHumanCodeRelease/tree/coderelease2017
30. [P] Nao-Team HTWK, "Team Research Report" 2016 and 2017. https://robots.htwk-leipzig.de/fileadmin/portal/m_nao/Publikationen/TRR_2017.pdf
31. [P] rUNSWift, "RoboCup SPL 2018 rUNSWift Team Paper". https://liangdeli.github.io/papers/rUNSWift_Team_Report_2018.pdf ; ball detector documentation [R] https://runswift.readthedocs.io/en/2019/perception/vision/ball_detector.html
32. [P] H. Mellmann et al., "Berlin United - Nao Team Humboldt Team Report 2016". https://www2.informatik.hu-berlin.de/~naoth/docs/publications/technical/naoth-report16.pdf
33. [P] H. Farazi, P. Allgeuer, S. Behnke, "A Monocular Vision System for Playing Soccer in Low Color Information Environments", 2015. https://www.ais.uni-bonn.de/papers/HSR_2015_Farazi.pdf
34. [P] R. Hanek, T. Schmitt, S. Buck, M. Beetz, "Towards RoboCup without Color Labeling", RoboCup 2002. https://rd.springer.com/content/pdf/10.1007/978-3-540-45135-8_14.pdf ; [P] G. Coath, P. Musumeci, "Adaptive Arc Fitting for Ball Detection in RoboCup", 2003. https://researchonline.jcu.edu.au/889/1/wdic2003_rvs.pdf
35. [P] N. Riebesel, "Center circle detection on the NAO robotic platform", project thesis, TU Hamburg, 2018. https://hulks.de/_files/PA_Nicolas-Riebesel.pdf
36. [P] J. Müller, U. Frese, T. Röfer, "Grab a Mug - Object Detection and Grasp Motion Planning with the Nao Robot", Humanoids 2012. https://www.informatik.uni-bremen.de/agebv2/downloads/published/muellerhumanoids12.pdf
37. [P] M. Hofmann, I. Schwarz, O. Urbann, "Nao Devils Dortmund Team Description Paper for RoboCup 2017". https://2017.robocup.org/file/symposium/soccer_std_plf/TDP-NaoDevils.pdf

The timing scripts were throwaways and are not kept.
