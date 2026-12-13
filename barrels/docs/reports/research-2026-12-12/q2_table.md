# R12 Q2: reading the table color from the bottom rows (TODO L-g)

> Part of `../RESEARCH-2026-12-12.md`. Written by a research subagent on 2026-12-12; kept as written. Reading only: nothing ran on project frames. Its experiment ideas were merged and re-ranked on the summary page.

Written 2026-12-12. Reading only. "Inference" marks my own reasoning. Every method here changes the decision only, never a pixel.

## Direct answer

1. Read the table as the **peaks of a hue and saturation histogram** of the masked bottom band, not as a median with a MAD box. A second group (barrel, shadow, grout) does not move a peak or widen it.
2. No source trusts one frame's bottom band without a second cue: Ulrich and Lee wait until the robot has driven over the patch, Dahlkamp uses a laser. Still frames have neither, so the guards must sit in the frame.
3. No source asks exactly "is this color range safe on this floor". Nearest: Ulrich's bin threshold, Dahlkamp's 3 sigma distance, Swain & Ballard's ratio histogram.
4. Proposed test: the share of clean table pixels inside the added part of the range, and the distance from each table peak to the range edge in units of the peak's spread.
5. No answer means the narrow ranges. Dahlkamp's vision says "drivable" or "unknown", never "obstacle".

## Methods

| method | assumes | fit to the barrels | fails when | cost |
|---|---|---|---|---|
| Bottom window is floor (Lorigo 1997) | Nothing right in front; one patch describes the floor | L-g without masks | Object in the window; broad patterns; sharp shadows; specular spots; legs mirroring the carpet | 64x64 images |
| Reference area, histograms, driven-over queue (Ulrich 2000; Lee 2016) | Objects differ from the floor; odometry | Histogram and bin threshold fit; the queue does not | Object the floor's color; new surface; shallow area misses highlights | 200 ms at 320x260 (1999); Lee 87.9 ms |
| Several road classes, updated from the last result (Navlab reports) | Slow change; first frame hand-labelled | More than one table class; a safety zone round boxes | Fast light change; dark shadow | 30x32 images |
| Trusted patch, Gaussians, 3 sigma (Dahlkamp 2006) | Another sensor proves the patch | Model and distance fit; the proof is missing | Object the road's color; spread near zero on uniform road | 12 fps at 320x240 |
| Biggest histogram peak (HTWK 2011, 2014) | Floor is the largest group | Fits a masked band | Floor is not the largest group | few pixels |
| Median and MAD (v1) | Over half the band is table; symmetric spread | Tried, dropped | See below | 3.9 ms* |
| Histogram peaks, mean shift (Comaniciu & Meer 2002) | Table is the densest group | Best fit; two table colors stay two peaks | Paint is the peak in a close-up; small groups lost | 0.16 ms*; mean shift 18 ms* |
| RANSAC, least median of squares | A minimum consensus | Gives the "no answer" rule | A tight wrong cluster wins | small |
| Per-pixel mixtures, selective update (Stauffer 1999; Cucchiara 2003) | Many frames, fixed camera | Only the mask logic | A wrong mask is never corrected | 11 to 13 fps at 160x120 |
| Ratio histogram (Swain & Ballard 1991) | Object colors are rare in the scene | Per-bin form of the safe test | Table and paint share bins | 4 per second (1991) |

*Timed here on a synthetic random 640x480 frame, 80-row band, numpy and OpenCV; not on project photos.

## Notes

