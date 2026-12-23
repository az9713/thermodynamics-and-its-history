# Review A of chapter 2: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Opus). File reviewed: `ch02/chapter02.md`, 3091 lines (commit 56d8a16). Line numbers are lines of this file.
Rules applied: `ch02/BRIEF.md` hard rules 5 to 9; `BOOK-DESIGN.md` section 3.6 and Part 2, axis P; `BOOK-SPEC.md` section 6. Form: `ch01/REVIEW-A.md`.

## 0. Method

- The chapter is 579 314 characters. Six Opus part-reviewers each read one range of it in full: lines 1-482, 483-911, 912-1312, 1313-1640, 1641-1920 and 1921-2343, with the footnotes of each range. Each one derived every numbered result before comparing it with the text. Each one recomputed every printed number with its own Python script, outside ROOT, and checked page images on archive.org. Their scripts and image crops are in the reviewer's temp folder (`scratchpad/rev/A` to `F`).
- I read the head (1-76), the Notation (2344-2483), Not found (2484-2534), the Problems and the Solutions (2536-2575) myself, and recomputed every number of the Solutions (section 3).
- I checked these findings of the part-reviewers myself against the file or the page image:
  - the ¾ of p. 121 (crop `am_293_frac.jpg`);
  - the "deux lignes" of p. 114 (crop `am_286_crop.jpg`);
  - the "9" of the 4-inch row on p. 535 (crop `t678c.jpg`);
  - the caption at line 668, the step at line 167 and the sentence at line 786;
  - the TeX error at lines 1436 and 1441, which I rendered in headless Chrome with the book's MathJax 3.2.2.
- I did not view the p. 124 fraction or the Bélidor and Smeaton p. 167 images myself. Where a fix depends on them, the item says so.
- Scripts run from ROOT (not `figures.py`, `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py` or `ch02_copy_step6.py`, which write files): all 19 print PASS (section 4).
- Only this file was written. `git status` was clean before it.

## 1. Results and proofs: verdicts

"Derived again" means: the result was derived without the text, then compared. The list holds every numbered result that has a defect, and a summary line for the results that are correct.

