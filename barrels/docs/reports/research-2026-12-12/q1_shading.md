# R12 Q1: comparing colors across a shading change on one object

> Part of `../RESEARCH-2026-12-12.md`. Written by a research subagent on 2026-12-12; kept as written. Reading only: nothing ran on project frames. Its experiment ideas were merged and re-ranked on the summary page.

2026-12-12, research agent. Reading only; the repo is unchanged. "Inference" marks my own reasoning. Only [1] to [18] were opened and read.

## Direct answer

1. On one paint, shading scales R, G and B together and cannot swap which band is redder. "Same sign on both sides" tests "still the same two materials"; "darker along the same color line" tests "same surface, shaded" [4][5].
2. Real shadows are not a pure scaling. Fill light of another color moves the dark end of the line away from black [10][11], so a shaded half can be less saturated. Shadow tests allow for it [6][7].
3. The `+8` adds its own squeeze in dark bands. It explains part of 1.52 against 0.52, not all.
4. So: full strength on the better-lit side; on the dim side the same sign and a size above that side's own noise; trust the weak side only if the dim body band reads as "the lit body band, darker".
5. All of it is band means: well under 1 ms a frame on top of stage 11 (estimate).

## Table

| method | assumes | fit to the barrels | fails when | cost |
|---|---|---|---|---|
| rgb, c1c2c3, hue, l1l2l3 [1] | matte, white light, linear values, no offset | upper and lower body read equal | second light color; offset; near black or gray [2] | band means |
| Line toward black [4][5] | one light, linear, known noise | lower body = a × upper body, a < 1 | near black all lines meet; fill light shifts the line | band means |
| Line toward the ambient color [10][11] | main light plus fill light | explains a less saturated shaded half | two means cannot fix a free offset | band means |
| HSV shadow test [6] | bounded hue and saturation change | darker, hue close, saturation bounded | dark objects look like shadows [7] | band means |
| Noise-scaled edge classes [3][9] | white or Planckian light, linear | weak side judged in its own noise units | near black: "unknown" | means, spreads |
| Same sign (crosspoint; abstracts only) | a shadow cannot reverse channel order | the "same sign" half | silent on strength | trivial |
| Order-only templates [14][15][16][17] | light keeps the order between regions | "same sign, weaker" | few relations accept much clutter | trivial |

## Notes

**Invariants.** c1 = arctan(R / max(G, B)) and the rest hold "assuming dichromatic reflection and white illumination" [1]. "Normalized color is unstable at low intensity. Hue is unstable at low intensity and saturation. Opponent color is relatively stable at all RGB values" [2].

**What makes a shaded half less saturated.**
- *Fill light of another color: yes.* The two-light line "does not necessarily pass through the zero point of the space, but in fact most often exhibits an offset from the zero point that comprises the color of the ambient illumination multiplied by the object color" [10]. Salvador must assume "the ambient light is proportional to the direct occluded light" to use c1c2c3 [8].
- *Gloss: yes (Inference).* The lower half mirrors the table: the specular ambient term of [11].
- *Bounce from the table: a hue shift toward the table.* The lower edge of Klinker's blue donut turned "more yellowish" [4]. The effect is "significant" unless surfaces "are nearly black" [13].
- *Offsets: yes.* A constant "translates the entire color cluster away from the origin" [4]. Black level 1 to 2 is small; `+8` is not.
- *Gamma: not alone.* It "introduces curvature into the color space"; Klinker linearizes [4]. *JPEG chroma subsampling:* no source found. *Noise:* unreliable ratios, not a fixed shift [2][18].

**The `+8` (Inference, arithmetic).** Orange (R 200, B 60) against blue (60, 150): contrast 1.96 at full light, 1.61 at a quarter, 1.30 at an eighth, 0.95 at a sixteenth; 2.12 throughout with no offset. A lit stripe against a body at an eighth reads 1.60, not 0.52: part of the loss is real. The papers linearize [4], subtract the true black (the ambient constant "may have to be subtracted" [4]) and scale thresholds by propagated noise: at "low intensity, the threshold value is automatically augmented" [3].

**The line test from two band means.** E is the lit mean, I the dim one, each channel divided by its noise: a = (I·E)/(E·E), CD = |I − aE|. "Same surface, darker" is a < 1 and CD small [5]. A dark pixel "will always be misclassified as a shadow", hence a lower bound on a [5]. Klinker's cylinder stops near black, where "all matte clusters merge" [4]. A line toward the ambient color needs Dark/(Bright − Dark) equal for every paint [10]; Inference: a 6 to 13 px stripe cannot supply that.

