# Review A of chapter 6: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch06/chapter06.md` (commit c071d02; the working copy at HEAD d353ba3). Line numbers are lines of this file as I read it.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch06/ASSEMBLY.md` (14 resolutions, open doubts). Form: `ch05/REVIEW-A.md`.
Scope given: axis P, the numbers, every date conversion and weekday, the uncertainty bounds against the printed precision of the page, and the N6 table and Problems 6.1 to 6.9 (written at assembly).

Verdict: **FAIL on axis P and the numbers, 2 blocking defects (B1, B2: two uncertainty bounds that do not follow the printed precision of the inputs). 8 non-blocking items.** Both repairs are a few sentences and three table cells. No conclusion of the chapter changes: B1 removes one inference that the bound does not support (the printed share of 24 June 1783 is consistent with the printed inputs); B2 changes a bound from 0.015 grain to 0.06 grain and the multiple from 6570 to 1642. Every other number I recomputed agrees.

## 0. Method

- I read the chapter text from the head to Solution 6.9 (line 1564): the head, sections 6.1 to 6.9, N1 to N6, Not found, Problems 6.1 to 6.9, Solutions 6.1 to 6.9. I did not read every note after line 1566 line by line. I searched the notes for the numbers that the text cites and read notes 60-3, 61-10, 63-10, 67-6, 67-8 and 69-10 in full.
- I recomputed with my own Python (scratchpad scripts, `datetime`, `fractions`, `scipy.optimize.brentq`) about 400 printed numbers, every age, every weekday, every day count, the 12-case sensitivity table of the proportion, the Problems and the Solutions. For the rest I compared the text with the output of the saved scripts.
- I ran the scripts of `code/ch06/` that write nothing (section 4). I did not run `assemble.py` or any script that writes.
- I did not open EVIDENCE.md or LEDGER.md rows and I opened no page image (none is on disk, and I used no network). Every IMG label is the chapter's own, so claims that rest on an image rest on the writers' reports.
- I wrote only this file. I did not touch `ch06/REVIEW-B.md` and I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Warltire's flask and Cavendish's globe (6.2) to (6.7) | 6.1 | Correct | 14 oz = 6125 grains (avoirdupois) and 6720 (troy); 2/6125 = 3.27 x 10^-4; 3 pints = 1419.5 cm^3; 2 grains of air = 107.6 cm^3 = 7.6 %; 0.2/24000 = 8.33 x 10^-6; ratio 39.2. |
| Watt, 1783 (6.43) to (6.50) | 6.2 | Correct | 2/9.6 = 1/4.8; 576/4.8 = 120; 5/29 = 17.24 %; 68.634 x 135 = 9265.590 and 29.547 x 135 = 3988.845 (printed 9265, 3988: truncated, text says so); 120 x 1395/352 = 475.57; 10 x 60/105 = 5.71; 50 x 480/700 = 34.29; f - d = 0.3548. |
| Lavoisier, 24 June 1783 (6.70) to (6.85) | 6.3 | **B1** | Shares 0.86866223 against printed 0.86866273; the bound printed for it is wrong. The weights 8005.6 and 1210.4 grains, 13 o 7 g 13.6 gr and 2 o 0 g 58.4 gr, the run of p. 483 (8/9.2095544 = 0.86866309; 73728/84874 = 0.868676; 8 theta_h/theta_o = 1.2095582) agree. |
| Monge, 1783 (6.101) to (6.113) | 6.4 | **B2** | Totals 2228.56, 19.8 %, 4.04, 2228.56 x 323/329 = 2187.92 (0.36 above the printed 2187.56), shortfall 98.55 = 4.51 %, 48.18 pouces cubes agree. The bound on the shortfall is wrong. |
| Cavendish, 1784 (6.130) to (6.140) | 6.5 | Correct | Every row of the table has residual 0.000 in 1 + q - delta - r; 4.8 x 30/29 = 4.9655; 5 x 29/30 = 4.8333; 16/17 = 0.9412; r - 4/5 = 0.011; 2.030 and 2.238. |
| Letters 1783 and 1784 (6.170) to (6.171) | 6.6 | Correct | 155, 156, 211, 160, 172, 789 days; weekdays Wednesday, Monday, Saturday. |
| Meusnier and Lavoisier (6.190) to (6.206) | 6.7 | Correct; N5 | 1800 and 1080 grains; 300 and 180; 1500 and 900 grains (2 o 4 g 60 gr and 1 o 4 g 36 gr); 198/1559 = 0.1270 against 1/7 = 0.1429, gap 0.0159; 302 and 316 days, both Wednesdays. Bound at line 972 is N5. |
| Cavendish, 1785 (6.221) to (6.230) | 6.8 | Correct | d/p = 7/3 (the phlogiston balance a f_d = b f_p); 1.4/0.1 = 14.0; 0.05/1.4 = 3.6 %; 1/120 = 0.833 %; 65 and 110 days; Saturday and Sunday; 407 days to 5 May 1784 (note 68-20). |
| Traite, 1789 (6.254) to (6.271) | 6.9 | Correct; N7 | 510 x 9216 = 4 700 160; 20073.30 + 72 = 20145.30 = 19963.36 + 181.94; bound 2 x 0.5 + 2 x 0.005 + 6 x 0.5 = 4.01 grains; 19963.36/4.01 = 4978 and 20073.30/4.01 = 5006; 0.42 %; 16026 = 1 l 11 o 6 g 42 gr. The printed parts of p. 149 add to 883870 while 883869 is printed (flagged in the chapter and in `units.py`). |
| N1 to N6, Not found | head, end | Correct, except the N4 rows of B1 and B2 and the f row of N2 (N3 below) | See sections 6 and 7. |
| Problems 6.1 to 6.9, Solutions 6.1 to 6.9 | end | Correct | I recomputed every answer (section 3). All data of the Problems are printed values of the sections or stated assumptions. |

