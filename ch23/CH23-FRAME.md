<!-- CH23-FRAME.md. Frame of chapter 23 (stage W1a). Written 2026-12-19 by the frame agent (the main session). -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: ch23/BRIEF.md (all); CH23-PLAN.md (all); LEDGER.md lines 34514 to 34524 (marks of the S6c agent) and the rows L23-1 to 15, M23-1 to 22, V23-1 to 22 (claim, source and quote lines); .ignore/step6/ch23/ch23-loschmidt.md (the symbol table, the chain of R1 to R4, the page map of pp. 395 to 413 of the paper of 1865); code/ch23/step6-checks/ (the three scripts of the step 6 agents: read, not run again); ch22/CH22-FRAME.md (form) and the end of ch22/chapter22.md (the join). Not read again in this stage: the page images (no image was opened in this stage). -->
<!-- code: code/ch23/units.py (prints PASS). Every number of this file that is not a printed number of a source comes from it; the section is named in brackets, e.g. [units.py §3]. units.py sections: §0 units and scales, the modern values (the Loschmidt constant from the exact Boltzmann constant; the diameter from the ICAO mean path); §1 dates, weekdays and day counts (25 weekdays, 24 day counts); §2 the relations of Loschmidt (the mean relative speed 4/3 and sqrt 2; the paths; epsilon; s = 8 epsilon l and s = 6 sqrt 2 epsilon l; the packings); §3 the numbers of Loschmidt 1865; §4 Stoney; §5 Thomson; §6 Loschmidt 1870 (the series, the constants of p. 378, Table I); §7 Maxwell 1873 (Tables I, III, IV, eq. (6)); §8 the five numbers and the ratios, 8b comparisons with the modern values; §9 page and leaf rules. No separate ch23_modern_values.py is written: the two modern values (the Loschmidt constant and the diameter) are in units.py §0 and §8, each from one cited source. -->

# Part 1. Chapter head (book text)

## Chapter 23. The size and the number of molecules: Loschmidt, Stoney, Thomson and Maxwell

**Years.** 1865, with the prints of 1868, 1870 and 1873, and the earlier and later documents of 1821, 1872, 1895 and 1899. The main dated documents are of Thursday 12 October 1865 (Loschmidt lays a paper before the Vienna Academy), Tuesday 14 July 1868 (Stoney writes from Dublin), Thursday 10 March 1870 (Loschmidt, diffusion, part I), Thursday 31 March 1870 (Thomson, "The Size of Atoms"), Thursday 12 May 1870 (Loschmidt, part II), Saturday 19 October 1872 (Maxwell writes to Lewis Campbell), Thursday 14 August 1873 (Maxwell in *Nature*), Monday 22 September 1873 (Maxwell's discourse at Bradford), Thursday 25 September 1873 (the discourse in print) and Sunday 5 November 1899 (Boltzmann names a number after Loschmidt). Earlier dates the chapter uses: Thursday 15 March 1821 (Loschmidt is born), Monday 17 December 1866 (the end of chapter 22). Later dates: Monday 8 July 1895 (Loschmidt dies) and Tuesday 29 October 1895 (Boltzmann's first speech).[^230-1]

