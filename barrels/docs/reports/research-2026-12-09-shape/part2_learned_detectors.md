# Part 2: classic learned detectors that are not deep (HOG, channel features, Haar, LBP)

> Part of `../RESEARCH-2026-12-09-shape.md`. Written by a research subagent on 2026-12-09; kept as written. Its suggestions were made without knowledge of the experiment log, so some of what it calls new may already be tried here; the summary page sorts that out.

Written 2026-12-09 for the barrel project. Marks on numbers: **paper** (from the cited source), **measured** (timed today on this laptop on a synthetic 640x480 image), **estimate** (my inference, not a source). Tags like [D1] point to the reference list, which says what I read.

## 0. Short answer

- Best fit: a **small linear classifier on HOG-type features, used as a verifier** on boxes the current detector already draws. The geometry gives the box, so every patch is resized to one fixed size. RoboCup teams did this in 2015 to 2017 [R3][R5].
- Cost: about **10 ms for 30 boxes** in plain numpy (measured). A sliding-window proposer with one scale per row costs **115 to 250 ms** (measured).
- All methods here change only the decision. No pixel is changed.
- Block or window normalization removes gain and offset. It does not remove a color cast, glare, a shadow edge on the barrel, or noise (section 3.7).
- The risk is the **10 places**, not the 537 instances. One team measured a linear HOG classifier falling from 89% to 60% accuracy at another venue [R5].
- Cascades (Haar, LBP) fit badly: gray only, thousands of positives in every report found, thousands of tests to explain, training tools disabled in OpenCV since 4.0 [O1].

## 1. What is installed (measured)

`cv2` 5.0.0, numpy 2.5.3, Python 3.13. In this build `cv2.HOGDescriptor`, `cv2.CascadeClassifier` and `cv2.ml` **do not exist**. The OpenCV 4-to-5 migration notes say Haar and HOG moved to `xobjdetect` in opencv_contrib and `ml` moved to contrib [O3]. scikit-learn, scikit-image, dlib and scipy are not importable. So today HOG and a linear classifier must be written in numpy (about 40 lines in my timing script), or a package must be added.

## 2. Summary table

| Method | Assumes | Use with known colors and geometry | Examples needed | Fails when | Cost per frame | Image or decision |
|---|---|---|---|---|---|---|
| HOG + linear SVM [D1] | Shape shows as local edge directions; fixed window; contrast can be normalized per block | Verifier on a 40x40 patch cut from the geometry box; one template per barrel type | 1239 + mirrors [D1]; saturates near 100 per template [S1]; about 1000 as a ball verifier [R5] | Edges vanish (glare, blur, dark noise); a shadow edge adds false gradients; look-alike edge layouts; new venue [R5] | Verifier 3 ms for 10 boxes, 10 ms for 30; proposer 115 to 250 ms (measured, numpy) | Decision |
| HOG, max-margin training (dlib) [K1] | Same; all sub-windows of training images are used | Not installed; fixed 80x80 window in the example, small objects need upsampling [K3] | 112 images for side-view cows [K1]; 18 faces in the example [K3] | Same as HOG | Not measured | Decision |
| Channel features, ICF / ACF [C1][C2] | Rectangle sums over LUV color and gradient channels, combined by boosted small trees | Natural for a two-color object: color channels plus stripe edges | 113 to 370 signs per class for traffic signs [C3] | Raw LUV moves with a warm lamp; worse at night [L2]; new venue [C3] | Channels 41 ms (measured, numpy); over 30 fps in the authors' code [C2] | Decision |
| Haar cascade [V1][V2] | A fixed gray pattern of bright and dark rectangles | Poor: gray only, the two colors are lost | 4916 faces + mirrors [V1]; 1100 balls [R1] | Backlight [V2]; clutter [R2]; few positives | Class missing here; 15 fps at 384x288 on a 700 MHz PC [V2] | Decision |
| LBP cascade [B1][B2] | Local order of gray values is stable | Same limits as Haar | 2728 positives for the SPL ball [R4] | Noise in flat regions; shadows and highlights [L1]; less accurate than Haar [R4] | Code image 1.8 ms (measured); cascade not measurable | Decision |
| Exemplar SVM / LDA template [E1][E2] | One positive and very many negatives define a template | One template per labelled barrel, or one LDA template from the mean barrel | 1 positive, millions of negatives [E1]; LDA needs no mining [E2] | Each template is narrow; scores need calibration [E1] | As HOG, per template (estimate) | Decision |

