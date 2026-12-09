# Part 3: shape as a verifier after the color step

> Part of `../RESEARCH-2026-12-09-shape.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some of what it calls new may already be tried here; the summary page sorts that out. The agent was briefed with a straight cylinder; the barrel is bulged, see the summary page.

Written 2026-12-09. Scope: checks that run on a candidate box after color or contrast has proposed it. None proposes boxes. None changes a pixel; each only changes the decision.

Marks for numbers: **measured** (timed here on a synthetic 640x480 frame, M1 Pro, OpenCV 5.0.0, Python loops), **paper** (reported by the source), **estimate** (my arithmetic or expectation). Nothing was run on project photos, so every "rejects jar / tin / ..." entry is an estimate.

## Short findings

1. RoboCup teams used the project's recipe: color proposes, cheap checks verify. What they add that the project lacks: an **outline test on the photo at the size the camera predicts** [2], a **surround test** (is it ringed by floor, or does it carry on?) [1][7], and **soft scores multiplied or summed** instead of chained cut-offs [7][9].
2. The closest analogue is the four-legged-league beacon, two stacked colored sections. Checks used: equal size of the two parts, one straight above the other, density, proportions, height above the ground [3][7]. One team removed its "green around it" check because shadows made it kill real beacons [3].
3. Steger's gradient-direction score [21] fits best: direction only, value roughly equal to the visible fraction of the outline, tested to 70 % occlusion. Trap: the sign-free version scores about 0.64 on pure noise (estimate 2/pi; measured 0.65). Use the signed version per outline part.
4. Geometry limits the outline (estimate): at 20 cm the lid is about 5 px high and the base arc sags about 6 px; at 40 cm both are under 3 px. The **two sides and the two stripe borders** carry the evidence.
5. Cost is no limit (measured): shared gradient maps 1.6 ms per frame; checks 1 to 170 microseconds per candidate; only a +-3 px pose search is dear (2.3 ms per candidate).

## Summary table

| Check | Assumes | Use with known colors and size per row | Should reject (estimate) | Fails when | Cost (measured) | Depends on |
|---|---|---|---|---|---|---|
| A. Outline support by gradient direction, per part [21][15][2] | Outline known from the row; edges above noise | Project sides, base arc, top, stripe borders; mean cosine between outline normal and photo gradient, per part | Band with no barrel, hand, figure, floor edge, laptop edge. Not a tin or box of barrel size | Same-colored table (base, sides vanish); touching barrels (shared side); dim noise; box off by more than the search | 23 us; 2.3 ms with +-3 px search; maps 1.6 ms per frame | Direction only |
| B. Chamfer distance of the outline [18][19][20] | Clean edge map | Mean distance from outline points to nearest Canny edge | As A, weaker | Clutter scores well anywhere; occlusion scores badly [21] | 26 us; Canny 1.7 ms + distance map 3.7 ms per frame | Edge threshold (contrast) |
| C. Side pair at the predicted width [30][31][23] | Two near-vertical edges of opposite sign | Column sums of horizontal gradient over body rows; peaks at the predicted width | Hand, figure, band alone, lying tube, floor and laptop edges | Half-hidden or touching barrels; a jar or tin of barrel width passes | 5 us | Relative |
| D. Stripe layout on the photo [3][7][5][4] | Stripe at a fixed fraction of the height; same color above and below | Two borders of opposite sign in log(R/B) at predicted rows; upper and lower body agree; stripe ends at the sides | Tin (no pair), package (wrong sign or size), tall label | Glare on the stripe; lower body hidden; warm light | 10 to 30 us (estimate) | Relative color |
| E. Surround and continuation [1][7][32][33] | A barrel stands alone; its outline closes | Ring outside the box: same color as inside? side edges running on past top or base? edges crossing the border? | Jar (neck), tube, laptop edge, floor edge, hand with arm | Barrel behind or beside a barrel; shadows [3] | 1.4 to 8 us | Relative |
| F. Mirror symmetry [28][29] | Object and light roughly symmetric | Even versus odd energy of each row about the box axis | Hand, figure, angled package | Side light, glare, half-hidden barrel | 12 us | Relative |
| G. Lid ellipse fit [26][25] | Lid edge points; lid big enough | Fit ellipse near the top; compare axes with predicted | Jar neck, box top, near range only | Lid under 3 px high (estimate); the fit always returns an ellipse | 17 us | Edge threshold |
| H. Mask descriptors: Hu, solidity, defects, Fourier [24][25][27] | Clean mask | Compare with a barrel silhouette | Little that is new | Ragged mask (the project's own result) | 23 us | The color step |
| I. Cylinder shading profile [31] | One main light, matte surface | Brightness across the body: smooth, one peak | Flat label or package | Two lamps, glare, the stripe, noise | 5 us (estimate) | Relative brightness |
| J. Soft combination [9][7][32][35] | Score spreads known for barrels and traps | Sum of clipped log-likelihood ratios or Gaussian fitness; one threshold | What the parts reject, with fewer flips | Correlated checks; too few traps | 1.3 us | Nothing new |

All rows change the decision only. Size against the row (Hoiem [22]) is not listed: it is already the detector's core.

## Notes per method

### 1. Hypothesize and verify

**Lowe (1987) [15].** SCERPO projects the 3-D model and looks for image segments near each predicted edge. Each match gets "the probability that a randomly placed image segment would agree with the prediction"; only matches under 0.01 are added. The final decision rests on how over-constrained the fit is: "only three edges are needed to solve for viewpoint, each further match adds to the verification". For barrels: the proposer used the stripe; sides, base and top are the further matches.

**Huttenlocher and Ullman (1990) [16]; Grimson and Huttenlocher (1991) [17]** (abstracts only). A few features fix the pose; the model's contours are then compared with image edges. Grimson and Huttenlocher argue that a fixed threshold on the matched fraction is ad hoc: the right threshold depends on the number of model features, the number of image features and the noise, because clutter makes chance matches likely. My translation: compare the outline score with **decoy outlines** in the same patch (width times 0.7 and 1.4, or shifted half a width). That is a relative test with no edge threshold.

**Chamfer: Barrow et al. (1977) [18]; Borgefors (1988) [19]; Gavrila and Philomin (1999) [20].** One map of distance to the nearest edge; a template's score is the mean of the map under its points. Gavrila's false positives "were overwhelmingly rejected in a subsequent verification phase" by a learned classifier, so chamfer was a proposer there. Steger [21] says why: the distance is "not robust to occlusions", and clutter makes it small. Ranked below A.

**Steger (2002) [21].** The score is the mean dot product between model directions and image gradient directions, each scaled to length one. It is "invariant to arbitrary illumination changes". Missing parts give random directions that "on average, will contribute nothing". The score "roughly corresponds to the portion of the model that is visible". Variants ignore a global contrast flip (absolute value of the sum) or local flips (sum of absolute values). Test: 500 images of a chip hidden to various degrees, threshold 0.3, found in 478 (95.6 %); 15 of the 22 misses were hidden by more than 70 %; 22 ms mean on year-2002 hardware (paper).

Use here: build the outline for the row (79 us, measured) and score **each part**: left side, right side, base arc, top, upper and lower stripe border. The stripe borders have a known sign in log(R/B), so use the signed score. An outer part has an unknown but constant sign, so use the absolute value of that part's sum. Do not use the sum of absolute values: on noise it gives 2/pi (estimate; 0.65 measured at a non-barrel spot, 0.90 on a drawn barrel). Add a small floor on gradient length so pure noise counts as zero (my suggestion). For half-hidden barrels the per-part scores show which part is missing, so the rule can ask for "stripe pair plus one side".

**B-Human (2016) [2]** did this for the ball: "a contrast-normalized Sobel image of the surrounding area" is "searched for the best match with the expected ball contour", as it would appear "given the intrinsic parameters of the camera and its pose relative to the field plane". A response that "is too small" drops the candidate; the radius "must be similar to the radius that would be expected at that position".

### 2. Known shape, known camera, ground plane

**Hoiem, Efros and Hebert (2006) [22].** For an object on the ground: world height = image height times camera height / (bottom row minus horizon row). With the viewpoint only estimated, this cut missed detections by 8 to 22 % for cars and 3 to 23 % for pedestrians at 1 to 10 false positives per image (paper, Table 1). The project already applies it exactly.

**Roefer, Laue and Thomas (2005) [6]** told field lines from walls this way: "With the known height and rotation of the camera, the distance to that point is calculated. The distance leads to expected sizes of the field line in the image". **B-Human (2013) goal posts [1]:** four exclusions (too far; too short; base above the field boundary; width scans disagree), then width, height and ratio scored against expected values "from 100, representing a perfect match, to large negative values. This ensures that very bad matches outvote good ones."

**Cylinders.** I found no classic paper that verifies a standing cylinder by its projected outline on a known ground plane. Nearest: Nicewarner and Kelley (1991) [23] get a cylinder's pose from "only two parallel lines in an image" and verify "that the object is cylinder-like": moments "long and thin", and a Hough transform to "verify that the edges are straight". They need a segment "at least twice as long as it is wide"; a barrel is not.

Lid size (estimate, f 400, tilt 22.25 degrees, horizon row 76): a level circle is squashed by the sine of the viewing angle below horizontal, about 6 degrees at the lid and 13 at the base for a barrel 20 cm away.

### 3. What RoboCup teams ran on color-proposed candidates

- **B-Human 2013 ball [1]**, nine steps: small spots out; beyond the field diagonal or above the horizon out; scan outward for edge points by color distance; drop points with deviating radius; fit center and radius; **test points on a circle just outside the radius so that no ball color lies outside**; outside the field boundary out; too much jersey red in the bounding rectangle out. The robot's own body is projected into the image and masked.
- **GermanTeam 2004 ball [5]:** eight scan lines; a circle fitted first to "edge-points with high contrast which are bordering green", weaker points only if needed. A partly hidden ball keeps its full circle. **rUNSWift 2005 [4]:** repeated-median circle fit, robust to "up to 50% outlying data".
- **CMPack-02 ball [7]:** a product of filters: minimum size (3 px high, 3 wide, 7 in area); "roughly square with Gaussian falloff"; area over box area as for a circle; "a histogram of the pixel colors of all pixels which are exactly 3 pixels away from the bounding box" so the ball is "mostly surrounded by the field, the wall, or other robots"; agreement of distance-from-size with distance-from-ray. Balls more than 5 degrees above the head are rejected.
- **UT Austin Villa:** five checks in 2009: "ball size, color ratio, if its inside another color blob, that's its not floating in the air, and that it has some green/white below it" [8]. In 2005, "strict constraints of size, density and position", density being "the ratio of appropriately colored pixels within the bounding box" [11].
- **rUNSWift 2018 [12]:** circle fit, a pattern check, a Gaussian mixture; each passed check adds to one thresholded score. **CAMBADA [14]:** "bounding box area, the circularity, and width-height relation"; 0.02 ms (paper). **HTWK 2016 [13]:** hypotheses from an inner-minus-outer region difference "by means of the estimated ball size"; the final classifier is a neural network, outside this project's rules.

### 4. The closest analogue: two-color beacons

**rUNSWift 2003 [3]** paired each pink blob with a second-color blob and checked:
1. Closeness: non-colored pixels on the line joining the centroids, as a ratio of that line.
2. Equal size: "we expect their screen representations to be equal sized", with a loose ratio because robots hide the bottom and the frame cuts the top.
3. Proportions and density: "beacon blobs are much more solid than noise of the same colour" (the project's "speckle").
4. One above the other, within 30 degrees.
5. Green around the beacon: **removed**; the beacon's shadow read as green and the check "discards the valid beacon".
6. Height above the ground from distance times tan(elevation), with a wide range because pan and tilt were off by 5 degrees.
7. Conflicts: the beacon with lower confidence goes; confidence is "a function of its proportions and density".
For hidden beacons the shorter blob was extended to the taller one's height before measuring.

**CMPack-02 markers [7]:** three real-valued filters: angular spread between the two regions (zero at 15 degrees), relative size ("we expect them to be the same size"), and average size against the squared distance between them.

**GermanTeam 2004 [5]:** pink runs are clustered; 3 or 4 perpendicular scan lines look for the other color and the top and bottom edges with a SUSAN-style edge detector; "the ratio between the horizontal and vertical length of each part" and "the consistency of the flag type hypotheses of all the scanlines" give a reliability value with one threshold.

**North (2005) [4]** used one check (centroid at most 25 px below the horizon) after finding the second color in an asterisk of 17 pixels one side length away (6 must match). He notes an earlier thesis listed sixteen checks.

Difference from the project's tries: those were on the mask, as these were on blobs. New would be the same layout checks **on the photo**: the stripe's borders as a signed pair, upper against lower body, and the stripe ending at the side pair.

### 5. Small-region shape descriptors

**Hu (1962) [24]; OpenCV [25].** Seven moment invariants for position, size and rotation; `matchShapes` compares them. They describe a silhouette, and a tin or package silhouette is close to a barrel's. They need a clean mask. Low value. **Zahn and Roskies (1972) [27]**, Fourier descriptors of a closed curve: same weakness.

**Fitzgibbon, Pilu and Fisher (1999) [26]; OpenCV `fitEllipse` [25].** The fit is ellipse-specific: "even bad data will always return an ellipse". A fit proves nothing; compare the axes and the residual with the predicted lid. OpenCV 5.0.0 here has `fitEllipseDirect` and `getClosestEllipsePoints`.

**Symmetry: Zielke, Brauckmann and von Seelen (1992) [28].** Split each row about a trial axis into even and odd parts; S = (even energy minus odd energy) / (their sum), from -1 to 1; sum over rows. No segmentation; used in real time on car rears. Loy and Zelinsky [29] is the radial version (abstract only). Light is not symmetric, so run it on the horizontal gradient.

**Side pair: Epshtein, Ofek and Wexler (2010) [30].** From an edge pixel follow the gradient until an edge whose gradient is "roughly opposite" (within pi/6); the length is the stroke width. A barrel body is a stroke of known width. Haddon and Forsyth [31] find cylinders as regions with "nearly parallel and nearly straight sides".

**Shading: Haddon and Forsyth (1998) [31]**, the one source found that uses shading across a cylinder as evidence. A classifier trained on model profiles of limbs rejected 57 % of non-limbs at a 5 % miss rate (paper). Weak here: stripe and glare break the profile.

### 6. Surround, closure, objectness

**Alexe, Deselaers and Ferrari (2012) [32]:** objects have "a closed boundary". Cues: color contrast with a surrounding ring, edge density near the border, superpixels straddling the window. Straddling was the best cue; edge density was "the worst performing cue, as it is strongly attracted to regions of high edgel density caused by background clutter". **Zitnick and Dollar (2014) [33]:** "the number of contours wholly enclosed by a bounding box is indicative of the likelihood of the box containing an object"; straddling contours are removed; 0.25 s per image with a learned edge detector (paper).

Use here as rejection cues: the ring has the inside's color; the side edges run on past the predicted top or base; long edges cross the border. Following Alexe, count the continuation of the object's own edges, not all edges nearby.

### 7. Learned but explainable verifiers; the threshold

**Menashe et al. (2013) [9]:** per feature a mean and standard deviation from known detections, a diagonal Gaussian scaled to 1 at the mean, cut-off 0.3 ("approximately 1.5 standard deviations in the univariate case"). Values "can be estimated and adjusted with ease, without the need for training" and "can be understood and debugged by a human". Result: "comparable in effectiveness" to hand-tuned sequential checks, not better. Alexe [32] used naive Bayes and found a linear discriminant worse.

Examples needed: the usual rule is about ten of the rarer class per fitted weight (Peduzzi et al. [38], record only); Raudys and Jain [37] stress that a low error rate needs a large test set (abstract). So 5 to 10 numbers want 50 to 100 logged traps for a fitted model; with fewer, set per-feature spreads by hand as in [9].

Threshold when false boxes are costly: set it on the negatives and read off the recall. Zero accepts in n independent clean cases bounds the rate at about 3/n with 95 % confidence (Hanley and Lippman-Hand [39], not opened): 100 clean frames show only "under 3 %".

### 8. Combining without hard switches

- Product of real-valued filters: CMPack-02 [7]; confidence runs from 0 to 1, 1 meaning "no basis for saying it is not the object".
- Gaussian fitness [9]: "In a sequential checking system, it is far more likely for a single bad measurement to throw off an entire detection."
- Sum of log-likelihood ratios: Schneiderman and Kanade [36] (product of per-part ratios, early stop); Alexe [32].
- Sequential test: Wald's test as given by Sochman and Matas [35]: keep measuring while the ratio lies between two bounds set from the wanted error rates. Viola and Jones [34] is the cascade form.

For flicker: a sum still ends in one threshold. Flips fall only if several partly independent numbers push real barrels clear of it; that must be measured. Two bounds give a third outcome, "unsure", for which one more check can be computed.

## Measured costs (synthetic 640x480 frame)

| Step | Time |
|---|---|
| Gray 0.08 ms; Sobel x and y 0.50 ms; unit gradient 1.06 ms | per frame |
| Canny 1.7 ms; distance map 3.7 ms; log(R/B) and its Sobel 1.9 ms | per frame |
| Build outline (200 points) 79 us; direction score 23 us; chamfer 26 us; edge-support fraction 34 us | per candidate |
| Search +-4 px along normals 170 us; +-3 px pose search (49 poses) 2.3 ms | per candidate |
| Side-pair profile 5 us; symmetry 12 us; lid ellipse 17 us; ring counts 1.4 us; border crossings 8 us; contour + Hu + solidity 23 us | per candidate |

All checks without pose search: about 0.4 ms per candidate, 12 ms for 30 candidates.

## Experiment suggestions, ranked

**1. Outline support per part.** *Measure first:* for every boxed train barrel, logged trap and empty-frame candidate, one row: direction score of left side, right side, base arc, top, upper and lower stripe border (borders in log(R/B)); the same for three decoy outlines; distance band; occlusion flag. *Then:* a soft rule that wants the stripe pair plus at least one side above the decoys, and rejects only when both sides and the base are at noise level. *Hypothesis:* "band with no barrel", hand, figure, floor edge and laptop edge separate from barrels, so the proposers can be loosened. *Stop if:* barrels under about 20 px wide score like noise, or occluded and touching barrels overlap the traps, or the box error exceeds a cheap search.

**2. Continuation past the outline.** *Measure first:* side-edge strength in strips above the predicted top and below the base; whether a top edge exists at the predicted row; ring color against inside color; long edges crossing the border; all split by barrels, traps, and barrels standing in front of barrels. *Then:* reject when the sides run on above the top and no top edge is found, unless another accepted candidate sits there. *Hypothesis:* jar, tube, hand with arm, laptop and floor edges fall. *Stop if:* barrels in rows or against furniture are lost (rUNSWift dropped its surround check for a like reason [3]).

**3. Stripe layout on the photo.** *Measure first:* stripe height over side-pair width, stripe center offset from the predicted row, sign and strength of both borders, upper-against-lower body color, stripe reaching the sides. *Then:* one score from these. *Hypothesis:* tin, package and tall labels fall, including shapes the mask rules would pass. *Stop if:* the two kept mask rules already remove every logged trap this removes.

**4. One soft score.** *Measure first:* spreads of the numbers from 1 to 3 plus solidity for barrels and traps; pairwise correlations; flips under the project's noise test for each hard rule and for the sum. *Then:* Gaussian fitness [9] or clipped log-likelihood ratios; threshold set on negatives with zero accepts and a margin. *Hypothesis:* fewer than today's 60 of 537 flips. *Stop if:* flips do not fall, or correlations make the sum overconfident.

**5. Symmetry and shading (low priority).** *Measure first:* Zielke's S on the horizontal gradient; a one-peak test across the body rows. *Then:* weak terms in 4. *Hypothesis:* helps on hand and figure only. *Stop if:* side light or glare spreads the barrels' own values.

## Not verified

- No project photo was touched: all trap claims and the lid arithmetic are estimates. Timings are synthetic, in Python loops (a broadcast pose search was slower, 6.6 ms).
- UT Austin Villa 2003 report [40]: opened, text not extractable, not quoted. Lam's 2004 thesis ("sixteen checks"), a rUNSWift 2010 report and a classic Nao Devils ball verifier were not found. NUbots 2002 returned 403.
- Abstract or record only: [16], [17], [19], [29], [37], [38]. Not opened: [39], Platt (score calibration), Brooks (ACRONYM ribbons), Hanek et al. (contour fitting without color), Wald.
- [20]: extracted text garbled, frame rates unreadable. [21]: the machine for the 22 ms figure is not restated in the passage I read. [15]: volume number from memory.
- No source found for traffic cone, can or pole detection that verifies a projected outline on a known ground plane; none for cylinder shading on man-made objects.
- OpenCV text read from the 4.x header source (the docs site returned 403).

## References

Marks: read (the passages cited were read in the source), abstract, not opened.

1. Roefer, Laue, Mueller, Bartsch, Batram, Boeckmann, Boeschen, Kroker, Maass, Muender, Steinbeck, Stolpmann, Taddiken, Tsogias, Wenk (2013). B-Human Team Report and Code Release 2013. Sections 4.1.3, 4.1.8 to 4.1.11. https://b-human.de/downloads/publications/2013/CodeRelease2013.pdf (read)
2. Roefer, Laue, Richter-Klug, Thielke (2016). B-Human Team Description for RoboCup 2016. Section 3. https://www.ais.uni-bonn.de/robocup.de/2016/TDPs/StandardPlatform/RoboCup_2016_SPL_TDP_B-Human.pdf (read)
3. Chen, Chung, Edwards, Wong; with Hengst, Sammut, Uther (2003). Rise of the AIBOs III - AIBO Revolutions (rUNSWift 2003 report), UNSW. Section 2.3.2. https://cgi.cse.unsw.edu.au/~robocup/2003site/report2003.pdf (read)
4. North (2005). Object recognition from sub-sampled image processing. Honours thesis, UNSW. https://isl.ecst.csuchico.edu/DOCS/Logs/Paulene/downloads/rUNSWift/north05-subsampled.pdf (read: beacon and ball recognition)
5. Roefer, Laue and others, GermanTeam (2004). GermanTeam RoboCup 2004 (team report). Sections 3.2.5, 3.2.6. https://www.informatik.uni-bremen.de/kogrob/papers/GT2004.pdf (read)
6. Roefer, Laue, Thomas (2005). Particle-filter-based self-localization using landmarks and directed lines. RoboCup 2005 symposium. https://user.informatik.uni-bremen.de/tlaue/publications/SelfLocalization-RoboCup-2005.pdf (read: section 2)
7. Veloso, Lenser, Vail, Roth, Stroupe, Chernova (2002). CMPack-02: CMU's Legged Robot Soccer Team. Section 1.2. https://www.cs.utexas.edu/~pstone/Courses/395Tfall05/readings/cmu_teamdesc.pdf (read)
8. UT Austin CS 393R course staff (2009). Assignment 5: Vision. https://www.cs.utexas.edu/~pstone/Courses/393Rfall09/assignments/Assignment_5.pdf (read)
9. Menashe, Barrett, Genter, Stone (2013). UT Austin Villa 2013: Advances in Vision, Kinematics, and Strategy. Workshop on Humanoid Soccer Robots, Humanoids 2013. https://www.cs.utexas.edu/~AustinVilla/papers/HUMANOIDS13-menashe.pdf (read: sections I to III)
10. Barrett, Genter, Hausknecht, Hester, Khandelwal, Lee, Quinlan, Tian, Stone (2010). Austin Villa 2010 Standard Platform Team Report. Section 3.2.2. https://www.cs.utexas.edu/~AustinVilla/papers/UTAITR1101-spl10.pdf (read)
11. Sridharan, Stone (2005). Real-Time Vision on a Mobile Robot Platform. IROS 2005. https://homepages.inf.ed.ac.uk/msridhar/Papers/iros05_basevision.pdf (read: object recognition paragraph)
12. Brameld, Hamersley, Jones, Kaur, Li, Lu, Pagnucco, Sammut, Sheh, Schmidt, Wiley, Wondo, Yang (2018). RoboCup SPL 2018 rUNSWift Team Paper. Section 3.4. https://liangdeli.github.io/papers/rUNSWift_Team_Report_2018.pdf (read). Also https://runswift.readthedocs.io/en/2019/perception/vision/ball_detector.html (read)
13. Nao-Team HTWK (2016). Team Research Report 2016. Sections 2.2.1.7, 2.2.2. https://robots.htwk-leipzig.de/fileadmin/portal/m_nao/Publikationen/TRR_2016.pdf (read)
14. Neves, Trifan, Dias, Azevedo (2015). Detection of Aerial Balls in Robotic Soccer Using a Mixture of Color and Depth Information. IEEE ICARSC 2015. https://sweet.ua.pt/an/publications/Trifan-2015a.pdf (read: section on blob validation, Table I). CAMBADA (2013) Team Description Paper, section 3.1. https://staff.fnwi.uva.nl/a.visser/activities/robocup/RoboCup2013/Symposium/TeamDescriptionPapers/MidSize/CAMBADA-tdp-2013.pdf (read)
15. Lowe (1987). Three-dimensional object recognition from single two-dimensional images. Artificial Intelligence 31(3). https://www.cs.ubc.ca/~lowe/papers/aij87.pdf (read: verification passages)
16. Huttenlocher, Ullman (1990). Recognizing solid objects by alignment with an image. IJCV 5(2):195-212. https://doi.org/10.1007/BF00054921 (not opened). Earlier memo AIM-937 (1987): https://dspace.mit.edu/handle/1721.1/6456 (abstract)
17. Grimson, Huttenlocher (1991). On the verification of hypothesized matches in model-based recognition. IEEE PAMI 13(12):1201-1213. Memo AIM-1110 (1989): https://dspace.mit.edu/handle/1721.1/6028 (abstract)
18. Barrow, Tenenbaum, Bolles, Wolf (1977). Parametric correspondence and chamfer matching: two new techniques for image matching. IJCAI 1977. https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/classes/cs294_people_places_things/2004sp/cs294/chamfer77.pdf (read)
19. Borgefors (1988). Hierarchical chamfer matching: a parametric edge matching algorithm. IEEE PAMI 10(6):849-865. https://doi.org/10.1109/34.9107 (abstract, from an index record)
20. Gavrila, Philomin (1999). Real-time object detection for "smart" vehicles. ICCV 1999, pp. 87-93. https://www.cs.berkeley.edu/~malik/cs294/gavrila99.pdf (read, text partly garbled)
21. Steger (2002). Occlusion, clutter, and illumination invariant object recognition. ISPRS Archives XXXIV, part 3A, Graz. https://www.isprs.org/proceedings/XXXIV/part3/papers/paper006.pdf (read)
22. Hoiem, Efros, Hebert (2006). Putting Objects in Perspective. CVPR 2006. https://www.cs.princeton.edu/courses/archive/fall07/cos597B/papers/hoiem-objects-perspective.pdf (read). Journal version, IJCV 2008: https://www.ri.cmu.edu/pub_files/2008/10/ijcv2008ObjectsInPerspective.pdf (not opened)
23. Nicewarner, Kelley (1991). Efficient Visual Grasping Alignment for Cylinders. CIRSSE Report 110, Rensselaer; NASA NTRS 19930010157. https://ntrs.nasa.gov/api/citations/19930010157/downloads/19930010157.pdf (read: method overview)
24. Hu (1962). Visual pattern recognition by moment invariants. IRE Trans. Information Theory 8(2):179-187. https://www.cs.utexas.edu/~grauman/courses/spring2011/psets/pset5/huMoments.pdf (read: summary page)
25. OpenCV, imgproc.hpp, branch 4.x: matchShapes, ShapeMatchModes, HuMoments, fitEllipse, fitEllipseDirect, convexityDefects. https://raw.githubusercontent.com/opencv/opencv/4.x/modules/imgproc/include/opencv2/imgproc.hpp (read). Rendered page https://docs.opencv.org/4.x/d3/dc0/group__imgproc__shape.html (not opened, 403)
26. Fitzgibbon, Pilu, Fisher (1999). Direct least square fitting of ellipses. IEEE PAMI 21(5):476-480. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ellipse-pami.pdf (read)
27. Zahn, Roskies (1972). Fourier descriptors for plane closed curves. IEEE Trans. Computers C-21(3):269-281. https://users.cs.utah.edu/~tch/CS6640/lectures/Weeks5-6/Zahn-Roskies.pdf (read: first page)
28. Zielke, Brauckmann, von Seelen (1992). Intensity and edge-based symmetry detection applied to car-following. ECCV 1992, LNCS 588, pp. 865-873. https://rd.springer.com/content/pdf/10.1007/3-540-55426-2_100.pdf (read: sections 1 and 2)
29. Loy, Zelinsky (2002). A fast radial symmetry transform for detecting points of interest. ECCV 2002, pp. 358-368; journal version IEEE PAMI 25(8), 2003. https://mlanthology.org/eccv/2002/loy2002eccv-fast/ (abstract)
30. Epshtein, Ofek, Wexler (2010). Detecting text in natural scenes with stroke width transform. CVPR 2010, pp. 2963-2970. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/201020CVPR20TextDetection.pdf (read: the transform)
31. Haddon, Forsyth (1998). Shape representations from shading primitives. ECCV 1998, LNCS 1407, pp. 415-431. https://rd.springer.com/content/pdf/10.1007/BFb0054756.pdf (read: sections 1 and 3)
32. Alexe, Deselaers, Ferrari (2012). Measuring the objectness of image windows. IEEE PAMI 2012. https://calvin-vision.net/wp-content/uploads/Publications/alexe12pami.pdf (read: cue definitions, combination, single-cue results)
33. Zitnick, Dollar (2014). Edge Boxes: locating object proposals from edges. ECCV 2014. https://pdollar.github.io/files/papers/ZitnickDollarECCV14edgeBoxes.pdf (read)
34. Viola, Jones (2001). Rapid object detection using a boosted cascade of simple features. CVPR 2001. https://www.cs.cmu.edu/~efros/courses/LBMV07/Papers/viola-cvpr-01.pdf (read: section 4)
35. Sochman, Matas (2005). WaldBoost - learning for time constrained sequential detection. CVPR 2005. http://cmp.felk.cvut.cz/~matas/papers/sochman-waldboost-cvpr05.pdf (read: sections 1 and 2)
36. Schneiderman, Kanade (preprint 2002). Object detection using the statistics of parts. To appear in IJCV. https://www.ri.cmu.edu/pub_files/pub3/schneiderman_henry_2002_1/schneiderman_henry_2002_1.pdf (read: abstract and the likelihood-ratio passages)
37. Raudys, Jain (1991). Small sample size effects in statistical pattern recognition: recommendations for practitioners. IEEE PAMI 13(3):252-264. https://doi.org/10.1109/34.75512 (abstract, from an index record)
38. Peduzzi, Concato, Kemper, Holford, Feinstein (1996). A simulation study of the number of events per variable in logistic regression analysis. J. Clinical Epidemiology 49(12):1373-1379. https://pubmed.ncbi.nlm.nih.gov/8970487/ (not opened; record only)
39. Hanley, Lippman-Hand (1983). If nothing goes wrong, is everything all right? Interpreting zero numerators. JAMA 249:1743-1745. https://jamanetwork.com/journals/jama/article-abstract/389714 (not opened)
40. Stone and others (2003). The UT Austin Villa 2003 four-legged team. UT-AI-TR-03-304. https://www.cs.utexas.edu/ftp/AI-Lab/tech-reports/UT-AI-TR-03-304.pdf (opened, text not readable; not used)

The timing scripts were throwaways and are not kept.
