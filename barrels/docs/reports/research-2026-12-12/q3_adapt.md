# R12 Q3: changing a detector's numbers from whole-photo statistics

> Part of `../RESEARCH-2026-12-12.md`. Written by a research subagent on 2026-12-12; kept as written. Reading only: nothing ran on project frames. Its experiment ideas were merged and re-ranked on the summary page.

2026-12-12. [n] = a source I opened and read. "Inference" = my reasoning.

## Direct answer

1. The robot systems that worked switched among 2 to 5 pre-made settings by one simple frame statistic (brightness, or a color histogram), filtered over time, on one field [1][2][6][7]. None was tested at a new place.
2. All say the statistic also reacts to what the camera looks at. Their fixes (time windows, vote counts, a head-angle gate) do not exist for a still frame.
3. No source drives a hue limit from a whole-image statistic and tests it at new places. Held-out gains shrink as the test gets stricter [9][10]; color is the cue that fails at new places [12].
4. The one use with a physical reason is a strength floor tied to the measured local background or noise (CFAR, Canny) [13][14].
5. Inference: with 10 places, adapt one number, in two classes plus "unknown: use the default", and accept only on 9 of 10 held-out places.

## Table

Every row changes the decision only, never the image.

| method | assumes | fit to the barrels | fails when | cost |
|---|---|---|---|---|
| Brightness class (mean or median Y, time-filtered) switches threshold sets [1][6][7] | Light differs in level; one field; many frames per decision | Weak: auto exposure hides the level, stills have no time filter, our problem is lamp color | The view changes; white balance changes [6] | under 0.1 ms (estimate) |
| (r,g) histogram + KL to stored samples, 3 classes, "none fits" = new light [2][3][4] | The same scene colors in every frame | Poor across places: the histogram is mostly table and room | Shadows, highlights, odd views; more than 3 classes | 25 ms + 2 ms per comparison on the AIBO [2]; about 1 ms today (estimate) |
| Pick one of a fixed set of lights (color by correlation; via [8][9], not opened) | Many different surfaces | Inference: two paints are too few | Only tied simple methods on 11,000 real frames [9] | about 1 ms (estimate) |
| Edge-contrast statistics choose the constancy method [9][10] | Content shows which assumption holds; thousands of frames | Not usable with 261 frames | Stricter hold-out: gain 29%, then 20%, then 10% | a few ms (estimate) |
| Texture "gist" gives place class and object priors [11][12] | Places repeat; structure carries over, color does not | Our geometry already gives position and size | New places | not given |
| Strength floor from local background or noise [13][14] | Uniform background near the candidate | Good: the 1.15 floor and the brightness gates are this kind of number | Background edges; a second object in the reference area | under 1 ms (estimate) |

## Notes

