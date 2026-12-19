# Chapter 23 - Stage V-A review (reviewer A)

Date: 2026-12-19. Scope: `ch23/chapter23.md` (941 lines, about 47,000 words, sections 23.1 to 23.8, 63 notes, 22 figure blocks, end matter N1 to N6, "Not found", Problems 23.1 to 23.8 with Solutions), `code/ch23/`, `ch23/img/`. Axis: P (proofs) and the numbers.
Rule: review only. I did not edit `chapter23.md`. I wrote this file only.
Commit: `git log --oneline -1` gives **9caac65** "ch23 W4: 22 figures (25 images), links, layout, chapter23.html (render_check PASS)". Line numbers below are those of `ch23/chapter23.md` at that commit.

**Verdict: PASS after 6 blocking fixes (B1 to B6).** All fixes are text edits. The main results stand: the mean relative speed 4/3 v and sqrt 2 c, the relation s = 8 eps l and s = 6 sqrt 2 eps l, eps_air = 1/1155, the series and the working formula (23.185), the four bounds of Thomson (N not above 5.97e21 per cm3, s not below l/5000), the mean paths 965.7, 560.3, 482.2 and 379.2 tenth-metres from eq. (7) of Maxwell, the factors 2.74 and 2.76, the ratios 1155, 21.9, 52.6, 316 and 6928, and all day counts and weekdays.

Counts: blocking 6; non-blocking 11; page images compared 12.

## 0. Method

1. I read all 941 lines. For each numbered result I rebuilt the derivation by hand and marked the steps that the chapter asserts.
2. I recomputed the numbers in my own scripts (outside the repo): dates and day counts, (23.3) to (23.24), Stoney, Thomson, the series, Maxwell Tables I to IV, Bradford, Boltzmann, all 8 Solutions.
3. I ran the check scripts of the chapter, read-only, with `python -X utf8 -I`, one at a time, from the project root. I did not run `assemble.py`, `add_links.py`, `w4_figures.py`, `break_wide.py`, `build_html.py` or `render_check.py`.
4. I compared 12 page images with the quoted text and numbers (section 5).
5. I checked the book rules: derivation steps, evidence labels (D, R, H, SEC, IMG, OCR, REC, NO), one source and a short quote per tie, translations of non-English quotes, upright Euler e, working words.

Known and accepted, not listed as defects: the "numbers out of order" note for 23.246, 23.303, 23.304; the two numbers of Maxwell's 1873 page (19e18 in the text, 6.9e18 from the table) stated and not corrected; the gaps in "Not found".

Why the scripts did not catch B1 to B4: `ep231_vienna.py` and `units.py` assert 9.696e-7 with a tolerance of 1e-3; `ep232_stoney.py` asserts 0.0613 with tolerance 5e-3 (line 48), 1/eps = 7650 with 1 per cent (line 52) and 0.325 with a comment that says 0.31 (line 71). Each tolerance is wider than the error.

## 1. Results and proofs

