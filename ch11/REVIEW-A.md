# Review A of chapter 11: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch11/chapter11.md` (1415 lines at least; the notes continue after line 1414; `ch11/chapter11.html` is generated from it). Line numbers are lines of `chapter11.md`.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `BOOK-DESIGN.md` Part 2, axis P. Form: `ch12/REVIEW-A.md` and `ch10/REVIEW-A.md`.
Scope given: axis P, the numbers, every proof step, every derivation layer label, every computed number, Problems 11.1 to 11.8 and Solutions 11.1 to 11.8, the prose LaTeX.

Verdict: **PASS on axis P. 0 blocking defects, 6 non-blocking items.** Axis P score by the rubric: **3 now** (r = 1 in the sample; g = 0.1 gaps per derived result, which is at most 2). The score is **4 after N1**, because r = 1 and g = 0 in the sample.
- No proof step is wrong. Every printed number that I recomputed agrees with the chapter to the flagged precision. The chapter reports its own discrepancies (345.35 against 345.892; 110.4 against 111.375; 0.3922 against 0.3932; 400.4 against 400.788; olefiant gas 1.5763 against 1.5711; tube correction 2.5 against 2.79) and does not hide them.
- The prose LaTeX has no glued control sequence (the `\gammax` fault of chapter 12 does not occur here): section 4.
- N1 (line 414) is the only item that changes a score: "3.32 times" does not follow from the printed 228. N2 (line 580) is a garbled sentence.

## 0. Method

