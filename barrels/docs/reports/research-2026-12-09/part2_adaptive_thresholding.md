> Part of `../RESEARCH-2026-12-09.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some name things already tried; the summary sorts that out.

# Part 2 — Adaptive and local thresholding for color segmentation (beyond global histograms)

Research report for the barrel detector, 2026-12-09. Nothing in the repository was changed.

## How to read this

- **Source tags.** [full] = I opened and read the full text. [abs] = abstract only. [doc] = official library documentation or source header. [2nd] = secondary source. Quotation marks are the source's own words.
- **Inference.** In every table the columns "For the barrels" and "Fails when" are my inference about this problem unless a citation is attached. Other inferences are marked "Inference:".
- **Failure codes.** W = warm lamps, D = dim light, G = glare on a dark glossy table, T = table close to a barrel color, N = no barrels in the frame, C = orange or blue clutter.
- **Cost.** "measured" means I timed it for this report on this laptop (Apple arm64, OpenCV 5.0.0 from the project venv, 10 threads, Python, one real 640x480 frame from `barrels/data/recordings`, median of 20 runs, 3 to 5 runs for the slow ones). scikit-image and `cv2.ximgproc` are not installed in the project venv, so those functions were not timed.
- **Pixels changed?** "No" means only the decision adapts and the image is untouched.

## 1. Global baselines, and why they fail for a small object

What the sources say:

- Otsu's method picks the threshold that minimises within-class variance. Sezgin and Sankur's survey says it "gives satisfactory results when the numbers of pixels in each class are close to each other" (Sezgin & Sankur 2004 [full]).
- Xu et al. prove the Otsu threshold "is equal to the average of the mean levels of two classes partitioned by this threshold. Therefore, when the within-class variances of two classes are different, the threshold biases toward the class with larger variance" (Xu et al. 2011 [abs]).
- Kittler and Illingworth fit two normal distributions instead ("under the assumption of object and pixel grey level values being normally distributed", Kittler & Illingworth 1986 [abs]). The survey says this "removes the equal variance assumption", and it ranked first on both of the survey's test sets (Sezgin & Sankur 2004 [full]).
- Lee, Chung and Park tested five global methods while varying object size: "all algorithms break down for a certain ratio of population of object and background pixels in an image, which in practice may arise quite frequently" (Lee et al. 1990 [abs]).
- The survey's own summary: thresholding "encounters difficulties when the foreground object constitutes a disproportionately small (large) area of the scene, or when the object and background gray levels possess substantially overlapping distributions, even resulting in an unimodal distribution" (Sezgin & Sankur 2004 [full], Sec. 9).
- Multi-level Otsu exists as `skimage.filters.threshold_multiotsu` (default 3 classes; reference Liao et al. 2001) [doc].

Inference: a barrel 30 px wide and 45 px tall is about 0.4% of a 640x480 frame, which is the regime these sources describe. This matches the failed global hue-peak experiment. Otsu also returns a threshold for every histogram, so on an N frame it splits the table in two.

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Otsu, multi-Otsu, minimum error (`cv2.threshold(..., THRESH_OTSU)`, 8- or 16-bit single channel only [doc]) | Two (or k) classes of similar size and spread; breaks for small objects and unimodal histograms | Only useful inside a barrel-sized window (Section 6), or to find the table (Section 8) | W, D, G, T, N, C all fail on the whole frame | 0.20 ms measured (Otsu on one channel) | No |

## 2. Local adaptive thresholds on one scalar channel

What the sources say:

- **Local mean or Gaussian.** `cv2.adaptiveThreshold` compares each pixel with the mean (or Gaussian-weighted sum) of its `blockSize x blockSize` neighbourhood "minus C"; the input must be an "8-bit single-channel image" [doc].
- **Bradley and Roth.** A pixel is set to black if it is t percent below the mean of an s x s window, computed from an integral image. They report about 15 ms per 640x480 frame on a 3.4 GHz Pentium 4. Their stated limit: the method "makes the assumption that the image contains primarily background pixels", and "in the case of a foreground component that is larger than s x s pixels, the center of the component will be incorrectly classified as background" (Bradley & Roth 2007 [full]).
- **Niblack.** T = m + k·s with k = −0.2 and a 15 px window (Sezgin & Sankur 2004 [full]). Its known weakness: "noise created in areas which do not contain any text (due to the fact that a threshold is created in these cases as well)" (Wolf & Jolion 2004 [full]).
- **Sauvola.** T = m·[1 + k·(s/R − 1)], R = 128, k between 0.2 and 0.5. When local contrast is low the threshold "goes below the mean value thereby successfully removing the relatively dark regions of the background" (Shafait et al. 2008 [full]).
- **Wolf.** Sauvola's fix assumes fixed gray levels for text and background, and on low-contrast video "the hypothesis assumed by Sauvola et al. does not hold". Wolf normalises by the largest standard deviation found in the image instead (Wolf & Jolion 2004 [full]).
- **Phansalkar.** A Sauvola variant for low-contrast images: t = mean·(1 + p·exp(−q·mean) + k·(stdev/r − 1)) (ImageJ Auto Local Threshold documentation [2nd]; original paper not opened).
- **Bernsen.** The threshold is the midpoint of the local minimum and maximum in a 31 px window, but if the local contrast is below 15 the neighbourhood "is said to consist only of one class" (Sezgin & Sankur 2004 [full]).
- **Cost.** With integral images of the values and of the squared values, the local mean and variance cost the same for any window size; complexity drops from O(W²N²) to O(N²). On 2530x3300 scans the integral-image Sauvola took 2.8 s, against 12.6 s (15x15) and 65.5 s (40x40) for the original, and 2.0 s for Otsu (Shafait et al. 2008 [full]). `cv2.integral` returns both tables [doc]. `cv2.ximgproc.niBlackThreshold` implements Niblack, Sauvola, Wolf and NICK [doc]; it is not in the project's OpenCV build.
- **Window size.** White and Rohrer use a neighbourhood "chosen approximately to be of character size" (Sezgin & Sankur 2004 [full]). Niblack is "not very sensitive to the window size as long as the window covers at least 1-2 characters" (Wolf & Jolion 2004 [full]). The window must be "large enough to cover sufficient foreground and background pixels, otherwise a poor threshold is chosen" (HIPR2 [2nd]). For a Gaussian blob of variance t0, the scale-normalised Laplacian peaks over scale at t = t0, so the selected scale reflects "the characteristic length of the structures" (Lindeberg 1998 [full], eq. 37).

Inference on scale-matched windows: the geometry gives the barrel width w(r) and height h(r) at row r. The surround window should be about 2 to 3 times (w, h), so that it always holds table as well as barrel (Bradley and Roth's limit), and the centre about (w, h). An integral image makes a different window at every row free in principle. A plain numpy loop over rows took 8 ms measured.

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Mean or Gaussian minus C (`cv2.adaptiveThreshold`) | Object is a small part of the window and differs from the local mean by more than C | Run on a chroma channel, not gray: Lab a* or R−B, bright side for orange; Lab b*, dark side for blue. Window 2–3x barrel size per row band; C is the absolute floor | N is safe only through C. W survives a uniform shift of the channel. D: noise passes C. G: a glare patch is a local chroma change and fires. T: contrast below C, miss. C: fires on any small orange or blue thing | 0.39 ms mean, 1.4 ms Gaussian (31 px, measured) | No |
| Niblack | Every window holds two classes (breaks in empty windows) | Not recommended as is | N: hallucinates in every empty window (Wolf's point). D: worse, s is all noise | 1.6 ms measured (two box filters plus numpy) | No |
| Sauvola, Wolf, Phansalkar | Low local spread means background | Same channels as above; R set from the chroma spread seen on home frames | N: much better than Niblack. D and W: real barrels have low chroma spread, so they are suppressed too (Wolf's objection) | 1.6 ms measured | No |
| Bernsen contrast gate | Local max − min is a valid contrast measure | Use the gate, not the midpoint: "window has one class unless chroma range ≥ floor" | D and G: min and max are single-pixel statistics, so noise and glints open the gate | not measured; estimate 1 ms (`cv2.erode` + `cv2.dilate`) | No |

## 3. Local thresholds on color: centre-surround and top-hat on a chroma channel

What the sources say:

- The survey lists centre-surround schemes (Palumbo et al.; Kamel and Zhao) as one family of local thresholds (Sezgin & Sankur 2004 [full]).
- Itti, Koch and Niebur implement centre-surround "as the difference between fine and coarse scales", on opponent channels (R = r − (g+b)/2, and so on) and red/green and blue/yellow double-opponent maps. They normalise color by intensity only where intensity is above 1/10 of its maximum, "because hue variations are not perceivable at very low luminance" (Itti et al. 1998 [full]).
- Top-hat: `MORPH_TOPHAT` is src − open(src, kernel) and `MORPH_BLACKHAT` is close(src, kernel) − src (OpenCV [doc]). The black top-hat "returns the dark spots of the image that are smaller than the footprint" (scikit-image [doc]).

Inference — how this generalises the stripe by contrast. The stripe test is a one-dimensional vertical centre-surround at stripe scale: a band against the body above and below. The same idea one level up is body against table: centre = a box of the predicted barrel size at that row; surround = boxes to the left and right at the same rows (above may be past the horizon). The score is the mean (a*, b*) of the centre minus the mean of the surround, projected on the "toward orange" and "toward blue" directions. A barrel is then "more orange than the table next to it", with a stripe inside that is "bluer than the body". Neither test needs a fixed hue window. The top-hat is the morphological version: with a structuring element slightly larger than the barrel it removes the table and anything bigger than a barrel, and keeps barrel-sized blobs.

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Difference of boxes (or DoG) on a*, b* with row-scaled windows | Surround is mostly table; lighting changes center and surround alike | Decision: projected contrast ≥ an absolute floor, plus the existing stripe test | W: a uniform shift cancels; a drop in saturation shrinks the contrast, so the floor may need scaling by the table's chroma spread. D: box means average the noise down, the main gain. G: glare in the surround pulls its mean to neutral. T: orange barrel on orange wood has little body contrast; the stripe still has. N: flat regions give about zero, no hallucination as long as the floor is absolute. C: a barrel-sized orange object passes, the stripe must reject it | 1.1 ms for two box filters; 7.5 ms DoG (measured) | No |
| White or black top-hat on a chroma channel (`cv2.morphologyEx`) | Object is smaller than the structuring element and the background is flat at that scale | White top-hat on a* for orange, black top-hat on b* for blue; one element size per row band (4 to 6 bands) | D and G: built on local min and max, so single noisy or glinting pixels leak through; box means are safer in dim light. T, N, C as above | 0.36 ms rectangle 31x31; 5.8 ms ellipse (measured) | No |

## 4. Hysteresis and seeded region growing

What the sources say:

- `skimage.filters.apply_hysteresis_threshold(image, low, high)` marks regions above `high` and also regions above `low` that are connected to a region above `high`; its reference is Canny 1986 (scikit-image [doc]; Canny's paper not opened).
- Seeded region growing is "robust, rapid, and free of tuning parameters" but "requires the input of a number of seeds". At each step the unallocated border pixel that differs least from the region it adjoins joins that region, until every pixel is allocated. The choice of seeds is where "the decision of what is a feature of interest and what is irrelevant or noise is embedded". It works under lighting variation "only after suitable preprocessing" (Adams & Bischof 1994 [full]).
- `cv2.floodFill` grows from one seed within `loDiff`/`upDiff` of the seed or of the neighbouring pixel [doc].

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Hysteresis on a color score | Every real object has at least a few pixels that pass the strict test | Strict = today's daylight window; loose = a lamp-wide window. Keep loose components that contain strict seeds and are no bigger than the geometry allows at that row | N: no seeds, no output — it cannot hallucinate. W: if no blue pixel passes the strict window there is no seed and no gain; seeds could come from the stripe detector instead. T: growth leaks into orange wood; the size cap must reject it. D: isolated noise seeds, so require a small cluster. C: clutter seeds grow too | 1.1 ms measured (`cv2.connectedComponents` plus seed lookup) | No |
| Seeded region growing with barrel seeds and table seeds | Regions are connected and internally similar | Barrel seeds from strict pixels, table seeds from the table model (Section 8); grow in (a*, b*). The table region stops the leak that a loose window allows | Every pixel is forced into some region, so seedless clutter is absorbed (good) and a wrong seed claims real area (bad). T: boundary is arbitrary | not measured; no OpenCV function. Estimate a few ms via `cv2.watershed` with markers; `floodFill` is 0.25 ms per seed (measured) | No |

## 5. Histogram backprojection, ratio histograms, mean shift

What the sources say:

- Swain and Ballard define the ratio histogram R_i = min(M_i / I_i, 1) from the model histogram M and the image histogram I. R is backprojected, then "convolved by a mask, which for compact objects of unknown orientation could be a circle with the same area as the expected area subtended by the object", and the peak is the location "provided the target appears in the image". Colors that also appear in other objects "are deemphasized". The method is "about as sensitive to failures of color constancy as Histogram Intersection", and Histogram Intersection, with image intensity scaled by 0.4 and no color constancy, fell to a match percentile of 61.7, "not much better than random" (Swain & Ballard 1991 [full]).
- `cv2.calcBackProject` writes each pixel's histogram bin value; the documentation adds "it may also make sense to suppress pixels with non-sufficient color saturation and too dark or too bright pixels" [doc].
- CAMSHIFT builds a 1-D hue histogram, backprojects it and climbs to the mode with mean shift; hue is ignored where brightness or saturation is low (Bradski 1998 [full]). Mean shift converges "to the nearest stationary point of the underlying density function", and "the only user set parameter is the resolution of the analysis" (Comaniciu & Meer 2002 [full]).

Inference: the ratio is the useful part. M can be a wide barrel-body histogram that includes lamp colors. I is the histogram of this frame below the horizon. Whatever is plentiful in this frame (the table) is divided away, which is what a wide window needs to stay safe on wood. The geometry replaces their disk: box-filter the backprojection with the predicted barrel box per row and threshold the mean. This also explains the earlier failure: the barrel is a small peak in I, but the ratio image has a strong local peak in a barrel-sized window.

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Ratio-histogram backprojection plus box filter at barrel size | Model colors are right for this light; confusers are plentiful enough to be divided away | (a*, b*) or (H, S) histograms; decision = mean ratio in the barrel box ≥ floor | W: a daylight-only M misses; a wide M is needed. T: the body's bins are the table's bins, so the barrel is suppressed with the table (a miss, not a false box). N: a peak always exists, so an absolute floor is required (their own caveat). C: scores full. D: low-saturation bins are noise | 0.7 ms histogram + 0.5 ms backprojection + 1 ms box filters (measured) | No |
| Mean shift or CamShift on the backprojection (`cv2.meanShift`, `cv2.CamShift`) | A start window near the object | Refine a candidate box from the stripe detector; not a detector by itself | N: drifts to whatever mass is nearby | 0.007 ms per window (measured) | No |

## 6. Per-region thresholds, local Otsu with a validity test, MSER

What the sources say:

- Chow and Kaneko: "Each local region of the image containing a portion of boundary is characterized by a mixture of two (normal) intensity distributions. Thresholds are set dynamically according to local, rather than global, characteristics" (Chow & Kaneko 1972 [abs]). A tutorial describes overlapping sub-images, one threshold each, interpolated per pixel, and calls it "computational expensive" (HIPR2 [2nd]).
- Local Otsu exists as `skimage.filters.rank.otsu`, "Local Otsu's threshold value for each pixel" [doc].
- MSER: extremal regions are closed under "monotonic transformation of image intensities"; a region is maximally stable where its relative area change over a threshold range Δ has a local minimum; enumeration is O(n log log n); 0.14 s for a 530x350 image on an Athlon XP 1600+ (Matas et al. 2002 [full]).
- OpenCV: `MSER.detectRegions` takes "8UC1, 8UC3 or 8UC4"; there are "two different implementation of MSER: one for grey image, one for color image"; the color one is taken from Forssén 2007 and "should be much slower than grey image method ( 3~4 times )"; `min_area` and `max_area` prune by size [doc]. So `cv2.MSER_create` does handle color images; I also ran it on a color frame.
- MSCR works "by looking at successive time-steps of an agglomerative clustering of image pixels" (Forssén 2007 [abs, via an index page]; full text not opened).

Inference — a validity test for local Otsu, needed because Otsu always returns a threshold: accept a split only if (i) the chroma range passes a Bernsen-style gate, (ii) the two class means differ by a set chroma distance, (iii) the minority class has the area the geometry predicts for a barrel in that window, and (iv) the minority mean lies toward orange or blue from the majority mean.

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Tiles or geometry-sized windows with Otsu plus validity test | Window holds barrel and table in workable proportion | Only in candidate windows (from stripe or centre-surround), on a* or b* | N: safe only through the validity test. T: fails test (ii), miss. D: noise widens both classes | 0.29 ms for 48 tiles of 80x80 (measured) | No |
| MSER on chroma channels | Object is a connected region clearly brighter or darker than its surround in that channel | Run on a* and b* and their inverses, `min_area`/`max_area` from geometry; regions are threshold-free proposals, then classify by chroma relative to the table | W: unchanged by any monotonic shift of the channel, a real advantage. D: noise breaks stability. G: a glare patch is a very stable region and must be rejected by chroma. T: low contrast, not stable, miss. N and C: always returns regions, so it proposes and never decides | 12 ms gray, 69 ms color (measured, defaults) | No |

## 7. Clustering inside candidate windows; superpixels

What the sources say:

- SLIC is k-means in color-plus-position space with the search limited to a 2S x 2S region around each centre (S = grid step); its complexity is "linear in the number of pixels", and it was the fastest superpixel method in the authors' comparison (Achanta et al. 2012 [full]; I did not extract a timing figure). OpenCV's `createSuperpixelSLIC` recommends a small Gaussian blur and conversion to CIELAB first [doc]. `skimage.segmentation.slic` is the scikit-image version [doc].
- `cv2.pyrMeanShiftFiltering` outputs "the filtered 'posterized' image" [doc].

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| k-means (K = 2 or 3) in (a*, b*) inside a candidate window (`cv2.kmeans`) | The window really holds body, table and maybe stripe | Read the body color off the cluster centre, so the color window adapts per barrel; accept if centres are far enough apart and the stripe cluster is a horizontal band | N: always returns K clusters, needs the same validity test. T: body and table merge | 0.18 ms per 40x60 window (measured) | No |
| SLIC superpixels, then classify by mean chroma | Object boundaries follow color edges at the chosen grid step | Step about one third of the barrel width; compare each superpixel's mean (a*, b*) with the table. Inference: averaging n pixels cuts noise by about √n, which is the dim-light benefit | T: superpixels straddle the boundary. One grid step does not fit all rows | not measured (not installed). Estimate 10–50 ms — unverified | No |
| Mean shift filtering (`cv2.pyrMeanShiftFiltering`) | Color modes are separable at the chosen radii | Smooths noise before thresholding | Slow; merges a low-contrast body into the table | 228 ms measured | **Yes** — rewrites pixels |

## 8. Background-relative thresholds: model the table, then look for "not table"

What the sources say:

- Ulrich and Nourbakhsh classify each pixel "as belonging either to an obstacle or the ground based on its color appearance". The image is smoothed, converted to HSI, and hue and intensity histograms are built from a reference trapezoid of floor in front of the robot. A pixel is an obstacle if its bin count is below a threshold. Assumptions: "Obstacles differ in appearance from the ground", the ground is flat, nothing overhangs. Reported failures: "The color of the yellow leg in the center is too similar to the floor", and a small reference area "incorrectly classifies a highlight as an obstacle" (Ulrich & Nourbakhsh 2000 [full]; 320x260 on a 333 MHz Pentium II).
- RoboCup: HTWK's "field color detection is based on a peak detection in a 2D CbCr-Color-Histogram together with a fast star search/region growing approach", motivated by "changing lighting conditions" that "make it impossible to classify objects solely based on their color" (Nao-Team HTWK 2014 [full]). Härtl et al. replace fixed color tables, which lack "robustness with regard to changing illumination", by color similarity to the running mean of a growing segment (Härtl, Visser & Röfer 2014 [full]).

Inference: the global histogram failed at finding the barrel but is good at finding the table, which is the big peak. Build the (a*, b*) histogram of pixels below the horizon row, take the dominant peak or peaks as table, and call a pixel a candidate if its bin is rare ("not table") and its offset from the table mode points toward orange or toward blue. The model is re-estimated on every frame, so it follows the lamp without any correction of the image.

| Method | Assumes (breaks when) | For the barrels | Fails when | Cost | Pixels changed? |
|---|---|---|---|---|---|
| Table chroma histogram below the horizon, threshold on rarity and direction | The table dominates the area below the horizon and has one or a few colors | As above; feed the candidates to the stripe test | W: adapts by construction. G: glare is "not table" (their highlight failure); the direction test should reject it because glare is near neutral. T: an orange barrel on orange wood shares the table's bins, miss. N: clutter is also "not table". Breaks if the robot faces a wall or a two-tone surface (use several peaks) | 0.96 ms measured (histogram plus backprojection); 11 ms as a numpy Mahalanobis distance | No |

## 9. Hue is noisy at low saturation and low value

What the sources say:

- "hue H and l1l2l3 are (very) unstable near the achromatic axis"; "It is known from Kender [7] that normalized color rgb is undefined at the black point (R = G = B = 0), and that hue H is undefined at the entire achromatic axis (R = G = B)", where "a small perturbation in the RGB-values (e.g., due to sensor noise) will cause a large jump in the transformed values" (Gevers & Stokman 2003 [full]). Kender's 1976 report itself was not opened.
- The same paper propagates sensor noise through the hue formula. The resulting hue uncertainty has the squared chroma term (R² + G² + B² − RG − RB − GB) in its denominator, so it grows without bound toward the gray axis, while the uncertainty of the linear opponent channels o1, o2 is "the same (stable) at all RGB points". Its remedy is a kernel whose width follows the propagated uncertainty, in place of "ad hoc color thresholding" such as dropping all pixels whose saturation and intensity are below 5% of the range (Gevers & Stokman 2003 [full]). That 5% rule is what Gevers and Smeulders used (Gevers & Smeulders 1999 [full]).
- The 1999 paper also shows that hue is invariant to shading and highlights only under white light, and that "all color model values change with a change in illumination color" (Gevers & Smeulders 1999 [full]). I found no discussion of hue noise in its text; that analysis is in the 2003 paper.
- "When brightness is low (V near 0), saturation is also low (S near 0). Hue then becomes quite noisy"; CAMSHIFT ignores hue at very low or high brightness and at low saturation, with thresholds at 10% of the range (Bradski 1998 [full]). "Color information is very noisy at low intensity" and "hue is meaningless at low saturation" (Ulrich & Nourbakhsh 2000 [full]).

Inference for the barrels:

1. The current saturation floors (S ≥ 140, S ≥ 113) are the "ad hoc thresholding" these papers describe. Under a warm lamp the blue's saturation drops below the floor and the pixel is discarded outright rather than counted with less weight.
2. Replace the hard floor with a weight that rises with chroma (weight ∝ chroma² follows from the propagated uncertainty) and sum the evidence over a barrel-sized box before deciding.
3. Do the averaging and the contrast in Cartesian chroma (a*, b* or an opponent pair), where the noise is uniform; use the hue angle only for the final identity check on averaged values.
4. If a per-pixel hue window is kept, make its tolerance depend on saturation and value.

## Most promising for this problem (not already tried)

1. **Body-against-table centre-surround in (a*, b*) with row-scaled boxes** (Section 3). It is the stripe-by-contrast idea one level up and needs no hue window. Test: add it as a candidate stage, judge with `tools/judge.py` and `tools/report.py --gate` on the warm, dim and glare sets, and count boxes on barrel-free frames.
2. **Table model per frame, then "rare and toward orange or blue"** (Section 8). It follows the lamp without touching pixels. Test: measure the offset of barrel pixels from the table mode on labeled home frames under each light, then judge as above.
3. **Ratio-histogram backprojection with a lamp-wide model** (Section 5). The ratio removes the table from a wide window. Test: compare with the patch-widening already tried on the wood-table frames.
4. **Hysteresis with a geometry size cap** (Section 4): strict seeds, loose growth, seeds also from the stripe detector. It cannot fire in a frame with no seeds. Test: count leaks on orange-wood frames and recovered pixels on warm-lamp frames.
5. **Chroma-weighted soft evidence instead of the hard S floor** (Section 9). Test: on dim and warm frames, compare box-mean chroma scores with the current mask-fraction scores for separation between barrel and non-barrel boxes.
6. **Two- or three-cluster split in candidate windows** (Sections 6 and 7), with the validity test, to read each barrel's own body color. Test: check that the estimated body hue tracks the labeled body hue across lights.
7. **MSER on a* and b* as a proposal generator** (Section 6), lower priority at 12 ms per channel. Test: proposal recall on warm and dim frames against the current front end, and proposals per empty frame.

All numbers for these should be chosen on home frames only; test frames and Dave's frames stay for a planned look.

## What I could not verify

- Otsu 1979, Niblack 1986, Sauvola & Pietikäinen 2000, Bernsen 1986, Phansalkar et al. 2011, Canny 1986, Liao et al. 2001 and Kender 1976 were not opened. Their content here comes from the sources named beside each claim.
- Kittler & Illingworth 1986, Xu et al. 2011, Lee et al. 1990 and Chow & Kaneko 1972: abstract only. Whether Otsu was one of Lee's five algorithms is not confirmed. The often-repeated detail that Chow and Kaneko skip sub-images that fail a bimodality test is not in anything I opened.
- Forssén 2007 (MSCR): full text not reachable; only the abstract's opening sentences and OpenCV's note.
- SLIC run time: no figure extracted from the paper and no local measurement; my 10–50 ms is an estimate.
- scikit-image functions were verified in the documentation but not run.
- Quotes from the scikit-image, ImageJ, HIPR2 and MSCR index pages reached me through a fetch tool that summarises pages, so check their exact wording at the URL before reusing them. Quotes from papers tagged [full] and from the OpenCV headers were read directly.
- The hue-uncertainty formula was read from a damaged text extraction of the PDF; check the exact form in the paper before using it.
- A CMU Robotics Institute file path that should hold Ulrich & Nourbakhsh's obstacle paper serves a different paper by the same authors; the AAAI copy below is the right one.

## References

Papers

- Achanta, R., Shaji, A., Smith, K., Lucchi, A., Fua, P., Süsstrunk, S. (2012). SLIC superpixels compared to state-of-the-art superpixel methods. IEEE TPAMI 34(11), 2274–2282. https://doi.org/10.1109/TPAMI.2012.120 — read at https://www.cs.jhu.edu/~ayuille/JHUcourses/VisionAsBayesianInference2022/4/Achanta_SLIC_PAMI2012.pdf
- Adams, R., Bischof, L. (1994). Seeded region growing. IEEE TPAMI 16(6), 641–647. https://doi.org/10.1109/34.295913 — read at https://www.csd.uoc.gr/~hy471/papers/SRG.pdf
- Bernsen, J. (1986). Dynamic thresholding of grey-level images. Proc. 8th ICPR. Not opened.
- Bradley, D., Roth, G. (2007). Adaptive thresholding using the integral image. Journal of Graphics Tools 12(2), 13–21. https://doi.org/10.1080/2151237X.2007.10129236 — read at https://people.scs.carleton.ca/~roth/iit-publications-iti/docs/gerh-50002.pdf
- Bradski, G. R. (1998). Computer vision face tracking for use in a perceptual user interface. Intel Technology Journal, Q2 1998. Read at http://opencv.jp/opencv-1.0.0_org/docs/papers/camshift.pdf
- Canny, J. (1986). A computational approach to edge detection. IEEE TPAMI 8, 679–698. https://doi.org/10.1109/TPAMI.1986.4767851 — not opened.
- Chow, C. K., Kaneko, T. (1972). Automatic boundary detection of the left ventricle from cineangiograms. Computers and Biomedical Research 5(4), 388–410. https://doi.org/10.1016/0010-4809(72)90070-5 — abstract only.
- Comaniciu, D., Meer, P. (2002). Mean shift: a robust approach toward feature space analysis. IEEE TPAMI 24(5), 603–619. Read at https://courses.csail.mit.edu/6.869/handouts/PAMIMeanshift.pdf (record: https://dblp.uni-trier.de/rec/journals/pami/ComaniciuM02.html)
- Forssén, P.-E. (2007). Maximally stable colour regions for recognition and matching. CVPR 2007. https://doi.org/10.1109/CVPR.2007.383120 — abstract at https://mlanthology.org/cvpr/2007/forssen2007cvpr-maximally
- Gevers, T., Smeulders, A. W. M. (1999). Color-based object recognition. Pattern Recognition 32, 453–464. Read at https://staff.fnwi.uva.nl/th.gevers/pub/GeversPR99.pdf
- Gevers, T., Stokman, H. (2003). Robust histogram construction from color invariants for object recognition. IEEE TPAMI 25(10), October 2003 (page numbers not verified). Read at https://staff.science.uva.nl/th.gevers/pub/GeversPAMI03.pdf
- Härtl, A., Visser, U., Röfer, T. (2014). Robust and efficient object recognition for a humanoid soccer robot. RoboCup symposium paper (proceedings volume not verified). Read at https://www.informatik.uni-bremen.de/kogrob/papers/RC-Haertl-etal-14.pdf
- Itti, L., Koch, C., Niebur, E. (1998). A model of saliency-based visual attention for rapid scene analysis. IEEE TPAMI 20(11), 1254–1259. https://doi.org/10.1109/34.730558 — read at https://hasler.ece.gatech.edu/Courses/MachineLearning/FoundationalPapers/Itti_Koch_Neiber1998.pdf
- Kender, J. R. (1976). Saturation, hue, and normalized color: calculation, digitization effects, and use. Technical report, Carnegie-Mellon University. Not found online; cited through Gevers & Stokman 2003.
- Kittler, J., Illingworth, J. (1986). Minimum error thresholding. Pattern Recognition 19(1), 41–47. https://doi.org/10.1016/0031-3203(86)90030-0 — abstract only.
- Lee, S. U., Chung, S. Y., Park, R. H. (1990). A comparative performance study of several global thresholding techniques for segmentation. Computer Vision, Graphics, and Image Processing 52, 171–190. https://doi.org/10.1016/0734-189X(90)90053-X — abstract only.
- Liao, P.-S., Chen, T.-S., Chung, P.-C. (2001). A fast algorithm for multilevel thresholding. Journal of Information Science and Engineering 17(5), 713–727. Not opened; cited by the scikit-image documentation.
- Lindeberg, T. (1998). Feature detection with automatic scale selection. International Journal of Computer Vision 30(2), 77–116. https://doi.org/10.1023/A:1008045108935 — read at https://people.kth.se/~tony/papers/cvap198.pdf
- Matas, J., Chum, O., Urban, M., Pajdla, T. (2002). Robust wide baseline stereo from maximally stable extremal regions. BMVC 2002. https://doi.org/10.5244/C.16.36 — read at https://bmva-archive.org.uk/bmvc/2002/papers/113/full_113.pdf
- Nao-Team HTWK (2014). Team Research Report, December 2014. https://robots.htwk-leipzig.de/fileadmin/portal/m_nao/Publikationen/TRR_2014.pdf
- Niblack, W. (1986). An Introduction to Digital Image Processing. Prentice-Hall. Not opened.
- Otsu, N. (1979). A threshold selection method from gray-level histograms. IEEE Trans. Systems, Man, and Cybernetics 9(1), 62–66. https://doi.org/10.1109/TSMC.1979.4310076 — not opened.
- Phansalkar, N., et al. (2011). Adaptive local thresholding for detection of nuclei in diversity stained cytology images. ICCSP 2011, 218–220. https://doi.org/10.1109/ICCSP.2011.5739305 — not opened.
- Sauvola, J., Pietikäinen, M. (2000). Adaptive document image binarization. Pattern Recognition 33(2), 225–236. https://doi.org/10.1016/S0031-3203(99)00055-2 — not opened.
- Sezgin, M., Sankur, B. (2004). Survey over image thresholding techniques and quantitative performance evaluation. Journal of Electronic Imaging 13(1), 146–168. https://doi.org/10.1117/1.1631315 (the PDF itself prints DOI 10.1117/1.1631316) — read from an archived copy of the author's PDF, http://www.busim.ee.boun.edu.tr/~sankur/SankurFolder/Threshold_survey.pdf
- Shafait, F., Keysers, D., Breuel, T. M. (2008). Efficient implementation of local adaptive thresholding techniques using integral images. Document Recognition and Retrieval XV, Proc. SPIE 6815. https://doi.org/10.1117/12.767755 — read at https://www-live.dfki.de/fileadmin/user_upload/import/2676_FsDkTmbEfficientImplSpie2008.pdf
- Swain, M. J., Ballard, D. H. (1991). Color indexing. International Journal of Computer Vision 7(1), 11–32. https://doi.org/10.1007/BF00130487 — read at https://www.cs.utexas.edu/~dana/Swain1.pdf
- Ulrich, I., Nourbakhsh, I. (2000). Appearance-based obstacle detection with monocular color vision. AAAI-00, 866–871. Read at https://cdn.aaai.org/AAAI/2000/AAAI00-133.pdf
- Wolf, C., Jolion, J.-M. (2004). Extraction and recognition of artificial text in multimedia documents. Pattern Analysis and Applications 6(4), 309–326. https://doi.org/10.1007/s10044-003-0197-7 — read at https://liris.cnrs.fr/Documents/Liris-753.pdf
- Xu, X., Xu, S., Jin, L., Song, E. (2011). Characteristic analysis of Otsu threshold and its applications. Pattern Recognition Letters 32(7), 956–961. https://doi.org/10.1016/j.patrec.2011.01.021 — abstract and highlights only.

Documentation and source

- OpenCV 4.x `imgproc.hpp` (adaptiveThreshold, threshold, integral, morphology types, calcBackProject, floodFill, pyrMeanShiftFiltering): https://github.com/opencv/opencv/blob/4.x/modules/imgproc/include/opencv2/imgproc.hpp (the rendered pages on docs.opencv.org refused the fetch, so I read the header the pages are generated from)
- OpenCV 4.x `features2d.hpp` (MSER): https://github.com/opencv/opencv/blob/4.x/modules/features2d/include/opencv2/features2d.hpp
- OpenCV 4.x `video/tracking.hpp` (meanShift, CamShift): https://github.com/opencv/opencv/blob/4.x/modules/video/include/opencv2/video/tracking.hpp
- OpenCV contrib `ximgproc.hpp` (niBlackThreshold) and `ximgproc/slic.hpp`: https://github.com/opencv/opencv_contrib/blob/4.x/modules/ximgproc/include/opencv2/ximgproc.hpp and https://github.com/opencv/opencv_contrib/blob/4.x/modules/ximgproc/include/opencv2/ximgproc/slic.hpp
- scikit-image `skimage.filters` (threshold_local, threshold_niblack, threshold_sauvola, threshold_multiotsu, apply_hysteresis_threshold): https://scikit-image.org/docs/stable/api/skimage.filters.html
- scikit-image `skimage.filters.rank` (local Otsu): https://scikit-image.org/docs/stable/api/skimage.filters.rank.html
- scikit-image `skimage.morphology` (white_tophat, black_tophat, reconstruction): https://scikit-image.org/docs/stable/api/skimage.morphology.html
- scikit-image `skimage.segmentation` (slic, flood): https://scikit-image.org/docs/stable/api/skimage.segmentation.html
- ImageJ Auto Local Threshold (Bernsen, Phansalkar, local Otsu): https://imagej.net/imagej-wiki-static/Auto_Local_Threshold
- HIPR2 (Hypermedia Image Processing Reference), Adaptive Thresholding: https://homepages.inf.ed.ac.uk/rbf/HIPR2/adpthrsh.htm
