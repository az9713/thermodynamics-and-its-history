# Chapter 18, Stage V reviewer V-A: axis P (proof completeness) and the numbers

Reviewer: V-A. File reviewed: `ch18/chapter18.md` (sections 18.1 to 18.10, the notation blocks N1 to N6, Not found, Problems 18.1 to 18.10, Solutions, and all notes 180-1 to 1810-9; 2005 lines by the Read tool). Date of review: 2026-12-13.

**Score on axis P: 3. Verdict: REVISE (two cheap blocking fixes, then PASS). Blocking defects: 2 (B1, B2). Non-blocking items: 12 (N1 to N12).**

The score rests on the sample in section 8: r = 10/10 = 1.0 (no derived result in the sample is wrong) and g = 0.5 unnamed gaps per derived result (5 gaps in 10 results). Every number I recomputed agrees with the text or with a flag that the text itself raises. The two blocking defects are proof-bookkeeping defects, not wrong numbers.

## 0. Method

1. I read the whole chapter in slices of at most 150 lines, from line 1 to the last note (line 2005). Line numbers in this review are the Read-tool line numbers of `chapter18.md` (blank lines count).
2. I reran every script that writes nothing (section 4), with `python -X utf8 -I` from ROOT. `git status` did not change. I did not run `assemble.py`, `add_links.py`, `add_figures.py`, `break_wide.py` or `build_html.py`. I started no server.
3. I recomputed the key numbers with my own script `recheck.py`, kept in the scratch folder `~/AppData/Local/Temp/claude/s/021052466072/scratchpad/` and not in ROOT. It extracts every "Weekday D Month YYYY" of the chapter with a regex (207 found, 0 wrong) and recomputes the day counts, K and J, the p. 337 reduced formula, .0474 against .0479, G, the two Earth ages, the scale values, the dissipation numbers and the Solutions. I also did by hand the algebra of every proof of section 1 below.
4. I did not view page images. The IMG readings that the chapter reports are not re-checked here (see "What I did not do").
5. I changed no file except this one. I did not commit.

## 1. Results and proofs: verdicts