| Check | Result |
|---|---|
| (23.3) mean relative speed 4/3 v for one speed (antiderivative step) | correct |
| (23.4) to (23.6): l = 3/(4 pi N s^2) against 1/(sqrt 2 pi N s^2); ratio 3 sqrt 2/4 = 1.0607; c bar = sqrt(8/pi) sigma; g bar = sqrt 2 c bar | correct |
| (23.9), (23.10): s = 8 eps l and s = 6 sqrt 2 eps l; (23.11) factor 16/3 | correct |
| Packings 6/pi = 1.9099 and sqrt 18/pi = 1.3505 | correct |
| (23.13) 22222, 34.2, 31.8, 22.7; (23.14) 1.2167, 1.432, 1/1155 = 0.000866 | correct |
| (23.15) 2.46 and 56.8; (23.18) 700; (23.19) 314.98, 31.25e6, 4.096e18 per mm3 | correct |
| (23.16) product 8 x 0.000866 x 0.000140 | **wrong digit, B1** |
| (23.22) 8.658e14; (23.23) 1.026e15, 1.816e15; (23.24) 0.032, 0.068, 2.11, 2.66 | correct |
| Stoney (23.65) to (23.69): 7.3 mean (7.325), d = 1.2167e-9 m, 5.55e17, 6.3e17, 1.80, 498.2 m/s | correct |
| (23.70) s/d, 1/eps | **wrong in the third and fourth digit, B3** |
| (23.71) 0.1183, d/l = 0.0586 = 1/17.1, 3.5, 2.547e25, 3.40e-9, 0.0513 = 1/19.5, 2.79, 21.7 | correct, except "0.31", **B4** |
| Thomson (23.126) to (23.130): 5.97e21, 62.03, 992.5, 99.25, 558, 16120, 24, 0.566, 1132, 2.98e24, 9.55e25, sides 6.95e-9 and 2.19e-9 cm, 316, 223, 0.055, 0.027, 4.98e18 | correct (the two ratios of (23.129) are 0.972 and 1.006, N3) |
| Series (23.184), Parseval step for the sum of 1/n^2 over odd n: pi^2/8 | asserted, N6 |
| (23.185) c1 = 0.221781, c2 = -0.0202286, c3 = 0.057431 | correct; the value of L^2/pi^2 is wrong, **B2** |
| (23.186) k rows 0.059504, 0.059509, 0.059433; x = 0.6178; 1.62 h | correct; the sum 0.4374 is 0.4373, N1 |
| Maxwell Table I, least-squares delta 1.7394, 2.2832, 2.4607, 2.7753 | correct (other fits 1.736, 2.250, 2.494, 2.784 confirmed) |
| Maxwell Tables III and IV: 965.7, 560.3, 482.2, 379.2; 4861/482 = 10.09; N rows 6.93, 7.79, 6.78, 6.05e18; 2.74; 3.5; 1.66 | correct |
| (23.243c) reduced mass, momentum 1.2990, 0.1884, 0.1734, 0.1088; (23.251) eq. (6) factors 1.050, 1.041 and 1.263 | correct; 1.263 is 1.262, N2 |
| (23.248) 8.74e-5, 2.4 per cent, 1.95e19, 37.48; (23.254) 0.707, 1.37 | correct |
| Bradford (23.30x): 1842.5, 1.009, 17.3 miles, 637.6, 1.72e6 (14 per cent below 2e6), 4.6 g | correct |
| (23.307) velocities 464.75, 496.8, 396.3; paths; s/delta 3.335, 3.329, 3.373, 3.351; a = 5.58e-8 cm; N = 6.87e18; 2.76; 1.30e-23 | correct |
| Boltzmann (23.42x): 115.5, 1/10, 1/60, 5.26, 14.5, 3.72, 97, 55, 3.34e19, 24.2, 1.10, 0.78, k' ratio 1.37 | correct |
| Concluding comparison of sizes (Consequence of 23.8) | **mixes a spacing with diameters, B5** |
| (23.301) the quotation "standing here since Friday" | **no page, label or note, B6** |
| Dates: 12 weekdays and 24 day counts, ages 44 y 211 d and 74 y 115 d | all correct |
| Problems 23.1 to 23.8, all 8 Solutions (231, 431, 1.0607, 0.9697; 1006, 5.55, 1.80, 1155; 625, 0.9950, 21, 6928; 63, 0.221781, 0.6177, 1.62; 299, 37.48, 2.74, 0.9761; 39, 1842.5, 1.009, 637.6; 1155, 21.9, 52.6, 316; 12442, 115.5, 3.72, 113) | correct |

## 2. Blocking defects

### B1. Line 162, result (23.16): the product is 9.699, not 9.696

Wrong text: `The product is $9.696 \times 10^{-7}$ mm: the print cuts the last digit instead of rounding it.`
Computation: 8 x 0.000866 x 0.000140 = 9.6992e-7 mm. The print has 0.000000969, which is this number cut after the third digit.
Replacement: `The product is $9.699 \times 10^{-7}$ mm: the print cuts the last digit instead of rounding it (rounded to three digits, 0.000000970).`
The next sentence (8 x 140/1155 = 0.9697 millionths) is correct and stays. The same wrong digit sits in the assertion of `ep231_vienna.py` and `units.py` (`near(s_paper, 9.696e-7, 1e-3)`); the value 9.699e-7 passes the same tolerance, so the scripts need no change to stay PASS.

