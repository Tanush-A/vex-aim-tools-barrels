> Part of `../RESEARCH-2026-12-09.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some name things already tried; the summary sorts that out.

# Part 4 — Illumination-invariant color features, read against the barrel problem

Research date 2026-12-09. Web research only; no repository file was changed.

**Source tags.** [R] = full text opened and read. [A] = only the abstract or a bibliographic page opened. [S] = primary source not opened; the claim rests on a named secondary source. **Inference:** marks my own reasoning about the barrels.

**Costs.** "Measured" means one benchmark I ran on this laptop (Apple M1 Pro, OpenCV 5.0.0, numpy 2.5.3) on a synthetic random 640x480x3 uint8 array, mean of 200 runs. These are not timings of the barrel pipeline.

| Operation (640x480, 3 channels) | Measured ms |
|---|---|
| `cv2.cvtColor` to HSV / YCrCb / Lab | 0.11 / 0.10 / 0.25 |
| log through a 256-entry `cv2.LUT` (uint8 to float32) | 0.13 |
| `cv2.log` on float32 (plus 0.36 for the cast) | 0.72 |
| `cv2.boxFilter` float32, 9x15 or 31x31 | 0.9 |
| `cv2.integral` | 1.0 |
| opponent O1,O2,O3 with `cv2.transform` (float32 input) | 0.18 |
| min-channel subtraction (`cv2.min`, `cv2.subtract`) | 0.43 |
| rg chromaticity, numpy | 2.5 |
| log-chromaticity plus 1-D projection, numpy | 1.7 |
| rg plus 2-D histogram lookup / 32x32x32 RGB lookup | 4.4 / 2.7 |
| one-scale log-ratio stripe test, unoptimized numpy | 6.4 |

OpenCV's own header says to use `integral` when window sizes vary [28], as they do here with image row.

## 0. The two models behind everything

- **Dichromatic reflection** (Shafer 1985 [17], [S] as restated in [1], [14]): pixel = body term (paint color) + interface term (the light's color). Under white light the interface (highlight) term is equal in R, G, B ([1] Eq. 12).
- **Diagonal (von Kries) model**: a light change multiplies R, G, B by three separate factors; it "holds exactly in the case of narrow-band sensors" [1]. Van de Sande et al. [12] add three offsets and name five changes: light intensity change, intensity shift, both, light color change, light color change and shift. Warm lamp versus daylight is a light color change; the camera's white balance is a second one on top.

## 1. Normalized chromaticity rg: r = R/(R+G+B), g = G/(R+G+B)

1. **Assumes** a matte surface under white light; then independent of surface orientation, light direction and intensity ([1] Eqs. 14-16) [R]. Scale-invariant, not shift-invariant, not invariant to light color [12] [R].
2. **Applies as** the plane in which class regions are drawn (section 9). Light mixed from two sources lands on the line joining their chromaticities [24].
3. **Fails.** Warm lamp: the point moves; in [1] recognition with rgb "degrades drastically" for even a slight light color change. Dim: "unstable around the black point" [16] [R]; [1] discards pixels under 5% saturation or intensity. Glare: sensitive to highlights [1]. Wood tables, clutter: **Inference:** same information as hue and saturation, so no new separation.
4. **Cost** 2.5 ms measured. 5. **Decision only.**

## 2. Gevers and Smeulders 1999 [1] [R]

- c1 = arctan(R/max(G,B)), c2, c3 alike: angles of the body-color vector.
- l1 = (R−G)²/((R−G)²+(R−B)²+(G−B)²), l2, l3 alike: channel differences, so the equal highlight term cancels.
- m1 = (R¹G²)/(R²G¹), m2 with R,B, m3 with G,B, for neighboring pixels 1 and 2; ln m1 = ln(R/G) at 1 minus ln(R/G) at 2. Computed in the paper as Canny gradient magnitudes of ln(R/G), ln(R/B), ln(G/B).

Invariance, rebuilt from the text of Sections 3-5 (the paper's own table, Fig. 1, is an image I could not read):

| Feature | Viewing direction | Geometry, shading | Highlights | Light intensity | Light color |
|---|---|---|---|---|---|
| RGB, I | − | − | − | − | − |
| rgb, S, c1c2c3 | + | + | − | + | − |
| H, l1l2l3 | + | + | + | + | − |
| m1m2m3 | + | + | − (matte only) | + | + |

The first four columns assume white light; the m row assumes narrow-band sensors and light constant over the two pixels (then also independent of inter-reflections). On 500 object images under white light: l1l2l3 97, H 96, c1c2c3 94, rgb 92, m1m2m3 89 perfect matches per 100; under a simulated light color change only m1m2m3 holds. The paper states the trade-off: more invariance, less expressiveness.

Fields: (2) c and l are per-pixel alternatives to hue; m is the ratio of section 3. (3) c unstable near black, l and H near the gray axis [16]; c, l, H all move under the lamp. (4) **Estimate** 2-4 ms each in numpy. (5) Decision only.

## 3. Ratios across a color boundary — the formal version of the stripe contrast

**Funt and Finlayson 1995 [2]** [R, pp. 522-523 of a scan]. Coefficient model: channel k at location x reads e_k·r_k (light times albedo). For two locations under the same light, ρ¹_k/ρ²_k = r¹_k/r²_k, and in logs ln ρ¹_k − ln ρ²_k = ln r¹_k − ln r²_k: "the derivative of the logarithm of the image remains independent of the color and intensity of the incident illumination". They histogram the Laplacian of the log channels. The model "does not hold in general"; narrow-band sensors are one way to ensure it. Result: slightly worse than plain color indexing under fixed light, substantially better when light varies.

**Nayar and Bolle 1996 [3]** [R, preprint]. The same for **regions**: neighboring points share normal and lighting, so I1/I2 is the reflectance ratio; they use the bounded form (I1−I2)/(I1+I2), averaged along a region's boundary with its background, in two raster scans. With three narrow-band filters the vector [p_r, p_g, p_b] is "invariant to the spectral distribution of the illuminant". Not meaningful inside highlights.

**Color angular indexing 1996 [4]** [A]: six illuminant-invariant angles per whole object. **Inference:** at most a late check on a finished box.

**For a barrel.** Stripe window S, body windows B above and below, same light. Under the diagonal model a channel reads C_k = e_k·ρ_k·σ (light, paint, shading), so

d_k = log C_k(S) − log C_k(B) = log(ρ_k(S)/ρ_k(B)) + log(σ_S/σ_B), k = R, G, B.

The light e_k cancels in every channel, for any lamp and any white-balance gain (a gain is one more diagonal factor). The last term is common to the three channels, so removing the mean of (d_R, d_G, d_B) removes relative shading; the two numbers left, d_R − d_G and d_B − d_G, are ln m1 and −ln m3 of [1]. **Inference:** today's "redder or bluer than the body above and below" is a one-number projection of this vector (about d_R − d_B, in linear units).

**As a matched test.** Measure d_ref once on labeled daylight boxes. Per frame: L = log(image+1) by LUT; box means of L over the stripe and two body windows at the row's predicted size; d = stripe − ½(above + below); accept where mean-removed d points along d_ref (cosine) and is long enough. The blue-body barrel is the same test with the sign flipped.

**Expected vector (illustration, not a measurement).** The middle of the fitted HSV ranges converts to orange about (200, 96, 59) and blue about (62, 88, 150): ratios (3.2, 1.1, 0.39), logs (1.17, 0.09, −0.93), mean-removed (+1.06, −0.02, −1.04); at the saturation floors (+0.70, −0.02, −0.68). So the shape is (+a, about 0, −a), a roughly 0.7-1.4 in gamma-encoded log units. V values are assumed; measure it on the labeled frames.

**What breaks it.**
- *Gamma.* A pure power law turns a ratio into ratio^γ; d is scaled by γ and stays light-independent. Finlayson and Schaefer [11] [R] show the algebra and that the angle of (log R − log G, log R + log G − 2 log B) cancels brightness and gamma; they note some low-end cameras apply a scene-dependent gamma. **Inference:** test the direction of d strictly, its length loosely.
- *Offsets, tone curve.* Ratio features are scale- but not shift-invariant [12]. **Inference:** flare, black level and a tone-curve toe compress ratios, most in dim frames.
- *Clipping.* Invariances in [12] hold only "under the assumption that no color clipping occurs"; the dichromatic model "is violated when saturation occurs" [18]. Mask clipped pixels.
- *Highlights.* Ratios hold for matte reflection [1][3]. **Inference:** glare on the barrel pulls all ratios toward 1.
- *Dark noise.* Color ratios "become unstable near the black point" [16]. **Inference:** average in linear units, then take the log; require a minimum brightness.
- *Mixed light.* The light must be the same at both locations [2], "locally constant" [1]. **Inference:** fine at stripe scale unless a shadow edge runs along the stripe.
- *Inter-reflection.* [1] claims independence under narrow-band sensors. **Inference:** table color bounced onto the lower body is limited by using both above and below.
- *Sharpening halos, JPEG chroma subsampling.* No source found that measures these for ratio features. **Inference:** both act within a pixel or two of the edge; inset the windows. For the related method of section 4, [9] reports JPEG images still show a strong entropy minimum.
- *No barrels, clutter.* **Inference:** any orange thing touching any blue thing gives the same vector; the ratio removes the light, not the need for the band shape and predicted size.

Cost 6.4 ms measured, one scale, unoptimized. Decision only.

## 4. Log-chromaticity and the 1-D illuminant-invariant image

Sources: [5] [A]; companion conference paper [5b] [R]; [6] not opened (journal version [8] used); [7] [R]; [8] [R]; [9] [R, preprint]; [10] [R].

1. **Assumes** [8]: Lambertian surfaces, linear pixel values, "perfectly narrow-band sensors", Planckian lights (Wien's approximation, 2500-10000 K). Then χ' = (log R/G, log B/G) = s + (1/T)·e, with s from surface and camera and e from the camera alone: as color temperature T changes every surface slides along a line of the same direction e. The invariant is the projection across e. Warm lamp versus daylight is a change of T, so the lamp shift is one translation along e for all surfaces.
   **Calibration.** A chart under several lights, common direction by least squares [8]; or from one image as the angle minimizing the entropy of the projection [7] (156° against a calibrated 158.5°; 147-161° over images of one camera). The direction is "different for each camera".
   **Non-ideal data.** [7]: the method "works well when these assumptions do not hold" and was applied to images "from unknown cameras under unknown lighting, with unknown processing applied"; [9]: the entropy minimum "persists regardless of the processing", with in-camera nonlinear processing and JPEG left as future work. [10] treats any input as sRGB with one fixed sharpening matrix and angle: adequate, probably worse than a camera-specific calibration.
2. **Applies as.** The lamp-ladder and daylight sets of the same barrels are the calibration data [8] asks for: per labeled paint, mean log-chromaticity per lamp, one common fitted direction.
3. **Fails / risks.**
   - [8] itself: surfaces distinct in 3-D "may be indistinguishable (that is, metameric) in the 1-d representation", including "surfaces which are related by a change of illumination".
   - **Inference (main finding here):** orange versus blue is nearly the illuminant direction. With assumed sensor peaks 610/540/460 nm, e is about (+0.55, −0.84); the illustrative orange-minus-blue vector of section 3 is about (+0.73, −0.69) normalized; the angle is about 13°. The 1-D invariant would keep under a quarter of the orange-blue separation and put orange, blue and gray tables close together (gray under very warm light looks orange, under very cool light blue). So the 1-D image is a poor segmentation feature for this color pair. Check on the real calibration.
   - **Inference:** the 2-D plane with e known is still useful: class regions long along e and narrow across it; the across-e coordinate is the lamp-stable one for paint against wood; body and stripe must sit at the same position along e.
   - *White balance.* No source found saying the invariant absorbs it. **Inference:** a gain adds one constant vector to every pixel's χ'; only its across-e part changes the invariant, zero for a color-temperature correction, non-zero for a green-magenta tint. Soriano et al. [24] built their locus over 4 lights times 4 white-balance settings, the empirical version of this.
   - *Gamma.* **Inference:** a pure power law scales χ' and keeps the direction of e (algebra of [11]).
   - *Dim, glare.* Log ratios are noisy near black; highlights violate the Lambertian assumption [8].
4. **Cost** 1.7 ms measured; calibration offline. 5. **Decision only.**

## 5. Opponent colors and derived invariants

- **Opponent space** [12] [R]: O1 = (R−G)/√2, O2 = (R+G−2B)/√6, O3 = (R+G+B)/√3. O1, O2 cancel an offset equal in all channels; not scale-invariant. Their noise is the same at all RGB values [16].
- **Normalized opponent** O1/O3, O2/O3: scale-invariant, not shift-invariant [12].
- **Hue**: scale- and shift-invariant for intensity; unstable near the gray axis, certainty inversely proportional to saturation, hence saturation-weighted hue (van de Weijer and Schmid 2006 [15], [S] via [12] and the authors' project page).
- **Taxonomy of [12]**, from its text (Table 1 is an image I could not read):

| Descriptor | Intensity change | Intensity shift | Light color change |
|---|---|---|---|
| RGB histogram | − | − | − |
| Opponent O1, O2 | − | + | − |
| rg | + | − | − |
| Hue | + | + | − |
| Transformed color (per-channel mean, standard deviation over a region) | + | + | + |

  No per-pixel feature here is invariant to light color; only region-normalized ones. Some descriptors without it were still "largely robust" to the light color changes in that data.
- **Geusebroek et al. 2001 [13]** [R]: (E, E_λ, E_λλ) = [[0.06, 0.63, 0.27], [0.30, 0.04, −0.35], [0.34, −0.60, 0.17]]·(R, G, B) for a linearized camera. H = E_λ/E_λλ (equal-energy light; invariant to shading and highlights); C = E_λ/E (matte; shading, intensity); W = E_x/E (matte, planar, uniform light; intensity level only); N = (E_λx·E − E_λ·E_x)/E² (matte, one colored light; light color and intensity). Discriminative power runs the other way: W highest, C and N lower, H lowest. **Inference:** N is the differential form of section 3's ratio.
- **Quasi-invariants [14]** [R]: split the RGB derivative into a shadow-shading direction (the pixel's own color), a specular direction (the light's color) and a hue direction (their cross product). Linear projection avoids the instabilities of full invariants (normalized RGB near zero intensity, hue on the gray axis), with better noise behavior and less edge displacement. Stated limits: known illuminant, neutral interface, and responses comparable only within one image.

Fields: (1) white or known light. (2) **Inference:** take the RGB difference between stripe and body windows, remove its part along (1,1,1) and along the body color; a paint edge keeps a large remainder, a glare or shadow edge does not. (3) Under a lamp the light is (1,1,1) only as far as white balance made it so; nothing here corrects the lamp's hue shift. (4) 0.18 ms measured. (5) Decision only.

## 6. Dichromatic model and specular-invariant features

- **Hue, l1l2l3**: highlight-invariant under white light, the highlight lying on the gray axis [1].
- **SUV, Mallick et al. 2005 [18]** [R]: rotate RGB so one axis lies along the source color S; S takes the whole specular part, U and V are diffuse-only. Needs S. White surfaces give U = V = 0; the diffuse signal loses 10·log10(sin α) dB (α between pixel and source color), "severe degradation" under 10°; saturation breaks the model. The 2006 PDE paper [19] [A] erodes the specular part starting from this space. **Inference:** for a white-balanced image S is about (1,1,1) and U, V are O1, O2.
- **Tan and Ikeuchi 2005 [20]** [S via [29]]: a specular-free image compared with the input. Limits of the family per [29]: needs chromatic surfaces and a pure-white highlight or known light chromaticity; can give dark or noisy diffuse images.
- **Min-channel subtraction**, pixel − min(R,G,B): attribution to Yoon et al. 2006 and Shen and Cai 2009 [21] is unverified (neither opened). **Inference:** it follows from [1] Eq. 12 anyway: the highlight term is equal in all channels under white light.

Fields: (1) white or known light, no clipping. (2) **Inference:** glare on a dark glossy table is almost pure highlight and vanishes in O1, O2 or after min subtraction if the reflected light is neutral. (3) **Inference:** two hard cases remain: the table mirroring the barrel (the reflection is orange or blue), and glare from a warm lamp before white balance settles (it has the lamp's chromaticity, along e). Dim: subtraction lowers signal, not noise. (4) 0.43 ms measured. (5) Decision only, if used as a feature.

## 7. Comprehensive normalization, Finlayson, Schiele, Crowley 1998 [22] [A]

Alternate two steps until stable: normalize each pixel's RGB (lighting geometry), then each channel over the image (gray world, light color). Per the abstract it always converges to the same answer, typically in 4-5 iterations.

(1) Diagonal model, one light per image, a meaningful scene average. (2) Would replace the front-end image. (3) **Inference:** its second step is the gray world that already failed; an orange wood table filling the frame drags the barrel colors toward gray. (4) **Estimate** 10-20 ms. (5) Changes the image the features come from. Not promising.

## 8. Perceptual spaces, briefly

- **CIELAB hue.** Mirzaei and Funt [26] [R]: for Munsell papers between D65 and illuminant A, CIELAB hue shifts by a median 8.62°, mean 8.57°. OpenCV's Lab uses fixed white constants (0.950456, 1.088754) and its documentation does not mention linearizing the input [27]. No source found comparing Lab hue with HSV hue under a lamp shift on camera images. **Inference:** no reason to expect Lab to shrink the shift.
- **Log-opponent hue [11]**: with gamma changed between two scans, HSV hue matched 51.85% of images at rank 1, log hue 92.59%; both shift with light color. **Inference:** worth a look for dim frames.
- **YUV.** CMVision [25] [R] thresholds boxes in YUV because a color becomes a column over all intensities; 640x480 at 30 Hz on 60% of a 700 MHz Pentium III. **Inference:** a fixed UV box has the weakness of a fixed H-S box.
- Cost 0.1-0.25 ms measured. Decision only.

## 9. Statistical models over many lights: skin locus to barrel locus

- **Jones and Rehg 2002 [23]** [R]: label a pixel by P(rgb | class)/P(rgb | not class) ≥ θ from two RGB histograms; 32 bins per channel best; 80% detection at 8.5% false positives; histograms slightly beat a 16-Gaussian mixture (ROC area 0.942 against 0.932) at far lower cost. Needs many labeled pixels, negatives included.
- **Skin locus.** Störring et al. 2001 [30] ([S] via [24]): for a camera white-balanced once, skin chromaticity follows a curve like the Planckian locus as the light's color temperature changes.
- **Soriano et al. 2003 [24]** [R]. *Building it:* faces under four lights (2300 K, 2856 K, a fluorescent, D65), camera white-balanced for each in turn, 16 combinations, plotted in rg: a crescent, bounded by two quadratics g = a·r² + b·r + c fitted to the largest and smallest g at each r, minus a circle of radius 0.02 around the white point. *Using it:* the locus is not the detector; it is a fixed filter on which pixels may train the detector. (i) The working model is a ratio histogram in rg (skin histogram over whole-image histogram). (ii) Each frame, only pixels inside the tracked box **and** inside the locus rebuild it. (iii) It is averaged with the previous one, R̃_t = ((1−α)R_t + αR_{t−1})/max, α = 0.5. (iv) The next frame is back-projected with it. Result: models stay close to ground truth when the box is displaced, and tracking survives light changes that break a fixed model and a box-only adaptive one (which adapted to background). Stated limits: the locus "is camera specific"; color alone does not locate the object.

**Transfer (Inference).**
1. One locus per paint, fitted on labeled barrel pixels from the lamp ladder and daylight. In log-chromaticity each should be near a straight strip along e (section 4): an elongated Gaussian with Mahalanobis distance, replacing the box in H and S.
2. Two levels: the wide locus (fixed) and a narrow current model. Stills can use the locus alone; the live tracker can adapt the narrow one.
3. Training pixels come only from boxes confirmed by the stripe contrast and geometry, and only if inside the locus; frames with no confirmed barrel update nothing.
4. One light, two paints: orange and blue must agree on the position along the locus.

Fields: (1) lights near the Planckian family; camera-specific fit. (3) A locus wide enough for all lamps is wider than today's box and alone admits more clutter and wood (invariance costs discrimination, per [1], [13]); glare slides pixels toward the light's point; dim light widens everything. (4) 4.4 ms (rg and 2-D lookup) or 2.7 ms (3-D lookup), measured. (5) Decision only.

## Most promising, restricted to things not already tried

1. **Stripe test as a matched log-ratio vector** (section 3). Test: compute d on every labeled barrel across daylight and the lamp ladder and on stripe-sized windows of barrel-free frames; compare spread across lamps with distance to the negatives.
2. **A barrel locus per paint instead of an H-S box** (section 9). Test: fit on the lamp ladder; compare recall and false positives with the current ranges on warm, dim and wood-table frames with `judge.py`.
3. **Calibrate e from the lamp ladder and use the plane, not the 1-D image** (section 4). Test: plot labeled barrel, wood and table pixels in (along e, across e); see whether across-e separates orange paint from wood. This also checks the 13° estimate.
4. **Same-light consistency of body and stripe** (sections 4, 9). Test: count current clutter boxes and true barrels that violate it.
5. **Reject highlight-direction contrast** (sections 5, 6). Test: false boxes on the glare frames with and without removing the (1,1,1) component.
6. **Locus-gated adaptation, live tracker only** (section 9). Test: a recorded walk from daylight into lamp light, fixed against adapted model, on recall and flicker.
7. **Log-opponent hue with saturation weighting for dim frames** (sections 5, 8). Test: hue spread inside labeled barrel regions over the dim set, HSV against log hue.

Not promising: the 1-D invariant image as a segmentation feature, comprehensive normalization, swapping HSV for Lab or YCbCr.

## Not verified

- No opened source covers: white balance and the 1-D invariant; sharpening halos or chroma subsampling and ratio features; Lab hue against HSV hue under a lamp shift. Those passages are inference.
- Not opened: [6], [17], [20], [21], [30], and the paper PDF of [15]. Abstract only: [4], [5], [19], [22].
- The invariance tables of [1], [12], [13] are images; the rows above are rebuilt from the text.
- The orange/blue ratio vector and the 13° angle come from the fitted HSV ranges and assumed sensor wavelengths, not from frames.
- One batch download of paywalled or bot-protected copies was refused by the session's permission system and not retried another way.

## References

[1] T. Gevers, A.W.M. Smeulders, "Color-based object recognition", Pattern Recognition 32(3):453-464, 1999. https://staff.fnwi.uva.nl/th.gevers/pub/GeversPR99.pdf
[2] B.V. Funt, G.D. Finlayson, "Color constant color indexing", IEEE TPAMI 17(5):522-529, 1995. https://www.cs.sfu.ca/~colour/publications/IEEE_TPAMI-1995/index.html (PDF in the same folder: IEEE_TPAMI-1995.pdf)
[3] S.K. Nayar, R.M. Bolle, "Reflectance based object recognition", IJCV 17(3):219-240, 1996, DOI 10.1007/BF00128232. Preprint: https://www1.cs.columbia.edu/CAVE/publications/pdfs/Nayar_IJCV96.pdf
[4] G.D. Finlayson, S.S. Chatterjee, B.V. Funt, "Color angular indexing", ECCV 1996, LNCS 1065, pp. 16-27, DOI 10.1007/3-540-61123-1_124. https://mlanthology.org/eccv/1996/finlayson1996eccv-color
[5] G.D. Finlayson, S.D. Hordley, "Color constancy at a pixel", JOSA A 18(2):253-264, 2001, DOI 10.1364/JOSAA.18.000253. https://opg.optica.org/abstract.cfm?URI=josaa-18-2-253 (paywalled)
[5b] G.D. Finlayson, S.D. Hordley, M.H. Brill, "Illuminant invariance at a single pixel", IS&T/SID Eighth Color Imaging Conference, 2000. https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/cic/8/1/art00017 (equations garbled in extraction; prose read)
[6] G.D. Finlayson, S.D. Hordley, M.S. Drew, "Removing shadows from images", ECCV 2002, LNCS 2353, pp. 823-836, DOI 10.1007/3-540-47979-1_55. https://ueaeprints.uea.ac.uk/id/eprint/21746/ (citation from a search listing only)
[7] G.D. Finlayson, M.S. Drew, C. Lu, "Intrinsic images by entropy minimization", ECCV 2004, LNCS 3023, pp. 582-595, DOI 10.1007/978-3-540-24672-5_46. http://www.cs.sfu.ca/~mark/ftp/Eccv04/intrinsicfromentropy.pdf
[8] G.D. Finlayson, S.D. Hordley, C. Lu, M.S. Drew, "On the removal of shadows from images", IEEE TPAMI 28(1):59-68, 2006, DOI 10.1109/TPAMI.2006.18. https://www2.cs.sfu.ca/~mark/ftp/Pami06/pami06.pdf
[9] G.D. Finlayson, M.S. Drew, C. Lu, "Entropy minimization for shadow removal", IJCV, 2009 (preprint; volume and pages not verified). https://www.cs.sfu.ca/~mark/ftp/Ijcv09/ijcv09.pdf
[10] M.S. Drew, M. Salahuddin, A. Fathi, "A standardized workflow for illumination-invariant image extraction", 15th Color Imaging Conference (year 2007 taken from the citation in [9]). https://ai.stanford.edu/~alireza/publication/cic15.pdf
[11] G. Finlayson, G. Schaefer, "Hue that is invariant to brightness and gamma", BMVC 2001, DOI 10.5244/C.15.32. https://bmva-archive.org.uk/bmvc/2001/papers/40/accepted_40.pdf
[12] K.E.A. van de Sande, T. Gevers, C.G.M. Snoek, "Evaluating color descriptors for object and scene recognition", IEEE TPAMI 32(9):1582-1596, 2010. https://staff.fnwi.uva.nl/th.gevers/pub/GeversPAMI10.pdf
[13] J.-M. Geusebroek, R. van den Boomgaard, A.W.M. Smeulders, H. Geerts, "Color invariance", IEEE TPAMI 23(12):1338-1350, 2001. https://ivi.fnwi.uva.nl/isis/publications/2001/GeusebroekTPAMI2001/GeusebroekTPAMI2001.pdf (some symbols lost in extraction)
[14] J. van de Weijer, T. Gevers, J.-M. Geusebroek, "Edge and corner detection by photometric quasi-invariants", IEEE TPAMI 27(4):625-630, 2005. https://staff.fnwi.uva.nl/th.gevers/pub/GeversPAMI05.pdf
[15] J. van de Weijer, C. Schmid, "Coloring local feature extraction", ECCV 2006, LNCS 3952, pp. 334-348, DOI 10.1007/11744047_26. Project page: https://thoth.inrialpes.fr/people/vandeweijer/color_descriptors.html ; abstract: https://mlanthology.org/eccv/2006/vandeweijer2006eccv-coloring
[16] T. Gevers, H. Stokman, "Robust histogram construction from color invariants for object recognition", IEEE TPAMI 26(1):113-118, 2004. https://staff.science.uva.nl/th.gevers/pub/GeversPAMI03.pdf
[17] S.A. Shafer, "Using color to separate reflection components", Color Research and Application 10(4):210-218, 1985, DOI 10.1002/col.5080100409. (not opened)
[18] S.P. Mallick, T.E. Zickler, D.J. Kriegman, P.N. Belhumeur, "Beyond Lambert: reconstructing specular surfaces using color", CVPR 2005, pp. 619-626. https://vision.ucsd.edu/sites/default/files/publications/pdfs/Beyond%20Lambert%20-%20Reconstructing%20Specular%20Surfaces%20Using%20Color.pdf
[19] S.P. Mallick, T. Zickler, P.N. Belhumeur, D.J. Kriegman, "Specularity removal in images and videos: a PDE approach", ECCV 2006, LNCS 3951, pp. 550-563, DOI 10.1007/11744023_43. https://mlanthology.org/eccv/2006/mallick2006eccv-specularity
[20] R.T. Tan, K. Ikeuchi, "Separating reflection components of textured surfaces using a single image", IEEE TPAMI 27(2):178-193, 2005. (not opened)
[21] H.-L. Shen, Q.-Y. Cai, "Simple and efficient method for specularity removal in an image", Applied Optics 48(14):2711-2719, 2009; K.-J. Yoon, Y. Choi, I.S. Kweon, "Fast separation of reflection components using a specularity-invariant image representation", ICIP 2006, pp. 973-976. (neither opened)
[22] G.D. Finlayson, B. Schiele, J.L. Crowley, "Comprehensive colour image normalization", ECCV 1998, LNCS 1406, pp. 475-490, DOI 10.1007/BFb0055685. https://mlanthology.org/eccv/1998/finlayson1998eccv-comprehensive
[23] M.J. Jones, J.M. Rehg, "Statistical color models with application to skin detection", IJCV 46(1):81-96, 2002, DOI 10.1023/A:1013200319198. Copy read: https://courses.cs.duke.edu/spring06/cps296.1/handouts/Jones%20Rehg%202002.pdf
[24] M. Soriano, B. Martinkauppi, S. Huovinen, M. Laaksonen, "Adaptive skin color modeling using the skin locus for selecting training pixels", Pattern Recognition 36:681-690, 2003, PII S0031-3203(02)00089-4. Copy read (third-party mirror): https://files-cdn.cnblogs.com/files/Imageshop/Adaptive_skin_color_modeling_using_the_skin_locus.pdf
[25] J. Bruce, T. Balch, M. Veloso, "Fast and inexpensive color image segmentation for interactive robots", IROS 2000, pp. 2061-2066. https://www.andrew.cmu.edu/course/15-491/lectures/00iros-cmvision.pdf
[26] H. Mirzaei, B. Funt, "A robust hue descriptor", 21st Color Imaging Conference (year not verified). https://www2.cs.sfu.ca/~funt/CIC21_MIRZAEI_PG75.pdf
[27] OpenCV, "Color conversions" (imgproc documentation source). https://raw.githubusercontent.com/opencv/opencv/4.x/modules/imgproc/doc/colors.markdown
[28] OpenCV, `imgproc.hpp`, documentation comment of `boxFilter`. https://raw.githubusercontent.com/opencv/opencv/4.x/modules/imgproc/include/opencv2/imgproc.hpp
[29] H. Wang, C. Xu, X. Wang, Y. Zhang, B. Peng, "Light field imaging based accurate image specular highlight removal", PLoS One 11(6):e0156173, 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC4890744 (secondary source for [20], [21])
[30] M. Störring, H.J. Andersen, E. Granum, "Physics-based modelling of human skin colour under mixed illuminants", Robotics and Autonomous Systems 35(3-4):131-142, 2001, DOI 10.1016/S0921-8890(01)00122-1. Record: https://api.crossref.org/works/10.1016/S0921-8890(01)00122-1 (not opened)
