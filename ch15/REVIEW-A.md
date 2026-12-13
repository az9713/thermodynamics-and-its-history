# Chapter 15, Stage V reviewer V-A: axis P (proof completeness) and the numbers

Reviewer: V-A. File reviewed: `ch15/chapter15.md` (all sections 15.1 to 15.8, the notation blocks, Not found, Problems 15.1 to 15.8, Solutions, and notes 151-1 to 158-9). Date of review: 2026-12-13.

**Score on axis P: 4. Verdict: PASS. Blocking defects: 0. Non-blocking items: 10 (N1 to N10).**

The score rests on the sample in section 8: r = 10/10 = 1.0 and g = 0 unnamed gaps per derived result. One doubt on the score is in section 8. It does not change the verdict.

## 0. Method

1. I read the whole chapter in slices of at most 300 lines, from line 1 to the last note (line 1409).
2. I recomputed the numbers with my own scripts, written from the printed text and not from the chapter code. The scripts are `rA1.py`, `rA2.py` and `rA3.py` in `~/AppData/Local/Temp/claude/s/ch15/`. `rA1.py` checks 75 weekdays and more than 100 day counts. `rA2.py` and `rA3.py` check the numbers of sections 15.1 to 15.8 (Mayer, Holtzmann, Joule 1843 to 1878, Helmholtz, the weights, the unit factor) and the symbolic steps of the proofs (SymPy: the pair term, r dr/dt, the lambda ratio, the divergence, U = aT - b/V, the weights identity and the Lagrange weights).
3. I reran the chapter scripts that write nothing (section 4).
4. I did not view page images in this review. The page readings that the chapter reports (IMG) are not re-checked here (see "What I did not do").
5. I did not edit the chapter. I did not commit.

## 1. Results and proofs: verdicts

