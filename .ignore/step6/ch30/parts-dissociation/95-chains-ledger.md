## Head of the other papers
- Ostwald 1888: see the Ostwald section (pages, datelines, leaf rules).
- van 't Hoff 1887: ZPC 1, dateline p. 508; see the van 't Hoff section.
- Date of issue of Arrhenius 1887: 27 December 1887 is taken from chapter 29 (ledger L29), not re-checked.

## Symbols of 1884 (part 2)
| symbol | meaning | unit | first page | book |
|---|---|---|---|---|
| (activity coefficient; in formulas α, β, γ, δ for four electrolytes) | ions present / ions of complete conversion | 1 | part 2, p. 5 | not α of 1887 in value: never computed absolutely |
| λ | molecular conductivity | 10⁻⁸, relative to mercury (from Kohlrausch) | p. 14 | |
| n, p, q | equivalents of acid, water, salt at the start | equivalents | pp. 22-25 | |
| x | equivalents transformed at equilibrium | equivalents | p. 22 | |
| a (part 1) | exposant de dilution | 1 | part 1, § 9 | |

## Chains of the result ids

**E:Arrhenius:R1** (definition / model of the time). Data on conductivity and dilution (part 1) → ammonia and weak acids read as a chemical equilibrium of an active and an inactive part (part 2, pp. 3-5, props 14, 15) → definition of the activity coefficient by ions (pp. 5-6) → Williamson-Clausius motion (p. 6) → active = takes part in the circular currents (p. 13) → mass action with α × amount (props to 32) → comparison with Guldberg and Waage (pp. 87-89). Gaps: no absolute α (p. 16); the nature of the difference left open (p. 5). A modern proof needs: nothing to add as a proof; it is a model. The mass-action law follows from chemical potentials of an ideal dilute solution (part 50, step 5).

**E:Arrhenius:R2** (measured finding). Measurement equation: at galvanometer zero the unknown resistance equals the substituted known one; the dilution exponent is R(c/2)/R(c). Data: tables of part 1 (resistance in ohms, temperature, ratios), 45 bodies; measured and reduced by Arrhenius at Edlund's laboratory; transcribed here only in part (p. 36). Inference: exponents near 2 for salts of strong acids and bases in high dilution; lower for weak ones; proportionality of conductivity and number of electrolytic molecules in dilute solution (p. 62 résumé, OCR). Uncertainty: the author discusses impurities of the water (p. 23 and after, OCR); no numeric uncertainty was found (the passages were not read whole).

**E:Arrhenius:R3** (derivation from stated hypotheses; exact counting). p. 632 hypothesis (part of the molecules split into independent ions; each presses like a molecule) + p. 632-633 assumption α = λ/λ∞ → p. 633 counting: i = (m + kn)/(m + n), α = n/(m + n), so (1) i = 1 + (k − 1)α. Each step follows. Gaps: the pressure of a charged particle as of a neutral one (assumed; p. 638 defends it); α from conductivity (model: mobilities independent of concentration); no association. A modern proof adds the chemical potential and neutrality (part 50) and states that ideality fails for ions.

**E:Arrhenius:R4** (measured finding, data of other persons).
- Measurement equation: freezing i = M×A/18·5, with A the lowering per gram in 100 g of water; conductivity i = 1 + (k − 1)α.
- Data: table pp. 634-636 (all 90 rows in `table1887.py`; the printed table is in the table section and the script). Raoult measured; Kohlrausch, Ostwald, Grotrian, Klein measured; Arrhenius computed α and both i.
- Inference (p. 637): "ein besonders stark ausgeprägter Parallelismus"; the two assumptions "aller Wahrscheinlichkeit nach" right in the main.
- Uncertainty: the author's, p. 636: 5 per cent (Ostwald; Raoult, possibly more), somewhat more for Kohlrausch, 10-15 per cent for Grotrian and Klein. Agent's measure: r = 0.926 (86 rows), mean absolute difference 0.140.

## Inputs from other persons
| datum or theorem | cited as | opened |
|---|---|---|
| van 't Hoff's law | Sv. Vet.-Ak. Handl. 21, Nr. 17 (1886) | not opened here (chapter 29) |
| Clausius's hypothesis | Pogg. Ann. 101, 347 (1857) | not opened |
| Freezing data | Raoult, Ann. (5) 28, 133; (6) 2, 66, 99, 115; (6) 4, 401 | (6) 2 and (6) 4, IMG; (5) 28 (organic bodies) not read |
| Conductivities, salts | Kohlrausch, Wied. Ann. 6; 26, 161 | vol. 26 pp. 195-196, IMG; vol. 6 not opened |
| Conductivities, acids and bases | Ostwald, J. prakt. Chem. 30-33; ZPC 1, 74 and 97 | only first pages of ZPC 1 papers |
| Three cadmium values | Rüdorff, from Ostwald, Lehrbuch 1, 414 | not opened |

