# Review A of chapter 1: axis P (proofs, measured findings) and the numbers

Reviewer: independent model. File reviewed: `ch01/chapter01.md`, 2426 lines (commit f10d930). Line numbers are lines of this file.
Rules applied: `ch01/BRIEF.md` hard rules 5 to 9; `BOOK-DESIGN.md` section 3.6 and Part 2, axis P; `BOOK-SPEC.md` section 6.
Method: I read all 2426 lines. For each numbered result and each proof I derived the result first, then compared it with the text. I recomputed every printed number of the tables, the bounds and the problems in Python from the data that the chapter prints (scratch scripts in my temp folder, not in the book folder). I ran a scan of the single-letter symbols in all math segments. Only this file was written.

One side effect, repaired: `code/ch01/figures.py` rewrote the 8 SVG files in `ch01/img/` on its run (new `dc:date` and new random clip-path ids; 2161 lines changed, no drawn content changed). I restored them with `git checkout -- ch01/img/*.svg`; `git status` is clean except this file. See N5.

## 1. Results and proofs: verdicts

"Derived again" means: I derived the result without the text, then compared.

| Result | Line | Status label | Verdict | Evidence |
|---|---|---|---|---|
| (1.3) `h = p_R` | 158-166 | [comparison by this book] | Correct | (M−) with the receiver air as the outer push and `p_top = 0`; assumption (v) is stated before use. |
| (1.13) Power's proportion | 277-283 | [reconstruction by this book] | Correct | `(p0 - h)V = p0 V0`, `0 <= h < p0` stated; (v), (vi) stated before use. |
| Lemma 1 (division, conversion, alternation) | 287-292 | [reconstruction by this book] | Correct | Each step adds or subtracts one term on both sides; all three equivalences hold. The letters `a, b, c, d` of line 285 clash (B3). |
| (1.14), (1.16) | 296-344 | [reconstruction] / [comparison] | Correct | `V = p_s V0/(p_r - h)`; `p0 = Vh/(V - V0)` from form (c). |
| (1.18), (1.19), (1.20) | 354-366 | [comparison]; [approximation: first order] | Correct | Partial derivatives correct; `1 - V0/V > 0` on every box (smallest `V` 16.85 > largest `V0` 9.5); the corner argument is valid. |
| (1.33) balance of a column | 463-469 | [exact theorem with its conditions] | Correct | Element balance, `dϖ/dz = -1`, horizontal constancy, connected path. The letter `a` of the proof clashes (B3). |
| (1.34), (1.35) | 483-516 | [comparison]; [derivation inside the model] | Correct | (A1), (A2) stated before use; Gap (G3) named at the step. |
| (1.36) and its bounds | 526-547 | [comparison by this book] | Correct | I derived the four partial derivatives again: `V/(V0-V)`, `V0(h-h0)/(V0-V)^2`, `-V(h-h0)/(V0-V)^2`, `-V0/(V0-V)`. Signs fixed on each box; corner values give the interval. |
| (1.37) free function | 562-566 | [exact theorem with its conditions] | Correct | Piecewise-linear interpolant; monotone if the `h_i` rise. Line 566 misdescribes Power's runs (N1). |
| (1.38) and (1.32)(c) | 454, 570-582 | [comparison by this book] | Gap | The proof covers the strict reading `q = 0` only, but §1.3 states that the derivations keep both readings (line 446), and (1.32)(c) states no reading. B2. |
| (1.41) to (1.46) condensation | 645-759 | [definition], [measured finding], [comparison] | Correct | Four items present; corner lemma of (1.46) valid (coordinate-wise ascent; `r` affine in `h`, `p0`; monotone in `V`, `V0`); domain `δV < V`, `δV0 < V0` stated. |
| (1.50) to (1.54) rarefaction | 786-865 | same | Correct | Four items present; leak and Boyle's own cause on separate lines, not in the uncertainty. |
| (1.70) to (1.77) Hooke's tables | 926-1059 | [definition], [measured finding], [comparison] | Correct | Four items present; both bounds explained; gaps (capillary depression, rows 24 to 27) named. |
| (1.80) to (1.83) Hooke's slices, Layer 1 | 1072-1120 | [derivation with data of other persons]; [derivation inside the model] | Correct | `35(1000 - n) + 35n = 35000`; gaps H1, H4, H6 named at the step. |
| Lemma (weight of a layer), (1.84) | 1130-1150 | [exact theorem with its conditions] | Correct | Mean value theorem for integrals; `f = p e^{z/H0}` constant; uniqueness shown. The letter `A` of line 1132 is forbidden by N1 rule 1 (B3). |
| Lemma (logarithm), (1.85) | 1156-1176 | [exact theorem with its conditions] | Correct | `x/(1+x) < ln(1+x) < x`; telescoping bound `n/(N(N-n))`. The letter `x` clashes (B3). |
| (1.86), (1.87), (1.88) | 1178-1223 | [exact theorem with its conditions]; [comparison] | Correct | `H_{N-1} > ln N`; layer `P` between `H0/(P+1)` and `H0/P`. `H_0 H_{N-1}` mixes two meanings of `H` in one formula (B3). |
| (1.100) to (1.105) Boyle 1673 | 1260-1353 | [assumption], [definition], [measured finding], [comparison] | Correct | Four items present; (1.104) solves two linear equations; (C) labelled [assumption] with a forward flag to chapter 5. |
| (1.112) to (1.115) Mariotte's tests | 1417-1479 | [derivation inside the model], [measured finding] | Correct | `h^2 - 67h + 742 = 0`, roots 14 and 53; barometer extremes at two corners; `dh/dp0 = 25/78` by implicit differentiation. |
| (1.116), (1.120), (1.121), (1.125) | 1483-1558 | [derivation inside the model], [exact theorem] | Correct | Conversion lemma: conditions `a1 ≠ b1`, positivity stated; Steps 1 to 6 complete; second root rejected with a reason. |
| (1.126) Problem II for any tube | 1562-1568 | [exact theorem with its conditions] | Correct | `f(a_V) = a_V(a_V - Λ) <= 0`, `f(Λ) = 28(Λ - a_V) >= 0`, product of roots `< 0`. |
| (1.130) Problem III | 1574-1580 | [derivation inside the model] | Correct | `p = 28L/(L - w) = 28 + h`, `d = w + h`. |
| (1.133), (1.134) diving bell | 1586-1600 | [derivation inside the model]; [exact theorem] | Correct with a missing domain condition | `g(η/2) = -η^2/4`, `g(η) = 30η`. The condition that the bell is under water (`η <= 30`) is not stated (N2). The letter `g` clashes with gravity (B3). |
| (1.136), Claim, (1.138), (1.139) the bottle | 1612-1636 | [derivation inside the model]; [exact theorem]; [comparison]; [approximation] | Wrong reason at one step | The result is right, but the step cites (M−). The air of the bottle presses the lower surface NO of a column whose top is open: that is (1.33), second case, the form (M+). B1. |
| (1.140), (1.141) | 1714-1761 | [comparison by this book] | Correct | `64/(1881/466) = 15.86`; `50/(1881/466) = 12.39`. |