- **Lenser & Veloso 2003 [1].** Statistic: one number per frame, the average luminance (not per-channel). Time windows of it are compared as distributions (mean distance the samples must move). Three hand-labelled levels (bright, medium, dim) select pre-trained thresholds. Test: a robot staring at fixed objects while lamps changed: "In all cases, the algorithm presented chose the correct thresholds after a small delay". The scene never changed. Their warning: "the average luminance of a scene depends highly on what is being looked at".
- **Sridharan & Stone 2004 [2].** 64x64 (r,g) histogram; KL divergence; label of the nearest of 24 stored histograms per class; three classes (about 1500 lux, 350 lux, one between). Switch after 2, 4 or 6 consecutive votes. Frames below a head-tilt angle are skipped: "the image appears dark when the robot is looking straight down". Six positions, 1000 frames each: bright 904 to 950 correct, dark 1000. Dark errors "happened when the robot fell down and was staring at the white border".
- **Sridharan & Stone 2007 [3][4].** New light = mean distance outside the 95% range of every known class, seen "at least 6 times in 10 tests". 1000 trials: 97.1% of changes found, 3.6% false alarms, from "highlights and shadows". With seven classes KL got 15 of 28 right, 13 off by one. On gray world: it "excludes the possibility of distinguishing between the actual changes in illumination and those as a result of a change in the collection of surfaces".
- **Dutch Aibo Team 2005 [6].** Five tables. Median Y on a 10x10 grid, averaged over 5 frames; a validity range per table (90% quantile, then hand-tuned). "This does not take into account the effects of a changed white balance". No accuracy number. Hamburg [7]: "the robot looks at the ground, which looks dark".
- **Gijsenij & Gevers [9][10].** Two Weibull numbers of the edge histogram pick the constancy method. 11,346 frames, 15 clips. 2007, random 3-fold, 75 methods: 29% lower median error. 2011, whole clips held out, 3 methods: 3.7 degrees, "nearly 20 percent"; trained on synthetic images: "nearly 10 percent". Survey, second set: "the increase in overall performance is not very high" [8].
- **Torralba [11][12].** 2001: 1700 pictures, random halves; 87% of heads inside the predicted third of the image. The author expects "poor performance when analyzing context categories not included in the training". 2003: 63 places, 17 sequences. In a new building, place recognition "has a uniform belief state", and "color performs very poorly" for place category because room colors "change dramatically from one environment to the next".
- **Canny [13]; Rohling [14].** Canny takes noise from the low percentiles ("less than 80 percent") of a global histogram, because an average "is heavily colored by the density and strength of edges". CFAR: threshold = T times the measured local clutter level, T fixed by the wanted false-alarm rate.
- **Torralba & Efros [15].** Car classifiers fall from 53.4% to 27.5% on another dataset. Inference: a frame statistic can learn the place, not the light.

## (a) Worked and failed

| worked (narrow tests) | failed or flagged |
|---|---|
| Brightness, time-filtered, 2 to 5 classes [1][6][7] | Single-frame brightness: depends on the view [1][7] |
| (r,g) histogram + KL, 3 classes, one field [2][4] | Seven classes; histogram correlation [4] |
| Edge contrast choosing a constancy method [10] | Image mean color as the light [4][8] |
| Texture gist for place category [12] | Color features at new places [12] |
| Local noise or clutter level for a floor [13][14] | Noise from plain averaging [13]; white-balance change [6] |

## (b) Safest numbers to adapt (Inference)

1. Safest: strength floors (the 1.15 floor), as a multiple of noise measured near the candidate. Physical reason; no fit across places.
2. Next: brightness gates, relative to the frame's median brightness. One dimension, monotone.
3. Unsafe: hue limits and saturation floors from mean hue or a whole histogram. That is a regression across places: the known failure.

## (c) Minimal protocol for 10 places (Inference)

- Fix one statistic and one number in advance. Two classes plus "unknown: use the default".
- Leave one place out: the class boundary and the second setting come from the other nine.
- Two controls to beat: the second setting always on; the statistic shuffled within a place.
- Accept only if 9 of 10 held-out places improve (sign test p = 0.011; 8 of 10 gives 0.055) and none regresses beyond the margin. Otherwise write "no clear difference" and keep the fixed numbers.

## Two experiments

**E1, noise-tied floor.** Measure first: noise per frame (low percentile of a high-pass residual, as Canny) and the spread of the stripe log ratio on non-barrel candidates, by place and light. Then: floor = max(default, k times noise), k from nine places. Hypothesis: dim-scene stray boxes are noise passing a fixed floor. Stop if noise differs more between places under one light than between lights at one place.

**E2, light-or-content audit.** Measure first: for each candidate statistic, a place-by-light table and the share of variance from each; then classify three light classes by nearest stored histogram [2], leave one place out. Then: only a statistic that passes may gate a switch. Hypothesis: brightness passes; chromatic statistics follow the table. Stop if none beats the majority class on held-out places.

## Not verified

- [12] gives the familiar-against-new split as curves only; I could not render figures, so no numbers. Same for Lenser's figure and window size and the tables in [8][10].
- The 29/20/10% steps in [9][10] also differ in the methods combined.
- [13][14] are scans; quotes were re-spaced. No Middle Size League paper was found. Costs marked (estimate) are mine.