Layer 1 and Layer 2: each Layer 1 gap that I found is named "Gap" at its step, with Layer 2 after it. Assumption (C) is stated before use. Status labels are present on every numbered result that I opened (the two groups in B1 and B2 carry [measured finding] and [comparison by this book] as they should).
Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivial", "straightforward", "left as an exercise", "see another book", "well known", "one can show"): I searched the chapter. Two hits, both inside quotations of the sources: "well known" (line 612, Cavendish 1784) and "clearly" (line 890, Watt or Cavendish on the experiments at Paris). None in the author's own sentences.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference | (4) Uncertainty, method | Verdict |
|---|---|---|---|---|---|
| Warltire's loss and Cavendish's globe (6.2 to 6.7) | yes | yes | yes | (d) | correct |
| Watt's ratio and ice arithmetic (6.43 to 6.48) | yes | yes | yes | (d) | correct |
| Proportion of the two airs (6.74), line 430 | yes | yes | yes | (d) **wrong bound** | **B1** |
| Monge's shortfall (6.112), line 596 | yes | yes | yes | (d) **wrong bound** | **B2** |
| Cavendish 1784 table, Table of q, delta, r | yes | yes | yes | (d) | correct |
| Meusnier E1, E2, E3 (6.190 to 6.206) | yes | yes | yes | (d) at line 972 | N5 |
| Cavendish 1785 counts (6.230) | yes | yes | yes | (d) | correct |
| Traite table, bound 4.01 grains (6.269) | yes | yes | yes | (d) | correct |

## 3. Numbers recomputed from the printed data

I recomputed about 400 printed numbers. They agree with the text, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 430, 432, 1436 note, 1469 | "bound +-5 x 10^-9 ... 100 times that bound"; "the printed digits are not the digits of the computation" | bound +-2.73 x 10^-6; the difference 5.0 x 10^-7 is 0.18 of it | B1: the bound uses the 8 decimals of the output, not the precision of the inputs |
| 596, 602, 1470 | "bound ... 0.015 grain ... 6570 times"; "+-0.005 grain on each printed value" | bound 0.06 grain; 98.55/0.06 = 1642.5 | B2: the liquor "45,1" has one decimal |
| 539 | "72 times that bound" (0.36 over 0.005) | 0.36 over 0.0148 = 24 | N4 |
| 972 | "+-0.0004 ... 44 times that bound" | 0.0159/0.0004 = 39.7; 0.0159/0.00036 = 44 | N5: the bound is rounded before the quotient |
| 1354 | "On p. 101, 48 pages earlier" | the retraction is on pp. 150 to 151: 49 to 50 pages; 48 is 149 - 101 | N6 |
| 1407 | "not used in this chapter except f in 6.7" | f is used in 6.2 (weight of fixed air, line 287) and as f_d, f_p in 6.8 (line 1147); not in 6.7 | N3 |