**Shadow tests.** Shadow if alpha ≤ V_now/V_ref ≤ beta, |S difference| ≤ tau_S, hue difference ≤ tau_H [6]. "Shadows often lower the saturation"; this test scores 54 to 83 % detection and 77 to 90 % discrimination over five sequences; the line test falls to 64 % where objects are dark [7]. Salvador drops pixels under 30 of 255 and still calls trousers "slightly darker than the background" a shadow [8].

**Order only.** "The relative magnitudes of the two brightness values may change, but the sign of the inequality does not" [16]. Sinha counts three outcomes per relation: 10 relations match by chance 1.69 × 10^-5 of the time. Inference: two relations match about one random window in nine.

## Three rules for the stripe test

**A. Strong side, same sign, weak side in noise units.** Accept if the larger contrast meets the full floor, the other has the same sign, and the other is at least k times its own noise (band spreads, pixel counts). Assumes shading never flips the order [16]. Fit: 1.52 and 0.52 pass. Newly accepted: one-sided steps (a blue thing under an orange thing on a gray table, since gray is redder than blue) and jar labels. Cost: band means plus one integral image for spreads (about 1 ms, earlier timing).

**B. Shadow check before trusting the weak side.** For lopsided candidates only. The dim body band must be the lit one, darker: a < 1 with a lower bound and CD small [5], or hue close and saturation not higher [6][7]. Pass: rule A. Fail: the symmetric sandwich. Fit: both body bands are one paint, and the dim one should be the lower (Inference). Fails: a near-black band passes every line test [5]; wood under an orange barrel reads as "shaded body" [8]. Cost: band means.

**C. Fix the channel, keep the symmetric rule.** Average linear R and B per band (gamma undone, black subtracted), take the log of the means with a small offset, and floor each side at the larger of a fixed value and k times its noise [2][3]. Assumes the offset causes most of the lopsidedness. Fails: no help against fill light or gloss; flicker returns if the noise floor is loose. Cost: one lookup table (0.13 ms, earlier timing).

## Two experiments