| Result | Line | Status label | Verdict | Evidence |
|---|---|---|---|---|
| (2.1) | 128-135 | [measured finding: words only] | Gap (f) | Four items stated ("none" with reasons). Line 135 cites N4, but N4 has no row for (2.1). B7. |
| (2.3) and its consequence | 151-167 | [exact theorem with its conditions] | Wrong step at 167 | Ring sum $\int_0^{d/2}2\pi\rho\,d\rho = \pi d^2/4$ correct; (i) to (viii) stated before use. At 167, "a fraction $r$ of the air stays under the piston at the outer pressure" gives a push $p_0$, not $r p_0$. The value $r p_0$ needs (H) and the air filling the cylinder at the outer temperature. B1. |
| (2.4) to (2.10) | 169-234 | [reconstruction], [comparison], [design figure] | Correct | 2310, 1814.27, 1713.45, 1744.60, 1500, 1511.89, 16 328.43. (2.8) at 209 repeats the misstatement of 167 (B1). |
| (2.20) to (2.28) | 339-460 | [derivation inside the model], [comparison], [measured finding] | Correct, two label/method defects | Moment balance $(p - p_0)a l_1 = Q l_2 + R$ gives 25/3 and 28/3 (SymPy). (2.24): the times have an instrument (one swing of a pendulum, p. 4), so method (c), not (d) (B7). (2.25) is labelled [model of the time, later rejected], but no place or date of rejection is given (B3). |
| (2.40) | 528-533 | [derivation inside the model: ... quoted as a historical claim] | Label wrong | Nothing is derived. The label contradicts itself. B3. |
| $r = \tfrac15$ | 533 | [measured finding: words only] | Gap (f) | The four items are not stated, and N4 has no row. B7. |
| (2.48) | 541 | [derivation inside the model] | Label wrong | 150 libra·pes is Papin's printed estimate, "aestimari circiter". B3. |
| (2.41), (2.44), (2.45), (2.54), (2.46), (2.47), (2.49) to (2.53) | 546-695 | [exact theorem], [reconstruction], [comparison] | Correct | $F = \Lambda(1 - r/(1-u))$; $W(s) = \Lambda h[s + r\ln(1-s)]$; $s^* = 1 - r$; $\kappa(\tfrac15) = 0.478112$; $\kappa = \tfrac12$ at $r = 0.186682$. The caption of Fig. 2.12 (668) inverts a percentage. B2. |
| (2.67) and its table | 774-786 | [comparison by this book] | One wrong step | All 12 table numbers are correct. The closing sentence of 786 has the direction of the pes wrong: a shorter pes raises 2000/Λ. B2. |
| (2.63) | 793-796 | [exact theorem with its conditions] | Correct | $\Lambda = c\,d^2$. |
| (2.61) | 802-807 | [measured finding] | Gap (f) | Item 1 says "None is printed" and then restates the data; no equation in chapter symbols; no N4 row. B7. |
| (2.69), (2.68), (2.72) | 830-869 | [exact theorem with its conditions] | Gap (b) | The algebra is correct. The proof uses "at $u = 0$ it fills the length $h$", which (C1) to (C6) do not state. B4. |
| (2.70) | 877-882 | [comparison by this book] | Correct | IAPWS-IF97 values, 0.604 %, 99.97 °C, 60.34 °C reproduced. |
| (2.90) to (2.99) | 945-1030 | [exact theorem], [design figure], [second-hand figure], [comparison] | Correct | (1.33) with $q = H_w$: $z_s = H_w(1 - p_{res})$; 237.3 and 305.1 ft; 33 pounds 6 s 8 d; 504 d = 42 s. |
| (2.110) Exp. I | 1074-1081 | [measured finding] | Wrong (item 1) | The numbers are correct. The 2 lignes are the spring that the air loses as it expands to replace the mercury that rises from B to F (p. 114, page image), not a correction for the dilatation of the glass bulb. B5. |
| (2.111) | 1083-1094 | [derivation inside the model] | Correct; notation | The fractions are exact. $p_0$ = 41 pouces of mercury here clashes with N2. B8. |
| (2.115) Exp. VI, (2.131), (2.116), (2.124) | 1136-1159 | [measured finding], [derivation], [comparison] | Wrong: misread source | P. 121 prints "12 l. ½ faisant ¾ de lieuë par heures"; the chapter reads ¼. With ¾: lieue (b) = 14 400 pieds, not 43 200; (b)/(a) = 1.1455, not 3.44; (2.124) = 6.4, not 19.2. Amontons's "environ la sixieme partie" then agrees with his own numbers. The "disagreement on p. 121" (1159) does not exist. B5. |
| (2.132) friction | 1161-1175 | [measured finding] | Gap (f) | Method (b) is named, but no value is repeated under one surface and load, and no standard deviation is given. Method (d) applies. B7. |
| (2.112) to (2.133), except the above | 1179-1302 | various | Correct | $\tfrac12\int\sqrt{1-y^2}\,dy = \pi/4$; mean of $\sin\theta$ is $2/\pi$; 275/7 exact. At 1251, 32.24 comes from 7/11, while the text writes $2/\pi$ (32.255). B6. |
| (2.140) to (2.146), (2.148), (2.149) | 1359-1512 | [derivation], [reconstruction], [exact theorem], [comparison] | Correct | $H_w(3\ln2 - 1) = 34.542$; $t$ = 0.96829 s; $R = u^2\sin2\theta/g$. |
| (2.147) | 1433-1441 | [exact theorem with its conditions] | Proof correct; display broken | `\int_\xi_1^\xi_2` is a double subscript. MathJax renders 4 errors "Double subscripts: use braces to clarify" on the page. B9. |
| (2.170) to (2.174) | 1577-1620 | [second-hand figure], [comparison], [open] | Correct | 187 042.5; 153 215.7; 5103.62; 0.38988; 10.014, 10.514, 12.224. |
| (2.180a), (2.181) | 1695-1715 | [reconstruction by this book] | Gap (b) and a wrong number | The proposition is correct for an integer $d$. Line 1713 applies (ii) to Beighton's cylinders, which include 9½, 11¾ and 13¾, and gives the range as "9½ to 40". P. 535 prints 9 (4-inch bore, 35 yards). B10. |
| (2.184a) | 1737-1743 | [derivation inside the model] | Gap (b) | 16/237 takes Beighton's "superficial Inch" (p. 535) as the square inch of p. 533, which the text does not state. B10. |
| (2.184), (2.185), (2.185b) | 1747-1779 | [measured finding]; [comparison] | Correct | Four items present; (A1) to (A4) before use; 509 856/191 = 2669.40; 13 338/2669.4 = 4.9966. The bound on $n$ is left out (N10). |
| Layer 2 bound $\beta \le 1671.8$ | 1781 | [comparison by this book] | Correct; notation | $v$ for a specific volume is not declared for §2.9 (N6 gives $v$ = speed in §2.7 and §2.10). B8. |
| (2.186), (2.187) | 1787-1832 | [reconstruction], [design figure] | Gap (g) | "14 of the 15 rows", "12 of 15", "10 of 15", "within 0.04 gallon in 14 rows": the chapter prints 4 of the 15 rows, so a reader cannot recompute the counts. The part-reviewer recomputed them from leaf 678: correct. B10. |
| (2.188) to (2.196) | 1836-1878 | [derivation inside the model], [comparison], [reconstruction] | Correct | 275/56; 86 625/8; 9462; 1.1815, 1.1444; $\sigma$ = 13.5. |
| (2.197) | 1889 | [measured finding: the equal times ...; the coal stated without a named source] | Label wrong | The label puts the coal inside the measured finding; (2.198) labels the same coal as a [second-hand figure]. B10. |
| (2.198) to (2.201) | 1899-1905 | [second-hand figure], [comparison] | Correct | 3720; 1860; 0.0675; 24.276 × 10⁶. |
| (2.220) to (2.223), (2.223a), (2.223c), (2.223d) | 1966-2101 | [historical claim], [derivation], [exact theorem] | Correct, one gap | $v_2^2 = \lambda v_1^2$, $t_2 = \sqrt\lambda\,t_1$ (SymPy and RK4). Gap at 1993: the case proved for step B3, $p_r(s) = p_r(0)/(1-s)$, has $p_r \to \infty$ as $s \to 1$. So $\alpha_1$ is not continuous on $[0, h_1]$, which (2.223a) requires. B11. |
| (2.223b) | 2063-2069 | [derivation inside the model] | Gap (b) | $M(h) = (m_p h^2 + m_w\ell^2)/(\sigma\varpi_w H V)$ correct. The weights of the piston and the beam are left out of the force without a statement. B11. |
| (2.224), (2.225), (2.225a) | 2116-2168 | [measured finding], [historical claim], [comparison] | Correct | Four items present. 1400/1017.876 = 1.3754, printed "≤ 1.375" (N12). |
| (2.230), (2.230b), (2.231), (2.232) | 2183-2224 | [definition], [derivation], [derivation with data of other persons] | Correct | 6450; 107.5; 264.7; 3970.5; 1265.6; 15.047 and 14.954. |
| (2.230a) | 2191-2195 | [exact theorem with its conditions] | Gap (b); notation | It uses (2.223), which needs $v > 0$ on $(0, z)$; the conditions do not say so. $x$ is a height here and the depth of a piston in N6. B11. |
| (2.233) to (2.237), (2.239) | 2230-2324 | [comparison by this book] | Correct | All 27 rows of Table I recomputed: 13 rows beyond 0.5 % (1, 3, 4, 6, 7, 11, 13, 16, 18, 19, 20, 21, 22), 6 of them beyond the digit bound (4, 6, 7, 11, 19, 20). The label of (2.239) stands after a paragraph that follows the display (N12). |
| (2.238) | 2313 | [design figure] | Gap (g) | The 7 of "30/7" is not traced. The part-reviewer read p. 167 on the image: "dividing 30 by 7 we shall have 4,28", with 7 feet the radius for "The enlarged sails in their best position". The chapter puts the step on p. 168. B11. |

Layer 1 and Layer 2: every Layer 1 gap that the part-reviewers and I found is named at its step with "Gap:" or "**Gap:**", except two, which are named in another form (N11). No step of a main proof is left to a problem. Forbidden phrases ("it can be shown", "easy to see", "obviously", "see another book", "clearly", "it is clear", "trivially", "straightforward"): 0 occurrences in the whole file (grep). The one "aisé" is inside Papin's quote.

Status labels: a script check over 144 equation numbers (tags and bold labels) finds a bracketed label within the statement block of each.

## 2. Measured findings: the four items

