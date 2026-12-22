# Chapter 30 plan. Ions

Written 2026-12-22, at the end of the source research. This file is for the writers. The reader does not see it.
Sources: `EVIDENCE.md` Part 34 (REPORT 34.1 dissociation, 34.2 rate and Planck, 34.3 Nernst, 34.4 lives), `LEDGER.md` (62 entries, L30-D01 to D17, R01 to R14, N01 to N13, V01 to V18), `LIVES.md` ("Chapter 30 persons").
Access marks: IMG = compared with the page image; OCR = machine-read text only; NO = not opened. Types: D = document of the time; R = later recollection; H = historian.

## 1. The question and the claim

**Question for the reader.** Why do salts count for more molecules than they contain?

**Answer that the chapter can support.** The laws of dilute solutions count dissolved particles. Salts, strong acids and strong bases give more particles than formula units, because a part of them is split into ions. Four kinds of evidence meet: freezing points, conductivity, the diffusion of salts, and the voltage of cells with one salt at two concentrations. The conductivity fraction of 1887 agrees with the freezing-point factor for most of 90 substances and not for all. The laws are limiting laws: they hold for particles that do not act on one another, and ions act on one another at long range.

**Second question, from the end of Chapter 29.** What fixes a rate? The chapter can give a regularity (1889), a hypothesis that accounts for it, and the premise that the hypothesis hides. It cannot give a derivation of the rate law.

## 2. Story line

1. **Pick-up.** §29.8 ends with two open questions: "Why does $i$ exceed one?" and "what fixes a rate?" It has the factor $i$ as a measured number, the model $i=1+(g-1)\alpha$ as (29.438) with no test, a letter of Arrhenius without a printed date, and a test of a dilution law.
2. **30.1** goes back to 1883. A thesis on conductivity splits a dissolved substance into an active and an inactive part. It has ions that move freely, but no count of particles and no absolute fraction.
3. **30.2** gives the count. Van 't Hoff's $i$ and the conductivity fraction are made to measure one number.
4. **30.3** puts the statement to the test on 90 substances, and shows what the table does and does not prove.
5. **30.4** goes to Kiel in the same months. Planck obtains the laws of dilute solutions from the entropy principle, with no electrical datum. The result counts molecules and says nothing about what they are.
6. **30.5** takes the split as a chemical equilibrium. A law with one constant follows and holds for weak acids. The opponents of 1888 are heard. The premises show why strong electrolytes do not have to obey it.
7. **30.6** asks what only charged parts can do. Two ions with different speeds must travel together, so the slower one holds the faster one back. A voltage appears where two solutions meet.
8. **30.7** builds a cell from one salt at two concentrations. The voltage measures the free energy of dilution.
9. **30.8** returns to the second open question, the rate. It closes the chapter with the dispute of 1892 on what the thermodynamic proof of the split proves.
10. **Hand-over to Chapter 31.** In May 1892 Planck writes that the split follows "nicht aus den beiden Hauptsätzen der Wärmetheorie an und für sich, sondern aus der Annahme gewisser idealer Prozesse", and that the method has "keine beweisende Kraft, sondern nur eine heuristische Bedeutung" (ZPC 9, p. 637, IMG). These sentences restate, with footnotes, Planck's lecture at Halle of 24 September 1891 (ZPC 8, pp. 649, 654–656), which Arrhenius had attacked. The last footnote points to p. 656. There Planck says that a proposition found by ideal processes and contradicted by experience would for the first time open the prospect of finding the limit of the ideal processes, "und vielleicht auch des zweiten Hauptsatzes überhaupt" (IMG, `.ignore/step6/ch31/ch31-planck.md`). So a document joins the chapters: the dispute on ions leads to a possible limit of the second law. What is **this book's** step is the word *probable*: neither the lecture nor the papers of 1892 speak of probability. Chapter 31 asks whether the increase of entropy is exact or only very probable. Chapter 30 names the lecture in one or two sentences and leaves its content to Chapter 31 (decision 3 in section 9).

## 3. The eight sections

| Section | Equation tags | Note prefix | Script |
|---|---|---|---|
| 30.1 | (30.1)–(30.60) | 301-n | `ep301_active.py` |
| 30.2 | (30.61)–(30.120) | 302-n | `ep302_count.py` |
| 30.3 | (30.121)–(30.180) | 303-n | `ep303_table.py` |
| 30.4 | (30.181)–(30.240) | 304-n | `ep304_entropy.py` |
| 30.5 | (30.241)–(30.300) | 305-n | `ep305_dilution.py` |
| 30.6 | (30.301)–(30.360) | 306-n | `ep306_diffusion.py` |
| 30.7 | (30.361)–(30.420) | 307-n | `ep307_cell.py` |
| 30.8 | (30.421)–(30.480) | 308-n | `ep308_rate.py` |

`ch30/CH30-FRAME.md` fixes the shared results with their tags. A section that needs such a result cites the tag and does not wait for the other writer. The section that owns the tag must print the formula in the form of the frame.

### 30.1 Stockholm and Uppsala, 1883–1884. The part that conducts

**Question.** Why does the conducting power of a dissolved molecule rise when the solution is diluted?

**Persons.** Arrhenius (core). Edlund, Pettersson, Hammarsten (thanks in print). Ostwald (visit, type R). Cleve (brief, type R and H). Williamson, Clausius, Hittorf, Kohlrausch (use of their work).

