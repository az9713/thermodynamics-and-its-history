# Review A of chapter 12: axis P (proofs, measured findings) and the numbers

Reviewer: independent model (Sonnet 5.5), working alone, no sub-agents. File reviewed: `ch12/chapter12.md` (2339 lines; `ch12/chapter12.html` is generated from it). Line numbers are lines of `chapter12.md`.
Rules applied: `PIPELINE.md` "Rules for every agent" and stage V; `BOOK-DESIGN.md` Part 2, axis P. Form: `ch10/REVIEW-A.md` and `ch03/REVIEW-A.md`.
Scope given: axis P, the numbers, every proof step, every derivation layer label, every computed number, Problems 12.1 to 12.9 and Solutions 12.1 to 12.9.

Verdict: **FAIL on axis P until B1 is repaired; 1 blocking defect, 9 non-blocking items.** Axis P score by the rubric: **3 now** (r = 1 in the sample; g = 0.2 gaps per derived result, which is at most 2). The score is **4 after B1 and N2**, because r = 1 and g = 0 in the sample.
- B1: lines 1698 and 1702 have the control sequence `\gammax` (3 times). It is not a LaTeX command. The formula of Case 2 of the note of 1838, (12.441) and its odd and even parts, does not render. The fix is `\gamma x`. The mathematics under it is correct (I derived it again, section 1).
The repair is 3 text edits in `chapter12.md` and one rebuild of the HTML. No date, no number, no proof and no Problem changes. Every date, weekday, interval and age that I recomputed agrees (119 date checks, 0 differences). Every Solution agrees.

## 0. Method

