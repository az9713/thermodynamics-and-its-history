# Chapter 19, Stage V reviewer V-A: axis P (proof completeness) and the numbers

Reviewer: V-A. File reviewed: `ch19/chapter19.md` (sections 19.1 to 19.10, the notation blocks N1 to N6, Not found, Problems 19.1 to 19.10, Solutions, and all 98 notes 190-1 to 1910-9; 2166 lines by the Read tool, about 92,000 words, 14 figures). Date of review: 2026-12-14.

**Score on axis P: 3. Verdict: REVISE (four cheap blocking fixes, then PASS). Blocking defects: 4 (B1 to B4). Non-blocking items: 14 (N1 to N14).**

The score rests on the sample in section 8: r = 10/10 = 1.0 (no derived result in the sample is wrong) and g = 0.5 unnamed gaps per derived result (5 gaps in 10 results). Every number I recomputed agrees with the text or with a flag that the text itself raises, with three exceptions: two computed numbers that are wrong in the last digits (B4) and one day count that is given to a number that has only a month (B1). Three of the four blocking defects are proof-bookkeeping defects. None changes a conclusion of the chapter.

## 0. Method

1. I read the whole chapter in slices of at most 150 lines, from line 1 to the last note (line 2166). Line numbers in this review are the Read-tool line numbers of `chapter19.md` (blank lines count). I read every Layer 2 proof in full, not by spot reads.
2. I reran the 16 scripts that write nothing (section 4), with `python -X utf8 -I` from ROOT. I did not run `assemble.py`, `add_links.py`, `add_figures.py`, `break_wide.py`, `build_html.py` or `figures.py`. I started no server. `git status` shows no change under `ch19/` or `code/ch19/` (the untracked files outside ch19 are not mine).
3. I recomputed the key numbers with my own scripts, kept in the scratch folder `~/AppData/Local/Temp/claude/s/021052466072/scratchpad/` (`num1.py` to `num6.py`, `win.py`, `days.py`, `marks.py`) and not in ROOT. They cover: Rankine 1854 (0.288 against ln 1.32 and what it carries into), the art. 47 engine, Rankine 1851 and Pambour (112,004, 390,430, p. 198 table, Old Ford), Hirn's seven cases with both coefficients, the two engines of the *Manual* from the pressure formula of art. 206 (my own solver for the saturation curve, not the chapter's code), the sensitivity tests, (19.511), (19.560), Table IV, all Clausius percentage columns, and a regex over the chapter for every weekday (204 "Weekday D Month YYYY" strings, 33 distinct dates, 0 wrong) plus more than 40 day counts.
4. I did not view page images. The IMG readings that the chapter reports are not re-checked here (see "What I did not do"). Task 4 (marks) is done on the text and the notes only.
5. I changed no file except this one. I did not commit.

## 1. Results and proofs: verdicts

