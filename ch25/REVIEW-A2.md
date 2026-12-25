> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`8e97b13`](https://github.com/az9713/thermodynamics-and-its-history/blob/8e97b13/ch25/chapter25.md). See the [repaired rewrite at `ec062d7`](https://github.com/az9713/thermodynamics-and-its-history/blob/ec062d7/ch25/chapter25.md) before acting on these findings.

STATUS: COMPLETE
VERDICT: 3 blocking, 9 non-blocking (N0 to N8). Repair B1 to B3. The other numbers checked in §25.5 to §25.8 recompute, except items N2, N6 and N7.

# Review A2 of Chapter 25 (proof and numbers): §25.5 to §25.8

"ep" lines are lines of `ch25/ep25k.md`. "ch" lines are lines of `ch25/chapter25.md`.

## Blocking

### B1. §25.8: two predictions are given as untested, and Winkler tested both in 1887

- **Where:** `ep258.md:211`, ch 2610. The same error is in the drawing `fig/found-predicted.svg` ("open: EsAe₄", "open: K₂EsF₆" under "Not found or not tested by 1889"; `code/ch25/figures.py` lines 494 to 498).
- **What is wrong:** The text says that the pages of Winkler's paper read "report no test" of EsAe₄ or K₂EsF₆. The drawing states, with no limit to pages, that both were not found or not tested by 1889. Winkler's second paper reports both. The error also changes the count under condition 5.
- **Evidence:** C. Winkler, "Mittheilungen über das Germanium", *J. prakt. Chem.* [2] 36 (1887), [scan](https://opac.geologie.ac.at/ais312/dokumente/Winkler_1887_Germanium.pdf). I read pp. 199, 201, 206 and 207 as page images, and p. 204 in the machine text.
  - p. 199, on K₂GeF₆: it "bestätigt in geradezu glänzender Weise die Voraussage Mendelejeff's". The quoted prediction is isomorphism with the double fluorides of Si, Ti, Zr and Sn, and a solubility greater than that of the silicon salt.
  - p. 201 (page image): 1 part of the salt needs 173.98 parts of water at 18° and 34.07 at 100°.
  - p. 206, on germanium ethyl: the boiling point "in der That, wie vorhergesagt, zu etwa 160° gefunden wurde". The specific gravity was not measured. Drops rose very slowly in water, and Winkler inferred a value very near the computed 0.96.
  - p. 207: the analysis gives Ge(C₂H₅)₄. The measured vapor density 8.50 disagrees with the calculated 6.51, and Winkler gives no explanation.
- **Replacement** for the sentence that starts "The pages of Winkler's paper read for this section report no test" (keep note [^258-23] after "1871"):

> Two further properties named in 1871 were the subject of Winkler's second paper, of 1887.[^258-23] Mendeleev had predicted an ethyl compound EsAe₄ that would boil at 160° with a density of about 0.96. Winkler prepared germanium ethyl, Ge(C₂H₅)₄, and its boiling point “in der That, wie vorhergesagt, zu etwa 160° gefunden wurde” (this book's translation: “was in fact found to be about 160°, as predicted”). He did not measure its density. Drops of the liquid rose very slowly in water, and from this he inferred that the value must be very near 0.96. The measured vapor density, 8.50, did not agree with the calculated 6.51, and he offered no explanation. Mendeleev had also predicted a potassium fluoride salt K₂EsF₆, more soluble than the silicon salt. Winkler prepared K₂GeF₆. One part of it dissolved in 173.98 parts of water at 18° and in 34.07 parts at 100°, and he wrote that the salt confirmed the prediction “in geradezu glänzender Weise” (“in a positively brilliant way”).[^258-44]

> [^258-44]: Type D. C. Winkler, “Mittheilungen über das Germanium”, *Journal für praktische Chemie*, second series, 36 (1887), pp. 199, 201, 206 and 207, [scan](https://opac.geologie.ac.at/ais312/dokumente/Winkler_1887_Germanium.pdf).

- **Also change:**
  - In the second table of part 6, add the row `| GeEt₄ boiling point, °C | 160 | about 160 (1887) | 0 | 1 |`.
  - In the drawing, delete the two "open" entries and add the ethyl boiling point at ratio 1. In the text alternative, "14 quantities" then becomes "15 quantities".
  - `END-MATTER.md`, "Not found", §25.8: replace "Winkler's second paper (*Journal für praktische Chemie* 36, 1887) and Newlands's print of 1864 were not opened for this section." with "Newlands's print of 1864 was not opened for this section. Of Winkler's second paper of 1887, the pages on the potassium fluoride salt and the ethyl compound were read."

### B2. §25.5 part 8: the figures of the four-neighbor mean are given to the group midpoint

- **Where:** `ep255.md:263`, ch 1693.
- **What is wrong:** "Its largest miss is lanthanum, at 182.75 against 180. It could be tested on 7 cells only" follows sentences on the group midpoint. The group midpoint is tested on 15 cells and its largest miss is calcium, 8.2. The value 182.75 and the 7 cells belong to the mean of four neighbors. The table just above shows this.
- **Evidence:** My recomputation from Table II: group midpoint 15 cells, largest Ca, 48.2 against 40; four neighbors 7 cells (V, Cr, Se, Sr, Zr, Di, La), largest La, 182.75 against 180.
- **Replacement** from "Its largest miss is lanthanum" to "Di and La.":

> That miss of 8.2 is its largest. The mean of four neighbors could be tested on 7 cells only, those of V, Cr, Se, Sr, Zr, Di and La. Its largest miss is lanthanum, at 182.75 against 180.

### B3. §25.5 part 8: the rounding bound is false for the proportion

- **Where:** `ep255.md:265`, ch 1695.
- **What is wrong:** "if each weight is within 0.5, the difference is at most 1". This holds for the two midpoints and the four-neighbor mean. The error of the proportion, R′ + X − X′ − R, contains four weights with coefficient 1, so the bound is 4 × 0.5 = 2.
- **Replacement** for the first sentence after "Three cautions belong to these numbers.":

> The table's weights are rounded, so an error computed from them can differ from the error of unrounded weights; if each weight is within 0.5, the difference is at most 1 for the two midpoints and the four-neighbor mean, and at most 2 for the proportion, which adds and subtracts four weights.

## Non-blocking

### N0. §25.5 part 10: "lower-row proportion" can be read as the wrong form

- **Where:** `ep255.md:303`, ch 1743.
- **What is wrong:** The form that lands near 68, 72 and 44 is the one with row n − 2 (68.3, 72, 44.3). The summary table calls it "Proportion, row above". The form with row n + 2 gives 66, 71, and 41 or 46. "The lower-row proportion" directly follows the sentence on row n + 2, so a reader can take it for that form. The numbers 68, 72 and 44 identify the intended form, so the item is non-blocking.
- **Replacement:** "The observation that the proportion with the row above lands near 68, 72 and 44 is this book's, and it was made with those three numbers in view."

### N1. §25.5 part 8: the selection of cells is stated incompletely

- **Where:** `ep255.md:234`, ch 1664; caption of `rule-errors.svg`.
- **What:** "The parenthesized repeats are not counted" does not say that a repeat is also not used as a neighbor. The printed counts require that. With (Cu), (Ag), (Au) used as neighbors the results are: row 29 cells, RMS 0.94; group 16, 4.64; proportion 17, 1.14; four neighbors unchanged.
- **Replacement:** "The parenthesized repeats are not counted, neither as tested cells nor as neighbors, group VIII is left out, and a dash is not a weight."
- **Add to the caption:** "A parenthesized repeat is not used as a neighbor."

### N2. §25.7 part 3: standard error of deposit 13

- **Where:** `ep257.md:56`, ch 2109.
- **What:** The five-figure quotients in the table (127.6161, 127.6580) give a standard error of 0.021. The value 0.020 follows from the rounded 127.62 and 127.66.
- **Replacement:** "have mean 127.64 and standard error 0.02".

### N3. §25.7 part 4: the reading of Nilson's limit 160

- **Where:** `ep257.md:68` to 73, ch 2131.
- **What:** The limit 180 is confirmed: 2 × 89.83 = 179.66. The limit 160 means 80 for ScO, which is 11 percent below the minimum of 89.8, while Nilson wrote that the weight would not be notably below it. The text labels 160 as this book's reading but does not state this difficulty.
- **Replacement** for "The limits 160 and 180 can be traced to his previous page.": "The limit 180 can be traced to his previous page."
- **Add after** "Nilson prints no computation of 160.": "The reading has a difficulty: 80 is 11 percent below 89.8, although he wrote that the weight would not be notably below the minimum."

### N4. §25.6 part 7: one unclear sentence

- **Where:** `ep256.md:178`, ch 2017.
- **What:** "The cancellation that Lecoq described does not cover the difference by losses" does not parse. The direction of the argument is correct.
- **Replacement:** "Losses therefore do not explain the difference of 0.334, and because equal masses lost shift the two results by 0.020 and 0.045, even equal losses would cancel in part only."

### N5. §25.5: passages that serve no result and no history (optional cuts)

- `ep255.md` 212 to 226 (ch 1642 to 1656): the Taylor bound and the family g_c. The bound is not applied, and line 228 (ch 1658) makes the same point with a broken line. A cut here is not a plain deletion: line 228 uses a, b, A₋ and A₊, which line 218 defines, and removing tags 25.247 and 25.248 requires renumbering 25.249 to 25.252 and their references, also in `END-MATTER.md`.
- `ep255.md` 254 to 261 (ch 1684 to 1691): the table of error sizes. The drawing `rule-errors.svg` shows the row and four-neighbor distributions, and no later result uses the counts.
- `ep255.md` 303 (ch 1743), from "Each of the two proportions" to "zinc for Ea and arsenic for Es": the second forms (71.3 and 68.7). Keep the last sentence on weak evidence.
- The other parts each carry a result or a part of the history.

### N6. §25.7 part 8: the computed densities of 1884 do not follow from (25.374)

- **Where:** `ep257.md:251` to 258, ch 2338 to 2341.
- **What:** 40, 80, 120 and 240 divided by 28.87 give 1.386, 2.771, 4.157 and 8.313. The column has 1.385, 2.770, 4.155 and 8.310, which follow from a divisor near 28.88. The text puts the column directly after (25.374) and does not say this. Also, 2.831 − 2.770 is 0.061, not 0.060.
- **Replacement** for "The note computed the densities for four formulas.": "The note computed the densities for four formulas. Its values correspond to a divisor near 28.88, and with 28.87 they would be higher by up to 0.003." In the next paragraph, replace "0.060" with "0.061". No conclusion changes.

### N7. §25.7 part 8: run I of the specific heats

- **Where:** table of runs, ch 2295.
- **What:** 0.4112 × 13.8 = 5.6746, which rounds to 5.67; the table prints 5.68. A specific heat with more decimals would explain it. The other seven products agree except run III × 9.2, and the mean 0.4084 × 13.8 = 5.636 agrees with 5.64.
- **Add after** "The error is one of computation and does not change the conclusion.": "In run I the product with 13.8 is 5.67 from the printed specific heat, against 5.68 printed, a difference that rounding can explain."

### N8. §25.7: two symbols are missing from the table of symbols

- **Where:** `ep257.md:25` and 26 (ch 2073, 2074); `END-MATTER.md`, §25.7.
- **What:** m_O (mass of oxygen) and m_Sc (mass of metal) are not listed. m_O differs from m_o (mass of oxide) by the case of one letter.
- **Add the row:** `| $m_{\mathrm O}$, $m_{\mathrm{Sc}}$ | Masses of oxygen and of scandium in a quantity of oxide. |`

## Checked and correct

- **§25.5 averaging errors:** four neighbors, errors +1, +2.5, 0, +0.5, +2.5, −2.25, +2.75, RMS 1.941 on 7 cells. Proportion, RMS 1.071 on 15 cells. All rows of the three tables of part 8 agree, under the selection of N1.
- **§25.5:** (25.241) to (25.252); indium, cerium, uranium and beryllium arithmetic; the table of proposed weights; the three tables of predicted weights; all volume quotients and midpoints.
- **§25.6:** (25.301) to (25.307); the May and September differences; cavity shares 20.8 and 25.0 percent; s and standard errors; 70.033, 69.698, 69.227, 69.865; the rounding limits; the shifts 0.020 and 0.045; the account table and part 8.
- **§25.6 losses of oxide:** the direction is right. A loss from the alum crucible lowers A, and a loss in the metal route raises A. So, if such losses were the chief errors and the formulas and atomic weights used are right, the alum value would lie below the true value and the metal value above it. The print has the reverse order.
- **§25.7:** 0.4012 × 9.2 = 3.691 against the printed 3.61; the mean of the four printed products is 3.735 (printed 3.73); 0.4084 × 9.2 = 3.757. The claim of a computation error holds. Also checked: the six Q values; Cleve's 44.912 and 45.120 with their rounding limits; f = 0.1320; the salt proportions; the nine vapor densities; Mw from 9.04 to 9.61.
- **§25.8:** 213.80 / 28.87 = 7.406 and 578.44 / 28.87 = 20.036 against the printed 7.40 and 20.02; the divisor range 28.886 to 28.900 is right. Also checked: titration table, (25.421) to (25.429), atomic heats, the iodide percentages, and every entry of the two comparison tables of part 6 against its inputs.
- **End matter:** problems and solutions 25.5 to 25.8 have their data and are complete. The rows of the table of results for these sections agree with the text.
- **Drawings:** `table-two-map`, `rule-errors`, `gallium-density`, `scandium-q` and `found-predicted` agree with the numbers of the text, except for B1.

## Not checked

- The printed values against the page images of the sources (Table II, Lecoq, Nilson, Cleve, Winkler 1886), and the quotations. This is Reviewer B's task.
- The drawings were rendered as single SVG files, not inside `chapter25.html` at 390 px.
- I did not run the scripts of the chapter.
- I read the section files and searched `chapter25.md` for line numbers. I did not read `chapter25.md` through for these sections, so differences introduced at assembly are not checked.
- The symbol tables were compared by eye, not by a script.