**Sources.** S. Arrhenius, *Recherches sur la conductibilité galvanique des électrolytes*, Bihang till K. Svenska Vet.-Akad. Handlingar 8, no. 13 (part 1, pp. 3–63) and no. 14 (part 2, pp. 3–89); presented 6 June 1883; title year 1884. Scan `recherchessurla00arrhgoog`: part 1 leaf = page + 5, part 2 leaf = page + 71. IMG: part 1 pp. 36, 61 and the introduction (leaf 9); part 2 pp. 3, 5, 6, 13, 16, 31, 72, 87, 89. The rest is OCR. Ostwald, *Lebenslinien* I, pp. 215–223 (R). Walker's memorial lecture, 1928 (H).

**Content.**
- Situation: electrolysis for a reader who has not met it: cell, electrodes, ion, cation, anion, resistance, specific and molar conductivity. Hittorf's transport numbers and Kohlrausch's sum rule as inputs (use of work; Hittorf 1853 is IMG on p. 203 only; Kohlrausch 1876 and 1879 are NO).
- Part 1: the measurement (45 bodies), the exponent of dilution (p. 34), proposition 13 (p. 61: limit at extreme dilution, simple *molecules*, not ions). Tab. B′ (p. 36) is computed from Lenz's numbers and is not Arrhenius's measurement.
- Part 2: proposition 15 (p. 5), the three explanations left open (p. 5), the definition of the activity coefficient as a ratio of two numbers of ions (pp. 5–6), the hypothesis of Williamson and Clausius with "deux iones librement mobiles" (p. 6) and the objection on free potassium in footnote 2 of the same page, the active part defined by motion (p. 13), no absolute value (p. 16), the free ions of perfectly active bodies (p. 72), mass action found without Guldberg and Waage (p. 87, n. 1), the conceded limit (p. 89).
- Consequence: the marks (H, Walker only), Ostwald's visit (R). The reports hold no source for a travel grant. Cleve's question (R) is a late recollection; the same objection stands in print in the thesis itself (part 2, p. 6, n. 2).

**Proofs and premises.**
1. Conductivity of a solution of ions from their speeds. Premises: speed proportional to field; ions move independently; no convection; steady state.
2. Transport number from the same model, and what a transport experiment measures. Premise: no change of water at the electrodes, or a stated correction.
3. The fraction as a ratio of conductivities needs **constant mobilities** between the two dilutions. State that 1884 does not make this step with numbers.
4. Clausius's argument: if a current of any size, however small, decomposes the salt with no threshold, then exchange occurs without a field. State it as a model argument, not as a theorem.

**Numbers.** Relative values of p. 14–16 in units of 10⁻⁸ (OCR: KCl 911, HCl 284·10⁻⁷, acetic acid 1,26·10⁻⁷): use only with the mark "machine-read", or get the page images first.

**Ends with:** the active part has no absolute number and no link to freezing points.

**Do not claim:** that the thesis almost failed; that 1884 does not speak of free ions; that 1884 gives $\alpha=\Lambda/\Lambda_0$ with values; that Cleve or Thalén are named in the thesis (OCR search: not found).

### 30.2 Würzburg, Graz and Stockholm, 1886–1887. Two ways to count

**Question.** How can one number come from a thermometer and from a resistance?

**Persons.** Arrhenius, van 't Hoff, Kohlrausch (lent solutions and suggested work: ZPC 1, p. 295, D, IMG). Nernst, Boltzmann and Ostwald at Graz (Ostwald's account, R).

**Sources.** Arrhenius, "Über die Dissociation der in Wasser gelösten Stoffe", ZPC 1 (1887), 631–648: read at the Swedish Academy 8 June and 9 November 1887 (the two parts), number issued 27 December 1887; leaf = page + 5; all IMG. Arrhenius on viscosity, ZPC 1, 285–298, dated Graz, 20 April 1887 (pp. 285, 295, 297, 298 IMG). Letter to van 't Hoff, 30 March 1887, in Walker's English (H, translation). Van 't Hoff, ZPC 1, p. 501.

**Content.** The letter; the sentence of April 1887 (p. 297: active molecules split into their ions); the definition of the fraction (p. 632: "Aktivitätskoeffizient"); $i=1+(k-1)\alpha$ (p. 633); the two assumptions (p. 637); association excluded (p. 638); the exceptions (p. 639); the objections named by Arrhenius (pp. 637–639) and Arrhenius's answer with the charge of the parts.

**Proofs and premises.** (Own the tags 30.61 to 30.66 of the frame.)
1. Count of particles: exact counting, with $g$ and $\alpha$ defined. Premise: one kind of split, no intermediate ion, no double molecules.
2. Freezing: $T_0-T=K_f\,i\,m$ from the solvent's chemical potential. Premises: A1 ideal dilute solution; A4 pure ice; A5 constant latent heat and small lowering. $K_f=1.860$ K kg/mol from $R=8.3145$, $T_0=273.15$, $L=6009.5$ J/mol, $M_w=0.018015$ kg/mol. Van 't Hoff's own formula gives 18.87 (with 273 and 79).
3. Osmotic pressure $\Pi=icRT$ under the same premises.
4. Conductivity: $\alpha=\Lambda/\Lambda_0$ is **not** thermodynamics. It needs constant mobilities (A6).
5. What agreement of the two values shows: both premises together. It does not prove one alone.

**Ends with:** the statement is ready for a table.