## Ledger

### L30-D01
- claim: Arrhenius's memoir in two parts was presented to the Stockholm Academy on 6 June 1883 and printed in 1884.
- class: date
- source: Arrhenius, Recherches sur la conductibilité galvanique des électrolytes, Bihang 8, N:o 13 and 14, title pages; first printing.
- type: D
- quote: "Mémoire présenté à l'Acad. R. des Sciences de Suède le 6 juin 1883."
- translation: "Memoir presented to the Royal Swedish Academy of Sciences on 6 June 1883." (translation by the agent)
- edition opened: https://archive.org/details/recherchessurla00arrhgoog, leaves 6 and 72, IMG
- limits: none

### L30-D02
- claim: Edlund gave Arrhenius access to the Academy's physics institute and procured instruments and materials.
- class: tie
- source: same, part 1, p. 4.
- type: D
- quote: "M. le Professeur Edlund, qui non seulement nous a accordé l'entrée à l'institution physique de l'Académie des Sciences à Stockholm, mais aussi procuré les instruments et les matériaux nécessaires."
- translation: "Professor Edlund, who not only granted us entry to the physical institution of the Academy of Sciences in Stockholm but also procured the necessary instruments and materials." (translation by the agent)
- edition opened: same, leaf 9, IMG
- limits: none

### L30-D03
- claim: Arrhenius recast and enlarged part 2 largely on the urging of S. O. Pettersson.
- class: tie
- source: same, part 2, p. 3, footnote 1.
- type: D
- quote: "En grande partie à l'exhortation de M. S. O. Pettersson, professeur à l'université de Stockholm, des conseils éclairés et encourageants duquel nous rendons des grâces sincères et respectueuses."
- translation: "In large part at the urging of Mr S. O. Pettersson, professor at the university of Stockholm, for whose enlightened and encouraging advice we give sincere and respectful thanks." (translation by the agent)
- edition opened: same, leaf 74, IMG
- limits: none

### L30-D04
- claim: The 1884 activity coefficient is defined as a ratio of numbers of ions.
- class: content of a paper
- source: same, part 2, pp. 5-6.
- type: D
- quote: "Le coëfficient d'activité d'un électrolyte est le nombre exprimant le rapport du nombre d'iones qu'il y a réellement dans l'électrolyte, au nombre d'iones qui y seraient renfermés, si l'électrolyte était totalement transformé en molécules électrolytiques simples."
- translation: "The activity coefficient of an electrolyte is the number expressing the ratio of the number of ions really in the electrolyte to the number it would contain if wholly converted into simple electrolytic molecules." (translation by the agent)
- edition opened: same, leaves 76-77, IMG
- limits: none

### L30-D05
- claim: The 1884 theory rests on the Williamson-Clausius hypothesis of freely mobile ions.
- class: quote
- source: same, part 2, p. 6 (the quote ends on p. 6; the sentence runs to p. 7).
- type: D
- quote: "Cette hypothèse admet, comme on le sait bien, qu'une molécule électrolytique dans une solution soit divisée en ses deux iones librement mobiles"
- translation: "This hypothesis admits, as is well known, that an electrolytic molecule in a solution is divided into its two freely mobile ions" (translation by the agent)
- edition opened: same, leaf 77, IMG
- limits: the ions exchange partners; no permanent splitting of a fixed share is claimed.

### L30-D06
- claim: In 1884 Arrhenius did not compute the absolute value of the activity coefficient.
- class: content of a paper
- source: same, part 2, p. 16.
- type: D
- quote: "En raison de ce que la valeur absolue du coëfficient d'activité n'a pu être calculée jusqu'ici, nous avons posé ce coëfficient égal à la conductibilité moléculaire (λ)"
- translation: "Since the absolute value of the activity coefficient could not be computed so far, we have set this coefficient equal to the molecular conductivity" (translation by the agent)
- edition opened: same, leaf 87, IMG
- limits: none