Layer 1 and Layer 2: each Layer 1 gap that I found is named at its step (Power p. 130; Linus G1 to G6; Boyle's "needless", 780; Hooke H1, H4, H6; Mariotte Step 5 and "de mesme"; the bell; the bottle's uniqueness and volume balance). A Layer 2 follows each gap that needs one (1.13), (1.33) to (1.38), (1.84) to (1.88), (1.126), (1.134), (1.136). No step is left to a problem. Forbidden phrases: "it can be shown", "obviously", "easy to see", "see another book": 0 occurrences. "clearly": 3 occurrences, all inside quotes or in the note of a page image (lines 701, 770, 1372).

Status labels: every `\tag` and every bold result number has a label within its statement (script check over 69 tags and 13 bold numbers).

## 2. Measured findings: the four items

| Finding | (1) measurement equation | (2) data | (3) inference in the author's words | (4) uncertainty, method named | Modern value |
|---|---|---|---|---|---|
| Boyle 1660, Exp. 17 (1.1) | (1.3) | (1.1) | (1.2) | none: no rule is tested (stated, 166) | none used |
| Power (1.15) | (M−), (1.14) (331) | table p. 129 (318-325) | p. 130 (333) | (c) and (d), (1.18) to (1.20) | none used |
| Boyle condensation (1.43) | (1.40) to (1.42) | table (673-699) | (1.47) | (c) and (d), (1.46) | none used (768) |
| Boyle rarefaction (1.51) | (1.50) | table (804-824) | (1.47), p. 67 | (c) and (d), (1.53) | none used |
| Hooke (1.71), (1.72) | (1.70), p. 226 rule | two tables | (1.75) | (d), (1.76) | none used |
| Boyle 1673 (1.100) | (1.105) | table (1294-1306) | p. 46, p. 64 (1321) | (d), 1323 | none used |
| Mariotte (1.113), (1.114) | (M−) with `p0 = 28` assumed | 1457 | 1459 | (d), 1461; barometer on a separate line | none used |