**Do not claim:** that Arrhenius worked *with* Boltzmann (Ostwald says Arrhenius worked in the institute; no joint paper, letter or thanks was found); the year 1887 for the first idea of the letter beyond what the letter says; a wording of the original letter (only an English translation was seen).

### 30.3 Stockholm, June to November 1887. Ninety substances

**Question.** How well do the two counts agree, and where do they fail?

**Persons.** Arrhenius; Raoult, Kohlrausch, Ostwald, Rüdorff (their data); van 't Hoff (the two equilibrium tests).

**Sources.** ZPC 1, pp. 634–648 (IMG). Raoult, *Ann. chim. phys.* (6) 2 (1884), pp. 82–83 and 100–101; (6) 4 (1885), pp. 402–403 and 407 (IMG). Kohlrausch, *Ann. Phys. Chem.* 26 (1885), pp. 195–196 (IMG). Van 't Hoff, ZPC 1, pp. 505–508 (IMG).

**Content.**
- The table with its four classes: 12 non-conductors, 15 bases, 23 acids, 40 salts; 86 rows with both values. Print the whole table or a selection with a rule stated; do not pick only good rows.
- Primary data: Raoult measured and reduced the lowering per gram in 100 g of water; Arrhenius divided by 18.5. 54 of 55 rows compared agree; KNO₃ is a rounding.
- Statistics of the book: mean absolute difference 0.140, correlation 0.926, 42 of 86 rows differ by more than 5 per cent (corrected 2026-12-22: 43 counted one row at exactly 5 per cent), 13 rows differ by 0.01 from recomputation by rounding.
- The largest disagreement: H₃PO₄, 2·32 against 1·24, not discussed in the paper. Then H₂SiF₆, CdI₂, CdSO₄. The paper excludes H₂SiF₆ (p. 637) and names six sulfates and iodides as exceptions (p. 639: MgSO₄, FeSO₄, CuSO₄, ZnSO₄, CdSO₄, CdI₂). The three cadmium values are Rüdorff's. The author's own error estimates are on p. 636: about 5 per cent for most, 10 to 15 per cent for the values from Grotrian and Klein. The two methods work at different temperatures (p. 637). The value of H₃PO₄ is Raoult's.
- Additive properties (pp. 640–648): heat of neutralization, specific volume, refraction, conductivity, Raoult's ion values 20, 11, 15, 8. The logic: if the parts are independent, properties add. Additivity does not prove the split (E. Wiedemann says this in 1888; see 30.5).
- The two equilibrium tests left by Chapter 29: BaSO₄ with K₂CO₃, coefficient 1 for full splitting against van 't Hoff's 1·07; calcium bicarbonate, 1/3 against 0·39 and found 0·37866. The 1887 table has no bicarbonate, so "with Arrhenius's $\alpha$" cannot be computed for it.

**Proofs and premises.** Propagation of a 5 per cent error in $t$ and in $\alpha$ to the two values of $i$ (independent errors as a premise). The law of mass action written with ions for both equilibria: common ion cancels; equal activity coefficients of the two divalent anions as a premise; $[{\rm HCO_3^-}]=2c$ as a premise (no other source of the ion). Conductivity additivity needs complete dissociation or the factor $\alpha$.

**Numbers.** `table1887.py`, `primary1887.py`, `additive1887.py`, `vanthoff_tests.py` hold all rows. **Printed errors:** p. 633 says 1 g in 1 liter; the data belong to 1 g in 100 cm³ or 100 g of water, a factor of 10. This is strong evidence, not a printed correction: the test of $\alpha$ uses a rule for the limit that is this book's. Misprints: "KON"; $b-d$ for $d-b$ in the formula of specific weight.

**Ends with:** the count is right for most rows; what fixes $\alpha$ at a given dilution is open.

**Do not claim:** proof of the hypothesis by the correlation; that the author ignored H₃PO₄ for ever (in June 1888 Arrhenius ascribes it to a wrong determination of the content, ZPC 2, p. 503, OCR); H₃PO₄ as an error of Arrhenius.

### 30.4 Kiel, 1887. Molecules counted by entropy

**Question.** Can the number of dissolved molecules be read from the laws of heat, with no electrical measurement?

**Persons.** Planck (core). Raoult (data). Ostwald as editor (footnote "Der Herausgeber W. O.", ZPC 1, p. 577). Arrhenius (cited by Planck).

**Sources.** M. Planck, "Ueber das Princip der Vermehrung der Entropie": second memoir, *Ann. Phys. Chem.* 31 (1887), 189–203, Kiel, February 1887 (gases only); third memoir, 32 (1887), 462–503, Kiel, July 1887. "Über die molekulare Konstitution verdünnter Lösungen", ZPC 1 (1887), 577–582, October 1887, number issued 27 December 1887. All IMG. Take the exact titles from REPORT 34.2.

**Content.**
- The second memoir in brief: the law of dissociation of perfect gases, tested on N₂O₄ and I₂; misprint on p. 201.
- The third memoir: the function $\Phi=S-(U+pV)/\vartheta$; one condition for each independent reaction (his (I)); dilute solutions, with $U$ and $V$ linear in the numbers of molecules; the entropy constants found by a path to the perfect gas (pp. 487–488); $\prod C^{\nu}=K$; the lowering of the freezing point (p. 499). The sentence of p. 501: every apparent departure means a chemical change. The end, pp. 502–503, with the citation of L. Meyer, Ostwald and Arrhenius (n. 3).
- The October paper: normal lowerings of five solvents (37·5, 26·8, 52·5, 68·7, 18·5); $i$ near 2 for most mineral substances in water; BaCl₂ from about 50 gives 2.70, printed "nahezu 3". No ion, charge or conductivity, and no name of Arrhenius in this paper.