**1. Where does the lopsidedness come from?** *Measure first*, on boxed train barrels from the warm-lamp sets (Dave's frames stay a test): linear means of the three bands; a and CD of lower against upper body; both contrasts at offsets 8, 2 and 0; the same on empty-frame windows. *Then*, if the gap closes, judge rule C. *Hypothesis*: where the lower band mean is under about 30, half the gap closes when the offset falls from 8 to 2. *Stop if* the gap stays (go to 2) or empty windows gain as much as barrels.

**2. The asymmetric sandwich with a shadow check.** *Measure first*, per stage 11 candidate on warm-lamp train frames, barrel-free frames and the logged traps: both contrasts, their signs, the weak one in noise units, a and CD between body bands. *Then* judge A with B (`tools/judge.py`, `tools/report.py --gate`, six noise seeds). *Hypothesis*: barrels lost to the symmetric floor have the same sign, a weak side above 3 noise units and a darker lower band; clutter that passes A fails B. *Stop if* more empty-frame or trap candidates pass than a number fixed beforehand, or most missed barrels are too dark below for B.

## Not verified

- Rubin and Richards: abstracts only. The forms (X_R − Y_R)(X_B − Y_B) < 0 and (X_R − X_B)(Y_R − Y_B) < 0 are from memory. Inference: under a warm lamp blue paint may read R ≥ B, so use the sign of stripe minus body.
- The CVPR 2008 two-light paper is closed; [10] and [11] stand in.
- No source on JPEG chroma subsampling or tone-curve toes.
- The rule of [3] lost its symbols in extraction.
- No rule was run; costs are estimates from the 2026-12-09 timings.

## References (opened and read)

[1] Gevers, Smeulders, "Color-based object recognition", Pattern Recognition 32(3), 1999. https://staff.fnwi.uva.nl/th.gevers/pub/GeversPR99.pdf
[2] Gevers, Stokman, "Robust histogram construction from color invariants for object recognition", IEEE TPAMI 26(1), 2004 (author copy, headed 2003). https://staff.science.uva.nl/th.gevers/pub/GeversPAMI03.pdf
[3] Gevers, Stokman, "Classifying color edges in video into shadow-geometry, highlight, or material transitions", IEEE Trans. Multimedia 5(2), 2003. https://staff.fnwi.uva.nl/th.gevers/pub/GeversMM03.pdf
[4] Klinker, Shafer, Kanade, "A physical approach to color image understanding", IJCV 4, 7-38, 1990. https://www.ri.cmu.edu/pub_files/1991/1/Color_Image_Paper.pdf
[5] Horprasert, Harwood, Davis, "A statistical approach for real-time robust background subtraction and shadow detection", ICCV Frame-Rate Workshop, 1999. https://vast.uccs.edu/~tboult/frame/Horprasert/index.html
[6] Cucchiara, Grana, Piccardi, Prati, "Detecting moving objects, ghosts and shadows in video streams", IEEE TPAMI 25(10), 2003 (author copy). https://aimagelab-legacy.ing.unimore.it/imagelab/pubblicazioni/pami_sakbot.pdf
[7] Prati, Mikic, Trivedi, Cucchiara, "Detecting moving shadows: algorithms and evaluation", IEEE TPAMI 25(7), 2003. https://aimagelab.ing.unimore.it/imagelab/pubblicazioni/pami_shadows.pdf
[8] Salvador, Cavallaro, Ebrahimi, "Cast shadow segmentation using invariant color features", CVIU 95, 238-259, 2004. https://infoscience.epfl.ch/record/87104/files/Salvador2004_774.pdf
[9] Finlayson, Hordley, Lu, Drew, "On the removal of shadows from images", IEEE TPAMI 28(1), 2006. https://www2.cs.sfu.ca/~mark/ftp/Pami06/pami06.pdf (server down today; read from the copy saved on 2026-12-09)
[10] Maxwell, Friedhoff, "Bi-illuminant dichromatic reflection model for image manipulation", US patent 8,976,173 (Tandent Vision Science). https://patents.google.com/patent/US8976173B2/en
[11] Riess et al., "A common framework for ambient illumination in the dichromatic reflectance model", ICCV Workshops 2009. https://faui1-files.cs.fau.de/public/publications/mmsec/2009-Riess-ACF.pdf
[12] Maxwell, Shafer, "A framework for segmentation using physical models of image formation", CMU-RI-TR-93-29, 1993. https://publications.ri.cmu.edu/storage/publications/pub_files/pub3/maxwell_bruce_a_1993_1/maxwell_bruce_a_1993_1.pdf
[13] Forsyth, Zisserman, "Shape from shading in the light of mutual illumination", Alvey Vision Conference 1989. https://www.bmva-archive.org.uk/bmvc/1989/avc-89-033.pdf
[14] Bhat, Nayar, "Ordinal measures for image correspondence", IEEE TPAMI 20(4), 1998. https://www1.cs.columbia.edu/CAVE/publications/pdfs/Bhat_PAMI98.pdf
[15] Zabih, Woodfill, "Non-parametric local transforms for computing visual correspondence", ECCV 1994. https://www.cs.cornell.edu/~rdz/Papers/ZW-ECCV94.pdf
[16] Sinha, "Qualitative representations for recognition", BMCV 2002, LNCS 2525. https://web.mit.edu/sinhalab/Papers/qualitative_reps.pdf
[17] Lipson, Grimson, Sinha, "Configuration based scene classification and image indexing", CVPR 1997. https://web.mit.edu/sinhalab/Papers/Lipson_etal1997.pdf
[18] Healey, Kondepudy, "Radiometric CCD camera calibration and noise estimation", IEEE TPAMI 16(3), 1994 (read from the copy saved on 2026-12-09; no URL kept).

## Abstract only or not opened: not used as evidence

- Rubin, Richards, "Color vision and image intensities: when are changes material?", Biol. Cybern. 45, 215-226, 1982; MIT AI Memo 631. Record page: https://dspace.mit.edu/handle/1721.1/6355
- Rubin, Richards, "Color vision: representing material categories", MIT AI Memo 764, 1984. Record page: https://dspace.mit.edu/handle/1721.1/5638
- Maxwell, Friedhoff, Smith, "A bi-illuminant dichromatic reflection model for understanding images", CVPR 2008, DOI 10.1109/CVPR.2008.4587491 (closed).
- Funt, Drew, "Color space analysis of mutual illumination", IEEE TPAMI 15(12), 1993 (server refused the connection).
- Nayar, Ikeuchi, Kanade, "Shape from interreflections", IJCV 1991 (a scan with no text layer; not read).
- Forsyth, Zisserman, "Reflections on shading", IEEE TPAMI 13(7), 1991 (the 1989 paper [13] was read in its place).
- Bajcsy, Lee, Leonardis, IJCV 17(3), 1996; Barnard, Finlayson, "Shadow identification using colour ratios", CIC 2000 (both refused access).
- Healey 1989 (JOSA A 6(6)); Gershon, Jepson, Tsotsos 1986 (JOSA A 3(10)); Shafer 1985; Maxwell and Shafer 1997 and 2000 (not reached; [4] and [12] stand in).
- Sadr, Mukherjee, Thoresz, Sinha, "The fidelity of local ordinal encoding", NIPS 2001 (abstract only).