| Item | Where | My check | Verdict |
|---|---|---|---|
| Mayer 1842, "365 m" with no calculation | 15.1, (15.11) to (15.15) | the book says the number has no printed derivation; E = 1/J gives 365 m only with J = 365 m per kcal; nothing is asserted that the page does not give | agrees |
| Mayer 1845, 367 m from printed inputs, (15.15) | 15.1, 15.3 | E = P alpha / (rho c_p (1 - 1/k)) = 1033 / 274 / (0.0013 x 0.267 x 0.29627) = 366.612 m; with the rounded y = 0.000103 it gives 366.027 m | agrees |
| Sensitivity of E to k, to c_p, (15.16), (15.17), (15.131) | 15.3 | d ln E / d ln k = -1/(k - 1) = -2.375 (symbolic); k = 1.415 gives 370.34 m (+1.02 per cent); the c_p that gives 365 is 0.26818 (+0.44 per cent); the k that gives 365 is 1.42365 (+0.19 per cent) | agrees |
| Pressure of the atmosphere, fall of a body, (15.12) | 15.1 | W = G M m d / (R (R + d)) = m g d R / (R + d), limit ratio to m g d is 1 (symbolic) | agrees |
| Holtzmann 374.09 and its limits, (15.125), (15.135) | 15.3 | 7955 x 0.003668 / 0.078 = 374.09; with c1 exact the limits are 343.07 and 430.47; with c1 rounded to 3 decimals, 343.28 and 429.10 (chapter: 343.1 and 430.5; 343.3 and 429.1) | agrees |
| Four-factor split of the 2.04 per cent (Holtzmann against Mayer), (15.136) | 15.3 | factors 1.010174, 1.005032, 1.001113, 1.003936; product 1.020388; shares 50.2, 24.9, 5.5, 19.5 per cent of the log | agrees |
| Delaroche and Berard mean 0.2669, span 12.6 per cent | 15.3 | (0.2498 + 0.2813 + 0.2697) / 3 = 0.26693; 0.2813 / 0.2498 - 1 = 12.61 per cent | agrees |
| Joule 1843, 838 = 10890 / 13, (15.62) to (15.64) | 15.2 | sum of the 13 weighted values 10890; 837.69; the weights 1, 5 and 2 are this book's reading and the chapter says so; range 587 to 1040 (453, 54 per cent of 838); unweighted mean of the 8 rows 882.75 | agrees |
| Joule 1843, reductions of rows 896, 910, 1026, 742, 860, (15.75) to (15.79), (15.66) | 15.2 | 896.26; 910.24; 1026.12; 742.1 (as printed 742); 860 needs a fall of 565 ft (9.3 per cent above 517), result 786.6 with 517 ft (8.5 per cent below 860) | agrees |
| Currents, tangents, squares (the heat per Q2) | 15.2 | tan(55 deg) / tan(33.5 deg) = 2.158 against the printed 2.35 (+8.9 per cent); 57 deg 40' 2.387 against 2.61; 58 deg 30' 2.465 against 2.73; the first two rows agree within 0.7 per cent | agrees |
| Unit factor 0.3048 x 1.8 = 0.54864 and the table of conversions | 15.2, 15.8 | 587 -> 322.05; 742 -> 407.09; 772.55 -> 423.85 (-0.72 per cent); 838 -> 459.76 (+7.69 per cent); 1040 -> 570.59 | agrees |
| Joule 1845, 11220 = 3648.7 ln 21.654 and 823 | 15.4 | 11220.45; 11220.2 / 13.628 = 823.3 | agrees |
| Joule 1845, Table IV 820.6, capacity 23.50 pounds, 2.33 pounds | 15.4 | 3352 / 4.085 = 820.56; 4.085 / 0.1738 = 23.504; minus 21.17 = 2.334 | agrees (N9) |
| Joule 1845, Experiments V and VI, loss factors | 15.4 | 1541.58 / (814 x 0.081) = 23.38; 1528.22 / (760 x 0.0855) = 23.52 | agrees |
| Joule 1845, the means 798, 817, 890 and the 1847 values 781.5, 782.1, 781.8 | 15.4, 15.6 | (820 + 814 + 760) / 3 = 798.0; (823 + 795 + 832) / 3 = 816.7; 402850 x 1265.13 / (7000 x 12) / (0.668 x 81355 / 7000) = 781.51; oil 782.08; 775.40 recomputed for Oxford | agrees |
| Helmholtz theorem of p. 17, (15.242) to (15.250), Layer 2, 6 steps | 15.5 | re-derived by hand; the pair term cancels because phi_ab = phi_ba (symbolic, result 0); r dr/dt = (y - x).(dy - dx) (symbolic, 0) | agrees (N2) |
| Counter-example with lambda not 1, (15.243), (15.244) | 15.5 | ratio of kinetic energies = ((lambda - 1)^2 + 4) / (lambda + 1)^2; equal to 1 only for lambda = 1; lambda = 2 gives 5/9; lambda = 1/2 gives 17/9 | agrees |
| Divergence of the integral of k / r^2 to 0, (15.245) | 15.5 | limit is infinity (symbolic) | agrees |
| Helmholtz table of p. 37, (15.247) | 15.5 | 1.544 / (1 + t / 273) = 1.3663, 1.1982, 1.1301, 0.9807 against the print 1.366, 1.198, 1.129, 0.904; last row 0.0767 lower, 7.82 per cent below (8.48 per cent if the base is the print) | agrees (N6) |
| Ratio 0.584 against 0.54864, (15.248), (15.257) | 15.5 | five ratios 452/774, 521/890, 481/823, 464/795, 479/820 give 0.5836 to 0.5854; factor 0.58460; 0.5846 / 0.54864 - 1 = 6.5 per cent; with 0.58460, the five results are 452.5, 520.3, 481.1, 464.8, 479.4 | agrees (N7) |
| Gay-Lussac, (15.369), steps 1 to 8 | 15.7 | mixed derivatives equal (symbolic); c_p - c_v = nR follows from (dU/dV)_T = 0 and pV = nRT; -1/(k - 1) check | agrees (N3) |
| Counter-model U = aT - b/V, (15.370) | 15.7 | d c_v / dV = 0, (dU/dV)_T = b / V^2 (symbolic); Q_out - W_on = b (1/V2 - 1/V1) | agrees (N3) |
| Joule 1850: chain 773.6397 x 0.998775 = 772.692 | 15.6 | 773.640 x 0.998775 = 772.6923; the reduction to vacuum is 0.9477 | agrees |
| Joule 1850, Section "the correction for the air", (15.309) | 15.6 | 0.04654 x (0.32295 - 0.305075) = 0.000832; 0.57525 - 0.012975 + 0.000832 = 0.563107; 0.002184 x 0.04654 = 0.000102; 0.563209 | agrees (N8) |
| Joule 1850, capacity and force, Table IX, (15.310), (15.311), (15.301) | 15.6 | 25541 x 0.09515 = 2430.2; 93229.7 + 2430.2 + 1810.3 = 97470.2; 0.563209 x 97470.2 / 7000 = 7.8423; 6067.114 / 7.842299 = 773.64 | agrees |
| Joule 1850 against 1878: 772.692 against 772.55 | 15.6, 15.8 | -0.018 per cent; difference 0.142 | agrees |
| Joule 1878, weighted mean 773.467 and the misprint 733.136, (15.424), (15.425) | 15.8 | weights n s^2: 9188.0, 504.8, 12097.6; (773.136 x 9188 + 766.97 x 504.76 + 773.99 x 12097.7) / 21790.3 = 773.4673; with 733.136 instead of 773.136 the mean is 756.60 | agrees |
| Joule 1878 chain: 773.467 - 0.098 + 0.123 = 773.492; x 0.998775 = 772.544; ledger 772.55, (15.426) | 15.8 | 772.5445; 772.55 / 773.492 = 0.998782 | agrees |
| Weights theorem (Cauchy-Schwarz, Lagrange), (15.435), (15.436) | 15.8 | the identity (w1^2 v1 + w2^2 v2)(1/v1 + 1/v2) - (w1 + w2)^2 = (w1 sqrt(v1/v2) - w2 sqrt(v2/v1))^2 holds (symbolic, 0); the 3-term Lagrange weights are (1/v_i) / sum(1/v) (symbolic, 0) | agrees |
| Modern value J_NIST = 4186.8 / 9.80665 = 426.935 | 15.1, 15.2, 15.8 | 426.9348; 365 m is -14.51 per cent; 425 is -0.45 per cent; 436.08 is +2.14 per cent | agrees |
| Weekdays and day counts of the whole chapter | all | 75 weekdays and more than 100 counts recomputed (13 332; 13 022; 23 126; 25 859; 26 671; 2 722; 264; 69; 1 879; and the others) | agree (N4, N5) |
| Problems 15.1 to 15.8 and Solutions | end matter | each solution recomputed (for example 8.5 per cent, 0.827, 474.67 and 0.788, 1 879 days) | agrees |