| Finding | (1) Equation | (2) Data | (3) Inference in the author's words | (4) Uncertainty, method | N4 row | Verdict |
|---|---|---|---|---|---|---|
| Huygens, $r = \tfrac16$ (2.1) | "none", stated | "environ" | yes | (a), words only | missing | B7 |
| Papin 1681 (2.24) | (2.22), $(12Q+4)/2$ | 19 rows | pp. 15, 17, 20 | (d) for times and pressures | yes | B7: (c) for the times |
| Papin, $r = \tfrac15$ (2.40) | not stated | not stated | yes | not named | missing | B7 |
| Papin 1690, trial tube (2.61) | not given in symbols | yes | yes | (d) | missing | B7 |
| Amontons Exp. I (2.110) | wrong meaning of the 2 lignes | yes | yes | (c) | yes, same error | B5 |
| Amontons Exp. II (2.126) | yes | yes | yes | (c), (d) | missing | B7 |
| Amontons Exp. III, V (2.113), (2.114) | yes | yes | yes | (a), (d) | yes | correct |
| Amontons Exp. IV (2.127) | "none", stated | words | yes | "no bound" | missing | B7 |
| Amontons Exp. VI (2.115) | yes | yes | misread ¼ | (a) named with no range; N4 says (a) only where a range is printed | yes | B5, B7 |
| Amontons friction (2.132) | yes | yes | yes | (b) misapplied | missing | B7 |
| Beighton (2.184) | yes | yes | yes | (d) on $m$ | yes | correct (N10) |
| Bélidor (2.197) | yes | yes | yes | (a), (d) | yes | B10: label |
| Fitz-Gerald (2.224) | yes | yes | yes | (a) | yes | correct |
| Smeaton Table I | (2.230b), (2.232) | yes | p. 122 | (a), 1/8 | row cites (2.233), a [comparison] | B7: N4 cell |