**Proofs and premises.**
1. Planck's condition from the entropy of a body and its reservoir; its equality with $\sum\nu_j\mu_j=0$ of Chapter 27 ($\Phi=-G/\vartheta$).
2. His derivation of $\mu=\mu^\circ+RT\ln C$, with the premises P1 to P6 of REPORT 34.2, section 5 (E:Planck:R2). Name the gap: the path from the liquid to the gas crosses a change of phase, and nothing shows that the linear forms hold along it.
3. The modern proof from the partition function (REPORT 34.2, section 5, E:Planck:R2, steps (i) to (vi); input from Chapter 28). Premise: solute particles do not interact with one another, and the volume open to each is proportional to the solvent.
4. The freezing law with the count $i$. Cite (30.65); do not prove it a second time. Show that Planck's form gives the same constant.
5. What the count cannot tell: which parts, and whether they are charged.

**Numbers.** `planck_zpc.py`, `planck_gas.py`.

**Ends with:** the same count from another side, and a law of mass action in dilute solution, ready for the split.

**Do not claim:** that Planck did not know of Arrhenius (the July memoir cites ZPC 1, p. 297). "Independent" holds for method and data only. Planck wrote in 1892 that the British Association paper of May 1887 was not known to him when he finished the third memoir. Do not claim that Planck named ions **in the three papers of 1887**; the paper of 1888 is not opened. Do not say that the entropy principle alone gives the split.

### 30.5 Leipzig and Amsterdam, 1888. The dilution law

**Question.** If the split is a chemical equilibrium, what does dilution do to it?

**Persons.** Ostwald, van 't Hoff, Reicher, Planck, E. Wiedemann, Arrhenius.

**Sources.** W. Ostwald, ZPC 2 (1888), 36–37, Leipzig, January 1888; 270–283, April 1888 (IMG; p. 36 = leaf 47, p. 270 = leaf 283). Van 't Hoff and Reicher, ZPC 2, 777–781, Amsterdam, September 1888 (IMG; p. 777 = leaf 808). OCR only: E. Wiedemann, 241–242, Erlangen, March 1888; Ostwald's answer, 243–244; Planck's answer, 343, Kiel, April 1888; Arrhenius, 491–505, Leipzig, June 1888; Ostwald's abstract no. 156. NO: Planck, *Ann. Phys. Chem.* 34, 139–154 (1888).

**Content.**
- The law $m^2/((1-m)v)=C$; Ostwald's premises; the four tables (acetic: mean $C$ 0.1297, largest departure 1.5 per cent; angelic; chloroisocrotonic; oxysalicylic) and butyric acid with the volume correction $b=0.1$ L.
- Credit: van 't Hoff and Reicher give the law to Ostwald and "kurz nachher" to Planck (*Ann.* 34, 147). Ostwald's abstract says that Planck left the use on conductivity because of Ostwald's note.
- The test of September 1888: six acids, down to 1/10000 normal.
- The dispute: Wiedemann puts the abnormal lowering on the water; Planck shows that the size of the water molecule cancels, because the heat of fusion per molecule times the number of molecules is fixed by the mass. This is a short exact argument: give it in full. Additive properties do not prove the split (Wiedemann); Ostwald answers that the inference runs from split to additivity.
- The siphon argument (p. 272) and the answer on free potassium (pp. 270–273).
- June 1888: the new freezing points of Arrhenius reduce the mean deviation to less than a third; for LiCl, CaCl₂, SrCl₂ and MgCl₂ the molecular lowering rises with concentration where the theory asks for a fall (p. 503).

**Proofs and premises.** (Owns the tags 30.241 to 30.243.)
1. $K=\nu_+^{\nu_+}\nu_-^{\nu_-}\alpha^{g}(c/c^\circ)^{g-1}/(1-\alpha)$ from the condition of equilibrium. Premises: A1, A2, A3, constant $T$ and $p$.
2. Existence of exactly one $\alpha$ in $(0,1)$ for each $c>0$, and $\alpha\to1$ as $c\to0$ (monotone function; short proof).
3. The step from $\alpha$ to $\Lambda/\Lambda_0$: premise A6.
4. Error of $C$: relative error of $C$ from an error of $\Lambda$. Ostwald states more than 12 per cent at $m=0.90$ and more than 25 per cent at 0.95 for 1 per cent in $\Lambda$; the first-order factor $(2-m)/(1-m)$ gives 11 and 21; the full change for +1 per cent gives 12.1 and 25.9, which reproduces Ostwald's statement.
5. Why strong electrolytes break A1 and A6. The Coulomb energy falls as $1/r$, so the sum over distant ions does not converge as it does for short-range forces. Bjerrum length 0.715 nm in water at 25 °C; screening lengths 9.6, 3.0, 0.96 nm at 0.001, 0.01, 0.1 mol/L. The later theory (Debye and Hückel, 1923) gets one labeled sentence and no proof.

**Misprints.** Oxysalicylic at $v=2048$: μ 260.2 gives $m=74.34$; the printed $m=76.10$ needs 266.3. Butyric: 12.06 for 22.06.

