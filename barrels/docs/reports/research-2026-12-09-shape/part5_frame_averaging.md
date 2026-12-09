# Part 5. Averaging several frames on a stopped camera: literature and design advice

> Part of `../RESEARCH-2026-12-09-shape.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some of what it calls new may already be tried here; the summary page sorts that out.

Written 2026-12-09 for the barrel detector. Numbers are marked: **measured** = timed or simulated by me on synthetic 640x480 frames on this laptop (M1 Pro, OpenCV 5.0.0, numpy 2.5.3); **paper** = from the cited source; **inference** = my reasoning, no source. Nothing was run on the project's photos. Waiting time assumes 15 frames a second: 4 frames about 270 ms, 8 about 530 ms, 16 about 1.1 s.

## Short answer

- Averaging N frames cuts the random part of the noise by sqrt(N). It leaves the fixed part: fixed-pattern noise, demosaic and JPEG structure, lens shading, colour bias. The fixed part is equal in every frame, so it biases the answer but does not make it flicker. Averaging attacks flicker, not wrong colour.
- The arithmetic is almost free (mean of 4 frames: 0.6 ms measured). The cost is the wait for frames.
- Average R, G, B, then convert to HSV once. Never average hue: orange (3 to 13) sits next to the 0/180 wrap.
- Averaging pixels first beats voting on masks or boxes for pixels near a threshold. Voting is safer when something moves.
- Four things can break it here; check all on a real burst first: auto exposure still moving, repeated frames over WiFi, lamp bands that do not move between frames, in-camera denoising that makes frames not independent.

## Summary table

| Method | Assumes | Use here | Fails when | Cost per output frame + wait | Image or decision |
|---|---|---|---|---|---|
| Single frame (now) | nothing | baseline | pixel near a threshold is a coin flip | 0 | neither |
| Mean of N frames in RGB | scene, camera, exposure still; noise independent between frames | main candidate, N = 4 | motion (ghosts); exposure drift; repeated frames | measured 0.6 / 1.1 / 2.4 ms for N = 4 / 8 / 16; wait 270 / 530 / 1100 ms | image |
| Median, trimmed mean, sigma clip | as mean, a few frames may be wrong | when a hand or rolling barrel may cross | N too small to out-vote the outlier | measured: median of 3 or 5 by min/max network 0.16 / 0.47 ms (`np.median` 34 / 103 ms for N = 4 / 8); drop-min-max mean 2.2 / 2.8 ms; numpy sigma clip 16 / 58 ms; same wait | image |
| Running average, weight alpha | as mean; old frames still valid | no buffer; reset at every stop | frames from before the stop leak in | measured 0.11 ms per frame; alpha 0.25 acts like 7 frames, needs about 9 to forget | image |
| Stillness check, fall back to one frame | motion shows as frame difference | guard in front of any average | slow drift under the limit | measured: mean abs difference 0.10 ms; grey temporal variance of 4 frames + 99th percentile 2.9 ms; equal-frame test 0.04 ms | guard |
| Per-frame gain match, then mean | drift is one gain per channel | only if exposure hunting is seen | gamma and clipping: change is not a pure scale | measured 1.2 ms per frame | image |
| Mask vote per pixel (b) | masks are independent tries | fallback that changes no pixel | pixel just on the wrong side loses every vote | measured 3.5 / 6.0 ms (HSV + inRange, 4 / 8 frames) | decision |
| Box vote, the tracker now (c) | detections independent | in use (3 of 4) | marginal barrels: stricter than one frame | detector N times, spread over frames | decision |
| Mean of a soft score (d), e.g. the log-ratio | score near-linear in pixel values | stripe-by-contrast stage | as mean | measured 5 / 12 / 20 ms for N = 4 / 8 / 16 | decision (soft) |
| Lucky or settled frame | one frame is better than the rest | skip frames while exposure moves | all frames equally noisy | estimate under 1 ms; wait until settled | selects |
| Exposure fusion, HDR | exposures differ on purpose | not now | drift is small and unknown | not measured | image |
| Spatial blur | neighbours share the true value | comparison only | 7 to 13 px stripe mixes with the body | measured 0.13 / 0.8 / 2.5 ms (Gauss 5x5, median 5, bilateral d = 5); no wait | image |
| Non-local means, single / multi | self-similar patches | too slow | fine texture smoothed | measured 609 ms; 982 / 1718 ms for 3 / 5 frames | image |

## Notes per topic

### 1. The sensor noise model and what averaging does

EMVA Standard 1288 [1] is the standard reference (section 2.4). Shot noise is Poisson: its variance equals the mean number of electrons. Read-out and amplifier noise is one signal-independent normal source. The converter adds quantization noise of 1/12 DN^2. The variances add. Dark current adds electrons that are also Poisson (section 3). The model assumes that temporal noise in one image is independent of the next. Healey and Kondepudy 1994 [2] gave the same model for vision (fixed pattern, dark current, shot, read, quantization) and note that averaging s frames cuts the variance of the estimate to 1/s. Foi et al. 2008 [3] write it for raw data as variance = a*y + b and add clipping at black and white.

Fixed-pattern noise belongs to the pixel, not the frame. EMVA [1]: "Temporal noise causes the gray values to be different from one image to the next, but the nonuniformity is stationary". The standard averages 100 to 500 frames to remove temporal noise so that the fixed pattern shows (section 8). So a mean of N frames has random noise sigma/sqrt(N) plus the full fixed pattern, lens shading, colour bias and demosaic error.

Clipping is a second limit. Plotz and Roth 2017 [7] and Abdelhamed et al. 2018 [8] stress that noise near black or white is not zero-mean, so a plain mean is biased. That is the dark-ottoman case (V under 25).

### 2. What is different here: gamma, sharpening, JPEG

EMVA [1] says its linear model cannot be used after debayering, denoising or edge sharpening. These frames are past all three.

- Liu et al. 2008 [4] model the output as I = f(L + n_s + n_c) + n_q, f being the camera response curve, so the noise level at each brightness depends on f. They show that demosaicing makes noise spatially correlated.
- Nam et al. 2016 [5]: in RAW, variance grows linearly with intensity and the channels are independent. After gamut and tone mapping "the linear relationship drastically breaks down" and the channels become correlated (1,000 frames of a static scene). After JPEG the noise at a pixel depends on the content of its 8x8 block. They averaged **500 JPEG frames per scene (11 scenes)** as the noise-free image.
- RENOIR [6] does not average: about four shots per scene, and it drops scenes where the two low-ISO shots differ (PSNR under 34) from motion or light change.
- DND [7] takes two exposures on a weighted tripod and still must undo sub-pixel shifts, a linear intensity change, and a low-frequency pattern from lamp flicker with the rolling shutter. These errors grow "the more pictures are taken".
- SIDD [8] averages **150 frames** per scene under a DC lamp "to avoid the flickering effect" of AC light, settings fixed. It still removed 231 frames with a brightness jump, shifted every frame to a common mean, fixed defective pixels (0.05 to 1.86 %), and warped frames locally: stabilisation moved the image up to 2.35 px (iPhone 7) and 4.4 px (Pixel) over 500 frames on a vibration-free table.

At N = 4 to 8 drift is far smaller than at 150, but the same checks apply: brightness per frame, shift, bad frames.

**Does averaging remove JPEG artifacts?** I found no source. Inference: JPEG is a fixed function of its input, so its error varies between frames only as far as the input noise does. Synthetic check (**measured**; sharp-edged scene, noise 2.5 DN, JPEG quality 75): JPEG cuts frame-to-frame noise in flat areas to 1.1 DN and correlates it with the next pixel (+0.70). A fixed error stays: 0.9 DN in flat areas, 7.6 DN near colour edges. Total error against the clean scene, flat areas: 1.38 DN for one frame, 1.02 for 4, 0.95 for 8, 0.90 for 16; near edges 7.8 to 7.6. Against the truth, returns end at N of 4 to 8. The random part still falls as 1/sqrt(N), and that part causes flicker. The camera's real JPEG settings are unknown; read this as a shape.

**Gamma or linear space?** A mean of gamma-coded values is biased low (Jensen's inequality; inference). The bias is the same for every N. Synthetic check (**measured**, gamma 2.2, assumed noise): -1.7 DN at code 15, -0.8 at code 31, -0.2 at code 65, under 0.1 above 120. At N = 4 to 8 the remaining noise is larger, so averaging the 8-bit frames directly is fine except in the deepest shadows.

### 3. Mean, median, trimmed mean, sigma clipping

The mean is best for Gaussian noise and worst for an outlier: one frame with a hand in it moves the mean by 1/N of the difference. Astronomy stacks with rejection. Gruen, Seitz and Bernstein 2014 [10] put a clipped mean into SWarp and report "superior noise properties" over median stacking. Astropy's `sigma_clip` [11] rejects values more than 3 standard deviations from the median, up to 5 rounds.

Price at small N (**measured**, Gaussian noise): the median of 4 acts like a mean of 3.3 frames, of 5 like 3.5, of 8 like 5.9. Dropping the lowest and highest value and averaging the rest: 4 acts like 3.3, 5 like 4.4, 8 like 7.5. Sigma clipping needs a variance estimate, which is poor at N = 4. With few frames the drop-min-max mean is the practical robust choice.

The temporal median is the classic background model. Piccardi 2004 [12]: median of the last n frames, fast, needs n frames of memory, and "does not provide a deviation measure". Cucchiara et al. 2003 [13] use the median of a few sampled frames (n = 7 in their test) as effective and cheaper than a Gaussian model. It removes a mover only where it covers a pixel in fewer than half the frames.

Hasinoff et al. 2016 [9] show the failure of the plain mean: averaging 8 frames without alignment "produces ghosts in regions exhibiting motion". Their robust merge falls back to the reference frame where frames disagree. The cheap version: test for stillness; if it fails, use one frame.

### 4. What changes between frames besides noise

- **Auto exposure and white balance.** A global change is not noise. Averaging across it blurs nothing but mixes colour states. EMVA [1] estimates noise from the difference of two frames and subtracts the squared difference of the frame means, so that a source causing "all pixels to fluctuate in sync" is not counted as pixel noise. SIDD [8] drops outlier frames. Here: track each channel's mean per frame; if it moves more than a limit, wait or use one frame.
- **Lamp flicker and rolling shutter.** Poplin 2006 [14] (abstract only) and the Poplin patent [15]: mains lamps vary at 100 or 120 Hz, rows are exposed at different times, so bands appear; the bands tend "to move from one frame to the next", and the patent detects them from the difference of row averages of two frames. A later patent [16] counts six (50 Hz) or eight (60 Hz) bands at 15 frames a second and sets the frame timing on purpose so the bands move. Arithmetic (inference): at 15 frames a second and 100 Hz each frame starts 2/3 of a cycle later, so a mean of 3 cancels the band. At 120 Hz (US mains) and exactly 15 frames a second the step is 8 whole cycles: the bands stand still and averaging removes nothing; at 14.9 frames a second a mean of 8 leaves 73 %. Averaging cures banding only if a real burst shows the bands moving.
- **Settling after the stop.** DND [7] blames small vibrations for sub-pixel shifts. Measure the shift between first and last frame (`cv2.phaseCorrelate`, 5.8 ms measured, accuracy not checked) or skip the first frames.
- **Repeated frames.** Two copies give no gain. Compare bytes or arrays (0.04 ms measured).
- **In-camera temporal denoising.** If the camera blends frames, they are correlated and the gain is smaller. Unknown here.

### 5. Average the image or the decision

Kittler et al. 1998 [17] compare rules for combining classifiers. The sum rule (average the scores) outperformed the other schemes, majority vote included, and is "most resilient to estimation errors". That is the general result behind "average first, decide once". I found no classic-vision paper that compares early and late temporal fusion for colour segmentation of a still scene.

The statistics (**measured**; exact normal and binomial sums). A pixel whose true value is d noise-sigmas inside the threshold passes with probability:

| d | one frame | mean of 4 | mean of 8 | vote 3 of 5 | vote 3 of 4 |
|---|---|---|---|---|---|
| 0.25 | 0.60 | 0.69 | 0.76 | 0.68 | 0.47 |
| 0.5 | 0.69 | 0.84 | 0.92 | 0.83 | 0.64 |
| 1.0 | 0.84 | 0.98 | 1.00 | 0.97 | 0.88 |

Averaging then thresholding is the most stable. A fair majority vote is close behind. A strict vote such as the tracker's 3 of 4 is harder to pass than one frame for a marginal item (0.47 against 0.60): good against false boxes, bad for weak barrels. Voting's real advantage: a frame with a hand in it costs one vote, not a ghost.

**Hue.** Gevers and Stokman 2004 [18] propagate sensor noise through colour transforms: "Hue is unstable at low intensity and saturation". Hue is also an angle, so its mean must be taken on the circle (Mardia and Jupp [21], not opened; Hanbury 2003 [19], not found; Restrepo et al. 2007 [20] define a circular average and median for hue). In OpenCV units the plain mean of 178 and 4 is 91. Synthetic check (**measured**): a dim orange pixel, BGR (2, 5, 22), noise 2 DN, passes the orange gate in 69 % of single frames; 84 % after averaging RGB over 4 frames, 91 % over 8; 64 % with a strict majority of 4 per-frame gates; 59 % (N = 4) and 39 % (N = 8) when H and S are averaged directly, worse with more frames.

Variant (d), the mean log-ratio, is close to the log-ratio of the mean image when noise is small against R + 8 (inference). It leaves the frames untouched and feeds only the stripe stage.

### 6. How many frames

4 frames halve the random noise, 16 quarter it. SIDD [8] plots the error of the mean against the number of frames up to 300 (Figure 6a; I could not read its values). On the synthetic JPEG test the gain against the truth ends at N of 4 to 8. The detector takes about 90 ms; N = 4 adds about 270 ms, N = 8 about 530 ms. Hasinoff et al. [9] limit bursts to 2 to 8 frames for the same trade. Start at N = 4.

A running average `dst = (1 - alpha) * dst + alpha * src` (OpenCV `accumulateWeighted` [23]) needs no buffer. Its steady-state variance is alpha/(2 - alpha) of one frame (NIST [22]): a mean of (2 - alpha)/alpha frames, so 3 for alpha 0.5 and 7 for 0.25. It carries old frames, so restart it at each stop; then it is no better than a plain mean for the first frames. Box smoothing was dropped for lag; the same lag applies.

### 7. Related multi-frame tricks

- **HDR, exposure fusion.** Debevec and Malik 1997 [25] recover a radiance map from differently exposed photos of a static scene; Mertens et al. 2007 [26] (abstract only) blend bracketed exposures directly. Both need exposures that differ on purpose. Hunting auto exposure gives small, unknown differences; not worth building on now.
- **Burst photography.** Hasinoff et al. 2016 [9] is the engineering proof that merging beats one frame in low light: 2 to 8 raw frames at the **same** exposure (differently exposed frames are hard to merge), aligned, merged robustly. A still camera needs no alignment.
- **Lucky frame.** [9] takes the sharpest of the first 3 frames as reference (citing Joshi and Cohen 2010 [27]). Here: the first frame after exposure has settled. Bennett and McMillan 2005 [28] (abstract only) filter low-light video per pixel in time and space.

### 8. RoboCup practice

I found no team report that averages camera frames while standing still. I found decision-level smoothing. SSL-Vision [29] (fixed overhead cameras, colour look-up table, under 6.2 ms per frame) does not "perform any motion tracking or smoothing" and leaves that to teams. B-Human 2019 [30] keeps auto exposure on and steers it with a weight table; its obstacle model needs "a minimum number of measurements within a fixed duration" before it reports an obstacle. The Dutch Aibo Team 2005 [31] takes each frame's median brightness, runs a sliding average over frames, and switches colour tables on it. These average decisions or statistics, not pixels; their robots rarely stand still (inference).

### 9. Single-frame alternatives

Tomasi and Manduchi 1998 [32]: plain smoothing assumes slow spatial change, which "fails at edges"; the bilateral filter weights neighbours by closeness in place and in value. Buades et al. 2005 [33] (not opened) average pixels with similar patches. OpenCV's multi-frame version `fastNlMeansDenoisingColoredMulti` [24] takes 1 to 1.7 s per frame: out. A 5x5 Gaussian reaches 2 px into a 7 px stripe from each side. Spatial filters also gain less when neighbours' noise is correlated, which JPEG causes. Temporal averaging costs no resolution on a still scene.

## Experiment suggestions, ranked

**1. Burst audit.** *Measure first:* record 30 consecutive frames, robot stopped, at each light (bright, dim lamp, warm, glare, dark ottoman), plus bursts that start at the stop and bursts where a hand enters. From each: byte-equal frames; each channel's mean per frame (exposure and white-balance drift); per-pixel temporal standard deviation by brightness and channel after removing the frame means; correlation of a pixel's residual with the next frame and the next pixel; row-average difference of consecutive frames (bands, and whether they move); shift from first to last frame. *Then:* no rule; this decides whether 2 to 5 are worth running. *Hypothesis:* noise is a few DN, independent in time; drift settles within a few frames. *Stop if:* frames repeat, temporal noise is already near zero, or exposure never settles. **What a real burst adds:** the existing experiments used simulated noise on single photos. A burst gives the true noise-against-brightness curve after gamma and JPEG, its correlation across channels [5] and neighbours [4], and the drift and banding that no pixel-noise model has. Check the simulator two ways: compare its noise curve and neighbour correlation with the burst; then run the detector on the 30 real frames, count flickering barrels, and compare with the flicker the simulator predicts from one of those frames.

**2. Guarded mean of 4.** *Measure first:* on the bursts, offline: flicker share and found count for N = 1, 2, 4, 8. *Then:* after a stop take 4 distinct frames; if a channel mean moves more than a limit from experiment 1, or a region's per-pixel range is far above the noise, use the newest frame alone; else average R, G, B in float, round, run the unchanged pipeline once. *Hypothesis:* noise halves, so the band of instances near a hard switch halves; flicker share falls from about 15 % toward half; found count holds. *Stop if:* flicker share on real bursts does not fall by more than the measured margin, the count drops, or the wait is not acceptable.

**3. Image against decision.** *Measure first:* per burst run (a) mean then detect, (b) mask vote then detect, (c) box vote as the tracker does, (d) mean log-ratio into the stripe stage only. *Then:* keep the simplest that wins. *Hypothesis:* (a) and (d) beat (b); all beat one frame on flicker; (c) cannot rescue a barrel that is marginal in every frame. *Stop if:* (a) and (c) differ by less than the noise margin; then the tracker is enough.

**4. Mean of 8 with a lower brightness floor.** *Measure first:* on dim bursts, hue and saturation of barrel pixels with V under 25 in the mean of 8: inside the colour sectors or not. *Then:* average 8 frames and lower the floor step by step, on home frames only. *Hypothesis:* dark pixels have a stable hue after averaging (69 % to 91 % in the synthetic check), so the floor can drop without new false boxes. *Stop if:* averaged dark pixels sit outside the sectors (JPEG or clipping destroyed the colour); then only exposure control helps.

**5. Settled-frame selection.** *Measure first:* how many frames after a stop or a hand the channel means keep moving. *Then:* skip frames until the mean changes less than the limit, then detect. *Hypothesis:* removes failures from mid-change frames at no noise cost. *Stop if:* exposure is steady within one frame of stopping.

## Not verified

- This camera's sensor, JPEG quality, chroma subsampling, sharpening, temporal denoising, exposure times, true frame rate. All synthetic numbers rest on assumed values.
- Whether lamp bands exist or move in the project's rooms; the band arithmetic is mine.
- "Averaging reduces JPEG artifacts only as far as the input noise varies" and the gamma bias: inference plus synthetic tests, no source.
- The noise curve after the tone curve being non-monotonic: [4] and [5] support "depends on the response curve" and "linearity breaks down"; I did not find the word.
- Halving of flicker share at N = 4: a hypothesis.
- Not opened: Hanbury 2003, Mardia and Jupp, Buades et al. 2005, Joshi and Cohen 2010. Abstract or index entry only: Poplin 2006, Mertens 2007, Bennett and McMillan 2005, Gruen 2014. The two patents were read through page summaries.
- SIDD Figure 6a values; sub-pixel accuracy of `phaseCorrelate`. docs.opencv.org refused my fetch; I read the same text from the installed library and the GitHub header.
- RoboCup: no frame averaging found in the reports I searched; that is not proof none exists.

## References

1. EMVA (2021). *EMVA Standard 1288, Release 4.0 Linear.* https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf — read (sections 1.2, 2.4, 2.5, 3, 4, 8).
2. Healey, Kondepudy (1994). Radiometric CCD camera calibration and noise estimation. *IEEE TPAMI* 16(3), 267-276. https://cs.nyu.edu/~fergus/drafts/Healey94.pdf — read (parts).
3. Foi, Trimeche, Katkovnik, Egiazarian (2008). Practical Poissonian-Gaussian noise modeling and fitting for single-image raw-data. *IEEE Trans. Image Processing* 17(10). https://webpages.tuni.fi/foi/papers/Foi-PoissonianGaussianClippedRaw-2007-IEEE_TIP.pdf — read (parts).
4. Liu, Szeliski, Kang, Zitnick, Freeman (2008). Automatic estimation and removal of noise from a single image. *IEEE TPAMI* 30(2), 299-314. https://people.csail.mit.edu/celiu/pdfs/denoise_TPAMI.pdf — read (section 4).
5. Nam, Hwang, Matsushita, Kim (2016). A holistic approach to cross-channel image noise modeling and its application to image denoising. *CVPR 2016.* https://www.cv-foundation.org/openaccess/content_cvpr_2016/papers/Nam_A_Holistic_Approach_CVPR_2016_paper.pdf — read.
6. Anaya, Barbu (2014; journal version 2018). RENOIR - A dataset for real low-light image noise reduction. https://arxiv.org/abs/1409.8230 — read (section 2).
7. Plotz, Roth (2017). Benchmarking denoising algorithms with real photographs. *CVPR 2017.* https://arxiv.org/abs/1707.01313 — read (sections 2 to 4).
8. Abdelhamed, Lin, Brown (2018). A high-quality denoising dataset for smartphone cameras. *CVPR 2018.* https://www.eecs.yorku.ca/~mbrown/pdf/sidd_cvpr2018.pdf — read.
9. Hasinoff, Sharlet, Geiss, Adams, Barron, Kainz, Chen, Levoy (2016). Burst photography for high dynamic range and low-light imaging on mobile cameras. *ACM Trans. Graphics* 35(6) (SIGGRAPH Asia). https://hdrplusdata.org/hdrplus.pdf — read (parts).
10. Gruen, Seitz, Bernstein (2014). Implementation of robust image artifact removal in SWarp through clipped mean stacking. *PASP.* https://arxiv.org/abs/1401.4169 — abstract.
11. Astropy. `astropy.stats.sigma_clip`. https://docs.astropy.org/en/stable/api/astropy.stats.sigma_clip.html — read.
12. Piccardi (2004). Background subtraction techniques: a review. *IEEE SMC 2004.* https://zenodo.org/records/891536/files/article.pdf — read (sections 2.1, 2.2, 3).
13. Cucchiara, Grana, Piccardi, Prati (2003). Detecting moving objects, ghosts, and shadows in video streams. *IEEE TPAMI* 25(10), 1337-1342. https://aimagelab-legacy.ing.unimore.it/imagelab/pubblicazioni/pami_sakbot.pdf — read (parts).
14. Poplin (2006). An automatic flicker detection method for embedded camera systems. *IEEE Trans. Consumer Electronics* 52(2), 308-311. https://doi.org/10.1109/TCE.2006.1649642 — abstract (index entry).
15. Poplin, Zelman, Clark, Sachs (2007). Automatic flicker frequency detection device and method. US patent 7,187,405. https://patents.google.com/patent/US7187405 — read (through a page summary).
16. Lin, He, Tjandrasuwita (2014). Flicker band automated detection system and method. US patent 8,737,832. https://patents.google.com/patent/US8737832 — read (first part, through a page summary).
17. Kittler, Hatef, Duin, Matas (1998). On combining classifiers. *IEEE TPAMI* 20(3), 226-239. https://people.cs.pitt.edu/~chang/231/y14/combineclassifier.pdf — read (abstract, sections 5 to 7).
18. Gevers, Stokman (2004). Robust histogram construction from color invariants for object recognition. *IEEE TPAMI* 26(1), 113-118. https://staff.science.uva.nl/th.gevers/pub/GeversPAMI03.pdf — read (sections 1 to 3).
19. Hanbury (2003). Circular statistics applied to colour images. *Computer Vision Winter Workshop 2003*, 55-60. No URL found — not opened.
20. Restrepo Palacios, Rodriguez, Vejarano (2007). Circular processing of the hue variable. *VISAPP 2007.* https://www.scitepress.org/Papers/2007/20616/20616.pdf — read (introduction).
21. Mardia, Jupp (2000). *Directional Statistics.* Wiley. — not opened.
22. NIST/SEMATECH. *e-Handbook of Statistical Methods*, 6.3.2.4 EWMA control charts. https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm — read.
23. OpenCV. Motion analysis: `accumulate`, `accumulateSquare`, `accumulateWeighted`. https://docs.opencv.org/4.x/d7/df3/group__imgproc__motion.html — page not opened (fetch refused); same text read from the installed OpenCV 5.0.0.
24. OpenCV. Denoising: `fastNlMeansDenoisingColored`, `fastNlMeansDenoisingColoredMulti`. https://docs.opencv.org/4.x/d1/d79/group__photo__denoise.html and https://github.com/opencv/opencv/blob/4.x/modules/photo/include/opencv2/photo.hpp — header read.
25. Debevec, Malik (1997). Recovering high dynamic range radiance maps from photographs. *SIGGRAPH 97.* https://www.pauldebevec.com/Research/HDR/debevec-siggraph97.pdf — read (parts).
26. Mertens, Kautz, Van Reeth (2007). Exposure fusion. *Pacific Graphics 2007*, 382-390. https://www.jankautz.com/publications/exposure_fusion.pdf — abstract (index entry); PDF not opened.
27. Joshi, Cohen (2010). Seeing Mt. Rainier: lucky imaging for multi-image denoising, sharpening, and haze removal. *ICCP 2010.* — not opened; cited through [9], title from memory.
28. Bennett, McMillan (2005). Video enhancement using per-pixel virtual exposures. *ACM Trans. Graphics* 24(3), 845-852. https://doi.org/10.1145/1073204.1073272 — abstract (index entry).
29. Zickler, Laue, Birbach, Wongphati, Veloso (2009). SSL-Vision: the shared vision system for the RoboCup Small Size League. *RoboCup 2009*, LNAI, 425-436. https://www.cs.cmu.edu/~mmv/papers/09robocup-sslvision.pdf — read (parts).
30. B-Human (2019). *Team Report and Code Release 2019.* https://www.b-human.de/downloads/publications/2019/CodeRelease2019.pdf — read (sections 4.1.4, 5.3.1; searched for averaging).
31. Dutch Aibo Team (2005). Technical report, RoboCup 2005. https://staff.fnwi.uva.nl/a.visser/publications/DAT2005TechReport.pdf — read (section on colour tables).
32. Tomasi, Manduchi (1998). Bilateral filtering for gray and color images. *ICCV 1998.* https://users.soe.ucsc.edu/~manduchi/Papers/ICCV98.pdf — read (abstract, introduction).
33. Buades, Coll, Morel (2005). A non-local algorithm for image denoising. *CVPR 2005.* — not opened. Same authors (2011), Non-local means denoising, *Image Processing On Line* 1, 208-212. https://www.ipol.im/pub/art/2011/bcm_nlm/ — abstract.