All items present. The chapter uses no modern value for any finding, so no "difference from the modern value" line is needed.

## 3. Numbers recomputed from the printed data

Every number below was computed again by me from the values that the chapter prints. No printed number disagrees with my computation.

| Place | Printed | Computed |
|---|---|---|
| (1.1), 152 | falls 1.375 or 1.625, 1.125; margins 1/8 and 3/8 at ±1/16 | same |
| (1.15), table 318-325 | AD/AE, BC/CD, predicted AD, `p`, `p̂`, `r`, `ε` of 6 rows | all agree (e.g. Barlow new air: 1.6710, 1.7088, 85.70, 16.620, 16.996, −0.376, −2.21 %) |
| (1.16), 344 | 27.58, 29.34, 28.04, 28.73; +0.18, +0.94, +0.64, +0.33 | 27.5805, 29.3362, 28.0350, 28.7263 |
| (1.17), 348 | 18.00, −2.33 % | 18.00, −2.33 % |
| (1.18) to (1.20), 354-368 | bound 0.296 (0.0201 + 0.005 + 0.271); exact range −0.673 to −0.081; hilltop reading +0.223 against 0.346; lesser tube 1.189 to 1.280 | 0.2959; −0.673, −0.081; 0.3462; 1.1885, 1.2507, 1.2802 |
| 382 | 46.16 in, 1.0117, 31.87 in, 0.8254 | 46.157, 1.01168, 31.868, 0.82540 |
| 505, 516, 518 | 3.0365, 3.0289, 13 rows, 117 9/16 = 4.0365 | 1415/466, 2826/933, 13, 1881/466 |
| (1.36), 534-554 | `q` from 29 1/16 to 33 1/16; 29.4792; smallest lower end 17.885 (AA = 46); common part 27.654 (AA = 20) to 31.196 (AA = 16); 31.216 (AA = 15) with B = 58 12/16; 29 3/8; least squares 29.060, 351.468; 95.36 % | 29.0625, 33.0625; 29.4792; 17.8854; 27.6541, 31.1956; 31.2158; 29.375; 29.0597, 351.4679; 0.95359 |
| 566 | 28 105/128 = 28.8203 | 3689/128 = 28.8203 |
| (1.38), 576 | 3.52 % | 1/28.4 = 3.521 % |
| table 673-699, (1.45) | all `p̂`, `r`, `ε`; max `r` 1 1/16; max `ε` 1.234 % (AA = 34); only AA = 15 negative; mean `ε` 0.715 %; 23 positive | same |
| 743 | `f = 0.00715`, 0.0858 in, 14 of 25 positive | 0.007153, 0.08584, 14 |
| (1.46), 759 | 6.29 in (corner 6.56); largest `|r|/b` 0.433 at AA = 34 | 6.2865 (6.5571); 0.4333 at AA = 34 |
| 741 | −1/8 (−0.143 %); +0.5772 (+0.702 %) | same |
| table 804-824, (1.52), (1.53) | all rows; −5.46 % to +34.45 %; outside at A = 28 (0.3125 / 0.2518) and A = 32 (0.3203 / 0.2435); A = 24 inside by 0.0026 | same; exact corners also give only A = 28 and 32 |
| 851 | leak: 21.80 %, 26.54 % | 21.799 %, 26.545 % |
| (1.54), 865 | 5/16; bound 0.7373 | 5/16; 0.73730 |
| table 938-958, (1.71) | `pV`, `p̂`, `r`, `ε`, both bounds of 19 rows | same |
| (1.73), (1.74) | 199 3/8; −27/40 (−1.94 %), −49/80 (−1.76 %) | same |
| table 994-1010, (1.72), (1.76), (1.77) | `p/p̂`, `ε`, both bounds of 15 rows; 193/768; 481/768; 1113.6 | same |
| (1.76), 1053 | rows `h` = 26¾ and 27 outside the bound with `V0` exact | first order: 0.942 > 0.675, 1.065 > 0.999; exact corners 0.677 and 0.999: still outside |
| (1.80) to (1.88) | 24277.7, 24260.2, 17.5, 35; 261956, 7.484 `H0`, 52.39 miles; 503745; 261991; 241771; 35.0000/35.0175/35.0350; 17500/24260/35000 | 24277.66, 24260.15; 261956.48; 503745.40; 261991.48; 241771.43; same |
| (1.100), table 1294-1306 | all `γ` and bounds; spread 0.781 %; 1/9 | same |
| (1.113), (1.114), 1461-1463 | 0.67, 0.6328, 4.8 %, 3.0 %; 26.71 to 29.39; 25.61 to 30.69; 25/78 = 0.321 | same |
| (1.120), (1.125), (1.126), (1.130) | 27 3/7; 12; `x = 5`, `h = 10`; `V = 14`; 31 1/9, 3 1/9, 4 1/9 | same |
| (1.136), (1.138), (1.139) | 335; −112; 5.015, 3.009; 0.333003, 335.0010; 334.9990; 334.9980 | 335; −112; 5.0149, 3.0089; 0.3330030, 335.00099; 334.99901; 334.99802 |
| (1.140) | 15.86, 12.39 | 15.855, 12.387 |
| Solutions 1.1 to 1.8 | all printed numbers | all agree, including `253/128`, `17/498`, `5033/65536 − (60791/65536)ν`, `ν* = 0.08279`, 1.2802, 80748.3, 1254.6, 1380.1, 1129.1, 0.7999, 5.1149, 6.5045, 3.1496, 0.52494 |

