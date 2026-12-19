# Chapter 24 - Stage V-A review (reviewer A)

Date: 2026-12-19. Scope: `ch24/chapter24.md` (1,465 lines, sections 24.1 to 24.8, 83 notes, 23 figure blocks, end matter N1 to N6, "Not found", Problems 24.1 to 24.8 with Solutions), `code/ch24/`, `ch24/img/`. Axis: P (proofs) and the numbers.
Rule: review only. I did not edit `chapter24.md`. I wrote this file only.
Commit: `git log --oneline -1` gives **4f6e6ae** "ch24 W4: 23 figures (21 images, 3 drawn), links, wide equations, chapter24.html; render_check PASS". Line numbers below are those of `ch24/chapter24.md` at that commit.

**Verdict: PASS after 3 blocking fixes (B1 to B3).** All three fixes are text edits. The main results stand: the circle law and the shell marginal of 1868, the time-fraction limit of 1871, the product form and the four forms of dE/dt of 1872, the three-level and discrete-energy cases, and all dates and day counts. B1 is a wrong coefficient (1/2 for 1/4). B2 is a link between Maxwell and Boltzmann that no source supports. B3 is a proof step written only for chi = 0 that the result needs for every chi.

Counts: blocking 3; non-blocking 8; page images compared 16.

## 0. Method