## 2. The known items

1. The chapter says that Mayer's 365 m of 1842 has no printed calculation. I confirm the logic from the chapter's account of the page: no input of that number is printed in 1842, so only the inversion (15.17) is possible. I count it as handled, not as a gap.
2. The chapter says that Helmholtz's last table row, 0.904, does not agree with the formula that fits the first rows (0.9807), and it does not decide which part is at fault (lines 624 and 630). I recomputed 0.9807 and the difference 0.0767, and I confirm that three of the four other rows agree within 0.0011. I count it as handled.
3. The chapter says that the weights 1, 5 and 2 of Joule's 838 are this book's reading, and that the plain mean of the eight values is 882.75 (line 327). I confirm 10890 / 13 = 837.69 and 882.75. I count it as handled.

## 3. Measured findings: what is missing in each

These named absences are in the chapter. I did not find an absence that the chapter hides.

- Joule 1843, Table I and series 2 and 16 are not reduced (note 152-5). I recomputed the four reductions that the chapter makes and the 860 row as far as the print allows.
- Joule 1845, the 890 has no data (line 482, (15.193)). The chapter says so and sets it apart from the other numbers (15.183).
- Helmholtz 1847, p. 71 is not on the scan (note 155-1), and the day of Thomson's reading is not decided (note 155-4).
- Joule 1850, the 40 rows of Table I were typed from the images. I did not retype them. I checked the means and the chain as printed (sections 1 and 4).
- Mayer 1845 and Joule 1878: the chapter names the pages that it read on images and the pages read only as OCR (notes 151-7, 158-6). I did not read either.

## 4. Scripts

All run with `python -X utf8 -I`, from ROOT.

| Script | Result |
|---|---|
| `code/ch15/xref_check.py` | PASS (26 numbers out of order, listed by the script; no failure) |
| `code/ch15/symbol_scan.py` | PASS (0 undeclared uses) |
| `code/ch15/problems.py` | PASS (53 checks) |
| `code/ch15/units.py` | PASS (190 checks) |
| `code/ch15/ep151_numbers.py` | PASS (65 checks) |
| `code/ch15/ep152_numbers.py` | PASS (116 checks) |
| `code/ch15/ep153_numbers.py` | PASS (80 checks) |
| `code/ch15/ep154_numbers.py` | PASS (98 checks) |
| `code/ch15/ep155_numbers.py` | PASS (78 checks) |
| `code/ch15/ep156_numbers.py` | PASS (112 checks) |
| `code/ch15/ep157_numbers.py` | PASS (80 checks) |
| `code/ch15/ep158_numbers.py` | PASS (127 checks) |
| `code/ch15/ch15_modern_values.py` | PASS (436.08 against 426.935: +2.14 per cent) |
| My `rA1.py` to `rA3.py` | 0 differences in weekdays and day counts; 0 differences in the numbers of section 1, except N1, N4, N5, N6, N7 and N9 below |