- I read the chapter from the head to Solution 11.8: the head and results table, sections 11.1 to 11.8 (lines 85 to 1206), N1 to N6, Not found, Problems and Solutions (lines 1207 to 1404), and the notes 110-1 to 110-4 (lines 1406 to 1414).
- I recomputed with my own Python (`math`, `datetime`, `dateutil`, `scipy.optimize.brentq`) in `~/AppData/Local/Temp/claude/s/ch11-reviewA/`. The scripts are `nums.py` (numbers), `dates.py` (dates), `latex_scan.py`, `dollar_scan.py` and `disp_scan.py` (LaTeX). I did not copy numbers from the scripts of the chapter. I also derived the proofs of section 1 by hand and all eight Solutions.
- I ran the scripts of `code/ch11/` that write nothing (section 3). I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py` or `figures.py`.
- I compared 6 page images of archive.org with the chapter (section 5).
- `git status --short` at the start: `c141.jpg`, `l357.jpg`, `p36.jpg`, `ch13/ep137.md`, `chk1.py`, `code/ch13/ep137_numbers.py`, `ep115.md`. None is mine. I changed no file of the project except this review. I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Gay-Lussac's two flasks: fall minus rise 0.03 (air), 0.15 (hydrogen); ratio 5.0/0.61 = 8.197; 0.61/5.0 = 0.1220; hydrogen rise over air rise 0.77/0.58 = 1.328 | 11.1 | Correct | recomputed; the inference "the gas is cooled in the full flask by about as much as it is heated in the empty one" is labelled and the bound 0.03 against half-width 0.01 is shown (N4) |
| Dates of 11.1 (Mon 15 Sept 1806; 3697 days to Tue 29 Oct 1816; 297 and 336 days) and ages | 11.1 | Correct | `dates.py`: every weekday, interval and age listed in section 3, 0 differences |
| Newton: wave equation v^2 = P'(rho_0) (11.42), pendulum chain T = 2 sqrt(356700/39.2), 2 pi 29725 / 190.75 = 979.12, 11616.67, 11890, 1142/979 = 1.1665 | 11.2 | Correct | the proof of (11.42) has all steps (linearisation, d'Alembert, boundary-free solution); the premises are labelled |
| Newton's two corrections: 979 x 811/864 and 1088 x 21/20 = 1142.4 | 11.2 | Correct | recomputed (1142 printed) |
| Académie of 1738: 11 756 toises in 68 s = 172.882; bounds 171.613 to 174.170; 1038 pieds = 173 toises x 6 | 11.2 | Correct | corner bound over the half-units of the two inputs |
| Biot 1802: kappa = (1038/915)^2 - 1 = 0.28692 (print 0,2869); 1080 pieds gives 0.39317 (print 0,3922, flagged); 240 x 0.3922 = 94.128 against the print 94,3 | 11.3 | Correct | recomputed; the misprint flags agree with N3 |
| Biot's hypothesis: beta_B = 80/0.35 = 228.57; k = 228/240 = 0.95; 915 sqrt(1.95) = 1277.728 | 11.3 | Correct; **N1** | 228.57 / 68.856 = 3.3196; 228 / 68.856 = 3.311 |
| Poisson 1808: m = 115.99, kappa = 0.4254; 279.296 against the print 279.395; 337.18 against 282.42 gives 0.42539 | 11.3 | Correct | 115.99 x 0.00375 / (1 + 0.00375 x 6) = 0.42539 |
| Biot 1816 and Laplace 1816 data: 297.23 = 915/6 x 1.949036; 0.7770 = (v_N/v)^2 | 11.3, 11.5 | Correct | 0.777049 rounds to 0.7770 |
| Delaroche and Bérard: air per weight 0.2669 (bound 0.266883 to 0.266983); pressure ratio 1.3583 (1.358112 to 1.358431); 12.61 per cent; the three procedures | 11.4 | Correct | the three ways of the quotient (0.24567, 0.28133, 0.26970) recomputed; the mean of 0.2498, 0.2813 and 0.2697 is 0.266933 |
| The 1816 theorem of Laplace, v = v_N sqrt(k), and the Layer 2 model U = f(p) V with k = f / (p f') | 11.5 | Correct; labelled | the chain of the proof is complete from the premises (M1), (M2), the premise "v^2 = dp/d rho" is proved in (11.42) (see N3) |
| Laplace 1816: 282.42 sqrt(3/2) = 345.892 against the print 345,35; k = (345.35/282.42)^2 = 1.4953; 19.39 and 16.24 per cent | 11.5 | Correct | the print lies outside the data bound 345.886 to 345.899: stated as a real difference of 0.54 |
| The log form and secant form of f: k from 1.358271 and 1.2396 is 1.4954 (secant) and 1.4257 (log) | 11.5 | Correct | both forms recomputed; the model choice is labelled as a premise |
| Clément and Desormes, Model A (log form) and Model B (energy balance): k = Delta_1 / (Delta_1 - Delta_2) = 1.35405; ln(P_0/P_1)/ln(P_2/P_1) = 1.3509; 1.34932 from the finite form | 11.6 | Correct | P_1 = 752.69, P_2 = 762.889; bounds 1.353814 to 1.354294; 27.888 litres against print 27,880 |
| Heat of space: z = 1000 e / c - 12.5 gives 235.0, 263.5, 265.94, 267.5, 271.55 | 11.6 | Correct | the 110.4, 111.375, 113.62 variants are shown with their sources |
| Bureau des longitudes: 9549.6 / 54.6 = 174.901; reduction to 10 degrees, 173.006; 287.59 sqrt(1.3748) = 337.2046 | 11.7 | Correct | bounds 174.740 to 175.062 and 337.193 to 337.217 |
| Wind averaging with reciprocal shots, and the hygrometric correction e/p = 0.00906 | 11.7 | Correct | solved exactly with `brentq`: 0.0090555 (first order 0.009079); e = 6.855 mm of 757 mm |
| Laplace 1823 (derivation (11.361) with the gaps G1 to G8, the wave equation for the sheet) | 11.8 | Correct; labelled | each gap is listed as a gap; the result "v = v_N sqrt(k)" is stated as the theorem of the sheet, not proved by the chapter |
| Poisson 1823: k = 1.34932 from the finite form (1.349321 recomputed); a = sqrt(1.3492 x 8327.66 x 9.8087) = 331.975 | 11.8 | Correct | 8327.66 = 0.76 x 10466.82 x (1 + 0.00375 x 12.5) recomputed; gap 340.89 - 331.97 = 8.92; 8.92/3.174 = 2.81 |
| Problems 11.1 to 11.8 and Solutions 11.1 to 11.8 | end | Correct | all 8 derived again; `problems.py` PASS (65 checks) |

## 2. Measured findings: the four items

The chapter has these measured findings, each labelled [measured finding]: the two flasks (11.1), the speed of the Académie of 1738 (11.2), Biot's 915 and 1038 pieds (11.3), the specific heats of Delaroche and Bérard (11.4), the two-reading experiment of Clément and Desormes (11.6), the measurement of the Bureau des longitudes of 1822 (11.7). I checked the four items for each.

| Finding | Measurement equation | Data | Inference | Uncertainty |
|---|---|---|---|---|
| Two flasks | Present: fall minus rise (11.1) | Present: 0.61 and 0.58, 0.92 and 0.77 | Present: labelled, with the thermometer-reading caveat (5.0 against 0.61) | Present: half-unit bound 0.01 against the difference 0.03 |
| Académie 1738 | Present: v = 11 756 / 68 | Present: both printed inputs | Present | Present: 171.613 to 174.170 (computed 172.882) |
| Biot's speeds | Present: kappa = (1038/915)^2 - 1 | Present: 915 pieds (its data not found, listed in Not found 3) | Present | Present for 1038; the 915 has no bound in the print and the chapter says so |
| Delaroche and Bérard | Present: mixing rule c_1 (T_1 - T_m) = c_2 (T_m - T_2); E = m c F / h | Present | Present | Present: no bound in the print (N4); the entry temperature 92.6 to 95.6 is named as the largest uncertainty |
| Clément and Desormes | Present: k = Delta_1 / (Delta_1 - Delta_2) | Present: 766.5, 13.81, 3.611 | Present: Models A and B, each labelled | Present: 1.353814 to 1.354294 |
| Bureau 1822 | Present: v = d / t, reduction v - 0.321 (t - 10) | Present: 9549.6 toises, 54.6 s | Present: the wind and the hygrometer corrections | Present: 174.740 to 175.062; 172.982 to 173.030 |

## 3. Numbers recomputed and scripts

Recomputed by my own code, with the chapter's value in brackets where it differs in the last printed digit:

- Newton chain: T = 190.782 s; 2 pi 29725 / 190.75 = 979.1228 (print 979); 1088 x 21/20 = 1142.4 (1142); 1142/979 = 1.16650.
- Biot: kappa = 0.286923 (0.2869); (1080/915)^2 - 1 = 0.393174 (print 0,3922 flagged; chapter 0.3932); 915 sqrt(1.95) = 1277.728; 1277.73 / 1038 = 1.2310 (23.1 per cent above).
- Poisson 1808: sqrt(9.7979 x 0.76 x 10475.68) = 279.2958 (print 279,395, flagged); (337.18/282.42)^2 - 1 = 0.425387.
- v_N for 1816: sqrt(10463 x 0.76 x 9.8088) = 279.2819 (chapter 279.282); 282.42 sqrt(3/2) = 345.8924.
- Delaroche and Bérard: (0.2498 + 0.2813 + 0.2697)/3 = 0.266933; 1.0058 / 0.7405 = 1.358271; 1.2396 / 1.3583 = 0.9126; (1.3583 - 1)/(1.2396 - 1) = 1.4954.
- Clément and Desormes: P_1 = 752.69, P_2 = 762.889; 13.81 / (13.81 - 3.611) = 1.354054; ln(766.5/752.69)/ln(762.889/752.69) = 1.350853; 28.4 x 752.69 / 766.5 = 27.8883.
- Bureau: 9549.6 / 54.6 = 174.9011; 174.901 - 0.321 x 5.9 = 173.0071; 287.59 sqrt(1.3748) = 337.2046; 1.3748/136 = 0.010109.
- Hygrometer: solving (1 - (6/16) x)^(-1/2) - 1 = 0.574 / 337.202 gives x = 0.0090555 (chapter 0.00906); the first-order value 0.009079 differs by 0.00002.
- Poisson 1823: 1 + 3.611 x 752.69 / ((762.889 - 752.69) x 762.889) = 1.349321; sqrt(1.3492 x 8327.66 x 9.8087) = 331.9750.
- Dates (`dates.py`: 45 weekday checks, 31 interval checks and 14 age checks; 0 differences). The 1738 dates (Thu 13, Fri 14, Sun 16, Wed 19, Thu 20, Fri 21, Mon 24, Tue 25 March; Wed 16 April) and the intervals 12, 22 and 33 days agree. 1488, 1459 and 1795 days (11.3), 378 (11.4), 28 (11.5), 2864 (11.8) agree.

Scripts of `code/ch11/` that I ran (PowerShell, `python -I`):

| Script | Result |
|---|---|
| `xref_check.py` | PASS: 164 anchors, 668 citations, 91 of 91 notes; "numbers out of order (22)" is information only and agrees with the list in N5 |
| `symbol_scan.py` | PASS: 0 undeclared symbols |
| `problems.py` | PASS: 65 checks |
| `units.py` | PASS: 335 checks |
| `ep111_numbers.py` | PASS: 98 checks |
| `ep112_numbers.py` | PASS: 132 checks |
| `ep113_numbers.py` | PASS: 111 checks |
| `ep114_numbers.py` | PASS: 126 checks |
| `ep115_numbers.py` | PASS: 72 checks |
| `ep116_numbers.py` | PASS: 84 checks |
| `ep117_numbers.py` | PASS: 66 checks |
| `ep118_numbers.py` | PASS: 103 checks |

## 4. Prose LaTeX

- `latex_scan.py` lists every control sequence of the file (67 different names). All 67 are valid in KaTeX and MathJax: for example `Bigl`, `bigr`, `dfrac`, `tfrac`, `mathrm`, `mathcal`, `varepsilon`, `varphi`, `leftrightarrow`, `propto`, `rm`. None is glued to a following letter. A search for a Greek or operator macro followed at once by a letter (`\gamma[a-z]`, `\kappa[a-z]`, `\rho[a-z]`, `\theta[a-z]`, `\omega[a-z]`, `\varepsilon[a-z]`, `\Delta[a-z]`, `\alpha[a-z]`, `\beta[a-z]`, `\mu[a-z]`, `\nu[a-z]`, `\pi[a-z]`, `\sqrt[a-z]`, `\frac[a-z]`, `\times[a-z]`, `\cdot[a-z]`, `\circ[a-z]`, `\partial[a-z]`) gives 0 matches in `chapter11.md`. The search for `katex-error`, `\gamma[a-z]` and `Undefined control` in `chapter11.html` gives 0 matches.
- `disp_scan.py`: 76 display blocks, braces balanced in every block, `\left` and `\right` balanced, `\begin` and `\end` balanced, 67 `\tag` values and 0 duplicates.
- `dollar_scan.py`: no line has an odd count of `$` outside display blocks. Four inline formulas have a `\leftrightarrow` and are flagged by my brace check only because it counts `\left` inside `\leftrightarrow`; they are valid (lines 393 and 460).

## 5. Page-image checks

I fetched six page images of archive.org (route `/download/ID/page/nN_w1000.jpg`, with N = leaf number of the chapter minus 1, because the route counts from 0). Each shows what the chapter says.

| # | Document and page | Item (IA id) | What I read | Agrees |
|---|---|---|---|---|
| 1 | Poisson 1823, *Annales* 23, p. 10 | `s3id13207910` (n13) | P = 0m,7665; P - P' = 0m,01381; P - P'' = 0m,00361; k = 1,3492; h/D = 8327m,66; g = 9m,8087; a = 331m,97; 340m,89 at 15°,9; 2m,69; 8m,92; 6m,23; footnote "M. Laplace a réduit cette différence des deux vitesses à moitié ... Gay-Lussac et Welter non encore publiées" | Yes, every number and the quote |
| 2 | Laplace 1822, *Annales* 20, p. 268 | `s3id13207880` (n269) | 1,3748; 287m,59; 337m,202; 337m,776; 340m,9; 3m,1; 0m,574; vapour density 10/16 of air; hygrometer 72°; the extremes differ by 1/136 | Yes |
| 3 | Laplace 1816, *Annales* 3, p. 240 | `s3id13207680` (n243) | 36 to 24 hundredths; 1,24; 282me,42; 345me,35; 337me,18 | Yes |
| 4 | Clément and Desormes, *Journal de physique* 89, p. 321 | `journaldephysiqt89` (n330) | title, "NOVEMBRE an 1819", "au mois de septembre 1812" | Yes (the date of the memoir of N3) |
| 5 | Newton 1687, p. 372 | `philosophiaenat00newt` (n385) | "pulsus 104 in spatio pedum 968" (Mersenne, 104 pulses) | Yes (968 and the leaf rule page + 14) |
| 6 | Newton 1687, p. 373 | `philosophiaenat00newt` (n386) | head "[ 373 ]", Sect. IX "De motu Circulari Fluidorum" | Yes (the sound pages end at p. 372; the leaf rule is confirmed) |

One caution about a plan note, not a defect of the chapter: the page header of leaf n14 of `s3id13207910` is p. 11, and p. 10 is n13. The chapter states the page and not the leaf, so it is right.

## 6. Blocking defects

None. No proof has a wrong step, no printed number is wrong without a flag, no layer label is wrong, and no formula fails to render.

## 7. Non-blocking items

N1. **Line 414** ("3.32 times"). The sentence names beta_B = 228 (the print) and says it is 3.32 times 68.856. 228 / 68.856 = 3.311. The value 3.32 holds for the computed 228.57 (228.5714 / 68.856 = 3.3196), which `ep113_numbers.py` line 297 uses. This is a gap of type (g) in the sample item for 11.3. Fix.
- Old: `and the value $\beta_{\rm B}=228$ is 3.32 times the value 68.856 that the speed requires`
- New: `and the computed value $\beta_{\rm B}=228.57$ is 3.32 times the value 68.856 that the speed requires (the printed 228 gives 3.31)`

N2. **Line 580**, the sentence is garbled: "this is the number of the, and the check of this book gives it". The number 8.2 per cent (olefiant gas +8.18) is correct. Fix.
- Old: `The largest is 8.2 per cent (olefiant gas); this is the number of the, and the check of this book gives it.`
- New: `The largest is 8.2 per cent (olefiant gas, +8.18), computed by this book from the two printed columns.`

N3. **Line 697**, section 11.5. The text says the premise v^2 = dp/d rho is "taken as a premise here, and its proof is not in this section". Result (11.42) of section 11.2 proves it for the law P = k rho^n, which is the form of the law used here. The sentence is true but leaves the reader without the pointer.
- Old: `the general form is taken as a premise here, and its proof is not in this section.`
- New: `the general form is taken as a premise here; section 11.2 proves it for a law $P=k\rho^{n}$ in result (11.42), which is the form of the law used below.`

N4. **Hygrometric value of the first order.** The chapter prints e/p = 0.00906 (line 1024). This is the exact solution (0.0090555); the first-order value is 0.009079. The chapter's text says which one it prints. No change needed. I record it because a first-order check gives 0.00908.

N5. **Scope limit of this review.** I read the notes of the chapter head (110-1 to 110-4, lines 1406 to 1414). I did not read the section notes 111-n to 118-n after line 1414. The script `xref_check.py` confirms 91 of 91 notes are cited. Their page claims belong to stage V-B (evidence), not axis P.

N6. **Sensitivity of the 1816 theorem to the model choice.** The chapter shows that the secant form of the Layer 2 model gives k = 1.4954 and the log form gives k = 1.4257 from the same data (1.358271 and 1.2396). Both values are printed and labelled as premises of the model. No defect; it is the most model-dependent number of the chapter, and a reader who skips the label can take 1.4954 as measured. The label exists at the place of use.

## 8. Axis P sample (10 results)

1. Newton's wave equation (11.42): derived, 0 gaps.
2. The speed of the Académie, 172.882 toises per second: derived, 0 gaps.
3. Biot kappa = 0.2869: derived, 0 gaps.
4. Biot's hypothesis, beta_B = 228 and 3.32: derived, 1 gap of type (g) (N1).
5. Delaroche and Bérard, 0.2669: derived, 0 gaps.
6. Laplace 1816, v = v_N sqrt(k) (Layer 2 model): derived, 0 gaps; the premise pointer is N3 (not counted as a gap, the premise is stated).
7. Clément and Desormes, k = 1.35405 and Model B: derived, 0 gaps.
8. The reduction to 10 degrees, 173.006: derived, 0 gaps.
9. The hygrometric correction, e/p = 0.00906: derived, 0 gaps.
10. Poisson 1823, a = 331.975: derived, 0 gaps.

r = 10/10 = 1; g = 1/10 = 0.1 gaps per derived result. Score 3 by the rubric (a score of 4 needs g = 0); score 4 after N1.