Dates, weekdays and day counts. All weekdays and day counts agree with `datetime`: 362 days and Saturday (26 April 1783 to 22 April 1784); 205 days (24 June 1783 to 15 January 1784); 155, 156, 211, 160, 172, 789 days; 302 and 316 days with Wednesday and Wednesday; 65 and 110 days with Saturday and Sunday; Wednesday 26 November, Monday 1 December, Saturday 13 December 1783; Wednesday 5 May 1784. The one weekday that disagrees is Grimaux's "Sunday 27 October 1788", which the chapter flags itself. The Republican calendar does not occur in the chapter. The date "18 April 1781" against "17 April 1781" and "15 January 1784" against "15 January 1783" are stated as conflicts of sources and not converted: correct.
Old Style. The head rule (line 85) is "All dates New Style" with Priestley's birth converted (13 March 1733 OS = 24 March NS: correct, +11 days). For Watt (19 January 1736), Cavendish (10 October 1731) and Blagden (17 or 19 April 1748) the styles are not printed in the sources, and the chapter says it shows an Old Style reading "where the style matters (§6.8)". It does so for Watt at line 317 (§6.2: 47 y 2 m 27 d) and line 1182 (§6.8: 49 y 8 m 21 d) and for Cavendish at line 1046 (§6.8: 53 y 7 m 12 d); I agree with all three. It does not do so for Blagden and Watt at lines 363, 476, 795, 881 (N1). This is not B1 of chapter 5: there the book gave a style-dependent weekday as fact against its own rule; here the doubt is declared in the head and in note 60-2, and the ages are given as the source prints the date.

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8 -I`)

| Script | Result |
|---|---|
| `units.py` | PASS (398); one DIFF line, flagged in the chapter: parts of p. 149 add to 95 l 14 o 3 g 70, printed 883869, computed 883870 |
| `ep61_numbers.py`, `ep61_sympy.py` | PASS (69, 21) |
| `ep62_numbers.py`, `ep62_sympy.py` | PASS (98, 18) |
| `ep63_numbers.py` | PASS (111) |
| `ep64_numbers.py` | PASS (75) |
| `ep65_table.py` | PASS |
| `ep66_letters.py` | PASS |
| `ep67_numbers.py` | PASS (132) |
| `ep68_cavendish1785.py` | PASS (122) |
| `ep69_numbers.py`, `ep69_sympy.py` | PASS (121, 9) |
| `problems.py` | PASS (78) |
| `symbol_scan.py` | PASS, 0 undeclared symbols |
| `xref_check.py` | PASS; 31 out-of-order numbers |
| my scratchpad scripts (`c1.py` to `c15.py`, `wd.py`, `wd2.py`, `wd3.py`) | My own recomputation of sections 1 and 3 |

A PASS does not catch B1 or B2. `ep63_numbers.py` line 125 asserts "difference 5e-7 is 100 times the digit bound 5e-9", and `ep64_numbers.py` lines 213 to 217 assert 0.005 x 3 = 0.015 and 98.55/0.015 = 6570. Each script checks the arithmetic of a bound that is itself wrong.

## 5. Records checked

I did not open EVIDENCE.md or LEDGER.md rows. Where a note cites a row (6:L-S6-4, 6:L-S6-29, 6:L-V6-1 to 6:L-V6-27, 6:L-W6-22, 6:L-C6-1 to 6:L-C6-15) I checked only that the number in the text matches the number in the saved script. Ledger checking stays with stage V-B and the assembly record.

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text.

**B1. Lines 430 and 432 (also 1469 and the N3 row at 1436, and the script line `ep63_numbers.py:125`): the uncertainty of the proportion (6.74) is computed on the wrong digit (gap type (d), a wrong step). The chapter concludes "The printed digits are therefore not the digits of the computation". The bound does not support that.** Method (d) is half of the last printed unit of each input. The inputs are 0,47317 (5 decimals), 0,037449 (6 decimals) and 22,924345 (6 decimals), and the volume 12 is a count. Half units: +-5 x 10^-6 on the first density, +-5 x 10^-7 on the second and on the volume. The partial derivatives of theta_o = 12 rho_v/(12 rho_v + V_i rho_i) are 0.2411 per unit of rho_v, -3.046 per unit of rho_i and -0.00498 per unit of V_i. They give +-1.21 x 10^-6, +-1.52 x 10^-6 and +-2.5 x 10^-9 on the share. The worst case of the three together is +-2.73 x 10^-6 (I checked it on the 8 corners of the box: -2.731 x 10^-6 and +2.731 x 10^-6). The computed minus printed difference is -5.04 x 10^-7, which is 0.18 of that bound. The text uses the bound +-5 x 10^-9, which is the half unit of the 8th decimal of the share (the output), not of the inputs, and then says that the difference is 100 times it. The printed share 0.86866273 is consistent with the printed inputs. It follows exactly from rho_i = 0.03744883 (inside 0,037449 +- 5 x 10^-7) or from rho_v = 0.473172 (inside 0,47317 +- 5 x 10^-6). The inference at line 428 about 0,03745 stands: 0,03745 gives 0.86865918, which is 3.55 x 10^-6 from the printed share, outside the 2.73 x 10^-6 bound.
- Old (line 430): "(4) Uncertainty, method (d): the last printed digit of each input gives ±5 × 10⁻⁹ on the share, and the printed and computed shares differ by 5 × 10⁻⁷, 100 times that bound <!-- code: code/ch06/ep63_numbers.py §2 -->. The printed digits are therefore not the digits of the computation. The book does not repair the number."
- New (line 430): "(4) Uncertainty, method (d): half of the last printed unit is ±5 × 10⁻⁶ on 0,47317, ±5 × 10⁻⁷ on 0,037449 and ±5 × 10⁻⁷ on 22,924345. These give ±1.21 × 10⁻⁶, ±1.52 × 10⁻⁶ and ±2.5 × 10⁻⁹ on the share, and ±2.73 × 10⁻⁶ if the three act together. The printed and computed shares differ by 5.0 × 10⁻⁷, which is 0.18 of that bound, so the printed share is consistent with the printed inputs <!-- code: code/ch06/ep63_numbers.py §2 -->. It follows exactly from 0,03744883 for the second density or from 0,473172 for the first, each inside the half-unit interval of its printed value. The book does not repair the number."
- Old (line 432): "bound ±5 × 10⁻⁹ against the difference 5 × 10⁻⁷ (above)."
- New (line 432): "bound ±2.73 × 10⁻⁶ from the half units of the three printed inputs, against the difference 5.0 × 10⁻⁷ (above)."
- Old (line 1469, N4 row): "(d) on the eighth decimal | ±5 × 10⁻⁹ against the difference 5 × 10⁻⁷ of the computed value: the printed digits are not the computed digits |"
- New (line 1469): "(d) on the last printed digit of each of the three inputs | ±2.73 × 10⁻⁶ on the share against the difference 5.0 × 10⁻⁷ of the computed value: the difference is inside the bound |"
- Line 428 (the sentence "The printed shares add to 1."): add after the sentence "With 0,03745 ... used 0,037449" the words "(0.86865918 is 3.55 × 10⁻⁶ from the printed share, outside the bound of item (4))". Line 1436 (N3 row) states only the two shares and needs no change.
- Script `ep63_numbers.py` line 125: replace the check by a bound computed from the partial derivatives: `bound = 12*(Vi*ri)/(12*rv+Vi*ri)**2*5e-6 + 12*rv*Vi/(12*rv+Vi*ri)**2*5e-7 + 12*rv*ri/(12*rv+Vi*ri)**2*5e-7` (value 2.73e-6) and `chk("difference 5.0e-7 is inside the bound 2.73e-6", abs(computed - printed) < bound, True)`.

**B2. Line 596 (also 602 and 1470, and `ep64_numbers.py` lines 213 to 217): the bound on Monge's shortfall assumes two decimals on all three printed weights. The liquor has one decimal (gap type (d), a wrong step).** The shortfall is 2187.56 - (1917.1 + 171.91) = 98.55 (`ep64_numbers.py` lines 137 to 144). The three printed weights are 3 o 6 g 27,56 (2187.56, two decimals, +-0.005), 3 o 2 g 45,1 (1917.1, one decimal, +-0.05) and 0 o 2 g 27,91 (171.91, two decimals, +-0.005). The half-unit bound is 0.005 + 0.05 + 0.005 = 0.06 grain, and 98.55/0.06 = 1642.5, not 0.015 and 6570 (= 98.55/0.015). The conclusion "not a rounding effect" stands with a factor of 1642. The line 596 text also says that "each has a half-unit bound of +-0.005 grain", which is false for the liquor.
- Old (line 596): "the printed weights have two decimals of a grain, so each has a half-unit bound of ±0.005 grain."
- New (line 596): "the printed weights have two decimals of a grain, except the liquor with one decimal, so the half-unit bounds are ±0.005 grain and, for the liquor, ±0.05 grain."
- Old (line 596): "so the bound on it is 0.015 grain, and the shortfall is 6570 times that <!-- code: code/ch06/ep64_numbers.py §6 -->."
- New (line 596): "so the bound on it is 0.005 + 0.05 + 0.005 = 0.06 grain, and the shortfall is 1642 times that (98.55/0.06 = 1642.5) <!-- code: code/ch06/ep64_numbers.py §6 -->."
- Old (line 602): "The shortfall of 98.55 grains is 19 710 times the bound on one printed weight."
- New (line 602): "The shortfall of 98.55 grains is 1642 times the bound of 0.06 grain that the printed decimals give."
- Old (line 1470, N4 row): "(d) on the printed values of the weights (two decimals of a grain) and (b) none | the shortfall 98.55 grains of 2187.56: 4.51 per cent; ±0.005 grain on each printed value; the barometer correction 0.36 grain lies outside that bound |"
- New (line 1470): "(d) on the printed values of the weights (two decimals of a grain, one decimal for the liquor) and (b) none | the shortfall 98.55 grains of 2187.56: 4.51 per cent; ±0.005 grain on the two-decimal values and ±0.05 grain on the liquor, so ±0.06 grain on the shortfall; the barometer correction 0.36 grain lies outside the ±0.005 bound of the corrected total |"
- Script `ep64_numbers.py` lines 213 to 217: replace the check "0.005 x 3 = 0.015" by `F("0.005") + F("0.05") + F("0.005") == F("0.06")` and "98.55 / 0.015 = 6570" by `round(float(F("98.55") / F("0.06"))) == 1642`. Keep line 144 (19710) as the multiple of one printed weight. The Solution 6.4(c) text "19710 times the bound of 0.005 grain" is the answer to Problem 6.4(c), which asks for that multiple: no change.

## 7. Non-blocking defects

- N1. Lines 363, 476, 795, 881: the ages of Blagden (35 y 2 m 7 d on 24 June 1783; 36 y 0 m 18 d on 5 May 1784) and of Watt (48 y 3 m 10 d on 29 April 1784) have no Old Style reading, while the head (line 85) promises "an age with an Old Style reading where the style matters (§6.8)" and §6.2, §6.8 give one for Watt and Cavendish. If the dates were Old Style (+11 days), Blagden would be 35 y 1 m 27 d on 24 June 1783 (born 17 April) and 36 y 0 m 7 d on 5 May 1784 (35 y 1 m 25 d and 36 y 0 m 5 d from 19 April), and Watt 48 y 2 m 30 d on 29 April 1784. Add one clause at 795: "(36 years 0 months 7 days if the birth date 17 April 1748 were Old Style)", or change the head sentence to "in §§6.2, 6.8".
- N2. Line 1354: "On p. 101, 48 pages earlier". The retraction stands on pp. 150 to 151, so p. 101 is 49 to 50 pages earlier; 48 is 149 - 101 (`ep69_numbers.py` line 234, the table of p. 149). Write "48 pages before the table of p. 149".
- N3. Line 1407 (N2 table, the row of f, phi, s_w): "not used in this chapter except f in 6.7". f is the weight of fixed air in §6.2 (line 287) and f_d, f_p in §6.8 (line 1147); §6.7 has neither. Write "except f in 6.2 and f_d, f_p in 6.8".
- N4. Line 539: "so the difference is 72 times that bound". The bound 0.005 is the half unit of the printed total only. The computed 2187.92 also carries the half units of the two printed gas weights, 0.01 x 323/329 = 0.0098. The bound on the difference is 0.0148, and 0.36 is 24 times it. The statement that the difference lies outside the bound stands. Write "24 times the bound 0.0148 of the printed total and the two printed weights" and change `ep64_numbers.py` line 136.
- N5. Line 972: "±0.0004 ... The gap is 44 times that bound". 0.0159/0.0004 = 39.7. The unrounded bound is 0.00036 (0.5/198 x 0.1270 + 0.5/1559 x 0.1270 = 0.000362), and 0.0159/0.000362 = 44. Write "±0.00036" or "about 40 times".
- N6. Line 986: "an earlier check had taken it as an assumption because the page had not been read" is working history in a text for the reader (the same sentence is in note 67-8, line 1795). Delete from the text of the section; keep it in the note only if the author wants it.
- N7. The pages of the whole-grain lines of the Traite table differ between three places. Line 1313 says the lines of p. 144 that print "»" in the grain column and the lines of p. 147; line 1474 says pp. 144, 147 and 148; note 69-10 (line 1899) says "pp. 147 and 148". The bound 4.01 grains (2 x 0.5 + 2 x 0.005 + 6 x 0.5, which I recomputed) does not depend on the page, but the three statements cannot all be right. Make the three agree with the page images.
- N8. Add one script that greps `chapter06.md` for the numbers that the scripts assert (the same as ch02 N2, ch03 N11, ch04 N11, ch05 N8). B1 and B2 are cases where a PASS did not catch a bound that is itself wrong: the script and the text agree with each other. A second check is cheap: for each "bound" line, list the inputs and their printed decimals in the script, and compute the bound from them.

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten measured findings with a derivation, in the order of the chapter: the flask loss (6.2 to 6.5); Watt's ratio (6.43); Watt's ice arithmetic (6.45); the proportion (6.74); the run of p. 483 (6.76 to 6.84); Monge's correction (6.103); Monge's shortfall (6.112); Cavendish's table residual (6.130); the Meusnier deficit (6.190); the Traite bound (6.269). Each has a derivation or an account of the measurement in the book, so `r = 1`. Two of the ten carry a wrong bound (the proportion and Monge's shortfall), so the gaps in the sample are `g = 2/10 = 0.2`. For both I derived the bound again without the text and compared; the values in section 6 are mine.

Over the whole chapter I count 2 blocking gaps (B1, B2) and 3 non-blocking gaps (N4, N5, N7) over the numbered results of the chapter. The score by the rubric is below the pass line because of the two blocking defects, and the verdict is FAIL as in stage V.

What works: the two-layer form with a named "Gap" at each step; the Layer 2 modern checks on separate lines with labels; the working of the proportion of 24 June 1783 from the printed inputs, which lets a reader find the bound of B1 for themselves; the working of the 4.01-grain bound of the Traite table and the two element differences at 4978 and 5006 times it; the honest flag of the printed 883869 against the computed 883870; the flagged conflicts of date (18 or 17 April 1781, 15 January 1783 or 1784, Sunday 27 October 1788) left as conflicts and not repaired; the 9 Problems, whose Solutions all agree with my recomputation.

Blocking: 2. Non-blocking: 8.
