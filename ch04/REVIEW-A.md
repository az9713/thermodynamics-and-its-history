# Review A of chapter 4: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch04/chapter04.md`, about 1500 lines (commit 12a91e3). Line numbers are lines of this file.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `ch04/BRIEF.md` hard rules 1 to 12; `ch04/ASSEMBLY.md` (13 resolutions, open doubts). Form: `ch03/REVIEW-A.md`.

## 0. Method

- I read the whole chapter text from the head to Solution 4.10: the head (1-101), sections 4.1 to 4.11, N1 to N6, Not found, the 10 Problems and the 10 Solutions. I did not read the note definitions after line 1348 line by line. I searched them for the defects below.
- I recomputed with my own Python (`recheck4.py` in the scratchpad) or by hand: the saturation pressures and ratios against NIST (IAPWS Wagner-Pruss), Southern's formula and its second form, the eleven rows of the table of 4.6 with both means and standard deviations, the method (d) bounds of experiment I, the 20-ordinate sum of 4.5, the three engines of 4.7, the four densities of 4.8, the three rows of 4.10, the weekdays of 27 dates and the day counts of 4.9, and the numbers of Solutions 4.3, 4.4 and 4.9. For the rest I compared the text with the output of the saved scripts. I did not match every printed day count of 4.9 to its line myself. For those I rely on `ep49_numbers.py` (PASS) and on the weekday checks.
- I ran every script of `code/ch04/` that prints and writes nothing (section 4). I did not run `figures`-type scripts, and `assemble.py` I ran only without `--force`: it printed "differs from the file" and wrote nothing.
- I checked 10 records against EVIDENCE.md and LEDGER.md (section 5). I did not open any page image: no scan is on disk and I used no network. Every IMG label in this review is the chapter's own, so the claims that depend on an image rest on the writers' reports (the open doubt of ASSEMBLY.md).
- I wrote only this file. `git status` before and after the scripts showed only the files that were untracked before (ch05 to ch07 work, three jpg files). I did not touch `ch04/REVIEW-B.md`.

## 1. Results and proofs: verdicts

The list holds every group of results that has a defect, and the key results of the brief. Where I give a section and no equation range, I did not confirm a range of equation numbers. All other results are correct by the checks of section 3.