| Item | Where | My check | Verdict |
|---|---|---|---|
| Pambour (A), (B), (1) from (D), (V), (W), (U), (E), (P) | 19.1, lines 104 to 129 | the six steps of the proof of (19.1) and the six of (19.2)-(19.3) re-derived; admission work P'al', the brace, the check l' = l giving P' = R | agrees; one premise used and not named (N4) |
| Rankine (50), the brace (19.5) | 19.1, lines 135 to 149 | P1V1(1/(1-s) - s/(1-s) x s^(1-1/s)) with sigma = 6/7 gives 7 and 6 and the exponent -1/6 | agrees |
| Rankine p. 183 example: s = 7.877, 63,234, 4,744, 111,996 against 112,004, the chain to 5,865,781.25, 1/15.24 | 19.1, lines 155 to 159 | s = 7.87705; V1(1-c)s = 65.886; 72 x 65.886 = 4,743.8; gross effect 111,996.35 (s = 7.877) and 111,996.25 (s exact); 107,260 x 62.5 x 7/8 = 5,865,781.25; (6,277,560 - 5,865,781.25)/6,277,560 = 1/15.245 | agrees (flag stands) |
| Pambour p. 198 table, 3 lines | 19.1, line 167 | u.E. = ar' x v' within 0.2 per cent (v' rounding 0.7, 0.4, 0.2 per cent); u.HP 128.44, 162.33, 176.34; per lb coal 631,666, 798,340, 867,258; per ft of water 4,572,255, 5,778,706, 6,277,562 | agrees |
| Old Ford: 89.92, 6.257, 0.772, 27,143.4, 390,422 against 390,430, 4.63 per cent | 19.1, line 177 | all agree; 2,442,870/0.772 = 3,164,339 (text 3,164,365) | **B4** |
| Efficiency of the closed cycle of art. 43, (19.125) to (19.142), five premises, "mutatis mutandis" gap | 19.3 | steps re-derived; the gap on Proposition III for an aggregate is named | agrees |
| 0.2424 = 100/412.5, duty 171,484.75 and 171,501.9, difference 17.15 | 19.3, lines 408 to 411 | 0.2424 x 707,445.36 = 171,484.755; exact 171,501.905; difference 17.150 (text 17.1) | agrees (N3) |
| 0.288 against ln 1.32 = 0.27763: V_D 49.07, V_C, ratio 32.25, n = 0.177, 0.2189, 0.0235; with ln: 47.31, 256.26, 32.02, 0.183, 0.2243, 0.0182 | 19.3, lines 420 to 434 | 402.624/1398 = 0.28800; V_D = 49.073 and 47.307; V_C = 258.030 (text 258.04) and 256.264; 32.24 and 32.02; n = 0.1771 and 0.1827; ADE 13,980 and 18,509.6; 0.2189 and 0.22425 to 0.22427; 0.2424 and 171,484.75 do not use the factor | agrees, except 258.04 (B4) and the rounding of 0.2243 (N7) |
| Sign of v2' - V_C, (19.147) to (19.149); 523.5 degrees | 19.3, lines 447 to 454 | proved from L = a - b(tau - kappa) and ln x < x - 1; the b terms cancel; 796 - 272.5 = 523.5; 1,106,122/412.5 = 2681.5 | agrees |
| n, "one-sixth" | 19.3, line 458 | 55.46/313.544 = 0.1769; 49.072/313.56 = 0.1565; 47.31/313.56 = 0.1509 | agrees |
| Area ADE (19.152), efficiency (19.153) by 7 steps | 19.3, lines 472 to 480 | re-derived; ADE = K_L{(t1-t2) - (t2-k) ln}; step 7 proof of ln x > (x-1)/x | agrees |
| Art. 47 engine: 2,825.5 against 2,818, 68,600.8, 48,251, 119,669, 0.1413, 1/46.9 | 19.3, lines 493 to 497 | ALH = 1409 x (40 - 372.5 ln(412.5/372.5)) = 2,825.48; ABGL = 68,600.76; V_G - v = 24.5809; rectangle 48,253.8 (48,250.5 with 1963 x 24.58); exact total 119,680.1; 119,669/847,245 = 0.141245; 122,221/119,669 - 1 = 0.02133 = 1/46.9 | agrees (N2) |
| Art. 48 coal: 2.335 against 2.34, the table of p. 171 | 19.3, lines 499 to 509 | 1,980,000/847,800 = 2.3355; each effect = efficiency x 6e6 | agrees |
| Weekdays and 1445 days, 4 Feb 1850 to 19 Jan 1854 | 19.3, lines 462 and 515 | 1445 days = 3.956 years; both weekdays right | agrees |
| Hirn's seven cases: q0 with 0.5, q0 as written, q1, the 38.08 against 58.08 and 21.5 against 21.15 flags | 19.4, lines 568 to 633 | all 7 q0 with 0.5 within 0.009 of print (1C 0.491 off); 2B, 3A, 3B with 0.44 are 1.809, 1.138, 1.275 low; with 0.45 1.508, 0.948, 1.063 low; q1 of 1A 187.934 (print 187.82), of 3A 106.736 (print 106.81); 3A with i = 8.67 and 9: 21.23 and 23.15; 1C data 57.59; the 5 and 3 rows of (19.188) | agrees |
| (19.200), shares of Delta q, the 13.3 to 19.2 per cent | 19.4, line 634 | 0.06 pi S = 1.90, 2.26, 1.31, 1.80, 1.14, 1.28; shares 4.7, 5.6, 4.3, 5.6, 5.3, 5.7; q-deficit shares 17.7, 15.0, 13.3, 19.2, 15.0, 16.8, 14.8 | agrees |
| F/Delta q table (19.190), 0.64 to 0.74 | 19.4, lines 650 to 660 | 278.9, 279.4, 295.4, 285.2, 270.8, 314.0, 298.9; 193.7 and 319.1 with the other values; 270.8/424 = 0.639, 314.0/424 = 0.741 | agrees |
| Hirn m1 = 0.85182 against 0.85165; common log 0.756; rounding 0.000073, 0.000079, 0.000083, 0.000235 | 19.4, lines 679 to 685 | natural log gives 0.85182; log10 gives 0.75598; the three sensitivities and their sum re-derived by partial derivatives; (VII) in Hirn's indices re-derived | agrees |
| Clausius (I) and (II), (III) and (IV) by Green, (VII), (IX) | 19.5, lines 740 to 783 | (19.263) steps; (VII) from (13) to (15); the work of expansion | (19.265) is proved by a program only (**B2**); the rest agrees |
| Pambour's laws in Clausius's letters, (19.302) to (19.320) | 19.6, lines 934 to 964 | W1, W2, W3, W4 and the sum re-derived; the b terms add to -v'(1-eps)b | agrees |
| (19.321), maximum of the work at the smallest V | 19.6, line 970 | derivative -(1-eps)(b+p0) correct; the lower bound on V is not stated | **B3** |
| Clausius tables: 6.74, 5.19, 6.74, 5.84, 4.68, 3.12, 1.01, -1.69, -5.10; 6.85, 5.12, 5.33, 5.02, 4.72, 4.37; crossing 0.84; 3.37, 1.62, 17.4; 1.485; 0.495 and 0.660; 1.032 and 0.992 | 19.6, lines 1072 to 1153 | every percentage, ratio and difference recomputed from the printed columns; the differences of the recomputed column from the print (+1, -5, -1, -4, -6, +4, -6, -3, +2; -16.5, +1.7, -25.0, -56.5) re-added; 10 of 13 within 6 | agrees (N11) |
| 16000 and 15200 from (XII) with B = 21232, b = 3020, p0 = 10333 | 19.6, line 1068 | W = 21232 - 0.3883 x 13,353 - 41.33 = 16,005.6 (eps = 0, l = 1) and 15,201.1 (eps = 0.05, l = 1.053) | agrees (from the book's own constants; I did not check the constants against a page) |
| 133,33 against 134,33 | 19.6, lines 1087 to 1091 | 11,960 is the work of the table at t2 = 134,33; the text derives the series 133.01, 134.43, 134.32, 134.33, 134.33; the error is one digit | agrees (the series depends on the typed table; PASS of `ep196`) |
| Hirn's report of 1857, 19.7 | 19.7 | the days 571, 697, 110, 807, 3; the table of means 399 etc. (read as marked); the reading of 0.70 and 0.75 | agrees |
| Rankine's dates and the Institution of Engineers, 19.8 | 19.8 | the days 541, 180, 56, 98, 154, 14, 540, 33, 526 | agrees |
| Art. 244 theorem: five gaps (19.497); Layer 2 (19.498): Steps 1 to 4, the existence of phi, (19.499) | 19.9, lines 1511 to 1560 | Steps 1 to 4 correct under P1 to P3; Step 5 is a limit argument whose order estimates are not worked out | agrees (N5) |
| Perfect gas and steam as a gas: gamma = 1.3038, 1/(gamma-1) = 3.29, 4.29, 0.767, 0.233 | 19.9, line 1557 | K_p = 366.7, R = 42141/493.2 = 85.44, K_v = 281.26 | agrees |
| Bound for any closed cycle (19.509) | 19.9, lines 1578 to 1595 | logic correct; Step 3 needs Delta > 0; the closing paragraph says less than the proof shows | agrees (N6) |
| Table IV, four rows, formula of art. 206 | 19.9, lines 1616 to 1627 | P 414.3, 987.5, 2116.2, 4151.5; L 6429, 14194, 28308, 51907; D 0.00819, 0.01855, 0.03796, 0.07147; log 144 = 2.15836 | agrees |
| Liquefied fraction (19.511): Steps 1 to 3, slope (a - J tau1)/(tau1 H1'), 0.0857, grid | 19.9, lines 1639 to 1653 | derivative re-derived; 1 - x = 0.08573; the grid for tau1 = 600 to 1300 stays in [0, 1] | agrees |
| Art. 287 from the general equation (19.556), Steps 1 to 4 | 19.10, lines 1700 to 1718 | Step 4 cancellation re-derived: total = J(tau2 - tau4) + H2' + integral v dp | agrees |
| (19.542): 745,752.7; 59 and 60; 966.08; a/J = 1437.24 | 19.10, line 1722 | all agree | agrees |
| (19.543): ln 1.122 = 0.11511 and 0.11499; p_m/p_1 at r = 2, 4, 5: 0.8392, 0.5820, 0.5062 | 19.10, lines 1724 to 1726 and 1751 | proof of the mean pressure re-derived; 34 x 0.5062 = 17.21 | agrees |
| Admiral: v2, p2, U', h at both ends, 13.03 against 13.10 | 19.10, lines 1730 to 1745 | my own solver for tau1, tau2 from art. 206 and the volume law gives 50.353 / 74.288; 7.3746 / 4.8763; 109,576 / 117,364; 906,649 / 925,374; 15.112 / 10.971 (all equal to the "recomputed" column); the percentages 0.04, 0.15, 0.02, 0.04, 0.03; 13.025; 0.53 per cent; 7.1; efficiencies 0.121, 0.127, 0.123; coal 2.97: 16.1e6, 5.42e6, 0.0667 | agrees |
| Admiral heat rejected, 797,437, 808,340, 15,830, 10,865, 0.384 | 19.10, line 1749 | all exact; mean 13,347.4 (text 13,347) | agrees |
| Thetis: v2 64.44 / 58.68, U1-U2 170,084 / 162,162, v2(p2-p3) 22,016 / 19,155, U' 192,100 / 181,316, 21.46, h 975,060 / 968,139; 21.46 against 21.6; 2.30 against 2.37 and 2.27 | 19.10, lines 1755 to 1771 | all agree; 21.15 against 21.00, +0.15, 0.71 per cent, 3.3 | agrees (N8) |
| Sensitivities, shift of 0.3 psi, rounding range 20.67 to 22.29 | 19.10, lines 1743 and 1771 | +0.25 psi in p1: +0.142, +0.109 (Admiral), +0.055, +0.061 (Thetis); 1 per cent in r: -0.117, -0.100, -0.182, -0.190; p1 + 0.3 gives v2 = 64.270 and 58.517; range 20.674 to 22.292 | agrees |
| (19.560): 876.2, 1.135, 80.66, 44.81, 0.24 per cent | 19.10, line 1798 | tau dphi = (-b - H'/tau + J) dtau re-derived; Q = (a/J) ln - (tau1 - tau2); 876.17, 1.1349, 80.658, 44.810, 0.245 | agrees |
| 432/424 = 1.0189, 424/423.55 = 1.0011, 432/423.55 = 1.0200 | 19.10, line 1791 | all agree | agrees |
| Weekdays | whole chapter | 204 strings, 33 distinct dates, 0 wrong; the weekday mentions without a full date (lines 44, 83, 239, 306, 1203, 1305, 1311, 1383, 1389, 1403, 1421, 1430, 1507) also checked by hand and right | agrees |
| Day counts | whole chapter and Solutions | more than 40 independent counts, all agree (441, 773, 179, 45, 224, 541, 544, 83, 80, 624, 2296, 2072, 461, 330, 791, 14,492, 367, 571, 697, 807, 110, 3, 161, 27, 53, 107, 33, 541, 180, 56, 98, 154, 14, 526, 540, 2041, 4113, 3322, 780, 1221, 1445, 7, 3, 80) | agrees; 791 is misapplied (B1) |
| Solutions 19.1 to 19.10 | end matter | (c), (d) values recomputed: 3,875,969; 163.84; 2.92148; 0.2776; 0.14124; 423; 0.0023610; 0.2364; 1.485; 2066.6; 0.14835; 493.15; 673.15 (text 673.2); 461.15 (text 461.2); 0.582; 0.839; 13.025 | agrees |

## 2. The known items

1. **Rankine's 0.288 (19.129).** The table is correct and the chapter's reading is right: the factor sits in V_D, V_C, 32.25, 0.177, 0.2189 and 0.0235, and not in 0.2424 or 171,484.75. I confirm all six carried values (section 1). One computed entry is 0.01 too high (258.04, B4) and one rounding depends on the numerator used (N7). No change to the argument.
2. **Rankine's 2,818 against 2,825.5 and 119,669 (19.132).** The area ALH recomputes to 2,825.48; the print has 2,818. The chapter says so. The text's two statements of the total (119,680 and the sum of its own three areas, 119,677.3) differ by 2.7 (N2).
3. **112,004 against 111,996 and 390,430 against 390,422.** Both stand as flags. 111,996.35 and 111,996.25 by my own computation; 2,442,870/6.257 = 390,421.9. No cause is decided in the text, and I found none.
4. **The three condenser rows of Clausius (the flag at line 1147).** The differences are as stated. I cannot recompute them without the typed table of g, which the chapter says is a typed copy (note 196-5). `ep196` PASS covers it.
5. **133,33 against 134,33.** The reasoning in the chapter is complete. The series 133.01, 134.43, 134.32, 134.33 is repeated by `ep196` and depends on the typed table.
6. **Hirn's coefficient 0.5 against 0.44, and the cases 1C and 3A.** The chapter is correct and complete: with 0.5 six of the seven q0 agree to 0.009 and 1C does not (0.491); with the expressions as written five rows differ and with 0.5 three rows differ. The statement that a finding resting on 0.44 is "revised there" (N3 of the notation) is true: the earlier reading is retracted in 19.4.
7. **The Thetis 21.46 against 21.6 and p2 - p3.** I reproduce 21.459, 2.373 and 2.267 from my own solver. The printed 2.30 at both ends is exact (21,286/64.27 = 331.2 pounds on the square foot). The chapter gives no cause and I found none.
8. **The Admiral 13.03 against 13.10.** Correct. 13.025 is the mean of the printed 15.1 and 10.95; the print rounds it to 13.03.
9. **1445 days.** Correct (1445 days, 3.956 years).

## 3. Measured findings: what is missing in each

| Finding | What is missing |
|---|---|
| Old Ford load 9.663 against 9.235 | the first source (Wicksteed 1841) was not found; the chapter says so. One trial of one engine. The speed difference 0.09 per cent is stated |
| Admiral 13.03 against 13.10; Thetis 21.15 against 21.00 | the source of the observed numbers is not named on pp. 405 to 407; the chapter says so; the limit 0.5 psi is the print's own and is not independent of the author who calculated |
| Hirn's seven cases | no uncertainty is printed; the chapter shows that the coefficient doubt (4 to 6 per cent of Delta q) is of the size of the spread that Hirn reads as agreement. Complete |
| Clausius 14990 and 14450 against 16000 and 15200 | numbers of a computation, not of a measurement; the chapter says so |
| Hirn's Woolf engine, 0.81 and 0.685 against 0.759 atmosphere | no year, no repeat, no uncertainty; the chapter says so |
| The speed ratios 1.275 and 1.70 of Pambour (p. 546) | neither the engine nor the page of Pambour is named; the chapter says so |

## 4. Scripts (rerun, nothing written)

| Script | Result |
|---|---|
| `code/ch19/units.py` | PASS (224 checks, 0 failures) |
| `code/ch19/ep191_pambour.py` | PASS (121 checks; flags 112,004 against 111,996.2; p. 182 entry for c; 390,430 against 390,422; p. 200 trial E +0.085 against +0.080) |
| `code/ch19/ep192_patents.py` | PASS (26) |
| `code/ch19/ep193_rankine_cycle.py` | PASS (116) |
| `code/ch19/ep194_hirn.py` | PASS (110) |
| `code/ch19/ep195_clausius_cycle.py` | PASS (prints computed values W' 37239, 55672, 67192 at 110, 150, 180; N(T2) table) |
| `code/ch19/ep196_pambour_numbers.py` | PASS (130) |
| `code/ch19/ep197_hirn_report.py` | PASS (52) |
| `code/ch19/ep198_glasgow_dates.py` | PASS (28) |
| `code/ch19/ep199_manual.py` | PASS (48) |
| `code/ch19/ep1910_engines.py` | PASS (70) |
| `code/ch19/xref_check.py` | PASS (59 numbers out of order, all listed in N5 of the chapter) |
| `code/ch19/symbol_scan.py` | PASS (0 undeclared uses) |
| `code/ch19/problems.py` | PASS (80 checks) |
| `code/ch19/check_links.py` | PASS (78 (item, page) links checked against archive.org) |
| `code/ch19/render_check.py` | PASS |

All 16 PASS, exit code 0 (check_links ran in the background, about 5 minutes). Cautions: (a) `ep193_rankine_cycle.py` line 102 passes the label "258.04" with tolerance 0.01 against a true value of 258.030, and `ep191_pambour.py` line 199 carries the wrong label "3,164,365" with tolerance 100 against a true 3,164,339; the scripts cannot see these two errors (B4). (b) No script checks that the lower bound on V in (19.321) exists (B3). (c) The PASS of `ep195` covers the symbolic integration of (19.265) but the text does not show the derivation (B2).

## 5. Page images compared

None. I did not open an image.

## 6. Blocking defects

**B1. Section 19.5, lines 859 and 874: a day count of 791 and 330 days is given to a number of the *Annalen* that has only a month.**
Line 859 says "The number of the *Annalen* with the footnote is of March 1856, which is $791$ days after the reading and $330$ days after the reading of Hirn's memoir." The 791 and 330 are counts to Thursday 20 March 1856, the date of the letter of Clausius that chapter 18 reads (lines 550, 736). The number has a month only (note 195-2, type H, and line 713 says "the book gives it a month and not a day"). The counts for any day of March 1856 are 772 to 802 days and 311 to 341 days (computed).
Exact fix:
1. Line 859: replace "The number of the *Annalen* with the footnote is of March 1856, which is $791$ days after the reading and $330$ days after the reading of Hirn's memoir." with "The number of the *Annalen* with the footnote is of March 1856 (the month is type H, and the number has no day). Thursday 20 March 1856, the day of the letter of Clausius that chapter 18 reads, is $791$ days after the reading and $330$ days after the reading of Hirn's memoir; a day anywhere in March 1856 gives $772$ to $802$ days and $311$ to $341$ days."
2. Line 874: replace "the dates of the reading of Rankine's paper and of the number; $791$ and $330$ days; no verdict on who was first" with "the dates of the reading of Rankine's paper and of the letter of 20 March 1856; $791$ and $330$ days to that letter (the number has a month only); no verdict on who was first".

**B2. Section 19.5, line 781, (19.265): the work of expansion is derived "with the symbolic integrator" and not by a visible proof.**
The step from $p\,dv=d(mup)-mu\,(dp/dT)\,dT$ to (19.265) is the only step of the proof of the work of the engine that rests on a program. It has a two-line proof from the page's own (14), which the text states at line 777.
Exact fix: in line 781 replace "The book integrates this term with (19.264b) from $T_1$ to $T_2$, with the symbolic integrator, and finds that" with:
"By the page's (14), $d(mr)-\dfrac{mr}{T}\,dT+Mc\,dT=0$, so $\dfrac{mr}{T}\,dT=d(mr)+Mc\,dT$ and $\displaystyle\int_{T_1}^{T_2}mu\,\frac{dp}{dT}\,dT=\frac1A\bigl[m_2r_2-m_1r_1+Mc\,(T_2-T_1)\bigr]$. Since $W_2=\int p\,dv=\bigl[mup\bigr]_1^2-\int mu\,\dfrac{dp}{dT}\,dT$, one finds that"
(the display (19.265) and the words "equals the expression that the page prints as (IX)" then follow unchanged). The premises are those named at line 777 (P1, P2, P3) and (VI) of line 781. The program check stays as a second check.

**B3. Section 19.6, line 970, (19.321): the conclusion "the work is largest when V is as small as possible" does not name the premise that fixes the smallest V.**
The text says that the term with $V$ has a negative sign, that "the smallest value ... never quite" is the case of equal pressure, and that the derivative is $-(1-\varepsilon)(b+p_0)$. The derivative holds only with $e$, $\varepsilon$, $p_0$, $p_1$ and $l$ held fixed. The bound on $V$ comes from (19.303a) and from the print's statement quoted at line 930 (p. 516) that the pressure in the cylinder is below the boiler pressure; the proof does not say so.
Exact fix: at the end of line 970 replace "which is negative as long as $b+p_0$ is positive." with "which is negative as long as $b+p_0$ is positive, with $e$, $\varepsilon$, $p_0$, $p_1$ and $l$ held fixed (premise P5). The range of $V$ comes from (19.303a): the pressure at the end of the admission is $p_2=B/(eV)-b$, and the print says (p. 516, quoted before (19.303)) that it is below the boiler pressure (premise P6: $p_2\le p_1$). So $V\ge B/\bigl(e\,(b+p_1)\bigr)$, the work is a decreasing function of $V$ on this range, and its largest value is at $V=B/\bigl(e\,(b+p_1)\bigr)$, where $p_2=p_1$. That is the case of the print's words 'derselbe Druck $p_1$'. It is a limit that an engine does not reach."

**B4. Two computed numbers are wrong in the last digits (and the same labels are in two scripts).**
1. Line 177: "$2{,}442{,}870/0.772=3{,}164{,}365$" is wrong. $2{,}442{,}870/0.772=3{,}164{,}339.4$. Replace "$3{,}164{,}365$" with "$3{,}164{,}339$". The statement "(printed 3,164,300, which is within the rounding of $S$)" stays true. Also correct the label "this book 3,164,365" in `code/ch19/ep191_pambour.py` line 199.
2. Line 428, the table of (19.129), column "With the printed $402.624$ (computed)", row $V_C$: "$258.04$" is wrong. $0.017+(402.624+1715.019)/8.2075=258.030$. Replace "$258.04$" with "$258.03$". The ratio $32.24$ in the next row stays ($258.03/8.004=32.238$). Correct the label "258.04" in `code/ch19/ep193_rankine_cycle.py` line 102 (the tolerance 0.01 hid it; use 0.005).

## 7. Non-blocking items

**N1. Line 596.** "(the figures in the last four columns are computed)": the table that follows has three computed columns ("$q_0$ with 0.5", "$q_0$ with the number written", "$q_1$ from the data") and two printed columns. Fix: replace "(the figures in the last four columns are computed)" with "(the figures in the columns 'with $0.5$', 'with the number written' and '$q_1$ from the data' are computed; the two columns 'Printed' are as printed)".

**N2. Line 495, the total of the art. 47 engine.** The text gives $1963.06\times24.58=48{,}251$ and then "the total is $119{,}680$". The sum of the three areas of the text, $68{,}600.8+48{,}251+2{,}825.5$, is $119{,}677.3$. The total $119{,}680.1$ uses the unrounded $V_G-v=24.5809$. Fix: replace "and the rectangle is $1963.06\times24.58=48{,}251$, against $48{,}250$" with "and the rectangle is $1963.06\times24.5809=48{,}253.8$ (with the volume to four digits; $48{,}251$ with $24.58$), against $48{,}250$". Then "the total is $119{,}680$" is $68{,}600.8+48{,}253.8+2{,}825.5=119{,}680.1$. The test "$0.1413$ is consistent with about $119{,}680$" is then exact: the rounding band of $0.1413$ is $119{,}677$ to $119{,}762$.

**N3. Line 411.** "it is $17.1$ foot-pounds": $171{,}501.905-171{,}484.755=17.150$. Fix: replace "$17.1$ foot-pounds" with "$17.15$ foot-pounds".

**N4. Lines 116, 123, 127, proof of (19.2).** (a) Line 116 says "the book does not add any [premise]"; line 123 adds the reading (P) of R. (b) Step (ii) of the proof of (19.2) takes the volume $a(l'+c)$ of steam at $P'$ for every stroke. That needs a premise: the clearance is filled with fresh steam at $P'$ in every stroke and none of the steam of the previous stroke stays. It is not named. Fix: in line 116 replace "and the book does not add any." with "and the book adds only the reading (P) below and the premise (C)." Add after line 123: "- **(C)** The clearance volume is filled with steam from the boiler at the pressure $P'$ in every stroke, and no steam of the previous stroke stays in it; so each stroke uses the volume $a(l'+c)$ of steam at $P'$. The print counts the steam of a stroke in this way; this book names the premise." In step (ii) of line 127 write "(by (C), each stroke fills ...)" in place of "Each stroke fills".

**N5. Line 1541, (19.498) Step 5.** The step is a limit argument. The two end regions "of order $\delta\tau^2$" and the strip estimate need the regularity premise P5, and the orders are stated and not worked out. Fix: replace "Step 5. This is the equation (19.499)." with "Step 5 (a sketch: the order estimates are stated and are not worked out; the numerical case of (19.505) checks the result). This is the equation (19.499)." If the book wants a full step, add: "each end region lies between the vertical line through $A_1$ and the adiabatic, and has base at most $C_1\delta\tau$ and height at most $C_2\delta\tau$, where $C_1$, $C_2$ bound the slopes of the adiabatic and of $\partial p/\partial\tau$ on the region (P5)".

**N6. Lines 1587 to 1595, (19.509).** (a) Step 3 divides by $H_1$ and uses $\Delta$ without stating $\Delta>0$ (a cycle with $\Delta=0$ takes in no heat and has no efficiency). Add to line 1587: "(premise P5: $\Delta>0$)". (b) The closing paragraph says that the proof "does not prove that no engine, reversible or not, with any substance, exceeds this bound", while the Consequence (line 1665) says "for any fluid". The proof covers each reversible cycle of one substance for which $dH=\tau\,d\phi$ holds with $\tau$ the temperature of the gas thermometer. Fix line 1595: replace "It does not prove that no engine, reversible or not, with any substance, exceeds this bound." with "It proves the bound for each reversible cycle of one substance whose heat obeys $dH=\tau\,d\phi$ (P1). It does not prove that two reversible engines of different substances between the same two temperatures have the same efficiency, and it does not treat an irreversible engine."

**N7. Lines 432 and 482, the efficiency $0.2243$ with the logarithm.** The value depends on the numerator. With $ABCD=(100/412.5)L_1=171{,}501.9$ it is $0.22427$ (0.2243, loss $0.0182$). With the printed $171{,}484.75$ it is $0.22425$, which rounds to $0.2242$ (loss $0.0181$ with $0.2424$). Fix in the table row of line 432: replace "$0.2243$" with "$0.2243$ (see below)" and at line 482 after "(19.153) gives $0.2243$" add "(with $ABCD=171{,}501.9$; with the printed $171{,}484.75$ the quotient is $0.22425$)".

**N8. Lines 1771 and 1812.** "$0.35$ per cent below the recomputed value at the bottom and $0.43$ per cent above it at the top": relative to the recomputed value the top number is $792/181{,}316=0.437$, that is $0.44$; relative to the print it is $0.43$. The bottom number is $663/192{,}100=0.345$ (of the recomputed value). Fix: at line 1771 replace "$0.43$ per cent above it" with "$0.44$ per cent above it"; at line 1812 replace "$0.35$ to $0.43$ per cent" with "$0.35$ to $0.44$ per cent".

**N9. Line 1922 (Problems) against the machine-text and type H dates.** The preface says "The data are the authors' printed values unless a problem states other values". Problem 19.2 (c) and (d) use 2 and 5 December 1854 (type H, from the numbering) and 23 February 1855 (OCR only, note 192-3); Problem 19.4 (a) uses 25 April 1855 (type H, note 194-1); Problem 19.8 (a) to (d) use 7 November 1855 and 10 December 1855 (machine text only), 1 May 1857 and 14 April 1858 (machine text only). Line 1397 says the day 10 December 1855 is not used "for any argument". Fix: replace "The data are the authors' printed values unless a problem states other values;" with "The data are the authors' printed values, except the dates of Problems 19.2 (c) and (d), 19.4 (a) and 19.8 (a) to (d), which are type H or machine text only (notes 192-3, 192-4, 194-1, 198-2 to 198-4) and are cases for computation;".

**N10. Note 191-5 (line 1987).** Line 153 says that p. 183 is read "(IMG)" and the numbers 112,004, 4,744 and 6,277,560 are quoted from it. Note 191-5 lists p. 182 only as IMG. Fix: replace "the table of notation (IMG; the entry for $c$ is printed $c/(l'+c)$) and the data of the example (31.)" with "the table of notation (IMG; the entry for $c$ is printed $c/(l'+c)$), the data of the example (31.) and the lines of p. 183 (112,004, 4,744 and 6,277,560; IMG)".

**N11. Line 1138.** "which are within $11$ of the print": the differences are 7, 8, 9 and 10, and line 1182 says "RECOMPUTED to $10$". Fix: replace "within $11$ of the print" with "within $10$ of the print".

**N12. Line 1858 (N3 of the notation), units.** The list "J = 1398 (Rankine 1854) against 1389.6 (the *Manual*, Centigrade) against 423,55 kgm (Clausius) against 424 ... against 432" mixes feet and metres. $423.55$ metres is $423.55/0.3048=1389.6$ feet, so the number of Clausius is the number of the *Manual* in another unit, and the conflict is 1398 against 1389.6 (0.6 per cent) and, in metres, 424 against 423.55 against 432. Fix: replace "against 423,55 kgm (Clausius)" with "against 423,55 kgm (Clausius; the same quantity as 1389.6 in metres, $423.55/0.3048=1389.6$)".

**N13. Line 1749 ((19.559)), the mean 13,347.** The mean of the printed 15,830 and 10,865 is 13,347.5 (my solver, with the unrounded quotients 15,830.01 and 10,864.78: 13,347.4). The text gives 13,347 as the print's number. Fix: replace "mean $13{,}347$" with "mean $13{,}347$ (the quotients give $13{,}347.4$)". Also line 1761, the Thetis table, cell "$19{,}154$": my solver gives $19{,}155$ (19,154.9 before rounding). Fix: replace "$19{,}154$" with "$19{,}155$" if the book rounds half up everywhere.

**N14. Line 1887 (N5 of the notation, table of blocks).** The row for section 19.10 gives "Numbers used 19.1 to 19.150", which is wrong: the numbers used by section 19.10 are 19.541 to 19.560. Fix: replace "| 19.10 | Glasgow, Colmar, 1859 to 1865 | 19.541 to 19.600 | 19.1 to 19.150 |" with "| 19.10 | Glasgow, Colmar, 1859 to 1865 | 19.541 to 19.600 | 19.541 to 19.560 |".

## 8. Overall axis P

Sample of 10 derived results, each re-derived by hand:

| # | Result | Agrees (r) | Unnamed gaps (g) |
|---|---|---|---|
| 1 | (19.1) to (19.3), Pambour's equation | yes | 1 (N4, clearance premise) |
| 2 | (19.147) to (19.149), sign of v2' - V_C | yes | 0 |
| 3 | (19.152), (19.153), efficiency of art. 46 | yes | 0 |
| 4 | (19.263), (III) and (IV) by Green | yes | 0 (P4 named) |
| 5 | (19.264), (19.265), (VII) and the work of expansion | yes | 1 (B2, program only) |
| 6 | (19.320), (19.321), maximum of the work | statement correct | 1 (B3) |
| 7 | (19.498), existence of phi and (19.499) | yes | 1 (N5) |
| 8 | (19.509), bound for any closed cycle | yes | 1 (N6) |
| 9 | (19.511), liquefied fraction and threshold | yes | 0 |
| 10 | (19.556), art. 287 from the general equation | yes | 0 |

r = 10/10 = 1.0. g = 5/10 = 0.5 per result. Two of the five gaps are blocking (B2, B3). The two other blocking items are a day count misapplied to a month (B1) and two wrong last digits (B4). The chapter names its own gaps well (Gap 1 to Gap 6 in each section, P1 and following), so I count the named gaps as honest and not as defects. After the four fixes the score is 4 and the verdict is PASS.

Task 4 (printed numbers and page images): of the numbers that the text calls printed or PRINTED, every one that rests on machine text only carries an OCR, "machine text only" or type H mark in its own paragraph or in its note. I found no number called printed that rests on machine text only without a mark. The marked items, all consistent between text and notes: patent No. 401 and the 23 February 1855 index entry (OCR, lines 278 and 287, note 192-3); the Hirn 1858 p. 26 numbers (OCR, line 636, note 194-2); *Annalen* pages 445 to 447, 450, 451, 455 to 458, 464, 465, 472 and 521 to 527, 530 to 534, 537, 544, 556 to 558 (not read on the image, notes 195-1, 196-1); the typed table of g (rows 57 to 200 not compared, note 196-5); Hirn 1858 pp. 127 to 129, 143 to 145 (note 197-1); the Institution volume preface, contents, p. 114 and the office-bearers (note 198-1); the dates 7 November 1855, 10 December 1855, 29 August 1855, 1 May 1857 and 14 April 1858 (machine text, notes 198-2 to 198-4 and line 1203); the *Manual* pp. 231, 396, 400 to 403, art. 272, art. 278 (not read, notes 199-10, 1910-1, 1910-3). Two places where the mark does not reach the use: N9 (the Problems use type H and machine-text dates under the preface that says "printed values") and N10 (p. 183 IMG is stated in the text but not in note 191-5).

## What I did not do

1. I did not open any page image. Every IMG mark of the chapter is taken from the chapter.
2. I did not recompute the Clausius work values 14990, 14450, 31080, 50460 and the 15 rows of work from the typed table of g (the typed table is a copy, note 196-5), nor the steam tables of 19.6; I recomputed every percentage, ratio, difference and the Pambour column from the printed columns, and (XII) for 16000 and 15200 from the book's constants. For the Clausius work values I rely on `ep196_pambour_numbers.py` (130 checks) and `ep195_clausius_cycle.py`.
3. I did not recompute the 0.0502 against 0.0520 in all 15 rows of the table of p. 159 (I recomputed the row at 140 degrees: 0.416/8.004 = 0.0520). I rely on `ep193_rankine_cycle.py` for the 14 other rows.
4. I did not recompute the table of p. 200 of the *Trans. RSE* 20 (five rows) nor the three flagged cells; I rely on `ep191_pambour.py` §H.
5. I did not recompute the 11289, 23239, 35919 and 49390 of the table of p. 463 (Clausius) or the 18,673 of the work of evaporation; they depend on the typed table of 19.6. I rely on `ep195`.
6. I did not check the 98 notes one by one for link targets; `check_links.py` (78 links) and my read of the notes cover that. I did not read `ch19/ASSEMBLY.md` beyond the flags quoted in `AGENT-REPORTS.md`.
7. I did not review the 14 figures or the figure sources, nor the HTML.

## Report

Blocking defects: 4 (B1 day count given to a month, B2 (19.265) proved by a program only, B3 (19.321) maximum without its bound on V, B4 two wrong computed numbers: 3,164,365 and 258.04). Non-blocking items: 14 (N1 to N14). Scripts: 16 of 16 PASS (units 224, ep191 121, ep192 26, ep193 116, ep194 110, ep195, ep196 130, ep197 52, ep198 28, ep199 48, ep1910 70, xref_check, symbol_scan, problems 80, check_links 78 links, render_check). Weekdays: 204 stated, 0 wrong. Day counts: 45 independent, all right. Score 3, REVISE; after B1 to B4 the score is 4, PASS. Worst three: B3 (a general claim whose range is not stated), B2 (the work of the engine depends on a program run, not on a visible proof), B1 (a precise day count for a number that has only a month).
