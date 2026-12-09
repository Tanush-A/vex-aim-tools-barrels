> Part of `../RESEARCH-2026-12-09.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some name things already tried; the summary sorts that out.

# Part 1: Color constancy, applied to the two-colored barrels

Research report, 2026-12-09. Web research against primary sources; nothing in the repository was changed. Section 12 lists what could not be verified.

How to read it:

- A reference tag such as [Gij11] points to the reference list in section 14. Each entry there says how much of the source was opened (full text, abstract only, or not opened).
- A sentence starting "Inference:" is my own reasoning about the barrel problem, not something a source says.
- Costs marked "measured" come from one timing run on this laptop (section 11). They time my own short OpenCV/numpy versions, not the authors' code. Costs marked "reported" are quoted from a paper. Costs marked "estimate" are guesses.

## 0. Bottom line

1. Under the diagonal (von Kries) model, the per-channel ratio between two surfaces under the same light does not depend on the light, the white balance gains or the exposure. The stripe-by-contrast rule that already works is the ordinal form of this ("redder than the body"). The quantitative form ("redder by the amount the two paints predict, in all three channels") is the main idea not yet tried.
2. Gray world and white patch failed for reasons the literature states plainly: they need the scene average, or the scene maximum, to be neutral, and a colored table breaks that.
3. Two families do not depend on the scene average and are untried here: gray-pixel methods, and illuminant classification over a few pre-fit lights (the RoboCup approach).
4. Any estimate can be used decision-only: move the hue and saturation windows, leave the pixels alone.
5. The literature estimates the light on linear data. The camera's output is nonlinear, so a diagonal correction on it is approximate at best [Afi19].

## 1. The diagonal model and what a known pair gives you

Source. The survey writes the correction as a diagonal matrix that maps colors under the unknown light to colors under the canonical light, calls it the "diagonal transform or von Kries Model", and notes it "underpins many color constancy algorithms" [Gij11]. Finlayson, Drew and Funt show a diagonal matrix supports "nearly optimal color constancy" once the sensors are moved to a suitable basis, and record the earlier doubt (West and Brill; D'Zmura and Lennie) that for given sensors it holds only for restricted spectra [FDF94]. Funt and Finlayson say the coefficient model "does not hold in general—in fact it is surprising that it holds at all—but it has a long history" [FF95]. Gevers and Smeulders: it "holds exactly in the case of narrow-band sensors" [GS99].

Source. Funt and Finlayson assume "the ratio of sensor responses across a color boundary remains unaffected by changes in the incident illumination" and index on derivatives of the logarithm of the colors instead of running color constancy first [FF95]. Gevers and Smeulders define cross-channel ratios between two locations, for example m1 = (R1·G2)/(R2·G1), and report that it was the only tested feature insensitive to a change of illuminant color, while hue and normalized rgb degraded "drastically" even for a slight change [GS99].

Inference (the pair test). Write a pixel as c = D·r, with r the color under the reference light and D = diag(dR, dG, dB) holding light, white balance and exposure together. For the stripe s and the body b of one barrel:

- Per channel, s_k / b_k = r_s,k / r_b,k. In logs, Δ = log s − log b is a fixed 3-vector Δ_ref for each barrel type, whatever D is.
- Two RGB measurements give 6 numbers and D has 3 unknowns, so 3 numbers are left to test. If the two regions may differ in shading, subtract the mean of Δ and 2 numbers remain (these are m1 and m2).
- Hypothesis test: a candidate (stripe region, body region) is barrel-like if Δ_obs is close to Δ_ref. Then the implied gains d_k = b_k / r_b,k must be a plausible light, and all barrels in the frame should imply about the same d.

Caveats: the model is approximate for broad sensors [FDF94]; the camera output is nonlinear (section 10); clipping, noise in dim light, glare on the paint and mixed pixels on a far stripe all move the ratios.

## 2. Human color constancy

Source.

- von Kries adaptation is "a simple independent adjustment of the sensor responses", a coefficient rule [FDF94].
- Relational constancy: observers have "a limited and variable ability to match coloured surfaces" across lights, but discriminate illuminant changes from reflectance changes fast and reliably; ratios of cone excitations from different surfaces are "statistically almost invariant under changes in illumination" [FN94].
- How constant: with natural scenes the constancy index ran from 0.69 to 0.97 over 21 scenes, and 43% of its variance was explained by deviations in spatial cone-excitation ratios [FAN06]. Under nearly natural viewing, constancy could be moved between 11% and 83% by changing the stimulus, and none of three classic mechanisms alone (local adaptation, adaptation to the spatial mean, adaptation to the most intense region) explained it [KB99].
- Memory: fruit images looked gray only when shifted opposite to their typical color [Han06].
- The survey summarizes that human constancy is suggested to be "relational rather than absolute" and that observers may not judge the illuminant explicitly, which would make the two-stage setup (estimate the light, then correct) "not appropriate" [Gij11].
- Foster's 2011 review [Fos11] is the anchor for this field; I could open only its abstract (section 12).

Fields, for cone ratios used as a method:

1. Assumes: one light over both surfaces; diagonal model. Breaks at a shadow edge, under mixed light, with highlights.
2. Barrels: section 1; the pair is the unit, no illuminant estimate needed.
3. Fails: dim light (noise in the ratio), glare on the barrel, far stripes of a few pixels. Robust to a colored table and to frames with no barrels, because it never uses the scene average.
4. Cost: measured 0.7 ms for an integral image plus 2000 box-pair ratios.
5. Decision only.

## 3. Retinex

Source.

- Land and McCann 1971: three independent systems, one lightness image per waveband; the ratio at two adjacent points "can both detect an edge and eliminate the effect of nonuniform illumination"; ratios are multiplied along paths (the "sequential product"), ratios near 1 are thresholded away so gradual light changes are ignored, and the product is reset whenever it exceeds 1, which normalizes to the brightest area on the path [LM71]. Ebner calls the per-channel maximum version "the white-patch retinex algorithm" [Ebn04].
- Land 1986 gives "a relatively simple alternative technique" [Lan86], which Rahman, Jobson and Woodell describe as "a center/surround spatial form" [RJW].
- Multiscale retinex: R_i = Σ_k W_k (log I_i − log(F_k * I_i)) with Gaussian surrounds at three scales (narrow, medium, wide) [RJW]. It "fails to produce good color rendition for a class of images that contain violations of the gray-world assumption implicit to the theoretical foundation of the retinex"; color restoration fixes this "at the cost of a modest dilution in color consistency" [Job97]. Scenes dominated by one color "are forced to be gray by the retinex computation" [RJW].

Fields:

1. Assumes: light varies smoothly, reflectance changes at edges; path form assumes the brightest area is white, center-surround form assumes the local average is gray.
2. Barrels: a center-surround output is "pixel relative to its neighborhood". Inference: the stripe-by-contrast stage is already a one-dimensional center-surround at the geometry-predicted scale, which is the useful part of retinex without rewriting the frame.
3. Fails: on a table near barrel color the surround is barrel-colored, so the barrel is pushed toward gray (the stated monochrome failure). Glare becomes the path maximum. In dim light the logarithm amplifies noise (inference).
4. Cost: measured 111 ms (one scale, sigma 80, full resolution, float) and 463 ms (three scales). Computing surrounds at quarter resolution would cut this by more than ten times (estimate). No OpenCV function found.
5. Changes the image. A decision-only version uses the surround as a local reference in a contrast score.

## 4. Gray world, white patch, Shades of Gray, Gray Edge

Source.

- Gray world: the average reflectance is achromatic [Buc80, as described in Wei07 and Gij11]. It is "sensitive to large uniformly colored surfaces" [Gij11].
- White patch (max-RGB): the maximum response per channel comes from a perfect reflector [Gij11]. The maximum is "a fragile measure", "unreliable when pixel are clipped" [FT04].
- Shades of Gray: both are Minkowski norms (p = 1 and p = ∞); on the Simon Fraser set "the L6 norm performs best" [FT04].
- Gray Edge: "the average of the reflectance differences in a scene is achromatic"; one framework with derivative order n, norm p and smoothing σ covers all of the above. Median angular error on the SFU indoor set: gray world 7.0°, Shades of Gray 3.7°, second-order Gray Edge 2.7°, gamut mapping 2.9°. The best norm depends on the data (p = 1 on real-world video, 6 to 15 on the indoor sets). These methods are "computed extremely fast" and are used in consumer cameras [Wei07].
- The survey: static methods are fast and simple, but "inaccurate parameter selection can severely reduce the performance" [Gij11].

Fields:

1. Assumes: a neutral statistic exists (mean, maximum, norm, or mean edge).
2. Barrels: none uses the known colors. Inference: Gray Edge is the one variant not yet tried, and edges between a wood table and a barrel are colored edges, so a table near barrel color biases it too, though less than it biases the mean.
3. Fails: colored tables (all of them); glare and clipping (white patch, high p); dim light (edge noise). Frames with no barrels are fine.
4. Cost, measured: gray world estimate 0.06 ms; Shades of Gray p = 6, 7 ms; Gray Edge 6 to 10 ms; rewriting the frame with per-channel lookup tables 0.4 ms. OpenCV (contrib module xphoto): `createGrayworldWB` (gray world using only pixels under a saturation threshold), `createSimpleWB` (stretches each channel, ignoring the top and bottom p%), `createLearningBasedWB` (features and model after Cheng et al. 2015), `applyChannelGains` [OCVx]. The project's installed cv2 5.0.0 has no `xphoto`, so these were not timed.
5. Changes the image as usually run. Decision-only form: apply the inverse gains to the two reference colors and recompute the windows. Inference: an exact recast gives the same mask as rewriting pixels; the gain is that the shift can be clamped to plausible lights and the default path stays pixel-exact.

## 5. Gamut mapping and color by correlation

Source.

- Forsyth: colors under the canonical light lie in a convex gamut; find all diagonal maps that take the image gamut inside it, then pick one (originally the largest trace). "A null solution can occur if the diagonal model fails" [For90, as described in Gij11].
- Gamut-constrained illuminant estimation "reduces the problem of illuminant estimation to illuminant classification" over a limited set of lights. Color by correlation replaces the gamut with a correlation matrix per candidate light and returns a probability for each [Gij11, FHH01].
- Gamut methods have "potential high accuracy" but need care in implementation and preprocessing [Gij11], and an image database under a known light [Wei07].

Fields:

1. Assumes: uniform light, diagonal model, enough distinct colors.
2. Barrels: Inference: the canonical gamut can be just the two paints. Each candidate pair then yields a small feasible set of D (section 1), and an empty set is a rejection. At frame level, classify the light among a few trained classes and load that class's windows.
3. Fails: few colors, clipped glare, mixed light.
4. Cost: classification by a 2-D chromaticity histogram match, about 1 ms (estimate). Full 3-D convex-hull mapping, tens of ms (estimate). No OpenCV function found.
5. Decision only when used as classification.

## 6. Local and multi-illuminant estimation

Source.

- Ebner: each pixel keeps a running local average exchanged with its four neighbors; output = pixel / (2 × local average). It "works well for smooth transitions of the illuminant but fails for sharp transitions", and "If an object contains only a limited number of colors then this algorithm will not work" [Ebn04; journal version Ebn09].
- Gijsenij, Lu and Gevers: estimate per patch, cluster the estimates, back-project, correct per pixel; up to about 30% less error when two lights differ by more than 1°, otherwise the same as global methods; patch size 2 to 5% of the image dimensions when uncalibrated [GLG12].
- Bleier et al.: five estimators applied per superpixel; a superpixel "with mainly only one color undermines such algorithms"; fusion by regression was best [Ble11].

Fields:

1. Assumes: light constant inside a patch and each patch has enough color variety.
2. Barrels: Inference: at barrel scale a patch holds one barrel and table, so the local average is the table. The method then measures "barrel relative to table", which is useful as a contrast feature and harmful as a correction.
3. Fails: tables near barrel color, sharp shadow edges, glare patches.
4. Cost, measured: local average at quarter resolution 2.4 ms; full-resolution Gaussian 78 ms.
5. Changes the image as published; use it as a feature instead.

## 7. Specular and dichromatic methods

Source.

- Shafer: two kinds of reflection, interface and body, each "a relative spectral distribution and a geometric scale factor" [Sha84].
- Lee: in an ideal case "two surfaces of different colors will be sufficient" to compute the illuminant chromaticity from highlights [Lee86].
- Tan, Nishino and Ikeuchi: in highlight pixels, chromaticity c = p · (1 / ΣI) + Γ, a line whose intercept Γ is the illuminant chromaticity, found with a Hough transform. Their tests used a camera with gamma off and verified linear, convex objects to avoid interreflection, and "excluded saturated pixels" [Tan03; journal version Tan04].
- The survey: "retrieving the specular reflections is challenging and color clipping can occur", and physics-based methods are "less accurate" [Gij11]. On real benchmark photos the inverse-intensity method had a median error of 13.6°, the same as doing nothing [Yan15, Table 1].

Fields:

1. Assumes: dielectric surfaces whose highlight has the light's color; linear, unclipped pixels.
2. Barrels: Inference: glare on a dark glossy table is nearly pure interface reflection (the dark body term is near zero), so the unclipped rim of a glare region samples the light's color as the camera rendered it. A glossy barrel under glare moves along a line from its body color toward that color, losing saturation, which predicts how the window should stretch.
3. Fails: clipped glare (likely on an 8-bit auto-exposed camera), no highlights in the frame, several lights.
4. Cost: a few ms on thresholded bright pixels (estimate).
5. Decision only.

## 8. Gray-pixel methods

Source.

- Yang, Gao and Li: most natural images contain some nearly gray pixels. In log space, local contrast (3×3 standard deviation) is equal in the three channels for a gray pixel and must be nonzero; dark and isolated pixels are down-weighted; the best 0.01% of pixels are averaged. It "may exhibit poor performance on the images that contain quite few detectable grey pixels". Reported 0.88 s and 2.33 s per image of about 1500×2000 in unoptimized MATLAB [Yan15].
- Qian et al.: a grayness index derived from the dichromatic model, the norm of the local contrast of log R − log(R+G+B) and of log B − log(R+G+B); flat patches are discarded; top 0.1%. Assumes a linear sensor with no saturation. Reported about 0.4 s for a 1080p image in non-optimized Matlab, and "a noticeable heavy tail" in its errors [Qia19].

Fields:

1. Assumes: some textured neutral surface is visible.
2. Barrels: gives a frame illuminant estimate that ignores large colored surfaces, because the table is simply not selected. Inference: use it decision-only, and as the reference that the pair-implied gains of section 1 must agree with.
3. Fails: no gray anything in view (pale wood filling the frame); dim light, where noise makes false contrast (inference); glare rims may be selected, which is harmless if they are neutral. Frames with no barrels are fine.
4. Cost: measured 16 ms for a Yang-style version. No OpenCV function found.
5. Decision only if used to move windows.

## 9. Known-object and reference-based constancy

Source.

- Bianco and Schettini estimate the light from skin regions of detected faces and switch between global and spatially varying correction [BS14].
- Funt and Finlayson note the option of placing patches of known reflectance in the scene, and that a single known white patch "will not work well in general because illumination usually varies spatially" [FF95].
- RoboCup, Sridharan and Stone: (a) keep one color map per illumination class (bright, intermediate, dark), compare the frame's (r, g) histogram with stored samples by KL divergence, and switch maps after enough consecutive agreeing frames; about 25 frames per second on the robot; KL is "less affected by images with large amounts of a single color" [SS05]. (b) Use known color-coded objects at known positions as labeled pixels to learn the color map with no hand labels, in under five minutes, and relearn when the light changes [SS07].

Fields:

1. Assumes: the reference object is found before its color is trusted.
2. Barrels: the barrels are the reference. A barrel found by contrast yields D for its neighborhood. Self-calibration from found barrels was already tried with little gain. Inference: the untried use is the reverse direction, as a test of each hypothesis (does one plausible D explain the pair, and do all pairs in the frame agree?).
3. Fails: frames with no barrels (nothing to calibrate from, so a scene-based fallback is needed); a first detection that is wrong.
4. Cost: under 1 ms after detection (measured for the ratio step).
5. Decision only.

## 10. Camera auto white balance, auto exposure and gamma

Source.

- A camera applies white balance as a diagonal matrix on raw data and then a nonlinear, camera-specific rendering: I_sRGB = f(T · D_WB · I_raw). Because of that, "attempting to correct it using a diagonal matrix will not work", and a 2.2 gamma "does not reflect the true nature" of f [Afi19].
- The survey ran everything on linear images, "basically the only logical option", and found gamma made estimates more chromatic and errors higher [Gij11]. Tan and Qian assume linear data [Tan03, Qia19]. Ebner applied a 2.2 gamma before and its inverse after [Ebn04].
- Ordinary hue is invariant to brightness but not to gamma, and cameras may apply "a scene dependent gamma"; a ratio in log RGB cancels both, giving a hue defined as an angle in a log opponent space. It is not invariant to illuminant color [FS01].
- OpenCV's HSV: V = max, S = (V − min)/V, H piecewise by the largest channel and halved for 8-bit; the conversion does no linearization [OCVc].

Inference.

- Auto white balance and auto exposure are extra diagonal gains, so the ratios of section 1 cancel them along with the light. This is the main reason to prefer ratios on a camera that cannot be controlled.
- Camera white balance is typically a gray-world-like estimate [Wei07 says low-level methods are used in consumer cameras], so an orange table pulls it toward blue. That would explain casts that change from frame to frame with scene content.
- Estimate in approximately linear RGB (inverse sRGB lookup, 0.2 ms measured) and apply decision-only. In log space a pure power law multiplies Δ by a constant, so learn Δ_ref in the same encoding the test uses. Clipping and tone-curve shoulders break this.
- In dim light the black level and noise lift the minimum channel, which lowers S (inference).

## 11. Cost table

Measured once on this laptop (Apple M1 Pro, OpenCV 5.0.0, numpy 2.5.3, 10 threads), synthetic 640×480 8-bit frame, median of 40 runs (15 for the retinex and full-resolution local average rows, 8 for multiscale retinex).

| Operation | ms |
|---|---|
| Baseline: BGR to HSV plus two `inRange` | 0.6 |
| Gray world estimate (`cv2.mean`) | 0.06 |
| Rewrite frame with gains: lookup table / float multiply | 0.4 / 3.1 |
| White patch estimate (99th percentile, numpy) | 5.5 |
| Shades of Gray, p = 6 | 7.3 |
| Gray Edge, sigma 2: p = 1 / p = 6 | 6.0 / 10.1 |
| Single-scale retinex, sigma 80, full resolution | 111 |
| Multiscale retinex, sigma 15, 80, 250 | 463 |
| Local space average color: quarter resolution / full | 2.4 / 78 |
| Gray-pixel index, Yang-style, top 0.1% | 15.6 |
| sRGB to linear by lookup table | 0.2 |
| Integral image plus 2000 box-pair log ratios | 0.7 |

The timing script was a throwaway and is not kept. The three retinex sigmas are my choice for the benchmark, not verified against [Job97].

## 12. What I could not verify

- Foster 2011: full text refused (PhilArchive, Manchester, ScienceDirect, CORE). Only the abstract was read, so no figure in section 2 comes from it.
- Abstract only: Foster and Nascimento 1994, Foster et al. 2006, Kraft and Brainard 1999, Hansen et al. 2006, Land 1986, Jobson et al. 1997, Lee 1986, Bianco and Schettini 2014, Hordley 2006, Tan et al. 2004 (the CVPR 2003 version was read in full).
- Not opened at all: Buchsbaum 1980, Forsyth 1990, Land 1977, Finlayson, Hordley and Hubel 2001 (repository abstract snippet only), Ebner 2009 and Ebner's 2007 book. Statements about them rest on the survey and on later papers, as tagged.
- Shafer: the 1984 technical report was read as page scans (title and abstract pages); the 1985 journal version was not opened.
- Funt and Finlayson 1995: first two pages read as scans.
- The venue and year of [RJW] are not printed in the copy I read.
- The equations of [FS01] did not extract, so the log-opponent hue is described in words only.
- The xphoto functions are confirmed in the OpenCV header but were not run. "No OpenCV function found" for the other methods is from not finding one, not from an exhaustive search.
- Tables II and III of the survey did not extract; comparison numbers are from [Wei07] and [Yan15].

## 13. Most promising, restricted to what has not been tried

1. Quantitative pair-ratio score (section 1). Why: it cancels light, white balance and exposure at once and uses both known paints. Test: fit Δ_ref on the daylight home frames, then on training frames compare the residual for labeled barrels against stripe-like clutter pairs, per lighting condition.
2. Implied-light plausibility and agreement (sections 1, 5, 9). Why: an orange object beside a blue one rarely implies a light on the daylight-to-lamp locus. Test: plot implied log gains of labeled barrels and of false boxes; adopt only if the barrels form a tight band.
3. Gray-pixel illuminant estimate used decision-only (section 8). Why: it ignores colored tables, the stated failure of gray world. Test: on labeled frames, compare the predicted barrel hue and saturation with the measured ones, against the gray-world and brightest-5% estimates already logged.
4. Illuminant classification with a few pre-fit windows (sections 5, 9). Why: it works on frames with no barrels and changes no pixel. Test: leave-one-scene-out over training frames, scoring both class accuracy and `tools/judge.py` with the selected windows.
5. Log-ratio features for the contrast stage (section 10): measure "redder or bluer than the body" as differences of log(R/G) and log(R/B) instead of HSV hue. Test: swap the feature in an experiment copy of `contrast.py` and compare margins across warm, dim and daylight frames.
6. Glare as a sample of the light (section 7), lowest priority. Test: on glare frames, check that unclipped rim pixels agree with the gray-pixel estimate before building anything.

Not recommended: Gray Edge, retinex or local-average correction as image rewrites. Their stated failure cases (colored surfaces, monochrome regions) are this project's ordinary scenes.

## 14. References

Access: F = full text read, A = abstract only, N = not opened (found in search or cited through another source).

- [Afi19] Afifi, Price, Cohen, Brown (2019). When Color Constancy Goes Wrong: Correcting Improperly White-Balanced Images. CVPR. F. https://openaccess.thecvf.com/content_CVPR_2019/papers/Afifi_When_Color_Constancy_Goes_Wrong_Correcting_Improperly_White-Balanced_Images_CVPR_2019_paper.pdf
- [Ble11] Bleier, Riess, Beigpour, Eibenberger, Angelopoulou, Tröger, Kaup (2011). Color constancy and non-uniform illumination: Can existing algorithms work? ICCV Workshops, 774–781. F. https://faui1-files.cs.fau.de/public/publications/mmsec/2011-Bleier-CCA.pdf
- [BS14] Bianco, Schettini (2014). Adaptive Color Constancy Using Faces. IEEE TPAMI 36(8), 1505–1518. A. https://doi.org/10.1109/TPAMI.2013.2297710
- [Buc80] Buchsbaum (1980). A spatial processor model for object colour perception. J. Franklin Institute 310(1), 1–26. N. https://doi.org/10.1016/0016-0032(80)90058-7
- [Ebn04] Ebner (2004). A parallel algorithm for color constancy. J. Parallel and Distributed Computing (author preprint dated 2003; volume and pages not checked). F. https://stubber.math-inf.uni-greifswald.de/~ebner/resources/uniWu/colorJPDC.pdf
- [Ebn09] Ebner (2009). Color constancy based on local space average color. Machine Vision and Applications. N. https://doi.org/10.1007/s00138-008-0126-2
- [Ebn07] Ebner (2007). Color Constancy. Wiley-IS&T series, ISBN 978-0-470-05829-9. N. https://doi.org/10.1002/9780470510490
- [FAN06] Foster, Amano, Nascimento (2006). Color constancy in natural scenes explained by global image statistics. Visual Neuroscience 23(3-4), 341–349. A. https://doi.org/10.1017/S0952523806233455
- [FDF94] Finlayson, Drew, Funt (1994). Color constancy: generalized diagonal transforms suffice. JOSA A 11(11), 3011–3019. F (first pages). https://www2.cs.sfu.ca/~colour/publications/JOSA-1994/JOSA-1994.pdf
- [FF95] Funt, Finlayson (1995). Color Constant Color Indexing. IEEE TPAMI 17(5), 522–529. F (pages 522–523). https://www2.cs.sfu.ca/~colour/publications/IEEE_TPAMI-1995/index.html
- [FHH01] Finlayson, Hordley, Hubel (2001). Color by correlation: a simple, unifying framework for color constancy. IEEE TPAMI 23(11), 1209–1221. N. https://doi.org/10.1109/34.969113
- [FN94] Foster, Nascimento (1994). Relational colour constancy from invariant cone-excitation ratios. Proc. Royal Society B 257(1349), 115–121. A. https://doi.org/10.1098/rspb.1994.0103
- [For90] Forsyth (1990). A novel algorithm for color constancy. Int. J. Computer Vision 5(1), 5–35. N. https://doi.org/10.1007/BF00056770
- [Fos11] Foster (2011). Color constancy. Vision Research 51(7), 674–700. A. https://doi.org/10.1016/j.visres.2010.09.006
- [FS01] Finlayson, Schaefer (2001). Hue that is invariant to brightness and gamma. BMVC. F. https://bmva-archive.org.uk/bmvc/2001/papers/40/accepted_40.pdf
- [FT04] Finlayson, Trezzi (2004). Shades of Gray and Colour Constancy. IS&T/SID 12th Color Imaging Conference, 37–41. F. https://library.imaging.org/cic/articles/12/1/art00008
- [Gij11] Gijsenij, Gevers, van de Weijer (2011). Computational Color Constancy: Survey and Experiments. IEEE TIP 20(9), 2475–2489. F. https://staff.fnwi.uva.nl/th.gevers/pub/GeversTIP11.pdf
- [GLG12] Gijsenij, Lu, Gevers (2012). Color Constancy for Multiple Light Sources. IEEE TIP 21(2), 697–707. F. https://staff.fnwi.uva.nl/th.gevers/pub/GeversTIP12-2.pdf
- [GS99] Gevers, Smeulders (1999). Color-based object recognition. Pattern Recognition 32, 453–464. F. https://staff.fnwi.uva.nl/th.gevers/pub/GeversPR99.pdf
- [Han06] Hansen, Olkkonen, Walter, Gegenfurtner (2006). Memory modulates color appearance. Nature Neuroscience 9(11), 1367–1368. A. https://doi.org/10.1038/nn1794
- [Hor06] Hordley (2006). Scene illuminant estimation: past, present, and future. Color Research & Application 31(4), 303–314. A. https://doi.org/10.1002/col.20226
- [Job97] Jobson, Rahman, Woodell (1997). A multiscale retinex for bridging the gap between color images and the human observation of scenes. IEEE TIP 6(7), 965–976. A. https://doi.org/10.1109/83.597272
- [KB99] Kraft, Brainard (1999). Mechanisms of color constancy under nearly natural viewing. PNAS 96(1), 307–312. A. https://doi.org/10.1073/pnas.96.1.307
- [Lan77] Land (1977). The Retinex Theory of Color Vision. Scientific American 237(6), 108–128. N. https://ni.cmu.edu/~tai/cp_papers/E.Land_Retinex_Theory_ScientifcAmerican.pdf
- [Lan86] Land (1986). An alternative technique for the computation of the designator in the retinex theory of color vision. PNAS 83(10), 3078–3080. A. https://doi.org/10.1073/pnas.83.10.3078
- [Lee86] Lee (1986). Method for computing the scene-illuminant chromaticity from specular highlights. JOSA A 3(10), 1694–1699. A. https://opg.optica.org/abstract.cfm?URI=josaa-3-10-1694
- [LM71] Land, McCann (1971). Lightness and Retinex Theory. JOSA 61(1), 1–11. F. https://cs.jhu.edu/~misha/ReadingSeminar/Papers/Land71.pdf
- [OCVc] OpenCV. Color conversions (imgproc documentation source). F. https://github.com/opencv/opencv/blob/4.x/modules/imgproc/doc/colors.markdown
- [OCVx] OpenCV contrib. xphoto white balance header, and its bibliography entry Cheng2015 (Cheng, Price, Cohen, Brown, Effective learning-based illuminant estimation using simple features, CVPR 2015). F. https://github.com/opencv/opencv_contrib/blob/4.x/modules/xphoto/include/opencv2/xphoto/white_balance.hpp (rendered docs: https://docs.opencv.org/4.x/d9/dcd/white__balance_8hpp.html, found in search, refused my fetch)
- [Qia19] Qian, Kämäräinen, Nikkanen, Matas (2019). On Finding Gray Pixels. CVPR. F. https://arxiv.org/pdf/1901.03198
- [RJW] Rahman, Jobson, Woodell. Retinex Processing for Automatic Image Enhancement (venue and year not confirmed). F. https://cs.wellesley.edu/~cs332/imageEnhance.pdf
- [Sha84] Shafer (1984). Using Color to Separate Reflection Components. University of Rochester TR 136; journal version Color Research & Application 10(4), 210–218, 1985 (https://doi.org/10.1002/col.5080100409, N). F (abstract pages, scans). https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemId=2464&itemFileId=3408
- [SS05] Sridharan, Stone (2005). Towards Illumination Invariance in the Legged League. RoboCup 2004, Springer, 196–208. F. https://www.cs.utexas.edu/~AustinVilla/papers/LNAI2004-vision.pdf
- [SS07] Sridharan, Stone (2007). Structure-Based Color Learning on a Mobile Robot under Changing Illumination. Autonomous Robots. F. https://www.cs.utexas.edu/~AustinVilla/papers/AURO07-mohan.pdf
- [Tan03] Tan, Nishino, Ikeuchi (2003). Illumination Chromaticity Estimation using Inverse-Intensity Chromaticity Space. CVPR. F. https://vision.ist.i.kyoto-u.ac.jp/pubs/RTTan_CVPR03.pdf
- [Tan04] Tan, Nishino, Ikeuchi (2004). Color constancy through inverse-intensity chromaticity space. JOSA A 21(3), 321–334. A. https://opg.optica.org/abstract.cfm?URI=josaa-21-3-321
- [Wei07] van de Weijer, Gevers, Gijsenij (2007). Edge-Based Color Constancy. IEEE TIP 16(9), 2207–2214. F (author draft of 14 June 2007). https://thoth.inrialpes.fr/people/vandeweijer/papers/ColorConstancyIP.pdf
- [Yan15] Yang, Gao, Li (2015). Efficient Illuminant Estimation for Color Constancy Using Grey Pixels. CVPR, 2254–2263. F. https://openaccess.thecvf.com/content_cvpr_2015/papers/Yang_Efficient_Illuminant_Estimation_2015_CVPR_paper.pdf