### B2. Line 378, result (23.185): L^2/pi^2 is 0.096318

Wrong text: `$L_t^2/\pi^2 = 0.096323$ m$^2$`
Computation: 0.975^2 = 0.950625; 0.950625/9.8696044 = 0.0963185.
Replacement: `$L_t^2/\pi^2 = 0.096318$ m$^2$`
The constants c1 = 0.221781, c2 = -0.0202286 and c3 = 0.057431 are correct and stay.

### B3. Lines 249 and 263, result (23.70): s/d is 0.0612 and 1/eps is 1/7610

Computation: s/d = (60 sqrt 2 pi)^(-1/2) = 0.061248; eps = (pi/6)(0.061248)^3 = 1.3141e-4; 1/eps = 7609.6; 7610/1155 = 6.59 (the "6.6 times" stays); s = 0.061248 x 1.2167e-9 m = 7.452e-11 m (the "0.745 tenth-metres" stays).
Line 249, wrong text: `$s/d = (60\sqrt2\,\pi)^{-1/2} = 0.0613$`; replacement: `$s/d = (60\sqrt2\,\pi)^{-1/2} = 0.0612$`.
Line 249, wrong text: `which is 1/7650.`; replacement: `which is 1/7610.`
Line 263, wrong text: `an $\varepsilon$ of 1/7650;`; replacement: `an $\varepsilon$ of 1/7610;`

### B4. Line 251, result (23.71): 0.33, not 0.31

Computation: (1/60)/0.05125 = 0.01667/0.05125 = 0.325. The chapter's own ratio 3.5 (0.0586 against 1/60) is the other way round and is correct.
Wrong text: `The ratio 1/60 of the letter is 0.31 of the modern ratio,`
Replacement: `The ratio 1/60 of the letter is 0.33 of the modern ratio (0.325),`
(The modern spacing 2.79 times that of (23.65) and its cube 21.7 are correct and stay.) The comment in `ep232_stoney.py` line 71 ("1/60 is 0.31 of 1/19.5") needs the same correction; the assertion of 0.325 there is right.

### B5. Line 664, Consequence of 23.8: the "agreement on the size" compares a spacing with diameters

Problem: the sentence puts "a spacing 'of the same order as a ninth-metre' (10 tenth-metres) in the letter of Stoney" in one list with the diameters of Loschmidt (9.69) and of the Maxwell table (5.8 to 9.3). Result (23.70) of this chapter shows that the inputs of Stoney imply a diameter of 0.77 tenth-metres, 12 to 13 times smaller than 10. So the letter and the others do not agree on a size. The claim "The prints do agree on the size" is not supported for Stoney. The factor 1.7 also needs its two ends named: 9.3/5.8 = 1.60 within the table of Maxwell, 9.69/5.8 = 1.67 between Loschmidt and the smallest of Maxwell.
Wrong text (whole sentence): `The prints do agree on the size: 9.69 tenth-metres for the diameter of an air molecule in the paper of Loschmidt, a spacing "of the same order as a ninth-metre" (10 tenth-metres) in the letter of Stoney, and 5.8 to 9.3 tenth-metres for four gases in the table of Maxwell, a factor 1.7 between the largest and the smallest of the three.`
Replacement: `The two prints that give a diameter agree on its order: 9.69 tenth-metres for an air molecule in the paper of Loschmidt, and 5.8 to 9.3 tenth-metres for four gases in the table of Maxwell, a factor 1.6 between the largest and the smallest value of Maxwell and 1.7 between the 9.69 of Loschmidt and the 5.8 of Maxwell. The letter of Stoney prints no diameter. Its "ninth-metre" (10 tenth-metres) is a spacing, and (23.70) shows that its inputs imply a diameter of 0.77 tenth-metres. The lower bound of Thomson for the diameter is 0.2 tenth-metres.`
Check of the last number: l/5000 = 10^-5 cm/5000 = 2 x 10^-9 cm = 2 x 10^-11 m = 0.2 tenth-metres.