Ruling on "[measured finding: words only]": the label is kept where each of the four items is stated, with "none printed" and a reason where the source has nothing, and where N4 has a row. That is the ch01 practice. (2.1) meets this except for the N4 row. The $r = \tfrac15$ of §2.3 does not state its items. (2.127) states them but has no row. Design figures (the 113 gallons, Beighton's table, Bélidor's resistance, Smeaton's sail) carry [design figure] or [second-hand figure] and are not given the four items. The one exception is the coal of (2.197) (B10).

Modern values (IAPWS-IF97 at line 1781; mercury and water densities) stand on separate lines from the uncertainty, as design 3.6 rule 6 requires.

## 3. Numbers recomputed from the printed data

The part-reviewers recomputed about 600 printed numbers: 66 + 76 + 81 + 84 + about 150 + about 150, plus all 27 rows of Smeaton's Table I. I recomputed the Solutions. Every printed number agrees with the recomputation, except these:

| Place | Printed | Computed | Cause |
|---|---|---|---|
| 668 (Fig. 2.12 caption) | ½ "lies 4.38 % above 0.4781" | ½ is 4.58 % above 0.4781; 0.4781 is 4.38 % below ½ | direction of the percentage (B2) |
| 1148, 1151, 1156, 1159 | 43 200; 3.44; 19.2; "not 6" | 14 400; 1.1455; 6.4; about 6 | ¼ misread for ¾ on p. 121 (B5) |
| 1251 | 32.24 with $2/\pi$ | 32.255 with $2/\pi$; 32.242 with 7/11 | input (B6) |
| 1713, 2564 | cylinders "from 9½ to 40 inches" | from 9 to 40 (p. 535, 4-inch bore at 35 yards) | reading (B10) |
| 1832 (alt text of Fig. 2.30) | 1671.7 | 1671.8 (line 1781) | rounding (N12) |
| 2163 | ≤ 1.375 | 1.3754: an upper bound rounds up to 1.376 | rounding direction (N12) |
| 2313 | 30/7 = 4.28 | 4.286; 4.28 is Smeaton's printed figure | attribution (B11) |

Solutions 2.1 to 2.8 (my script): all printed numbers agree. Examples: 2286⅔, 1795.94, −0.23 %, 1796⅔, −0.19 %, 1732.5, 1731.80, −3.75 %; 0.53471, 0.47811, 1.1184, 0.0566, 0.64165, 0.59764, 0.18668; $N(4) = 10.75$, $N(5) = 10.96$, $N(7) = 10.98$, $N(8) = 11.125$, the closed forms for $d$ = 1 to 199; 509 856, 2669.4, 2892.8, 7.98, 8.65, 0.6263, 70.8, 0.5779; 1.25, 1.4286, 1, $\tau$ = 1 s; 386.089, 14.966, 264.65, 3960.8, −0.23 %, 0.3188, 0.3195; 9023.44, 3561.44, 3858.44, 5.1494, 30.72, 1.144; 344 064, 10.75, 53.76, 368 640, 11.52, 57.60, 642.9, 10.70, 11.47, 5800, 5416, 7.1 %, 0.45 %.

Numbers with no `<!-- code: ... -->` comment in their block (hard rule 8; non-blocking, each one is computable by the reader): lines 61, 63, 65, 70, 74 (Units table), 330, 383, 443, 896, 1045, 1285, 1338, 1493, 1497, 1533, 1553, 1645, 1804, 1838, 1891, 1909, 2170. N13 gives the fix.

## 4. Scripts (run from `~\Downloads\my_history_book`)

| Script | Result |
|---|---|
| `ep21_numbers.py`, `ep21_sympy.py`, `ep22_numbers.py`, `ep22_sympy.py` | PASS |
| `ep23_fifth.py` | PASS (39 checks) |
| `ep24_steam.py` | PASS (41 checks) |
| `ep25_numbers.py` | PASS (38 checks) |
| `ep26_numbers.py` | PASS (109 checks) |
| `ep27_numbers.py`, `ep27_sympy.py` | PASS (48; 21 checks) |
| `ep28_numbers.py`, `ep28_sympy.py` | PASS (29; 5 checks) |
| `ep29_numbers.py`, `ep29_sympy.py` | PASS (93; 24 checks) |
| `ep210_checks.py` | PASS (80 checks) |
| `units.py` | PASS (185 checks) |
| `problems.py`, `xref_check.py` | PASS |
| `render_check.py` | PASS ("merror": 0); see N1 |

None of the episode scripts opens a text file: they assert their own numbers. So a PASS does not test the chapter text. Two of the wrong numbers of section 3 are asserted as correct by the scripts: `ep26_numbers.py` lines 205-209 and `units.py` lines 234-242 encode the ¼. The caption's "4.38 % above" and the alt text's "1671.7" are not tested by any script. In 9 of the 10 episodes, the drafts `ch02/ep2k.md` differ from the chapter in 6 to 28 lines (rewording at assembly).

## 5. Page images checked (archive.org, full-size leaves, crops where the type is small)

| Item, leaf | Page | Chapter text | Verdict |
|---|---|---|---|
| s1id13206540, 528 | Acta 1688, p. 501 | "in regia Bibliotheca apud Illustrissimum Dominum Hugenium ... coram Domino Colberto" | Agree |
| b30330245, 23, 24, 37 | Papin 1681, pp. 3, 4, 17 | "2/5 of an inch", "as 4 to 25", "about 12 pounds", "about eight times"; the pendulum "every swing makes about a second"; Exp. XII, XIII | Agree |
| s1id13206540, 526 | Acta 1688, p. 499 | "quintam circiter partem aeris ... subduplum"; "15 granis" | Agree |
| s1id13206560, 440, 436 | Acta 1690, pp. 412, 410 | "bis mille libras", "triplicata", "2½ digitos non excedit, sexaginta", "vix 40 libras", "8000"; "quinta circiter pars aeris" | Agree |
| Savery 1702, 76 | p. 64 | "three Lifts of eighteen foot", "3¼ Inch-bore", "forty two shillings", "fourteen pence" | Agree |
| histoiredelacad99laca, 286 | Mém. 1699, p. 114 | margin "comme 1. à 14."; "neuf pouces dix lignes" | Agree |
| same, 286 | p. 114 | the 2 lignes as a "correction for the dilatation of the glass bulb" (1076, 2411) | **Disagree**: "la quantité dont l'air diminuë son ressort en se dilatant pour remplacer le mercure qui monte de B en F, égale à peu près les deux lignes" (I saw the crop) |
| same, 293 | p. 121 | "12 l. 1/2 faisant 1/4 de lieuë" (1140) | **Disagree**: the image prints ¾ (I saw the crop) |
| same, 299 | p. 125 | 70 livres; 754 2/7; 9428 4/7; "11 à 14"; 39 chevaux | Agree |
| same, 296 | p. 124 | "10. pouces & ½" | Undecided. The crop shows a denominator shaped like the 2 of p. 121, and I read ½. The part-reviewer did not decide. N9. |
| nouvellemaniere00papigoog, 26, 27, 28 | 1914 reprint, pp. 18, 19, 20 | "64. pieds", "200. livres", "16.", "32.", "48."; "(6. Dem.)"; "40", "54", "(7.Dem.)" | Agree on every number. The chapter normalizes "rẽpli", "lair" (N11). The reprint is labelled at 1328, 1395 and in notes 27-4 to 27-18. |
| courseofexperime00john_0, 580, 675, 676, 677 | Desaguliers 1744, pp. 467, 532, 533, 534 | "Mr. Newcomen, an Iron-monger, and John Cawley"; "About the Year 1710."; "15 or 16 Strokes"; "about 1/15 of the Atmosphere ... 13 thousand 338" | Agree |
| same, 595 | p. 482 | Newcomen's rule; "between 11 and 12 Pounds upon every superficial round Inch"; 22, 484, 48, 32 hundred, 50 horses | Agree |
| same, 678 | p. 535 | Beighton's table, 15 rows × 7 columns; "14 ℔. 13 ʒ."; "Hen. Beighton, 1717" | Agree; the cylinder block has 9, not 9½, as its smallest value (I saw the crop) |
| jstor-105042, PDF p. 4 | Blake 1751, p. 199 | "ak:AK::an:AN", "(Book 1. Prop. 39.)", "√akcr : √AKCR" | Agree |
| jstor-105363, PDF pp. 9, 10, 19, 73, 74 | Smeaton 1759, pp. 105, 106, 115, 167, 168 | definition of Power; Table I rows 6, 11, 19, 20; "18,3 men, or of 3⅔ horses" | Agree; the 30/7 step is on p. 167, not p. 168 (B11) |

Total: 27 leaves or PDF pages over all ten episodes; 24 agree, 2 disagree, 1 undecided.

## 6. Blocking defects

Each item gives the line, the defect, and the full replacement text. Line numbers are of commit 56d8a16.

**B1. Lines 167 and 209: "at the outer pressure" contradicts $r p_0$ (gap types (d) and (b)).** If the air left were at the outer pressure, its push would be $p_0$. The value $r p_0$ needs (H) and the air filling the cylinder at the outer temperature.
- 167, old: "If a fraction $r$ of the air stays under the piston at the outer pressure, the push on the inner face is $r p_0$ per unit area, and by the same ring sum"
- 167, new: "Assume further that a fraction $r$ of the quantity of air stays under the piston, fills the whole cylinder, and has come back to the outer temperature. Then by the hypothesis (H) of chapter 1, $pV = p_0V_0$, its push on the inner face is $r p_0$ per unit area, the same at every point as in (vii), and by the same ring sum"
- 209, old: "(on the reading that the air left was at the outer pressure when the piston began to move: the print does not state it)"
- 209, new: "(on the reading that the air left fills the cylinder at the outer temperature when the piston begins to move, so that by (H) its push is $\tfrac12 p_0$: the print does not state it)"

**B2. Lines 668 and 786: two wrong statements in §2.3 and §2.4 (gap type (d)).**
- 668, old: "the dashed line is Papin's "subduplum", ½, which lies 4.38 % above 0.4781."
- 668, new: "the dashed line is Papin's "subduplum", ½; 0.4781 lies 4.38 % below it, and ½ lies 4.58 % above 0.4781." Make the same change in the caption string of `code/ch02/figures.py` if the figure prints it, and add 4.58 to `ep23_fifth.py`.
- 786, old: "A libra lighter than the livre, or a pes shorter than the pied, would lower the ratio; the record gives neither."
- 786, new: "A libra lighter than the livre, or a pes longer than the pied, would lower the ratio. A pes shorter than the pied would raise it, because the load on a circle of one pes goes as the square of the pes. The record gives neither."

**B3. Lines 454, 533 and 541: four status labels do not fit (hard rule 5; design 3.6 rule 4).**
- 454, old: "**(2.25) Seven-eighths of water.** [model of the time, later rejected]"
- 454, new: "**(2.25) Seven-eighths of water.** [model of the time, with a calculation]". (The label "later rejected" needs the place and date of the failure, design 3.6 rule 4; the text gives neither.)
- 533, old: "[derivation inside the model: the calculation is not printed; the sentence is quoted as a historical claim]"
- 533, new: "[historical claim: Papin's statement; his calculation is not printed]"
- 541, old: "[derivation inside the model] The full effect is not printed in 1688."
- 541, new: "[historical claim: Papin's estimate, "aestimari circiter"; the method of the "compensatio" is not printed] The full effect is not printed in 1688."

**B4. Line 834, (C5): an assumption that (2.68), (2.69) and (2.72) use is not stated (gap type (b)).** The proof at 847 uses "at $u = 0$ it fills the length $h$".
- Old: "At the start of the down stroke, $u = 0$, its pressure is $p_{a0}$."
- New: "At the start of the down stroke, $u = 0$, the gas fills the whole length $h$ under the piston (the volume of the liquid water and any space below the stroke are not counted), and the pressure of the air is $p_{a0}$."

**B5. Lines 1076, 1140, 1143, 1148, 1151, 1156, 1159 and 2411: two misreadings of Amontons's memoir (page images, p. 114 and p. 121; gap types (d) and (g)).**

(a) The 2 lignes of Exp. I.
- 1076, old: "plus Amontons's correction for the dilatation of the glass bulb: $\gamma = (\text{rise above B}) + (\text{correction})$."
- 1076, new: "plus Amontons's correction for the spring that the air loses when it expands to replace the mercury that rises from B to F ("la quantité dont l'air diminuë son ressort en se dilatant pour remplacer le mercure qui monte de B en F, égale à peu près les deux lignes qui manquent aux dix pouces", p. 114): $\gamma = (\text{rise above B}) + (\text{correction})$, so $\gamma$ is the gain of the spring at a fixed volume of the air."
- 2411, old: "Amontons adds "deux lignes" for the dilatation of the bulb"
- 2411, new: "Amontons adds "deux lignes" for the spring that the air loses as it expands into the tube"

(b) The man's speed. The page prints "¾ de lieuë".
- 1140, old: "faisant 1/4 de lieuë par heures"; new: "faisant 3/4 de lieuë par heures". In the translation of the same line, old: "going ¼ lieue an hour"; new: "going ¾ lieue an hour".
- 1143, old: "Amontons calls this speed "1/4 de lieuë par heures"."
- 1143, new: "Amontons calls this speed "3/4 de lieuë par heures"."
- 1148, old: "- (b) The man's "1/4 de lieuë par heures" at 10 800 pieds an hour: $4 \times 10\,800 = 43\,200$ pieds."
- 1148, new: "- (b) The man's "3/4 de lieuë par heures" at 10 800 pieds an hour: $\tfrac43 \times 10\,800 = 14\,400$ pieds."
- 1151, old: "(b) is 3.44 times (a)"; new: "(b) is 1.15 times (a)".
- 1156, old: "\frac{60 \times 1}{12\tfrac12 \times \tfrac14} = \frac{60}{3\tfrac18} = 19.2 , \tag{2.124}"
- 1156, new: "\frac{60 \times 1}{12\tfrac12 \times \tfrac34} = \frac{60}{9\tfrac38} = 6.4 , \tag{2.124}"
- 1159, old: from "not 6. The disagreement is on p. 121," to the end of the paragraph, "that lieue does not give "1/4 de lieuë" for 10 800 pieds an hour."
- 1159, new: "against "environ la sixieme partie du travail d'un cheval": 6.4 is about 6, so the sentence of p. 121 agrees with its own numbers. The ratio is exactly 6 if a lieue is 13 500 pieds, (c) above. The man's speed gives 14 400 pieds, (b), and the 400 turns give 12 571 3/7, (a). The three lieues differ by at most 14.5 %."
- Follow-on changes: `code/ch02/ep26_numbers.py` lines 205-209 and `code/ch02/units.py` lines 234-242 encode ¼ (19.2, 43 200, 3.44, 3.4); change them to ¾ (6.4, 14 400, 1.1455). The record has the same misreading: EVIDENCE.md line 13021, and the LEDGER row that carries it (grep "1/4 de lieu"). Not-found item 18 (2505) still holds ("Amontons's lieue").

**B6. Line 1251: a printed number from an input other than the one the text writes (gap type (g)).**
- Old: "the factor of the weight is $\tfrac2\pi\cdot\tfrac{76}{75}$ = 0.645, and the horses become 32.24"
- New: "the factor of the weight is $\tfrac{7}{11}\cdot\tfrac{76}{75}$ = 0.645 ($2/\pi$ at $\pi = 22/7$, as in (2.120)), and the horses become 32.24"

**B7. Measured findings: N4 rows missing, items missing, methods misnamed (hard rule 7; design 3.6 rules 5 and 6; gap type (f)).** One defect with eleven parts.
- (a) Line 533, after "The value $\tfrac15$ is a [measured finding: words only]:", add: "(1) measurement equation: none printed; (2) data: none, the word "circiter" only; (3) inference: "subductoque calculo comperi ... solum modo subduplum" (p. 499); (4) uncertainty: method (a), the word "circiter" only, no bound (Notation, N4)."
- (b) Line 804, old: "1. *The measurement equation.* None is printed. In chapter symbols the trial gives a weight $Q$ lifted by a tube of diameter $d$, while the piston descends at the speed at which it descends with that weight: $Q = 60$ libras at $d \le 2\tfrac12$ digiti."
- (b) Line 804, new: "1. *The measurement equation.* None is printed. In chapter symbols, with the weight of the piston and its friction not counted and a slow lift, the weight lifted equals the net force of the air on the piston: $Q = \Lambda(d)\,(1 - p/p_0)$, with $p$ the pressure under the piston ((2.69) below). The trial gives $Q = 60$ libras at $d \le 2\tfrac12$ digiti; it gives no $p$."
- (c) Line 423, old: "Method (d): the pressures are printed as whole numbers, often with "about", and the times to the second; the bound is ±½ air and ±½ s on each reading (Notation, N4)."
- (c) Line 423, new: "Times: method (c), bound from the instrument. Papin counts "how many times the hanging weight will move to and fro", a pendulum whose "every swing makes about a second" (p. 4), so the bound is ±½ swing, about ±½ s. Pressures: method (d), bound from the printed digits. The paper does not describe the positions of the weight on the rod, so (c) is not available; the pressures are printed as whole numbers, often with "about", and the bound is ±½ air (Notation, N4)."
- (d) Line 1141, old: "Method (a) for "environ 25. l." (his word "environ", with no range); method (d) on the other numbers: ±½ livre, ±½ hour."
- (d) Line 1141, new: "Method (d), bound from the printed digits: the word "environ" gives no range, so method (a) does not apply; 25 ± ½ livre, 10 ± ½ hours."
- (e) Line 1175, old: "Method (b), the scatter of repeated values: the 11 and the 24 pouces carrés polishers under 28 livres gave the same pair, 25 and 23. Method (d) on each pull: ±½ livre."
- (e) Line 1175, new: "Method (d), bound from the printed digits: ±½ livre on each pull. Method (b) does not apply, because no pull is repeated under the same surface and load. Method (c) does not apply, because the divisions of the pezon are not described. The 11 and the 24 pouces carrés polishers under 28 livres gave the same pair, 25 and 23."
- (f) N4 line 2410, old: "(d): pressures printed as whole numbers with "about"; times to the second"
- (f) N4 line 2410, new: "(c) for the times (one swing of the pendulum, p. 4); (d) for the pressures, printed as whole numbers with "about""
- (g) N4 line 2416, old: "| Smeaton 1759, Table I (2.233) |"
- (g) N4 line 2416, new: "| Smeaton 1759, Table I (p. 115; the criterion (2.233) is this book's comparison) |"
- (h) N4: insert these rows in the order of the sections:
  - "| Huygens 1673, the air that stays (2.1) | (a), words only ("environ"); (b) and (c) not available: one value, no instrument described | no bound; the trial of 1693, $r = \tfrac12$, (2.8): a separate line |"
  - "| Papin 1688, the fifth of air (§2.3, (2.40)) | (a), words only ("circiter"); no instrument described | no bound |"
  - "| Papin 1690, trial tube (2.61) | (d): "sexaginta" printed as a word; the diameter a bound, "non excedit" | ±½ libra; $d \le 2\tfrac12$ digiti |"
  - "| Amontons 1699, Exp. II (2.126) | (c) as Exp. I; (d) on the pouces of water | ±½ ligne on each reading; ±½ pouce |"
  - "| Amontons 1699, Exp. IV (2.127) | none: no height or time is printed | no bound |"
  - "| Amontons 1699, friction (2.132) | (d) | ±½ livre on each pull |"

**B8. Lines 1085, 1781, 2195, 2351, 2369, 2450, 2465 and 2472: symbols with two meanings that N1 and N6 do not declare (N1 rule 1; hard rule 9).**
- (a) $p_0$. N1 rule 2 and N2 state $p_0$ in airs, so $p_0 = 1$. But $(\Lambda) = p_0A$ (2357), (2.3) at 157 ($p_0 = \sigma\varpi_w H$), (2.21) at 351 ($p_0 a$ = 1.92 lb), (2.22) and the work at 1417 use $p_0$ as a weight per unit area.
  - N1 rule 2, old: "2. Pressure $p$ is stated in **airs**:"
  - N1 rule 2, new: "2. A pressure is stated in **airs** as the ratio $p/p_0$; where a force is computed, $p_0$ is the weight of the outside air on a unit area (livre per square pied, lb per square or round inch), as in $(\Lambda)$, (2.3), (2.21), (2.22) and (2.144). Airs are"
  - N2 row, old: "| $p$, $p_0$ | pressure; pressure of the outside air | airs (rule 2) |"
  - N2 row, new: "| $p$, $p_0$ | pressure; pressure of the outside air | airs as the ratio $p/p_0$; a weight per unit area in force balances (rule 2) |"
- (b) Line 1085: $p_0$ is 41 pouces of mercury, the load of a closed tube, not the outside air.
  - Old: "Let air hold the volume $V_0$ at the pressure $p_0$ and $V$ at $p$, at one temperature. The hypothesis (H) of chapter 1, $pV = p_0V_0$, gives $p = p_0V_0/V$, the rule (1.115) in another form."
  - New: "Let air hold the volume $V_0$ under the load $p_1$ and the volume $V$ under the load $p_2$, at one temperature [definition, used only in §2.6; loads in pouces of mercury, as Amontons gives them; (H) is homogeneous, so the unit does not change the ratios]. The hypothesis (H) of chapter 1, written for two states, $p_2V = p_1V_0$, gives $p_2 = p_1V_0/V$, the rule (1.115) in another form."
  - In the displays that follow (1087-1094), write $p_1$ for $p_0$ and $p_2$ for $p$.
  - N6 line 2450, old: "volume of air at $p$ and at $p_0$, at one temperature (as in chapter 1, (H))"; new: "volume of air under the loads $p_2$ and $p_1$, pouces of mercury, at one temperature (as in chapter 1, (H))".
- (c) $v$ in §2.9 (1781) is a specific volume; N6 gives $v$ only as a speed (§2.7, §2.10).
  - 1781, old: "It fills $nV_c$ at a specific volume $v \le v_g(p)$ by (M1), and $v_g(p) \le v_g(p_0)$ by (M2) since $p \ge p_0$; so $\mu = nV_c/v \ge nV_c/v_g(p_0)$."
  - 1781, new: "It fills $nV_c$ at a specific volume $v_s \le v_g(p)$ by (M1), and $v_g(p) \le v_g(p_0)$ by (M2) since $p \ge p_0$; so $\mu = nV_c/v_s \ge nV_c/v_g(p_0)$."
  - N6 line 2465, old: "| §2.9 | $\mu$, $v_g$, $\rho_w$ | mass of steam a minute; specific volume of saturated steam; density of water |"
  - N6 line 2465, new: "| §2.9 | $\mu$, $v_s$, $v_g$, $\rho_w$ | mass of steam a minute; specific volume of the steam in the cylinder; specific volume of saturated steam; density of water |"
- (d) $x$ in (2.230a) is a height; N6 gives $x$ in §2.10 as the depth of the piston. N6 line 2472, old: "depth of the piston; speed; accelerative force (of cylinders 1 and 2)"; new: "depth of the piston (in (2.230a), height of the weight above its start); speed; accelerative force (of cylinders 1 and 2)". The text change is in B11 (d).

**B9. Lines 1436 and 1441: TeX double subscript in (2.147); the page renders 4 MathJax errors.** In the book's MathJax 3.2.2 in headless Chrome, the page shows 4 elements with `data-mjx-error="Double subscripts: use braces to clarify"`, all from these two lines. `render_check.py` reports 0, because it counts `mjx-merror` elements, which the SVG output does not make (N1).
- 1436, old: "\frac{1}{\xi_2-\xi_1}\int_\xi_1^\xi_2 f(V)\,dV < \frac{f(\xi_1) + f(\xi_2)}{2}. \tag{2.147}"
- 1436, new: "\frac{1}{\xi_2-\xi_1}\int_{\xi_1}^{\xi_2} f(V)\,dV < \frac{f(\xi_1) + f(\xi_2)}{2}. \tag{2.147}"
- 1441, old: "so $\int_\xi_1^\xi_2 e\,dV > 0$"
- 1441, new: "so $\int_{\xi_1}^{\xi_2} e\,dV > 0$"
- Then rebuild `chapter02.html`.

**B10. Lines 1713, 1743, 1797, 1825, 1889, 1895 and 2564: §2.9 (gap types (b), (g); hard rules 5, 6).**
- (a) Line 1713: (ii) of (2.181) is proved for an integer $d$ and is applied to fractional bores; the smallest bore is 9, not 9½ (p. 535, leaf 678).
  - Old: "The Griff cylinder of p. 482 has $d$ = 22 inches, and the cylinders of Beighton's table (p. 535) run from 9½ to 40 inches; (ii) holds for all of them."
  - New: "The Griff cylinder of p. 482 has $d$ = 22 inches, and the cylinders of Beighton's table (p. 535) run from 9 to 40 inches, some in fractions of an inch (9½, 11¾, 13¾). For a diameter that is not a whole number, write $d^2 = 10q + \rho$ with $q = \lfloor d^2/10 \rfloor$ and $0 \le \rho < 10$; the first form of (2.181) holds with the same proof, and $6\rho < 60 < 64 \le d^2$ for every $d \ge 8$, so (ii) holds for all of them. The rule of p. 482, "cut off the last Figure", is printed for a whole number only."
  - Line 2564 (Solution 2.3), old: "from 9½ to 40 inches"; new: "from 9 to 40 inches".
- (b) Line 1743: an assumption used and not stated.
  - Old: "read as 14 lb 13 oz = 237/16 lb (see (2.186)), the excess is"
  - New: "read as 14 lb 13 oz = 237/16 lb (see (2.186)), and with the "superficial Inch" of p. 535 taken as the square inch of p. 533 [assumption: Beighton does not equate the two; read as a round inch, his atmosphere would be 14.8125 × 4/π = 18.86 lb on a square inch, 38.40 inches of mercury by the modern densities of the chapter head, a height that no barometer at sea level reads], the excess is". (18.8600 and 38.399 are my computation, with mercury 13 595.1 kg/m³; add them to `ep29_numbers.py`.)
- (c) Lines 1797 and 1825: counts that the reader cannot recompute. After line 1804 ("...as decimal hogsheads."), insert the left block of p. 535 as the script `ep29_numbers.py` section E holds it (the reading of leaf 678, confirmed by the part-reviewer on the image):

```
The left block as printed (p. 535; the last two columns are hogsheads and gallons):

| Bore (in) | Gallons in a yard | Gallons a stroke | lb in a yard | Gallons a minute | a minute (hhd, gal) | an hour (hhd, gal) |
|---|---|---|---|---|---|---|
| 12 | 14,4 | 28,8 | 146 | 462 | 7, 21 | 440, 0 |
| 11 | 12,13 | 24 | 123,5 | 338 | 6, 20 | 369, 33 |
| 10 | 10,02 | 20,04 | 102 | 320 | 5, 5 | 304, 48 |
| 9 | 8,12 | 16,2 | 82,7 | 259,8 | 4, 7 | 247, 7 |
| 8½ | 7,26 | 14,5 | 73,9 | 232,3 | 3, 43 | 221, 15 |
| 8 | 6,41 | 12,8 | 65,3 | 205,2 | 3, 16 | 195, 22 |
| 7¾ | 6,01 | 12,2 | 61,2 | 192,3 | 3, 2 | 182, 13 |
| 7½ | 5,66 | 11,3 | 57,6 | 181,1 | 2, 55 | 172, 30 |
| 7 | 4,91 | 9,8 | 50,0 | 157,1 | 2, 31 | 149, 40 |
| 6½ | 4,23 | 8,4 | 43,0 | 135,3 | 2, 9 | 128, 54 |
| 6 | 3,61 | 7,2 | 36,7 | 115,5 | 1, 52 | 110, 1 |
| 5½ | 3 13 | 6,2 | 31,8 | 99,2 | 1, 36 | 94, 30 |
| 5 | 2,51 | 5,0 | 25,5 | 80,3 | 1, 7 | 66, 61 |
| 4½ | 2,02 | 2,4 | 20,5 | 64,6 | 1, 1 | 60, 60 |
| 4 | 1,6 | 3,2 | 16,2 | 51,2 | 0, 51 | 48, 51 |

<!-- code: code/ch02/ep29_numbers.py, E -->
```

  Before the table is inserted, check the comma or point of each cell against leaf 678: the script stores the cells with points, and some cells may print a point.
- (d) Line 1889: the label puts a second-hand figure inside a measured finding.
  - Old: "**(2.197) The four items.** [measured finding: the equal times observed by Bélidor; the coal stated without a named source]"
  - New: "**(2.197) The four items.** [measured finding: the equal times of rise and descent, observed by Bélidor, with no number] The other figures of this list are not measured: the 15 strokes are a rule, the 155 muids an inference from it (Notation, N4), and the coal is stated without a named source; they are second-hand figures, (2.198)."
  - Line 1895, old: "*Item 3, the inference, in Bélidor's words.* "Quand"; new: "*Item 3, the inference, in Bélidor's words.* The inferences quoted rest on the rule of 15 strokes: "Quand". (The part-reviewer did not view leaves 412 to 414, so this review does not state whether Bélidor draws an inference from the equal times.)"

**B11. Lines 1993, 2063, 2195 and 2313: §2.10 (gap types (b), (g)).**
- (a) Line 1993: the case proved for step B3 does not meet the conditions of (2.223a). After "...and the steam that condenses during the stroke changes its quantity." add: "In this case $p_r(s) \to \infty$ as $s \to 1$, so $f$ is not continuous at $s = 1$. (2.223a) and (2.223c) apply to it only on a stroke that ends at a depth $s_1 h$ with $s_1 < 1$, the same $s_1$ for the two cylinders; $h_1$ in (2.223a) is then that depth [assumption]."
- (b) Line 2063, old: "friction is left out, as Blake leaves it out. [assumption]"; new: "friction is left out, as Blake leaves it out; the weights of the piston and of the beam are left out of the force (Blake's "pillar of water" names no other weight). [assumption]"
- (c) Line 2195, old: "continuous in the height $x$; $g$ is the acceleration of a falling body; the body starts at rest."
- (c) Line 2195, new: "continuous in the height $x$ of the body above its start (in this result only, $x$ is a height, not the depth of a piston); $g$ is the acceleration of a falling body; the body starts at rest and rises ($v > 0$) on $(0, z)$; at $z$ itself the identity holds by the continuity of both sides, also when $v(z) = 0$."
- (d) Line 2313, old: "($30/7 = 4.28$, whose square is 18.37, printed "18,3"; $18.3/5 = 3.66 = 3\tfrac23$.)"
- (d) Line 2313, new: "Smeaton, p. 167: "dividing 30 by 7 we shall have 4,28, the square of which is 18,3"; the 7 feet is his round radius of "The enlarged sails in their best position". ($30/7 = 4.286$, whose square is 18.37; $18.3/5 = 3.66 = 3\tfrac23$.)" Check the quote on p. 167 (jstor-105363, PDF p. 73) before the change; the part-reviewer read it there and I did not view it.

## 7. Non-blocking defects

- N1. `code/ch02/render_check.py` line 21 counts `mjx-merror` elements. MathJax 3 SVG output marks a TeX error with the attribute `data-mjx-error` and makes no `mjx-merror` element, so the check printed PASS over 4 errors (B9). Use `document.querySelectorAll('[data-mjx-error]').length`. The ch01 check may have the same fault.
- N2. The episode scripts read no text (section 4). Add one script that greps `chapter02.md` for each number that the scripts assert, as ch01 N4 proposed.
- N3. Line 366, Lemma (2.22): the balance of moments is proved in general. Use "[exact theorem with its conditions]; the numbers with Boyle's 12 lb: [comparison by this book]", and the same at line 42.
- N4. Lines 819 and 823, (2.64) and (2.65): a ratio of two design figures and a ratio of two reported times are comparisons. Use "[comparison by this book]".
- N5. Line 855, (2.68)(b): "is zero at $u^*$" needs $0 < u^* < 1$. Add "(if $p_{a0} < p_0 - p_v$)".
- N6. Line 1754: the label [measured finding] of (2.184) stands after the display, as the chapter does for other displays; optionally move it to "**Item 1, the measurement equation.**". Line 2226: move [measured finding] of Table I to the statement line, and insert "the number of the row (N°)," at the start of the list of "13 numbered columns" (the list has 12 items). Lines 2322 and 2324: the label of (2.239) is after a paragraph that follows its display; move line 2322 after 2324.
- N7. Lines 1802 and 1809: (2.187) carries two labels, [design figure] for the table and the derivation of $G(d)$. Give $G(d)$ its own number, (2.187a).
- N8. Line 1781, (M3): $v_g$ = 1.6718 m³/kg is the value at 100 °C (101.418 kPa); at 101.325 kPa it is about 1.673. The bound uses 999.972 kg/m³ because it is the largest density of liquid water. State both reasons. The conclusion does not change.
- N9. Line 1206: "The slip of 2 lignes is in the addition." This depends on the fraction of p. 124, "10. pouces & ½". The image is faint. I read ½, the same shape as the 2 of p. 121, but the part-reviewer did not decide. With ⅓, the sum is exactly 6 p 4 po 10 li, and 73½ − 63⅙ = 10⅓. Add to the line: "(the denominator is faint on the page image, leaf 296; with ⅓ the addition is exact)".
- N10. Lines 1777-1779: the 16 strokes are part of Beighton's data (line 1757), but the text takes them as exact. Method (d) on both readings gives $\beta \in$ [2350.9, 3058.7] (my computation: 15.5 × 113 × 282/(5.5 × 38.2) and 16.5 × 113 × 282/(4.5 × 38.2)). The conclusion does not change. Either apply (d) to $n$, with the follow-on in 1781, N4 2413, Not found 36 (2523) and the Fig. 2.30 caption, or say why the 16 strokes are a design rate (p. 535, "that it may make about 16 Strokes").
- N11. Line 1502: a Layer 1 gap is named as "(gap)" in a sentence, and line 1465 states one with no label; write each as "Gap: ...". Lines 1375 and note 27-12: the quote of p. 18 normalizes "rẽpli", "lair" and "soutiendra, que". State the normalization once in the note.
- N12. Rounding and alt text: line 1832, "1671.7", should be 1671.8; line 2163, "≤ 1.375", should be "≤ 1.376" (1.37541, an upper bound); line 2283, "686/704 = 38/39", should be "≈" (0.97443 against 0.97436).
- N13. Code comments missing (hard rule 8) at lines 61, 63, 65, 70, 74, 330, 383, 443, 896, 1045, 1285, 1338, 1493, 1497, 1533, 1553, 1645, 1804, 1838, 1891, 1909 and 2170. Each number is computable from the text. Add the comment that names the script section, or a check where none exists ("180 years" at 1493 and 1497; "about 100 years" at 1553; "139 years" at 896).
- N14. Local letters that N6 declares with different meanings in different sections ($\mu$, $Q_w$, $\tau$, $w$, $R$, $c$, $\rho$, $q$, $u$, $\theta$, $g$ in §2.1): N6 allows this, as ch01 N7 did. Add §2.1 to the N6 row of $g$ (2437). Add to N6: $W_{\text{Papin}}$, $W_{\text{void}}$, $s^*$, $u^*$ (§2.3, §2.4); $\theta$, $s_0$ of the proof of (2.223c); $z_h$ (2159); $V_1$, $V_2$ of the proof of (2.147); $p_{\rm top}$ at 157 (chapter 1, (M−)). In N6 line 2448, $\gamma$ is the gain of Exp. I, not a quantity of the Problème; in 2451, $\lambda$ is the lieue in pieds (1277), not "a ratio".
- N15. Line 32, U1: "[measured finding: use of work]" has none of the four items, and N3 states that no value is a barometer reading. Use "[historical claim: use of work]".
- N16. Line 1057 (§2.6 Situation, "nearly two months"): 31 August 1663 to 11 October 1705 is 42 years and 41 days. Line 1500: "51 years" holds only if Gerland's 1708 is the modern year; line 1514 keeps both readings. Write "51 years (50 if the date is 1708/9)".
- N17. Line 2061: "same diameter, same piston, same mass" holds in the model of (2.223b) only if $m_w = 0$, since $k = \ell/h$ differs for MN and mn. Add that clause.
- N18. Line 1101, Exp. II: a fall below the mark B is a difference of two levels, so by the rule of Exp. I its bound is ±1 ligne, not ±½.
- N19. Line 1541 and line 1636 (axis E, reported here because the image was open): p. 532 item 6 and p. 533 ("which I thought very well worth mentioning here") also speak in Desaguliers's own voice, and the N. B. stands in the middle of p. 533, not at its end.

## 8. Overall, axis P

Sample of 10, taken by a rule fixed before the count: the first ten rows of the table "Results that the chapter proves" (lines 40-49): (2.3), (2.4), (2.22), (2.45)/(2.46), (2.63), (2.69), (2.119), (2.144), (2.181), (2.184)/(2.185). Each has a derivation in the book, so `r = 1`.

Gaps in the sample:
- (2.3): 1, type (d): its consequence at 167 (B1).
- (2.45)/(2.46): 1, type (d): the caption of the figure of (2.46) prints a wrong percentage (B2).
- (2.69): 1, type (b) (B4).
- (2.181): 1, type (b): the domain is extended to fractional $d$ (B10 (a)).
- The other six: 0. (2.184) has all four items; N10 is a judgment and is not counted.

`g = 4/10 = 0.4`.

Over the whole chapter the part-reviewers count about 30 gaps over about 127 derived results, `g` ≈ 0.24. The largest single defect is outside the sample: the misread ¾ of p. 121 makes three numbers and one conclusion of §2.6 wrong (B5).

Score: 3 (`r = 1`, `g = 0.4 <= 2`, not 4 because `g > 0`). After B1, B2, B4 and B10, the sample has `g = 0`, which is score 4.

Verdict for axis P: **FAIL**, until the 11 blocking defects are repaired.
- B1, B2, B4, B10 and B11 are proof defects or unstated assumptions.
- B5 and B6 are wrong numbers.
- B3 and B7 break hard rules 5 and 7.
- B8 breaks N1 rule 1.
- B9 breaks the display of (2.147).

Blocking: 11. Non-blocking: 19.