1. I read all 1,465 lines. For each numbered result I rebuilt the derivation by hand and marked the steps that the chapter asserts.
2. I recomputed the numbers in my own scripts (outside the repo, in the scratchpad folder `c24/va/`, not importing the chapter's scripts): all dates, weekdays and day counts with `datetime`; the shell counts and limits of (24.73) to (24.75); the P3 limit differences; the 16/9 toy test; the 49-velocity model with its 5320 events, with exact fractions; the two-bump value; the three-level run by RK4; the device limit, the errors, their ratios and quotients; the class counts 1, 3, 7, 34; the 8 x 8 grid counts; the Problems and all 8 Solutions.
3. I ran the check scripts of the chapter, read-only, with `python -X utf8 -I`, from the project root (section 4). I did not run `assemble.py`, `add_links.py`, `w4_figures.py`, `break_wide.py`, `build_html.py` or `render_check.py`.
4. I compared 16 page images with the quoted text and numbers (section 5).
5. I checked the book rules: derivation steps; evidence labels; one source and one short quote for each tie (Maxwell-Tait yes, Clausius-Boltzmann yes, Maxwell-Boltzmann none, Tait-Boltzmann none); no print said to carry "independent", "Stosszahlansatz", "H", "-E is the entropy", "demon" before 1874 or "ergodic"; absence claims limited to the pages read; translations of non-English quotes; upright Euler e; no working words in the body.
6. I checked the joins: first sentence of each section against the end of the previous section, and 24.1 against the end of `ch23/chapter23.md`.

Known and accepted, not listed as defects: the 30 "numbers out of order" in the `xref_check` note; the decision on the word "H-theorem" in the title (listed in ASSEMBLY.md for the user); the gaps in "Not found".

Why the scripts did not catch B1: `ep245_collision.py` §3 asserts that the sums of df/dt, v df/dt and |v|^2 df/dt are exactly 0. That is true for any coefficient. The text coefficient (1/2) is not tested by any script.

## 1. Results and proofs

| Check | Result |
|---|---|
| Dates, weekdays, day counts of 24.1 to 24.8, the Problems and the Solutions (section 6) | correct |
| (24.5) three outcomes of the exchange; (24.10) S > k(mean_A - mean_B), example A={1,9}, B={2,2}; letter case A [2,6], B [1,5] -> 11/2 and 3/2 | correct |
| (24.61) to (24.66): functional equation for circles, theta' = -h, Cauchy equation by continuity; b = 2h; mean c^2 = 1/h | correct. The differentiability used at (24.65) is stated as a premise |
| (24.67) to (24.69): determinant -1; C'-c' = c-C; dA'dc'dx' = (C'/C)dA dc dx; b = sqrt(2h^3/pi); h = 2 h_M | correct |
| (24.73): counts C(q+n-3,n-2) and C(p+n-2,n-1); the marginal; 0.44334 against 4/9 | correct; the count that gives 0.44334 is not named (N1) |
| (24.74): (1-k/(n kappa))^(n-1) -> e^(-k); differences 1.95e-02 ... 1.84e-06 | correct |
| (24.75): Beta(3/2, 3(n-1)/2) marginal -> 3 sqrt(3k/(2 pi kappa^3)) e^(-3k/(2 kappa)); differences 4.98e-02 ... 4.79e-07 | correct |
| (24.81), (24.82), (24.84): T^2 = I, det T = -1; exponent E^(3n/2-1) | correct |
| (24.85): print writes 2B, the book gets M B (dA = M C dC) | correct; matches the image of P1 p. 529 |
| (24.123), (24.125): Jacobian 1 + O(dt^2); T = P^-1 R P, det -1 | correct |
| (24.126) test value 495/8 before and after the exchange | correct (exact fractions by the chapter script; I checked the arithmetic by hand only) |
| (24.128): mean 3/(2h) and the centre-of-mass variance | correct |
| (24.129): beta = 2/(3(gamma-1)); 1.6260, 0.8130, 2.0202; gamma = 4/3 for beta = 2 | correct |
| (24.132): arc-sine, x^2 = 4y^2(1-y^2), 40 of 64 and 64 of 64 cells, time fraction 0.1026 | correct (my own grid run: 40 and 64; fraction 0.10257) |
| (24.134): dt_4, exponent 3 lambda/2 - 1, the mean (25) | **asserts a step without proof**: the mean for every chi (B3) |
| (24.136): the slip of p. 708 and the toy test 16/9 | correct (16/9 = 1.7778 with exponents 2 and 5; exponents 2 and 4 would give 1.5054); wording N2 |
| (24.137): e^(-1.05) = 0.349938, e^(+1.05) = 2.857651; differences 0.01211, 0.00117, 0.00012, 0.00000; 0.00048 for the exponent 3(lambda-1)/2-1 | correct |
| (24.142): det e^(tA) = e^(-ct) | correct |
| (24.251) to (24.253): collision map, T T = I, det T = -1 | correct |
| (24.254): 49 velocities, 5320 ordered events, closures, conserved q gives sum q df/dt = 0 | the count 5320 and the closures are correct. **Wrong coefficient**: 1/2 must be 1/4 (B1) |
| (24.255), (24.256): three energies, -0.001054 and +0.010536 | correct |
| (24.258), (24.259), (24.262), (24.263): loss, gain, (13), (14), (16), (16a) | correct |
| (24.303) to (24.307): E, dE/dt, the four forms, the 1/4 sum; m(gamma) = (1+2g+3g^2)/(1+g+g^2), 1.5714, 2.0000, 2.4286 | correct |
| (24.305): E3 from -0.74603 to -0.94041, end f = (0.58469, 0.28062, 0.13469) | correct (RK4, step 0.01, 4000 steps; f1 f3 - f2^2 = 1.4e-15) |
| (24.307), (24.308): -8.35223212 (146 collisions) and -299.655957 | -299.655957 correct by my own run; the 146-collision value was run only by the chapter's script |
| (24.313) to (24.317): the 4 forms, continuity, the gap list | correct; one wrong minor in (24.315)(b) that is multiplied by 0 (N7) |
| (24.361) to (24.366): E*, E* - E = -N log N; E* = -3.64862, -4.68834, -4.34177, -5.72806 | correct |
| (24.363), (24.364), (24.375) to (24.378): the discrete-energy device; monotone h(gamma); one positive root | correct |
| (24.365): class counts 1, 3, 7, 34 for p = 3, 4, 5, 8 | correct |
| (24.367): errors 0.0409, 0.0157, 0.0057, 0.0021, 0.0007; shifted 0.0667, 0.0175, 0.0053, 0.0020, 0.0009; ratios 2.61, 2.73, 2.78, 2.81; quotients 0.861 ... 0.992 | correct |
| (24.379), (24.380): a = 1.764534, b = 2.940890, limit -1.710490 | correct |
| (24.381): order of the error and zeta(-1/2) = -0.2079 | correct as stated (labelled "not derived", type H) |
| (24.421), (24.424): 2112 = 301 weeks + 5 days; (90-1) x 8 + 1 = 713 | correct |
| (24.428): "Kuerze" against "my shortness" | **unsupported inference**: a reading by Maxwell of a printed sentence (B2) |
| Problems 24.1 to 24.8 and Solutions 24.1 to 24.8 | correct (section 6) |