- **Ulrich & Nourbakhsh.** One hue and one intensity histogram of the trapezoid, because histograms "naturally represent multi-modal distributions". A pixel is an obstacle if its hue bin holds under 60 reference pixels or its intensity bin under 80. Guard: a patch joins the model after 1 m of travel, and is dropped if the heading changed over 18 degrees. On Lorigo: it "requires the reference area to always be free of obstacles".
- **Lee, Yi, Cho.** Camera 6.3 cm high (ours 4.3). The lower 15 rows are stored only "when no obstacle is detected" there, by geometry, not color. At start-up: "A risk exists ... that the reference area ... is not obstacle free."
- **Navlab.** Two road and two non-road classes (four each in 1987). A 64-pixel "safety zone" at the road edge "prevents the corruption of the color model".
- **Dahlkamp.** Only Gaussians above 30 % of the largest mass count; road is within 3 sigma; a noise floor is added because uniform road had a spread "less than one brightness value". In Fig. 5 the patch fills with grass and the model accepts grass within a second.
- **Cucchiara.** With pixel-level masks "all the errors made during background subtraction will consequently affect the selective background update", up to "deadlock".
- **Rousseeuw & Croux.** The median stays bounded "when fewer than 50% of the data points are replaced". The MAD also breaks at 50 % and "takes a symmetric view on dispersion".
- **Swain & Ballard.** R = min(M / I, 1), so "colors that appear in other objects besides the target are deemphasized".
- **Others.** HTWK (peak of a chroma histogram) and B-Human 2018 (four Gaussians) state no guard against robots covering the field; rUNSWift 2018 dropped color. Horswill's texture-free floor failed on shiny floors, shadows and carpet borders. Sridharan & Stone 2007: a floor under uneven light was multi-modal, one Gaussian failed, a histogram worked.

**The v1 failure in these terms.** Inference, checked on synthetic numbers: a tight table cluster with a share covered by something far away on one side. At 30 % covered the median moves 0.6 table standard deviations and the MAD grows 1.8 times; at 40 %, 1.0 and 2.9 times; at 45 %, 1.4 and 4.0 times; past 50 % both break. So the measured ballooning (38 to 55 against 13 to 19) is what 40 to 45 % cover does **below** the breakdown point. Breakdown means unbounded error; bias comes earlier. Scale fails first because the MAD window must hold half of all pixels and so stretches across the table cluster, while the median only slides inside it. k = 3 triples the error. The other v1 loss (shadowed faces near a gray table) is Ulrich's first assumption failing; no estimator repairs it.

## Answers

**(a) Reading the table.**
1. Mask found barrels and close-up boxes, grown by a margin plus a strip below for the shadow. Drop clipped and very dark pixels.
2. Histogram hue and saturation of the rest, smooth, take the peaks. Keep each peak with at least 30 % of the largest mass, so grain or grout gives two table colors. Give each peak a spread with a noise floor.
3. Answer "no table" if: clean area is under a set share of the band; the kept peaks hold too little of it; the largest peak lies inside the narrow orange or blue range (a missed close-up); or fewer than two of the left, middle and right thirds agree with the pooled peak.

**(b) Is the wider range safe here.** Per class and per added part (hue 13 to 20; hue 95 to 103; S 60 to 113):
- Share: the fraction of clean table pixels in the added part, below about 1 %.
- Margin: (range edge minus peak) / spread, at least 3 for every kept peak. A dark table (S near 35, floor 60) passes; warm wood fails.
- Finer (Inference from the ratio histogram): switch off only the bins the table fills.

**(c) No answer.** Narrow ranges; the side boxes stay "the table" for the body comparison. A wrong "safe" adds stray boxes; a wrong "unsafe" only loses a gain.

## Two experiments

**1. Does the peak survive cover?** Measure first: boxed train frames grouped by the share of the band under labelled boxes; v1 statistic, peak and guarded peak, masked and unmasked, against the same place's empty frames. Table: distance to that reference and the no-answer rate. Hypothesis: the guarded peak stays within one spread up to 50 % cover; v1's scale doubles by 30 %. Stop if the peak lands on paint or shadow with no guard firing, or if the table's own color moves between empty and boxed frames (auto white balance) by more than the margin in (b).

**2. Does the test separate the tables?** Measure first: share and margin per train frame, beside what the widened candidate did there in existing judged runs (barrels gained, strays added), per place and light. Then gate the widening and judge leave one place out with `tools/judge.py`. Hypothesis: warm wood and beige tile fail, the dark table passes, most lamp gains stay. Stop if gains and strays fall in the same frames; then only the per-bin form is left.

## Not verified

- Thorpe et al. 1988 not opened; Navlab claims come from two CMU year-end reports. SCARF and UNSCARF: abstracts only. Hampel 1974 not opened. Reinhardt's thesis read only as his slides.
- Rousseeuw 1984 read for the breakdown definitions only.
- A table edge inside the band, or other floor beyond it, is covered by no source; Ulrich notes a shallow area "is not always sufficiently representative".
- Every threshold (30 %, 3, 1 %) is borrowed or a guess; fit them on train frames.

## References (opened and read)