**Ends with:** the split obeys a law of equilibrium for weak acids. What do the ions do when they move?

**Do not claim:** the law as Ostwald's alone; that Ostwald recorded its failure for strong acids in 1888 (p. 280 claims it for strong acids and tabulates none); a failure stated in print 1887–1889 for the *dilution law* (none was found). The departures of June 1888 concern freezing points.

### 30.6 Leipzig, July 1888. Two ions that must travel together

**Question.** Why does a salt diffuse at one speed, when its two ions have two?

**Persons.** Nernst (core). Fick, Hittorf, Kohlrausch, Scheffer, Schumeister, de Heen, Wroblewski, Graham, Stefan, Marignac (use of work).

**Sources.** W. Nernst, "Zur Kinetik der in Lösung befindlichen Körper. I. Theorie der Diffusion", ZPC 2 (1888), 613–637, Leipzig, July 1888, issued 11 September 1888; leaf = page + 15; IMG. Fick 1855, p. 66 (IMG; a slip of sign). Nernst's dissertation, Würzburg 1887, pp. 3–4 (IMG), for the teachers.

**Content.** The osmotic force on each solute; friction from conductivity; neutrality; zero current; equations (5) to (10); the 20 salts of Tab. 3; Marignac's mixtures (Tab. 4, 5); the junction, p. 635, equation (16), 0.0235 V.

**Proofs and premises.** (Owns the tags 30.301 to 30.305.) Assumptions A1 to A6 of REPORT 34.3, E.1.
1. Flux of one ion from osmotic and electric force. Premise: one friction for both forces.
2. Zero current and local neutrality give the field and the common diffusion coefficient. Show that Fick's law is a result here and not a premise.
3. $D$ lies between $D_+$ and $D_-$: short proof as a weighted mean.
4. The junction for one salt: the integral depends on the two end concentrations only. Premise: $D_\pm$ constant and one electrolyte.
5. Neutrality is an approximation: estimate the charge density that makes the field, and show that it is small when the layer is thick against the screening length.

**Numbers.** `diffusion_1888.py`. Mean signed deviation −3.5 per cent, mean absolute 5.6, largest 12.9 (LiBr). Printed slips: HCl difference −0.26 for −0.19; HNO₃ −0.03 for −0.05; LiCl 0.93 for 0.97; the sentence on potassium salts on p. 629 has the sign reversed; 0.0367 for 0.00367. The value 0.0235 V holds at 0 °C and the text does not say so. The mobilities of 1888 are printed in another unit than those of 1889; keep the two sets apart (REPORT 34.3, A.2 and B.1a).

**Join from 30.4 and 30.5.** Arrhenius wrote in 1892 that an ordinary dissociation, one that is not electrolytic, cannot be reconciled with the facts of diffusion (ZPC 9, p. 331, OCR; this is a paraphrase, not a quotation). Use it as the reason why diffusion is a test. Do not give the reader the impression that this was said in 1888.

**Ends with:** the voltage at the boundary of two solutions, and Nernst's remark that a cell has two more places where a force acts: its electrodes.

**Do not claim:** thanks to any person in this paper (there are none); that Nernst studied under Boltzmann from the papers (NDB, type H, says around Boltzmann; the papers name Ettingshausen and Kohlrausch); that $R$ is printed; that the equality of the two frictions was proved then (Einstein, 1905, is later knowledge).

### 30.7 Berlin and Leipzig, 1889. A cell made of one salt

**Question.** What does the voltage of a cell measure, when both electrodes and both salts are the same?

**Persons.** Nernst (core). Helmholtz, Ostwald, Planck, Loeb, J. Wagner, Miesler.

**Sources.** W. Nernst, "Zur Theorie umkehrbarer galvanischer Elemente", *Sitzungsberichte* Berlin 1889, 83–95, presented by Helmholtz 17 January 1889, issued 14 February (pp. 13, 83, 89, 95 IMG, other pages OCR). "Die elektromotorische Wirksamkeit der Jonen", ZPC 4 (1889), 129–181, Leipzig, May 1889, issued 20 August 1889; leaf = page + 13; IMG. Planck, *Ann. Phys. Chem.* 40 (1890), 561–576 (IMG where the report says so). Helmholtz 1877 (reprint of the collected edition only).

**Content.** Junction again, now 0.860·10⁻⁴ $T$ volt; liquid chains (ratio 1.45 against 1.43, absolute values about 0.80 of theory; the difference stays open); reversible electrodes; the solution tension $P$ (pp. 150–153) as a model of the time; the cell, where $P$ cancels; silver: 0.0608 printed, 0.0607 recomputed, 0.0572 corrected, 0.055 observed; Tab. V; Helmholtz's formula, 0.867 against 0.860 and the factor 2 for two ions (p. 162–164); the combined cell. Planck 1890: the junction of two different salts, the letter of Nernst (p. 575), Planck's judgement (p. 561).

**Proofs and premises.** (Owns the tag 30.361.)
1. Electrode potential from equality of electrochemical potential; what Nernst's $P$ stands for in this form.
2. The cell from reversible work: electrodes, junction, net transfer of salt, $\Delta G$, then $E$. Premises: reversible electrodes; one salt; ideal ions; $t_+$ constant; the passage of current so slow that diffusion is not counted. State the last one: a cell with a junction is not in equilibrium, because diffusion goes on at zero current. Nernst's and this book's argument treat the reversible part apart from it.
3. The sum of two electrodes and one junction gives the same $E$. Do both and compare.
4. General form $E=\frac{\nu}{\nu_+z_+}\frac{RT}{F}\int t_+\,d\ln a_\pm$ as later knowledge, with its premise.
5. Junction of two 1:1 salts with one common ion and equal concentration.