I did not run `add_figures.py`, `add_links.py`, `assemble.py`, `build_html.py`, `break_wide.py`, `render_check.py`, `figures.py` or `ch15_copy_step6.py`, because they write files or build output. The chapter scripts that I ran only print. I searched them for write calls: the only `open(` calls are reads (`problems.py`, `symbol_scan.py`, `xref_check.py`).

## 5. Page images compared

None. This review did not view page images. The chapter marks the readings that rest on page images with IMG. I checked the arithmetic that follows from the printed numbers and not the reading of the numbers from the page. This belongs to a reviewer with the image folders (see "What I did not do").

## 6. Blocking defects

None. I found no wrong step, no unstated lemma that the reader needs, no approximation given as exact, and no printed number that fails recomputation by more than the rounding that the chapter allows. The theorems (15.242), (15.369), (15.370) and (15.435) each state their conditions, prove them step by step, and give a counter-case or a limit case.

## 7. Non-blocking items

All are wording or rounding. Each gives the line and the fix.

**N1. Line 304, section 15.2.** "Joule's 838 of 1843 ... is 25.96 per cent above it." The word "it" is Mayer's 365 m. The number 838 is in foot-pounds per pound per degree Fahrenheit, and it is 25.96 per cent above 365 only after the conversion to 459.76 (459.76 / 365 = 1.2596). Fix: write "Joule's 838, in the same unit 459.76, is 25.96 per cent above it".

**N2. Line 571, (15.242).** The statement says that Q_a and q_a are "the speeds in the two states" and R_ab and r_ab "the distances that belong to them", and it does not say which state is the first. In (15.250) the signs hold only if Q_a and R_ab belong to the first state and q_a and r_ab to the second: the left side is minus the integral from r to R, and a point that goes from R to r under an attraction gains speed. Fix: add "Q_a and R_ab belong to the first state, q_a and r_ab to the second".

**N3. Line 810, (15.369), and line 1250.** The counter-model U = aT - b/V is used to show that the converse of (c) is false. It satisfies the stated premise (first law, U(T,V), pV = nRT), so the claim holds inside the premise. It breaks the second law: with pV = nRT the relation (dU/dV)_T = T (dp/dT)_V - p gives 0 for every ideal-gas law, so no real gas has the counter-model. The reader may take the model as a possible gas. Fix: add after "...need not be a gas for which (b) holds": "The model keeps the first law only. With the second law, which this chapter does not use, pV = nRT forces (dU/dV)_T = 0, so the model is not a possible gas; it shows that the step from (c) back to (b) needs the second law or a measurement."

**N4. Line 846, section 15.7.** "dates a delirium to October 1851, 264 days before Sunday 1 August 1852". The count 264 is from 11 November 1851 (the letter to Lang) to 1 August 1852. A delirium in October 1851 is 275 to 305 days before 1 August 1852. Fix: write "the letter of 11 November 1851 is 264 days before Sunday 1 August 1852, and the delirium that it dates to October 1851 is 275 to 305 days before".

**N5. Line 1114, section 15.8.** "Mayer was 63 years and 4 months old, 23 126 days." From 25 November 1814 to 20 March 1878 is 63 years, 3 months and 23 days (25 November 1814 plus 63 years and 3 months is 25 February 1878; then 23 days). Fix: write "63 years, 3 months and 23 days old, 23 126 days".

**N6. Line 1219, the table of values by this book.** "the last row 0.904 against the recomputed 0.9807 (8.5 per cent)". Lines 624 and 630 say "7.8 per cent below the recomputed number". Both are right: 0.9807 is 8.48 per cent above 0.904, and 0.904 is 7.82 per cent below 0.9807. The table row does not give the base. Fix: write "(the recomputed number is 8.5 per cent above the print, and the print is 7.8 per cent below it)". Solution 15.5 (a), line 1298, is correct because the problem names the base.

**N7. Line 622, (15.257).** "Joule's 774, 890, 823, 795 and 820 give 452.5, 520.3, 481.1, 464.7 and 479.4". With the factor 0.58460 the fourth number is 795 x 0.584602 = 464.76, so 464.8. The claim "within 0.8 of the five printed numbers" holds (the largest difference is 0.76). Fix: write 464.8.

