> **Superseded draft.** The last chapter version committed before this file appeared was [`ed86728`](https://github.com/az9713/thermodynamics-and-its-history/blob/ed86728/ch25/chapter25.md). See the [repaired rewrite at `ec062d7`](https://github.com/az9713/thermodynamics-and-its-history/blob/ec062d7/ch25/chapter25.md) before acting on these findings.

# Review A of Chapter 25 — axis P and the numbers

**Verdict before repair — P3. Eight blocking items and three non-blocking items.** The six Nilson and two Cleve weighings, the binary-mixture calculation and all four Winkler transcriptions survive independent recalculation. A reversal of reading direction on Russian p. 67, an inconsistent decimal, a unit statement and missing measurement details require changes.

## 0. Method

I reviewed the complete W4 manuscript in ch25/chapter25.md, lines 1–1225, including the 56 notes and eight worked solutions. Line references below use the copy with SHA-256 beginning 7981cf37e0ce31ce. I worked alone in a separate Codex review session. I cannot certify use of a different underlying model from the writers.

I started with the plan, source scans and arithmetic, before opening the completed manuscript. I transcribed the key measurements and evaluated the reductions independently. I then checked the chapter, its choice of comparison sets, its exercises and the scripts. The precise comparison sets and exercises were available to me only in the chapter. I used BOOK-SPEC §6 and BOOK-DESIGN §3.6 and the axis P rubric. I changed only this review in the book tree.

## 1. Results and proofs

| Lines | Results | Verdict |
|---|---|---|
| 64–120 | (25.1)–(25.5) | The development of the cylinder gives height and angle proportional to the number. A full turn changes the height by one pitch, and a half-turn reverses the direction. The nearest multiple minimizes the absolute angular remainder, including at a tie. At 45° the pitch equals the circumference. The change 85 to 87 gives π/4 and h/8. Fig. 25.2 shows the stated points and discloses the scale change. |
| 145–219 | (25.61)–(25.63) and the insertion test | Both rank tallies and the separate family test reproduce. Insertion changes a straddling rank difference by one. The conditional midpoint for the missing term is 73. |
| 223–347 | (25.64), Meyer and Odling | All 22 distinct intervals and 45 subtractions check, including the two disagreements with Odling's printed arithmetic. The interpolated 73.05 is properly distinguished from Meyer's dash. |
| 377–432 | (25.121)–(25.124) and the vertical test | Dates and all four displayed series agree. The explanation reads the last column in reverse while calling it downward. B1. |
| 455–510 | (25.181)–(25.183) | Correct counts and adjacent-order criterion. The telescoping proof is sufficient. The three declines refer to successive occupied cells, distinct from all inverted pairs. |
| 521–548 | (25.184)–(25.186) | Reference factors cancel correctly with a common amount of material. The error identity is exact for positive old and new density. B2, B3 and B6. |
| 576–650 | (25.241)–(25.244) and predictions | The equivalent relation, cutoff on curvature for increasing interpolants and simultaneous affine calculation are valid. The numerical predictions are kept apart from the reconstructed means. B3 concerns the units in the prose. |
| 680–734 | (25.301)–(25.304) | Density inversion, conditional cavity calculation, discrepancies and elapsed time reproduce. B5 and B6 concern the observations and their uncertainty. |
| 766–893 | (25.361)–(25.370) | Conservation of metal, complete sulfate formation, a specified oxide formula and additive mass increments are the needed assumptions. The reciprocal mixing law follows. B7 concerns uncertainty. |
| 920–1054 | (25.421)–(25.433) | The back titration, both reductions, first-row inconsistency, fourth-row rounding test and conditional thermal calculation are correct. B8 concerns measurement detail and uncertainty. No expansion coefficient has been measured here. |
| 1095–1113 | Problems and solutions 1–8 | All answers reproduce. Solution 4 gives the correct prefix for the decimal at issue in B2. N1 concerns the wording of Problem 6. |

B4 concerns status labels across these sections.

## 2. Measured findings and the four required items

| Case | Measurement model, data and inference | Uncertainty in the reviewed copy |
|---|---|---|
| Indium | Equivalent and density give three conditional volumes. No underlying weighings available here. | Sensitivity identity only. B6. |
| Gallium spectrum | The identification and its limitations are discussed. The paper supplies line positions omitted by the text. | Intensity calibration and wavelength precision answer different questions. B5. |
| Gallium densities | (25.301) and the reference water temperatures are explicit. The later 5.956 is correctly kept separate. | Range and deviations only. B6. |
| Gallium melting | Six values, mean, range and common preparation are present. | Missing standard error. B6. |
| Scandia | Both sets of conversions reproduce. Density 3.8 is approximate, and the mixture is a conditional reconstruction. | The chemical impurity and the numerical resolution of the weighings are separate issues. B7. |
| Germanium | The chloride reduction is explicit. The oxide composition lacks the observation equation. The densities and boiling point are reported values. | The test of a possible misprint does not measure scatter. B8. |

For the repairs, apply (a) the author's uncertainty first, then (b) scatter for comparable repeats, (c) a stated instrument division or (d) a conditional bound from the last digit. No instrument division was located for the point values below. For (b), label the result “modern estimate from the reported values”. Under equal precision and independent error, the estimated standard deviation of the mean is

$$s_{\bar q}=\sqrt{\frac{\sum_i(q_i-\bar q)^2}{n(n-1)}}.$$

This follows by dividing the sample variance by $n$ for the mean. For a pair it reduces to half the absolute difference. Shared preparation and calibration errors need separate treatment. For (d), use the label “bound from the printed digits” and assume nearest rounding. Half a unit in the last place bounds rounding alone. It supplies no guarantee of accuracy. No such rounding assignment is needed for a conjectured weight or a hypothetical prediction.

## 3. Numerical checks

- Newlands, lines 145–206. Both tables have 56 cells, six doubly occupied, and 49 adjacent pairs. In 1865 the counts by step 2, 5, 6, 7, 8, 9, 10 are 1, 2, 6, 30, 6, 3, 1. In 1866 steps 6, 7, 8 have counts 6, 37, 6. The published comparison sets yield 17 matches, 29 nonmatches and 3 unscored. Among exact sevens those counts are 15, 19 and 3. The nitrogen example gives 7, 14, 14, 14.
- Meyer and Odling, lines 225–347. The three rounded differences are 46.73, 46.27 and 46.83. Odling p. 644 prints 296.5 − 108 with result 88.5, although the operation gives 188.5. His p. 643 value 196.5 recovers 88.5. The other disagreement is 184 − 137 = 47 against 48. The book retains both.
- The 1869 dates in (25.121)–(25.122) convert to Monday 1 March, Thursday 18 March and Saturday 17 April, with 17 and 30 elapsed days. The alternative Saturday 13 March gives 5 days. The two density reports were 140 days apart, the two 1879 presentations 147 days apart, and the 26 February 1886 letter and 1 March telegram 3 days apart.
- The German grid has 2 + 7 + 12 + 19 + 15 + 11 = 66 occupied cells, 62 named cells, 63 symbols and 11 question marks. All 19 rows pass. The three downward decreases are −1, −3 and −6, with one zero for Rh and Ru. The K–Rb–Cs increments are 46.4 and 47.6. Meyer's later comparisons are 15.98, 16.05, 46.16, 47.50, 88.5, 87.9, 85.4 and 95.1.
- Table II of the developed system has 58 cells carrying numbers in groups I–VII. The six comparison means are 44, 68.5, 70.15, 70, 71.5 and 73. The two coupled vacancies give 205/3 and 215/3. The five density quotients are 2.933333, 3.487179, 5.913043, 5.538462 and 4.727273 to six places. The two chloride quotients are 1.929487 and 1.893805. The associated midpoint boiling temperature is 86 °C. The proposal is the qualified figure near 100 °C.
- Gallium. Reference water masses are 13.617021 and 97.725358 mg from the stated inputs. The ratio of the specimen masses is 9.0625. The hypothetical empty volume fraction is 247/1187 or 20.80876%. Against 6.0 and 5.9 the early discrepancies are −21.6667% and −20.3390%, later −1.08333% and +0.59322%. The treated sample differs by 0.021.
- Scandium. The six $Q$ values are 127.616080, 127.657993, 122.716424, 116.991187, 112.849285 and 105.832331. The last one would give 179.664661 under the dioxide assignment and 134.748496 under the sesquioxide assignment. Cleve's pairs give 44.911793 and 45.120370. Using the printed 105.83, 132 and 45.94 gives $f=0.1320032353$, a mass of 0.043534667 g and an ytterbia/scandia mass ratio 6.57557. Using 0.043 g literally gives 6.66977. The chapter correctly reports tension with the phrase “seven to eight”. The Davy columns differ by 16, 14.6, 16.4, 16, 17, 16 and 16.5.
- Germanium. The three volume quotients are 13.223624, 22.164576 and 113.301537. The expansion coefficient needed under the stated assumptions is $3.8273568\times10^{-4}$ per kelvin. The four mass pairs give chlorine percentages 71.332709, 66.146264, 66.188034 and 66.181129. They give atomic weights 56.858186, 72.409631, 72.274649 and 72.296950 to six places. The last of these is 72.296949893… before rounding, so 72.2969 to four places in line 990 is correct.
- Even the lowest first-row percentage under nearest rounding is 71.298829… against a printed 66.177. The two implied masses in (25.428) are 0.070610859 and 0.115012769 g. For row four, holding chlorine fixed and using the printed percentage gives 0.290396180 g, which rounds to 0.2904. The four reported percentages imply 72.310290, 72.410485, 72.274759 and 72.294138. These reproduce the published weight column. The means from the reported weights, all mass pairs and last three mass pairs are respectively 72.32, 68.459854 and 72.327077. These three numbers answer different questions.
- Solutions. Recalculation gives two turns and 1½ turns, 37/49, 17 and 5 days, 5670/371 and a change −0.203231634 with alternative 3780/371, 205/3 and 215/3 with $c=-2$, mean 5.935 and water mass 116000/1187 mg, ratios 255/253 and 38/35, then 1/225 and 3/4700. The stoichiometric inversion in Solution 7 assumes positive subscripts and $0<f<1$.

## 4. Scripts

All 22 read-only checks exited successfully and printed PASS under Python with UTF-8 and bytecode writing disabled.

- Eight episode scripts, units.py, problems.py, xref_check.py and symbol_scan.py. The last two report eight episodes, 50 tagged equations, 56 notes and no undeclared mathematical symbols.
- Eight step6-checks scripts. I retained the distinction between a check passing and a historical disagreement flagged by that check.
- check_links.py in local mode checked 233 anchors and 29 figure sources. render_check.py ran on a temporary loopback server in my process, closed after the check. Both 1400 and 390 px widths passed with 30 images, zero math errors, zero broken images and zero wide blocks. The mobile check reported 49 equations in local scrolling regions.

I did not run the writers or the network sweep. The grid checks for §§25.2, 25.4 and 25.5 read draft manuscripts. I separately checked that all 120, 21 and 29 table lines in those drafts occurred in the reviewed manuscript. The scripts test some printed decimal expansions by rounding even when the text uses a truncated prefix. See B2 and N2.

## 5. Page images checked

These are page-image checks of the relevant entries from the local source cache. Reprint pagination is identified separately.

- De Chancourtois, Comptes rendus 54, pp. 757–758, 967 and 969. Newlands, Chemical News 12, p. 83, and 13, pp. 113 and 130. Meyer, 1864, p. 137. Odling, Quarterly Journal of Science 1, pp. 643–645.
- Mendeleev, Russian Chemical Society journal 1, pp. 67, 70, 76–77. German abstract, Zeitschrift für Chemie 12, pp. 405–406. Seubert's 1895 reprint, Meyer pp. 11, 16 and Mendeleev pp. 54, 56, 92 and 94–96. I did not upgrade the OCR of the earlier Annalen printings.
- Comptes rendus 81, pp. 493–494 and 970–971, 82, p. 1037, 83, pp. 612–613, 88, pp. 646–648, and 89, pp. 419–422. The Royal Society President's Address, p. 329.
- Winkler, Journal für praktische Chemie, series 2, 34, pp. 201–204, 212 and 224. Mendeleev's 1889 lecture, p. 648.


## 6. Blocking defects

**B1. Lines 413–415 following (25.124).** On p. 67 of the Russian paper the lower table's rightmost column reads Ba, Cs, J, Te, Sb, Sn from top to bottom. To traverse 118, 122, 128, 127, change “Moving downward” to “Reading up from the foot of the rightmost column on p. 67”. Define the test in line 415 by the order in which the entries are traversed. The full tables on Russian p. 70 and German p. 405 put Sn, Sb, Te, J in descending page order. Their arithmetic stands.

**B2. Line 536, (25.185).** $75.6/7.42=3780/371=10.188679245\ldots$. Use $10.1886\ldots$ as in Solution 4, line 1109, or $\simeq10.1887$ with no ellipsis. Keep the historical 10.2. A four-place rounding check in ep254_tables.py accepts 10.1887 as an approximation.

**B3. Lines 32, 523–530, 638 and 933, (25.184) and (25.422).** Define $M$ as the mass of the stated common amount and $M_H$ as the mass of the same amount of hydrogen atoms. The current “mass per amount” conflicts with the later definition. Replace the claim that volumes have the same units as densities. For water as reference, the volume unit is $M_H/\rho_{\rm water}$ and $d=\rho/\rho_{\rm water}$. The product of the numerical volume in those units and $d$ gives the relative atomic or formula weight. Keep the reference conditions explicit.

**B4. Lines 15–17 and 377–1065.** The promised bracketed classifications largely stop after §25.2. “Measured finding” is absent, even for the periodic law. BOOK-DESIGN §3.6 rules 2 and 7 require the reader to know each result's standing. Add a short key by result or range in §§25.3–25.8, or restore inline labels. Identify the periodic regularity as a measured finding. Distinguish the historical assignments, measured inputs, assumptions, conditional estimates and exact deductions, and flag unresolved data gaps and discrepancies.

**B5. Lines 678–684 and 1177, note [^256-1].** Give the actual approximate line positions from Comptes rendus 81, p. 494, for the spark observations in the zinc chloride fractions. The narrow violet line was near 417, with a very weak line near 404 on the author's wavelength scale. The page gives no unit or calibration uncertainty. State the dependence of wavelength on the calibration of a scale reading. The nominal difference is 13 scale units. If rounded to the nearest unit, each rounding error is bounded by 0.5 and the difference lies between 12 and 14 from rounding alone. Make the condition on correct identification explicit at line 684. Conservation can carry evidence back to the ore only if the spectral identification holds and introduction en route is excluded. Wavelength precision and sensitivity to concentration are different questions.

**B6. Lines 532–548, 693–701 and 721–734, (25.185)–(25.186) and (25.301)–(25.304).** Carry the sensitivity argument through to numerical uncertainty.

- At printed resolutions 37.8 and 7.42, (d) gives half-steps 0.05 and 0.005. With multiplier $z$ the numerical volume lies between $z(37.75)/7.425$ and $z(37.85)/7.415$. For $z=3$ these are $15.252525\ldots$ and $15.313553\ldots$.
- For the approximate May result the half-steps would be 0.5 mg and 0.05. The inferred water mass then lies between $63.5/4.75=13.368421\ldots$ and $64.5/4.65=13.870967\ldots$ mg, conditional on rounding. This calculation cannot constrain the cavity error.
- For the 23 °C pair, (b) gives $s\simeq0.04950$ and $s_{\bar d}=0.035$. Line 721 already has the latter number as a deviation. Interpret it conditionally as the standard error of the mean. Keep 5.5–6.2 apart and treat 5.956 at 24.45 °C separately, with half-step 0.0005.
- For the six melting observations with mean $30.15166\ldots$ °C and range 0.02 °C, (b) gives $s\simeq0.00983$ °C and $s_{\bar T}\simeq0.00401$ °C. The common preparation caveat remains important.

**B7. Lines 773, 817–834 and 847–876, (25.366)–(25.370).** For operation 13 alone, 127.62 and 127.66 give 127.64 with a conditional standard error 0.020. Later fractions change composition. Pooling the six values would have no physical justification.

- $Q=80x/(y-x)$ and $A=120x/(y-x)-24$ increase with $x$ and decrease with $y$ for $0<x<y$. For (d), pair the least oxide with the most sulfate for the lower bound and reverse for the upper. Each four-place mass has half-step 0.00005 g. For Cleve's first sulfate mass 1.451 g the half-step is 0.0005 g. Rounded outwards, the intervals for operation 21 and the Cleve pair are $[105.7738,105.8909]$, $[44.8641,44.9595]$ and $[45.1037,45.1370]$. The latter two are disjoint, so final digit rounding cannot explain the spread.
- If one treated 44.91 and 45.12 as comparable repeats, their mean and standard error would be 45.015 and 0.105. The preparation changed. This calculation cannot establish the precision of Cleve's adopted 45. For the approximate density 3.8, quote the conditional half-step 0.05.
- As an optional sensitivity test, take half-steps 0.005, 0.5 and 0.005 for the three printed inputs 105.83, 132 and 45.94 in (25.370). In the physical range $Q_s<Q<Q_y$, the inferred $f$ increases with $Q_s$ and $Q_y$ and decreases with $Q$. The corners give $0.13018<f<0.13381$. This describes the effect of rounding those three inputs alone. The end members and mixture model can carry larger errors.

**B8. Lines 920–953 and 985–1026, (25.421)–(25.430).** For the published weight column the sum of squared deviations about 72.32 is 0.0116, giving $s\simeq0.06218$ and $s_{\bar A}\simeq0.03109$ by (b) under the stated assumptions. This is descriptive scatter conditional on taking that column as printed. Leave the first-row inconsistency and the fourth-row rounding test intact. For (d) the densities 5.469, 4.703 and 1.887 have half-step 0.0005 each, and 86 °C has half-step 0.5 °C. Connect the density observations to the reference-water mass relation (25.301) where appropriate.

Winkler p. 212 reports oxidation with nitric acid, evaporation and ignition. Under complete conversion and quantitative recovery, the observation equation for germanium is $100m_{\rm Ge}/m_{\rm oxide}$ and oxygen is the complement to 100. The page lacks the underlying masses. The reported 70.38 and 29.62 have half-step 0.005 percentage point, with complementary errors. Their agreement or disagreement counts as one test.

Include the new arithmetic from B5–B8 in saved verification scripts. A single short general derivation of the errors of a mean and of the rules for last digits can support all four sections.

## 7. Non-blocking items for axis P

**N1. Line 1100, Problem 6.** Ask for the mass of water filling the same volume, or for the product of volume and reference water density. “Volume-mass product” has the wrong dimensions. The requested quantity is clear from (25.301) and Solution 6 at line 1111.

**N2. Checks for lines 145–347, 455–510 and 638–650.** The scripts ep252_orders.py, ep254_tables.py and ep255_prediction.py should check the tables in chapter25.md as well as in the drafts. The manuscript at lines 643, 645, 646 and 650 correctly gives the decimal prefixes 3.4871…, 5.5384…, 4.7272… and 1.9294…. The rounded numbers used in ep255_prediction.py are 3.4872, 5.5385, 4.7273 and 1.9295. Test the distinction between a prefix and a rounded approximation separately, as in B2.

**N3. Line 1197, note [^257-5].** Correct the French quotation before release. The image of Cleve p. 420 reads “l’examen spectral, que M. Thalén a eu l’obligeance d’exécuter”. The manuscript ends it “de faire”. This is a historical quotation issue, outside the numerical score.

## 8. Axis P score

I sampled (25.2), (25.62), (25.64), (25.123), (25.182), (25.185), (25.244), (25.303), (25.368) and (25.429), including the measured findings underlying the last three and (25.185). All ten have a derivation or measurement account. I count one wrong decimal and four incomplete uncertainty accounts, giving $r=1$ and $g=5/10=0.5$. This gives **P3 before repair**. The other issues above concern material outside this sample, definitions or the status of claims. A fresh check of the repaired text and scripts is needed before crediting P4. Historical coverage, image rights and live link availability require separate checks.