## 3. Notes per method

### 3.1 HOG + linear SVM (Dalal and Triggs 2005)

**The descriptor.** Take the gradient at each pixel with the filter [-1, 0, 1], no smoothing. Split the window into 8x8-pixel cells. In each cell make a 9-bin histogram of gradient direction (0 to 180 degrees), weighted by gradient size. Group cells into overlapping 2x2 blocks and normalize each block (L2-Hys: L2 norm, clip at 0.2, renormalize). A linear SVM puts one weight on each number [D1].

**What they tested about lighting** (paper [D1]; miss rate at 10^-4 false positives per window):
- Gamma and color space had "only a modest effect". RGB and LAB were equal; grayscale cost 1.5%; square-root gamma gained 1%; log lost 2%.
- Block normalization is what matters. L2-Hys, L2 and L1-sqrt were equal; plain L1 lost 5%; **no normalization lost 27%**.
- Smoothing before the gradient hurts: recall fell from 89% to 80% at sigma 2.

So the lighting defence is local contrast normalization, tested on ordinary photos of people. The paper has no test of colored light, glare or night.

**Color.** For color images they take the gradient per channel and keep the largest at each pixel [D1]. scikit-image's `hog` does the same [O4]. This uses color to find edges; it does not record which color is on which side. Signed gradients hurt for people but "help substantially" for cars and motorbikes [D1]. For a barrel with a fixed color order, signed gradients on an opponent channel should be informative (estimate).

**Window size.** The window is 64x128 with a 16-pixel margin; cutting the margin to 8 cost 6%. Cells of 6 to 8 pixels were best, the width of a limb in their images [D1]. A barrel at 40 cm is 25x28 pixels with a 6.8-pixel stripe: one 8-pixel cell is wider than the stripe. On the Caltech set the best detectors had 22 to 40% log-average miss rate for people over 80 pixels tall and 77 to 78% for 30 to 80 pixels, and small objects were found by upscaling the image [C4]. dlib does the same with an 80x80 window [K1][K3]. For barrels: resize the geometry box to a fixed patch (say 40x40 with margin, 4-pixel cells) so the stripe always covers about two cells (estimate).

**Hard negatives and data.** 1239 positives plus mirrors, 12180 random negatives. Train, scan the negative photos, add the false positives, train again: one round gained 5%, more rounds little [D1]. Zhu et al. found a HOG template saturates near 100 positives, and that the SVM's C must be re-chosen when the data size changes, or more data can make results worse [S1].

**Libraries.** OpenCV 4.x defaults equal the paper's (64x128, block 16, stride 8, cell 8, 9 bins, L2-Hys 0.2) [O2]; missing in the installed 5.0.0. scikit-image defaults: 9 bins, 8x8 cells, 3x3 cells per block, L2-Hys [O4].

**dlib and Max-Margin Object Detection (King 2015).** It trains on all sub-windows instead of a sample, so no hard-negative mining [K1]. Paper numbers: TU Darmstadt cows, 112 images, perfect detection in 10-fold cross-validation, 70 s of training; INRIA with 2416 positives; FDDB faces with about 5000 images per fold, where one rigid HOG filter beat Viola-Jones and a part model. The "very few examples" claim comes from dlib's example and blog, not the paper: 4 images with 18 faces [K2][K3]. The example warns that C must be tuned on unseen images and that boxes smaller than the window, or of another aspect ratio, cannot be learned [K3].

### 3.2 Color in HOG-type features: channel features

**Integral Channel Features** (Dollár et al. 2009) compute "channels" of the image: LUV color, gradient magnitude, six gradient-direction maps. A feature is the sum of one rectangle in one channel; boosting picks the useful ones [C1]. On INRIA (paper [C1], detection rate at 10^-4 false positives per window): gray alone 30.7%; LUV alone 55.8%; gradient histograms alone 87.2%; **LUV + magnitude + histograms 91.9%**. Depth-two trees beat stumps (83.2%).

**Aggregated Channel Features** (2014): the same ten channels summed in 4x4 blocks, 2048 depth-two trees, about 10 minutes of training, over 30 fps on 640x480 [C2].

