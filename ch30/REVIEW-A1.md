# Chapter 30 review A1, head and §§30.1 to 30.4 with Problems 30.1 to 30.4: 6 blocking, 16 non-blocking

**Verdict: 6 blocking items, 16 non-blocking items.** The displayed equations of the four sections agree with independent derivation, and the table counts agree with recomputation. The blocking items are one false statement about the table (A1), one false inference from the heats (A2), one premise missing in two sections (A4), two statements of necessity or equivalence that are wrong (A5, A6), and one incomplete solution (A7). The number A3 is kept for an item that a late check moved to the non-blocking list.

Late findings, added after the first save: B4, B13, B14, B15 and B16, and the corrections to A2, A3 and point 5.

## 1. Scope

Text reviewed: `ch30/chapter30.md` head, §§30.1 to 30.4, Problems and Solutions 30.1 to 30.4, and the §§30.1 to 30.4 rows of the end symbol tables. Chapter file: 2,698 lines, SHA-256 `1184019c404660b55ac7539e63b67029b9357a2377486160f21055880cc8d77a`. Scripts in `~/AppData/Local/Temp/claude/s/ch30/rev-a1/`: `c1.py` (the numbers of §30.1 and Solutions 30.1 to 30.4), `c3.py`, `c4.py`. They do not import `code/ch30/`; c3.py reads the table from `ep303.md`. I read two files in `code/ch30/` only to trace B3 and one last digit. The tags (29.438) and (28.243) exist in Chapters 29 and 28; I did not check their content.

Not checked: page images, quotations, printed source values, the Hittorf means, the 20-substance ratio test of §30.3 (0.013 and 0.134), the 55-substance Raoult comparison, and the Raoult-rule departure table except its five-row line (checked by hand from the table rows).

**Data of the problems.** Solutions 30.2, 30.3 and 30.4 use only what their problems give or the section table that the problem names. Solution 30.1 uses one constant that its problem does not give (B15).

Each item gives the line in the section file and the line in `chapter30.md`.

## 2. The five points to decide

1. **(30.10).** The text does treat the coefficients as constant, and it does say that "A statement of this premise was not found in the pages read". The words "that is" before it are wrong (A5).
2. **(30.62) in §30.1.** Acceptable. It is a pointer with its section named, and no result of §30.1 rests on it. The pointer to (30.243) is used in an argument (x = √2); see B5.
3. **42 of 86.** Confirmed. Hydrogen cyanide is exactly at 5 percent and is excluded, as the text says; with it the count is 43. Also confirmed: 21 above 10 percent, 13 above 15 percent, 32 above 7 percent, correlation 0.926.
4. **Arguments of this book in §30.3.** The aggregate sizes are marked (note 303-10). The assigned g of the zero rows is marked in the text. The counts are marked (note 303-1). The computation for the rival rule is marked; the judgement drawn from it is not (B10). The assigned g of boric acid also affects a count (B14).
5. **The freezing derivation.** Keep it in §30.2. §30.3 needs K_f before §30.4 to show the factor of 10. In §30.4 keep the statistical route to (30.200), Planck's own route (subsection 5) and "How large is the neglect". Replace only the paragraph "**The freezing point.**" and its displayed equation (`ep304.md:160–162`; `chapter30.md:951–953`). Keep the paragraph after the equation (line 164), which defines $L$ and links to (30.65). Replacement:

> **The freezing point.** (30.200) is (30.64) of §30.2 written for one molecule of solvent: $RT\sum_jn_j/n_w$ per mole is $k_{\rm B}TN_s/N_w$ per molecule. The steps from (30.64) to (30.65) use this form, pure ice, a constant heat of fusion and a small lowering. They apply without change and give
>
> $$T_0-T=\frac{k_{\rm B}T_0^2}{L_1}\,\frac{N_s}{N_w},\tag{30.201}$$
>
> with $L_1$ the heat of fusion per molecule. The statistical route thus derives from a model what §30.2 took as the premise (30.63).