**Places.** Vienna (the mathematical-natural-science class of the Academy; the school in the Leopoldstadt where Loschmidt teaches in 1865; the Physical Institute of the university, where he works as a guest and which Stefan directs from October 1866; the Arcade Court of the university, where his monument is unveiled on 5 November 1899); Dublin (Stoney's letter of 14 July 1868); London (the *Philosophical Magazine* and *Nature*); Glenlair, Springholm (Maxwell's letter of 19 October 1872); Bradford (St. George's Hall, the meeting of the British Association, opened Wednesday 17 September 1873). **No document of the time joins Loschmidt to Maxwell, Stoney or Thomson in one place.**

**Persons.**

- Core: Josef Loschmidt (the paper of 1865 and its abstract; the diffusion papers of 1870) and James Clerk Maxwell (the paper and the discourse of 1873; the letters).
- Supporting: George Johnstone Stoney (the letter of 1868); William Thomson (the note of 1870, signed "W. T."); Hermann Kopp (the volumes of liquids that Loschmidt takes); Josef Stefan (the Physical Institute; one tie with Loschmidt); Oskar Emil Meyer (the mean path of air that Loschmidt takes).
- Also with a document: Ludwig Boltzmann (thanked in 1870; the witness of 1895 and 1899); Andreas Wretschko and Vavrovsky (thanked in part II, 1870); Lewis Campbell (the addressee of the letter of 19 October 1872); Lothar Meyer (named in Maxwell's footnote, 1873); Julius Hann (the necrology of 1896).
- Named only: Clausius, Graham, Faraday, Nobert, Cauchy, Garnett, Exner.[^230-2]

### The question of the chapter

Chapter 22 ends on 17 December 1866 with Maxwell's second paper and its Addition. This chapter steps back 431 days, to Thursday 12 October 1865 [units.py §1], and asks three things in this order: how large is a molecule; how many are in a volume of gas; and who printed which number, on which day. The prints give the following. Loschmidt takes from Maxwell and Clausius one relation between the mean path of a molecule, its diameter and the number in a unit of volume; from the volume of a liquid he finds the part of a volume that the molecules fill; and he prints a diameter of an air molecule, 0.000000969 mm, "in round figure" 1 Millionstel of a millimetre. **The paper prints no number of molecules in a volume of gas.** The abstract of the same day prints one: 866 Billionen per cubic millimetre, with no method. In 1868 Stoney prints "not fewer than something like a unit-eighteen" per cubic millimetre, from Maxwell's path and a ratio of Clausius, without a diameter. In 1870 Thomson prints bounds from four arguments, a number not greater than $6 \times 10^{21}$ per cubic centimetre and a diameter not less than $1/500\,000\,000$ cm, and names neither of the two. In 1873 Maxwell uses Loschmidt's diffusion data of 1870, prints a diameter for four gases, a mass of a hydrogen molecule and the number $19 \times 10^{18}$ per cubic centimetre with no inputs, and says that Loschmidt "was the first to make this attempt". The discourse of September 1873 prints a table of diameters that fits one number, $6.9 \times 10^{18}$ per cubic centimetre, 2.76 times lower than the number in the text of the same page. Boltzmann gives a number the name "Loschmidtsche Zahl" in 1899 and states it as 100 Trillionen per cubic centimetre, $10^{20}$. Eight episodes add one group of documents each:[^230-3]

- 23.1: Vienna, Thursday 12 October 1865: the paper and the abstract.
- 23.2: Dublin, Tuesday 14 July 1868: Stoney and the light waves.
- 23.3: Thursday 31 March 1870: Thomson's four arguments.
- 23.4: 10 March and 12 May 1870: Loschmidt's tube; and who noticed.
- 23.5: Thursday 14 August 1873: Maxwell takes Loschmidt's experiments.
- 23.6: Bradford, Monday 22 September 1873: "Molecules".
- 23.7: Five numbers: the table of who printed what.
- 23.8: Boltzmann, 1895 and 1899: the name.

The chapter does not decide who was first. It writes what each print gives, the date of the signature, the session or the issue, and the page. **It does not write that Loschmidt computed Avogadro's number or "the number in a cubic centimetre" in the paper; that Maxwell's $19 \times 10^{18}$ is Loschmidt's number; that Maxwell answered or refuted Stoney or Thomson; or that a date is known for Maxwell's letter to Loschmidt.** It does not use "Avogadro's number", "Loschmidt constant", "Loschmidt number", "mean free path", "root mean square", "kinetic theory" (except as Thomson's and Maxwell's own phrase "kinetic theory of gases") or "entropy" as a word of these prints; the name "Loschmidtsche Zahl" is a word of the speech of 1899 only (23.8). The prints say "Luftmolecüle", "Condensationscoëfficient", "mean path", "coefficient of condensation", "tenth-metre", "eighth-metre", "unit-eighteen". It hands on to chapter 24 (the lecture of 22 September 1873 claims the priority for the equal mean energy of molecules of different mass), by dates only.[^230-4]

### Results that the chapter takes from outside

- **From chapter 10.** The premise that equal volumes of gases at one temperature and one pressure hold equal numbers of particles (Avogadro 1811). A number per volume is the same for every gas only if this is granted; Loschmidt and Maxwell write "N molecules in unit volume" for any gas and Maxwell's discourse calls the consequence "the most important". **Cited, not redone.**
- **From chapter 20.** Clausius's mean length of path (1858) and the ratio 4/3 of the mean relative speed to the speed when all molecules have one speed. **The chapter proves the 4/3 again in the smallest case in 23.1** because the whole of Loschmidt's relation rests on it.
- **From chapter 21.** The congress of Karlsruhe (Monday 3 to Wednesday 5 September 1860), the table of weights and Lothar Meyer's book of 1864 (the rule of Kopp, $V = 11.0\,x + 5.5\,y$). **By dates only.**
- **From chapter 22.** Maxwell's law of speeds (Prop. IV of Part I, 1860) and the factor $\sqrt 2$ of the path (Prop. X; letter of Clausius of 25 April 1860); the friction of gases independent of the density; O. E. Meyer's paper of 1865. **The chapter proves the $\sqrt2$ again in the smallest case in 23.1** (the components of the relative velocity), and cites the law of speeds as proved in 22.1.
- **From outside the book.** Kopp's papers on the volumes of liquids (1854 and 1855; not opened); Graham's experiments on the diffusion of gases (1863, named by Loschmidt); Fick's law (cited, not read for this book); Faraday's gold leaf (a footnote of Loschmidt).

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (23.1) to (23.25) | The date step (431 days; 231 days); the mean relative speed $\tfrac43 v$ and $\sqrt 2\,\bar c$; the two paths and their ratio $3\sqrt2/4$; $\varepsilon = N\pi s^3/6$; $s = 8\varepsilon l$ and $s = 6\sqrt2\,\varepsilon l$; the step to the liquid; the diameter of air 0.9697 and 1.1775 Millionstel mm; the three numbers per volume (0.87, 1.03, 1.82 $\times 10^{15}$ per mm$^3$) against the abstract's 866 Billionen | [derivation]; [reconstruction by this book]; [comparison by this book] | 23.1 |
| (23.61) to (23.75) | Stoney: $d = l/60$ with $l = 7.3$ eighth-metres; $N = 1/d^3$; the print's $10^{18}$ against $5.55 \times 10^{17}$; the ratio 1155 to the abstract | [derivation]; [comparison by this book] | 23.2 |
| (23.121) to (23.133) | Thomson: the four arguments, each recomputed; the bound $N \le 5.97 \times 10^{21}$ per cm$^3$ and the diameter bound; one printed count (990 against 992.5) that does not recompute | [derivation]; [comparison by this book] | 23.3 |
| (23.181) to (23.195) | Diffusion in a tube: the series for $D/S$; the constant of the formula of p. 378; the table; the dependence on temperature; who named the work in the next three years | [derivation]; [measured finding] | 23.4 |
| (23.241) to (23.254) | Maxwell, 14 August 1873: eq. (4), (7), (8), (9), (10); Tables I, III, IV; the mass and the number as printed; what does not follow from the print; the credit sentence | [derivation]; [comparison by this book] | 23.5 |
| (23.301) to (23.309) | The discourse: the printed speed 1859 m/s against 1842.5; the Table of Molecular Data, whose four rows give one number $6.9 \times 10^{18}$ per cm$^3$ (2.76 times lower than the text); the sentences of credit | [historical claim]; [comparison by this book] | 23.6 |
| (23.361) to (23.368) | The four printed numbers and the one print that gives none; the ratios 1155, 21.9, 52.6, 316 and 6928; the modern value | [comparison by this book] | 23.7 |
| (23.421) to (23.428) | The speeches of 1895 and 1899: the name; 100 Trillionen against the abstract and the modern value | [historical claim]; [comparison by this book] | 23.8 |

### Units and scales of the time

The chapter keeps each author's unit and prints the author's number first. A conversion is the book's own and is labelled [comparison by this book]. **Loschmidt** works in the millimetre and the Millionstel Millimeter; he writes in the German long scale: Billion = $10^{12}$ and Trillion = $10^{18}$; "Trillionstel Milligramm" is a unit of weight for atomic weights, not a mass of a molecule. **Stoney** names units by the power of ten of the metre: the eighth-metre ($10^{-8}$ m), the ninth-metre ($10^{-9}$ m) and for numbers the "unit-eighteen" ($10^{18}$). **Thomson** writes in the centimetre, the gramme, the milligramme and the millimetre, and writes a fraction with a stroke ($1/500\,000\,000$ cm). **Maxwell** uses the tenth-metre ($10^{-10}$ m $= 10^{-8}$ cm $= 10^{-7}$ mm), the centimetre-gramme-second for numbers per volume, and for a mass in the Table of Molecular Data the "twenty-fifth gramme" ($10^{-25}$ g). [units.py §0]

| Quantity | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Diameter | Loschmidt p. 404 | 0.000000969 mm; "in round figure 1 Millionstel mm" | $1$ Millionstel mm $= 10^{-9}$ m $= 10$ tenth-metres; so 9.697 tenth-metres [units.py §3] |
| Mean path of air | Loschmidt p. 404 (Meyer's mean) | 140 Millionstel mm; abstract 170 | 1400 tenth-metres; $1400 / 663.17 = 2.11$ times the table of chapter 22 [units.py §8b] |
| Mean path | Maxwell Part I (chapter 22) | 1/447000 inch | $25.4/447\,000$ mm $= 56.8$ Millionstel mm [units.py §0] |
| Number per volume | Loschmidt, abstract | 866 Billionen per mm$^3$ | $8.66 \times 10^{14}$ per mm$^3$ $= 8.66 \times 10^{17}$ per cm$^3$ [units.py §0] |
| Number per volume | Stoney p. 141 | "something like a unit-eighteen" per mm$^3$ | $10^{18}$ per mm$^3$ $= 10^{21}$ per cm$^3$ |
| Number per volume | Maxwell 1873 | $N = 19 \times 10^{18}$ per cm$^3$ ("nineteen million million million") | as printed |
| Number per volume | Boltzmann 1899 | "rund 100 Trillionen" per cm$^3$ | $10^{20}$ per cm$^3$ (long scale) |
| Diffusion constant | Loschmidt 1870 p. 378 | $k$ in m$^2$ per hour; 0.0595 for carbonic acid and air at 17.8 C | $0.0595 \times 10^4/3600 = 0.1653$ cm$^2$/s [units.py §6] |
| Modern value | not in any print | the Loschmidt constant $n_0 = p_0/(k_B T_0)$ at 273.15 K and 101 325 Pa, with $k_B = 1.380649 \times 10^{-23}$ J/K exact | $2.68678 \times 10^{25}$ m$^{-3} = 2.68678 \times 10^{19}$ cm$^{-3}$ (SEC: *Wikipedia*, "Loschmidt constant", read 2026-12-19, which gives $2.686\,780\,111 \times 10^{25}$ and cites CODATA 2018) [units.py §0] |
| Modern diameter | not in any print | from the mean path $6.6317 \times 10^{-8}$ m of the ICAO atmosphere at 15 C and 101 325 Pa (the table of chapter 22) and $n = p/(k_B T)$: $s = (\sqrt2\,\pi n \lambda)^{-1/2}$ | $3.65 \times 10^{-10}$ m $= 3.65$ tenth-metres (SEC) [units.py §0] |
| Dates | | New Style. Weekdays and day counts are the book's own, computed by program [units.py §1] | |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. A print's letter is shown once in the print's form with its page, then in the chapter's form.
2. **The mean path is $l$ and the diameter is $s$.** Loschmidt's paper (p. 397) and Maxwell's paper of 1873 use these letters. **Loschmidt's abstract (Anzeiger p. 163) writes "l = 1·17 Millionstel-Millimeter" for the diameter**; the chapter says so once and writes $s$ for the diameter and $l$ for the path everywhere.
3. $N$ is the number of molecules in a unit of volume. The unit is stated each time (the mm$^3$ for Loschmidt and Stoney; the cm$^3$ for Thomson and Maxwell). $n_0$ is the modern Loschmidt constant and appears only in comparisons.
4. $\varepsilon$ is Loschmidt's "Condensationscoëfficient", **defined** as $N\pi s^3/6$ (p. 398): the part of the unit of volume that the molecules, taken at rest, fill. It is not the ratio of the volume of the liquid to that of the gas. The ratio that is observed is written $\rho_\ell = V_{\text{liquid}}/V_{\text{gas}}$.
5. **Speeds.** $v$ is the one speed of Clausius's model; $c$ the speed of a particle; $\bar c$ the mean speed; $\sigma$ the standard deviation of one component of the velocity. Chapter 22 writes $\alpha$ for the modulus of the law of speeds ($\alpha = \sqrt2\,\sigma$ and $\bar c = 2\alpha/\sqrt\pi$).
6. $d$ is Stoney's mean distance between the molecules (only in 23.2). $\lambda$ is a wave-length (Stoney, Thomson).
7. **Diffusion.** $k$ is Loschmidt's "Diffusionsconstante" in m$^2$ per hour (1870). **The print's tube length $H = 0.975$ m is written $L_t$** so that $H$ stays free; $S$ and $D$ are the sum and the difference of the percentages of the gas in the two halves of the tube. In Maxwell's paper $D_{12}$ is the coefficient of diffusion of a pair of gases, $\mu$ the coefficient of friction, $\rho$ the density, $w$ the molecular weight (hydrogen = 1), $\delta$ the printed diameter-number of Table I, $\sigma_{12} = (\delta_1 + \delta_2)/2$ the sum used for a pair (eq. 4) and $a$ the constant with $s = a\delta$. $V$ is Maxwell's speed of the molecules of hydrogen, 185 900 cm/s (eq. 1 and 2; the speed of the Table of Molecular Data, 1859 m/s, under the print's heading).
8. **Mathematics** is the chapter's own. Decimals are written with the point on the line (the English prints use a raised point; Loschmidt writes a comma-like raised point: "0·000866"). Numbers are as printed, with the page.
9. The words of rule 6 of the brief are not used as words of a print. "First" appears only as "first in what I read" or in a quote with its page.
10. Pages: Sitzungsber. Wien **52** (II) pp. 395 to 413 (the volume is "Jahrgang 1865", printed 1866) and *Anzeiger* **2** (1865) Nr. XXII pp. 162 to 164 (the page printed "136" at the head of the abstract is p. 163); Sitzungsber. **61** (II) pp. 367 to 380 and **62** (II) pp. 468 to 478; *Phil. Mag.* (4) **36** pp. 132 to 141; *Nature* **1** pp. 551 to 553; **8** pp. 298 to 300 and 437 to 441; Maxwell, *Theory of Heat*, third edition (1872); Boltzmann, *Populäre Schriften* (1905) pp. 92 to 102 and 228 to 245; Hann, *Almanach der Kaiserlichen Akademie der Wissenschaften* 46 (1896) pp. 258 to 262; *Life of James Clerk Maxwell* (1882) pp. 383 to 384.

**Table of symbols.** "—" = the print has no symbol for it.

| Symbol | Meaning | Unit | Print's form (first use) |
|---|---|---|---|
| $N$ | molecules in a unit of volume | per volume | "N die Anzahl der in der Volumeneinheit enthaltenen Luftmolecüle" (Loschmidt p. 397) |
| $l$ | mean length of the path between two collisions | length | "l die mittlere Länge des Weges" (p. 397) |
| $s$ | diameter of a molecule (a rigid sphere) | length | "s den Durchmesser desselben" (p. 397) |
| $\varepsilon$ | $N\pi s^3/6$, the part of the volume that the molecules fill | — | "Condensationscoëfficient" (p. 398) |
| $\rho_\ell$ | ratio of the volume of the liquid to that of the gas | — | the table pp. 408 to 413 and p. 403 ("770mal leichter") |
| $f_p$ | factor between the volume of the touching spheres and the volume of the liquid (1.17 to 1.91 in the print) | — | "wie 1 : 1·17", "wie 1 : 1·91" (p. 399); the chapter's letter |
| $v, \bar c, \sigma$ | one speed; mean speed; standard deviation of one component | speed | the chapter's |
| $d$ | Stoney's mean distance between the molecules | length | "d, the mean distance between the molecules" (Stoney p. 140) |
| $k$ | Loschmidt's diffusion constant | m$^2$/h | "Diffusionsconstante" (1870) |
| $L_t$ | length of the tube (the print's $H$) | m | "975 Mm" (p. 369) |
| $S, D$ | sum and difference of the percentages in the two halves | per cent | p. 370 |
| $D_{12}$, $\mu$, $\rho$, $w$ | coefficient of diffusion of a pair; friction; density; molecular weight (H = 1) | cm$^2$/s etc. | Maxwell 1873 eq. (1), (5), (6) |
| $\delta, \sigma_{12}, a$ | printed diameter-number (Table I); pair sum; $s = a\delta$ | — | Maxwell 1873 pp. 298 to 299 |
| $V$ | speed of the molecules of hydrogen, 185 900 cm/s | speed | Maxwell 1873 eq. (1), (7) |
| $b$ | Maxwell's molecular volume, with $\varepsilon' = \rho_0 b$ | volume/mass | "b(O = 16) = 2.7" (p. 300) |

### Values that conflict

None is corrected silently. Each stays beside the number that conflicts with it, with its source. **Loschmidt 1865.** The diameter **0.000000969** mm (paper p. 404) against **0.9697** Millionstel mm computed from $8 \times 140/1155$ (the print cuts the last digit; rounded: 0.970), against **1.17** (abstract p. 163, with the path 170; computed 1.1775) [units.py §3]. The path **140** (paper) against **170** (abstract) Millionstel mm and against **56.8** (Maxwell's Part I). The packing "wie 1 : 1·17" for the closest packing against $\pi/\sqrt{18}$, which gives **1 : 1.35**; the cubic cell **1.91** agrees [units.py §2]. The density of air **1.224** against **1.2167** from the print's own inputs. N in N$_2$O **65.45** against **63.64** per cent. The count of atoms in a row **400** against $250 \times 2^{1/3} = $ **314.98**. **The number per volume:** 866 Billionen per mm$^3$ (abstract) against the three reconstructions **0.87**, **1.03** and **1.82** $\times 10^{15}$ per mm$^3$ [units.py §3]. **Loschmidt 1870.** $T_0$ printed **252.0**, used **253**; part II dated **12 May 1870** on its head against **21 July 1870** in the contents list of volume 62 (70 days) [units.py §1]. **Maxwell 1873.** Table III oxygen **500** and carbonic acid **430** (first printing) against **560.3** and **379.2** from eq. (7) and against **560** and **379** (the discourse and the reprint); $N = 19 \times 10^{18}$ against **$6.9 \times 10^{18}$** from eq. (7) with the printed $s$ and $l$ of hydrogen (ratio **2.74**); $b(\mathrm O) = 2.7$ gives $s(\mathrm O)$ near **1.0** tenth-metre by eqs. (10) and (9), against the printed **7.6**; eq. (6) differs from eq. (1) with (5) by **5**, **26** and **4** per cent for three pairs [units.py §7]. **Thomson 1870.** "**990** times" against **992.5**; "**1,130**" against **1,132**; $6 \times 10^{21}$ against **$5.97 \times 10^{21}$** [units.py §5]. **Stoney 1868.** "something like $10^{18}$" against **$5.55 \times 10^{17}$** from $l = 7.3$ and $d = l/60$ [units.py §4]. **Dates and lives.** Arrival in Vienna 1841 (Hann) against 1842 (Boltzmann); the chair "Physik" (Boltzmann p. 228) against "physikalischen Chemie" (p. 237); the name "Loschmidtsche Zahl" **5 November 1899** against the earlier reading 29 October 1895; the discourse **Monday 22 September 1873** against the issue **Thursday 25 September 1873**.

### Uncertainty: the method for each finding

| Finding | What the print gives | What this chapter adds | Label |
|---|---|---|---|
| Loschmidt's diameter (R1, R2) | $s = 0.000000969$ mm; "sicher nicht um das zehnfache zu gross oder zu klein" (p. 404) | the algebra of $s = 8\varepsilon l$ [units.py §2]; the three inputs (the path, the packing, Kopp's volumes) and the range that each allows; no probable error is printed | [derivation] |
| The number per volume (abstract) | 866 Billionen per mm$^3$, no method | the cube-cell reconstruction $10^{18}/1155$; the two other values 1.03 and 1.82 $\times 10^{15}$ [units.py §3] | [reconstruction by this book] |
| Stoney's number | "something like a unit-eighteen" (p. 141) | the recomputation from $l = 7.3$ and $d = l/60$ gives 0.555 of it [units.py §4] | [derivation] |
| Thomson's bounds | 6 $\times 10^{21}$; $1/500\,000\,000$ cm | every relation recomputes within the printed digits except "990" [units.py §5] | [derivation] |
| Loschmidt's diffusion constants (R4) | $k$ for ten pairs in tables; $T_0$; no probable error | the formula of p. 378 follows from the series of p. 370; 24 rows recompute to $5 \times 10^{-3}$; the eight preliminary rows come out 0.24 per cent high with $t = 0.5$ h [units.py §6] | [measured finding] |
| Maxwell's number and mass | $N = 19 \times 10^{18}$; $4.6 \times 10^{-24}$ g, no inputs | $N$ from the printed $s$ and $l$ differs by the factor 2.74 [units.py §7] | [derivation]; flagged |

### Notes of the chapter head

[^230-1]: The documents of the head. Loschmidt, "Zur Grösse der Luftmolecüle", *Sitzungsberichte der mathematisch-naturwissenschaftlichen Classe der kaiserlichen Akademie der Wissenschaften* 52 (II) pp. 395 to 413 (contents: "XXII. Sitzung vom 12. October 1865"; the volume is "Jahrgang 1865, Heft VI bis X", printed 1866) and the abstract in the *Anzeiger* 2 (1865) Nr. XXII pp. 162 to 164; Loschmidt, "Experimental-Untersuchungen über die Diffusion von Gasen ohne poröse Scheidewände", Sitzungsber. 61 (II) pp. 367 to 380 ("Vorgelegt in der Sitzung am 10. März 1870") and 62 (II) pp. 468 to 478 ("Vorgelegt in der Sitzung am 12. Mai 1870"); Stoney, "The Internal Motions of Gases compared with the Motions of Waves of Light", *Philosophical Magazine* (4) 36 pp. 132 to 141 (dated "Dublin, July 14, 1868"); Thomson, "The Size of Atoms", *Nature* 1 pp. 551 to 553 (issue of Thursday 31 March 1870, signed "W. T."); Maxwell, "On Loschmidt's Experiments on Diffusion in relation to the Kinetic Theory of Gases", *Nature* 8 pp. 298 to 300 (issue of Thursday 14 August 1873) and "Molecules", *Nature* 8 pp. 437 to 441 (issue of Thursday 25 September 1873); Boltzmann, *Populäre Schriften* (Leipzig 1905) pp. 228 to 245 (the speeches of 29 October 1895 and 5 November 1899) and pp. 92 to 102 (the speech on Stefan, 8 December 1895). Type D for the prints of 1865 to 1873; type R for the speeches (a print of 1905). Image reading (IMG) for each print; OCR only where the text names it. `23:L23-1`, `23:L23-10`, `23:M23-1`, `23:M23-6`, `23:M23-11`, `23:M23-14`, `23:V23-21`.

[^230-2]: The lives rest on Boltzmann's essay of 1905, Hann's necrology of 1896 and the prints Loschmidt: born Thursday 15 March 1821 at Putschirn near Karlsbad (Boltzmann p. 234, IMG; Hann p. 258 gives the day in machine text only, with the village spelled "Puschirn", and is not used for the day); teacher at the Volks- und Unterrealschule in the Leopoldstadt from 1856; corresponding member of the Academy 1867; honorary doctor and extraordinary professor 1868; full member of the Academy 1870; ordinary professor 1872; retired October 1891; died Monday 8 July 1895 (Boltzmann p. 228, footnote, IMG: "im 74. Lebensjahre", translation by this book: "in his 74th year"); that is 74 years and 115 days after the birth day of p. 234. **The subject of his chair is not stated in one way:** Boltzmann p. 228 (footnote) writes "Professor der Physik" (translation by this book: "professor of physics") and p. 237 writes "physikalischen Chemie" (translation by this book: "physical chemistry"); the chapter states neither as fact. Stefan: born 24 March 1835, died 7 January 1893; director of the Physical Institute from October 1866. **Ties found:** Maxwell and Loschmidt (one translated passage of a letter, type R, undated, original not located; and a private sentence to Lewis Campbell of 19 October 1872); Loschmidt and Stefan (Boltzmann's testimony; the thanks of 10 March 1870); Loschmidt and Boltzmann (the thanks of 10 March 1870). **No personal contact was found** between Stoney and Maxwell, Thomson or Loschmidt; between Thomson and Loschmidt; or between Loschmidt and Kopp, Lothar Meyer, O. E. Meyer, Clausius or Graham. A citation is not a tie; a use of work is not a tie; a printed judgement is not a tie. Type D and R. `23:V23-1` to `23:V23-14`.

[^230-3]: The order of the episodes is the order of the first print in each, with one exception: 23.4 (Loschmidt's diffusion papers) comes after Thomson's note although part I (10 March 1870) is 21 days older, so that the chapter reads Maxwell's use of the data directly after it (the diffusion papers are read after Thomson's note so that Maxwell's use of them follows directly). The three numbers of 1865, 1868 and 1870 are placed in the order of their dates. Type H.

[^230-4]: The days of the head are computed by the program of dates and units [units.py §1]: Monday 17 December 1866 back to Thursday 12 October 1865, 431 days; Thursday 12 October 1865 to Thursday 31 May 1866, 231 days; to Tuesday 14 July 1868, 1006 days; to Thursday 10 March 1870, 1610 days; to Thursday 14 August 1873, 2863 days; to Monday 22 September 1873, 2902 days; Tuesday 14 July 1868 to Thursday 31 March 1870, 625 days; Thursday 10 March to Thursday 31 March 1870, 21 days; Thursday 31 March 1870 to Thursday 14 August 1873, 1232 days; Saturday 19 October 1872 to Thursday 14 August 1873, 299 days; Monday 22 September 1873 to Thursday 25 September 1873, 3 days; Monday 8 July 1895 to Tuesday 29 October 1895, 113 days; Friday 22 September 1899 to Sunday 5 November 1899, 44 days. Type H (arithmetic by this book).

### Numbering of the chapter

- Equations: `\tag{23.k}`. Each episode has a fixed block of 60 numbers. A number of this file is fixed and is not moved. A writer who needs more takes a reserved number of the block. Blocks do not overlap. **At least 20 numbers are left free in every block.**
- The numbers of equations printed in a source are the source's own and are independent of the numbers (23.k). Loschmidt writes few numbered equations; Maxwell's paper numbers its equations (1) to (10). The chapter writes "eq. (7) of Maxwell's paper" for a print's equation.
- Notes: `[^23k-n]` in episode 23.k (k = 1 to 8), so `[^234-3]` is note 3 of episode 23.4; `[^230-n]` in the chapter head. Results of chapters 1 to 22 are cited as (n.k).
- Episode files: `ch23/ep231.md` to `ch23/ep238.md`; scripts `code/ch23/ep23k_*.py`.

| Episode | Place, years | Order | Block | Fixed in this file |
|---|---|---|---|---|
| 23.1 | Vienna, 1865 | 1 | (23.1) to (23.60) | (23.1) to (23.40) |
| 23.2 | Dublin, 1868 | 2 | (23.61) to (23.120) | (23.61) to (23.90) |
| 23.3 | 1870 | 3 | (23.121) to (23.180) | (23.121) to (23.160) |
| 23.4 | Vienna, 1870 to 1872 | 4 | (23.181) to (23.240) | (23.181) to (23.215) |
| 23.5 | London, 1873 | 5 | (23.241) to (23.300) | (23.241) to (23.280) |
| 23.6 | Bradford, 1873 | 6 | (23.301) to (23.360) | (23.301) to (23.320) |
| 23.7 | 1865 to 1873 | 7 | (23.361) to (23.420) | (23.361) to (23.395) |
| 23.8 | Vienna, 1895 to 1899 | 8 | (23.421) to (23.480) | (23.421) to (23.440) |

# Part 2. Equation blocks and situations by episode (frame for the episode writers)

Form of a block. S = statement with its status label. G = gaps and flags. `[units.py §n]` = the section of `code/ch23/units.py` that checks the numbers. Each fixed line says PRINTED (read on a page image in step 6, label IMG), OCR only (machine text only), RECOMPUTED (by units.py) or TEST for each number. A writer may add reserved numbers and may not move a fixed number. A writer reads the page image of every quotation letter by letter before the episode prints it (the leaf rules are in the brief), and does not copy an inference of step 6 whose input is not printed. **Every printed number of the episode comes from a script `code/ch23/ep23k_*.py` (adapting the lines of units.py named here); the script prints PASS.** Licence reminders: the BSB scan of the Vienna print is a Google scan (flagged); the *Phil. Mag.* 36 scan (BHL) and the Report of 1873 are text only.

## Episode 23.1. Vienna, Thursday 12 October 1865: a teacher counts the size of a molecule

**Situation.** Chapter 22 ended on Monday 17 December 1866 with the Addition to Maxwell's second paper. **The first sentence steps back 431 days and does not repeat the last paragraph of 22.9.** On Thursday 12 October 1865 the session of the class in Vienna begins with the report of the death of the corresponding member Hessler (11 October); Loschmidt, 44 years and 211 days old, a teacher at the Volks- und Unterrealschule in the Leopoldstadt since 1856, "legt eine Abhandlung vor" with the title "Zur Grösse der Luftmolecüle" (Anzeiger p. 162; Sitzungsber. p. 376). The only link to chapter 22 is the relation of Maxwell (Part I, Prop. X) that Loschmidt names on p. 397 and the mean path of Maxwell and O. E. Meyer (chapter 22 holds Meyer's paper). The paper of 1866 does not name Loschmidt; say that once.

**(23.1)** S: The date step (RECOMPUTED [units.py §1]). Thursday 12 October 1865 is 431 days before Monday 17 December 1866, 231 days before Thursday 31 May 1866, 22 days before Friday 3 November 1865 (Stefan's paper in the XXIV. Sitzung); Loschmidt, born Thursday 15 March 1821, is 44 years and 211 days old. [comparison by this book]

**(23.2)** S: The relation as printed (PRINTED, IMG p. 397). "Wir benützen dazu eine Gleichung, welche von Maxwell aufgestellt wurde und von Clausius eine kleine Modification erfahren hat. Mit letzterer heisst sie: $1 = \tfrac43 N\pi l s^2$." (translation by this book: "We use for this an equation that Maxwell set up and that Clausius modified a little. With the latter it reads: ...") With the footnotes "Philosoph. Magazine XIX, p. 28" and "Ebendaselbst p. 434". [historical claim] G: the print gives no letter, no meeting and no thanks to either man: **a citation, not a tie**.

**(23.3)** S: The mean relative speed for one speed (RECOMPUTED, proof in the smallest case [units.py §2a]). Two particles of speed $v$ whose directions are independent and all equally likely: the relative speed is $v\sqrt{2 - 2\cos\theta}$, where $\theta$ is the angle between the directions, and $\cos\theta$ is uniform on $[-1, 1]$; the mean is $\tfrac{v}{2}\int_{-1}^{1}\sqrt{2(1-u)}\,\mathrm du = \tfrac43 v$. [derivation] G: the density of $\theta$ is $\tfrac12\sin\theta\,\mathrm d\theta$ (the solid angle); the model is Clausius's (one speed for every molecule), chapter 20.

**(23.4)** S: The collision rate and the path for one speed [units.py §2c]. A molecule of diameter $s$ meets another when their centres come within $s$: it sweeps a cross-section $\pi s^2$ at the relative speed $\tfrac43 v$; the number of collisions per unit time is $\nu = \tfrac43 v\,\pi s^2 N$ (the others at rest in the frame of the mean relative motion: stated as an assumption of the smallest case); the path is $l = v/\nu = 3/(4\pi N s^2)$, that is $1 = \tfrac43\pi N l s^2$, the relation of p. 397. [derivation] G: the sweep argument assumes that $N$ is uniform and that the molecules are points in a field of cross-section $\pi s^2$ per target; Clausius's own proof is in chapter 20 and is cited, not redone.

**(23.5)** S: The relative velocity under the law of speeds [units.py §2b]. If each component of the velocity is Gaussian with standard deviation $\sigma$ and the molecules are independent, each component of the relative velocity is the difference of two independent Gaussians: Gaussian with standard deviation $\sqrt2\,\sigma$. The relative speed has the same law with modulus $\sqrt2$ larger; its mean is $\sqrt2\,\bar c$ with $\bar c = \sqrt{8/\pi}\,\sigma = 2\alpha/\sqrt\pi$ (chapter 22, eq. (3) of Part I). [derivation] Premise: the law of speeds, proved in 22.1.

**(23.6)** S: Maxwell's path [units.py §2c]. $l_{\mathrm M} = \bar c/(\sqrt2\,\bar c\,\pi s^2 N) = 1/(\sqrt2\,\pi N s^2)$. [derivation]

**(23.7)** S: The ratio of the two paths [units.py §2c]. $l_{\mathrm{Cl}}/l_{\mathrm M} = \tfrac{3}{4\pi N s^2}\cdot\sqrt2\,\pi N s^2 = 3\sqrt2/4 = 1.0607$ for the same $N$ and $s$. [derivation] G: the two differ because the two models differ (one speed against the law of speeds); chapter 22 shows that Clausius's letter of 25 April 1860 and Maxwell's Part I state the two ratios.

**(23.8)** S: The condensation coefficient (PRINTED, IMG p. 398). "Wir bezeichnen das Verhältniss von $N\pi s^3/6$ zur Einheit mit $\varepsilon$ und nennen zugleich $\varepsilon$ den Condensationscoëfficienten des Gases." $\varepsilon = N\pi s^3/6$ is the part of a unit of volume that the molecules, at rest, fill. [historical claim] G: the brief defined $\varepsilon$ as a ratio of volumes; the print does not.

**(23.9)** S: The diameter from the path and $\varepsilon$ [units.py §2d]. From (23.4): $N\pi s^2 = 3/(4l)$; so $\varepsilon = \tfrac s6\cdot N\pi s^2 = s/(8l)$, that is $s = 8\varepsilon l$ (PRINTED, IMG p. 398: "Der Durchmesser der Molecüle eines Gases ist gleich der achtfachen mittlern Weglänge, multiplicirt mit dem Condensationscoëfficienten"). [derivation]

**(23.10)** S: The same with Maxwell's relation [units.py §2d]. From (23.6): $N\pi s^2 = 1/(\sqrt2\,l)$, $\varepsilon = s/(6\sqrt2\,l)$, $s = 6\sqrt2\,\varepsilon l$ with $6\sqrt2 = 8.485$. **8 against 8.485 is not a packing factor**: it is the difference of the two models; $6\sqrt2/8 = 3\sqrt2/4 = 1.0607$. [derivation] G: Maxwell's paper of 1873 prints the factor $6\sqrt2$ (eq. 9); Loschmidt's print has 8.

**(23.11)** S: The volume per molecule (PRINTED, IMG p. 397 to 398). From (23.4): $1/N = \tfrac{16}{3}\cdot\tfrac{\pi l s^2}{4}$ ("das moleculare Gasvolumen ist 5⅓mal grösser als das moleculare Wegvolumen"). [derivation] [units.py §2e]

**(23.12)** S: The step to the liquid (PRINTED, IMG pp. 398 to 399). The molecules of the liquid leave small spaces unfilled: the space of $N$ touching spheres in a liquid is larger than $\varepsilon$ by a factor $f_p$; the print gives $f_p = 1.17$ for the closest packing and $1.91$ for the loosest, and says that for the size class of the diameter the observed ratio "ist vollkommen ausreichend". [derivation with an assumption] G: **the molecules touch in the liquid**: an assumption of the paper. $\pi/\sqrt{18} = 0.7405$ gives $1/0.7405 = 1.35$ where the print has 1.17 (FLAG); the cubic cell $6/\pi = 1.91$ agrees [units.py §2f]. The chapter states both and does not correct the print.

**(23.13)** S: Kopp's volumes (PRINTED, IMG pp. 400 to 403). The condensation coefficients "Für Wasser 0·00081, für Stickoxydul 0·00154, für Untersalpetersäure 0·00143, für Ammoniak 0·00102 und für Kohlensäure 0·00204"; for air, which cannot be condensed, Loschmidt takes the density of the liquid from Kopp's rule with his own atomic volumes O 11, H 3.5, N 13, C 14. [historical claim] G: the rows of the table of pp. 408 to 413 are read for five substances only (no row for carbonic acid); Kopp's papers are not opened; "Stickoxydul" is N$_2$O and "Untersalpetersäure" is NO$_2$; the print's percentages of N in N$_2$O (65.45) and of the sum (99.60) differ from 63.64 and 100 [units.py §3].

**(23.14)** S: Air (PRINTED, IMG p. 403). The density of liquid air by the rule: 1.224 (nitrogen 1.16, oxygen 1.4545, 4 parts to 1); with the factor 1.17 it would be 1.43, and Loschmidt takes 1.5 ("eher zu klein als zu gross"); air in the gas form is 770 times lighter than water, so $\varepsilon = 1/(770 \times 1.5) = 1/1155 = 0.000866$. [derivation] G: 1.224 against 1.2167 from the print's own inputs [units.py §3]; the density 1.5 is the paper's own estimate.

**(23.15)** S: The path (PRINTED, IMG p. 404). "Maxwell hat zuerst ... die mittlere Weglänge berechnet, und dabei 0·000062 Millimeter gefunden"; "O. E. Meyer eine Revision der Maxwell'schen Arbeit ... zu einem erheblich grössern Werth"; the mean of the works "140 Millionstel des Millimeters". [historical claim] [units.py §3] G: Maxwell's value in the mm is $0.0000568$ mm (chapter 22); Loschmidt writes 0.000062, which agrees with Clausius's rendering (1/16 000 000 m $= 0.0000625$ mm) [units.py §3].

**(23.16)** S: The diameter (PRINTED, IMG p. 404). $s = 8 \times 0.000866 \times 0.000140 = 0.000000969$ mm, "in runder Zahl: 1 Millionstel des Millimeters". Computed $9.696 \times 10^{-7}$ mm; the print cuts the last digit. In tenth-metres: 9.7. [derivation] [units.py §3] G: the abstract has 1.17 from the path 170.

**(23.17)** S: The limit (PRINTED, IMG p. 404). "Dieser Werth ist freilich nur als ungefähre Annäherung zu nehmen, er ist aber sicher nicht um das zehnfache zu gross oder zu klein". [historical claim]

**(23.18)** S: The picture and the red light (PRINTED, IMG p. 404). The diameter is "ungefähr der siebenhundertste Theil der Wellenlänge des rothen Lichts" ($7 \times 10^{-4}$ mm $/ 10^{-6}$ mm $= 700$); the content of 1 mm$^3$ of such molecules would cover 1 m$^2$ with a continuous layer ($1$ mm$^3 / 10^6$ mm$^2 = 10^{-6}$ mm). [derivation] [units.py §3]

**(23.19)** S: The count in a cube (PRINTED, IMG p. 405). The distance of two lines of Nobert, 1/4000 mm, is "250mal grösser" than the diameter; taking the molecules as double atoms the print writes 400 atoms in a row, so "64 Millionen" ($400^3$) in a cube of that side, "oder bei gedrängterer Schichtung beiläufig 100 Millionen". [derivation] G: **$250 \times 2^{1/3} = 314.98$, not 400**; the print does not show the step [units.py §3]. This is a count in a cube of dense matter, **not a number of gas molecules per volume**.

**(23.20)** S: What the paper does not print (searched on the images and by the text search of the BSB scan). No number of molecules per unit of volume of a gas in pp. 395 to 407; no mass of a molecule; "das Trillionstel des Milligrammes" is a unit for atomic weights (p. 405). [historical claim]

**(23.21)** S: The abstract of the same day (PRINTED, IMG, Anzeiger p. 163; running head printed "136", "163" in a hand). "Ein Cubikmillimeter Luft enthält 866 Billionen Molecüle; wäre aber die Luft zur Flüssigkeit condensirt, so würde diese Anzahl zur Trillion aufsteigen"; "$l = 1{\cdot}17$ Millionstel-Millimeter, d. h. der Durchmesser eines Luftmolecüls beträgt ungefähr 1 Millionstel des Millimeters". [historical claim] G: the method is not printed; the abstract has the path 170 (paper: 140).

**(23.22)** S: The reconstruction of the 866 Billionen [units.py §3]. One molecule in a cube of side 1 Millionstel mm, condensed 1155 times: $10^{18}/1155 = 8.658 \times 10^{14}$ per mm$^3$ against the print's $8.66 \times 10^{14}$ (0.002). [reconstruction by this book] G: **the print states no method**; the reconstruction rests on the abstract's own "Trillion" for the condensed air.

**(23.23)** S: The number from the relation [units.py §3]. From (23.4): $N = 3/(4\pi l s^2)$. With the abstract's $l = 170$ and $s = 1.17$ Millionstel mm: $1.03 \times 10^{15}$ per mm$^3$; with the paper's $l = 140$ and $s = 0.969$: $1.82 \times 10^{15}$ per mm$^3$. The three values (0.87 with the cube cell, 1.03, 1.82) differ by a factor 2.1. **None is a number that the paper prints.** [reconstruction by this book]

**(23.24)** S: The comparison with the modern values [units.py §8b]. Loschmidt's path 1400 tenth-metres is 2.11 times the 663 of the ICAO table; his diameter 9.7 tenth-metres is 2.66 times the 3.65 computed from the table; the abstract's number is 0.032 of the modern $2.687 \times 10^{19}$ per cm$^3$ and the number from the paper's inputs (1.82 $\times 10^{18}$ per cm$^3$) is 0.068. [comparison by this book; SEC]

**(23.25)** S: The Vienna print as a document. Sitzungsber. 52 (II) is "Jahrgang 1865, Heft VI bis X", printed 1866 (title page and contents, IMG); Hann's list prints "Sitzb. LII. 1866". Stefan's paper stands in the XXIV. Sitzung of 3 November 1865. [historical claim]

**Reserved numbers:** (23.26) to (23.60) except the fixed (23.1) to (23.25). **Consequence.** The episode ends with the number in the abstract and the word "Trillion", and hands to 23.2: the next print that gives a number per volume is dated 1006 days later, in Dublin, and does not name Loschmidt.

## Episode 23.2. Dublin, Tuesday 14 July 1868: Stoney and the light waves

**Situation.** *Phil. Mag.* (4) 36 pp. 132 to 141 prints "The Internal Motions of Gases compared with the Motions of Waves of Light. By G. Johnstone Stoney, M.A., F.R.S." (no "Mr." in the title line), a letter "To the Editors of the Philosophical Magazine and Journal. GENTLEMEN, Dublin, July 14, 1868", 1006 days after the paper in Vienna. **The first sentence picks up the number in the abstract.** The scan is a BHL scan (CC BY-NC): text only, no figure.

**(23.61)** S: The date (RECOMPUTED [units.py §1]). Tuesday 14 July 1868; 1006 days after 12 October 1865; 604 days before 10 March 1870 and 625 days before 31 March 1870. [comparison by this book]

**(23.62)** S: The aim (PRINTED, IMG pp. 132, 137). To compare the motions of the molecules of a gas with the motions of the waves of light; the chapter reads only sections 8 to 9 (pp. 137 to 141). [historical claim] G: the other sections are OCR only.

**(23.63)** S: Stoney's path (PRINTED, IMG p. 138 and its footnote). "Professor Maxwell has deduced from observations on the viscosity of gases, and also from the rate of diffusion of olefiant gas into air, the mean length of the path"; three values 5.7, 6.5 and 10.6 eighth-metres; "the mean ... 7.3" (the mean of the viscosity pair 8.15 and the diffusion value 6.5: 7.325). [historical claim] [units.py §4] G: the footnote's rule for the mean is read on the image; the mean of the three is 7.6 and of 5.7 and 6.5 is 6.1.

**(23.64)** S: Clausius's ratio (PRINTED, IMG p. 140). "Clausius has shown that it is consistent with what we know of the most perfect gases to suppose $d$, the mean distance between the molecules, to be about 1/60 of $l$". [historical claim] G: a citation, no tie.

**(23.65)** S: The spacing (RECOMPUTED [units.py §4]). $d = l/60 = 7.3 \times 10^{-8}\,\mathrm m/60 = 1.2167 \times 10^{-9}$ m (1.2 ninth-metres; "of the same order as a ninth-metre").

**(23.66)** S: The number (PRINTED, IMG p. 141). "It is therefore probable that there are not fewer than something like a unit-eighteen of molecules in each cubic millimetre of a gas at ordinary temperatures and pressures". [historical claim] G: the print has $10^{18}$; the recomputation from (23.65) with $N = 1/d^3$ gives $5.55 \times 10^{17}$ per mm$^3$, 0.555 of it [units.py §4]. The print states no step from the spacing to the number and the chapter does not supply one beyond "one molecule in a cube of side $d$" [reconstruction by this book].

**(23.67)** S: What the letter does not print (OCR search; images pp. 132, 137, 138, 140, 141). No diameter, no mass; "Loschmidt" and "Kopp" do not occur. Stoney's later letter of 9 August 1877 (*Phil. Mag.* (5) 4) names Loschmidt first: "the determinations ... by Professor Loschmidt in 1865, by myself in 1867, and by Sir William Thomson in 1870". [historical claim] G: Stoney's own earlier citations (1876) are not opened; the year 1867 is Stoney's own.

**(23.68)** S: The units (PRINTED). The eighth-metre ($10^{-8}$ m), the ninth-metre ($10^{-9}$ m) and the "unit-eighteen" ($10^{18}$). The speed of Clausius for air at 15 C: $485\sqrt{288/273} = 498.2$ m/s; deflections per second $v/l$ "about 7 unit-nines" [units.py §4]. [historical claim]

**(23.69)** S: The number against the others [units.py §8]. $10^{18}$ per mm$^3$ is $10^{21}$ per cm$^3$: 1155 times the abstract of 1865, 52.6 times Maxwell's $19 \times 10^{18}$ and 37.2 times the modern value. [comparison by this book]

**(23.70)** S: What is not said. That Stoney knew the paper of 1865; "Stoney's number" as a measurement; a portrait (none passes the rule on images). [historical claim]

**Reserved numbers:** (23.71) to (23.120) except the fixed (23.61) to (23.70). **Consequence.** The episode closes with the second printed number per volume, from a different method, and hands to Thomson's note, 625 days later, which names neither Stoney nor Loschmidt.

## Episode 23.3. Thursday 31 March 1870: Thomson's four arguments

**Situation.** *Nature* 1 pp. 551 to 553, issue of Thursday 31 March 1870, "The Size of Atoms", signed "W. T." (identified as Sir W. Thomson by Maxwell, 1873). 21 days after Loschmidt's part I and 625 days after Stoney's letter. **The first sentence picks up the closing of 23.2.**

**(23.121)** S: The date and the signature (PRINTED, IMG p. 551 and p. 553). "THURSDAY MARCH 31, 1870"; "W. T.". [historical claim]

**(23.122)** S: The first argument, optical dynamics (PRINTED, IMG p. 551). The molecular structure of a transparent body must be fine against the wave-length; Cauchy: 1/10 000 of a wave-length; with $\lambda = 5 \times 10^{-5}$ cm that is $1/200\,000\,000$ cm, "a two-hundred-millionth of a cm" [units.py §5]. [derivation] G: the plan reads this as a lower bound on the size; the writer reads the sentence on the image before it is quoted.

**(23.123)** S: The second argument, contact electricity (PRINTED, IMG pp. 551 to 552). Plates of zinc and copper, 1 cm$^2$, at $10^{-5}$ cm attract with a force of 2 g weight ($2 \times 10^{-10}$ g per unit of area over distance squared); a pile of 100 000 spaces gives work 2 cm-g, 0.25 cm-g per gramme (mass 8 g), which warms the mass by $1/16120$ of a degree; at a thickness $10^{-8}$ cm the work is $10^6$ times larger: 62.03 degrees [units.py §5]. [derivation]

**(23.124)** S: The flag (PRINTED, IMG p. 552). "It would therefore be 990 times as much as that required to warm the mass by 10 cent." Recomputed: 992.5 times the heat for one degree, 99.25 times for ten degrees. [derivation] G: **FLAG**; the conclusion that follows (a plate of 1/300 000 000 cm) is not affected by the factor.

**(23.125)** S: The third argument, a soap film (PRINTED, IMG p. 552). The tension 16 mg weight per mm; the energy per mm$^2$ with the heat "about half as much more": $16 \times 1.5 = 24$; per milligramme of mass for a film 1 mm thick: 240 000; at a twenty-millionth of a mm thickness it is 2000 times more and 1,132 times the heat for one degree [units.py §5]. [derivation] G: the print has "1,130"; J = 42 400 g-cm per gramme-degree is not printed in the note.

**(23.126)** S: The fourth argument, the gas (PRINTED, IMG pp. 552 to 553). The mean path $10^{-5}$ cm $= 50\,000$ cm/s $\times$ $2 \times 10^{-10}$ s; Clausius: the path is not greater than $40\,000/8 = 5000$ diameters; so the diameter is not less than $1/(5 \times 10^8)$ cm. [derivation]

**(23.127)** S: The bound on the number (PRINTED, IMG p. 553). "the diameter of the gaseous molecule cannot be less than 1/500,000,000 of a centimetre; nor the number of molecules in a cubic centimetre of the gas (at ordinary density) greater than $6 \times 10^{21}$ (or six thousand million million million)". Recomputed: $N = 25 \times 10^6/(\tfrac43\pi l^3) = 5.97 \times 10^{21}$ per cm$^3$ with $l = 10^{-5}$ cm. [derivation] G: **the bound of the diameter and the bound of the number are one assumption stated twice** (the gas cannot be compressed more than 40 000 times); the print writes "cannot exceed" in the text and "greater than" in the figure line.

**(23.128)** S: Liquids and solids (PRINTED). "the number of molecules in a cubic centimetre may be from $3 \times 10^{24}$ to $10^{26}$"; 500 and 16 000 times the gas: $2.98 \times 10^{24}$ and $9.55 \times 10^{25}$; the cubic spacings $6.95 \times 10^{-9}$ cm and $2.19 \times 10^{-9}$ cm against the print's $1/140\,000\,000$ and $1/460\,000\,000$ [units.py §5]. [derivation]

**(23.129)** S: The conclusion (PRINTED, IMG p. 553). "the mean distance between the centres of contiguous molecules is less than the hundred-millionth, and greater than the two thousand-millionth of a centimetre" ($5 \times 10^{-10}$ cm). [historical claim]

**(23.130)** S: Who is named (OCR search and page images). Cauchy, Joule, Maxwell, Clausius, Herapath, Bernoulli, Faraday, Regnault, Andrews, Cagniard de la Tour; **not Loschmidt and not Stoney**. [historical claim] G: Boltzmann's p. 245 says that Kelvin published "ohne damals die Arbeit Loschmidts zu kennen" (type R, not decided).

**(23.131)** S: The bound against the others [units.py §8]. $6 \times 10^{21}$ is 316 times Maxwell's $19 \times 10^{18}$ and 6 times Stoney's $10^{21}$; the bound of the diameter, $1/(5 \times 10^8)$ cm $= 2 \times 10^{-9}$ cm $= 0.2$ tenth-metres, is 0.055 of the 3.65 tenth-metres of the table of chapter 22 [units.py §8b]. [comparison by this book]

**Reserved numbers:** (23.132) to (23.180) except the fixed (23.121) to (23.131). **Consequence.** The episode hands to 23.4: three weeks before this note Loschmidt had presented the first part of an experiment on diffusion that neither names Thomson nor prints a number of molecules.

## Episode 23.4. 10 March and 12 May 1870: Loschmidt's tube; and who noticed

**Situation.** Sitzungsber. 61 (II) pp. 367 to 380, "Vorgelegt in der Sitzung am 10. März 1870"; part II, 62 (II) pp. 468 to 478, "Vorgelegt in der Sitzung am 12. Mai 1870" (the contents list of 62 says "XX. Sitzung vom 21. Juli 1870": 70 days, unresolved). **The first sentence picks up the end of 23.3.** The apparatus: a vertical tube 975 mm long and 26 mm wide, with a slide in two halves, in the "provisorische Locale des k. physikalischen Institutes" (p. 370). Thanks to Boltzmann (p. 373) and, in part II, to Wretschko and Vavrovsky. Graham's experiments of 1863 are named.

**(23.181)** S: The dates and counts (RECOMPUTED [units.py §1]). Thursday 10 March 1870 is 1610 days after 12 October 1865 and 21 days before 31 March 1870; Thursday 12 May 1870 is 42 days after 31 March and 70 days before 21 July 1870. [comparison by this book]

**(23.182)** S: The series (RECOMPUTED, proof in the smallest case [units.py §8b]). In a closed tube of length $L_t$ with $\partial c/\partial t = k\,\partial^2 c/\partial z^2$, no flow through the ends and the gas initially in the lower half, the share in the lower half minus the share in the upper half, divided by the total, is $D/S = \tfrac{8}{\pi^2}\sum_{n\ \mathrm{odd}} e^{-n^2 x}/n^2$ with $x = \pi^2 k t/L_t^2$; at $t = 0$ it is 1 because $\sum_{n\ \mathrm{odd}} 1/n^2 = \pi^2/8$. [derivation] Premise: Fick's law with a constant $k$ (cited; assumed; the print tests it by the constancy of $k$ over times). Steps: the cosine series of the step; the integral of $\cos(n\pi z/L_t)$ over the half; the coefficient of the term, $2\cdot\tfrac{2}{n\pi}\sin\tfrac{n\pi}2\cdot\tfrac{1}{n\pi}\sin\tfrac{n\pi}2\big/\tfrac12$, is $8/(n\pi)^2$ for odd $n$ and 0 for even $n$.

**(23.183)** S: The formula of p. 378 (PRINTED, IMG; RECOMPUTED [units.py §6]). Keeping the first term and the next: $k t = c_1\log_{10}(S/D) + c_2 + 0.05743\,(D/S)^8$ with $c_1 = L_t^2\ln 10/\pi^2 = 0.2217814$ and $c_2 = (L_t^2/\pi^2)\ln(8/\pi^2) = -0.02022862$ for $L_t = 0.975$ m; the print's formula agrees with the three-term series to $10^{-4}$ for $D/S$ from 0.3 to 0.6. [derivation]

**(23.184)** S: The table (PRINTED, IMG pp. 374 to 376). Tables I to III (24 rows; carbonic acid and air at 17.8 C: $k = 0.0595$ m$^2$/h $= 0.1653$ cm$^2$/s). 24 rows recompute from the printed percentages to $5 \times 10^{-3}$. [measured finding] G: the eight preliminary rows (p. 373) come out 0.24 per cent high with $t = 0.5$ h (the time needed is 0.5012 h; not printed).

**(23.185)** S: The measured finding (four items). (1) The measurement equation (23.183); (2) the data: the printed percentages and times of Tables I to III; (3) the author's inference: $k$ depends on the temperature approximately as $(T/T_0)^2$; the exponents computed from the rows run from 1.53 to 2.34; (4) the uncertainty: none is printed; the chapter states the recomputation to $5 \times 10^{-3}$ and the gap of the eight rows. [measured finding] G: **$T_0$ is printed 252.0 and the column of $T/T_0$ was computed with 253** [units.py §6].

**(23.186)** S: What neither part prints. A mean path, a diameter, a mass or a number of molecules in a volume (the whole of both parts, read on the images; pp. 470 to 472 and 474 of part II not opened). [historical claim]

**(23.187)** S: The first reader (PRINTED, IMG, *Theory of Heat*, third edition, 1872). Maxwell names Loschmidt for the coefficients of diffusion ("Researches of Graham and Loschmidt", p. 258, OCR only) and on p. 294 (IMG) writes of "two quantities which have never been directly measured—the mass of a single molecule, and the number of molecules in unit of volume". [historical claim] G: the year 1872 and "third edition" rest on the OCR of the title page.

**(23.188)** S: The private sentence (PRINTED, IMG, *Life* pp. 383 to 384, print of 1882, type R). Maxwell to Lewis Campbell, Glenlair, Saturday 19 October 1872: "You will be glad to hear that the theory of gases is being experimented on by Profs. Loschmidt and Stefan of Vienna". [historical claim] G: the letter is a document of 1872 and the text is the print of 1882; the day count to Maxwell's paper is 299.

**(23.189)** S: The tie of Loschmidt with Stefan and Boltzmann (PRINTED). The thanks of 10 March 1870 (p. 373) to Boltzmann; part II: Wretschko "auf Veranlassung des Herrn Professor Loschmidt" (62 II pp. 575, 585); Boltzmann p. 100: "da ja Loschmidt damals selbst kein Institut hatte und nur als Gast im Stefanschen Institute arbeitete" (type R). [historical claim]

**Reserved numbers:** (23.190) to (23.240) except the fixed (23.181) to (23.189). **Consequence.** The episode ends with the private sentence of 19 October 1872 and hands to the print of 14 August 1873, 299 days later, in which Maxwell uses these tables.

## Episode 23.5. Thursday 14 August 1873: Maxwell takes Loschmidt's experiments

**Situation.** *Nature* 8 pp. 298 to 300, issue of Thursday 14 August 1873, "On Loschmidt's Experiments on Diffusion in relation to the Kinetic Theory of Gases", signed "J. Clerk-Maxwell". 1232 days after Thomson's note and 2863 days after the paper in Vienna. **The first sentence picks up the private sentence of 19 October 1872.** The chapter reads the equations on the page images pp. 298 to 300 before it prints them.

**(23.241)** S: The date (RECOMPUTED [units.py §1]). 2863 days after 12 October 1865; 1232 after 31 March 1870; 299 after 19 October 1872; the erratum is 7 days later (21 August 1873, p. 336, text not read). [comparison by this book]

**(23.242)** S: The data (PRINTED, IMG p. 298). "Professor Loschmidt, of Vienna, has recently made a series of most valuable and accurate experiments on the interdiffusion of gases in a vertical tube, from which he has deduced the co-efficient of diffusion of ten pairs of gases. These results I consider to be the most valuable hitherto obtained as data for the construction of a molecular theory of gases." [historical claim]

**(23.243)** S: Table I and eq. (4) (PRINTED, IMG p. 299; RECOMPUTED [units.py §7]). The printed $\delta$: H 1.739, O 2.283, CO 2.461, CO$_2$ 2.775; $\sigma_{12} = (\delta_1 + \delta_2)/2$; calculated against observed for the six pairs agree to the third decimal. [derivation]

**(23.244)** S: Eq. (7) and Table III (PRINTED, IMG p. 300; RECOMPUTED [units.py §7]). The path $l = \sqrt{12}/(\sqrt\pi\,V\delta^2)$ (with $V = 185\,900$ cm/s and $\delta$ multiplied by 0.6 for the change from the metre-hour to the centimetre-second) follows from $a^2 = V/(2\sqrt{6\pi}\,N)$ (eq. 2), $s = a\delta$ and $l = 1/(\sqrt2\,\pi N s^2)$ of (23.6): $N s^2 = V\delta^2/(2\sqrt{6\pi})$, so $l = 2\sqrt{6\pi}/(\sqrt2\,\pi V\delta^2) = \sqrt{12}/(\sqrt\pi\,V\delta^2)$. Table III prints 965, 500, 482, 430 tenth-metres; hydrogen and carbonic oxide agree; **oxygen gives 560.3 and carbonic acid 379.2** (FLAG). [derivation]

**(23.245)** S: The printed Table III against the other prints [units.py §7]. Oxygen 500 and carbonic acid 430 in the first printing; 560 in the reprint (*Scientific Papers* 2, 1890, with no note) and in the discourse of 25 September (oxygen 560, carbonic acid 379). [historical claim]

**(23.246)** S: The relation of Loschmidt in Maxwell's form (PRINTED, IMG p. 300; eq. (8) and (9)). $\varepsilon = \tfrac\pi6 N s^3$, $s = 6\sqrt2\,\varepsilon l$ (23.10); the molecular volumes from Kopp's rule through L. Meyer (footnote: "Annalen d. Chemie u Pharmacie V. Supp. bd. 2, Heft (1867)"); $\varepsilon' = \rho_0 b$ with "b(O = 16) = 2.7" (eq. 10). [historical claim] G: Meyer's paper is not opened; Kopp's pages not opened.

**(23.247)** S: Table IV (PRINTED, IMG p. 300). The diameters 5.8, 7.6, 8.3, 9.3 tenth-metres for H, O, CO, CO$_2$. [historical claim] G: $b = 2.7$ with eqs. (10) and (9) gives $s(\mathrm O)$ near 1.0 tenth-metre, not 7.6 [units.py §7]; the inputs are not printed.

**(23.248)** S: The mass and the number (PRINTED, IMG p. 300). "The mass of a molecule of hydrogen on this assumption is $4.6 \times 10^{-24}$ gramme. The number of molecules in a cubic centimetre of any gas at 0 C. and 760 mm. B. is $N = 19 \times 10^{18}$. Hence the side of a cube which, on an average, would contain one molecule would be $N^{-1/3} = 37$ tenth-metres." [historical claim] G: no input and no formula is printed; $N^{-1/3} = 37.47$; **$N$ from eq. (7) with the printed $s$ and $l$ of hydrogen is $6.9 \times 10^{18}$, and $19 \times 10^{18}$ is 2.74 times that** [units.py §7]. **The chapter states plainly that it cannot rederive $19 \times 10^{18}$ from the print.**

**(23.249)** S: The sentence on the ray (PRINTED, IMG p. 300). The hydrogen ray F, "4,861 tenth-metres, or about ten times the mean path of a molecule of carbonic oxide": $4861/482 = 10.09$. [comparison by this book]

**(23.250)** S: Eq. (1) and the structure of the diffusion coefficient. Eq. (1) gives $D_{12}$ proportional to $(V/N)\sqrt{1/w_1 + 1/w_2}/\sigma_{12}^2$; the chapter proves the dependence in the smallest case (the scale $D \sim l\,\bar c$, the path $\propto 1/(N s^2)$, the speed $\propto 1/\sqrt{w}$ at one temperature and the reduced mass for a pair). [derivation of the form] G: **the print gives no derivation of the numerical constant** $1/(2\sqrt{6\pi})$; the chapter does not supply one.

**(23.251)** S: Eq. (6) (PRINTED; RECOMPUTED [units.py §7]). $D_{12} = \tfrac12(\mu_1/\rho_1 + \mu_2/\rho_2)$; with eq. (1) and (5) it differs by 5, 26 and 4 per cent for H-O, H-CO$_2$ and O-CO$_2$: not an identity. [derivation] G: the paper says "so that the following relation exists".

**(23.252)** S: The credit (PRINTED, IMG p. 300). "Prof. Loschmidt himself, in his paper "Zur Grösse der Luftmoleclile" (Acad. Vienna, Oct. 12, 1865), was the first to make this attempt. Independently of him and of each other, Mr. G. J. Stoney (Phil. Mag. Aug. 1868), and Sir W. Thomson (Nature, March 31, 1870), have made similar calculations. We shall follow the track of Prof. Loschmidt." [historical claim] G: the "attempt" is to inquire into the actual size of the molecules; **no one is credited with a number per volume**; no volume or page is given for Stoney.

**(23.253)** S: The use of the data (PRINTED, IMG p. 298). Maxwell does not follow Loschmidt's formula by which $D$ varies as the inverse of the geometric mean of the atomic weights: "I am unable to see any ground for this hypothesis in the kinetic theory, which in fact leads to a different result, involving the diameters of the molecules, as well as their masses". [historical claim]

**(23.254)** S: The comparison with the modern values [units.py §8b]. Maxwell's $N$ is 0.707 of the modern $n_0$ ($2.687 \times 10^{19}$ per cm$^3$); his diameters 5.8 to 9.3 tenth-metres are 1.59 to 2.55 times the 3.65 of the ICAO table. [comparison by this book; SEC]

**Reserved numbers:** (23.255) to (23.300) except the fixed (23.241) to (23.254). **Consequence.** The episode ends with the credit sentence and hands to the discourse, five weeks later, which prints the same number and calls it conjectural.

## Episode 23.6. Bradford, Monday 22 September 1873: "Molecules"

**Situation.** The meeting of the British Association at Bradford opened on Wednesday 17 September 1873; "On Monday Evening, September 22, at 8.30 p.m., in St. George's Hall, Prof. Clerk Maxwell, F.R.S., delivered a Discourse on 'Molecules'" (Report of 1873, p. lxix; OCR; CC BY-NC: text only). *Nature* 8 pp. 437 to 441, issue of Thursday 25 September 1873. **The first sentence picks up the credit sentence of 23.5.**

**(23.301)** S: The dates (RECOMPUTED [units.py §1]). 34 days from 14 August to 17 September; 5 days from the opening to the discourse; 42 days from 14 August to the issue of 25 September; the discourse is 2902 days after 12 October 1865. [comparison by this book] G: the day of the discourse is OCR only (CC BY-NC scan).

**(23.302)** S: The footnote (PRINTED, IMG p. 437). "Lecture delivered before the British Association at Bradford, by Prof. Clerk-Maxwell, F.R.S." [historical claim] G: the printed footnote gives no day.

**(23.303)** S: The three ranks (PRINTED, IMG pp. 438 to 440). The discourse sorts the numbers in three ranks; those of the third rank (the mass, the diameter, the number) "are, I need not tell you, to be regarded as at present conjectural". [historical claim]

**(23.304)** S: The relation attributed to Loschmidt (PRINTED, IMG pp. 439 to 440). "Now Loschmidt has deduced from the dynamical theory the following remarkable proportion:—As the volume of a gas is to the combined volume of all the molecules contained in it, so is the mean path of a molecule to one-eighth of the diameter of a molecule." That is $1/\varepsilon = l/(s/8)$, (23.9). [historical claim] G: the paper of August has the factor $6\sqrt2$; the discourse keeps the eighth.

**(23.305)** S: The credit (PRINTED, IMG p. 440). "In this way Loschmidt, in 1865, made the first estimate of the diameter of a molecule. Independently of him and of each other, Mr. Stoney in 1868, and Sir W. Thomson in 1870, published results of a similar kind, those of Thomson being deduced not only in this way, but from considerations derived from the thickness of soap bubbles, and from the electric properties of metals." [historical claim]

**(23.306)** S: The number (PRINTED, IMG p. 440). "In a cubic centimetre of any gas at standard pressure and temperature there are about nineteen million million million molecules." [historical claim] G: the table "which I have calculated from Loschmidt's data" is the only attribution on the page.

**(23.307)** S: The Table of Molecular Data (PRINTED, IMG p. 441; RECOMPUTED [units.py §7]). The speed column: $1859/\sqrt w$ m/s (465 for oxygen; the writer reads the heading of the column on the page and uses the print's words); mean paths 965, 560, 482, 379 tenth-metres; diameters 5.8, 7.6, 8.3, 9.3; masses $46\,w$ twenty-fifth grammes (736 for oxygen). [derivation]

**(23.308)** S: The priority claim for chapter 24 (PRINTED, IMG p. 438). "The proof of this dynamical theorem, in which I claim the priority, has recently been greatly developed and improved by Dr. Ludwig Boltzmann." The next sentence: "The most important consequence which flows from it is that a cubic centimetre of every gas at standard temperature and pressure contains the same number of molecules." [historical claim] **By dates only; this chapter states no result of chapter 24.**

**(23.309)** S: The later forms of the credit. The *Encyclopaedia Britannica*, ninth edition, vol. 3 (1875), "Atom": "The first numerical estimate of the diameter of a molecule was that made by Loschmidt in 1865 from the mean path and the molecular volume" (SEC/OCR; page not fixed); Garnett in the *Life* (1882) p. 569: "The actual dimensions of molecules were first estimated by Loschmidt in 1865, then by Stoney in 1868, and by Thomson in 1870." [historical claim] G: Wikisource transcription for the Britannica.

**Reserved numbers:** (23.310) to (23.360) except the fixed (23.301) to (23.309). **Consequence.** The episode ends with Maxwell's table and hands to the table of the five numbers.

## Episode 23.7. Five numbers

**Situation.** An episode of reading: the numbers per volume of gas that the prints of 1865 to 1873 give, set side by side with their pages. **The first sentence picks up the table of 23.6.**

**(23.361)** S: The five numbers [units.py §8]. Per cm$^3$: the abstract of 12 October 1865, $8.66 \times 10^{17}$; Stoney, 14 July 1868, $10^{21}$ ("not fewer than something like"); Thomson, 31 March 1870, not greater than $6 \times 10^{21}$; Maxwell, 14 August 1873, $1.9 \times 10^{19}$; and the paper of 1865 prints none. [historical claim]

**(23.362)** S: The ratios [units.py §8]. Stoney / abstract = 1155; Maxwell / abstract = 21.9; Stoney / Maxwell = 52.6; Thomson's bound / Maxwell = 316. [comparison by this book]

**(23.363)** S: The modern value [units.py §0, §8]. $n_0 = 2.68678 \times 10^{19}$ per cm$^3$ (SEC): 31.0 times the abstract, 1.41 times Maxwell's number, 0.0269 of Stoney's; Thomson's bound is 223 times it. It lies above Maxwell's and below Stoney's. [comparison by this book] G: **a modern value is never used to correct a print.**

**(23.364)** S: Who credits whom (PRINTED). Maxwell credits Loschmidt with the diameter and no one with a number per volume; Loschmidt names Maxwell and O. E. Meyer; Stoney names Maxwell and Clausius; Thomson names none of the three; Garnett (1882) and the *Handbuch der Physik* III/1 (1896) keep the order of Maxwell's sentence (the Handbuch gives Loschmidt "das zuerst ... aufgefundene überraschende Resultat" of the absolute size, and a number of about 21 Trillionen per cm$^3$ in its text). [historical claim] G: the Handbuch page is OCR of a search result.

**(23.365)** S: Whether to print the table of 115 specific volumes. The chapter prints the five rows that the text uses (water, N$_2$O, NO$_2$, NH$_3$ and the rule for air); the full table (pp. 408 to 413 of a Google scan) is not printed (decision for the user, recorded). [historical claim]

**Reserved numbers:** (23.366) to (23.420) except the fixed (23.361) to (23.365). **Consequence.** The episode hands to Boltzmann's speeches: the number gets a name 26 years after the abstract.

## Episode 23.8. Boltzmann, 1895 and 1899: the name

**Situation.** Loschmidt dies on Monday 8 July 1895 (74 years and 115 days old); Boltzmann speaks on Tuesday 29 October 1895 (113 days later) in the chemisch-physikalische Gesellschaft, on Stefan on Sunday 8 December 1895 (40 days later) and at the unveiling of the monument on Sunday 5 November 1899 (*Populäre Schriften* pp. 228 to 245). **The first sentence picks up the table of 23.7.**

**(23.421)** S: The dates (RECOMPUTED [units.py §1]). 113, 40 and 44 days as above; the Munich address (Friday 22 September 1899) is 44 days before the second speech. [comparison by this book]

**(23.422)** S: The first speech (PRINTED, IMG p. 229; type R). "Nur eines ist ihnen allen gemein, dass sie durchwegs auf die zuerst von Loschmidt gefundene Zahl führen". [historical claim]

**(23.423)** S: The name (PRINTED, IMG p. 243; type R). In the second speech: "welche wir die Loschmidtsche Zahl nennen wollen, da Loschmidt der erste war, dem es gelang, diese Konstante zu berechnen"; "... rund gleich 100 Trillionen. Dies ist also die Loschmidtsche Zahl". [historical claim] G: **the name is in the second speech of 5 November 1899, not in that of 29 October 1895**; the year 1899 is not printed on p. 240 and rests on the monuments page of the University of Vienna (SEC) and on "Naturforschertage in München ... etwa vor einem Monate".

**(23.424)** S: The number of the name (RECOMPUTED [units.py §8]). $10^{20}$ per cm$^3$ is 115.5 times the abstract of 1865 and 3.72 times the modern value. [comparison by this book]

**(23.425)** S: p. 245 (PRINTED, type R). "Nachdem schon Lothar Meyer und Stoney später auf ähnlichem Wege wie Loschmidt eine ähnliche Zahl gefunden hatten, veröffentlichte Lord Kelvin, ohne damals die Arbeit Loschmidts zu kennen, seine berühmte Arbeit über die Größe der Moleküle". [historical claim] G: no paper of Lothar Meyer with a number per volume was found; Kelvin's later acknowledgement was not reached.

**(23.426)** S: The letter (PRINTED, IMG p. 100 (leaf 110); type R, one direction). In Boltzmann's speech on Stefan, in his translation: "Ich bin sehr erfreut über die ausgezeichneten Arbeiten Ihrer Schüler; in England wurde bisher der Unterricht in der Experimentalphysik sehr vernachlässigt. Sir William Thomson hat in dieser Beziehung noch das meiste getan, aber Sie sind uns mit gutem Beispiele vorangegangen." [historical claim] G: **the letter has no date on the page** (1866 to 1879 by inference: the printed limits of Maxwell's life and Thomson's knighthood); the original is not located; no letter of Loschmidt to Maxwell and no reply was found; Boltzmann's p. 102 says that neither Stefan nor Loschmidt entered close personal relations with foreign scholars.

**(23.427)** S: The sentence on the sketch (PRINTED, OCR p. 232; type R). Loschmidt drew the sketch of the apparatus for Boltzmann "auf die Rückseite einer Zehnguldennote". [historical claim] G: OCR only; undated.

**(23.428)** S: The hand-over to chapter 24. The last paragraph states that Maxwell's discourse of Monday 22 September 1873 claims the priority for the equal mean energy of molecules of different mass and names Boltzmann (23.308), and stops. [historical claim]

**Reserved numbers:** (23.429) to (23.480) except the fixed (23.421) to (23.428).

# Part 3. Joins

| From | To | What the first sentence of the second picks up |
|---|---|---|
| 22.9 (end of chapter 22) | 23.1 | Steps back 431 days to 12 October 1865; one sentence that the paper of 1866 does not name Loschmidt; no result of 22.8 or 22.9 is carried over |
| 23.1 | 23.2 | The 866 Billionen of the abstract; the next print that gives a number per volume is 1006 days later and does not name Loschmidt |
| 23.2 | 23.3 | Stoney's unit-eighteen; Thomson 625 days later names neither |
| 23.3 | 23.4 | Three weeks before Thomson's note, Loschmidt's part I; it prints no number |
| 23.4 | 23.5 | The private sentence of 19 October 1872 and the tables that Maxwell takes 299 days later |
| 23.5 | 23.6 | The credit sentence of 14 August; the discourse five weeks later |
| 23.6 | 23.7 | Maxwell's Table of Molecular Data |
| 23.7 | 23.8 | The table of five numbers; the name is given 26 years after the abstract |
| 23.8 | chapter 24 | By dates only: the discourse of 22 September 1873 claims the priority for the equal mean energy |

# Part 4. Decisions applied, corrections to the plan, doubts

- **D1 to D13 of `CH23-PLAN.md` section 4.2 apply.** The chair of Loschmidt is not stated (D1); the Stefan portrait is the Commons file of the Almanach 1893 photograph, second choice the Schoenbauer engraving (D2); no portrait of Stoney (D3); the gaps stay visible (D4); words (D5); order of the episodes (D6); the 866 Billionen reconstruction labelled H (D7); the letter of Maxwell with its five limits (D8); Loschmidt's life from Hann (D9); Boltzmann p. 245 type R (D10); images (D11); visitor-tie line replaced (D12); *Theory of Heat* third edition (D13).
- **Decisions of the frame agent (reversible).** (F1) No separate `ch23_modern_values.py`: the modern values are in `units.py` §0 and §8, each from one cited source, and `BRIEF.md` says so. (F2) The chapter writes $L_t$ for Loschmidt's tube length $H$, to keep $H$ free (Maxwell's hydrogen label "H" is a gas, not a length). (F3) The modern diameter is computed from the mean path of the table of chapter 22 and $n = p/(k_BT)$; it is labelled SEC and compared only. (F4) The derivation of the numerical constant of eq. (1) is not supplied (named gap). (F5) The chapter prints Loschmidt's three numbers per volume as one [reconstruction by this book] block, not as three results.
- **Corrections to the plan found while writing the frame.** (a) The plan's 23.7 says the modern value "lies between Maxwell's and Stoney's": it does; it is 1.41 times Maxwell's and 0.0269 of Stoney's (Stoney's is 37.2 times the modern). (b) The plan counted the cube-cell value as the first of "0.87, 1.03, 1.82": 0.87 is $8.66 \times 10^{14}$, the abstract's own number.
- **Doubts.** The equations of Maxwell's paper (eqs. 1 to 10) are named here from the step 6 reports and scripts; the episode writer reads the page image of each before it prints the form. The "mean of the viscosity pair" reading of Stoney's footnote (7.325) is a reading of the report's script; read p. 138 again. The Handbuch number (21 Trillionen) is OCR of a search result.