**Closest published case: traffic signs.** Rigid, small, defined by color and shape. Mathias et al. used channel features with a 56x56 model for signs of 16 to 128 pixels. Trained on 600 images holding 113, 154 and 370 signs of three classes, AUC was 91.9, 100 and 99.3%. Training: 45 minutes per class, four rounds of 2000 hard negatives [C3]. The same table shows the venue problem: trained on the Belgian set and tested on the German one, AUC was 76.4, 78.5 and 91.1% [C3].

**Explicit color next to HOG.** Khan et al. report that fusing color into the shape feature early can hurt, and that a separate compact color part added to HOG helps (abstract only) [C5].

**Limit.** LUV is raw color; nothing in the feature corrects a warm lamp. On the KAIST set, color-only ACF had 81.1% log-average miss rate by day and 90.2% by night [L2].

### 3.3 Haar cascades (Viola and Jones; Lienhart and Maydt)

**How it works.** A feature is the difference of rectangle sums of gray values, read in a few lookups from an integral image. AdaBoost picks one feature per round as a threshold test. Stages of growing size are chained; most windows are rejected early. Negatives for each new stage are the false positives so far [V1][V2].

**Numbers** (paper [V1][V2]): 4916 faces at 24x24 plus mirrors; 9544 images without faces (about 350 million windows); 38 stages, about 6060 features, 8 to 10 evaluated per window on average; 15 fps at 384x288 on a 700 MHz Pentium III; training "on the order of weeks".

**Lighting defence.** Every window is variance-normalized [V2]. That removes gain and offset of the window. Harsh backlight still caused failures; a robust normalization helped but was too slow [V2]. Lienhart and Maydt added 45-degree features and got about 10% fewer false alarms at the same hit rate [V3].

**OpenCV tools.** `opencv_createsamples` and `opencv_traincascade` are disabled since 4.0; the docs say to use the 3.4 branch [O1]. Making many positives from one image "works decently for fixed objects, like very rigid logo's" and "tends to fail rather soon for less rigid objects"; the tutorial adds that 100 real images can beat 1000 generated ones [O1]. The generator rotates the object, changes intensity, adds noise and pastes it on backgrounds, in gray [O1]. It does not model colored light, glare or shadows.

### 3.4 LBP and LBP cascades

LBP compares each pixel with its eight neighbours and stores the answers as a code. The code is "by definition invariant against any monotonic transformation of the gray scale" [B1]. MB-LBP compares block averages instead of pixels, because plain LBP is "much affected by noise" [B2]; OpenCV's LBP cascade uses it. The OpenCV docs say LBP trains and runs several times faster than Haar and that quality depends mostly on the data [O1]. Teams that compared them saw lower accuracy: "LBP is faster, but less accurate" [R4]; NimbRo found LBP results "poor" on their ball [R3].

### 3.5 One positive: Exemplar SVMs and LDA templates

Malisiewicz et al. train one linear SVM on HOG per positive, against millions of negative windows. Each template is narrow and scores must be calibrated on held-out data. On VOC 2007: mAP 0.227, against 0.097 for a Dalal-Triggs single template [E1]. Hariharan et al. replace the SVM with LDA: weights = inverse background covariance times (positive mean minus background mean), background statistics computed once, no hard-negative mining. On INRIA: 75.1% AP against 79.7% for their SVM [E2]. This is the cheapest thing to try and every step can be explained.

### 3.6 Sample sizes reported

| Task | Method | Positives / negatives | Source |
|---|---|---|---|
| Faces | Haar cascade | 4916 (+mirrors) / 9544 images | [V1] |
| People | HOG + SVM | 1239 (+mirrors) / 12180 + hard | [D1] |
| Any class | HOG template | saturates near 100 per template | [S1] |
| Cows, side view | HOG, max-margin | 112 images | [K1] |
| Traffic signs | channel features | 113 to 370 per class | [C3] |
| Ball, mid-size league | Haar + AdaBoost | 1100 at 19x19 / 10000 | [R1] |
| Ball | Haar cascade on edges | 570 to 1000 images | [R2] |
| Ball, humanoid league | HOG cascade as verifier | about 400 (x10 by rotation, mirror) / 700 | [R3] |
| Ball, SPL | LBP cascade, 16x16 | 2728 / 16000 | [R4] |
| Ball, SPL | HOG + SVM verifier, 32x32 | about 1000 / about 15000 | [R5] |