### B6. Line 527, result (23.301): a quotation with no source

Problem: `"standing here since Friday" (23.301)` quotes Maxwell, but (23.301) is the number of the same result, so the citation points to itself. The result gives no page, no evidence label for the quotation and no note. The phrase occurs nowhere else in the chapter. It is not on pp. 437 and 441 of Nature 8, the two pages of the discourse among the images, and I found no image of the page that has it, so I could not verify it. The rule is: no quotation without a source and a page.
Wrong text: `The jar of copper sulphate that Maxwell shows in the hall, "standing here since Friday" (23.301), was set up on Friday 19 September, 3 days before the discourse.`
Replacement (if the page is found, add it and the label IMG after the quotation; if not, use this text): `The Friday before the discourse is 19 September 1873, 3 days before Monday 22 September.`
Then remove the comment on line 12 of `ep236_bradford.py` ("the jar 'standing here since Friday'"); the date assertion on that line stays.

## 3. Non-blocking findings

N1. Line 380 (23.186): `= 0.4374$, the same as the measured 0.43736` - the sum is 0.437328. Write `= 0.4373$`.

N2. Line 482 (23.251) and line 711 (note N3): the factor for H and CO2 is 1.26246. Write `1.262` in both places (`1.263 times for H and CO$_2$` and `**1.263**`).

N3. Line 324 (23.129): `the recomputed numbers are 0.973 and 1.007 of them` - exact values 0.9724 and 1.0064. Write `0.972 and 1.006`.

N4. Line 233 (23.66): `computes the number this way.. <!--` has a double period. Write `this way.`

N5. Working words in the body and one image text. Line 608: `The decision not to print it is the book's and may be reversed.` - delete the sentence. Line 831 (end of note 231-4): `Decision: the chapter does not state the chair as a fact.` - write `The chapter does not state the chair as a fact.` (note 230-2 already says this in clean form). Line 320: alt text `the initials of the writer` - write `the initials W. T.` The 70 HTML comments `<!-- ledger: ... -->` and the 71 `<!-- code: ... -->` comments are in the source only; `xref_check.py` reports 0 working words in text and notes, and ch22 has the same convention.

N6. Steps asserted, not proved, in the chapter: (a) the sum of 1/n^2 over odd n equals pi^2/8, used at (23.184) (line 369) - write "Euler, cited" or derive it from the sum pi^2/6 by taking the even terms out (sum over even n = (1/4) pi^2/6, so the odd sum is (3/4)(pi^2/6) = pi^2/8); (b) the completeness of the cosine series in (23.184); (c) the cross terms of the random walk in (23.243c) vanish on average; (d) the one-dimensional model of the tube ignores the circular slide opening and the volume ratio 1 : 0.9939 (named only in (23.189)). None changes a number.

N7. Symbol clash: line 470 (23.243c) uses mu for the reduced mass; (23.251) uses mu for the viscosity. N2 and N6 of the end matter list no second meaning for section 23.5. Also `kT` with k, while N2 gives k_B and the book uses k for the diffusion constant. Add one line to N6: "mu: reduced mass in (23.243c), viscosity elsewhere".

N8. Lines 628 and 819 (23.421, note 230-2): "im 74. Lebensjahre" strictly means age 73, but he died at 74 y 115 d, which is the 75th year. The chapter writes "both fit the year 1821" and translates "in his 74th year". Add: "(Boltzmann counts the age in completed years plus one in this phrase; the computed age is 74 years and 115 days)" or delete the claim of agreement. Line 628 also says Hann p. 258 gives "the same day" in machine text only; write "the same birth day".

N9. Thomson p. 552 (the counts 990 and 1,130 of (23.12x)) carries the label IMG, but `ch23/img/` has pp. 551 and 553 only. I could not check p. 552 on an image. Change the label to OCR/SEC or add the image. The numbers themselves recompute (992.5, 1132).