## References (opened and read)

1. Lenser, Veloso (2003). Automatic detection and response to environmental change. ICRA. https://www.cs.cmu.edu/~mmv/papers/03icra-scott.pdf
2. Sridharan, Stone (2005). Towards illumination invariance in the legged league. RoboCup 2004. https://www.cs.utexas.edu/~AustinVilla/papers/LNAI2004-vision.pdf
3. Sridharan, Stone (2007). Color learning on a mobile robot: towards full autonomy under changing illumination. IJCAI. https://www.cs.utexas.edu/~pstone/Papers/bib2html-links/IJCAI07-mohan.pdf
4. Sridharan, Stone (2007). Structure-based color learning on a mobile robot under changing illumination. Autonomous Robots. https://www.cs.utexas.edu/~AustinVilla/papers/AURO07-mohan.pdf
5. Sridharan, Stone (2009). Color learning and illumination invariance on mobile robots: a survey. RAS. https://www.cs.utexas.edu/~AustinVilla/papers/RAS09-sridharan.pdf
6. Sturm, Visser, Wijngaards (2005). Dutch Aibo Team: technical report RoboCup 2005, section 4.1. https://staff.fnwi.uva.nl/a.visser/publications/DAT2005TechReport.pdf
7. Hamburg Dog Bots (2005). Team report, section 2.1. https://isl.ecst.csuchico.edu/DOCS/Logs/Paulene/downloads/Hamburg/TeamReportHDB2005.pdf
8. Gijsenij, Gevers, van de Weijer (2011). Computational color constancy: survey and experiments. IEEE TIP. https://staff.fnwi.uva.nl/th.gevers/pub/GeversTIP11.pdf
9. Gijsenij, Gevers (2007). Color constancy using natural image statistics. CVPR. https://ivi.fnwi.uva.nl/isis/publications/2007/GijsenijCVPR2007/GijsenijCVPR2007.pdf
10. Gijsenij, Gevers (2011). Color constancy using natural image statistics and scene semantics. IEEE TPAMI. https://staff.fnwi.uva.nl/th.gevers/pub/GeversPAMI11.pdf
11. Torralba, Sinha (2001). Statistical context priming for object detection. ICCV. http://web.mit.edu/torralba/www/iccv2001.pdf
12. Torralba, Murphy, Freeman, Rubin (2003). Context-based vision system for place and object recognition. ICCV. https://www.cs.ubc.ca/~murphyk/Papers/iccv03.pdf
13. Canny (1986). A computational approach to edge detection. IEEE TPAMI, section VI. https://www.andrew.cmu.edu/course/42-731/handouts/canny1986.pdf
14. Rohling (1983). Radar CFAR thresholding in clutter and multiple target situations. IEEE TAES. https://ece.iisc.ac.in/~cmurthy/E1_244/Slides/Rohling.pdf
15. Torralba, Efros (2011). Unbiased look at dataset bias. CVPR. https://people.csail.mit.edu/torralba/publications/datasets_cvpr11.pdf

## Abstract only or not opened: not used as evidence

- Finlayson, Hordley, Hubel (2001), Color by correlation, IEEE TPAMI 23(11): paywalled. Described only through [8] and [5]; its one number here is from the table in [9].
- Hordley, Finlayson (2006), Reevaluation of color constancy algorithm performance, JOSA A: search abstract only.
- Bianco, Ciocca, Cusano, Schettini (2008, 2010): search abstracts only.
- Barnard et al. (2002), A comparison of computational color constancy algorithms, parts I and II: server refused.
- Siagian, Itti (2007), IEEE TPAMI: host certificate expired; not opened.
- Oliva, Torralba (2001); Torralba (2003, IJCV): servers refused; [11] is the conference version.
- Mayer, Utz, Kraetzschmar (2004); Anzani et al. (2006); Juengel (2004, 2005): paywalled; Anzani and Juengel are known only through [5].
- Otsu (1979): not opened. Lenser's thesis (CMU-CS-05-165): searched only to confirm the luminance statement in [1].