### L30-D07
- claim: Arrhenius wrote in 1884 that he found his mass-action formulas without knowing those of Guldberg and Waage.
- class: quote
- source: same, part 2, p. 87, footnote 1.
- type: D
- quote: "nous ignorions complètement celles de MM. Guldberg et Waage"
- translation: "we were wholly unaware of those of Messrs Guldberg and Waage" (translation by the agent)
- edition opened: same, leaf 158, IMG
- limits: the author's own statement

### L30-D08
- claim: In 1887 Arrhenius gave i = 1 + (k − 1)α.
- class: content of a paper
- source: Arrhenius, Über die Dissociation der in Wasser gelösten Stoffe, Z. phys. Chem. 1, 1887, p. 633, formula (1).
- type: D
- quote: "i = 1 + (k − 1) α"
- translation: "the same"
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1, leaf 638, IMG
- limits: none

### L30-D09
- claim: The 1887 paper prints that its figures assume 1 g of substance in 1 litre of water; the data it uses are for 100 g of water.
- class: content of a paper
- source: same, p. 633; Raoult, Ann. chim. phys. (6) 4, 1885, pp. 402, 403, 407, footnote.
- type: D
- quote: "1 g des untersuchten Körpers in 1 l Wasser gelöst worden ist." Raoult: "Pour 1gr de sel dans 100gr d'eau."
- translation: "1 g of the body examined was dissolved in 1 l of water." / "For 1 g of salt in 100 g of water." (translation by the agent)
- edition opened: leaf 638 (Arrhenius), IMG; https://archive.org/details/s696id13665470, leaves 404-405 and 409, IMG
- limits: the factor 10 is the agent's finding

### L30-D10
- claim: Arrhenius saw a marked parallelism between the two columns of i.
- class: quote
- source: same paper, p. 637.
- type: D
- quote: "ein besonders stark ausgeprägter Parallelismus"
- translation: "an especially marked parallelism" (translation by the agent)
- edition opened: leaf 642, IMG
- limits: 43 of 86 rows differ by more than 5 per cent (agent)

### L30-D11
- claim: Arrhenius expected from chemists mainly the objections already made against Clausius.
- class: quote
- source: same paper, p. 637.
- type: D
- quote: "Die Einwendungen, die von chemischer Seite wahrscheinlich hervorgehoben werden können, sind hauptsächlich dieselben, die gegen Clausius' Hypothese erfunden worden sind"
- translation: "The objections that chemists will probably raise are mainly those invented against Clausius's hypothesis" (translation by the agent)
- edition opened: leaf 642, IMG
- limits: none

### L30-D12
- claim: Ostwald answered in print in 1888 the objection that potassium atoms cannot swim free in water.
- class: content of a paper
- source: Ostwald, Über die Dissociationstheorie der Elektrolyte, Z. phys. Chem. 2, 1888, pp. 270-273.
- type: D
- quote: "es müssen jederzeit überall in der Lösung freie Jonen vorhanden sein, oder der Elektrolyt in der Lösung muss dissociiert sein."
- translation: "free ions must at all times be present everywhere in the solution, or the electrolyte in the solution must be dissociated." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaf 285 (p. 272), IMG
- limits: the objector is not named

### L30-D13
- claim: Arrhenius wrote in 1884 that in perfectly active electrolytes the ions are completely free in their movements around one another.
- class: quote
- source: Arrhenius, Recherches, part 2, p. 72.
- type: D
- quote: "Les iones sont complètement libres dans leurs mouvements les uns autour des autres"
- translation: "The ions are completely free in their movements around one another" (translation by the agent)
- edition opened: https://archive.org/details/recherchessurla00arrhgoog, leaf 143, IMG
- limits: no statement found that a free ion counts as a separate particle

### L30-D14
- claim: Arrhenius asked Professor Hammarsten of Uppsala about an application of the theory to stomach acid, and Hammarsten answered.
- class: tie
- source: same, part 2, p. 31, footnote 1.
- type: D
- quote: "A notre demande sur la valeur de cette explication, M. Hammarsten, professeur à l'université d'Upsala, nous répondit"
- translation: "On our asking about the value of this explanation, Mr Hammarsten, professor at the university of Uppsala, answered us" (translation by the agent)
- edition opened: same, leaf 102, IMG
- limits: form of the answer (letter or talk) not stated