## 2. Blocking defects

### B1. Line 653, result (24.254): the coefficient is 1/4, not 1/2

Text now: "... a quantity q that is kept in each collision (q_a+q_b=q_a'+q_b') gives sum_v q_v df_v/dt = (1/2) sum W (q_a+q_b-q_a'-q_b')(f_a'f_b' - f_af_b) = 0."

Proof. Put F = f_a f_b and F' = f_a' f_b' for the event (a, b -> a', b'), and let the sum run over the 5320 ordered events. By definition df_a/dt is the sum over the events whose first molecule has velocity a. So sum_v q_v df_v/dt = sum W q_a (F' - F). The closure under exchange of the two molecules (equal weight, same F and F') gives sum W q_a (F'-F) = (1/2) sum W (q_a+q_b)(F'-F). The closure under the reverse event (equal weight, F and F' swap, so F'-F changes sign) gives sum W (q_a+q_b)(F'-F) = (1/2) sum W (q_a+q_b-q_a'-q_b')(F'-F). The product of the two factors is 1/4.

Evidence. My own script, exact fractions: 49 velocities, normals (1,0), (0,1), (1,1), (1,-1), 5320 events, random rational f and random integer q (not conserved). The left side is 193827.66978 (exact fraction). The sum W (q_a+q_b-q_a'-q_b')(F'-F) is 387655.33956. The left side equals this sum divided by 4 (exact equality tested) and does not equal it divided by 2. The same factor 1/4 stands in (24.307) and in the print (eq. (24), p. 306, image), so the two agree once this line is corrected. The final value 0 is unchanged for a conserved q.

Replacement text for the sentence that ends "... = 0.":

"The reason is the two closures with (24.251). By the definition of the first molecule, sum_v q_v df_v/dt = sum W q_a (f_a'f_b' - f_af_b). The closure under exchange of the two molecules gives the half sum with q_a+q_b in place of q_a. The closure under the reverse event changes the sign of f_a'f_b' - f_af_b and swaps the two velocity pairs; it gives a second half, with q_a+q_b-q_a'-q_b'. So a quantity q that is kept in each collision (q_a+q_b=q_a'+q_b') gives $\sum_v q_v\dot f_v=\tfrac14\sum W\,(q_a+q_b-q_a'-q_b')(f_{a'}f_{b'}-f_af_b)=0$ (the factor is 1/2 from each of the two closures). For a q that is not kept, the exact fractions of the program give the same sum with the factor 1/4."

(The last sentence is true: I tested it with q not conserved. If the user wants the shorter form, delete it.)

### B2. Line 1016 (result (24.428)) and line 1107 (Consequence of 24.8): a link between Maxwell and Boltzmann that no source supports

Text now (line 1016): "This book reads the sentence of the letter, 'He could not understand me on account of my shortness', as a reading of that printed sentence by Maxwell. It does not read it as a report of a conversation: no source read for this chapter says that Boltzmann spoke or wrote to Maxwell about it."

Text now (line 1107): "...a printed sentence of Boltzmann of 1868 on the 'Kuerze' of Maxwell matches the second half (24.428)."

Why wrong. No source read says that Maxwell read P1 p. 517, nor which sentence of Boltzmann Maxwell meant by "he could not understand me". The letter gives no page, no title and no year of a print. To read the letter's sentence "as a reading of that printed sentence by Maxwell" assigns a thought and a reading to Maxwell. BRIEF rule 3 (no invented thought) and the tie rule (Maxwell-Boltzmann none; a citation is no tie) are broken. The same applies to "matches the second half" in line 1107, which says the print explains the letter. Evidence: image of Knott p. 114 (letter, paragraph (5)) and of P1 p. 517 (quoted in the chapter, "wegen ihrer grossen Kuerze schwer verstaendlich"); neither names the other.

Replacement for the two sentences in line 1016 (from "This book reads" to "about it."):

"This book sets the two phrases side by side and reads nothing into them: both are about the brevity of Maxwell's writing, one in a print of 1868 by Boltzmann, one in a letter of 1873 by Maxwell. No source read for this chapter says that Maxwell read the sentence of 1868, which sentence of Boltzmann the letter means by 'He could not understand me', or that Boltzmann spoke or wrote to Maxwell about it. The letter is evidence of what Maxwell says to Tait in 1873, and nothing else."

Replacement for the clause in line 1107 (from "; a printed sentence" to "(24.428)"):

"; a printed sentence of Boltzmann of 1868 uses the word 'Kuerze' of the deduction of Maxwell (24.428). No source read says that Maxwell knew that sentence, and the two phrases are set side by side and not joined"

Also change the heading of (24.428) only if wanted: "What the word 'shortness' of the letter can be set against" is acceptable once the text is changed. The display of (24.428) with the arrow between the two quotes may stay; it is a comparison by this book.

### B3. Line 452, result (24.134): the mean (25) is proved only for chi = 0

Text now: "The mean follows: with chi=0 every atom has the same share K/lambda of the vis viva, and weighting K by K^(3 lambda/2-1) gives (25)."

Why a defect. Eq. (25) is for every chi, with K = a_n - chi depending on the positions. The sentence argues for chi = 0 only. Without the argument for fixed positions and the averaging over positions, (25) is not derived for the case that the print states.

Proof for every chi. Fix all positions. Then chi and K = a_n - chi are fixed. On the shell sum x_i = K, with x_i = m_i c_i^2/2, the velocity weight is prod sqrt(x_i) dx_i (from d^3c proportional to c^2 dc proportional to sqrt(x) dx). It is symmetric in the lambda shares x_i, so every share has the same mean K/lambda (the sum of the means is K). Then average over the positions with the weight of the shell, K^(3 lambda/2-1) (24.84). This gives (1/lambda) integral K . K^(3 lambda/2-1) / integral K^(3 lambda/2-1), which is (25). I checked the symmetric-shell mean for lambda = 2, 3, 5, 10 with the exact Beta integrals (the program of the chapter does this for chi = 0 and the same is true for any K).

Replacement text for the sentence:

"The mean follows in two steps. First fix all the positions; then chi and K=a_n-chi are fixed. On the shell of equal total vis viva the weight of the velocities is the product of sqrt(x_i) dx_i, with x_i=m_ic_i^2/2 (as in (24.84)); it is symmetric in the lambda shares x_i, and they add to K, so each share has the mean K/lambda, for every chi and not only for chi=0. Second, average over the positions with the weight K^(3 lambda/2-1) of dt_4. This gives (1/lambda) times the integral of K times K^(3 lambda/2-1) divided by the integral of K^(3 lambda/2-1), which is (25)."

## 3. Non-blocking findings

N1. Line 250, (24.73): "the density of the count ... is 0.44334". The text does not say which count. 0.44334 (exact: 0.4433364) is the marginal with parts of zero size allowed (total C(p+n-1,n-1) cases; j parts on point 1: C(p-j+n-2,n-2); p = 600, j = 200). The printed count (positive intervals, total p(p+1)/2, probability 2q/(p(p+1)) at q = 400) gives 0.443705. Both tend to 4/9 = 0.444444. Add after "is 0.44334": "(the marginal with parts of zero size allowed; the count of the print, 2q/(p(p+1)) with q = 400, gives 0.44370)".

N2. Line 470, (24.136). The 16/9 test belongs to the slip of dt_5 ("3 lambda/1 - 1" printed; at lambda = 2 the exponent is 5, against 2 for the numerator). It does not belong to the "5 lambda/2 - 1" of dt_6 (at lambda = 2 that exponent is 4; ratio 1.5054). The sentence puts the test after the remark on dt_6 and a reader joins them. Also, on the image of p. 708 (leaf 29, 1800 px) the "5" of "5 lambda/2 - 1" is plainly printed, so the clause "or a mark of the scan" is not needed: say "the image shows 5". Suggested: "...the denominator of dt_6 reads 5 lambda/2 - 1 on the image (plainly a 5). The test below is for dt_5: with lambda = 2 and the printed exponent 3 lambda/1 - 1 = 5 in the denominator and 2 in the numerator the shares add to 16/9."

N3. Line 79 (figure caption of Fig. 24.1) and line 133 disagree. Line 79 says section 24.1 "cites the Catechism from p. 215, as machine text, and does not take it from this page". Line 133 says the Catechism is quoted from Knott p. 214 "read on the page image". My image of p. 214 (leaf 237) prints "Concerning Demons", questions 1 and 2, on p. 214. Delete the clause "and does not take it from this page" in line 79, or change line 133 to say p. 214 and p. 215 as the note says.

N4. Line 1109 and the end of ch23. `ch23/chapter23.md` line 664 ends "Chapter 24 begins at the sentence of Maxwell that claims the priority for a theorem and names Boltzmann". Chapter 24 starts 2112 days earlier (24.1, letter of 11 December 1867) and reaches that sentence in 24.7. Chapter 24 line 15 says this in its own words, so the join holds, but the last sentence of chapter 23 is not exact. Suggested edit in ch23 line 664: "Chapter 24 comes to the sentence of Maxwell that claims the priority for a theorem and names Boltzmann in its seventh section, and starts 2112 days before it."

N5. Line 689: the marker "[^245-7]" stands alone on a line between the text of (24.248) and its display. Move it to the end of the sentence before the display.

N6. Line 800, (24.315)(b): the first minor is written "(0-(-1))"; the minor of the first element is 0, not 1. It is multiplied by 0 and the total -1 is right. Replace "0\cdot(0-(-1))-0\cdot(0+1)+1\cdot(0-1)" with "0\cdot 0-0\cdot 1+1\cdot(0-1)", or expand along the third row.

N7. P1 p. 529 (24.85): the chapter says the print has "2 B" and the book gets M B. The image shows "2Be^{h[chi(x)-MC^2/2]}" . Add "(for M = 2 the two agree; the print does not say)" only if the user wants the source of the 2 named. As written the statement is correct and labelled.

N8. Note 245-1 gives the weekdays of 10 October 1872 (Thursday), 22 September 1873 (Monday) and 1 November 1871 (Wednesday). All three are correct (my datetime run). No action; listed so that the check is on record.

## 4. Scripts

Run read-only, one at a time, `python -X utf8 -I`, from the project root. Output as printed (first lines only for long ones).

| Script | Last line | Key printed lines |
|---|---|---|
| `xref_check.py` | PASS | 83 notes; 0 ledger ids and working words; 164 non-English quotations with translation; joins 0 to 8; 21 of 21 figures placed; 147 anchors; 30 numbers out of order |
| `symbol_scan.py` | PASS | 0 undeclared uses |
| `problems.py` | PASS | 82 checks |
| `units.py` | PASS | 26 weekdays, 19 day counts; 0.44334 against 0.44444; 1.6260 / 0.8130 / 2.0202; 0.00048; -1.710490 |
| `ep241_being.py` | PASS | 2112, 302, 671, 196, 2311, 2182; A [2,6] B [1,5] -> 11/2, 3/2; 3634 pairs, 2188 with equal numbers of passes |
| `ep242_circles.py` | PASS | 302 and 917 days; 24 years and 231 days; T^2 = I, det -1; p. 529 factor is M B, the print has 2 B |
| `ep242_shell.py` | PASS | counts; 0.44334 against 0.44444; 1.95e-02 ... 1.84e-06; 4.98e-02 ... 4.79e-07 |
| `ep243_p3.py` | PASS | 40 of 64 and 64 of 64 cells; 0.1026; 0.01211, 0.00117, 0.00012, 0.00000; 0.00048; 16/9 |
| `ep243_p2.py` | PASS | 917, 665, 33, 546 days; det -1; 495/8; 1.6260 (print 1.63), 0.8130 (print 0.81), 2.0202. Takes about 28 s |
| `ep244_dates.py` | PASS | 33, 1923, 169, 344, 546; 190 days; leaf 115 for p. 274 (rule gives 113) |
| `ep245_collision.py` | PASS | 500 random exact collisions; 5320 events; -0.001054 and 0.010536. It does not test the coefficient of (24.254) (B1) |
| `ep246_estar.py` | PASS | E* = -3.64862, -4.68834, -5.72806, -4.34177 |
| `ep246_fourforms.py` | PASS | -8.35223212 (four forms equal); -299.655957 |
| `ep246_threelevels.py` | PASS | E3 from -0.74603 to -0.94041; end f = (0.58469, 0.28062, 0.13469); g = 0.47996 |
| `ep247_device.py` | PASS | classes 1, 3, 7, 34; errors 0.0409 ... 0.0007; ratios 2.61 to 2.81; sums 2.931638, 7.322122; -1.710490 |
| `ep248_dates.py` | PASS | 2112, 347, 3, 23, 196, 2311, 2182, 302, 350; Knott p. 114 leaf 135; 713 |

## 5. Page images compared

Items and leaf rules were tested on each page. "Agrees" means the quoted words, the numbers and the page number on the chapter's side match the image.

| # | Page | What I compared | Result |
|---|---|---|---|
| 1 | P3 (Wien. Ber. 63 II) p. 708, leaf 29 | dt_5 denominator "3 lambda/1 - 1" printed; dt_6 denominator "5 lambda/2 - 1"; numerators 3 lambda/2 - 1; quotient dt_5/dt_6, F(rho - chi_1/lambda) | agrees. The "5" is plainly printed (N2) |
| 2 | P3 p. 710, leaf 31 | psi = [f(rho - chi_1/lambda)/f(rho)]^lambda = [1 - (f'/f) chi_1/lambda]^lambda = e^((f'/f) chi_1) with no minus sign; then dt_5 = C' e^(-h chi_1) | agrees (the sign slip printed on p. 710; (24.137)) |
| 3 | P3 p. 711, leaf 32 | last sentence: "... aber von jeder Hypothese unabhaengigen Weg eingeschlagen"; page has no other text | agrees; the word "unabhaengigen" is here about the way of the first paper and is correctly not read as molecular independence |
| 4 | P2 (Wien. Ber. 63 II) p. 418, leaf 21 | "1.33", "1.41", "1.63fachen", "0.81", "wie Clausius zuerst nachwies", "2atomigen", "Aether" | agrees |
| 5 | Knott 1911 p. 214, leaf 237 | "Now conceive a finite being ...", "Only we can't, not being clever enough.", Thomson's pencilled note, the Catechism "Concerning Demons" 1 and 2 on this page | agrees (N3 on the caption) |
| 6 | Knott p. 114, leaf 135 | paragraph (5): "By the study of Boltzmann I have been unable to understand him. He could not understand me on account of my shortness ..."; "as early as August 1873"; letter of "1 Dec. 1873" next | agrees |
| 7 | Nature 9 p. 442, leaf 1 | head "April 9, 1874"; "an army of Maxwell's 'intelligent demons' stationed at the surface, or interface as we may call it with Prof. James Thomson"; footnote on "demon"; no signature on the page | agrees |
| 8 | Nature 8 p. 438, leaf 1 | head "Sept. 25, 1873"; "The proof of this dynamical theorem, in which I claim the priority, has recently been greatly developed and improved by Dr. Ludwig Boltzmann"; names Krönig, Clausius, Joule, Loschmidt; no Tait, no Thomson | agrees |
| 9 | Annalen 144 p. 271, leaf 110 | "Hierueber schreibt er mir"; "hiedurch" (blurred but legible); "independente Variable"; "kann und werde ich Ihnen daher nicht abstreiten" | agrees |
| 10 | Annalen 144 p. 270, leaf 109 | "dem ich meine Ansicht ... brieflich mitgetheilt habe" | agrees |
| 11 | Annalen 144 p. 274, leaf 115 | "wesentlich verschieden", "Der zweite Punkt der Abweichung liegt in der Art, wie wir die Temperatur definirt haben", "an einem anderen Orte darauf zurueckzukommen", footnote 1, "ganz ausserhalb der hier behandelten Prioritaetsfrage liegt", "soviel ich weifs, vor mir von Niemand ausgesprochen"; p. 274 is leaf 115 (rule gives 113) | agrees; BRIEF's "OCR only" for p. 274 is now IMG |
| 12 | P1 (Wien. Ber. 58 II) p. 529 (BSB canvas 137) | "2 B e^(h[chi(x) - MC^2/2]) dx dC"; "dass die mittlere lebendige Kraft der Kugel M ... gleich der mittleren lebendigen Kraft der Kugeln m ist" | agrees (print writes 2B) |
| 13 | P1 p. 548 | "Fuer n = 3 muss ...", "1+2+3..p = p(p+1)/2", probability 2q/(p(p+1)), "2(3 kappa - k_1) dk_1/(3 kappa)^2", n = 4: "q(q+1)/2 Faelle" | agrees with (24.73) |
| 14 | P4 (Wien. Ber. 66 II) p. 283, canvas 292 | "man fast sagen moechte, es verstehe sich von selbst"; dn = tau f(x,t)dx f(x',t)dx' d xi psi(x,x',xi), eq. 2); no word "unabhaengig", "Zufall" or "Wahrscheinlichkeit" on the page | agrees |
| 15 | P4 p. 294, canvas 303 | (16), (16a) f = C sqrt(x) e^(-hx); "Dies ist nichts anderes, als der Beweis Maxwell's uebertragen in unsere" (runs over the page); "zuerst, freilich in etwas anderer Form, von Maxwell geliefert" | agrees |
| 16 | P4 p. 306, canvas 315 | eq. 24) dE/dt = 1/4 integral log(ss'/sigma sigma')(sigma sigma' - ss') r dx dx' d xi; "wie sich leicht zeigen laesst"; "strenge bewiesen"; "Es muss also E nothwendig abnehmen" | agrees (confirms the 1/4 of B1) |

Images downloaded but not read in full: P2 pp. 398, 414, 415 and P3 p. 707 (section 7).

## 6. Numbers recomputed and found correct

Dates (my own `datetime` run): 11 Dec 1867 (Wed) to 22 Sep 1873 (Mon) = 2112 = 301 weeks + 5 days; to 8 Oct 1868 (Thu) = 302; 8 Feb 1866 to 11 Dec 1867 = 671; 8 Oct 1868 to 13 Apr 1871 (Thu) = 917; 17 Jun 1869 (Thu) to 13 Apr 1871 = 665; 13 Apr to 16 May 1871 (Tue) = 33; 8 Feb 1866 to 16 May 1871 = 1923; 7 Nov 1870 (Mon) to 16 May 1871 = 190; 16 May to 1 Nov 1871 (Wed) = 169; 1 Nov 1871 to 10 Oct 1872 (Thu) = 344, total 513; 13 Apr 1871 to 10 Oct 1872 = 546; 8 Oct 1868 to 10 Oct 1872 = 1463; 10 Oct 1872 to 22 Sep 1873 = 347 = 49 weeks + 4 days; 22 to 25 Sep 1873 (Thu) = 3; 25 Sep 1873 to 9 Apr 1874 (Thu) = 196 = 28 weeks; 11 Dec 1867 to 9 Apr 1874 = 2311; to 1 Dec 1873 (Mon) = 2182; 30 Aug 1873 (Sat) to 22 Sep = 23; Boltzmann on 8 Oct 1868 = 24 years 231 days.

Shells and limits (my own scripts): the marginal sums to 1 and has mean p/n for n = 2 to 7, p = 10, 40, 120 (exact); 0.4433364 at n = 3, p = 600, k = kappa; the continuous tail differences and the Beta marginal differences (section 1); P3 limit differences 0.012106, 0.001168, 0.000116, 0.0000012 and 0.000484; 1.7778 for 16/9.

Collision model: 5320 events; the identity of B1 in exact fractions; -299.655957 for the two-bump f by both the collision sum and the 1/4 sum.

Three levels: E3 = -0.7460327 at the start, -0.9404103 at the end, f = (0.584688, 0.280625, 0.134688), f1 f3 - f2^2 = 1.4e-15, f2/f1 = f3/f2 = 0.479957; m(0.5) = 1.5714, m(1) = 2, m(2) = 2.4286, m(0.47996) = 1.5500.

Device: a = 1.764534, b = 2.940890, limit -1.710490; errors 0.0409, 0.0157, 0.0057, 0.0021, 0.0007; shifted 0.0667, 0.0175, 0.0053, 0.0020, 0.0009; ratios 2.610, 2.729, 2.781, 2.805; quotients 0.861, 0.933, 0.967, 0.984, 0.992; class counts 1, 3, 7, 34; sums 2.931638 and 7.3221216 (printed 7.322122).

Other: E* = -3.64862, -4.68834, -5.72806, -4.34177; arcsin 0.2 = 0.201358, fraction 0.1026; 12 x 13 x 14 / 6 = 364; b = 2h = 0.5000 and mean c^2 = 1/h = 4.0000 for h = 1/4; 7^2 = 49; -log 0.5 + 2 log 0.3 - log 0.2 = -0.105361; 40 of 64 cells.

Problems and Solutions 24.1 to 24.8: every answer recomputed and correct.

## 7. What I did not do

- I did not read the images of P1 pp. 523, 547, 549, 559, 560, P2 pp. 398, 414, 415, P3 p. 707 and P4 pp. 295, 310, 322. The chapter's quotes from these pages are not confirmed by me. (P2 pp. 398, 414, 415 and P3 p. 707 are downloaded in the scratchpad but I did not read them.)
- I did not re-run the RK4 of the systems (36) and (37) of the device (sums 2.931638 and 7.322122 kept, E from -0.52860 to -0.75837), nor the 800 random trials of (24.363), nor the 146-collision case of (24.307). I recomputed their closed forms, limits, errors and class counts only.
- I did not recompute the 3634 / 2188 pair counts of (24.10) or the 500 random exact collisions of (24.251).
- I did not check the 41 citations of (24.1) to (24.60) one by one beyond `xref_check.py`.
- I did not check the figures that are drawn (3) beyond the figure notes, and I did not open `chapter24.html`.
- I did not review the Euler-e rule line by line; I searched for `e^` and `\exp` and found `\mathrm{e}` used.
- I did not edit anything. B1 to B3 and N1 to N8 are for the editor.