For a rigid simple object, working systems used a few hundred to a few thousand positives.

### 3.7 What normalization removes and what it does not

- **Removed:** gain and offset over a block (HOG [D1]) or a window (variance normalization [V2]); any monotonic gray change in a pixel neighbourhood (LBP [B1]).
- **Partly:** a color cast. Max-channel gradients still find the edge, but raw color channels shift (estimate; no source measured this).
- **Not removed, with evidence:** Tan and Triggs show LBP's reliability "decreases significantly under large illumination variations", because shadows and highlights are not monotonic changes, and that LBP is sensitive to noise in near-uniform regions. On the hardest lighting subset of Extended Yale-B, LBP recognition was 44.4%; with their preprocessing (gamma, difference of Gaussians, contrast equalization) 87.5% [L1]. That is face recognition, not detection, but it is the clearest measurement. Viola and Jones report backlight failures [V2]. ACF is worse at night [L2].
- **Not removed, no measurement found:** glare on a glossy table, JPEG blocks, low-light noise.

### 3.8 RoboCup practice just before CNNs

- **Tübingen, mid-size league, 2004:** Viola-Jones features and AdaBoost for a ball without color; 91.6% detection, 0.015% false positives on a random split of their own pictures [R1].
- **Mitri et al. 2004/2005:** Haar-type cascade on edge images. Good on the field (26 to 37 of 45), bad in clutter (0 to 9 of 45) [R2]. A color attention step that proposes at most five regions cut false positives from 160 to 23 on 180 images; hits went from 146 to 141 [R2b].
- **NimbRo 2015 to 2017 (league winner):** candidates from color, shape and size, then a HOG cascade trained with AdaBoost. No sliding window. Training took about 10 hours; Haar was comparable but ten times slower to train. Lighting robustness is claimed without numbers [R3].
- **SPQR 2017:** LBP cascade from `opencv_traincascade`, gray, run on predicted patches. Lighting robustness shown by pictures only [R4].
- **UT Austin Villa 2016/2017:** blob heuristics pick one candidate; a linear SVM on HOG (8x8 cells) of a 32x32 gray patch verifies it. **Venue test:** trained at the US Open, tested at RoboCup, accuracy fell from 0.893 to 0.595 and recall from 0.655 to 0.325; the other way round recall was 0.001. Their conclusion: retrain on site [R5].
- **B-Human 2016:** no learning; contour fit and a brightness pattern check [R6]. CNN detectors followed, for example [R7].

### 3.9 Explainability, and verifier against detector

A linear SVM on HOG is one weight per cell and direction and can be drawn as a picture [D1][K3]. A student can explain it: gradient, histogram, normalize, weighted sum, threshold. A cascade is thousands of threshold tests picked by boosting (about 6060 in [V1]); OpenCV can draw them stage by stage [O1], but nobody can say why a stage has its features. ACF has 2048 small trees [C2].

A cheap proposer followed by a learned verifier is standard. The vehicle-detection review of Sun, Bebis and Miller describes most systems as hypothesis generation then hypothesis verification [H1]. Known ground geometry cuts the search: Benenson et al. report 8 times fewer windows and double speed from a ground-plane constraint [H2]. My timing agrees: 2.0 s for a full pyramid, 115 to 250 ms with one scale per row.

### 3.10 Over-fitting with 10 places

Torralba and Efros trained on one dataset and tested on others: car classification fell from 53.4% to 27.5% on average. They also measured a drop when the negatives came from other sources than the training set [G1]. The traffic-sign and RoboCup results above show the same effect at small scale [C3][R5]. Guards the sources support: test on a held-out place (already the rule here); take negatives from many places, including empty frames [G1]; one round of hard negatives [D1]; re-choose C when the data changes [S1][K3]. Augmenting brightness, color and noise is my suggestion; the RoboCup teams only augmented rotation and mirroring [R3].

## 4. Measured cost (this laptop, numpy + cv2, synthetic image)

The machine was heavily loaded (load average near 300). Three runs differed by up to ten times; this is the steadiest run, median of 40 repeats.