| Item | Where | My check | Verdict |
|---|---|---|---|
| Mayer's hypothesis as a condition on mu, (18.12); the missing 1/J of eq. (10) | 18.1, lines 100 to 200 | the six steps of (18.14) and the sign rule re-derived; eq. (10) without 1/J gives the wrong units and (12) holds only with it; the flag is correct | agrees |
| Test of (18.9): 4.54 degrees (4.58 for K = .238), heating at 100 deg 6.87 against printed 5.2 | 18.1, lines 209 to 219 | 26221/(1390 x .24) = 78.60; (1390/273)/4.967 - 1 = .02508; x ln 10 gives 4.539; K = .238 gives 4.577; at 100 deg (1390/273)/3.833 - 1.36630 = -.03794, gives -6.87 (a heating); 1388.9 and 1399.3 differ by 10.4 = 2.2 x 4.63 | agrees |
| R = (T+a)/(S+a), .277, 144.6, (18.63) to (18.65a) | 18.2 | R = (T+a)/(S+a) with a = 1/E = 272.851 gives R = .7318 and 1 - R = .2682 for S = 100 and T = 0 (Problem 18.2(c)); the harmonic form T_f + a = sum c / sum(c/(t+a)) follows from the first printed form by one line | agrees |
| Harmonic against geometric mean, (18.66), (18.67) | 18.2, lines 295 to 305 | x1 = 1, x2 = 4: harmonic 2 x 4/5 = 1.6 (T_f = 0.6), geometric 2 (T_f = 1); effects 1.8 and 1.0 Jc, ratio 1.8; a = 273.7, parts at 0 and 100: T_f 42.27 and 46.12, effects 15.46 and 7.76, ratio 1.99; identity pq - (2pq/(p+q))^2 = pq(p-q)^2/(p+q)^2 holds | agrees |
| Engine condition for n parts (G5), line 299 | 18.2 | stated, not proved | **B2** |
| Plug formula (18.185) and derivation from P1 to P3 | 18.4, line 462 | w = H(1+Et) ln(P/P'), dw/dt = HE ln(P/P'); J/mu = 1/E + t + JK delta/(EH ln(P/P')) | agrees |
| K = .238 and J = 1390 of p. 359 | 18.4, line 462 | quoted as printed ("1390 for J; .238 for K"); 772 x 1.8 = 1389.6; 1390/300 = 4.633; 1416/1390 = 1.0187 | agrees |
| Table of p. 349, mean 289.68 against 289.33 | 18.4, lines 468 to 470 | the eight printed values sum to 2317.45, mean 289.681; the eight sum-rule values sum to 2314.613, mean 289.327; row differences -0.629, -0.533, -0.365, -0.283, -0.538, -0.541 | agrees |
| p. 337 reduced formula 7.35, 7.04, 4.53 against printed 8.27, 8.07, 4.96 | 18.4 | 3 P0V0 a C/(K_p (T + C)^2) x 100/14.7 with P0V0 = 17116, a = 1.9, C = 274, K_p = 300.7 gives 7.35, 7.04, 4.53 at T = 12.844, 19.077, 91.516; ratios printed/recomputed 1.125, 1.146, 1.095 (not one constant factor, so no single unit change explains the flag) | agrees (flag stands) |
| .0474 against .0479 | 18.4 | 3.586/74.938 = .047853 | agrees (flag stands) |
| Rankine: kappa list, 1.265/(T + 272.5), 274.6 - 2.1 = 272.5, F values | 18.5 | mean of the eight kappa 1.981; 1.265/372.5 and the fractions 1/294.5, 1/334; 300 x 1.265 - 272.5 = 107.0; (18.255) to (18.257) re-derived | agrees |
| Chain of n - 1 engines, (18.305), the print's "n - 2" | 18.6, lines 808 to 820 | S_j recursion re-derived; engine count n - 1 is right; the print's minus sign without a product sign is read as the only reading that gives the next line | agrees (N1) |
| Sign of W in eq. (2), (18.307) | 18.6, line 830 | with H counted as taken in and W as the work spent on the system, the 40/30 engine gives W = -10 and W + J sum H = 0; the sentence "both signs reversed" is wrong as written | agrees (N2) |
| Scale of 1848 against 1854, (18.313), Table II | 18.6, lines 894 to 904 | at 273 and 373 against 273.7 and 373.7 the reading moves by at most 0.056 at t = 230 (195.860 against 195.804); Table II less the formula: -0.586 at 50, +1.553 at 150, +4.300 at 200, +6.545 at 230; degrees 0.8524 and 1.1638; 4.967/3.833 = 1.2958 against 373.7/273.7 = 1.3654, 5.1 per cent lower | agrees |
| Theta formula values | Problem 18.6 | theta(50) = 53.886, theta(200) = 176.101, theta(100) = 100.000 | agrees |
| Clausius 1854, Grundsatz proof (Layer 1 and 2), chain (18.375) to (18.379), (18.364) | 18.7, lines 984 to 1044 | five items checked; P4 only gives rational multiples (N4) | agrees |
| Second proof of N = 0 and the N >= 0 theorem, Lemma L | 18.7, lines 1076 to 1141 | logic is correct (q_i = T_0 Q_i/T_i; W_total = -T_0 S/A; S < 0 gives heat from K_0 to a warmer K_h); premises P5, P6, P7 are used and not named | **B1** |
| (18.367) from (II), (13) to (13a) | 18.7, lines 1107 to 1115 | T(Q_vt - Q_tv) = Q_v T' re-derived; division by T' named as P13 | agrees |
| Clausius (14) from (13a), line 1121 | 18.7 | Q_v = A T (dp/dt)/T' and Q_v = C dp/dt give T'/T = A/C only if dp/dt is not 0; the book infers the form of Clapeyron's equation from (18.384), which is circular and is half-named | agrees (N3) |
| Complete differential, Layer 2 (Green) | 18.7, line 1123 | correct under P10, P11, P12 | agrees |
| 17 April 1851 to 1 May 1854: 1110 days | 18.8 | 3 years + 14 days = 1110 | agrees |
| (18.428) both directions; letters 1855 to 1856 | 18.8 | re-derived | agrees |
| Dissipation of 1862: Layer 2 of N = 0, ages 98 and 200 million years, G sweep | 18.9 | t = (V/G)^2/(pi kappa): V = 7000, G = 1/50, kappa = 400 gives 97.48 million; V = 10000 gives 198.94 million; for t = 2e7 yr, G = 1/22.65 (text 1/22.6); 141 against 137.7 is 2.40 per cent | agrees |
| (18.542) to (18.550), Layer 2 of the complete differential | 18.10, lines 1572 to 1661 | P1 to P3, items 1 to 3 correct; (18.549) N = S - S0 - integral re-derived; (18.550) needs one unnamed premise (N10) | agrees (N10) |
| C = c + AR, (18.547) to (18.548) | 18.10, line 1637 | dU = c dT, p dv = R dT - (RT/p) dp, so dQ = (c + AR) dT - AR (T/p) dp; dS = c dT/T + AR dv/v; test value 3/2 ln 2 + ln 3 = 2.138 | agrees (derived by the book; print not read) |
| Sign relation (18.543) and (18.545) | 18.10, lines 1574 to 1578 | (-dQ_in + dH)/T + dZ = 0 gives dQ_in/T = dH/T + dZ | agrees |
| Weekdays | whole chapter | 207 stated weekdays, 0 wrong | agrees |
| Day counts | whole chapter and Solutions | 13 independent counts (1110, 126, 362, 3081, 120, 85, 882, 1183, 608, 1898, 293, 285, 422) all agree; the other counts are covered by the chapter scripts (PASS) | agrees |

## 2. The known items

1. **The engine condition for n parts (line 299, G5).** The sentence "For n parts the same steps hold ... The book proves this for two parts only" is a claim without proof. It is a result a reader can verify in three lines, so it must be proved or removed. See B2.
2. **Harmonic against geometric mean.** The chapter is correct and complete. The two means differ by the spread of x and not by a, as line 303 says. The flag is stated, the premises (Q1) to (Q3) are named, and the conclusion ("the print's T_f cannot be the final temperature of the process the print describes") follows from (18.66). No change.
3. **Clausius (14) from (13a).** The algebra is correct. The chapter names the gap ("the print does not write Clapeyron's equation on pp. 502 to 503") but says that the book "infers that form from (18.384)". That makes (14) a restatement and not a derivation. See N3.
4. **The sign of W in (2) and C = c + AR.** W: the book states that the print gives no sign and chooses one, which is honest; the one-sentence alternative is wrong (N2). C = c + AR: derived correctly from named premises (dU = c dT, pv = RT, first law), and the text says the print's page was not read. No change.

## 3. Measured findings: what is missing in each

| Finding | What is missing |
|---|---|
| Table of p. 349 (289.68, 273.68) | the cause of the 0.35 difference between the printed mean and the sum rule is not found (the chapter says so); I found none by recomputation: rows III to VIII are off by -0.283 to -0.629 |
| p. 337 formula | the unit reading that gives 8.27, 8.07, 4.96 is not found; the ratios are 1.125, 1.146, 1.095, so a single unit factor does not explain them |
| (18.9), 4.4 and 5.2 degrees | K, J, E, p0v0 are the book's inputs; the 4.4 is reproduced to 3 per cent (4.54), the 5.2 is not (6.87); the chapter says so |
| Earth ages 98 and 200 million years | the 20 and 400 million limits of the print are not reproduced by any input (flag 14.29 of `units.py`); the chapter says so |
| Gradient 1/141 (1862) | recomputed 1/137.7 (2.4 per cent); stated |

## 4. Scripts (rerun, nothing written)

| Script | Result |
|---|---|
| `code/ch18/units.py` | PASS (705 checks; FLAGS 2.15, 3.8, 5.4, 7.6, 8.7, 9.5, 14.14, 14.29 printed, all stated in the chapter) |
| `code/ch18/ep181_partV.py` | PASS (55) |
| `code/ch18/ep182_dissipation.py` | PASS (38) |
| `code/ch18/ep183_supplement.py` | PASS (81) |
| `code/ch18/ep184_plug.py` | PASS (165; 3 flags, stated) |
| `code/ch18/ep185_rankine.py` | PASS (266) |
| `code/ch18/ep186_thomson.py` | PASS (270) |
| `code/ch18/ep187_clausius.py` | PASS (1429) |
| `code/ch18/ep188_letters.py` | PASS (35) |
| `code/ch18/ep189_clausius.py` | PASS (57) |
| `code/ch18/ep1810_entropy.py` | PASS (27) |
| `xref_check.py` | PASS |
| `symbol_scan.py` | PASS |
| `problems.py` | PASS |
| `render_check.py` | PASS |

All 15 PASS, exit code 0. One caution: PASS of `ep182_dissipation.py` covers only the two-part engine condition; no script covers the n-part claim of line 299.

## 5. Page images compared

None. I did not open an image.

## 6. Blocking defects

**B1. Section 18.7, "Layer 2: a second proof of N = 0" (lines 1076, 1081, 1097, 1137, 1141): premises P5, P6 and P7 are used and not named.**
Lemma L (line 1081) uses (18.376), (18.364) and (18.379). (18.376) rests on P6. (18.364) rests on P5, P6 and P7 (lines 1034 to 1036). The proof lists as premises only P1, P2, P4, P8 and P9 (lines 1076, 1097, 1137, 1141). So the claim "a proof that does not use the division into two parts" is true, but the proof is not independent of P7, which is the premise that the print does not state. The rule of the chapter is that a premise is named where it is used.
Exact fix (Python, UTF-8):
1. Line 1076: replace "P4 (scaling), and the following two." with "P4 (scaling), P5, P6 and P7 of the value of a transformation (they enter through Lemma L), and the following two."
2. Line 1081, in the proof of Lemma L: replace "Equation (18.376) with (18.364) and (18.379) reads" with "Equation (18.376) (from P6) with (18.364) (from P5, P6 and P7) and (18.379) (the definition of T) reads".
3. Line 1097: replace "[derivation from P1, P2, P4, P8, P9; second proof by this book]" with "[derivation from P1, P2, P4 to P9; second proof by this book]".
4. Line 1137: replace "It uses premises P1, P2, P4, P8 and P9 of section 6." with "It uses premises P1, P2 and P4 to P9 of section 6."
5. Line 1141: replace "[derivation by this book from P1, P2, P4, P8, P9]" with "[derivation by this book from P1, P2, P4 to P9]".
Alternative (longer): prove Lemma L from P1, P2, P4 only, by composing two reversible two-reservoir cycles to show that the ratio Q_c/Q_h is a function g(T_c, T_h) with g(a, c) = g(a, b) g(b, c). Do not choose this unless the book wants a proof that avoids P7.

**B2. Section 18.2, line 299 (and the Consequence, line 315): the n-part engine condition is stated without proof.**
The text says "For n parts the same steps hold ... The book proves this for two parts only". A statement that the same steps hold is a claim, and the chapter's standard is that every step of a proof is worked out. The proof is short.
Exact fix: replace the last sentence of line 299 ("The book proves this for two parts only, and states ... (gap G5).") with:
"**Proof for n parts.** Let the parts have the capacities c_k and x_k = t_k + a. (i) One small step: an engine takes dq from part i, rejects r dq into part j with x_j < x_i, and by (Q3) r >= x_j/x_i, as in (18.66)(i). The other parts do not change. (ii) c_i dx_i = -dq and c_j dx_j = r dq. (iii) d(sum_k c_k ln x_k) = -dq/x_i + r dq/x_j = dq (r/x_j - 1/x_i) >= dq (1/x_i - 1/x_i) = 0, with equality if and only if r = x_j/x_i. Conduction between i and j is the case r = 1 and adds dq (1/x_j - 1/x_i) > 0. (iv) So sum c_k ln x_k does not decrease in any process of this kind. (v) At the end all parts have the temperature X, and (sum c_k) ln X >= sum c_k ln x_k, that is X >= G with G the weighted geometric mean prod x_k^(c_k/sum c). (vi) By (Q2), W = J (sum c_k x_k - (sum c_k) X) <= J (sum c_k x_k - (sum c_k) G), with equality only for perfect engines. The bound is shown for every n. That it is reached needs a process of perfect engines that ends in one temperature (premise Q4); the book shows it for n = 2 only (§G of the program)."
Then in line 315 replace "and the n-part engine condition is stated and not proved (G5)" with "and the existence of a perfect process for n > 2 parts is not shown (G5)". Add a check to `ep182_dissipation.py` for n = 3 (symbolic step (iii)) if the book wants code behind the new proof; I did not write it.

## 7. Non-blocking items

**N1. Line 812 (section 18.6, §101 Item 4).** "since the heat drawn at one temperature is taken in and at the other given out" assumes that B and H_n have opposite signs. That is part of the form of Law II, not a proved fact. Fix: replace by "and, by P1, the heats drawn at the two temperatures have opposite signs (one is taken in, the other given out),".

**N2. Line 830 (sign of W).** The sentence "Reading W as the work that the system does gives the same equation with both signs reversed" is wrong: with W' = -W and H counted as taken in, the equation reads -W' + J sum H = 0, which reverses the sign of W only. Both signs reverse only if H is also counted as given out. Fix: replace by "Reading W' = -W as the work that the system does gives -W' + J sum H = 0; if the heat is counted as given out, H' = -H, the equation reads W' + J sum H' = 0."

**N3. Line 1121 (Clausius (14) from (13a)).** Two fixes. (a) Say plainly: "The book takes (14) as printed. The form Q_v = C dp/dt is not independent evidence, because the book inferred it from (18.384)." (b) Name the premise P14: dp/dt is not 0 at the state used, because (14) follows from Q_v = C dp/dt and (13a) only by division by dp/dt.

**N4. Line 992 (P4, scaling).** "by repeating it n times and by running a part of it" gives rational multiples of Q only. Fix: add "; for a real multiple, the heat Q_1/Q is a continuous function of the size, by the continuity of the working gas, and the rational multiples are dense".

**N5. Lines 68 and 1744 against lines 476 and 1909.** The table row and N3 mark "eq. (30), p. 358" as OCR. Line 476 says "On p. 358 (IMG)" and note 184-2 lists p. 358 among the pages read on the image. The marks conflict. Fix: decide from the scan; if p. 358 was read on the image, delete "OCR" at lines 68 and 1744; if not, delete "(IMG)" at line 476 and delete "358" from the list of image pages in note 184-2.

**N6. Section 18.10, pages 385 to 389 and 391 to 397 (lines 1584, 1617, 1633 to 1653; notes 1810-1 to 1810-6).** The chapter quotes these pages as printed (p. 387 complete-differential sentence, p. 388 definition of Y, p. 389 S = Y + Z, equations (61) to (67), (70), (71), p. 396). Note 1810-1 marks the whole article IMG. Note 1810-3 lists leaves 0 to 7 (pp. 353 to 360) as IMG and says the pages between "were read as OCR text for the section marks". Notes 1810-2, 1810-5 and 1810-6 add p. 390 and pp. 398 to 400 as IMG. No note says which of pp. 385 to 389 and 391 to 397 were read on the image. Fix: add to note 1810-3 one sentence: "The pages 385 to 389 and 391 to 397 were read on the image / were read in the OCR text only" (whichever is true), and mark the quotations of those pages the same way.

**N7. Line 1676.** The quotation of p. 400 has two translations: line 1674 (with the printed text) and line 1676, a second translation with a stray `1")`. Fix: delete line 1676, or keep one translation.

**N8. Line 1685 (Clausius 1866, pp. 32 and 33).** The last paragraph is quoted with only the footnote of p. 33 marked IMG. Note 1810-7 says pp. 29 to 32 are OCR. The quoted paragraph starts on p. 32. Fix: write "(p. 32 OCR, p. 33 IMG)" after the quotation. Same for note 1810-9: it lists "pp. 29, 100 and 102" and the text cites only pp. 29 and 102; delete "100" or add the passage.

**N9. Line 1712.** "On p. 385, at the end of the section on special bodies" conflicts in wording with line 1633, where "Section 15 (pp. 391 to 394) computes U and S for special bodies" and with line 1645, where section 14 opens on p. 385. Fix: replace "the section on special bodies" with "section 13" (if the print's section that ends on p. 385 is the 13th) or with "the part on the equations (55) and (56)".

**N10. Lines 1657 to 1661 ((18.550)).** The inference needs two premises that are not named: the end states of the passage are states of the region D of P1 to P3 (so that S is defined at both), and the "T" of (18.542) is the temperature of the part that takes in each element. Fix: add "Premise P4: the initial and final states of the passage are states of D, and in (18.542) T is the temperature of the part of the body that takes in the element."

**N11. Labels G1 to G5 recur in each section for different gaps (G5 of §18.1 at line 209; G5 of §18.2 at line 299).** ASSEMBLY.md cites "G5" without a section. Fix: write "G5 of §18.2" in every citation outside the section.

**N12. Section 18.1, line 213.** The text "JE = 5.092" and Problem 18.1(d) "5.094" use E = 1/273 and E = .003665. Both are right. Fix: add "(E = 1/273)" after "5.092" at line 213, and say in Solution 18.1 "(for E = .003665)".

## 8. Overall axis P

Sample of 10 derived results, each re-derived by hand:

| # | Result | Agrees (r) | Unnamed gaps (g) |
|---|---|---|---|
| 1 | (18.12) and (18.14), six steps | yes | 0 |
| 2 | (18.63) R and the .277 | yes | 0 |
| 3 | (18.66), (18.66a) two parts and (18.67) | yes | 0 |
| 4 | (18.66a) n parts (G5) | statement correct | 1 (no proof; B2) |
| 5 | (18.185) plug formula | yes | 0 |
| 6 | (18.305) chain of n - 1 engines | yes | 1 (N1) |
| 7 | (18.364) and the chain (18.375) to (18.379) | yes | 1 (N4) |
| 8 | (18.381) second proof and N >= 0 theorem | yes | 1 (B1) |
| 9 | (18.367) to (18.385), Clausius (14) | yes | 1 (N3) |
| 10 | (18.549) and (18.550) | yes | 1 (N10) |

r = 10/10 = 1.0. g = 5/10 = 0.5 per result. Two of the five gaps are blocking (B1, B2). The doubt on the score: the book also names its own gaps well (G1 to G5 in each section, P1 to P14), so I count the named gaps as honest and not as defects. If the editor reads "named gap" as a pass for B2, the score becomes 4 after B1 alone.

Task 4 (printed numbers and page images): of the numbers that the text calls printed, every one that rests on machine text only carries an OCR or "not read" mark in the text, with these exceptions: N5 (the p. 358 equation (30) marks conflict), N6 (pp. 385 to 389 and 391 to 397 of the paper of 1865 have no page-level mark), N8 (p. 32 of Clausius 1866). The machine-text-only items that are marked and consistent: Rankine pp. 566, 571, 572, 578, 583 (274.6 and the 1.08 are marked); V-21 pp. 125, 129 to 134, 137 to 144, 148, 166, 167, 175 and sections 107 to 114 and 120; Annalen 93 pp. 483, 485, 490; Clausius 1862 pp. 81 to 84 and the first lines of p. 99; the Supplement rows of pp. 483 to 492; the 1864 reprint; Reynolds; the 1867 lecture; Tait; the English book of 1867; the Zurich print. The 20 and 400 million years of the Earth paper are read on the image in the Transactions (note 189-13) and in the OCR text of the reprints; the notice of 28 April 1862 gives 50 and 500 million on the image (note 189-15).

## What I did not do

1. I did not open any page image. Every IMG mark of the chapter is taken from the chapter.
2. I did not recompute the 20 and 400 million years of the Earth paper, the 273.72 of equation (30) from its equation (18), the table of mu (231 rows) or the crossing temperatures 33.5, 39.9 and 28.0 (they depend on Table I); I relied on `ep181_partV.py`, `ep189_clausius.py` and `ep184_plug.py` for these.
3. I recomputed 13 day counts independently. The other day counts of the chapter (for example 238, 549, 487, 137, 52, 99, 404, 506, 364, 244, 37, 2198, 2926, 3966, 728, 575, 484, 644, 3081) are covered by the chapter scripts and by the check of the Solutions, not by my own code.
4. I did not check the 64 notes one by one for link targets or for the leaf rules of notes 185-1 and 186-1, which the chapter itself calls untested for other pages.
5. I did not read `ch18/FIGURES.md` or `ch18/BRIEF.md` in full and did not check the 20 figures against their sources.