Then delete $s_{\rm liq}$, $s_{\rm ice}$ and $\Delta$, with their meanings, from the §30.4 row of `END-MATTER.md`. (30.201) keeps its number.

## 3. Blocking items

### A1. The sentence on the rows beyond the bounds is false (§30.3)

`ep303.md:193`; `chapter30.md:632`.

"The first four of the upper group exceed the bound by less than the stated 5 percent. The others do not." Copper sulfate (0.97) is 3 percent below 1 and zinc sulfate (0.98) is 2 percent below 1.

Replacement for the two sentences:

> Six of the ten lie within the stated 5 percent of the bound: hydrogen bromide, hydrogen iodide, perchloric acid and lithium hydroxide above it, and copper sulfate and zinc sulfate below it. Fluorosilicic acid, aniline, cadmium iodide and cadmium sulfate lie farther out.

### A2. The excess of sulfuric acid does not need a negative heat of splitting (§30.3)

`ep303.md:296`; `chapter30.md:735`.

By (30.127), $Q-Q_w>0$ whenever $(1-\alpha_{\rm s})D_{\rm s}$ exceeds the two reactant terms. All three heats can be positive. The salt term is present, because the table gives sodium sulfate α = 0.62. The same paragraph also says that the deficit of a weak acid "measures $(1-\alpha_{\rm a})D_{\rm a}$". The table takes each deficit against the chloride of the same base, so the base term cancels. The reading needs a completely split strong acid and equal salt terms, and neither premise is stated.

Replacement, from "When the acid is weak" to "such as the single stage, (30.72).":

> The deficit is taken against the chloride of the same base, so the term of the base cancels. If hydrogen chloride is completely split and the two salts have equal terms $(1-\alpha_{\rm s})D_{\rm s}$, the deficit of a weak acid measures $(1-\alpha_{\rm a})D_{\rm a}$, a product. The salts of the table are not completely split, so the reading is approximate. For hydrocyanic acid the deficit is 10.8. For acetic acid, of which the table says that 1 percent is split, the deficit is 0.4: if the salt terms differ little, its splitting absorbs little heat. A small deficit therefore does not show a split acid. An excess such as the 2.1 of sulfuric acid can come from the salt term, where the sulfate is partly unsplit and $D_{\rm s}>0$, from a negative $D_{\rm a}$, or from the failure of a premise such as the single stage, (30.72).

### A4. One premise is missing: the same α in both experiments (§§30.2 and 30.3)

`ep302.md:140` (`chapter30.md:382`) and `ep303.md:227` (`chapter30.md:666`).

(30.69) uses one α in $i_{\rm f}$ and in $i_{\rm c}$. The freezing reading is at about 0 °C and the conductivity at 18 or 25 °C, and §30.3 says that the concentrations can differ. With different α the statement "If $\varphi_{\rm os}=1$ and $\beta=1$, the difference vanishes" is false. The inference "between 0.76 and 0.88" in §30.3 needs the same premise.

In §30.2, insert after "Each chain has a premise that can fail.":

> One premise is common to both and is made here: the split fraction is the same in the two experiments. The freezing reading belongs to about 0 °C and the conductivity to 18 or 25 °C, and the two concentrations need not agree (§30.3).

In §30.3, replace "If the freezing values are taken as right and the count as ideal," with:

> If the freezing values are taken as right, the count as ideal, and the split fraction as the same at the temperature and concentration of both experiments,

### A5. A constant quotient does not need constant coefficients (§30.1)

`ep301.md:147`; `chapter30.md:219`.

"The two forms agree if $K=\alpha\delta/(\beta\gamma)$ is constant, that is, if each coefficient keeps its value". The coefficients can all change in one ratio and leave the quotient constant.

Replacement for that sentence:

> The two forms agree if the quotient $\alpha\delta/(\beta\gamma)$ is constant; it is then $K$. It is constant if each coefficient keeps its value while the composition changes.

### A6. The splitting alone does not force one number (chapter head)

`CH30-FRAME.md:9`; `chapter30.md:7`.

"If this is right, two instruments ... must give one number." (30.69) shows that the splitting can be right and the two numbers different.