| Step | Time |
|---|---|
| HOG verifier, 40x40 patch, 4-pixel cells, 2916 numbers: 10 boxes / 30 boxes | 3.3 ms / 9.7 ms |
| Same plus a 10x10 LUV thumbnail, 30 boxes | 10.5 ms |
| Gradient-direction channels, whole frame | 21 ms |
| Linear template score, whole frame, one scale | 12 ms |
| Ten ACF-like channels, whole frame | 41 ms |
| `cv2.integral` (sum / sum and squares) | 0.12 ms / 0.72 ms |
| LBP 3x3 code image | 1.8 ms |
| HOG proposer, one scale per row, 10 to 13 scale bands | 115 to 250 ms |
| HOG proposer, full pyramid, no geometry | 2000 ms |

The banded proposer needs the row-to-width map. I did not have the camera height, so I assumed 4, 6 and 9 cm; the range covers all three. Cascade speed could not be measured (class missing). Training cost at this data size: seconds to minutes for a linear model (estimate; 15 to 30 minutes for 1000 + 15000 patches in [R5]); hours for a cascade [R3].

## 5. Experiment suggestions, ranked

**1. HOG verifier on the detector's own boxes.** Measure first, per held-out place: how many wrong boxes the current detector draws on clutter and how many true ones. That is the most a verifier can win, because it can only veto. Train on the other nine places. Positives: labelled boxes resized to 40x40 with margin, plus mirrors. Negatives: the detector's wrong boxes plus random geometry-consistent boxes from empty and clutter frames; one round of hard negatives. Start with the LDA template of [E2] (closed form, no solver), then a numpy linear SVM. Compare gray HOG, max-channel HOG, and HOG plus a small opponent-color thumbnail. Judge with `judge.py` and the gate, per place. Expected gain: fewer boxes on the jar, tin, package and hand; no gain in recall. Stop if the held-out place score is far below the within-place score, as in [R5], or if any place loses true boxes beyond the margin.

**2. Learning curves: instances against places.** With the verifier of 1, train on 50, 100, 200, 400 instances, and separately on 3, 5, 7, 9 places. If the instance curve is flat and the place curve still rises, more frames at the same places will not help; new places will. This answers the over-fitting worry with the project's own data. Stop when both curves are drawn.

**3. Lighting augmentation for the verifier.** Measure first: verifier score split by light condition. Then add training copies with random gain, gamma, per-channel gain (a cast) and noise. Judge leave-one-place-out and also leave-one-light-out. Expected gain: small for gain and gamma, since block normalization covers them [D1]; possibly real for casts. Stop if held-out-light scores do not move.

**4. A channel-feature template as second proposer where the color mask fails.** Measure first, with no training: on warm, dim and glare frames, does a plain template on normalized gradient plus opponent channels rank the labelled box in the top five geometry-consistent windows of its row? Only if yes, train it with hard negatives and feed its boxes to the verifier. Cost: 115 to 250 ms more per frame. Expected gain: unknown; this is the only suggestion that can add recall. Stop if the true box is not in the top five on the held-out place.

**Not suggested:** a Haar or LBP cascade, for the reasons in section 0.

**Is 537 instances at 10 places enough?** For a linear verifier, the count is enough by every number in section 3.6. For a sliding-window proposer it is borderline, since two barrel types halve the data per template. For generalization the unit that counts is the place and the light, and ten places is few. I expect a visible gap between within-place and held-out-place scores; experiment 2 will show its size.

## 6. Not verified

- Khan et al. 2012: abstract only. Opponent-color HOG and color-SIFT papers (van de Sande et al.): not opened, not used.
- Tan and Triggs: I read the 2007 conference version, not the 2010 journal version.
- Treptow and Zell 2004 (journal) not opened; numbers are from the team paper that summarizes it [R1]. GTSDB paper (Houben et al. 2013) not opened; sign counts are from [C3].
- The OpenCV 4.x HTML tutorial was blocked; I read the 3.4 markdown source. The dlib blog was read through a summarizing fetch; the example source directly.
- That OpenCV cascades are gray-only rests on the tutorial's wording and SPQR's use; I did not read the detection source.
- No source measured HOG, Haar or LBP detection under glare, JPEG artifacts or colored light.
- Cascade and C++ HOG timings on this laptop; the camera height; timings on an idle machine.
- Farazi et al. write "20 weak classifiers" for a cascade trained in 10 hours; reported as printed.

## 7. References