Code comments: I checked that every table and every number that I recomputed in this section has a `<!-- code: ... -->` comment in its block; I did not scan every paragraph of the chapter for a number without a comment. All 19 scripts that the comments name exist. Three of them (`step6-checks/age_check.py`, `fire_gain.py`, `rar_check.py`) are in `step6-checks/`, which I was told not to run, so this review does not confirm that they print PASS.

Equation references: 69 `\tag` numbers and 13 bold result numbers are defined, and every `(1.k)` in the visible text resolves to one of them. The numbers 1.39, 1.56, 1.69, 1.78, 1.79, 1.106 and 1.109 occur only in HTML comments that state the range of an equation block or name unused numbers (392, 602, 895, 1234); they are not broken references.

## 4. Scripts (run from `~\Downloads\my_history_book`)

`assemble.py` and `step6-checks/` were not run, as instructed.

| Script | Result |
|---|---|
| `add_figures.py` | PASS (24 figures, 35 of 35 scans, 0 inserted) |
| `add_links.py` | PASS (0 links added) |
| `break_wide.py` | PASS (0 broken) |
| `build_html.py` | PASS (`chapter01.html`, 498992 bytes, 1918 math items; same bytes as committed) |
| `ch01_copy_step6.py` | prints "ok" (a copy utility; it has no PASS line) |
| `ep11_numbers.py` | PASS (12 checks) |
| `ep12_numbers.py` | PASS (43 checks) |
| `ep12_sympy.py` | PASS (20 checks) |
| `ep13_check.py` | PASS (114 checks) |
| `ep13_funiculus.py` | PASS (426 checks) |
| `ep14_sympy.py` | PASS (69 checks) |
| `ep14_tables.py` | PASS (161 checks) |
| `ep15_numbers.py` | PASS (2088 checks) |
| `ep15_sympy.py` | PASS |
| `ep16_checks.py` | PASS (16 checks) |
| `ep17_numbers.py` | PASS (59 checks) |
| `ep17_sympy.py` | PASS (28 checks) |
| `ep18_numbers.py` | PASS (25 checks) |
| `figures.py` | PASS (65 checks); rewrites 8 SVG files on each run (N5) |
| `problems.py` | PASS (45 checks) |
| `render_check.py` | PASS (24 figures) |
| `units.py` | PASS (173 checks) |

The episode scripts read `ch01/ep1k.md`, not `chapter01.md` (N4). I compared them: every number in the episode drafts is in the chapter, and the only table row that differs is the head of the p. 226 table (`$m$` renamed `$h$`). A passing script does not remove B1 to B4: no script tests them.