**Numbers.** `cells.py`, `numbers_1889.py`. In Tab. V print all twelve rows with their deviations from column V: from −2.7 (NaOH) to +5.4 per cent (LiCl) for the nine unbracketed rows, 5 of them within 2 per cent; then the three rows that Nernst puts in brackets as unsafe: sodium acetate +9.3, KOH +16.8, NH₄OH +27.7.

**Ends with:** the voltage gives a free energy from an electrical measurement (used in Chapter 38). It says nothing on time.

**Do not claim:** $E^\circ$, electrode potentials in a table, or absolute solution tensions in the paper (p. 181 calls them not determined); the logarithm or the transport number as Nernst's discovery (Helmholtz 1877 has them); that the cell theory is first in ZPC 1889; that the memoir was the Habilitation thesis (not confirmed).

### 30.8 Leipzig, 1889, and Berlin, 1892. What fixes a rate, and what a proof is worth

**Question.** Why does a reaction go ten per cent faster for one degree, when the molecules hardly move faster?

**Persons.** Arrhenius (core). Hood, Warder, Urech, Spohr, Hecht, Conrad, Schwab (data), van 't Hoff (law of 1884), Ostwald (method). Planck in the close.

**Sources.** J. J. Hood, *Phil. Mag.* (5) 20 (October 1885), 323–328 (IMG). Arrhenius, "Über die Reaktionsgeschwindigkeit bei der Inversion von Rohrzucker durch Säuren", ZPC 4 (1889), 226–248, Leipzig, July 1889, issued 20 August 1889; leaf = page + 13; IMG. The exchange of 1892: ZPC 9, 330–334 and 636–637 (pp. 330, 334, 636, 637 IMG; 331–333 OCR). Planck's *Selbstbiographie*, p. 57 (R, in copyright: short quotation only).

**Content.** Hood's 19 temperatures; formula (1), p. 227; eight tables of seven reactions; the comparison with the experimenters' own formulas (p. 230); what the collision count gives (about 1/6 per cent per degree, against 10 to 15); active cane sugar (pp. 232–234); neutral salts (pp. 237–244) in brief. Then the return to the first question and the exchange of 1892, about 800 words.

**Proofs and premises.** (Owns the tags 30.421 and 30.422.)
1. The formula from van 't Hoff's law for the active body, with $A=q/R$ in energy units and $q/2$ in his calories. Premises: fast exchange; small amount of the active body; constant heat; and **the rate coefficient of the active body does not depend on temperature**. The last premise is not stated in the paper.
2. $E_a=\Delta H+RT^2\,d\ln k_2/dT$. So the slope alone does not give the heat of the active body.
3. The exact relation $-d\ln k/d\beta=\langle E\rangle_{\rm reacting}-\langle E\rangle_{\rm all}$. Premises: thermal populations; state coefficients without temperature dependence. Do not attach a name unless a source is found.
4. Two parallel channels give a convex plot of $\ln k$ against $1/T$. Premise: positive coefficients.
5. The fraction with translational energy above $E_0$ in three dimensions is $\operatorname{erfc}\sqrt x+2\sqrt{x/\pi}\,e^{-x}$ and not $e^{-x}$.

**Numbers.** `hood_tables.py`, `arrhenius_tables.py`, `arrhenius_sec234.py`, `modern_chains.py`. $A$ from 5579 to 13280 K; inversion 12820 K, which gives 25,640 cal with $R=2$. Root-mean-square deviations: Hood 0.0092 against 0.0229, but a free exponential in $t$ gives 0.0111 against 0.0091; Warder 0.0246 against 0.0228, so the statement of p. 230 is not confirmed there. Sets 4, 6, 7 are convex. Misprints: set 3a at 1°; set 7 at 15° and 80°.

**The close.** Arrhenius: the linear form of the energy of a dilute solution is a premise and its range is not known (p. 332). Planck: only experience can settle the range; the split does not follow from the two laws alone; the method shows nothing on the chemical or electrical nature of the molecules (p. 637). The chapter then lists what each kind of evidence carried. Arrhenius prints Thomsen's heats of dilution to show that the premise is not met in practice (p. 333, OCR). The last paragraph goes from Planck's possible limit of the second law (Halle, 1891, p. 656) to the question of Chapter 31.

**Do not claim:** that Arrhenius derived the law of rates or used the words "activation energy" or Boltzmann's factor; that Hood found the formula; that the exchange of 1892 was their first printed contact (Planck cites Arrhenius in July 1887; Arrhenius judges a conjecture of Planck in June 1888, p. 503); a motive for either.

## 4. Which sections can be written in parallel

| Wave | Sections | Reason |
|---|---|---|
| 1 | 30.1, 30.2, 30.4, 30.6, 30.8 | Each needs only the frame and earlier chapters. 30.4 cites (30.65); 30.8 cites (30.182) in its close. |
| 2 | 30.3 | Needs the text of 30.2 for the words of the count and for the two assumptions of p. 637, so that nothing is told twice. |
| 2 | 30.5 | Needs 30.2 (premises A1 to A6) and the condition of 30.4. The source task of section 9 must come first. |
| 2 | 30.7 | Needs the junction of 30.6 with its sign and its picture. |