### L30-D15
- claim: van 't Hoff wrote in a paper dated September 1887 that the deviation from Avogadro's law can be computed from conductivity on Arrhenius's assumption.
- class: content of a paper
- source: van 't Hoff, Die Rolle des osmotischen Druckes in der Analogie zwischen Lösungen und Gasen, Z. phys. Chem. 1, 1887, p. 501.
- type: D
- quote: "da bei Arrhenius' Annahme die Abweichung von Avogadros Satz aus der Leitungsfähigkeit berechenbar ist."
- translation: "since on Arrhenius's assumption the deviation from Avogadro's law can be computed from the conductivity." (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1, leaf 506, IMG
- limits: dateline of p. 508 "Amsterdam, September 1887"

### L30-D16
- claim: The German paper of 1887 states that it comes from the Stockholm Academy's Öfversigt of 8 June and 9 November 1887.
- class: date
- source: Arrhenius, Z. phys. Chem. 1, 1887, p. 631.
- type: D
- quote: "(Aus dem Öfversigt der Stockholmer Akademie der Wissenschaften vom 8. Juni und 9. November 1887.)"
- translation: "(From the Öfversigt of the Stockholm Academy of Sciences of 8 June and 9 November 1887.)" (translation by the agent)
- edition opened: same item, leaf 636, IMG
- limits: the Swedish text was not opened

### L30-D17
- claim: Ostwald gave the dilution law for binary electrolytes in a paper dated January 1888.
- class: content of a paper
- source: Ostwald, Zur Theorie der Lösungen, Z. phys. Chem. 2, 1888, pp. 36-37.
- type: D
- quote: "Daraus folgt als für alle binären Elektrolyte gültiges Verdünnungsgesetz"
- translation: "From this follows, as a dilution law valid for all binary electrolytes" (translation by the agent)
- edition opened: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1888_2, leaves 47-48, IMG
- limits: preliminary note without data; dateline "Leipzig, II. chem. Laboratorium. Jan. 1888."

## Episode proposals
1. Situation: 6 June 1883, the memoir is presented in Stockholm; printed 1884. Work: active and inactive parts, mass action (part 2, pp. 5-36). Consequence: the 1887 paper takes it up (p. 632).
2. Situation: van 't Hoff's paper dated Amsterdam, September 1887, p. 501, credits a letter of Arrhenius and asks for the conductivity test. Work: the 90-row table (ZPC 1, 631-648). Consequence: issue of 27 December 1887 (chapter 29 date).
3. Situation: January and April 1888, Ostwald in Leipzig writes two papers. Work: the dilution law and its data (pp. 36-37, 270-283). Consequence: van 't Hoff and Reicher, September 1888, pp. 777-781.

## Not found, not legible, open
- The Swedish Öfversigt text of 1887: not opened.
- The 1884 text: not read line by line; OCR for most pages; tables of part 1 not transcribed (except p. 36 in part); the thermochemical sections of part 2 not read.
- Weak-acid conductivities (J. prakt. Chem.), Rüdorff, Grotrian, Klein: not opened.
- A statement of 1887-1889 that the dilution law fails for strong electrolytes: not found.
- Added at integration (2026-12-22; all OCR of Z. phys. Chem. 2, no page compared with an image). Planck, Wied. Ann. 34, 139-154 (1888), is NOT opened. Van 't Hoff and Reicher (p. 777) give the law to Ostwald (2, 36 and 270) and "kurz nachher" ("shortly afterwards") to Planck (Wied. Ann. 34, 147). Ostwald's abstract no. 156 of Planck's paper says that Planck gives a law of equilibrium and an expression for i for a binary electrolyte split into two ions (the formulas are damaged in the machine text; none is copied here), and that Planck left the use on conductivity because of Ostwald's note (2, 36). So do not call the law Ostwald's alone.
- Added at integration (OCR): E. Wiedemann, Erlangen, March 1888, objects to the dissociation (Z. phys. Chem. 2, 241-242); Ostwald answers (243-244); Planck answers from Kiel, April 1888 (343). Arrhenius, Leipzig, June 1888 (491-505), measures freezing points again: his mean deviation falls to less than a third of the old one; salts deviate more as the concentration grows, and for LiCl, CaCl2, SrCl2 and MgCl2 the molecular lowering rises where the theory asks for a fall (p. 503). This is a printed admission of a departure for strong electrolytes in 1888, for freezing points and not for the dilution law.
- A printed attack by a named opponent before 1890: not searched beyond the two papers.
- Printed acknowledgment that the thesis was sent to Clausius, Ostwald or van 't Hoff: none in the two texts.
- No site refused a request.