N10. Line 320 and the figure of p. 553: the print of the fractions "1/140,000,000 to 1/460,000,000" is at the limit of legibility on the scan; the leading digits 14 and 46 are readable and agree with 6.95e-9 and 2.19e-9 cm, so the quotation stands.

N11. Not a defect of the chapter but a fact of the image: `theory-of-heat-1872-p294-never-measured.jpg` prints 378816 and then v = 6097 feet per second, while the square root of the printed 36593916 is 6049.3 (2116.4/0.005592 is 378469). The chapter quotes only the sentence "never been directly measured" and uses none of these numbers. Nothing to change.

## 4. Scripts

| Script | Result |
|---|---|
| `code/ch23/xref_check.py` | PASS: 25 figures placed of 25 in `ch23/img`; 126 numbers anchored; 210 citations of numbers (125 distinct); 63 notes defined and 63 used; 61 citations of (23.1) to (23.60) anchored; 63 non-English quotations with translation; 942 lines checked for working phrases; "ledger ids and working-file wording in the text and notes: 0"; numbers out of order (3): 23.246, 23.303, 23.304 (accepted) |
| `code/ch23/symbol_scan.py` | PASS, 0 undeclared uses |
| `code/ch23/problems.py` | PASS, 52 checks |
| `code/ch23/units.py` | PASS; n0 = 2.686780e+25 per m3 = 2.68678e+19 per cm3; s_modern(air, 15 C) = 3.650e-10 m; ratios 1155, 21.9, 52.6, 316, 115.5, 3.72, 31.0, 1.41, 37.22 |
| `ep231_vienna.py` | PASS; "N per mm3: cube cell 8.658e+14, abstract inputs 1.026e+15, paper inputs 1.816e+15; ratio 2.10" |
| `ep232_stoney.py`, `ep233_thomson.py`, `ep234_tube.py`, `ep235_maxwell.py`, `ep236_bradford.py`, `ep237_five.py`, `ep238_boltzmann.py` | each PASS (they print PASS only, no check counts) |

The scripts pass with the defects B1 to B4 in the text; see section 0.

## 5. Page images compared

| No | Page | Used in | Result |
|---|---|---|---|
| 1 | Sitzungsber. 52 (1865) p. 404 | (23.15) to (23.18) | match: "s = 8 x 0.000866 x 0.000140 = 0.000000969 mm", "1 Millionstel des Millimeters", "siebenhundertste Theil der Wellenlänge des rothen Lichts" |
| 2 | Sitzungsber. 52 p. 405 | (23.19), (23.20) | match: Nobert 4000 lines per millimetre, "250mal grösser", 64 to 100 million, 2 million organic molecules |
| 3 | Sitzungsber. 52 p. 408 (table, turned) | note 231-12 | match: water 18, 18.8 (Kopp), 18 and 18.6 (Loschmidt) |
| 4 | Anzeiger 1865 p. 163 | (23.21) | match: condensation coefficient 1/1155, 170 millionths, l = 1.17 millionths, "866 Billionen Molecüle" per mm3, "Trillion" when condensed |
| 5 | Nature 1 (1870) p. 553 | (23.126) to (23.130) | match: 6 x 10^21, "five hundred to sixteen thousand times", 3 x 10^24 to 10^26, 50,000 cm/s, 1/100000 cm, not above 5000 diameters, 25,000,000, "hundred-millionth ... two thousand-millionth", the signature W. T. |
| 6 | Nature 8 (1873) p. 300 | (23.25x), Tables II to IV | match: Table II viscosities; Table III 965, 500, 482, 430; Table IV 5.8, 7.6, 8.3, 9.3; mass 4.6 x 10^-24 g; N = 19 x 10^18; N^-1/3 = 37 tenth-metres; footnote on the law of errors; eq. (7) to (10) |
| 7 | Nature 8 p. 441 | (23.307) | match: table of molecular data (velocities 1859, 465, 497, 396; paths 965, 560, 482, 379; collisions 17750, 7646, 9483, 9720; diameters 5.8, 7.6, 8.3, 9.3) and table of diffusion (calculated 0.7086, 0.6519, 0.5575, 0.1807, 0.1427, 0.1386; the calculated column agrees with my recomputation to 0.1 per cent) |
| 8 | Nature 8 p. 437 | (23.30x) | match for the head "MOLECULES*" and the footnote "Lecture delivered before the British Association at Bradford"; the phrase of B6 is not on this page |
| 9 | Sitzungsber. 61 (1870) p. 374 | (23.186) | match: Table I "Kohlensäure - Luft", 1. Versuch T = 17.8 C, b = 759.28; q 0.28099 and 0.71783, sum 0.99882, k 0.059510; 0.28196 and 0.72027, 1.00223, 0.059514; 2. Versuch 0.28298 and 0.72350, 1.00648, 0.059433 |
| 10 | Boltzmann 1905 p. 243 | (23.42x) | match: "zehntausendsten Teil eines Millimeters", "5000 Millionen Zusammenstöße", "welche wir die Loschmidtsche Zahl nennen wollen", "rund gleich 100 Trillionen" |
| 11 | Boltzmann 1905 p. 100 | (23.42x) | match: the letter of Maxwell in translation; the page says the letter is addressed to Loschmidt and that the praise refers mainly to Stefan |
| 12 | Life of Maxwell (1882) p. 384 | ties | match: "the theory of gases is being experimented on by Profs. Loschmidt and Stefan of Vienna", conductivity "within 2 per cent", diffusion "in erglänzender übereinstimmung" |