- [D1] Dalal, Triggs. Histograms of Oriented Gradients for Human Detection. CVPR 2005. https://lear.inrialpes.fr/people/triggs/pubs/Dalal-cvpr05.pdf — read
- [K1] King. Max-Margin Object Detection. arXiv:1502.00046, 2015. https://arxiv.org/abs/1502.00046 — read
- [K2] King. Dlib 18.6 released: Make your own object detector! Blog, 2014. http://blog.dlib.net/2014/02/dlib-186-released-make-your-own-object.html — read through a summarizing fetch
- [K3] dlib, `examples/fhog_object_detector_ex.cpp`. https://github.com/davisking/dlib/blob/master/examples/fhog_object_detector_ex.cpp — read
- [C1] Dollár, Tu, Perona, Belongie. Integral Channel Features. BMVC 2009. https://pdollar.github.io/files/papers/DollarBMVC09ChnFtrs.pdf — read
- [C2] Dollár, Appel, Belongie, Perona. Fast Feature Pyramids for Object Detection. IEEE TPAMI 2014. https://pdollar.github.io/files/papers/DollarPAMI14pyramids.pdf — read (ACF section)
- [C3] Mathias, Timofte, Benenson, Van Gool. Traffic Sign Recognition: How far are we from the solution? IJCNN 2013. https://rodrigob.github.io/documents/2013_ijcnn_traffic_signs.pdf — read (detection part)
- [C4] Dollár, Wojek, Schiele, Perona. Pedestrian Detection: An Evaluation of the State of the Art. IEEE TPAMI 2012. https://pdollar.github.io/files/papers/DollarPAMI12peds.pdf — read (scale sections)
- [C5] Khan, Anwer, van de Weijer, Bagdanov, Vanrell, Lopez. Color Attributes for Object Detection. CVPR 2012. https://mlanthology.org/cvpr/2012/khan2012cvpr-color — abstract
- [V1] Viola, Jones. Rapid Object Detection using a Boosted Cascade of Simple Features. CVPR 2001. https://www.cs.cmu.edu/~efros/courses/LBMV07/Papers/viola-cvpr-01.pdf — read
- [V2] Viola, Jones. Robust Real-Time Face Detection. IJCV 57(2), 2004. https://www.face-rec.org/algorithms/Boosting-Ensemble/16981346.pdf — read
- [V3] Lienhart, Maydt. An Extended Set of Haar-like Features for Rapid Object Detection. ICIP 2002. https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/docId/67686 (text read from the Wayback copy of the author's ICIP2002.pdf) — read
- [B1] Ojala, Pietikäinen, Mäenpää. Multiresolution Gray-Scale and Rotation Invariant Texture Classification with Local Binary Patterns. IEEE TPAMI 24(7), 2002. Copy read: http://vision.stanford.edu/teaching/cs231b_spring1415/papers/lbp.pdf — read (abstract, introduction)
- [B2] Liao, Zhu, Lei, Zhang, Li. Learning Multi-scale Block Local Binary Patterns for Face Recognition. ICB 2007. http://www.cbsr.ia.ac.cn/users/scliao/papers/Liao-ICB07-MBLBP.pdf — read (first sections)
- [L1] Tan, Triggs. Enhanced Local Texture Feature Sets for Face Recognition under Difficult Lighting Conditions. AMFG 2007, LNCS 4778 (Wayback copy of lear.inrialpes.fr/pubs/2007/TT07/Tan-amfg07a.pdf) — read. Journal version, IEEE TIP 19(6), 2010, https://hal.science/hal-00565029 — not opened
- [L2] Hwang, Park, Kim, Choi, Kweon. Multispectral Pedestrian Detection: Benchmark Dataset and Baseline. CVPR 2015. https://openaccess.thecvf.com/content_cvpr_2015/papers/Hwang_Multispectral_Pedestrian_Detection_2015_CVPR_paper.pdf — read (results)
- [E1] Malisiewicz, Gupta, Efros. Ensemble of Exemplar-SVMs for Object Detection and Beyond. ICCV 2011. https://www.cs.cmu.edu/~efros/exemplarsvm-iccv11.pdf — read
- [E2] Hariharan, Malik, Ramanan. Discriminative Decorrelation for Clustering and Classification. ECCV 2012. https://www.cs.cmu.edu/~deva/papers/who.pdf — read (parts)
- [S1] Zhu, Vondrick, Ramanan, Fowlkes. Do We Need More Training Data or Better Models for Object Detection? BMVC 2012. https://www.ics.uci.edu/~fowlkes/papers/zvrf-bmvc12.pdf — read
- [G1] Torralba, Efros. Unbiased Look at Dataset Bias. CVPR 2011. https://people.csail.mit.edu/torralba/publications/datasets_cvpr11.pdf — read
- [H1] Sun, Bebis, Miller. On-Road Vehicle Detection: A Review. IEEE TPAMI 28(5), 2006. https://www.cse.unr.edu/~bebis/VelDetReviewPAMI.pdf — read (sections 4 to 6)
- [H2] Benenson, Mathias, Timofte, Van Gool. Pedestrian Detection at 100 Frames per Second. CVPR 2012. https://rodrigob.github.io/documents/2012_cvpr_pedestrian_detection_at_100_frames_per_second.pdf — read
- [R1] Heinemann, Plagge, Treptow, Zell. Tübingen mid-size team paper on tracking, 2004, venue not checked (Wayback copy of www.ra.cs.uni-tuebingen.de/publikationen/2004/heinemann04tracking.pdf) — read (section 4.2). It summarizes Treptow, Zell, Real-time object tracking for soccer-robots without color information, Robotics and Autonomous Systems 48, 2004 — not opened
- [R2] Mitri, Pervölz, Surmann, Nüchter. Fast Color-Independent Ball Detection for Mobile Robots. 2004, venue not checked. https://infoscience.epfl.ch/record/90537/files/mitri04fast.pdf — read
- [R2b] Mitri, Frintrop, Pervölz, Surmann, Nüchter. Robust Object Detection at Regions of Interest with an Application in Ball Recognition. ICRA 2005. https://www.inf.uni-hamburg.de/en/inst/ab/cv/media/frintrop-paper-bonn/mitri-frintrop-etal-icra05.pdf — read
- [R3] Farazi, Allgeuer, Behnke. A Monocular Vision System for Playing Soccer in Low Color Information Environments. Workshop on Humanoid Soccer Robots, Humanoids 2015. https://arxiv.org/abs/1809.11078 — read. Also the NimbRo winner papers for 2016, https://arxiv.org/abs/1809.11127, and 2017, https://arxiv.org/abs/1809.05361 — read (vision sections)
- [R4] Bloisi, Del Duchetto, Manoni, Suriani. Machine Learning for Realistic Ball Detection in RoboCup SPL. arXiv:1707.03628, 2017. https://arxiv.org/abs/1707.03628 — read
- [R5] Menashe, Kelle, Genter, Hanna, Liebman, Narvekar, Zhang, Stone. Fast and Precise Black and White Ball Detection for RoboCup Soccer. RoboCup 2017 symposium. https://www.cs.utexas.edu/~AustinVilla/papers/LNAI17-jmenashe.pdf — read
- [R6] Röfer, Laue et al. B-Human Team Description for RoboCup 2016. https://www.ais.uni-bonn.de/robocup.de/2016/TDPs/StandardPlatform/RoboCup_2016_SPL_TDP_B-Human.pdf — read (ball section)
- [R7] Leiva, Cruz, Bugueño, Ruiz-del-Solar. Playing Soccer without Colors in the SPL: A Convolutional Neural Network Approach. 2018. https://arxiv.org/abs/1811.12493 — abstract and overview
- [O1] OpenCV. Cascade Classifier Training tutorial, 3.4 source. https://github.com/opencv/opencv/blob/3.4/doc/tutorials/objdetect/traincascade.markdown — read. The 4.x page, https://docs.opencv.org/4.x/dc/d88/tutorial_traincascade.html — not opened (blocked)
- [O2] OpenCV 4.x, `objdetect.hpp` (HOGDescriptor). https://github.com/opencv/opencv/blob/4.x/modules/objdetect/include/opencv2/objdetect.hpp — read
- [O3] OpenCV wiki. OpenCV 4 to 5 migration. https://github.com/opencv/opencv/wiki/OpenCV-4-to-5-migration — read
- [O4] scikit-image v0.24.0, `skimage/feature/_hog.py`. https://github.com/scikit-image/scikit-image/blob/v0.24.0/skimage/feature/_hog.py — read

The timing scripts were throwaways and are not kept.