All eight can start from the tags of the frame if speed matters more than overlap. Then one person must remove repeated explanations between 30.2 and 30.3, and between 30.6 and 30.7, at the assembly.

Tags that other sections use: (30.1)–(30.3) from 30.1; (30.61)–(30.66) from 30.2; (30.181)–(30.182) from 30.4; (30.241)–(30.243) from 30.5; (30.301)–(30.305) from 30.6; (30.361) from 30.7; (30.421)–(30.422) from 30.8.

## 5. The ties that documents support

| Pair | What a document shows | Type | Section |
|---|---|---|---|
| Edlund – Arrhenius | thanks for the laboratory, thesis part 1, introduction | D, IMG | 30.1 |
| Pettersson – Arrhenius | advice to enlarge part 2 (p. 3, n. 1) | D, IMG | 30.1 |
| Hammarsten – Arrhenius | answered a question (part 2, p. 31, n. 1) | D, IMG | 30.1 |
| Cleve – Arrhenius | teaching (H); a doubt told by Ostwald (R) | H, R | 30.1 |
| Thalén – Arrhenius | an earlier clash (*Lebenslinien* I, p. 221) | R | 30.1 |
| Ostwald – Arrhenius | visit to Uppsala, 1884 (*Lebenslinien* I, pp. 215–223) | R | 30.1 |
| Kohlrausch – Arrhenius | suggested the test of solutions and lent them (ZPC 1, p. 295) | D, IMG | 30.2 |
| Arrhenius – van 't Hoff | letter named in print (ZPC 1, p. 501); Amsterdam, 1888 (§29.8) | D | 30.2 |
| Arrhenius – Nernst | friendship at Graz; Arrhenius introduced Ostwald to Nernst (*Lebenslinien* I, p. 256) | R | 30.2 or 30.6 |
| Ostwald – Planck | editor's footnote (1887, D); correspondence (R) | D, R | 30.4 |
| Ettingshausen – Nernst | joint work, thanks (dissertation, p. 3) | D, IMG | 30.6 |
| Kohlrausch – Nernst | thanks (dissertation, p. 4); do not say which "Lehrer" is meant there | D, IMG | 30.6 |
| Ostwald – Nernst | "Chef", thanks (ZPC 4, p. 181) | D, IMG | 30.7 |
| J. Wagner – Nernst | lent titrated solutions (p. 181) | D, IMG | 30.7 |
| Helmholtz – Nernst | presented the extract, 17 January 1889 | D, IMG | 30.7 |
| Nernst – Planck | letter with values for HCl (*Ann.* 40, p. 575) | D, IMG | 30.7 |
| Planck – Arrhenius | judgements in print 1887 and 1888; dispute 1892. No meeting or letter found | D | 30.4, 30.8 |

Not ties: Arrhenius or Nernst with Boltzmann (presence in the institute is type R for Arrhenius; "around Boltzmann" is type H for Nernst; the papers cite Boltzmann). Hood with Arrhenius (use of data).

## 6. Images to look for

Rules: `PIPELINE.md` W1b. Public domain by age or a Public Domain Mark. No CC licence, no `jstor-*` item, no Gallica, no file that is free in the United States only. The full table with makers is in REPORT 34.4 (I1 to I18, X1 to X4). The user wants many images.

| Section | Candidates |
|---|---|
| 30.1 | Title page and a table or figure of the thesis (I12, look at the pages first); Cleve (I5, I6, I7); Kohlrausch (I2 or I3, probably one photograph); Arrhenius 1895 (I1 is a DPLA file and I14 may be the same studio: check the licence). Uppsala university, Stockholm Högskola or the Academy, any dated print. |
| 30.2 | ZPC 1, p. 633 with the formula; Würzburg institute; Graz institute. Refer to Fig. 28.12 (Graz group, October 1887) with its caveat; do not print it again. X1 (Würzburg group, February 1887) after a decision (section 9). |
| 30.3 | One page of the table (ZPC 1, p. 634 or 635); Raoult (I4; Chapter 29 already prints a Raoult portrait of 1898, so check for a repeat). |
| 30.4 | Planck: I8 (c. 1910) or I9 (printed 1919); Kiel university; *Annalen* 32, p. 503, with footnote 3; ZPC 1, p. 577. |
| 30.5 | Siphon woodcut, ZPC 2, p. 272; Ostwald's table, p. 278; Leipzig laboratory (check Chapter 29 for repeats). |
| 30.6 | Nernst 1906 (I17) or the painting of 1912 (I18); dissertation title page (I11); ZPC 2, p. 627. |
| 30.7 | *Sitzungsberichte* 1889, p. 83; ZPC 4, p. 161, Tab. V; a figure of the cell; Helmholtz (check earlier chapters). |
| 30.8 | *Phil. Mag.* 1885, p. 326 or 327 (the scan `hood_325` shows the text that explains the figure); ZPC 4, p. 227; ZPC 9, p. 330 and p. 636; Arrhenius 1909 (used in Chapter 29) or the painting of 1911 (I15). |

New drawings from scripts: transport of ions in a cell; $i$ by two methods for 86 substances with the line of equality; $\alpha$ against $c$ for several $K$; two ions with one speed; the cell with its three voltages; $\ln k$ against $1/T$ for Hood and for a convex set. No family photograph of Arrhenius, Nernst or Planck was found on Commons.