Replacement for that sentence:

> If this is right, and if the parts move as they would at extreme dilution and do not otherwise act on one another, then two instruments that have nothing in common, the thermometer and the resistance bridge, must give one number for one solution at one temperature.

### A7. Solution 30.2(c) omits premises that the solution uses

`END-MATTER.md:156`; `chapter30.md:2189`.

Part (a) computes $\alpha=i-1$, which is (30.61). Its premises (one kind of split, no partial split, no association) are absent from (c). The equality of α at the two temperatures, which a comparison needs, is absent too.

Replacement for part (c):

> (c) Both routes need one kind of split into two particles, with no partly split forms. The freezing route also needs an ideal dilute solution, so that whole units are not joined, pure ice, a constant heat of fusion and a small lowering; it reads α from $i=1+\alpha$. The conductivity route needs complete splitting at extreme dilution and mobilities that do not change between that limit and this concentration. The two values of α are comparable only if the split fraction is the same at the temperatures and concentrations of the two measurements.

## 4. Non-blocking items

**B1. Solution 30.3, "Neither repair works"** (`END-MATTER.md:162`; `chapter30.md:2195`). Part (b) finds an aggregate size, 7.6, that does produce the difference. Replace "Neither repair works on the printed figures." with: "Pairs cannot produce the difference, and a change of mobilities needs $\beta$ above 1. Aggregates of 7.6 units would produce it, but that size rests on a denominator of 0.05."

**B2. Solution 30.4(c), "The reading"** (`END-MATTER.md:168`; `chapter30.md:2201`). The problem gives no reading; 0.502 K is computed. Replace with: "A measured lowering of $0.502\,\mathrm K$ would give $i=2.70$ only if the solution is dilute and the ice is pure."

**B3. The least-squares constants** (`ep304.md:84`; `chapter30.md:875`). The minimum is at ${}^{10}\!\log a=-8.94$, ${}^{10}\!\log b=2998$, not $-8.93$ and 2993. The root mean square 0.0071 is unchanged. Put "$-8.94$" and "2998" in the text. The grid search in `code/ch30/ep304_entropy.py` stops short; its check on line 46 must change with it.

**B4. The count beyond 7 percent is weak support (§30.3)** (`ep303.md:167` and `:344`; `chapter30.md:606` and `:783`). The conclusion is right and the number given for it is weak. The text calls the two 5 percent figures "limits or guesses". Read as limits, they allow a difference of at most about 10 percent, and 21 rows exceed 10 percent. Read as a spread of normal errors (a premise of this check), 7 percent puts about 27 of 86 rows beyond it, close to the 32 found; beyond twice the spread lie 14 rows, where about 4 are expected. Replace "Errors of measurement of the stated size do not account for the whole of the disagreement." with:

> If the two figures of 5 percent are limits, the difference cannot much exceed 10 percent, and 21 rows exceed it. If they are spreads of normal errors, about 4 rows should lie beyond 14 percent, and 14 do. On either reading, errors of measurement of the stated size do not account for the whole of the disagreement.

At line 344 replace "32 of 86 rows differ by more than 7 percent" with "21 of 86 rows differ by more than 10 percent, the sum of the two stated errors".

**B5. The square-root law in §30.1** (`ep301.md:87`; `chapter30.md:149`). The law is used before its statement. Replace the sentence that begins "By (30.243) of §30.5" with: "For a split of one body into two parts the law of mass action makes $\alpha^2c/(1-\alpha)$ constant, (30.242) of §30.5, so that a small $\alpha$ is proportional to the square root of the volume $1/c$."

**B6. Two symbols with two meanings inside one section.** $u$ is a mobility in (30.1) and a ratio of volumes in (30.6) (`ep301.md:63`; `chapter30.md:125`). Add after "a ratio $1:u$": "(here $u$ is a ratio of volumes, as in the memoir, and not a mobility)". In §30.4, $N_w$ is a constant of integration in (30.191) and a number of molecules from (30.198) on. Rename the constants $N_w$, $N_j$, $N$ of subsection 3 to $B_w$, $B_j$, $B$, also in the §30.4 rows of `END-MATTER.md`.