Also read: Theory of Heat (1872) p. 294 (see N11). Images not compared: `sitzungsber-52-1865-p395-head`, `sitzungsber-61-1870-p367-head`, `hann-1896-p261-career`, `life-1882-p383`, `nature-1-1870-p551-head`, `nature-8-1873-p298-head`. No p. 552 image exists (N9).

## 6. Numbers recomputed and found correct

All numbers of the table in section 1 marked "correct", and in addition: the weekdays of 12 Oct 1865 (Thu), 3 Nov 1865 (Fri), 31 May 1866 (Thu), 17 Dec 1866 (Mon), 14 Jul 1868 (Tue), 10 Mar 1870 (Thu), 31 Mar 1870 (Thu), 12 May 1870 (Thu), 21 Jul 1870 (Thu), 19 Oct 1872 (Sat), 14 Aug 1873 (Thu), 21 Aug 1873 (Thu), 17 Sep 1873 (Wed), 19 Sep 1873 (Fri), 22 Sep 1873 (Mon), 25 Sep 1873 (Thu), 8 Jul 1895 (Mon), 29 Oct 1895 (Tue), 8 Dec 1895 (Sun), 22 Sep 1899 (Fri), 5 Nov 1899 (Sun), 15 Mar 1821 (Thu), 10 Nov 1866 (Sat), 5 Nov 1879 (Wed); the day counts 431, 231, 22, 1006, 604, 625, 1610, 21, 42, 70, 2863, 1232, 299, 7, 34, 5, 3, 42, 2902, 39, 113, 40, 44, 1428, 12442, 9537, 1581; the modern 3/(8 sqrt(6 pi)) = 0.0864 = 3/4 of 0.1152 in (23.243c); the Table II "calculated" diffusion values; Britannica 5e-24 g, 1.087, 1.79e19; 3.34e19 (33.4 Trillions) against 2.1e19 of the Handbuch.

Rules: evidence labels are present on all bold numbered results; every non-English quotation has a translation by this book (63); Euler's e is `\mathrm{e}` (italic e only for the constant of Loschmidt, listed in N6); each tie states one source and a short quotation and says that a citation is not a tie (6 sentences); I found no invented source, page, value or licence other than B6, which I could not verify; the gaps are named in "Not found".

## 7. What I did not do

- I did not edit `chapter23.md` or any other file but this one.
- I did not run the build scripts listed in section 0.
- I did not compare the six images named in section 5 as "not compared", and I did not recompute the second part of the tables of Loschmidt (p. 374 and after), which the chapter also says it did not recompute.
- I did not check the licences of the images against their sources.
- I did not verify B6 against the Nature page that holds the phrase, because that page is not among the images.