## 5. Symbol scan

I extracted every single-letter symbol from the math segments of lines 1 to 2027 and read each letter's uses. N7 (1887-1920) lists the letters that the episodes add. These letters have two meanings, and N7 does not resolve them all:

| Letter | Meanings and lines | In N7? |
|---|---|---|
| `g` | gravity (1126-1150, N2 1818); the quadratic `g(V)` of the bell (1597, 1600) | listed at 1909 as a second meaning, which N1 rule 1 forbids |
| `x` | Mariotte's increase (N2 1809; 1403, 1538-1554); `x = 1/k` in the lemma (1158); `x_k` the inputs (755) | no |
| `H` | hypothesis (H); `H_0` height (1075-1220); `H_m` harmonic number (1182, 1187, 1192, 1220), with `H_0 H_{N-1}` in one formula | `H_m` listed; the clash with `H_0` not named |
| `A`, `a` | capital `A` cross-section (1132), which N1 rule 1 forbids; `a` cross-section (469); `a` mass (1341-1353); `a : b = c : d` (285); `a b/q` printed value (1048) | the pair `a`/`a` named at 1920 as a clash; 285, 1048, 1132 not named |
| `b`, `c`, `d`, `q` | `b` bound (752) and a term of 285 and a numerator of 1048; `c` column (1612) and a term of 285; `d` depth (N2) and a term of 285; `q` outer push (434) and a denominator of 1048 | no |
| `L` | N2 (1807): "length of the tube above the outside mercury"; §1.7 (1433, 1512, 1574): the whole length, with `L - d` the part above | no; N7 `Λ` (1905) repeats the §1.7 meaning |
| `k` | number of readings (562); summation index (1156-1220) | no (N6) |
| `f` | relative error of `V0` (743); functions (1148, 1158, 1568) | listed for §1.5 only (N6) |
| `δ` | a bound (745 on); an increment `δz` (469) | no (N6) |
| labels | (v) of §1.1 (158) and (v) of §1.2 (283); (A1), (A2) of §1.3 (514) and (A1) to (A4) of §1.5 (1126) | N7 states that labels are local; accepted for (A); (v) not named (N6) |

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text.

**B1. Lines 1612 and 1622: the bottle cites the wrong measurement equation.** The air of the bottle presses on the surface NO, the lower surface of the column in the tube; the top of the column is open to the receiver. That is (1.33), second case, the form (M+). (M−) is the case of air at the top of a closed tube (1782-1784). The result `c(a_V + y) = 336 a_V` is right; the cited reason is wrong (rubric gap (d), a wrong step).
Fix at 1612: replace "(b) The rule (H) with an empty receiver: above the column there is no air, so by (M−) with the outside pressure 0 the air of the bottle bears $c$, and $c\,(a_V + y) = 336\,a_V$." by:
"(b) The rule (H) with an empty receiver: the column of the tube stands $c$ above the surface NO that closes the air of the bottle, and its top is open to the receiver, which holds no air. So by (1.33), second case, with the outer push 0 in place of $q$ (the form (M+) with 0 in place of $p_0$), the air of the bottle bears $c$, and $c\,(a_V + y) = 336\,a_V$."
Fix at 1622: replace "By (M−) the air of the bottle bears $c + q$" by "By (1.33), second case (the form (M+) with $q$ in place of $p_0$), the air of the bottle bears $c + q$".

