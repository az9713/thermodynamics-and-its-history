# Review A of chapter 3: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch03/chapter03.md`, 2408 lines (commit 6ff33ce). Line numbers are lines of this file.
Rules applied: `ch03/BRIEF.md` hard rules 5 to 9; `BOOK-DESIGN.md` section 3.6 and Part 2, axis P; `BOOK-SPEC.md` section 6. Form: `ch02/REVIEW-A.md`.

## 0. Method

- I read the whole file: the head (1-103), sections 3.1 to 3.10, the Notation (1830-1962), Not found (1964-1997), the Problems and the Solutions (1999-2033), and all note definitions (2036-2408). I read sections 3.1 to 3.8 in an earlier part of this session. I re-read the lines of every defect below in this part.
- I recomputed with my own Python or by hand: every number of sections 3.9 and 3.10, all seven Solutions, the dates, weekdays and day counts of 3.9 and 3.10, and the numbers of sections 3.1 to 3.8 that carry the key results (Newton, Amontons, Boerhaave, Bernoulli, Martine, Richmann, Black's weighings, ice and steam). For the rest of 3.1 to 3.8 I compared the text with the output of the saved scripts. About 190 printed numbers in all (section 3).
- I ran all 22 scripts of `code/ch03/` that print and write nothing (section 4). I did not run `figures.py`, `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py`, `ch03_copy_step6.py`, `get_*images*.py` or `render_check.py`, which write files or use the network.
- I checked 10 records against EVIDENCE.md Part 8 and LEDGER.md (section 5). I did not open any page image: no scan is on disk and I used no network. Every IMG label in this review is the chapter's own, with one exception that item N9 names.
- I wrote only this file. `git status` showed one untracked file, `ch03/REVIEW-B.md`, which is another reviewer's; I did not touch it.

## 1. Results and proofs: verdicts

The list holds every numbered result that has a defect, and the key results that the brief names. All other results of the chapter are correct, by the checks of section 3.

| Result | Line | Status label | Verdict | Evidence |
|---|---|---|---|---|
| (3.1), (3.4) | 56-58, §3.1 | [derivation inside the model]; [measured finding] | Correct | $12\cdot2^{g-1}$ exact at 12, 24, 48, 96, 192; largest difference 0.4521 at 161. Oil degrees $12(V-10000)/256$: 33.0469, 33.9844, 71.0625, 70.125. $12/256 = 3/64$; half a part is 0.0234. |
| (3.2), (3.3), (3.11), (3.12) | 57, 286-291 | [model of the time, with a calculation] | One gap at 291 | Both forms of the rule ("totus", "excessus") and the solution $\varepsilon = \varepsilon_0e^{-\kappa\tau}$ are derived (SymPy `ep31_sympy.py`: dsolve, $u' = 0$, difference $= t_a(1-e^{-\kappa\tau})$ zero only at $t_a = 0$). The functional equation $\rho(a+b) = \rho(a)\rho(b)$ gives the exponential. At 291 the symbol $c(h)$ is not defined. B1. |
| (3.9) | §3.1 | [exact theorem with its conditions] | Correct | $(x_0x_2 - x_1^2)/(x_0 + x_2 - 2x_1) = t_a$; denominator $= \varepsilon_0(1-r)^2$. Problem 3.1 confirms: 212, 152, 112 give 32. |
| (3.8) | 59, §3.1 | [reconstruction by this book] | Correct | $z = h_f/(h_b - h_f) = 103/43 = 2.395$ intervals; 431.16 Fahrenheit degrees; bound $\pm\tfrac12$ pouce: 408.0 to 456.6 (corners 34/15 and 104/41). |
| (3.20), (3.23), (3.24) | 60-61, §3.2 | [derivation inside the model]; [comparison] | Correct | 122 against 90; 0.9314, ½, ⅖ by mass, volume and the 3 : 2 ($13.575/14.575 = 0.9314$). Solution 3.2: 104, 203.4286, 17/28. |
| (3.43), (3.44), (3.45) | 62, §3.3 | [model of the time, with a calculation] | Correct | Weight factor $(1-\mu)/(s-\mu s^{2/3})$ with $\mu = \sqrt[3]{\eta}$. I recomputed $s = \tfrac12$, $\mu = 0.1$: 1.02975 (script 1.02974). Series in $\mu$ and the second-order term agree with the script. |
| (3.59) to (3.63) | 737-785 | [exact theorem with its conditions] | Correct | $p = \tfrac13nm_pw^2$ (hemisphere integral, SymPy). Rod lemma $F = (m_p/L')\sum u_k^2$: exact event count in 3 runs, 1609 checks (`ep33_rods.py`). Virial comparison $B_2n = \tfrac{2\pi}{3}x^3$: 0.00209 at $x = 0.1$. |
| (3.53) to (3.56) | 63, 693 | [derivation inside the model]; [comparison] | Correct | $4480\ln2 = 3105.30$; 2902.67 against the printed 2898 (0.16 % low); 3 942 394 against 3 938 000 (0.11 % low). |
| (3.71) to (3.73) | 64, 853 | [measured finding: modern estimate] | Correct | Fit constant $\sum\tau\ln(\varepsilon_0/\varepsilon)/\sum\tau^2$: 0.0395, 0.0735 (ratio 1.860); 0.0213, 0.0403 (1.891). Corners of the (d) bound: 1.730 to 2.003 and 1.802 to 1.989. |
| (3.80), (3.81), (3.83), (3.87) | 65, 937-1041 | [derivation inside the model] | Correct | Richmann's mean from conservation of degree times mass; Krafft's weights 11 : 8; 30 values of $\rho$ between 0.7254 and 0.7292, and $8/11 = 0.7273$. Problem 3.7: 68.15, 76, $\rho = 13/18$, 1.3538 to 1.4167. |
| (3.88) to (3.91) | 1047 | [measured finding] | Correct | Four items present. Observed minus Richmann's mean: $-2$, $-4$, $-3\tfrac23$, $-2$; minus Krafft's: +5.6, +2.63, +2.19, +3.2. |
| (3.99) | 1056 | [comparison by this book] | Wrong numbers | The four ratios 0.0588, 0.0667, 0.0611, 0.0714 are right. The common part of the four intervals is 0.0579 to 0.0700, not 0.0583 to 0.0694. The script holds the excess fixed. B2. |
| (3.92) | 1060-1066 | [comparison by this book] | Correct | $(172-88)/2 = 42$; the rule as a degree is below the colder part exactly when $t_h < 3t_c$. |
| (3.93), (3.94) | 68, 1072 | [derivation inside the model]; [comparison] | Correct | $\varepsilon_n = (a-b)^n/a^{n-1}$; $153/162 = 17/18$; $\kappa = \ln(18/17)/5 = 0.01143$ per minute; differences 0.47, 0.01, 0.01, 0.28. |
| (3.110) to (3.117) | 69-70, §3.6 | [measured finding]; [comparison] | Correct | Fixed-air weighings close in grains (1 oz = 480, 1 dr = 60, 1 scr = 20): 7/12, 25/48, 17/30; $17/30 - 3/10 = 4/15$. Modern losses 52.20, 56.91, 58.50 % and 37.64 % for the acid: stoichiometry rechecked by me. 25/48 against MgCO₃: $-0.114$ point (printed $-0.11$). |
| (3.131) to (3.135) | 71, §3.7 | [measured finding]; [derivation inside the model] | Correct | $7\times21 - 8 = 139$; $158\times143/262 = 86.2366$; $L_f = 143.63$; with the printed 86, 143.11. Problem 3.3 and Solution 3.3 reproduce it; sensitivity 1.20 and 2.20, ratio 262/143. |
| (3.138) to (3.141) | 73, §3.7 | [definition]; [derivation inside the model] | Correct | Capacity from a mixture; Black's example 100, 150, 120 gives $\nu_c = 2/3$. |
| (3.170) to (3.177) | 74, §3.8 | [definition]; [measured finding] | Correct | $L_s = (212-50)\tau_2/\tau_1$: 810, 833.14, 725.76, 751.68; distillation $71\times38/3 = 899\tfrac13$, 739, 774, 750. |
| (3.178), (3.181) | 75-76, §3.8 | [comparison]; [derivation inside the model] | Correct | 992.1, 959.2, 981.3; $810/13\,365 = 0.0606$. |
| (3.200) | 1460-1472 | [measured finding] | Correct | $7\times23 = 161$; (d) bound 149.5 to 172.5; 140 below the whole range, stated as a lower bound ("upwards of"); 0.976 and 1.12 of 143.4. |
| (3.201) | 1474-1486 | [measured finding] | Gap (b) | Item 1 defines $\tau_{\rm tot}$ from the start, and the two readings below it count the 20 minutes from the boil. B6. |
| (3.202), (3.215), (3.207) | 77, 1492-1536 | [derivation inside the model] | Correct | $t_x = (Mt_h - Un)/(M+n)$; fall $U/(k+1)$: 36, 24, 18, 14.4, 12, $10\tfrac27$; $t_x = 0$ at $t_h = 72/m$; $100/72 = 1\tfrac7{18}$. Assumptions (a) to (c) stated before use. |
| (3.203), (3.204), (3.216), (3.217) | 1512-1530 | [measured finding]; [comparison] | Correct | Units 72 3/14, 72 3/40, 72, 71½, 72¾, 72⅝; mean 72.194; sd 0.454; SE 0.185; 57 rows; 54 within 1 of $72/(k+1)$; three rows above 1 (1.17, 1.67, 2.79). N2, N3. |
| (3.206), (3.208), (3.209) | 1534-1540 | [comparison]; [second-hand figure] | Correct | 57/5, 114/5, 143/7, 216/11, 2696/147; $72\times9/5 = 129.6$, 161.6, 108, 42. |
| (3.210) | 77-78, 1544-1558 | [measured finding] | Correct | $t_x = (M_ht_h + (M_c+G)t_c)/(M_h + M_c + G)$: 99.25, 117.60, 149.13, 123.73; 122.0 with the pan on the wrong side; 99.84 without the pan. |
| (3.211), (3.212), (3.213) | 1560-1581 | [measured finding] | Correct | 29.618, 31.055, 30.420; mean of the printed 30.36 against the printed 30.1; 171.6/5.7 = 30.105; $1/30.1 = 0.03322$ is 0.997 of 0.03333. Spirits 22.667, 1.326. |
| (3.218) | 1585-1600 | [comparison by this book] | Correct | Ten values from six documents; ratios to 143.44 recomputed; seven of ten within 5 %. N12. |
| (3.234), (3.242), (3.244), (3.245) | 1630-1664, 1812 | [comparison by this book] | Correct | 6, 8, 14 days; 15, 14, 13 and 14, 13, 12 years; 1142 days; 36 to 66 days; 1071 to 1041 days; 1227 days. N5, N6. |
| (3.243) | 1662 | [comparison by this book] | Wrong anchor, see B3 | The date 1761-62 is an inference (note 37-1), not stated as one. |
| (3.230), (3.231), (3.232), (3.237), (3.238) | 79, 1677-1745 | [model of the time, later rejected; derivation inside its model] | Correct; label and head row wrong | $Z = L_f/(1-r_c) = 1400$; $H_i = r_cZ = 1260$; four values 1260, 1120, 980, 840 are $H_i$, and $Z$ is 1400, 1260, 1120, 980; $155.556\times9/10 = 140$; ice at 22: 1390, 1251, 139, $125/139 = 0.8993$. The step-5 gap (units) and the gap of assumption (c) are named. B4, B5. |
| (3.233), (3.239), (3.240), (3.246) | 1753-1776 | [comparison by this book] | Correct; one rounding | 2.56, 2.847, 908.33, 0.715, 0.778; modern ratio 0.4994, 1.80 times; $Z = 280$ and 279.63; $Z(0.89) = 1272.7$, $Z(0.91) = 1555.6$, $\mathrm{d}Z/\mathrm{d}r_c = 14\,000$. N1. |
| (3.235), (3.236) | 1782-1797 | [comparison by this book] | Correct | Age 70 for a birth on 27 Nov 1728, 71 on 26 Nov; Cullen 79 years 9 months from 26 Apr 1710 (NS) to 5 Feb 1790. N8. |
| Problems and Solutions 3.1 to 3.7 | 2003-2033 | | Correct | `problems.py` PASS (43 checks); I recomputed every number of the seven Solutions by hand or in Python. N4, N10. |

Layer 1 and Layer 2: every Layer 1 gap that I found is named at its step ("Gap:", "Gap at step 5", "*Gap:*"), and Layer 2 follows where a gap exists. The proofs of 3.9 and 3.10 state the assumptions before use: (3.202) assumptions (a) to (c); (3.230) assumptions (a) to (e). No step of a main proof is left to a problem.
Forbidden phrases ("it can be shown", "easy to see", "obviously", "see another book", "clearly", "it is clear", "trivially", "straightforward", "left as an exercise"): 0 in the author's own sentences (grep). "clearly" and "it is clear" occur only inside quotations (lines 1060, 1185, 1671, 2048).
Status labels: a script over the 133 bold-labelled results finds a bracketed label in the block of each.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference in the author's words | (4) Uncertainty, method | N4 row | Verdict |
|---|---|---|---|---|---|---|
| Newton oil (3.4) | yes | yes | yes | (d) | yes | correct |
| Amontons zero (3.6), (3.8) | yes | yes | yes | (d), corners | yes | correct |
| Martine (3.71) to (3.73) | yes | 4 tables | yes (words only) | (b), (d) | yes | correct |
| Richmann III to VI (3.88) to (3.91) | yes | yes | yes | (a), (d) | yes | correct |
| Black's weights (3.110) to (3.116) | yes | yes | yes | (d), "imperfect experiment" | yes | correct |
| Black's ice (3.131), (3.133) | yes | yes | yes | (a), (d) | yes | correct |
| Black's steam (3.171) to (3.173), (3.175) | yes | yes | yes | (d), (b) | yes | correct |
| Cavendish steam (3.178) | yes | yes | yes | (b) | yes | correct |
| Enquiry ice (3.200) | yes | yes | yes | (a), (d) | yes | correct |
| Enquiry steam (3.201) | $\tau_{\rm tot}$ counted from the start; readings count from the boil | yes | yes | (d) | yes | B6 |
| Wilcke (3.203) | yes | 57 rows | yes | (a), (b) | yes | correct; N2, N3 |
| Cavendish (3.210), (3.211), (3.212), (3.213) | yes | yes | yes | (a), (b), (d) | yes | correct |

Ruling: a measured finding keeps the label where each of the four items is stated, with "none printed" and a reason where the source has none. Modern values (143.4, 970.4, 0.1395, 0.4994, 491.67) stand on separate lines from the uncertainty, with [assumption], as design 3.6 rule 6 requires.

## 3. Numbers recomputed from the printed data

About 190 printed numbers recomputed. The numbers of 3.9, 3.10 and the Solutions (about 120) are my own; the numbers of 3.1 to 3.8 are the key results of section 1 and 24 further numbers from the script outputs. Examples, all agreeing: 161, 149.5, 172.5, 153; 684.7, 925.4, 632, 0.975, 0.780; 13, 12, $-2$, 61⅓; 72.194, 0.454, 0.185, 10.8, 4.4; 24.025 against 24.042 and 17.925 against 18; 129.6, 161.6, 108, 42, 131.4, 133.2; 99.25, 117.60, 149.13, 123.73, 122.0, 99.84, 38.35; 29.618, 31.054, 30.42, 30.105, 0.03322, 22.667, 1.326; the ten ratios of (3.218); 1400, 1260, 1120, 980, 840, 155.556, 1244.44, 1390, 1251, 139, 0.8993, 2.56, 0.778, 2.847, 908.33, 0.715, 0.4994, 279.63, 1272.7, 1555.6, 14 000; 1142, 36, 66, 1071, 1041, 1227 days; 1 May 1783 (Thursday), 15 March 1780 (Wednesday), 9 March 1780 (Thursday), 1 March 1780 (Wednesday), 26 November 1799 (Tuesday), 7 April 1803 (Thursday).
Every printed number agrees with the recomputation, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 1056 (3.99) | common part of the four intervals 0.0583 to 0.0694 | 0.0579 to 0.0700 | The text moves each observed degree by $\tfrac12$, which changes the shortfall and the excess. The script (`ep35_numbers.py` 292-295) moves only the shortfall (B2). |
| 291 | $\chi(2h) = 2c(h) - \chi(h)^2$ | $c(h)$ is not declared in N2 (capacity) or N6 | symbol (B1) |
| 79 | "Irvine's zero $Z = L/(1-r_c)$ and its four values 1260, 1120, 980, 840" | the four values are $H_i$; $Z$ is 1400, 1260, 1120, 980 | statement (B4) |
| 1767 (3.240) | $140/(1-0.4994) = 279.63$ | 279.66 with the printed 0.4994; 279.63 with $2.09/4.1855$ | rounding of an input (N1) |

Solutions 3.1 to 3.7 (my own recomputation): 32, 2/3, 0.405465, 1.7095, 85.333; 104, 203.4286, 17/28; 86.2366, 143.63, 143.11, 143.03, 144.23, 142.53, 144.73, 1.83; 810, 833.14, 725.76, 751.68, 702.0, 948.9, 246.9, 107.38; 1400, 1260, 1390, 1250, 0.71526, 1272.7, 1555.6, 282.8; 356/7, 28.8, $-6$, 5/6; 886/13, 76, 13/18, 18/13, 1.3538, 1.4167. All agree.
Numbers with no `<!-- code: ... -->` within three lines: in 3.9 and 3.10 I found none among the computed numbers that I recomputed (by reading, not by a script). I did not audit sections 3.1 to 3.8 line by line for this rule; 536 code comments resolve to existing files and sections (script check, 0 missing).

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8`)

| Script | Result |
|---|---|
| `ep31_numbers.py`, `ep31_sympy.py` | PASS (98; 55 checks) |
| `ep32_numbers.py` | PASS (81) |
| `ep33_numbers.py`, `ep33_sympy.py`, `ep33_rods.py` | PASS (66; 55; 1609) |
| `ep34_numbers.py` | PASS (44) |
| `ep35_numbers.py`, `ep35_sympy.py` | PASS (83; 30). Lines 292-295 encode the wrong interval of B2. |
| `ep36_numbers.py`, `ep36_sympy.py` | PASS (67; 10) |
| `ep37_numbers.py`, `ep37_sympy.py` | PASS (76; 28) |
| `ep38_numbers.py` | PASS (90) |
| `ep39_numbers.py`, `ep39_sympy.py` | PASS (75; 17) |
| `ep310_numbers.py`, `ep310_sympy.py` | PASS (54; 20) |
| `units.py` | PASS (300) |
| `problems.py` | PASS (43) |
| `xref_check.py` | PASS: 191 numbers, 186 notes defined and used, 106 numbers out of order as N5 allows |
| `symbol_scan.py` | PASS: 0 undeclared uses |

The episode scripts assert their own numbers and open no text file, so a PASS does not test the chapter text. B2 is the case: the script passes on 0.0583 and 0.0694, which the sentence of the text does not produce.

## 5. Records checked (EVIDENCE.md Part 8, LEDGER.md; no page image opened)

| Record | Chapter text | Verdict |
|---|---|---|
| EVIDENCE 16047 (Enquiry pp. 42 to 43) | "11 1-half hours", "7 degrees", "upwards of 140", "23 half hours" | Agree; the record also holds "23 × 7 = 161 (not printed)". |
| EVIDENCE 16051 (Enquiry pp. 48 to 49) | 54, 158, 4 and 20 minutes, "5 times 158, or 790" | Agree |
| EVIDENCE 17900 to 17903 (Cavendish pp. 335 to 337) | 29.61, 31.05, 30.42, "30·1"; Exp. 12, 171.6 oz, 5.7, "30·11" | Agree; the record itself notes the mean 30.36. |
| EVIDENCE 17904 to 17905 | 23.43, 21.65, 22.82, 22.77, "22·7", "1·326" | Agree |
| EVIDENCE 16139 to 16153 (Wilcke pp. 100 to 101) | "72⅙ +", 73, 74, 72; Kästner 161,6, 129,6, 108 | Agree |
| EVIDENCE 16199 to 16211 (Irvine pp. 106, 122) | 1260, 1400, 155.555, four values 1260, 1120, 980, 840; "Robison names this on p. 507" | Agree. The record has p. 106 and p. 122 as OCR. The chapter reads them as IMG (note 310-8). N9. |
| EVIDENCE 16018 (Black to Watt, 15 March 1780) | the six items of the letter | The wording agrees. "The following winter" follows the winter 1760-61 in the letter. B3. |
| LEDGER 3166 to 3189 | winter 1760-61, Crell Nov-Dec 1769, Gahn Nov-Dec 1772, Desnitzky 1764-65 | Agree. Row 3173 carries "winter 1761-62 (inferred)". |
| EVIDENCE 18403, 18383, 18648 | Cullen "Fifth day of February 1790 ... eleven months"; Black "26th of November 1799" | Agree; the record already says "computed: 79 y 9 m". |
| EVIDENCE 17896 (Cavendish p. 335) | Exp. 8: 120.212 oz, 3.871 oz, 31.05 | Agree |

Total: 10 records; 9 agree without remark; 1 agrees with a label difference (N9).

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text. Line numbers are of commit 6ff33ce.

**B1. Line 291: the symbol $c(h)$ is not defined (gap type (b)).** The sentence uses $\chi(h)$, then $c(h)$, then $c$; N2 gives $c$ as a capacity and N6 has no row for it in §3.1. The script `ep31_sympy.py` uses $c(h)$ for the fraction lost, which equals $\chi(h)$.
- Old: "The loss over a finite interval is $\chi(h) = 1 - e^{-\kappa h}$ as a fraction of the heat at its start, and $\chi(2h) = 2c(h) - \chi(h)^2$, not $2c(h)$ <!-- code: code/ch03/ep31_sympy.py §4 -->."
- New: "The loss over a finite interval is $\chi(h) = 1 - e^{-\kappa h}$ as a fraction of the heat at its start, and $\chi(2h) = 2\chi(h) - \chi(h)^2$, not $2\chi(h)$ <!-- code: code/ch03/ep31_sympy.py §4 -->."
- Old: "The three readings give three different ratios per interval for the same fractional loss $c$. For $c = \tfrac15$ the ratios are $1 - c = \tfrac45$ (the heat at the start), $1/(1 + c) = \tfrac56$ (at the end) and $(1 - c/2)/(1 + c/2) = \tfrac{9}{11}$ (the mean)"
- New: "The three readings give three different ratios per interval for the same fractional loss $\chi$. For $\chi = \tfrac15$ the ratios are $1 - \chi = \tfrac45$ (the heat at the start), $1/(1 + \chi) = \tfrac56$ (at the end) and $(1 - \chi/2)/(1 + \chi/2) = \tfrac{9}{11}$ (the mean)"
- Also change `ep31_sympy.py` labels "c(2h) = 2 c(h) - c(h)^2" to use `chi`, so that text and script agree.

**B2. Line 1056 and `code/ch03/ep35_numbers.py` lines 292-295: the common part of the four intervals of (3.99) (gap type (g)).** The text moves each observed degree by $\tfrac12$. The observed degree $o$ is in both the shortfall $m - o$ (with $m$ Richmann's mean) and the excess $o - 66$, so each ratio is $(m-o)/(o-66)$ at $o\pm\tfrac12$. The four intervals are 0.0435 to 0.0746 (III), 0.0579 to 0.0756 (IV), 0.0523 to 0.0700 (V) and 0.0526 to 0.0909 (VI). Their common part is 0.0579 to 0.0700. The script moves only the shortfall and holds the excess fixed, and gets 0.0583 to 0.0694. The conclusion "about 0.06" holds in both.
- 1056, old: "If the observed degrees are moved by their (d) bound of $\tfrac12$ degree, each ratio has an interval, and the four intervals have a common part between 0.0583 and 0.0694"
- 1056, new: "If each observed degree $o$ is moved by its (d) bound of $\tfrac12$ degree, the ratio $(m - o)/(o - 66)$ has an interval (with $m$ the mean of (3.83); the observed degree is in the shortfall and in the excess). The four intervals are 0.0435 to 0.0746 (III), 0.0579 to 0.0756 (IV), 0.0523 to 0.0700 (V) and 0.0526 to 0.0909 (VI), and they have a common part between 0.0579 and 0.0700"
- Script, lines 292-295, new:
```
# (3.99) the four intervals of (mean - obs)/(obs - 66) when each observed degree moves by 1/2 degree
iv = {k: sorted([(mean[k] - (obs[k] + s)) / ((obs[k] + s) - 66) for s in (F(-1, 2), F(1, 2))]) for k in short}
lo = max(v[0] for v in iv.values()); hi = min(v[1] for v in iv.values())
check(round(float(lo), 4) == 0.0579 and round(float(hi), 4) == 0.0700 and lo < hi, "common part 0.0579 to 0.0700")
```
(`mean` and `obs` are the printed means and observed degrees of III to VI that the script already holds under other names; use those names.)

**B3. Lines 1247 and 1645: "the following winter" is anchored to the wrong winter (gap type (g); a quotation joined without a mark).** In Black's letter (EVIDENCE.md 16018) the sentence "The following winter I was attended by Dr. Irvine and Pat. Wilson" follows the sentence on the winter 1760-61. Line 1247 joins it to the sentence on 1757-58 and 1758-59 with "He added that", which reads as the winter after 1757-58. Line 1645 says "The winter after the first lecture". Line 1251, line 1662 and note 37-1 give 1761-62, as an inference of this book. The chapter contradicts itself.
- 1247, old: "He added that \"The following winter I was attended by Dr. Irvine and Pat. Wilson; and about that time, or soon after, I read a paper upon this subject in the Philosophical or University Club at Glasgow.\"[^37-1]"
- 1247, new: "After the scholars of the winter 1760-61 (§3.10) he added that \"The following winter I was attended by Dr. Irvine and Pat. Wilson; and about that time, or soon after, I read a paper upon this subject in the Philosophical or University Club at Glasgow.\"[^37-1] \"The following winter\" follows the winter 1760-61 in the letter. It names the winter 1761-62, an inference of this book (note 37-1), and not the winter after 1757-58."
- 1645, old: "3. The winter after the first lecture (the letter is quoted in §3.7): Dr. Irvine and Pat. Wilson attended,"
- 1645, new: "3. The winter after 1760-61, that is 1761-62 by an inference of this book (note 37-1; the letter is quoted in §3.7): Dr. Irvine and Pat. Wilson attended,"
- 1662, old: "two in 1761-62 (Irvine, Wilson)"; new: "two in 1761-62 (Irvine, Wilson; the year is an inference of this book, note 37-1)".

**B4. Line 79: the row of the head table states $H_i$ as the values of $Z$ (gap type (g)).** (3.231) says that the four printed values 1260, 1120, 980 and 840 are values of $H_i$. $Z$ is 1400, 1260, 1120 and 980.
- Old: "| (3.230) to (3.232) | Irvine's zero $Z = L/(1-r_c)$ and its four values 1260, 1120, 980, 840 | [model of the time, later rejected] | 3.10 |"
- New: "| (3.230) to (3.232) | Irvine's zero: $Z = L_f/(1-r_c)$ thermometer degrees below 32, and $H_i = r_cZ$ the heat of ice at 32 above it. For $L_f = 140$ and $r_c = 9/10, 8/9, 7/8, 6/7$: $Z$ = 1400, 1260, 1120, 980 and $H_i$ = 1260, 1120, 980, 840, the four values that the 1805 volume prints. $Z = 1400$ is 2.85 times the modern zero, 491.67 | [model of the time, with a calculation]; [comparison by this book] | 3.10 |"

**B5. Lines 79 and 1677: the label "later rejected" has no place and no date of the rejection (design 3.6 rule 4; BOOK-SPEC section 6; hard rule 5).** The chapter shows the failure by a comparison with modern values at (3.240). It names no document in which the doctrine was given up. The same fault was B3 of chapter 2.
- 1677, old: "[model of the time, later rejected; derivation inside its model]"
- 1677, new: "[model of the time, with a calculation; derivation inside its model]"
- After the paragraph of (3.240) (line 1764), add: "The place and the date at which the doctrine of an absolute zero of heat from constant capacities was given up are [open or not found] in the record of this chapter. The test of this paragraph is this book's, with modern values."
- Not found, item 26 (line 1993), add at the end: "The place and the date at which Irvine's doctrine of the zero was rejected are not in the record (§3.10)."

**B6. Lines 1476 and 1486: the measurement equation of (3.201) cannot give both readings (gap type (b)).** The equation counts $\tau_{\rm tot}$ from the start, so $(212-t_0)\tau_{\rm tot}/\tau_1$ includes the heat that brings the water to the boil. The print, and reading (i) at 1486, count the 20 minutes from the boil. The text compares 790 with Black's 810, which is a heat of boiling only.
- 1476, old: "Water at a reading $t_0$ on a plate of constant heat reaches the boil in $\tau_1$ and is all gone at the time $\tau_{\rm tot}$. If the water takes the same heat in each interval of $\tau_1$, the heat taken is $(212 - t_0)\,\tau_{\rm tot}/\tau_1$ (compare (3.170))."
- 1476, new: "Water at a reading $t_0$ on a plate of constant heat reaches the boil after the time $\tau_1$ and is all gone after the time $\tau_{\rm tot}$, both counted from the start. If the water takes the same heat in each interval of $\tau_1$, the heat taken from the start to the end is $(212 - t_0)\,\tau_{\rm tot}/\tau_1$. The heat that boils the water away is this heat less $212 - t_0$, that is $L_s = (212 - t_0)(\tau_{\rm tot} - \tau_1)/\tau_1 = (212 - t_0)\tau_2/\tau_1$ with $\tau_2$ counted from the boil, as in (3.170). The Enquiry prints $(212 - t_0)\,\tau_{\rm tot}/\tau_1 = 790$ with 20 minutes and calls it the heat of the steam."
- 1486, old: "(i) The 20 minutes are minutes of boiling, as in Black's trials (3.171): $158\times20/4 = 790$. (ii) The 20 minutes run from the start, so that 4 of them heat the water and 16 boil it away: $158\times16/4 = 632$, which is $790 - 158$"
- 1486, new: "(i) The 20 minutes are minutes of boiling, $\tau_2 = 20$ as in Black's trials (3.171): $L_s = 158\times20/4 = 790$, and the heat from the start is $158\times24/4 = 948$. (ii) The 20 minutes run from the start, $\tau_{\rm tot} = 20$, so that 4 of them heat the water and 16 boil it away: $L_s = 158\times16/4 = 632$, which is $790 - 158$; the 790 is then the heat from the start"
- Add the numbers 948 to `ep39_numbers.py` §A.

## 7. Non-blocking defects

- N1. Line 1767, (3.240): the display writes $140/(1-0.4994) = 279.63$; with the printed 0.4994 the quotient is 279.66. Write $r_c = 2.09/4.1855$ in the display: "$Z|_{r_c = 2.09/4.1855} = 140/(1 - 2.09/4.1855) = 279.63$".
- N2. Lines 1517 and 1530, Wilcke: the mean 72.194, sd 0.454 and SE 0.185 use the printed means. With the means of the typed columns (24.042, 17.925, 12.146, 10.683 for the tables 2:1, 3:1, 5:1, 6:1) the six units are 72.214, 72.125, 71.7, 71.5, 72.875, 74.777; mean 72.532, sd 1.199, SE 0.489. The 6:1 table moves the result most (7 × 10.683 = 74.78). (3.204) names the difference of the means and does not carry it to (3.203) and (3.216). Add to item 4 of (3.203): "With the means of the typed columns the mean of the six units is 72.532 (sd 1.199, SE 0.489); 72 lies 1.09 SE below it." Add the computation to `ep39_numbers.py` §B.
- N3. Line 1515, (3.203) item 2: the header says "pp. 95 to 100, page images", and note 39-12 says that this episode did not read the tables again on the page images (the rows are typed from the record). Write "typed from the record of the page images of pp. 95 to 98; pp. 99 to 101 read on the images".
- N4. Two rhetorical phrases (user rule on precise phrasing). Line 533: "which is far below the 32 degrees by which 90 is off the mean degree" becomes "which is $\tfrac1{64}$ of the 32 degrees by which 90 is off the mean degree". Line 2023, Solution 3.2 (b): "and far below the law by bulk, $\nu_c = 1$, which gives 122" becomes "and below the law by bulk, $\nu_c = 1$, which gives 122; 0.607 is 0.61 of 1".
- N5. Line 1660: "Four dates for the Wilcke paper stand in four documents". The text lists three date statements (1772 by Watt, 1772 by the title of the translation, 1771 by Robison) and one volume number that differs (35 against 34). Write "Three dates for the Wilcke paper stand in three documents (1772, 1772, 1771), and two volume numbers (34, 35)."
- N6. Line 1652: the first sentence counts 1757, 1758, 1759 (15, 14, 13 years to 1772). The next sentence counts "22 or 21 years" to 1780, from 1758 and 1759. State the convention: "Counted from the year in which the winter begins, 1757 or 1758: 15 or 14 years to 1772 and 23 or 22 years to 1780. Counted from the year in which it ends, 1758 or 1759: 14 or 13 and 22 or 21." Section 3.7 uses 22 and 23.
- N7. Line 1501: "Assumption (a) is the weakest: Cavendish's pan ... moves his Exp. 1 by 0.6 degree, and Wilcke's errors 'selten bis 2 Grade' are larger than that." The comparison shows that the vessel effect (0.6) is below the reading error (2), so it does not show that (a) is the weakest. Write: "Assumption (a) cannot be tested on Wilcke's data: his vessel is not described. For scale, Cavendish's pan of 4.5 ounces of water equivalent moves his Exp. 1 by 0.6 degree (3.210); Wilcke's reading errors, "selten bis 2 Grade", are 3 times that."
- N8. Line 1782: the conditional on the birth day is correct. If a source gives the day of Black's birth (reference works give 16 April 1728; this is from my memory, it is not in the record, and I did not check it), "in the seventy-first year of his age" would not fit age 70 at 26 November 1799. Add one clause when the day is sourced.
- N9. Irvine pp. 106 and 122: EVIDENCE.md (16202, 16205) holds both pages as OCR. The chapter reads them as IMG at 865 px (note 310-8, and (3.230), (3.231)). The only support is note 310-8. Add an EVIDENCE line for the new readings, or label the 865 px pages "IMG, low resolution".
- N10. Problems: seven problems for ten episodes. There is none on §3.3 (Bernoulli), §3.4 (Martine), §3.5 (Richmann's cooling law) or §3.6 (Black's weighings). One candidate, from the chapter's numbers: "Black's first weighing: 1 oz of magnesia loses 7/12 in the fire; find the loss in grains and the fraction against MgCO₃ (52.20 %)".
- N11. Add one script that greps `chapter03.md` for the numbers that the scripts assert (same as ch02 N2). B2 shows the case that a PASS does not catch: the script and the text use different procedures.
- N12. (3.209) uses the modern value 143.4 (0.904) and the table (3.218) uses 143.44 (0.903) for the same ratio 129.6/modern. Use one value (143.44 is 333.55/4.1855 × 9/5 = 143.445) in the text and in the table.

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten rows of the table "Results that the chapter proves" (lines 56-65): (3.1); (3.2) and (3.3); (3.4); (3.8); (3.20); (3.23) and (3.24); (3.43) and (3.44); (3.53) to (3.56); (3.71) to (3.73); (3.81) and (3.83). Each has a derivation or an account of the measurement in the book, so `r = 1`.

Gaps in the sample:
- (3.2), (3.3): 1, type (b): the symbol $c(h)$ at line 291, which the claim about the sentence of p. 827 uses and does not define (B1).
- The other nine: 0. I derived (3.9), (3.12), (3.202), (3.215), (3.230) and (3.237) again without the text and compared; none has a wrong step. For (3.43), (3.59) and (3.61) I relied on the saved SymPy and event-count scripts and on a recomputation of the numbers, not on a new derivation.

`g = 1/10 = 0.1`.

Over the whole chapter I count 4 gaps over about 130 derived results: B1 (type b), B2 (type g), B4 (type g) and B6 (type b); `g` ≈ 0.03. B3 is a wrong anchor of a date, B5 is a label.

Score: 3 (`r = 1`, `g = 0.1 <= 2`, not 4 because `g > 0`). After B1, the sample has `g = 0`, which is score 4.

Verdict for axis P: **FAIL**, until the 6 blocking defects are repaired.
- B1 and B6 are unstated definitions in a proof and in a measured finding.
- B2 and B4 are wrong printed numbers or values.
- B3 is a quotation joined without a mark, with a contradiction inside the chapter.
- B5 breaks design 3.6 rule 4.

What works:
- The two-layer form is applied with named gaps, and the model of Irvine is derived step by step. The gap at step 5 (a subtraction of two quantities in different units) is found by the chapter itself, and the printed numerator of p. 122 (1 or 9) is reported with its reading and not corrected.
- Every one of the 133 bold-labelled results has a status label; every measured finding has a row in N4 with a named method.
- Contradictory values are printed with source and kind and none is chosen: ten values of the heat of ice in one table, thirteen rows of values of the heat of steam in N3.
- The chapter finds faults in its own sources: the 13 : 1 row of Wilcke's p. 98, the printed means that do not close in 4 of 6 tables, Cavendish's mean 30.36 against the printed 30.1, the unit of Irvine's step 5, Cullen's age. The scripts catch each of these, and 536 code comments name the section of the script.
- Seven problems with solutions recomputed by `problems.py` and by me.

Blocking: 6. Non-blocking: 12.