**B7. Virtual change in (30.182)** (`ep304.md:23`; `chapter30.md:814`). The reservoir keeps $T$ and $p$ fixed, and the change then alters them. The equality for $\delta Q$ also needs that no work other than pressure work is done. Replace "A change $\delta$ of the system consists of changes of $T$, $p$ and the numbers $n_j$." with: "A change $\delta$ is imagined, not carried out: it may alter $T$, $p$ and the numbers $n_j$ of the system about the values that the reservoir fixes. The only work is work of pressure."

**B8. "which is Planck's $-\ln C$"** (`ep304.md:158`; `chapter30.md:949`). The derivative of $G$ is $\mu_s$, with the opposite sign and units of energy. Replace "which is Planck's $-\ln C$ of the solute" with: "and its term in the numbers, divided by $-T$, is Planck's $-\ln C$ of the solute in (30.195), with $C\approx N_s/N_w$ and the gas constant replaced by $k_{\rm B}$".

**B9. "The 13 cannot come from association"** (`ep303.md:218`; `chapter30.md:657`). The same subsection above allows pairs that conduct. Add: "into uncharged aggregates that do not conduct".

**B10. Judgement on the rival rule** (`ep303.md:252`; `chapter30.md:691`). Replace "So closeness of fit" with "So, in this book's judgement, closeness of fit".

**B11. Fluorosilicic acid** (`ep303.md:193` and `:216`; `chapter30.md:632` and `:655`). H₂SiF₆ gives three ions, 2 H⁺ and SiF₆²⁻; the table takes g = 2. With g = 3 the value 2.46 is inside the bounds. Add after the sentence on the upper group: "The bound for fluorosilicic acid rests on the paper's two ions; with the three of H₂SiF₆ the row lies inside it." At line 216, replace "One formula unit gives seven particles" with "One formula unit gives six molecules of HF, and SiO₂ besides if that stays dissolved".

**B12. Two elliptic sentences.** `ep301.md:129` (`chapter30.md:201`): replace "A ranking across classes, such as an acid against a salt, is not." with "A ranking across classes, such as an acid against a salt, is not protected in this way." `ep302.md:108` (`chapter30.md:350`): replace "Measuring one gives the other" with "At one temperature and concentration, measuring one gives the other", because α can depend on both.

**B13. "Needs" and "requires" for (30.62)** (`ep301.md:137` and `:159`; `chapter30.md:209` and `:231`). By (30.9) the step needs complete splitting in the limit and an unchanged sum $\Sigma$; unchanged mobilities are sufficient and not necessary. §30.2 says "sufficient". At line 137 replace "needs that the mobilities do not change with dilution" with "holds if the splitting is complete in the limit and the sum of mobilities does not change with dilution". At line 159 replace "with constant mobilities, as (30.62) requires" with "with a constant sum of mobilities, on which (30.62) rests".

**B14. Ten rows or eleven** (`ep303.md:193`; `chapter30.md:632`). With the g = 1 that the table assigns, boric acid at 1.11 lies above its bound, which makes eleven rows. The text counts ten and then discusses boric acid. Replace "the freezing column leaves it in ten." with "the freezing column leaves it in ten, not counting boric acid, whose g is this book's assignment."

**B15. The Faraday constant in Problem 30.1** (`END-MATTER.md`, Problem 30.1; `chapter30.md:2159`). Solution 30.1 uses $\mathsf F=96485$ C/mol, and the chapter gives the value nowhere else. Problem 30.4 gives its constants. Add to Problem 30.1, after "completely split.": "Take $\mathsf F=96485\,\mathrm{C/mol}$."

**B16. Query: 0.8923 or 0.8922** (`ep304.md:67` and `:79`; `chapter30.md:858` and `:870`). The text fixes the constants at $x=0.8923$ for 100.1°; the table prints 0.8922 as observed, with difference 0. One of the two is wrong, or Planck prints both. I did not open the page.