**B2. Lines 454, 578 and 580: the proof of (1.32)(c) covers one of the two readings.** Line 446 states "The derivations below keep both" readings of (F3). The derivation of (1.38) at 578 uses the strict reading `q = 0` only, and the condition of (1.32)(c) at 454 ("if the cold of the hilltop changes the cord by less than 0.9 inch") is the condition of the strict reading. Under the weak reading, `h = q + φ`, and the condition is on the change of `q + φ`. (F5) itself states that the standard `h` is the same; the readings contradict that statement under either reading, unless the difference of temperature changes `h` by 0.9 inch or more. Rubric gap (a): the derivation writes out the strict-reading case and omits the weak-reading case.
Fix at 454: replace the bullet (c) by:
"- (c) Statement (F5), as Power reports it, is contradicted by Power's own readings (1.10) by 1.0 inch, with a bound of 0.9 to 1.1 inch (1.38), if the difference of temperature between the two places changes the standard by less than 0.9 inch. Under the strict reading $q = 0$ that change is a change of the pull $\varphi$ of the cord; under the weak reading it is a change of $q + \varphi$. The record of Linus holds no number for either change."
Fix at 578: replace the derivation by:
"*Derivation.* (F5) says that the standard $h$ is the same at the top and at the foot. The readings (1.10), with the bound of method (d), give a difference of at least 0.9 inch, so (F5) fails unless the difference of temperature, which (F5) names, changes $h$ by 0.9 inch or more. In a tube with no air above the mercury, (1.33) and (F2) give $h = q + \varphi$ (§4). Under the strict reading $q = 0$ the change of $h$ is the change of $\varphi$; under the weak reading it is the change of $q + \varphi$. Both readings give the condition of (1.32)(c). $\square$"
Fix at 580: replace "So (1.38) contradicts (F5) only on the condition that the cold of the hilltop changes the cord by less than 0.9 inch; the record gives no number for that change." by "So (1.38) contradicts (F5) only on the condition that the difference of temperature changes the standard by less than 0.9 inch (under the strict reading, the cord alone); the record gives no number for that change."