**N8. Line 670, Layer 2 of (15.309).** Layer 2 states the law of cooling without an intercept: gain = k (air - apparatus). Gap (a) in the same paragraph shows that the coefficient of the print is close to a fit with an intercept (slope 0.04637; through the origin 0.04536; ratio of means 0.04018). The two forms are in one paragraph and Layer 2 does not say that the data prefer the form with an intercept. Fix: add to Layer 2 "The fit of Gap (a) has an intercept, and the intercept is what makes 0.04637 and not 0.04536 the coefficient".

**N9. Line 472, (15.190).** "The book finds 3352 / 4.085 = 820.6" next to the print's 820. The print's 820 is 820.56 cut at the unit, not rounded (rounding gives 821). The chapter does not say this. The mean 798 is the same either way ((820.56 + 814 + 760) / 3 = 798.19). Fix: add "the print gives 820, which is 820.56 cut at the unit".

**N10. Line 327, section 15.2 Consequence (for V-B, not axis P).** "The ties of these years are two lines of the print: Joule names Count Rumford ... and ... Mr. John Davies". A name in a text is a citation. Elsewhere the chapter uses "tie" for a documented link with an identifier (T-M1, T-M2, T-J3, T-J4). Fix: write "The only persons that the paper names are two lines of the print: ...", or give the citations identifiers and a tie type.

## 8. Overall axis P

Sample of 10 results, taken from all eight sections:

| # | Result | Derived? | Unnamed gaps |
|---|---|---|---|
| 1 | (15.11), (15.12) the proof of Mayer's model and the radius of the earth put to infinity | yes | 0 |
| 2 | (15.15), (15.16), (15.17) the chain to 367 m, its sensitivity, the inversion of 365 | yes | 0 |
| 3 | (15.125), (15.135), (15.136) Holtzmann 374.09, the limits and the four-factor split | yes | 0 |
| 4 | (15.62) to (15.64) the 838 and its weights | yes | 0 (weights named as the book's reading) |
| 5 | (15.242) to (15.250) Helmholtz's theorem, Layer 2 in 6 steps | yes | 0 (G1 to G5 named by the chapter; N2 is wording) |
| 6 | (15.243) to (15.245) the counter-example and the divergence | yes | 0 |
| 7 | (15.309) to (15.311) the correction, the capacity, the force | yes | 0 (gaps (a) to (c) named; N8 is wording) |
| 8 | (15.369) Gay-Lussac | yes | 0 |
| 9 | (15.370) the heat of a compression | yes | 0 (N3 is a limit of the counter-model) |
| 10 | (15.425) to (15.427), (15.435), (15.436) the weighted mean, the chain and the weights theorem | yes | 0 |

r = 10/10 = 1.0. g = 0 per derived result. Score 3 needs r at least 0.9 and g at most 2. Score 4 needs r = 1 and g = 0. The result is 4.

**Doubt on the score.** N3 is the nearest case to an unnamed gap: the counter-model of (15.370) is outside the second law, and the chapter does not say so. The claim that it supports (the converse of (c) is false inside the stated premise) is correct, so I do not count it as a gap. If the rubric counts it, g is 1 for result 9 and the score is 3. I score 4. The author can decide.

**Number check, summary.** The printed numbers of section 1 (about 150 values) recomputed by my own scripts, in addition to 75 weekdays and more than 100 day counts. Differences found: N1, N4, N5, N6, N7, N9 only (all wording or rounding). The chapter scripts all print PASS.

## What I did not do

1. I did not view page images. The readings marked IMG in the chapter (for example Mayer 1845 p. 15, Joule 1843 pp. 436 to 442, Helmholtz p. 37, Joule 1850 pp. 65 to 70 and 82, Joule 1878 pp. 365 to 383) are checked only for internal arithmetic.
2. I did not recompute the unrounded chains of line 327 (894.8 and 1020.1 for the first and the third reduction of 1843) or the 40 rows of Table I of 1850. They stay with `ep152_numbers.py` and `ep156_numbers.py` (PASS).
3. I did not open the original papers or the books that the chapter says it did not open (Regnault's later tomes, the Comptes rendus of Hippolyte Carnot, Weyrauch's pp. 38 and 189, Matteucci).
4. I did not check the figures (SVG files), the HTML build, the links, or the image rights. That belongs to V-B.