- Ulrich & Nourbakhsh (2000), Appearance-based obstacle detection with monocular color vision, AAAI. https://www.cs.cmu.edu/~illah/PAPERS/abod.pdf
- Lorigo, Brooks, Grimson (1997), Visually-guided obstacle avoidance in unstructured environments, IROS. http://people.csail.mit.edu/brooks/papers/final-iros.pdf
- Horswill (1993), Polly: a vision-based artificial agent, AAAI. https://cdn.aaai.org/AAAI/1993/AAAI93-123.pdf
- Thorpe & Kanade (1987), 1986 year end report for road following, CMU-RI-TR-87-11. https://www.ri.cmu.edu/pub_files/pub3/thorpe_charles_1987_1/thorpe_charles_1987_1.pdf
- Thorpe & Kanade (1988), 1987 year end report for road following, CMU-RI-TR-88-4. https://www.ri.cmu.edu/pub_files/pub3/thorpe_charles_1988_1/thorpe_charles_1988_1.pdf
- Dahlkamp, Kaehler, Stavens, Thrun, Bradski (2006), Self-supervised monocular road detection in desert terrain, RSS. http://www.roboticsproceedings.org/rss02/p05.pdf
- Lee, Yi, Cho (2016), A monocular vision sensor-based obstacle detection algorithm for autonomous robots, Sensors 16(3):311. https://www.mdpi.com/1424-8220/16/3/311
- Stauffer & Grimson (1999), Adaptive background mixture models for real-time tracking, CVPR. http://www.ai.mit.edu/projects/vsam/Publications/stauffer_cvpr98_track.pdf
- Cucchiara, Grana, Piccardi, Prati (2003), Detecting moving objects, ghosts and shadows in video streams, IEEE TPAMI. https://aimagelab-legacy.ing.unimore.it/imagelab/pubblicazioni/pami_sakbot.pdf
- Rousseeuw & Croux (1993), Alternatives to the median absolute deviation, JASA (pages 1273 and 1274 read). https://wis.kuleuven.be/stat/robust/papers/publications-1993/rousseeuwcroux-alternativestomedianad-jasa-1993.pdf
- Rousseeuw (1984), Least median of squares regression, JASA. https://www.eecs.yorku.ca/course_archive/2010-11/W/6338/lectures/LeastMedianOfSquares.pdf
- Fischler & Bolles (1981), Random sample consensus, CACM (the consensus threshold, or "terminate in failure"). https://www.sri.com/wp-content/uploads/2021/12/ransac-publication.pdf
- Comaniciu & Meer (2002), Mean shift, IEEE TPAMI (pages 603 and 608 read). https://courses.csail.mit.edu/6.869/handouts/PAMIMeanshift.pdf
- Swain & Ballard (1991), Color indexing, IJCV (pages 17 to 25 read). https://www.cs.utexas.edu/~dana/Swain1.pdf
- Sridharan & Stone (2007), Structure-based color learning on a mobile robot under changing illumination, Autonomous Robots. https://www.cs.utexas.edu/~AustinVilla/papers/AURO07-mohan.pdf
- Reinhardt (2011), Kalibrierungsfreie Bildverarbeitungsalgorithmen, slides. https://www2.informatik.hu-berlin.de/~naoth/docs/events/2011_robow/nao_htwk_image_processing.pdf
- Nao-Team HTWK, Team research reports 2011 and 2014. https://robots.htwk-leipzig.de/fileadmin/portal/m_nao/Publikationen/TRR_2011.pdf?lang=de and https://robots.htwk-leipzig.de/fileadmin/portal/m_nao/Publikationen/TRR_2014.pdf?lang=de
- B-Human (2018), Team description paper. https://b-human.de/downloads/publications/2018/TDP2018.pdf
- rUNSWift (2018), Team report. https://liangdeli.github.io/papers/rUNSWift_Team_Report_2018.pdf

## Abstract only, not used as evidence

- Thorpe, Hebert, Kanade, Shafer (1988), Vision and navigation for the Carnegie-Mellon Navlab, IEEE TPAMI 10(3). https://ri.cmu.edu/?p=15404
- Crisman & Thorpe (1993), SCARF, IEEE Trans. Robotics and Automation 9(1). https://www.ri.cmu.edu/?p=13457
- Crisman & Thorpe (1991), UNSCARF, ICRA. https://ri.cmu.edu/?p=13231