- I read the chapter from the head to Solution 12.9 and into the notes: the head and results table, sections 12.1 to 12.9, N1 to N6, Not found, Problems and Solutions, and the notes up to about line 2037 (the notes start at line 1991).
- I recomputed with my own Python (`datetime`, `itertools` corner enumeration over the half-units of all printed inputs, `statistics`) in `~/AppData/Local/Temp/claude/s/ch12-review/`. The scripts are `c_dates.py`, `c_121_122.py` and `c_124_126.py`. I did not copy numbers from the scripts of the chapter. I also recomputed by hand the proofs listed in section 1 and all nine Solutions.
- I ran the scripts of `code/ch12/` that write nothing (section 4). I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py` or `figures.py` (`figures.py` writes the SVG files).
- I compared a sample of quotes and numbers with page images of archive.org (section 5): 4 pages, 4 different documents or volumes.
- `git status --short` at the end: the three untracked entries `c141.jpg`, `l357.jpg`, `p36.jpg`, none of them mine. At the start there were also `ch11/ep113.md`, `ch11/ep114.md` and two `code/ch11/` scripts as untracked entries. They are committed now (commit `a0c61ac`, by another agent). I changed no file of the project except this review.
- I wrote only this file. I did not commit.

## 1. Results and proofs: verdicts

| Group (equations) | Section | Verdict | Evidence |
|---|---|---|---|
| Air thermometer against mercury, table of eight rows (-36 to 360 degrees) | 12.1 | Correct | corner bound of each air value from V (half-unit 0.00005): all 8 printed air temperatures inside (D); 148.6933 against print 148.70, 292.6933 against 292.70 |
| Dilatation of mercury, N = 5550.51 (bound 5544.75 to 5556.28); 1/N = 0.00018016 | 12.1 | Correct | corners of r, s1, s2 over 5e-6 |
| Comparison of the two scales at 200 and 300 degrees (204.61 and 314.15) | 12.1 | Correct | 5550 x 200/5425, 5550 x 300/5300; bounds 204.571 to 204.646 and 314.093 to 314.209 |
| The eight low-temperature pairs: means -32.4525 and -32.42, differences, rise of 6.61 | 12.1 | Correct | differences -0.11, 0.12, 0.09, -0.14, -0.09, -0.22, 0.13, -0.04; mean difference -0.0325 |
| Hydrogen volumes: 0.0055, 0.0024, 0.0027 (0.129 and 0.377 per cent) | 12.1 | Correct | from 2.1003, 2.0948, 2.1027, 2.0976 |
| Law of cooling: the functional equation (12.43) and (12.43a) (Cauchy), F' = n a^theta | 12.2 | Correct; N1 | every step checked: F'(theta+h) = g(h) F'(theta); y(0) = 1; y(x) = y(x/2)^2; continuous solution of y(theta+h) = y(theta) y(h) is y = a^x. The parenthetical on F' >= 0 is incomplete (N1) |
| Base a = 1.165^(1/20) = 1.0076653; bounds 1.00764 to 1.00769; 1.0077^20 = 1.1658 | 12.2 | Correct | `c_121_122.py` |
| Newton against the vacuum form: 2.037 x (1.165^k - 1) table (2.037, 2.373, 2.765, 3.221, 3.752) and slope 0.0155546 | 12.2 | Correct | |
| Richmann ratios 3.217 and 6.144; the vacuum-form ratios 3.146 and 6.235 | 12.2 | Correct | |
| psi = 2.374/0.416 = 5.7067 (bound 5.6987 to 5.7148); b = ln 2.35 / ln 2 = 1.2327 (bound 1.2296 to 1.2357); 2^1.233 = 2.3506 | 12.2 | Correct | |
| Ratios of table 12.7: A/B = 2.109, 2.121, 2.101, 2.118, 2.115; A/C = 3.784, 3.815, 3.802, 3.801, 3.767 | 12.2 | Correct | `c_121_122.py` |
| Table of R, the ratio bare/silvered, 13 rows from 260 to 10 degrees, and the model (A+B)/(A/psi+B) | 12.2 | Correct | model values 2.228, 2.156, 2.029, 1.974, 1.925, 1.882, 1.845, 1.814, 1.792, 1.782, 1.79, 1.846, 1.934 against printed 2.228, 2.151, 2.021, 1.985, 1.914, 1.898, 1.795, 1.817, 1.789, 1.787, 1.812, 1.833, 1.947 |
| Shape of R: between 1 and psi, tends to psi at both ends, has a smallest value | 12.2, line 538 | Correct with a gap | the existence of a minimum follows; "falls and rises again" needs B/A to have one maximum. The book does not prove it (N2) |
| Table 12.10: gas and solid parts; gas minus vacuum part (14.04 - 8.56 = 5.48 etc.) and the ratios 2.026, 1.953, 1.898, 1.863, 1.846 | 12.2 | Correct | all 10 differences agree with print |
| Petit's work: the force vive f = 2Mx(u - x), maximum M u^2/2 at x = u/2, f'' = -4M | 12.3 | Correct | |
| Layer 2 of the shock term M_red (u-x)^2 (line 698) | 12.3 | Correct with a typo | the text writes `\mu \to M` where the reduced mass is named M_red (N3) |
| Dates of Petit and Dulong (births, prize, sitting, death, election, funeral): weekdays, intervals, ages | 12.3 to 12.9 | Correct | `c_dates.py`: 119 checks, 0 differences |
| Water paper of 1820: xi, shares, mean, bounds | 12.4 | Correct | section 3 below |
| Old number 13.27 from 200 x 0.07321/1.10359; the choice of 0.07321 against OCR 0.07521 | 12.4 | Correct | 13.2676 (flag H); 13.6301 for 0.07521 is not 13.27 |
| Mixture rule: f = 0.4843 per cent of air by volume | 12.4 | Correct | (0.07321 - 0.0687)/(1 - 0.0687) |
| Table of 13 atomic heats, c x m, platinum 0.350424 against print 0.3740 | 12.5 | Correct | `ep125_numbers.py` PASS (58 checks); page image checked (section 5) |
| Weights of the memoir against the Essai: 12 ratios, 9 of 12 factors inside the bound; 6^13 = 13 060 694 016; one assignment reaches 1.04188 | 12.6 | Correct | ratios and bounds recomputed (section 3); `ep126_numbers.py` PASS (93 checks) |
| Dulong's pipe: k = (333/279.29)^2 = 1.4216; compression 0.421 | 12.7 | Correct | see N4 for the two readings of the bound |
| Steam commission: e = (1 + 0.7153 tau)^5; Boyle series III, pV identity, inverse and sensitivity | 12.8 | Correct | `ep128_numbers.py` PASS (91 checks); the identity and the inverse derived again |
| Note of 1838: Rumford's artifice, Case 1 (Newton, linear rise) and Case 2 (vacuum, linear rise), (12.440), (12.441) | 12.9 | Correct; **B1** | the net heat is zero for every odd f; Case 2 series c tau/(2 delta) (gamma^2 delta^3/3 + gamma^4 delta^5/60 + ...) derived again; the formula does not render |
| Percentages of the residue: 1.01, 1.52, 2.51 per cent for delta = 2, 3, 5 | 12.9 | Correct | first-order 2 gamma delta/3 with gamma = 0.007636 |
| Problems 12.1 to 12.9 and Solutions 12.1 to 12.9 | end | Correct | all 9 derived again; `problems.py` PASS (82 checks) |

## 2. Measured findings: the four items

The chapter has these measured findings, each labelled [measured finding]: the air-mercury table (12.1), the cooling tables of Dulong and Petit (12.2), the weights of Petit's work (12.3), the three weighings of the water (12.133), the atomic heats and their products (12.5), the pipe and the speeds of sound (12.302), the steam tables and Boyle series (12.8). I checked the four items for each.

| Finding | Measurement equation | Data | Inference | Uncertainty |
|---|---|---|---|---|
| Air against mercury table | Present: T_air from V (12.1) | Present: 8 rows | Present: the authors' conclusion, with the book's counterpart | Bound from the printed digits (D) |
| Cooling tables | Present: R, A + B form | Present | Present, Layer 1 and Layer 2 | Half-unit bounds on psi and b |
| Water, three weighings (12.133) | Present: xi = 100 (M_w - M_O)/M_O (12.132) | Present: p. 389 | Present: the authors' words, then the book's comparison | Present: data bound per row, spread 0.183 (13.9 half-widths), SE 0.0585 |
| 13 atomic heats | Present: product c x m | Present | Present: the memoir's sentence (p. 405) | Present: flags H, U, D per row |
| Pipe, k | Present: (v_0/v_N)^2 (12.300) | Present: 279.29 and 333 | Present | Present, both readings (N4) |
| Steam, Boyle | Present | Present | Present | Present |

I found no missing item. Gap type (f) count: 0.

## 3. Numbers recomputed (my own code, half-units of all printed inputs)

12.1 and 12.2 (`c_121_122.py`):
- Air temperature from the volume V = 1 + alpha t: 100 (V - 1)/(1.3750 - 1) gives -36.000, 0, 100, 148.693, 197.040, 245.040, 292.693, 350.000. Prints: -36, 0, 100, 148.70, 197.05, 245.05, 292.70, 350.00. All 8 prints are inside the corner bound (flag D). Example: 197.04 with bound 197.000 to 197.080 and print 197.05.
- Mercury dilatation: N = 100 (r - s1)/(s1 - s2) = 5550.51, bound 5544.75 to 5556.28; 5550 is inside. Straight-line values 5550 x 200/5425 = 204.608 (bound 204.571 to 204.646) and 5550 x 300/5300 = 314.151 (bound 314.093 to 314.209). The interpolation 300 + (300 - 292.70)/(350 - 292.70) x 60 = 307.644.
- Base of the memoir: a = 1.165^(1/20) = 1.0076653; 1.1645^(1/20) = 1.0076437 and 1.1655^(1/20) = 1.0076869; 1.0077^20 = 1.16580. psi = 5.70673 (bound 5.69868 to 5.71480). b = 1.23266 (bound 1.22959 to 1.23573).
- Table of 12.7 ratios A/B: 2.109, 2.121, 2.101, 2.118, 2.115. With half-unit 0.005 on both entries of each row the five intervals have no common point (largest lower end 2.1188, smallest upper end 2.1043). The chapter does not claim a constant ratio. A/C: 3.784, 3.815, 3.802, 3.801, 3.767.
- Table of R: the model (A + B)/(A/psi + B) with mu = 2.61, eta = 0.00857, psi = 5.707, b = 1.233 gives the 13 values listed in section 1. The printed ratios and the model agree within 0.05 in all 13 rows (largest difference 0.05 at 120 degrees: 1.795 against 1.845; next 0.022 at 40 degrees).

12.4 (`c_124_126.py`):
- xi per row: 12.43324 (bound 12.42005 to 12.44643), 12.60155 (12.59174 to 12.61137), 12.41814 (12.40526 to 12.43102). Prints 12.434, 12.601, 12.418: rows 1 and 2 are outside the half-unit and inside one unit (0.00076 and 0.00055 against 0.0005), as the chapter states.
- Shares: oxygen 88.94167, 88.80872, 88.95361; hydrogen 11.05833, 11.19128, 11.04639. All 6 prints are inside the half-unit of their last digit.
- Mean of printed xi 12.484333; print 12.488 is 0.003667 above; bound of that mean 12.48383 to 12.48483 (print outside, a real difference). Mean of computed xi 12.48431; data bound 12.47235 to 12.49627 (print inside, D). Pooled ratio 12.49585; mean of oxygen shares 88.90134 gives 12.48425; mean of printed oxygen shares 88.90167 gives 12.48383; median 12.434. The text gives 12.4959, 12.4838, 12.4838, 12.434: agrees.
- Spread 0.183 = 1.465 per cent of 12.488; half-width of row 1 bound 0.01319; ratio 13.86; sd 0.10135; SE 0.05852; (13.27 - 12.488)/SE = 13.36 (text 13.4). Mean without the second weighing 12.426.
- Old number: 13.27 - 12.488 = 0.782; 0.782/12.488 = 6.262 per cent, 1/15.97; 0.782/13.27 = 5.893 per cent, 1/16.97; 1/12 = 8.333 per cent; 1/15.97 and 1/16.97 are 24.86 and 29.3 per cent below 1/12. The oxygen share: 88.2846 old, 88.8984 new, rise 0.6137; the letter 88.94 is 0.6554 above 88.2846, which is 0.7423 per cent.
- Densities: 200 x 0.07321/1.10359 = 13.2676; 200 x 0.0687/1.1026 = 12.4615; with 0.0688, 12.4796; oxygen only 13.2795; hydrogen only 12.4503; fall of the density of oxygen 0.0897 per cent; of hydrogen 6.160 per cent. Direct density 0.6276/9.1358 = 0.068697 (bound 0.068691 to 0.068703). 12.488 x 1.1026/200 = 0.068846; difference (0.068846 - 0.068697)/0.068697 = 0.2177 per cent, which is the 0.218 per cent of the text (with the rounded 0.0687 as the base it would be 0.213 per cent; the text uses the unrounded direct value).
- Air fraction f = 0.004843 (0.48 per cent); with 1 per cent: 0.0780.
- Letter against paper: xi = 100 x 11.06/88.94 = 12.43535 (bound 12.4290 to 12.4417); atom 6.2177; density from (12.136) 0.06856; the letter 0.0695 is 1.38 per cent above it; the oxygen density that would fit is 1.1178. 0.0695/0.0687 = +1.1645 per cent and 0.0695/0.0688 = +1.0174 per cent.
- Essai: 112.435 - 100 = 12.435; 12.488 - 12.435 = 0.053 (0.424 per cent); atom 6.2175, 0.0265 below 6.244. 1/0.0624 = 16.0256.

12.6 (`c_124_126.py`):
- The 13 ratios and data bounds (half-unit of each printed digit): bismuth 0.7498 (0.7495 to 0.7501), lead 0.5002 (0.5000 to 0.5004), gold 0.5000, platinum 0.9183 (0.9179 to 0.9188), tin 0.4998, silver 0.2497 (0.2495 to 0.2499), zinc and tellurium 0.4997, copper 0.5000, nickel 0.4990 (0.4983 to 0.4997), iron 0.5000, cobalt 0.3333, sulphur 0.9997 (0.9994 to 0.9999). The factor is outside the bound for silver, nickel and sulphur only: 9 of 12 inside, as the text says. Largest distance 0.204 per cent (nickel).
- Platinum: 8.17 per cent below 1 (11.16/12.15226 = 0.91835; 1 - 0.91835 = 8.165 per cent); with 11.9108 the ratio is 0.9801 (1.99 per cent below 1).
- z' = ratio x z: 1.500, 1.000, 1.500, 1.999, 0.499, 0.999, 0.999, 1.000, 0.998, 1.500, 0.667, 1.000. Seven whole, five not, as the text says.
- Products at the factor: 13.3035, 12.945, 12.430, 7.3534, 6.758025, 4.03225, 3.95695, 3.69755, 3.39215, 2.460, 2.01166. Rounded and truncated columns of 12.244 agree. The print is the truncation in silver, nickel and sulphur.
- 6^13 = 13 060 694 016. I did not re-enumerate the 6^13 assignments or the 20 000 shuffles; I reran the script of the chapter (section 4).

12.9: first-order and exact percentages of the residue, see N5. Exact ratios 1.0130, 1.5156, 2.5132 per cent for delta = 2, 3, 5 (the text gives 1.01, 1.52, 2.51); with the base 1.0077 the value at delta = 3 is 1.5224 (text 1.52).

Dates (`c_dates.py`): weekdays, intervals in days and ages (y m d) of Petit, Berzelius and Dulong, all given in the chapter: 119 checks, 0 differences. Examples: Monday 12 April 1819 to Wednesday 21 June 1820 = 436 days; to Thursday 15 February 1821 = 675 days; death to Monday 27 January 1823 = 950 days; Petit was 28 years 8 months 19 days old at death; 5 April 1817 is 2 years 5 months 4 days after 1 November 1814 and 2 years 4 months 6 days after 30 November 1814; 15 January 1819 is 144 days after 24 August 1818; 25 March to 13 May 1819 = 49 days.

## 4. Scripts of `code/ch12/` (the ones that write nothing)

| Script | Result |
|---|---|
| `xref_check.py` | PASS. 21 citations of (12.1) to (12.9) name an anchor. "numbers out of order (28)" is information, not an error (N6) |
| `symbol_scan.py` | PASS, 0 undeclared uses |
| `problems.py` | PASS, 82 checks |
| `units.py` | PASS. All-inputs flags: s4 1, s5 1 (the two rows with no flag H, U or D) |
| `ep121_numbers.py` | PASS, 156 checks |
| `ep122_numbers.py` | PASS, 198 checks |
| `ep122_sympy.py` | PASS, 28 checks |
| `ep123_numbers.py` | PASS, 70 checks |
| `ep124_numbers.py` | PASS, 98 checks |
| `ep125_numbers.py` | PASS, 58 checks |
| `ep126_numbers.py` | PASS, 93 checks (factors inside the data bound: 9 of 12) |
| `ep127_numbers.py` | PASS, 130 checks |
| `ep128_numbers.py` | PASS, 91 checks |
| `ep129_numbers.py` | PASS, 148 checks |
| `figures.py` | Not run (it writes the SVG files) |

The scripts all pass although B1 exists. The reason: the scripts check numbers and not the LaTeX of the prose. The `symbol_scan.py` script does not catch an undefined control sequence. I suggest one added check in `symbol_scan.py` or in `render_check`: a grep for `\\[a-zA-Z]+[a-z]` that is not in a list of known commands. It is not required for the repair.

## 5. Records checked against archive.org page images

I fetched 4 page images with `/download/ID/page/nN_w1000.jpg` and read them.

| Page | Item and route | What the chapter says | What the image shows | Verdict |
|---|---|---|---|---|
| Annales tome 15, p. 389 (Berzelius and Dulong, 1820) | `annales-de-chimie-et-de-physique-vol-15`, n406 (= page + 17) | the table of 3 weighings: 8.051, 10.832, 8.246; 9.052, 12.197, 9.270; xi 12.434, 12.601, 12.418; shares 88.942/11.058, 88.809/11.191 (page "11,19" with the last digit faint), 88.954/11.046; "Moy^e 12,488"; "M^e 88,9 ... 11,1"; the sentences "la plus grande partie de l'eau formee etait recue a l'etat liquide ...", "On voit facilement de quelle precision ...", "au lieu de 13,27, nombre adopte : ce qui fait presque un douzieme de difference" | all agree. The second oxygen weight reads 10,832 (the scan is poor: the OCR reads 10,892; 10.892 gives xi = 11.98, not 12.601, so 10.832 is right) | Agrees |
| Annales tome 10, p. 403 (Petit and Dulong, 1819) | `s3id13207780`, n406 | table of 13 rows; platinum 0,0314 / 11,16 / 0,3740; footnotes (1) water = unit, (2) oxygen = 1 | all agree. Also: bismuth 0,0288 / 13,30 / 0,3830; cobalt 0,1498 / 2,46 / 0,3685; sulphur 0,1880 / 2,011 / 0,3780; 0.1880 x 2.011 = 0.378068 (print 0.3780, truncation as the chapter says) | Agrees |
| Annales tome 10, p. 405 | `s3id13207780`, n408 | the law "Les atomes de tous les corps simples ont exactement la meme capacite pour la chaleur"; "on est autorise a en conclure la loi suivante :"; "nous avons du nous decider en faveur de celle qui etablissait la relation la plus simple entre les elemens que nous comparions" | all three agree word for word | Agrees |
| Annales tome 16, p. 335 (Biot's notice) | `s3id13207840`, n338 | "Seize mois apres son mariage, sa femme tomba malade, et elle mourut le 5 avril 1817. Petit n'en avait pas eu d'enfans."; "le 21 juin 1820, a l'age de vingt-neuf ans"; the monument and its inscription | all agree. The quote of line 1189 stops at "et un pere" and the page continues "dont il faisait la gloire et la consolation" (N7) | Agrees, with N7 |

Notes on the route: for the Wellcome items `s3id...` the route index N equals page + 3 (leaf = page + 4 is a 1-based leaf number, and the route is 0-based). For the Bavarian item the route index equals page + 17, the same as the leaf rule. `CH12-PLAN.md` section 6 gives "leaf = page + 4" and does not say that the route index is leaf - 1 for the `s3id` items (N9).

Not sampled: the Essai p. 129 (112,435), Dulong 1829 p. 113 (sitting of 18 May 1828), the Annals of Philosophy quotes, Berzelius's letters (RB pp. 180 to 198), Hess's text (12.9). The chapter labels the Essai p. 129 as OCR and "page image not seen"; I did not open it. The letters of Berzelius are in a Swedish edition that I did not open.

## 6. Blocking defects

### B1. `\gammax` in the Case 2 formulas of the note of 1838 (section 12.9, lines 1698 and 1702)

The text has `\gammax` three times. LaTeX reads it as one undefined control sequence, so the exponent of the vacuum-law function and the even and odd parts do not render (in the HTML at `chapter12.html` lines 3170 and 3172 the same string is printed). The mathematics is correct: with f(x) = c (e^(gamma x) - 1) and x(t) = -delta + 2 delta t/tau, the integral of f over the rise gives c tau/(2 delta) (2 sinh(gamma delta)/gamma - 2 delta), whose series is c tau/(2 delta) (gamma^2 delta^3/3 + gamma^4 delta^5/60 + ...), as (12.441) says; cosh(gamma x) - 1 is the even part and c sinh(gamma x) is the odd part. I derived it again and ran the SymPy script (`ep129_numbers.py` PASS, 148 checks).

Fix, 3 edits in `ch12/chapter12.md`:

Line 1698. Old: `$f(x) = c\,(\mathrm{e}^{\gammax} - 1)$`
New: `$f(x) = c\,(\mathrm{e}^{\gamma x} - 1)$`

Line 1702, first occurrence. Old: `$c\,(\cosh \gammax - 1)$`
New: `$c\,(\cosh \gamma x - 1)$`

Line 1702, second occurrence. Old: `$c\,\sinh \gammax$`
New: `$c\,\sinh \gamma x$`

Then run `build_html.py` once, so that `chapter12.html` lines 3170 and 3172 change. The string is only in `chapter12.md` and `chapter12.html` (a search of the whole project finds no other file). `ch12/ep129.md` line 112 has `e^{kx}` with the symbol k, and no `\gammax`; the edit does not apply there (N8).

No other blocking defect. I looked for the five classes of the rubric: a wrong step (gap d), an approximation given as exact (e), an unstated premise (b), a result above the start level that the book does not prove (c), and a printed number that cannot be computed again (g). The items that I found in these classes are small and are in section 7.

## 7. Non-blocking items

N1. Line 400, the parenthetical to step 2 of the proof of (12.43a): "(If only $F' \geq 0$ is assumed, $y > 0$ still follows. ..." The sentence before it divides by F'(0) and writes "Since F'(0) > 0". If only F' >= 0 is assumed, F'(0) can be 0 and y is not defined. Fix: change the opening to "(If only $F' \geq 0$ is assumed, with $F'(0) > 0$ kept, $y > 0$ still follows." Rubric gap (b), 1 gap, in a parenthetical outside the main line of the proof.

N2. Line 538, shape of R: "The function $B/A$ is positive and continuous, and it tends to 0 at both ends, so it has a largest value at some $\Delta t$ in between. $R$ decreases as $B/A$ increases, so $R$ has a smallest value there, and the ratio falls from $\psi$ to that value and rises again." A largest value of B/A gives a smallest value of R. It does not give that R falls on the whole way down and rises on the whole way up. That needs B/A to have one maximum. Fix: replace "and the ratio falls from $\psi$ to that value and rises again" with "and the ratio has a minimum below $\psi$; that it falls to the minimum and then rises, with no other turning point, needs $B/A$ to have one maximum, which this book does not prove; the 13 printed values of $R$ in the table above fall from 2.228 (260 degrees) to 1.787 (60 degrees) and rise to 1.947 (10 degrees)". Rubric gap (b)/(c), 1 gap. The same shape is what the memoir states in words, and the sentence quoted from p. 361 needs only the minimum.

N3. Line 698, Layer 2 for the term M(u - x)^2: "For a paddle of mass $P\gg M$, $\mu\to M$ and $w\to x$". The symbol is M_red in the sentence before. Fix: replace `$\mu\to M$` with `$M_{\rm red}\to M$`. A symbol error (a wrong symbol, not a wrong step). `symbol_scan.py` did not flag it.

N4. Line 1866 (N4, the row "k of air"): it gives only the narrow bound "1.42112 to 1.42208 (computed 1.42160; print 1,421, U)". Section 12.7 (line 1244) uses first the wide bound 1,4173 to 1,4259 (half-unit 0.5 m for "333m", flags U and D), and the narrow bound second (flag U only). Also the computed value is 1.4216 (line 1243); 1.42160 is the same number. Fix: write "1.4173 to 1.4259 (333 with half-unit 0.5; print 1,421: U and D); 1.42112 to 1.42208 (333,0 with half-unit 0.05; U only)". The rows differ in what they report, and the table should show both, as the text does.

N5. Lines 1704, the size of the residue: "Their ratio is, to first order, $2\gamma\delta/3$ ... the ratio ... is 1.01 per cent for $\delta$ = 2 degrees, 1.52 per cent for 3 degrees and 2.51 per cent for 5 degrees". The three values are the exact ratio of the two closed forms (1.0130, 1.5156, 2.5132 per cent). The first-order formula gives 1.02, 1.53 and 2.55 per cent. The sentence reads as if the 3 values come from the first-order formula (rubric gap (e), an approximation and an exact value mixed). Fix: after "$2\gamma\delta/3$ (from (12.441))" add "; the values below are the exact ratio of the two closed forms, and the first-order values are 1.02, 1.53 and 2.55 per cent". Also the same applies to the run-in "With the printed base 1.0077 ... 1.52 per cent as well": the exact value is 1.5224, and rounds to 1.52.

N6. `xref_check.py` lists 28 equation numbers that are out of order in the text (for example 12.137 before 12.188, 12.249 before 12.246, 12.443 last). The anchors are unique and all citations resolve. The only effect is on a reader who expects an increasing order. Fix: none required; one line in the head of the chapter ("equation numbers name the item; they are not in order") would answer a reader's question.

N7. Line 1189, the quote of Biot (p. 335): "il avait encore deux frères, dont il avait pris soin, et un père" closes the quotation before the end of the sentence. The page continues "dont il faisait la gloire et la consolation." Fix: add the words, or write `et un père [...]` inside the quotation marks, and in the translation "and a father [...]".

N8. `ch12/ep129.md` line 112 has `e^{kx}` and `k = \ln a`. The chapter has `\gamma` (the chapter renamed k to gamma, because k is the ratio of the specific heats in 12.7). The source of the episode and the chapter use different symbols. The episode file is not used for the chapter text after assembly, so it is a source inconsistency and not a reader error. Fix: none for the reader. If `assemble.py` is run again from the `ep12*.md` files, the rename must run before the new LaTeX is written. It is likely that the rename produced B1: a replacement of `k` followed by a space with `\gamma` without the space. I did not read `assemble.py` to confirm this.

N9. `CH12-PLAN.md` section 6, leaf rules: "leaf = page + 4" (Petit and Dulong 1819) and "page + 20" (Essai) are 1-based leaf numbers; the route `nN` of archive.org takes N = leaf - 1 for the `s3id` items and N = page + 17 for the Bavarian item (checked on 3 pages each way). A later agent who reads `n` as `leaf` reads the page before. This is a note for the plan, not for the chapter.

## 8. Overall axis P

- Sample of 10 results (chosen across 12.1 to 12.9): (12.43a) the Cauchy argument; (12.50) sign of the difference; the shape of R; (12.110) to (12.114) the work of the steam against air; (12.132) the identity of the third and fourth columns; (12.136) the identity of the densities and the mixture rule; (12.194)-(12.195) the freedom of the factors; (12.301) the speed in the pipe; (12.307) the compression, Layer 2 and the exact values; (12.441) Rumford's artifice.
- r = 10/10 = 1.0: each result has a derivation or an explicit statement that no derivation exists with the author's gap named. The memoir's law (p. 405) is given as Layer 1 with the gap named ("a sentence on p. 405 with no derivation"), which is the form that the rubric asks for.
- g: gaps in the sample: N2 (the shape of R, 1 gap of type (b)) and B1 (the formula of (12.441) cannot be read, counted as 1 gap). That is 2 gaps in 10 results, g = 0.2, which is at most 2. N1 is a gap of type (b) in a parenthetical outside the sample. Score 3 now.
- After B1 and N2 are repaired the sample has 0 gaps: g = 0 and r = 1, so the score is 4. B1 is the blocking item. N2 is one sentence.
- Measured findings: all have the four items (section 2). No gap of type (f).
- Numbers: every printed number that I recomputed agrees within its stated flag. The one printed number with a real difference is the mean 12.488 of the water paper, and the chapter says so (12.134, 12.139). The 12.133 and 12.302 readings of the OCR are in the chapter with both values.

Axis P: **3 now; 4 after B1 and N2.** Gate: **FAIL until B1 is repaired.**

## What I did not do

- I did not run `assemble.py`, `add_*.py`, `break_wide.py`, `build_html.py` or `figures.py`.
- I did not re-enumerate the 6^13 assignments or the 20 000 shuffles of 12.250; I reran the chapter's `ep126_numbers.py` (PASS) and recomputed the 13 ratios, bounds, z' values and the 6^13 count myself.
- I did not read the notes after about line 2037 except where the text cites them, and I did not read the HTML except at the lines that contain `\gammax`.
- I opened 4 page images (section 5). I did not open the Essai (p. 129), Dulong 1829 (p. 113), the Annals of Philosophy, the Swedish edition of Berzelius's letters, or Hess's text. The quotes from those sources keep the labels (OCR, IMG) that the chapter gives them.
- Axes other than P are outside my scope. I gave no verdict on them.