**B3. Lines 285, 469, 755, 1048, 1132, 1158, 1182-1220, 1597-1600, 1893, 1896, 1909, 1920: one symbol has two meanings.** N1 rule 1 (1773) states one symbol, one meaning, and forbids a capital A to E as a symbol. The scan of section 5 finds `g`, `x`, `H`, `A`, `a`, and the terms `a, b, c, d`, `q` of 285 and 1048, used with a second meaning. Each rename below uses a letter that the chapter does not use as a symbol (`\alpha`, `\theta`, `\chi`, `\mu`, `t`, `S`: 0 occurrences in math), or a letter that already has the same meaning (`s_1` to `s_4`). The list of `H_m` uses (895, 1182, 1187, 1192, 1220, 1896) is complete: a grep for `H_` with any subscript other than 0 over the whole file finds no other line.
- (a) Line 1597, 1600 and N7 1909: write `\chi(V)` for `g(V)`: "$\chi(V) := V^2 + (60 - \eta)\,V - 30\,\eta = 0$"; in the proof "$\chi(\eta/2) = \eta^2/4 + (60 - \eta)\eta/2 - 30\eta = -\eta^2/4 < 0$ and $\chi(\eta) = 30\eta > 0$. The product of the roots of $\chi$ is $-30\eta < 0$, so $\chi$ has exactly one positive root". N7 row: "| $\chi(V)$ | the quadratic of (1.134) (local) | — | §1.7 |".
- (b) Line 1158: write `t` for `x` in the proof of the lemma (logarithm): "Put $t = 1/k \in (0, 1]$. Let $f_1(t) = \ln(1+t) - \frac{t}{1+t}$ and $f_2(t) = t - \ln(1+t)$. Both are zero at $t = 0$, and $f_1'(t) = \frac{t}{(1+t)^2} > 0$, $f_2'(t) = \frac{t}{1+t} > 0$ for $t > 0$. By the mean value theorem $f_1(t) > 0$ and $f_2(t) > 0$ for $t > 0$, that is $\frac{t}{1+t} < \ln(1+t) < t$. With $t = 1/k$, $\frac{t}{1+t} = \frac{1}{k+1}$." Line 755: write "$r' - r = \sum_k (\partial r/\partial \theta_k)(\theta_k' - \theta_k)$ over the four inputs $\theta_k$, and the largest value of the sum on the box is the sum of $|\partial r/\partial \theta_k|\,\delta\theta_k$". Add two N7 rows: "| $t$ | $1/k$ in the lemma (logarithm) (local) | — | §1.5 |" and "| $\theta_k$ | the four inputs $h, p_0, V, V_0$ (local) | — | proof of (1.46) |".
- (c) Lines 1182, 1187, 1192, 1220, N7 1896 and the comment at 895: write `S_m` for the harmonic number `H_m`: "$Z_{N-1} = H_0 S_{N-1}$, where $S_m = \sum_{k=1}^{m}\frac1k$, and $S_{N-1} > \ln N$"; in (1.86) "$Z_{N-1} = H_0 S_{N-1} > H_0\ln N$"; in the proof "$Z_{N-1} = H_0\sum_{k=1}^{N-1}\frac1k = H_0S_{N-1}$ ... so $S_{N-1} > \ln N$"; in (1.88) "$Z'_N = H_0\sum_{k=1}^{N}\frac1k = H_0S_N$". N7 row: "| $S_m$ | harmonic number, $\sum_{k=1}^{m} 1/k$ | — | §1.5, (1.86), (1.88) |".
- (d) Lines 469 and 1132: write `\alpha` for the cross-section in both proofs (the same meaning, so one letter). Line 469: "Take a thin vertical cylinder of mercury, of cross-section $\alpha$, between the heights $z$ and $z + \delta z$. By (i) its weight is $\alpha\,\delta z$ in the same unit ... At rest the forces balance: $\alpha\,\varpi(z) - \alpha\,\varpi(z+\delta z) - \alpha\,\delta z = 0$". Line 1132: "in a part of the column of cross-section $\alpha$. The forces on it in the vertical direction are $p(z)\alpha$ upward on its base, $p(z + \Delta z)\alpha$ downward on its top, and its weight $g\alpha\int_z^{z+\Delta z}\rho(s)\,ds$ downward." N7 row 1893: "| $\varpi(z)$, $z$, $\alpha$ | pressure in the mercury at the height $z$; height; cross-section of a thin cylinder (local) | in; in; in² | proofs of (1.33), §1.3, and of the lemma of §1.5 |". Line 1920: replace "Two pairs of letters differ only in case or in the subscript and have different meanings: $p_R$ (the receiver, §1.1) and $p_r$ (the barometer at the place of reading, N2); $a$ (the mass of §1.6) and $a$ (the local cross-section of the proof of (1.33))." by "One pair of letters differs only in the case of the subscript and has different meanings: $p_R$ (the receiver, §1.1) and $p_r$ (the barometer at the place of reading, N2)."
- (e) Line 285: write (the letters $s_1$ to $s_4$ already have this meaning at 1544 and in N7 row 1904) "A proportion $s_1 : s_2 = s_3 : s_4$ of positive magnitudes means $s_1 s_4 = s_2 s_3$. *Division* turns it into $(s_1 - s_2) : s_2 = (s_3 - s_4) : s_4$; *conversion* into $s_1 : (s_1 - s_2) = s_3 : (s_3 - s_4)$; *transposition*, read as alternation, into $s_1 : s_3 = s_2 : s_4$." In N7 row 1904, change the place cell to "§1.2 (Lemma 1); Problem II, §1.7".
- (f) Line 1048: replace "Each printed value $a\,\tfrac bq$ carries $\pm\tfrac1{2q}$, and a whole number carries $\pm\tfrac12$." by "Each printed value whose last fraction has the denominator $\mu$ carries $\pm\tfrac1{2\mu}$, and a whole number carries $\pm\tfrac12$." Add the N7 row "| $\mu$ | denominator of the last printed fraction (local) | — | §1.5, item 4 |".

**B4. Line 1807 (N2): the row of `L` states a meaning that §1.7 does not use.** N2 defines `L` as "length of the tube above the outside mercury", with Mariotte's cell "40 pouces, less 1 pouce immersed". In §1.7, `L` is the whole length and `L - d` the part above the mercury (1433: "$L = 40$, $d = 1$ ... the part of the tube above the mercury of the vessel is $L - d = 39$"; 1512; 1574; N7 `Λ` at 1905). A reader who takes `L` from N2 into (1.120) gets `V0` for a tube one pouce longer. Fix: replace the row by
"| $L$ | whole length of a straight tube; $L - d$ is the part above the outside mercury ($\Lambda$ in Problem II) | pouce | — | — (Power gives his tube lengths in words: "about 42. inches"; "about 26. inches" from the outer surface, p. 128) | — | 40 pouces, of which 1 pouce is immersed (test 1); 37 and 24 pouces (Problem I); 25 pouces (Problem II); 10 pouces (Problem III) |".
Make the same change in `CH01-FRAME.md` Part 2.2 if that file is kept in step with N2.

## 7. Non-blocking defects