## 7. What must not be claimed (whole chapter)

- Arrhenius worked with Boltzmann. The thesis of 1884 almost failed. The thesis does not speak of free ions. The thesis gives $\alpha=\Lambda/\Lambda_0$ with values.
- Planck found the split without knowledge of Arrhenius. Planck named ions in 1887. The entropy principle alone gives the split.
- "Unabhängig von van 't Hoff" in Arrhenius's text of June 1888 means independent of van 't Hoff. It does not mean independent of Arrhenius.
- The dilution law is Ostwald's alone. Ostwald recorded its failure for strong electrolytes in 1888.
- Nernst wrote $E^\circ$, used activities, found the logarithm or the transport number in the law of the cell, or first printed the theory in ZPC 1889.
- Arrhenius derived the rate formula, or used "activation energy". Hood found the formula.
- A motive for any person. "The ionists' war". Mendeleev against the ions (no document was taken).
- "First", "never", "none", "only" for a historical fact without a proof. Write "the earliest printing found".
- Hood's forenames beyond "John J." and Hood's life. The father's death as a reason for Arrhenius's stay (the dates of Walker do not fit).

## 8. Worked exercises (one a section)

1. Conductivity and transport number from two ion mobilities. 2. $i$, the freezing point and the error of $\alpha$. 3. The exponents 1 and 1/3 of the two equilibria. 4. Planck's $\Phi$ for ice and solution. 5. Dilution law: existence, limits, the error of $C$. 6. $D$ and the junction for a 2:1 salt. 7. The silver cell with $t_-$, and the sum of its parts. 8. Two channels and the convex plot.

## 9. Gaps, and decisions for the lead

**Decisions.**
1. **A small source task before 30.5.** Read on images ZPC 2 (1888), pp. 241–244, 343, 491–505 (scan `sim_zeitschrift_physikalische_chemie_1888_2`; leaf = page + 13 near p. 270 and + 15 near p. 613, so test the rule), and open Planck, *Ann. Phys. Chem.* 34, 139–154. The OCR of these pages has damaged tables. Recommended: yes. Without it 30.5 must paraphrase, mark the access and print no number from the tables of June 1888.
2. **X1, the Würzburg photograph of February 1887.** The lives report does not clear it. Chapter 28 prints the Graz group of October 1887 (Fig. 28.12) as public domain by age, anonymous, with sitters named only by Commons. Recommended: one rule for both; admit X1 with the same caveat, and use neither as evidence of joint work.
3. **The Halle lecture of 1891.** The exchange of 1892 answers it, and Chapter 31 has it as an episode candidate. Recommended: Chapter 31 tells it; §30.8 names it in one or two sentences.

**Decided by the lead, 2026-12-22 03:00:** all three recommendations are accepted. The source task runs as `ch30-src88` (report `.ignore/step6/ch30/ch30-zpc1888.md`).

**Not opened.** The Swedish text in the *Öfversigt*, 1887; the original letter of 30 March 1887; the Uppsala protocol; the British Association circular of May 1887; Kohlrausch 1876 and 1879; Hittorf except p. 203; Loeb and Nernst; Ostwald and Nernst, ZPC 3; Warder, Urech, Spohr, Hecht and Conrad, Rüdorff, Grotrian, Klein; Helmholtz 1877 in the first print; Planck 1890, first paper (pp. 162–163 by OCR); the papers of Ostwald with the conductivities of the acids.
**Not found.** Dates of receipt; the days of issue of the *Annalen* numbers; a statement of 1887–1889 that the dilution law fails for strong electrolytes; Hood's life; Nernst's letter to Planck; a proof that the memoir of 1889 was the Habilitation thesis.
**Weak access.** Most pages of the thesis and of the *Sitzungsberichte* paper are OCR. A writer who quotes one of these pages must look at its image first; scans are in `~/AppData/Local/Temp/claude/s/ch30/`.

## 10. Contradictions settled at integration (2026-12-22)

1. Lives said "no tie Planck – Arrhenius before 1892"; the rate report has a citation of July 1887. Corrected: judgements in print 1887 and 1888.
2. Lives lacked the letter of Nernst in Planck 1890, the editor's footnote of Ostwald, and the thanks to Pettersson and Hammarsten. Added.
3. Lives repeated Ostwald's sentence that the theory was not yet stated in 1884. Limited: the thesis states freely mobile ions and the objection on potassium.
4. The rate report gave two access marks for Hood's pages. Settled as IMG after a look at pp. 324, 325, 327 and 328.
5. The Nernst ledger said "appears first". Now "earliest printing found".
6. The dissociation report credited the dilution law to Ostwald only, and called H₃PO₄ "not discussed" with no limit. Both corrected from ZPC 2.
7. `BRIEF-common.md` says that the activity coefficient of 1884 is defined without free ions. The definition is a ratio of numbers of ions. The introduction of Part 34 says so; the brief is unchanged.

**Page comparisons at integration.** Eight pages against the images. The quotations and numbers that the reports take from them agree: Hood pp. 324, 325, 327 (all of Table II), 328; thesis part 2, pp. 6 and 72; *Annalen* 32, p. 503 (footnotes); ZPC 9, p. 637.

**Corrections to the chapter entry.** Eight dated lines in `CHAPTER-LIST.md`, Chapter 30.