| Result | Line | Status label | Verdict | Evidence |
|---|---|---|---|---|
| Section 4.1, steam of one stroke | 102-184 | [derivation inside the model]; [measured finding] | Correct | 125 4/5 solid feet = 4.33 cylinder volumes; area 779.31 sq in. for the 31.5 in. bore (the page diameters of 4.7 are 31.5, 23.75, 17.5). |
| Section 4.2, Watt's tables ((4.30) to (4.34)) | 185-212 | [measured finding] | Correct; N6 on the slope 0.0179 | NIST ratios 0.919 to 0.982, mean 0.945; 1.8 per cent smallest gap. |
| (4.35) to (4.37), Southern's formula | 219-221 | [measured finding] | One wrong number, B1 | $\Theta^{5.14}/C_S$ is 29.700 at 212 °F, not 29.800. The printed $E$ is $e - 1/10$, so $e = E + 0.1 = 29.800$. |
| (4.36) printed table, p. 172 | 221 | [measured finding] | Correct | `ep42_numbers.py` §F: 21 of 22 rows agree to 0.005 inch; at 343.6 °F 237.574 against 237.60. NIST ratios of the four points 0.995, 0.976, 0.965, 0.946 (my values 0.9950, 0.9757, 0.9652, 0.9458). |
| (4.38) Robison, 35 to 80 in. | 213 | [measured finding] | Correct (rows from the images, not reopened) | Stated in the text. |
| Section 4.3, articles of 1769, Eyre | 238-305 | [comparison by this book] | Correct | EVIDENCE: Eyre, p. 200 and p. 203 agree. |
| Section 4.4, duty and Smeaton | 306-400 | [derivation inside the model]; [comparison] | Correct; N4 | 227/24 = 9.458 bushels an hour; 24 × 798/880 = 21.76 h = 21 h 46 min; "two minutes less" is the difference to 21 h 48 min (N4). |
| Section 4.5, (4.127) lower-bound theorem | 401-513 | [exact theorem with its conditions] | Correct | $f(c) = c(1+\ln(1/c))$: $f(1/4) = 0.5966$, $f(1/3) = 0.6995$, $f(1/2) = 0.8466$; the sum of the 20 ordinates is 11.572 (Watt's printed 15 ordinates sum to 11.568, mean 0.5784 against 0.5786); the midpoint mean is 0.5962. Layer 1 gaps are named; Layer 2 states its assumptions before use. |
| Section 4.6, heat of steam, up to (4.167) | 514-616 | [measured finding] | Correct; B2 on one sum | Means 945.10 and 949.907; sd 14.04 (eleven), 10.14 (nine); SE 4.23; the computed totals 1160.22, 1136.99, ..., 1134.05 (row 4: 1177.78 against the printed 1175.6, flagged). Method (d) sum is 1.886, printed 1.91 (B2). |
| (4.167) L + T = C_W | 603 | [comparison by this book] | Correct | 1124.39, 1156.77, 1182.72, 1209.51; rises 25.95 and 4.31; 25.95 − 4.31 = 21.64 from the rounded parts and 21.65 from the unrounded (N5). |
| Section 4.7, the horse, (4.204) | 617-701 | [comparison by this book] | Correct | $7A\,\ell N/33000$ with $k = 2$: 40.50, 20.20, 10.20 (ratios 1.0125, 1.0102, 1.0204); the largest is 2.04 per cent, "within 2.1 per cent" holds. |
| Section 4.8, volume of steam, (4.242), (4.245) | 702-765 | [comparison by this book] | Correct; N2 | $R_{hot}$ 1170.4, 585.6, 398.9 (text prints 398.8 at 747, 398.9 at 1196). 1728/131.27 = 13.164 and the other five Beighton and flask values agree. |
| Section 4.9, the suits, (4.260) to (4.267) | 766-832 | [derivation inside the model]; [comparison] | Correct; N7 | Weekdays: 22 June 1793 Saturday, 16 May 1795 Saturday, 16 Dec 1796 Friday, 25 Jan 1799 Friday (as printed). `ep49_numbers.py` agrees with `datetime` for each of its 12 entries (11 distinct dates). |
| Section 4.10, Southern's balance | 833-942 | [derivation inside the model]; [measured finding] | Correct | Table of three rows: the sums 1118.7, 1189.9, 1228.2 against the printed 1119, 1190, 1228; my corrected sums 1173.1, 1212.7, 1246.0 against the printed 1171, 1212, 1245 (differences of 2, 1 and 1, which depend on the additions of the frame; I checked these against ep410_numbers.py lines 98-99 and not against a page image); ratios of Southern to NIST 0.962, 0.938, 0.948 (my values 0.9626, 0.9383, 0.9482). |
| Section 4.11, indicator, (4.326b) | 943-1114 | [derivation inside the model]; [measured finding] | Correct; N3 | Divisor 42,000 = 4·33000/π = 42,016.9. Resonance gain, oil finding and the Farey example agree with `ep411_numbers.py` (94) and `ep411_sympy.py` (30). The sign statement of (4.326b) is open (N3). |
| Problems and Solutions 4.1 to 4.10 | 1300-1346 | | Correct | `problems.py` PASS. I recomputed Solutions 4.3, 4.4 and 4.9: 21 ln 7 = 40.86; 55991/83160 = 0.6733; 451 mod 7 = 3, so Monday + 3 days is Thursday; 2,365,948 − 2,365,832 = 116 days (29 April to 23 August 1765). N8. |

Layer 1 and Layer 2: every Layer 1 gap that I found is named at its step, with Layer 2 after it. No step of a main proof is left to a problem. The assumptions of the theorem (4.127) are stated before use.
Forbidden phrases ("it can be shown", "easy to see", "obviously", "clearly", "it is clear", "trivially", "straightforward", "left as an exercise", "see another book"): I searched the chapter and found none in the author's own sentences.
Status labels: every bold-labelled result that I read carries a bracketed label.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference in the author's words | (4) Uncertainty, method | N4 row | Verdict |
|---|---|---|---|---|---|---|
| Watt's tables (4.30) to (4.34) | yes | yes | yes | (b), (d) | yes | correct |
| Robison's table (4.30a), (4.38) | yes | yes | yes (words only) | (d) | yes | correct |
| Southern's formula (4.35) to (4.37) | yes | yes | yes | (d), (c) | yes | B1 |
| Southern's low table (p. 171) | yes | yes | yes | (b) 4.9 per cent at 52 °F, (d) | yes | correct |
| Heat of steam, 11 experiments (4.140) to (4.170) | yes | 11 rows | yes | (a), (b), (d) | yes | B2 |
| The vacuum experiment of 1783 | yes | yes | yes ("by no means satisfied") | (d), 6-grain sensitivity | yes | correct |
| Horse and three engines (4.204) | yes | yes | yes | (d) | yes | correct |
| Volume of steam (4.242), (4.245) | yes | yes | yes | (c), (d) | yes | correct |
| Southern's balance (4.280) to (4.320) | yes | 3 rows | yes | (a), (c), (d) | yes | correct |
| Indicator, resonance, oil (4.320) to (4.340) | yes | yes | yes | (d) | yes | correct |

Ruling: modern values (970.72, 1010.77, 1054.39, 959.86, 932.36, 914.51) stand on separate lines from the uncertainty with [assumption]. N1 notes a difference in the Btu convention.

## 3. Numbers recomputed from the printed data

About 260 printed numbers recomputed or traced to a script check. Examples, all agreeing: 4.33, 779.31; $E$-Southern at 212 °F 29.700, $e$ 29.800, second form 30.001; log10 94250e6 = 10.97428 and of 87344e6 = 10.94123; NIST ratios 0.995, 0.976, 0.965, 0.946; 0.962, 0.938, 0.948; 945.10, 949.907, 14.04, 4.23, 10.14; 1.886; 0.7044, 1.1513, 0.0306; 11.572, 0.5786, 0.5966, 0.6995, 0.8466, 0.5962; 40.50, 20.20, 10.20; 13.164, 12.941, 12.725, 391.5, 188.1, 125.7; the three rows of 4.10 (1118.7, 1189.9, 1228.2; 1173.1, 1212.7, 1246.0); 116 days; the weekdays of 27 dates.
Every printed number agrees with the recomputation, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 219 | "The formula gives 29.800 inches at 212 °F", with $E = \Theta^{5.14}/C_S$ | $\Theta^{5.14}/C_S$ = 29.700 at 212 °F; $E + 1/10$ = 29.800 | the definition $E = e - 1/10$ is two sentences before; the number is $e$, not $E$ (B1) |
| 570 | "the sum of the three, as an upper bound, is 1.91" | 0.7044 + 1.1513 + 0.0306 = 1.886 | `ep46_numbers.py` line 127 adds $t_m$ (0.05) and omits the third term (B2) |
| 747 | 398.8 | 398.9 (the script, and line 1196) | one digit (N2) |
| 603 | 21.65 | 21.64 from the printed 25.95 and 4.31 | rounding of unrounded inputs (N5) |

## 4. Scripts (run from `~\Downloads\my_history_book`, `python -X utf8`)

| Script | Result |
|---|---|
| `ep41_numbers.py` to `ep411_numbers.py` | PASS (48, 51, 47, 79, 68, 115, 41, 44, 64, 80, 94 checks) |
| `ep47_sympy.py`, `ep48_sympy.py`, `ep410_sympy.py`, `ep411_sympy.py` | PASS (`ep410_sympy` 16; `ep411_sympy` 30) |
| `units.py` | PASS (208) |
| `problems.py` | PASS |
| `symbol_scan.py` | PASS, 0 undeclared symbols |
| `xref_check.py` | PASS; 110 out-of-order numbers, which N5 of the brief allows |
| `assemble.py` (no `--force`) | "differs from the file ... PASS"; wrote nothing |
| Ten scripts of `code/ch04/step6-checks/` (power, steam, lives, patents) | PASS |
| `recheck4.py` (mine, in the scratchpad) | My own recomputation of section 3 |

A PASS does not catch B1 and B2. In B1 the script `ep42_numbers.py` line 183 adds the 0.1 inch inside `south()`, so it returns $e$, and the text calls that value $E$. In B2 the script sums a different set of terms (w, delta, $t_m$) than the text names (w, delta, $M_c$).

## 5. Records checked (EVIDENCE.md, LEDGER.md)

| Record | Claim of the chapter | Result |
|---|---|---|
| EVIDENCE 19677 (Southern p. 171, IMG) | "$E = e - 1/10$, $m = 94250{,}000000$", "5.14 LT - 10.97427" | Agrees with line 219. The record says 10.97428 against the print 10.97427, as the chapter does. B1: the record holds the definition, the chapter's number does not follow it. |
| EVIDENCE 19584 (Watt's note, experiment I) | 17,500 × 46.5 / 760 + 89.5 = 1159.5 | Agrees; the record flags "8,137,500" for 813,750 and the chapter reports it. |
| EVIDENCE 19618 and 19620 (the experiment of 1783) | 62800 − 101 + 980 = 63679; 589030.75; 1090.79; 1006.79 | Agrees (my values 1090.7977, 1006.79 at 146 °F). |
| EVIDENCE 19537 (R1 latent heat) | NIST 970.7; ratios 0.974, 0.989, 0.996 | Agrees with my 0.9741, 0.9890, 0.9959 for 970.4, and with 0.9738, 0.9890 for 970.72. N1. |
| EVIDENCE 19754 (Southern's second set) | weights 0.878, 0.857, 0.826 lb; sums 1119, 1190, 1228; latent 890, 920, 933; 1171, 1212, 1245; 942, 942, 950 | Agrees with 4.10. |
| EVIDENCE 20490 (the example of 1769, pp. 61-63) | "fifty-seven hundred parts"; one fourth of the steam; more than one half of the effect | Agrees; my sum of the printed 15 ordinates, 11.568, over 20 is 0.5784, which is above 0.57. |
| EVIDENCE 20447 and 20360 (Muirhead p. 7; 2 Oct. 1765) | diameter 32 in., stroke 5 1/5 ft, 125 4/5 solid feet, 1454 cubic feet a minute, 11 1/2 strokes | Agrees. The date 2 Oct. 1765 and 23 Aug. 1765 as the first trial agree. |
| EVIDENCE 20234 (Watt to Boulton, 27 Aug. 1784, letter 264) | "near 200 lbs" at 1½ miles an hour; 26,400 | Agrees; 200 × 1.5 × 5280 / 60 = 26,400; 0.8 of 33,000. |
| EVIDENCE 20528 (Eyre, p. 200 and p. 203) | the six articles; articles 4 and 5 "either very loosely described or not very accurately conceived" | Agrees. |
| EVIDENCE 20283 and 20286 (Chacewater, Long Benton) | 128 bushels in 24 h; 7.56 bushels an hour; 10.48 million | Agrees. |
| LEDGER T-W5 | date "15 Feb." | A misreading of 13 Feb. 1783 (ASSEMBLY open doubt). The chapter prints 13 Feb. 1783 (my day counts use it). |

Total: 11 records; 10 agree; 1 with the known LEDGER misreading, not repeated in the chapter.

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text. Line numbers are of commit 12a91e3.

**B1. Line 219: the number 29.800 is $e$, and the text calls it $E$ (gap type (g)).** The sentence defines $E = \Theta^{5.14}/C_S$ with $\Theta = t + 52$, after the quotation "$E = e - 1/10$". At 212 °F, $\Theta^{5.14}/C_S$ = 29.700 (recomputed: $264^{5.14}/(94250\times10^6)$ = 29.7004). The value 29.800 is $E + 1/10$, which is $e$. The script `ep42_numbers.py` line 183 adds the 0.1 inside `south()`. The next sentence, "So his atmosphere is 29.8 inches", is correct for $e$. The second form and the four points are values of $e$ and stay as they are (30.001 is $e$, from $E$ = 29.9006). Lines 1123 and 1148 define $E$ as $e - 1/10$ and need no change.
- Old: "The formula gives 29.800 inches at 212 °F <!-- code: code/ch04/ep42_numbers.py §F -->. So his atmosphere is 29.8 inches, the same as the unit of his four loads."
- New: "The formula gives $E = 29.700$ at 212 °F, so that the elasticity is $e = E + \tfrac1{10} = 29.800$ inches <!-- code: code/ch04/ep42_numbers.py §F -->. So his atmosphere is 29.8 inches, the same as the unit of his four loads."
- Old: "In the chapter's symbols, $\Theta = t + 52$ and $E = \Theta^{5.14}/C_S$ with $C_S = 94250\times10^{6}$."
- New: "In the chapter's symbols, $\Theta = t + 52$ and $E = \Theta^{5.14}/C_S$ with $C_S = 94250\times10^{6}$; the elasticity is $e = E + \tfrac1{10}$ and all comparisons below are made on $e$."
- Script, `ep42_numbers.py` §F, after the line `print("formula at 212 F: ...")`: add `check(close(south(212) - 0.1, 29.700, 5e-4), "(4.35) E = Theta^5.14/C_S is 29.700 at 212 F; e = E + 0.1 is 29.800")`.

**B2. Line 570: the sum of the three terms of method (d) is 1.886, not 1.91 (gap type (g)).** The three terms named in the sentence are 0.70 (half a grain in $w$), 1.15 (0.05 degree in $\delta$) and 0.03 (half a grain in $M_c$). Their sum is 0.7044 + 1.1513 + 0.0306 = 1.886. The value 1.91 is 0.7044 + 1.1513 + 0.05, where 0.05 is the bound of $t_m$, a term that the sentence does not name (`ep46_numbers.py` lines 120-128: `tot_d = bw + bd + btm`; `bQ` is computed and not added). The ratio is unchanged at the printed precision: 14.04/1.886 = 7.44, and 14.04/1.9056 = 7.37; both give "7.4". The same 1.91 stands twice in the line.
- Old: "the sum of the three, as an upper bound, is 1.91 <!-- code: code/ch04/ep46_numbers.py §B -->"
- New: "the sum of the three, as an upper bound, is 1.89 <!-- code: code/ch04/ep46_numbers.py §B -->"
- Old: "The bound of method (d) is 1.91 degrees and the standard deviation of the eleven is 14.04, which is 7.4 times larger"
- New: "The bound of method (d) is 1.89 degrees and the standard deviation of the eleven is 14.04, which is 7.4 times larger"
- Script, `ep46_numbers.py` lines 127-129: replace `tot_d = bw + bd + btm` by `tot_d = bw + bd + bQ`; change the check to `close(tot_d, 1.8863, 5e-4)`, the message to "1.89 degrees", and `close(sd / tot_d, 7.37, 0.01)` to `close(sd / tot_d, 7.44, 0.01)`.
- Option, if the author wants $t_m$ in the bound: write "the sum of the four terms (the three above and 0.05 degree for $t_m$) is 1.94, and the ratio is 7.2". The first fix is the smaller change.

## 7. Non-blocking defects

- N1. Btu convention. The chapter uses 970.72 (the WebBook Btu, about thermochemical) for 212 °F; chapter 3 uses 970.4 (IT Btu), and EVIDENCE 19537 uses 970.7. The ratios differ in the third digit (945.3/970.72 = 0.974; 945.3/970.4 = 0.974; 922/970.72 = 0.950 and 922/970.4 = 0.950; 960/970.72 = 0.989 and 960/970.4 = 0.989; 965.3/970.72 = 0.994 and 965.3/970.4 = 0.995). State one convention in one sentence in 4.6 ("modern values are in the Btu of the WebBook; chapter 3 uses the IT Btu; the ratios differ by at most 0.001").
- N2. Line 747 prints 398.8 for the NIST ratio at 295 °F. Line 1196 and the scripts (`ep48_numbers.py` line 129, `units.py` line 557) print 398.9. Write 398.9 at 747. Also, `ep44_numbers.py` B12 message says 1.745 for the check of 1.7445 (ASSEMBLY open doubt); write 1.7445 in the message.
- N3. Line 1062, (4.326b): "the right-end mean is high by $1/(2n)$ of the range" has no sign condition. `ep411_sympy.py` S5c proves it for $y = s$, an increasing line. For a decreasing curve, as the chapter's own, the right-end mean is low. Write: "the right-end mean is high by $1/(2n)$ of the range for an increasing line, and low by the same amount for a decreasing one".
- N4. Line 324: "two minutes less". 21 h 46 min against the printed 21 h 48 min is 2 minutes, and the printed value is the larger. Write "two minutes less than the printed 21 h 48 min".
- N5. Line 603: "the difference, 21.65": 25.95 − 4.31 = 21.64. The script uses unrounded values. Write "21.64 from the rounded rises, 21.65 from the unrounded ones", or print 21.64.
- N6. Line 209: "the mean slope of 0.0179 per °F". The endpoint slope $\ln(82/30)/59.5$ is 0.0169 per °F, and the table mean over rows is the number that `ep42_numbers.py` §B uses (its check passes with a tolerance of 0.0005). Say "the mean of the local slopes over the 36 rows", so that a reader does not check it against the endpoint value.
- N7. Line 790: "each of the 12 dates". `ep49_numbers.py` §A holds 12 entries, and 25 Jan 1799 stands twice (King's Bench and Watt to Boulton). There are 11 distinct dates. Write "each of the 12 entries (11 distinct dates)".
- N8. Problems: 10 problems for 11 sections. The problems and the sections do not match one to one: I found no problem on 4.2, 4.3 or 4.6. One candidate from the chapter's numbers: "Southern's formula: give $E$ and $e$ at 212 °F, and the ratio of $e$ to the NIST pressure 29.949 inches (0.995)".
- N9. N4 row for (4.204) prints "1.2, 1.0, 2.0" per cent. 40.50/40 is 1.25 per cent, which rounds half-up to 1.3. Write "1.25, 1.0, 2.0" or "1.3, 1.0, 2.0". Lines 665 and 696 say "within 2.1 per cent", the largest being 2.04, which is correct.
- N10. LEDGER T-W5 says "15 Feb." for 13 Feb. 1783; correct the ledger row (the chapter is right).
- N11. Add one script that greps `chapter04.md` for the numbers that the scripts assert (the same as ch02 N2 and ch03 N11). B1 and B2 are two cases where a PASS did not catch a text that differs from the script in the meaning of a symbol (B1) or in the set of terms (B2).

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten numbered results with a derivation or an account of the measurement, in the order of the chapter: (4.1) steam of one stroke; (4.30) the pressure tables; (4.35) to (4.37) Southern's formula; section 4.4 duty; (4.127) the lower-bound theorem; section 4.6 the heat of steam; (4.204) the horse; (4.242) the volume of steam; (4.260) to (4.267) the suits; section 4.10 Southern's balance. Each has a derivation or an account of the measurement in the book, so `r = 1`.

Gaps in the sample:
- (4.35) to (4.37): 1, type (g): the value 29.800 is given for $E$ (B1).
- Section 4.6: 1, type (g): the sum 1.91 does not equal the three terms named (B2).
- The other eight: 0. I derived (4.127), the 20-ordinate sum, the suits' weekday formula and the 4.10 balance again without the text and compared. For section 4.11 and section 4.8 I relied on the saved SymPy scripts and on a recomputation of the numbers.

`g = 2/10 = 0.2`. Over the whole chapter I count 2 gaps over about 120 derived results, `g` about 0.02. Both gaps are one-line number repairs, and neither changes a conclusion: B1 leaves the atmosphere at 29.8 inches, and B2 leaves the ratio at 7.4.

Score: 3 (`r = 1`, `g = 0.2 <= 2`, not 4 because `g > 0`). After B1 and B2, the sample has `g = 0`, which is score 4.

Verdict for axis P: **FAIL**, until the 2 blocking defects are repaired.
- B1 is a wrong printed value for a symbol defined in the same paragraph.
- B2 is a wrong printed sum, with the script summing a different set of terms.

What works:
- The two-layer form is applied with named gaps. The lower-bound theorem (4.127) states its assumptions, proves the bound, and checks it against the 20-ordinate sum and a midpoint rule.
- Every bold-labelled result that I read has a status label, and every measured finding has a row in N4 with a named method.
- Contradictory values are printed with source and kind: the two means 945.3 and 945.10, the 949.9 without two rows, the two conventions $R_{hot}$ and $R_{cold}$, the two horses of 1784 and of 1814-1818 with no document that links them.
- The chapter finds faults in its sources: the printed mean 2.55 for 2.653 at 112 °F (p. 171), "8,137,500" for 813,750, row 4 of the table (1177.78 against 1175.6), the date of the suit's anchor. The scripts catch each.
- The method (d) bounds are computed and used: the standard deviation 14.04 is 7.4 times the bound of the printing, and the argument that the causes are in the apparatus follows from it.

Blocking: 2. Non-blocking: 11.