- N1. Line 566: "Power's runs (1.15) are readings of closed tubes, sealed at one place and read at another" is wrong for at least three of the five runs (§1.2, 304: Exp. 10 at the top, Exp. 11 at the top and Exp. 11 with valley air are sealed and read at one place; Exp. 11 with mountain air is sealed and read at two places; for Exp. 10 at Barlow the page does not decide). The argument of (1.32)(d) does not depend on it. Replace by "Power's runs (1.15) are readings of closed tubes, sealed and read at one place in three or four runs and at two places in one or two (§1.2); they reach (H) through (1.13) and (1.14), and ...".
- N2. Lines 1594-1600: the domain condition that the bell is under water is not stated. With the rim at 30 pieds the top of the bell is at `30 - η`, so `η <= 30` is needed; (M+) with `h = ζ >= 0` needs `η < 60`. Add "with $0 < \eta \le 30$, so that the whole bell is under water" to the assumption of (1.134).
- N3. Equation numbers are out of order in four places: (1.73), (1.74) before (1.72) (977, 987, 1021); (1.77) before (1.75), (1.76) (1033-1056); (1.83) before (1.82) (1107, 1115); (1.101), (1.105), (1.102) before (1.100) (1263-1316). BRIEF rule 9 asks for numbers in the block, not an order; renumbering in order of display helps the reader.
- N4. The episode scripts check the drafts `ch01/ep1k.md`, not `chapter01.md` (for example `ep14_tables.py` line 299, `ep13_check.py` line 13). Today the numbers agree (section 4). A later edit of `chapter01.md` would not fail a script. Point the file checks of `ep13_check.py` and `ep14_tables.py` at `chapter01.md`, or add one script that greps the chapter for each asserted string.
- N5. `figures.py` writes a new `dc:date` and new random clip-path ids into the 8 SVG files on each run, so a check run makes a 2161-line diff with no change of content. Fix with `plt.rcParams['svg.hashsalt'] = 'ch01'` and `metadata={'Date': None}` in each `savefig` call.
- N6. Further overloads that are local and do not mislead, listed for completeness: `k` (number of readings at 562; index elsewhere); `f` (relative error of `V0` at 743; functions at 1148, 1158, 1568); `δ` (bound; increment `δz` at 469); label (v) (§1.1 at 158 and §1.2 at 283); `q` of §1.7 is the `p_R` of §1.1 (one quantity, two letters; N7 1891 says so).
- N7. Line 1636, (1.139): the label [approximation with its range] does not fit. `κ = 1006` is a second exact balance under another reading of the base, not an approximation of the first. Use [comparison by this book].
- N8. Line 534 and 547: the interval of each row treats `V0` and `h(V0)` as separate inputs per row, although they are one reading shared by all 24 rows. The intersection is then a superset of the set that the shared reading allows, so the stated interval is safe. Add one clause: "the shared reading $V_0$, $h(V_0)$ is bounded row by row, which can only widen the common part".
- N9. Note [^10-18] (2062) says "Boyle states no system"; §1.6 at 1266 shows that p. 38 names "*Troy* weight". The note should follow the text (axis E, not P).

## 8. Overall, axis P

Sample of 10 derived results, as the rubric asks: (1.13), (1.18), (1.33), (1.36), (1.38), (1.46), (1.85), (1.86), (1.126), (1.136). Each has a derivation in the book: `r = 1`. `g` is the mean number of gaps for each derived result (BOOK-DESIGN Part 2, line 85). Gaps: (1.38) has one gap of type (a) (B2); (1.136) has one gap of type (d), a wrong reason at one step (B1); the other eight have none of types (a) to (g). N8 is not a gap of (1.36): the printed interval is a valid outer bound, because the set of `q` that one shared `V0` allows is a subset of the intersection of the row intervals. N2 is outside the sample; counted over the whole chapter it adds one gap of type (b) to (1.134). `g = 2/10 = 0.2`. The six measured findings have all four items. No printed number fails my recomputation (type (g): none).

Score: 3 (`r = 1`, `g = 0.2 <= 2`, not 4 because `g > 0`). After B1 and B2 the sample has `g = 0`, which is score 4.

Verdict for axis P: FAIL, until the 4 blocking defects are repaired. B1 and B2 are proof defects; B3 and B4 break N1 rule 1 (one symbol, one meaning), which BRIEF rule 9 makes a rule of the chapter. Blocking: 4. Non-blocking: 9.
