<!-- CH20-FRAME.md. Frame of chapter 20 (stage W1a). Written 2026-12-14 by the frame agent. -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: CH20-PLAN.md (all of it); ch20/BRIEF.md (all); LEDGER.md lines 25182 to 25196 (the marks of the S6c agent); the step 6 reports .ignore/step6/ch20/ch20-motion.md, ch20-path.md (head, page maps, source 2 of pp. 217 to 264), ch20-forerunners.md (part) and LIVES.md lines 4470 to 4594 (A1 to A6); code/ch20/ch20_copy_step6.py (the dates and the arithmetic that it asserts); ch19/CH19-FRAME.md (form); ch19/chapter19.md (the end of 19.10, the join). Not read again in this stage: EVIDENCE.md Part 24 (only through the plan and the reports), the page images (no image was opened in this stage). -->
<!-- code: code/ch20/units.py (prints PASS; 266 checks) and code/ch20/ch20_modern_values.py (prints PASS). Every number of this file that is not a printed number of a source comes from one of the two scripts (the 'parts in 100,000', the speed change bound and the years are asserted in units.py §3 and §1); the section is named in brackets, e.g. [units.py §4]. units.py sections: §0 constants and unit identities; §1 dates, weekdays, day counts (42 weekdays, 48 day counts, 17 Friday session dates); §2 Clausius 1857, the pressure (R1, SymPy); §3 Clausius 1857, the speeds (R2); §4 Clausius 1857, K/H (R3); §5 Clausius 1858 (R7, R6, the factor 3/4 in layer 2, the example); §6 Krönig 1856; §7 Joule 1848; §8 Herapath 1821; §9 Waterston 1845 (print of 1892); §10 printed speeds beside each other. ch20_modern_values.py: the speeds of hydrogen, nitrogen and oxygen at 273.15 K from one table of constants and one table of atomic weights (decision 4.1.10). -->
<!-- Reading of marks. PRINTED = a number or word printed in the source, with the page; IMG after it = read on the page image by a step 6 agent or by the S6c agent; OCR only = machine text only. A number is called PRINTED only when EVIDENCE.md Part 24 records it as read on the page image. Every other number is RECOMPUTED (computed here from printed inputs, in units.py), TEST (a comparison that uses an input that the print does not give; the input is named), COMPUTED BY THIS BOOK (a number that no source prints) or OCR only. A FLAG is a printed number that differs from the recomputed one by more than one unit of its last digit, or two printed readings that differ; it is a doubt, and the chapter states it and does not resolve it. -->
<!-- Words of Part 1. Part 1 is book text. It does not use the working-file words (the record, frame, agent, ledger, step, plan, brief, ledger ids, decision ids) and it does not use "tie" for a citation or a printed answer: a printed answer is a "printed exchange" or a "dispute". -->

# Part 1. Chapter head (book text)

## Chapter 20. The kind of motion we call heat

**Years.** 1738 to 1858, with the later prints of 1859 and 1892. The main dated documents are of Tuesday 23 May 1820 (Herapath's memoir, as the head of the print gives the date), Monday 1 September 1845, Thursday 11 December 1845 and Thursday 5 March 1846 (Waterston: written, received, read), Tuesday 3 October 1848 (Joule reads at Manchester), Friday 30 May 1856 (Krönig reads at Berlin, by the layout of a list), Monday 5 January 1857 (Clausius dates his paper at Zürich), Tuesday 22 September 1857 (Buijs-Ballot speaks at Bonn), the number of February 1858 (Buijs-Ballot's paper), Saturday 14 August 1858 (Clausius dates his second paper) and Saturday 18 September 1858 (Karlsruhe).[^200-1]

**Places.** Zürich (Clausius from 1855); Berlin (the Physical Society and Krönig's paper); Manchester (Joule's memoir); London (the Royal Society, where Herapath's memoir and Waterston's manuscript went); Bombay (Waterston as an instructor of naval cadets); Utrecht and Bonn (Buijs-Ballot); Karlsruhe (the meeting of German naturalists and physicians, 1858).[^200-1]

**Persons.**

- Core: Rudolf Clausius (the pressure of a gas by impacts, the speeds, the ratio K/H, the equal numbers of molecules, 1857; the sphere of action and the path length, 1858).
- Supporting: August Krönig (a paper of 1856 with the same model); John James Waterston (a manuscript of 1845, printed in 1892); John Herapath (a memoir of 1820 to 1821); James Prescott Joule (the speed of hydrogen, 1848); Christophorus Henricus Diedericus Buijs-Ballot (an objection, 1857 to 1858).[^200-2]
- Also with a document: William Siemens (one reported conversation, in a footnote of Clausius); Daniel Bernoulli (by reference to chapter 3); Rankine (named once by Clausius in 1857; his words on Herapath and Waterston come from chapter 19).
- Named only: Regnault (the density of air, no citation), Dulong (by chapter 12: the number 1,421), Davy, Davies Gilbert, Baden Powell, Lubbock (through secondary extracts), Vettin (named in the objection of Buijs-Ballot, p. 250).

### The question of the chapter

Chapter 19 ends with the last dated act of that chapter, a paper of Clausius of Monday 24 April 1865, and with the sentence that chapter 20 takes the gas. This chapter goes back in time from 1865 to the paper that Clausius dated at Zürich on Monday 5 January 1857, 3031 days before that paper of 1865 [units.py §1]. The question is: if heat is a motion of the molecules of a gas, what do the prints give for how fast they move and how far they go before they meet? The prints give four different things under that question. Clausius computes the pressure of a gas from impacts on a wall, a speed for each of three gases (461, 492 and 1844 metres per second at 0 degrees C), and the share of the heat that is the motion of translation (0,6315); he gives no measured speed to test against. In 1858 he gives the path length only as a ratio to the radius of a sphere of action, and for an assumed filling of one thousandth he gives 61 or 62 lengths of the lattice side, no value in metres. Krönig, Joule, Herapath and Waterston print the same picture or a part of it earlier, each with a different result. Buijs-Ballot objects. Nine episodes add one group of documents each:[^200-3]

- 20.1: the paper dated Zürich on Monday 5 January 1857: what its first page says of 1850 and of Krönig.
- 20.2: Bernoulli (1738, by reference to chapter 3) and Herapath (1820 to 1821): a lid held up by particles; heat as momentum.
- 20.3: Waterston: written on Monday 1 September 1845, read on Thursday 5 March 1846, printed in 1892.
- 20.4: Joule: read on Tuesday 3 October 1848; 6225 feet a second for hydrogen at 60 degrees F.
- 20.5: Krönig: read on Friday 30 May 1856, printed in the *Annalen* in 1856; the model with straight lines.
- 20.6: Clausius 1857: the pressure and the speeds.
- 20.7: Clausius 1857: what the heat of a gas is made of (K/H) and the equal numbers of molecules.
- 20.8: Buijs-Ballot: a letter and a friendly answer; the objection of smoke and of a smell crossing a room.
- 20.9: Clausius 1858: the sphere of action and the path length.

The chapter does not decide who was first. It writes what each print gives and the date of reading, of signature or of the dating. It does not write that Clausius "founded" a theory. It does not use "kinetic theory", "mean free path", "root mean square", "equipartition", "degrees of freedom", "ideal gas", "Maxwell distribution", "Boltzmann", "Avogadro number", "Loschmidt number", "entropy" or "kelvin" as a word of any of these prints; the prints say "Art der Bewegung", "Molecül", "lebendige Kraft", "Wirkungssphäre", "mittlere Weglänge" and "ideelles Gas". It hands on to chapters 22 and 23 (the path length and the number 61 or 62), to chapters 22, 28 and 38 (the specific heat of a gas and K/H) and to chapter 21 (no link is recorded between the paper of 1857 and the congress of 1860).[^200-4]

### Results that the chapter takes from outside

- **From chapter 3.** Bernoulli, *Hydrodynamica*, 1738, Sectio X: the particles that hold up a lid; the pressure is proportional to the square of the speed; no constant; the measure of heat is called arbitrary. **Chapter 20 cites and does not redo it.** Whether any of the later authors knew Sectio X is not decided: the prints of Krönig, Joule, Clausius and Waterston do not name Bernoulli (OCR only); Rankine in the *Manual* of 1859 and Rayleigh in 1892 name him.
- **From chapter 11 and chapter 12.** The ratio of the specific heats: 1,354 (Clément and Desormes), 1,3748 and 1,5 and 1,4254 (Laplace), 1,3492 (Poisson), and Dulong's 1,421 for air (chapter 12, 12.302). Clausius prints 1,421 "angenähert" in 1857 with no source.
- **From chapter 14.** Regnault's litre of air, 1,293187 g, so that one kilogram at one atmosphere and 0 degrees C takes 0,77328 m³; the densities of oxygen, nitrogen and hydrogen against air. The print of 1857 cites Regnault with no volume and no page. **Chapter 20 does not recompute Regnault.**
- **From chapter 15.** Joule's equivalent of heat and the table of units (15.303); the letter of September 1845 on the pressure of an elastic fluid (one line in 20.4).
- **From chapter 17.** Clausius 1850: heat "nicht ein Stoff sey, sondern in einer Bewegung der kleinsten Theile der Körper bestehe" (*Annalen* 79 pp. 369 to 370).
- **From chapter 18.** The absolute temperature T = a + t with a near 273 (Clausius 1854); 273,7 (Thomson); 272,5 (Rankine 1853); the exchange of Joule and Clausius of Monday 20 October and Sunday 16 November 1856 (27 days). One line only.
- **From chapter 19.** The join (the end of 19.10) and Rankine's two judgements (*Trans. RSE* 20 art. 57; *Manual* p. xxxi). **The paper of 1857 does not use** Hirn's 432, Table IV, the zero −274 °C, the closed cycle of art. 265 or Pambour's law; the chapter does not say that it does.

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (20.1) to (20.16) | The dates of the paper; the three sentences of the first page; 38, 76, 220, 158 to 188 days; 3031 days to the join | [historical claim] | 20.1 |
| (20.61) to (20.76) | Herapath: 23 or 24 May 1820; 302 days to 21 March 1821; heat as momentum; sqrt(8/11) = 0.85280 beside 579:679, 100:117, 6:7 | [historical claim]; [comparison by this book] | 20.2 |
| (20.121) to (20.142) | Waterston: 101, 84, 185 days; v²Δ³ = 3gn changed to 6gn; 2244 ft/s against 1591.2 ft/s (Clausius's 485 m/s); 2244/√2 = 1586.7; −448 against 491 | [historical claim]; [derivation with a numerical value]; [comparison by this book] | 20.3 |
| (20.181) to (20.206) | Joule: 12.309 and 395.938; 6225.70 and 6225.69 ft/s; 6054.75 at 32 F; 602,341 and 603,502 ft; 6230.99 against 6230.93; 1160/770 = 1.5065; 781.45/519 = 1.5057 against 1.5157; the table of p. 114 | [measured finding and derivation by the author]; [comparison by this book] | 20.4 |
| (20.241) to (20.262) | Krönig: P = m c (c/2x)(n/3); p = n m c²/(6v) and the print's n m c²/v (a factor 1/6 left out); with the impulse 2 m c, n m c²/(3v); c_w = 4 c_s; the dates 220 and 158 to 188 days | [derivation by the author, restated]; [comparison by this book]; [historical claim] | 20.5 |
| (20.301) to (20.326) | Clausius 1857, (1) to (6a) and (7), (8): the pressure p = n m u²/(3v); (3/2) p v = n m u²/2; 235130 against 235135,75; 461, 492, 1844 m/s; the modern speeds beside them | [derivation]; [derivation with a numerical value]; [comparison by this book] | 20.6 |
| (20.361) to (20.384) | Clausius 1857, (9) to (13): H = c p v/(c′ − c); K = (3/2) p v; K/H = (3/2)(c′/c − 1) = 0,6315 for 1,421; the table for other c′/c; the equal numbers of molecules | [derivation]; [assumption of the author, printed]; [comparison by this book] | 20.7 |
| (20.421) to (20.440) | Bonn, February 1858 and the days between (260, 132 to 159, 31); the objection in the print's words; K:H = 0,63 | [historical claim] | 20.8 |
| (20.481) to (20.508) | Clausius 1858: W = e^(−αx), α = πρ²/λ³; l′ = λ³/(πρ²); l = (3/4) l′ (proved here for equal speeds); l : ρ = λ³ : (4/3)πρ³; λ/ρ = 16,12; 83 λ; 61 or 62 λ; e^−1 = 0,3679 | [derivation]; [derivation with a numerical value]; [assumption of the author, printed] | 20.9 |

### Units and scales of the time

The chapter keeps each author's unit and prints the author's number first. A conversion is the book's own and is labelled [comparison by this book]. Clausius writes metres, kilograms and degrees Centigrade, with 273 as the distance of the zero from melting ice; Joule and Waterston write feet, pounds and grains and degrees Fahrenheit; Herapath writes degrees of a scale of 100 between freezing and boiling and puts his zero 579 of them below freezing. One modern table of constants and one modern table of atomic weights are used for the comparison of speeds only. [units.py §0]

| Quantity | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Foot | Joule 1848; Waterston 1845 | feet | 1 ft = 0.3048 m exactly [units.py §0]; the book's input |
| Speed of hydrogen | Joule 1848 p. 112 | 6225 ft/s at 60 F; 6055 ft/s at 32 F | 6225 ft/s = 1897.38 m/s; 6055 ft/s = 1845.56 m/s [units.py §0] |
| Speed of hydrogen | Clausius 1857 p. 377 | 1844 m/s at 0 °C | 1844 m/s = 6049.9 ft/s [units.py §0] |
| Speed of air | Waterston 1845 p. 29 | 2244 ft/s (with 6gn) | 2244 ft/s = 683.97 m/s; 2244/√2 = 1586.7 ft/s (with 3gn); 485 m/s = 1591.2 ft/s [units.py §0, §9] |
| Zero of temperature | Clausius 1857 pp. 357, 375, 376 | 273 as an assumption | none |
| Zero of temperature | Joule 1848 p. 112 | the numbers 519 (at 60 degrees) and 491 (at 32 degrees) are printed on p. 112 and the zero is 491 degrees below freezing (p. 113); the print does not name the scale | 491 × 5/9 = 272.78 on the scale of 100 [units.py §8]; 519 = 459 + 60 and 491 = 459 + 32 is the book's decomposition, not a printed sum |
| Zero of temperature | Waterston 1845 p. 11; 1851 p. 79 | −448 degrees F (p. 11); 491 degrees below (p. 79) | 32 − 480 = −448 [units.py §9] |
| Zero of temperature | Herapath 1821 | 579 degrees below freezing on a scale with 679 at boiling | 579 × 9/5 = 1042.2 on the scale of Fahrenheit's degree [units.py §8] |
| Weight and pressure | Joule 1848 p. 111 | 14.714 lb on a square inch; 14,831,712 grains on a square foot | 14.714 × 144 × 7000 = 14,831,712 [units.py §0] |
| Vis viva | Clausius 1857 p. 375 fn. 1 | "lebendige Kraft" is half the product of mass and square of speed | Krönig's vis viva is m c², Clausius's and Joule's is (1/2) m u²: a factor of 2 |
| Dates | | New Style. Weekdays and day counts are those of [units.py §1] | |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. An author's letter is shown once in the author's form with its page, then in the chapter's form.
2. **Three different letters for a speed.** Clausius 1857 writes u (the "mittlere Geschwindigkeit", p. 377, the speed that gives the same vis viva as the real speeds); Krönig writes c; Joule and Waterston write v. The chapter writes the author's letter in the episode of the author and u for the speed of a molecule in its own proofs.
3. **Two different lengths.** In 1858 ρ is the radius of the sphere of action (a limit distance, not the radius of a molecule), λ is the side of the cube of the lattice, l′ is the path length with all others at rest and l is the path length with all molecules moving: l = (3/4) l′. The chapter never writes one for another.
4. The decimal sign of Clausius and of Joule's German readers is the comma (0,6315); the chapter writes the comma when it quotes a German print and the point when it computes or quotes an English print.
5. The print's long s ("dafs", "weifs") is written "dass", "weiss"; this is said once, in 20.1.
6. Printed numbers are written as printed, with the page. A number that this book computes from printed inputs is labelled RECOMPUTED. A number that uses an input that the print does not give is labelled TEST.
7. Every calculation is printed with `<!-- code: code/ch20/units.py §n -->` beside the number, or with the name of the script that the episode adds.
8. The words "vis viva" and "lebendige Kraft" are used as the print uses them. Where two authors use them with a different factor, the chapter says so.

**Table of symbols.** "—" = the author has no symbol for it.

| Symbol | Meaning | Unit | Author's form (first use) |
|---|---|---|---|
| n, m, u, h, a, v, θ | number of molecules; mass of one; speed; distance of two walls; area of a wall; volume a h; angle of the path to the normal of the wall | —; kg; m/s; m; m²; m³; rad | n, m, u, h, a, v, θ (Clausius 1857 pp. 373 to 375) |
| p, T, q, g, ρ | pressure; absolute temperature from −273 °C; weight; gravity; specific weight of a gas (air = 1) | kg/m²; °C; kg; m/s²; — | p, T, q, g, ρ (Clausius 1857 pp. 375 to 377) |
| A, H, K | heat equivalent of work; the heat of the gas in units of work; the vis viva of translation | —; kgm; kgm | A, H, K (Clausius 1857 pp. 377 to 380) |
| c, c′, γ, γ′ | specific heats by weight at constant volume and at constant pressure; by volume | — | c, c′, γ, γ′ (Clausius 1857 pp. 377 to 380) |
| ρ, λ | radius of the sphere of action; side of the lattice cube | m (not given) | ρ, λ (Clausius 1858 pp. 246 to 250) |
| α, W, δ, x, N | probability of passing a layer of thickness 1 is e^(−α); probability of passing x; thickness of a thin layer; distance; number of molecules | —; —; m; m; — | α, W, δ, x, N (Clausius 1858 pp. 246 to 248) |
| l′, l, W₁ | path length with the others at rest; with all moving; W at x = l′ | m (not given) | l′, l, W₁ (Clausius 1858 pp. 249 to 251) |
| c, x, y, z, P, p | speed; edge lengths of the box; impulse on one wall; pressure | — | c, x, y, z, P, p (Krönig 1856 pp. 316 to 320) |
| m_w, m_s, c_w, c_s | mass and speed of a hydrogen atom (w) and of an oxygen atom (s) | — | w and s (Krönig p. 320: Wasserstoff, Sauerstoff) |
| t, Q | m c²; heat | — | t = m c² (Krönig p. 318); Q = n m c² (p. 320) |
| v, p, W (Joule) | speed; pressure; weight of a cubic foot of hydrogen | ft/s; grains on a square foot; grains | v, p, W (Joule 1848 pp. 111 to 112) |
| v, g, n, Δ³ | speed; gravity; the number of molecules that equal a small plane in weight (n = (2/g) A v, with A the impacts per second on the plane); the density, "number of molecules in a constant volume" | ft/s; ft/s²; —; per unit volume | v, g, n, Δ³ (Waterston pp. 12, 21): v²Δ³ = 3gn (p. 21), 6gn (p. 29) |
| momentum, "numeratom" | Herapath's words: heat is proportional to the momentum of a particle (p. 281); the numeratom is the number of particles | — | Herapath 1821 pp. 281, 346, 347 (no symbol) |

### Values that conflict

None is corrected silently. Each stays beside the number that conflicts with it, with its source. **61 or 62 λ**: Clausius 1858 prints "1000 ρ = 61 λ" on p. 250 and "62 λ" on p. 251; the quotient 1000/16,12 is 62,03 [units.py §5]. **235130 against 235135,75**: the constant of p. 376 against the product of the print's own inputs 3 × 9,80896 × 10333 × 0,7733 = 235135,75; the unrounded 1/1,293187 in place of 0,7733 gives 235130,7 [units.py §3]; the root is 484,90 for 235130 and 484,91 for 235135,75. **1844 m/s** follows from the density 0,0692 (485/√0,0692 = 1843,69), not from 0,06926 (1842,9) [units.py §3]. **1,421** without a source (and 1,410 in the book of 1889 to 1891) against 1,354, 1,3748, 1,4254, 1,5 and 1,3492 [units.py §4]. **K/H** 0,6315 (Clausius p. 380) against 0,63 (Buijs-Ballot p. 252). The German print of 1857 has no section numbered 10 (the numbers run 9 on p. 364, then 11 on p. 367); the English print of 1857 has "10." at that place. **Krönig**: the print writes p = n m c²/v where the line before it gives n m c²/(6v); one reading has 1/3 [units.py §6]. **Joule**: 6225 (printed) against 6225,69 (recomputed); 6230,93 (printed) against 6230,99; 1,5157 (the abstract) against 781,45/519 = 1,5057; "about 6000" in later words [units.py §7]. **Herapath**: heat as momentum (Herapath) against vis viva (Rankine's reading); the memoir is dated 23 May 1820 in the print and 24 May 1820 by a later biographer. **Waterston**: 3gn (p. 21) against 6gn (p. 29); 2244 ft/s against 1591.2 ft/s (Clausius's 485 m/s; ratio 1.410, about √2); 2244/√2 = 1586.7 [units.py §9]; zero −448 (p. 11) against 491 (p. 79). **Buijs-Ballot**: "vor acht Jahren" against his own footnote of 1849 (nine years before 1858); the singular "Brief" in his print against the plural "Briefe" in the Bonn report. **Krönig's reading**: a date that the list of the Society gives once for a group of papers.

### Uncertainty: the method for each finding

| Finding | What the print gives | What this chapter adds | Label |
|---|---|---|---|
| The speeds 461, 492, 1844 m/s (Clausius 1857 p. 377) | no measured speed; no density; 235130 | the print's own inputs change the root by 1.2 parts in 100,000 (235135,75 against 235130); the speeds change by less than 0,03 m/s; the modern values at 273.15 K are 461.44, 493.16 and 1838.37 m/s; the printed numbers are 0.9990, 0.9976 and 1.0031 of them [units.py §3; ch20_modern_values.py] | [derivation with a numerical value]; [comparison by this book] |
| K/H = 0,6315 for c′/c = 1,421 | one number; the source of c′/c is not printed | for 1,3748, 1,354, 1,4254, 1,410, 1,5, 1,3492 the quotient is 0,5622, 0,5310, 0,6381, 0,6150, 0,7500, 0,5238; at c′/c = 5/3 it is 1 [units.py §4] | [derivation with a numerical value] |
| 6225 ft/s of hydrogen at 60 F (Joule 1848 p. 112) | the weight of a cubic foot (36.927 grains) and the pressure (14,831,712 grains) are printed and not cited | 6225,69 from the printed inputs; 6055 ft/s at 32 F is 1845,56 m/s, which is 1.0008 of Clausius's 1844 m/s [units.py §7, §10] | [measured finding] (of a density that the print does not cite) |
| 2244 ft/s of air at 0 °C (Waterston 1845 p. 29) | the factor 6gn on p. 29 against 3gn on p. 21 | 2244/√2 = 1586.7 ft/s against Clausius's 485 m/s for air (1591.2 ft/s): 0.28 per cent below [units.py §9] | [derivation with a numerical value] |
| "ganze Minuten" against "hunderte Male in einer einzigen Sekunde" (Buijs-Ballot 1858 p. 250) | no room size, no speed, no time | none: the objection is a statement, not a measurement | [historical claim] |
| 61 or 62 λ | the example is assumed ("in runder Zahl") | the quotient 62,035; 61 is 1.7 per cent below it; 62 is 0.06 per cent below it [units.py §5] | [derivation with a numerical value] |

### Notes of the chapter head

[^200-1]: The documents of the head. Clausius, *Annalen der Physik und Chemie* vol. 100 No. 3 pp. 353 to 380, dated "Zürich, den 5. Januar 1857" (the month of issue is not printed on the pages read), and vol. 105 No. 10 pp. 239 to 258, dated "Zürich den 14. August 1858" (the month, October, comes from the pattern of the volume and is to be tested). Krönig, *Annalen* 99 No. 10 pp. 315 to 322, signed "Berlin, im Juli 1856". Joule, *Memoirs of the Literary and Philosophical Society of Manchester*, 2nd series vol. 9 pp. 107 to 114 (read Tuesday 3 October 1848; the title page of the volume is of 1851). Herapath, *Annals of Philosophy* n.s. 1 pp. 273 to 293, 340 to 351 and 401 to 416 (1821). Waterston, *Philosophical Transactions* 183 A pp. 1 to 79 (1892), with the introduction of Lord Rayleigh. Buijs-Ballot, *Annalen* 103 No. 2 pp. 240 to 259 (February 1858). Type D for these prints; type R for the later books (the *Abhandlungen* of 1867, the book of 1889 to 1891); type H for a biographer's reading. The title of each paper is read on the page image before an episode prints it.

[^200-2]: The lives rest on secondary sources. Krönig: born Friday 20 September 1822 at Schildesche, died Thursday 5 June 1879. Herapath: born Sunday 30 May 1790 at Bristol, died Monday 24 February 1868. Buijs-Ballot: born Friday 10 October 1817 at Kloetinge, died Monday 3 February 1890; he writes "Buijs-Ballot" in his own print and Clausius writes it so in 1858; the Bonn report and the reprint of 1867 write "Buys-Ballot". Waterston: born 1811 at Edinburgh, died Monday 18 June 1883; the manner of his death is told in two ways. A citation is not a relation. A use of work is not a relation. A printed note that answers another person is a printed exchange or a dispute. No letter, visit or joint act is documented between Clausius and Krönig, Waterston, Herapath or Joule. One exception is a letter of Buijs-Ballot to Clausius and Clausius's friendly answer, known only from Buijs-Ballot's own printed statement; the letters are not found.

[^200-3]: The episodes follow the dates of the work from 1738 to 1856, then the paper of 1857 in two parts, then the exchange of 1857 to 1858. Episode 20.1 comes first because chapter 19 ends with that paper.

[^200-4]: The days in the head are computed in [units.py §1]: 5 January 1857 to 24 April 1865 is 3031 days; 14 August 1858 to 24 April 1865 is 2445 days; 22 September 1859 to 24 April 1865 is 2041 days.

### Numbering of the chapter

- Equations: `\tag{20.k}`. Each episode has a fixed block of 60 numbers. A number of this file is fixed and is not moved. A writer who needs more takes a reserved number of the block, or a letter after a fixed number, for example (20.62a). Blocks do not overlap. **At least 30 numbers are left free in every block: the episodes of chapters 18 and 19 each needed 7 to 20 more.**
- The numbers of equations printed in a source (for example Clausius's (1) to (13) of 1857 and (1) to (10) of 1858) are the source's own and are independent of the numbers (20.k).
- Notes: `[^20k-n]` in episode 20.k (k = 1 to 9), so `[^201-1]` is note 1 of episode 20.1; `[^200-n]` in the chapter head. Results of chapters 1 to 19 are cited as (n.k).
- Episode files: `ch20/ep201.md` to `ch20/ep209.md`; scripts `code/ch20/ep20k_*.py`.

| Episode | Place, years | Order | Block | Fixed in this file |
|---|---|---|---|---|
| 20.1 | Zürich, 1850 to 1857 | 1 | (20.1) to (20.60) | (20.1) to (20.16) |
| 20.2 | London, Bristol, 1738 to 1821 | 2 | (20.61) to (20.120) | (20.61) to (20.76) |
| 20.3 | Bombay, London, 1845 to 1892 | 3 | (20.121) to (20.180) | (20.121) to (20.142) |
| 20.4 | Manchester, 1848 to 1857 | 4 | (20.181) to (20.240) | (20.181) to (20.206) |
| 20.5 | Berlin, 1856 to 1859 | 5 | (20.241) to (20.300) | (20.241) to (20.262) |
| 20.6 | Zürich, 1857 | 6 | (20.301) to (20.360) | (20.301) to (20.326) |
| 20.7 | Zürich, 1857 | 7 | (20.361) to (20.420) | (20.361) to (20.384) |
| 20.8 | Bonn, Utrecht, 1857 to 1858 | 8 | (20.421) to (20.480) | (20.421) to (20.440) |
| 20.9 | Zürich, Karlsruhe, 1858 to 1891 | 9 | (20.481) to (20.540) | (20.481) to (20.508) |

# Part 2. Equation blocks and situations by episode (frame for the episode writers)

Form of a block. S = statement with its status label. O = the original form with page (reading label). C = chapter symbols. D = data with source. G = gaps and flags. `[units.py §n]` = the section of `code/ch20/units.py` that checks the numbers (§0 constants and unit identities; §1 dates, weekdays, day counts; §2 Clausius 1857 pressure; §3 Clausius 1857 speeds; §4 Clausius 1857 K/H; §5 Clausius 1858; §6 Krönig; §7 Joule; §8 Herapath; §9 Waterston; §10 printed speeds beside each other). `[modern]` = `code/ch20/ch20_modern_values.py`. Each fixed line says PRINTED, RECOMPUTED, TEST or OCR only for each number. A number is PRINTED only if the evidence records it as read on the page image (IMG); a number that the evidence has from machine text only is OCR only. A writer may add reserved numbers and may not move a fixed number. A writer does not copy an inference of step 6 whose input is not printed. A writer reads the page image of every German or English quotation letter by letter before the episode prints it, and writes "dass" and "weiss" for the print's long s (once, in 20.1). The leaf rules, as the step 6 reports give them: Clausius 1857, *Annalen* 100 No. 3, leaf = page − 353; Clausius 1858, *Annalen* 105 No. 10, leaf = page − 161; Buijs-Ballot, *Annalen* 103 No. 2, leaf = page − 177; Krönig, *Annalen* 99 No. 10, leaf = page − 177 (a writer tests one leaf); Joule, *Memoirs* vol. 9, leaf = page + 14 (leaf 121 = p. 107); Herapath, *Annals of Philosophy* n.s. 1, leaf = page + 24 for pp. 273 to 294 and page + 26 for pp. 340 to 416; Waterston, *Phil. Trans.* 183 A, leaf = page + 28 (Plate 1 is leaf 109); *Fortschritte der Physik* XI, leaf 18 = p. XIII (leaf 20 holds the report on Hirn); the Berlin notice for 1858 (`diefortschritte66gesegoog`), page = leaf − 55. Licence: the congress report of Bonn (`amtlicherbericht33gese`) and the volumes of the *Phil. Mag.* 14, 16 and 17 are CC BY-NC: text only, no image. `sim_*` scans of 19th-century prints are public domain by age.

## Episode 20.1. The paper dated Zürich, 5 January 1857

**Situation.** Clausius dates his paper "Zürich, den 5. Januar 1857", a Monday (the page of the date line is not given by the evidence read for this file; the writer reads the end of the paper, leaf 27 = p. 380). It is *Annalen* 100 No. 3 pp. 353 to 380, 28 pages; the print gives no month. The first page says that Clausius had formed a view of the kind of motion of heat before he wrote the paper of 1850, that he left it out of his earlier papers on purpose and that he delayed a special paper; it says that the paper of 1850 "voraussetzt, dass die Wärme eine Bewegung sey". It names Krönig: "Ich bin weit davon entfernt, Krönig gegenüber, welcher auf diese Ansichten eben so selbstständig wie ich gekommen ist, und sie vor mir veröffentlicht hat, irgend ein Prioritätsrecht zu beanspruchen" (pp. 353 to 354; read by the S6c agent on the page image). Footnote 1 of p. 354 says, by a report of William Siemens in one undated conversation at Berlin ("schon vor längerer Zeit"), that Joule had stated similar ideas in the Manchester papers, and that Clausius had not obtained the memoir. **The first sentence of the episode does not repeat the last sentence of chapter 19** ("Chapter 20 takes the gas: it reads the paper of Clausius of 1857 on the kind of motion that heat is"); it picks up the opening of the print: "Schon bevor ich meine erste, im Jahre 1850 veröffentlichte Abhandlung über die Wärme schrieb ...". The chapter goes back from Monday 24 April 1865 to Monday 5 January 1857, 3031 days (D1 of Part 4.1 and Part 3 join 0).

**(20.1)** S: The date (PRINTED, IMG). "Zürich, den 5. Januar 1857." Monday [units.py §1]. [historical claim] G: the page of the date line is not in the evidence read here.

**(20.2)** S: The paper (PRINTED, IMG, all pages). Annalen 100 No. 3 pp. 353 to 380; 28 pages; the month is not printed on the pages read. [historical claim] G: the day of issue is not printed; the English print is Aug. 1857 (20.6).

**(20.3)** S: The first sentence of the print and the sentence on the paper of 1850 (PRINTED, IMG, p. 353). "Schon bevor ich meine erste, im Jahre 1850 veröffentlichte Abhandlung über die Wärme schrieb ..."; the paper of 1850 "voraussetzt, dass die Wärme eine Bewegung sey". [historical claim] G: the writer copies the whole sentence letter by letter. The sentence of chapter 17 (Annalen 79 pp. 369 to 370: heat "nicht ein Stoff sey, sondern in einer Bewegung der kleinsten Theile der Körper bestehe") is cited, not redone.

**(20.4)** S: The sentence on Krönig (PRINTED, IMG, pp. 353 to 354). The words of Situation above. [historical claim] G: the sentence says what Clausius gives Krönig; it does not say what Clausius knew of Krönig's reading of 30 May 1856. No document of 1850 to 1856 shows what Clausius knew (D11: not decided). The sentence is a judgement in print in one direction, not a relation.

**(20.5)** S: Footnote 1 of p. 354 (PRINTED, IMG). Siemens told Clausius "schon vor längerer Zeit" that Joule had stated similar ideas; Clausius had not obtained the Manchester memoir. [historical claim] G: the day of the conversation is not printed; the footnote is not a relation of Clausius with Joule (D17: "Clausius wrote after reading Joule" is not supported). The writer copies the footnote letter by letter and reads its wish about Joule's paper.

**(20.6)** S: The outline of the paper (PRINTED, IMG, pp. 355 to 380). The motions of the parts (section 2 starts "Krönig nimmt an ..."; section 3 "Bewegungen der Bestandtheile"), the three states, evaporation, the combining volumes, the pressure (pp. 373 to 375), the speeds (pp. 376 to 377), K/H (pp. 377 to 380). The averaging of collisions is said on p. 356. [historical claim] G: the section numbers are those of the print as read; the writer checks them. **The German print has no section numbered 10** (9 on p. 364, then 11 on p. 367; the image of p. 365 has no number before "Neben der inneren Arbeit ..."); the English print has "10." there.

**(20.7)** S: The days around the paper (RECOMPUTED). Monday 5 January to Thursday 12 February 1857 (the popular lecture, REC): 38 days. Monday 5 January to Sunday 22 March 1857 (the report on Hirn, chapter 19): 76 days. Monday 5 January to Friday 20 March 1857 (Krönig's second reading, lives A2): 74 days. [historical claim] `[units.py §1]` G: the text of the lecture is not read; nothing says that it repeats the paper.

**(20.8)** S: The days from Krönig (RECOMPUTED). Friday 30 May 1856 to Monday 5 January 1857: 220 days. From the signature "Berlin, im Juli 1856" (Tuesday 1 July to Thursday 31 July 1856) to 5 January 1857: 188 to 158 days. [historical claim] `[units.py §1]` G: the reading date is placed by the layout of a list (label H, 20.5).

**(20.9)** S: The join (RECOMPUTED). Monday 5 January 1857 to Monday 24 April 1865: 3031 days. Saturday 14 August 1858 to Monday 24 April 1865: 2445 days. Thursday 22 September 1859 (the preface of the *Manual*) to 24 April 1865: 2041 days. [historical claim] `[units.py §1]`

**(20.10)** S: What the paper uses (PRINTED, IMG). Rankine is named once (p. 357). The absolute temperature counted from −273 °C is on p. 357 and the number 273 is an assumption of the author on pp. 357, 375 and 376. **The paper does not use Hirn's 432, Table IV, −274 °C, the closed cycle of art. 265 or Pambour's law (0 hits; mark 5 of the S6c agent).** [historical claim] G: the episode does not say that it does.

**(20.11)** S: The print's words (PRINTED, IMG; OCR 0 hits for the others). "Art der Bewegung", "Molecül", "Bestandtheile", "fortschreitende Bewegung", "lebendige Kraft", "ideelles Gas" (pp. 359, 365, 371, 379). "Kinetic theory" is not a word of the print (D19). [historical claim]

**(20.12)** S: What the paper does not name (OCR, 0 hits). Bernoulli, Herapath, Waterston, Avogadro, Ampère, Gerhardt. [historical claim] G: 0 hits in OCR is not a proof of absence on the image; the writer says "not found in the machine text".

**(20.13)** S: The long s. The print writes "dafs" and "weifs"; the chapter writes "dass" and "weiss" and says so once. [definition]

**(20.14)** S: The three statements side by side (D9). Clausius 1857 p. 353 (above); the yearbook for 1857 (Fortschritte XIII p. 283, OCR): the priority of Herapath and Joule "dem Verdienst der deutschen Physiker in keiner Weise Abbruch"; Rayleigh 1892: "the priority in a wider view rests with Clausius". The dates: Herapath 1821 (print), Waterston written 1 September 1845, Joule read 3 October 1848, Krönig read 30 May 1856, Clausius dated 5 January 1857. [historical claim] G: the only claim is "first in what I read". The episode gives the dates and does not choose.

**(20.15)** S: Clausius's Zürich from 1855 (OCR, LIVES.md line 43). Called to Zürich on Wednesday 29 August 1855; the letter to the Phil. Mag. of Thursday 20 March 1856 follows 204 days later (chapter 18). [historical claim] `[units.py §1]`

**(20.16)** S: The question of the chapter in one line. The paper gives a pressure, three speeds and a share of the heat; it gives no measured speed. [historical claim]

**Reserved numbers:** (20.17) to (20.60). **Consequence.** The chapter starts at a paper that gives its own date and its own account of what came before it, and at a sentence that gives Krönig what Krönig did and does not say what Clausius knew.

## Episode 20.2. A lid held by particles: Bernoulli 1738 and Herapath 1820 to 1821

**Situation.** Bernoulli's *Hydrodynamica* (1738), Sectio X, is in chapter 3 (`3:L-N3-1` to 8; Sectio X pp. 200 to 243): particles that hold up a lid; the pressure is proportional to the square of their speed; no constant, no one third; the measure of heat is called "arbitraria". The episode cites it and does not redo it. Herapath's memoir is dated Tuesday 23 May 1820 in the print (IMG) and Wednesday 24 May 1820 by a later biographer (Brush, SEC); the print calls its history "upwards of nine months" before the withdrawal from the Royal Society; the paper is printed in the *Annals of Philosophy* n.s. 1 (1821) pp. 273 to 293, 340 to 351 and 401 to 416. Herapath writes heat as proportional to the momentum of a particle (p. 281); he writes the elasticity of a gas in words (Prop. VIII) with no symbol, no constant and no speed number. The episode does not say that Davy refused to print it (D15: not decided) and does not say that Herapath "began" the theory (D14).

**(20.61)** S: Bernoulli by reference. The pressure of the lid is proportional to the square of the speed of the particles; no constant; Sectio X pp. 200 to 243 (leaf = page + 10; the scan was not opened in step 6). [historical claim] G: whether Herapath, Joule, Krönig, Clausius or Waterston knew Sectio X is not decided; Rankine's *Manual* (1859) and Rayleigh (1892) name Bernoulli.

**(20.62)** S: The print of Herapath (PRINTED, IMG for 7 pages). Annals of Philosophy n.s. 1 pp. 273 to 293, 340 to 351, 401 to 416 (1821). [historical claim] G: pp. 274 to 277, 279 to 280, 282 to 292, 340 to 342, 344 to 345, 348 to 351 and 401 to 416 were not read on the image.

**(20.63)** S: The date of the memoir (PRINTED, IMG, the head of the print). Tuesday 23 May 1820; Wednesday 24 May 1820 by Brush. [historical claim] `[units.py §1]` G: D6: the print's own date wins; both are given (D5).

**(20.64)** S: The withdrawal (PRINTED in outline). "Upwards of nine months" after the memoir; a letter dated Wednesday 21 March 1821: 302 days after Tuesday 23 May 1820. [historical claim] `[units.py §1]` G: 302 days is 9.9 months of 30.44 days; "upwards of nine months" holds. The writer reads which document the date of 21 March 1821 belongs to. The promised account "at the end of these papers" is not found.

**(20.65)** S: Heat (PRINTED, p. 281, IMG). Heat is "proportional to their individual momentum". [definition] G: Herapath's momentum against Rankine's vis viva (FLAG, 20.69).

**(20.66)** S: Proposition VIII (PRINTED, IMG). The elasticity of a gas in words; no symbol, no constant; no number for a speed (none in the OCR of the three parts or of vol. 2 of 1847). [definition]

**(20.67)** S: Prop. IX Cor. 3 (PRINTED, pp. 346 to 347, IMG; RECOMPUTED). √(8/11) = 0.85280 (printed 0.8528); 579:679 = 0.85272; 100:117 = 0.85470; 6:7 = 0.85714. [comparison by this book] `[units.py §8]` G: the page of the corollary is that of the evidence as read; the writer checks.

**(20.68)** S: The scale (RECOMPUTED, TEST). The 579 degrees below freezing and 679 at boiling are on a scale of 100 between freezing and boiling. 579 × 9/5 = 1042.2 on the scale of Fahrenheit's degree; Joule's 491 degrees F is 272.78 on the scale of 100. [comparison by this book] `[units.py §8]` G: the episode says that the numbers measure no speed and compares the zeros only.

**(20.69)** S: Rankine's reading (judgement in print, by reference to chapter 19). *Trans. RSE* 20 art. 57 (p. 575): "Mr HERAPATH and Mr WATERSTON" give one model with heat as vis viva; the *Manual* p. xxxi: "Messrs. Helmholtz and Waterston may be referred to as having aided that progress". [historical claim] G: FLAG: momentum (Herapath, p. 281) against vis viva (Rankine); art. 57 is not about Hirn.

**(20.70)** S: Joule 1848 names the hypothesis of Herapath (PRINTED, pp. 111 to 112, IMG). Use of work, not a relation; Herapath's side has no document. [historical claim] G: 20.4 prints the page.

**(20.71)** S: Days (RECOMPUTED). Tuesday 23 May 1820 to Monday 5 January 1857: 13376 days (36.62 years). Wednesday 21 March 1821 to Tuesday 3 October 1848: 10058 days. Wednesday 21 March 1821 to Monday 1 September 1845: 8930 days (24.45 years). [historical claim] `[units.py §1]`

**(20.72)** S: Davy (SEC). Davy became President of the Royal Society on Thursday 30 November 1820 (Brush). "Davy would not print it": not decided (the Society's records and the letters were not found). [historical claim]

**(20.73)** S: The life (SEC). Herapath: born Sunday 30 May 1790 at Bristol, died Monday 24 February 1868; a mathematician and an editor of a magazine; a letter after Maxwell's first paper in 1860 (fence: chapter 22). [historical claim] `[units.py §1]`

**(20.74)** S: What can be said (D14). "An early quantitative form, in momentum, withdrawn from the Royal Society and printed in 1821." "Began the theory" is not supported (Bernoulli is earlier; Joule 1848 and the yearbook of 1857 name Herapath). [historical claim]

**(20.75)** S: The portrait and images (D22). `File:John herapath.jpg` (PD-old-70; provenance weak); the seven page heads. The licence is read in W1b. [historical claim]

**(20.76)** S: The usual stories (D15). That Davy would not print Herapath's paper (20.72) and that Waterston's paper was rejected as nonsense (20.139) are both not decided: the Society's records and the referee reports were not found. [historical claim]

**Reserved numbers:** (20.77) to (20.120). **Consequence.** The chapter shows that a lid held up by particles was printed in 1738 as a proportion and in 1821 as a statement about momentum, and that neither has a number for a speed.

## Episode 20.3. A manuscript in the archives: Waterston, 1845 to 1892

**Situation.** Waterston writes his paper on Monday 1 September 1845; the Royal Society receives it on Thursday 11 December 1845 (101 days) and reads it on Thursday 5 March 1846 (84 days later; 185 days in all). It is printed in the *Philosophical Transactions* 183 A pp. 1 to 79 in 1892 (the sheet footer is dated Wednesday 23 March 1892, 16820 days or 46.05 years after the reading) with an introduction of Lord Rayleigh. The model is free, perfectly elastic molecules; Law III is on p. 10 with a footnote on Bernoulli; p. 21 has v²Δ³ = 3gn and p. 29 changes it to 6gn, which gives 2244 ft/s for air at 0 °C where Clausius's 485 m/s for air at 0 °C is 1591.2 ft/s (ratio 1.410, about √2). Rayleigh writes that the proof of equal vis viva "can hardly be defended", that laws II and III are "given by D. Bernoulli" and that the delay was "ten or fifteen years" (the exact words are read on the image). The abstract of 1846 (p. 78) and the British Association abstract of 1851 (p. 79) are printed in the volume. **No document says that Clausius, Krönig, Maxwell or Boltzmann read the paper; no relation is found. "Waterston anticipated Clausius" is not decided (D13); Rayleigh's own sentence is "the priority in a wider view rests with Clausius".**

**(20.121)** S: The dates (PRINTED, IMG; RECOMPUTED). Written Monday 1 September 1845; received Thursday 11 December 1845; read Thursday 5 March 1846. 101 days and 84 days; 185 days. [historical claim] `[units.py §1]`

**(20.122)** S: The print (PRINTED, IMG). Phil. Trans. 183 A pp. 1 to 79; the sheet footer Wednesday 23 March 1892; 16820 days, 46.05 years after the reading. [historical claim] `[units.py §1]`

**(20.123)** S: Law III and the footnote on Bernoulli (PRINTED, p. 10, IMG). [definition] G: the writer copies the law and the footnote letter by letter; Rayleigh names Bernoulli for laws II and III.

**(20.124)** S: v²Δ³ = 3gn (PRINTED, p. 21, IMG; RECOMPUTED structure). With w² = v²/3 and c = 1/2 the chain n = (2/g) w² c Δ³ gives v²Δ³ = 3gn. [derivation by the author, restated] `[units.py §9]` D: n is the number of molecules equal in weight to a small plane (n = (2/g) A v, p. 12); Δ³ is the density or number of molecules in a constant volume (p. 12, IMG). G: the chain in units.py is an algebra check of one reading of the forerunners report, not a copy of p. 21; the writer copies p. 21 and checks each step; the forerunners report gives a footnote of Rayleigh with v² = 2g(3/2)h, which the writer reads.

**(20.125)** S: The change to 6gn (PRINTED, p. 29, IMG; RECOMPUTED). √(6/3) = √2. [derivation by the author, restated] `[units.py §9]` G: the print gives no reason in the evidence read; the writer reads pp. 28 to 29.

**(20.126)** S: The speed (PRINTED, p. 29, IMG). 2244 ft/s for air at 0 °C = 683.97 m/s; 2244/√2 = 1586.7 ft/s; Clausius's 485 m/s for air at 0 °C is 1591.2 ft/s (the forerunners report's "modern" 1591 ft/s is the same number to 0.2 ft/s; no modern table is used here); 2244/1591.2 = 1.410; 1586.7 is 0.28 per cent below 1591.2. [comparison by this book] `[units.py §0, §9, §10]` G: FLAG 3gn against 6gn.

**(20.127)** S: The zero (PRINTED, p. 11 and p. 79, IMG). −448 degrees F on p. 11 (32 − 480 = −448); 491 on p. 79 (1851). Joule's letter of September 1845 has 480 degrees below the freezing point (chapter 15). [comparison by this book] `[units.py §9]` G: **FLAG −448 against 491.** The evidence reads p. 79 as "zero at 491 F below zero F"; Joule's 491 is below freezing. The writer reads p. 79 and says whether 491 is counted from 0 F (then 448 against 491) or from freezing (then 480 against 491). No difference is printed here.

**(20.128)** S: Section 25 (OCR only). Waterston uses Joule's equivalent: 673 ft-lb against "about 800" (673/800 = 0.841; 14.722 × 144 = 2119.97). [comparison by this book] `[units.py §9]` G: pp. 35 to 41 were not read on the image.

**(20.129)** S: The abstracts (PRINTED, pp. 78 and 79, IMG). The abstract of 1846 (Proc. Roy. Soc. 5 p. 604) and the British Association abstract of 1851: the paper was read and abstracted. [historical claim] G: the Society's records and the referees' reports (Baden Powell and Lubbock, by the DSB extract) were not found (D15).

**(20.130)** S: Rayleigh's introduction (PRINTED, IMG). The proof of equal vis viva "can hardly be defended"; laws II and III "given by D. Bernoulli"; the delay "ten or fifteen years"; "the priority in a wider view rests with Clausius". [historical claim] G: the exact words are read on the image.

**(20.131)** S: Waterston's print of 1858 (OCR, text only; CC BY-NC). *Phil. Mag.* supplement to vol. 16 names Herapath, Krönig and Clausius and says the manuscript is in the Archives. [historical claim] G: a dispute or a judgement in print in one direction; no relation (D1).

**(20.132)** S: Other prints (REC, OCR). A note in MNRAS 17 of Friday 8 May 1857 (Crossref); *Phil. Mag.* 14 pp. 279 to 288 (Aug. to Sept. 1857). [historical claim] G: not read on the image.

**(20.133)** S: Days (RECOMPUTED). Thursday 5 March 1846 to Tuesday 3 October 1848: 943 days. Thursday 11 December 1845 to Tuesday 3 October 1848: 1027 days. Thursday 11 December 1845 to Friday 30 May 1856: 3823 days. Thursday 5 March 1846 to Monday 5 January 1857: 3959 days. Monday 5 January 1857 to Wednesday 23 March 1892: 12861 days. [historical claim] `[units.py §1]`

**(20.134)** S: Krönig and Waterston (SEC). Brush and Daub say that Krönig "was probably familiar with" Waterston's abstract of 1851. [historical claim] G: not decided (T10); the Fortschritte for 1850 and 1851, pp. 592 and 593 (Joule and Waterston side by side), were not found.

**(20.135)** S: p. 35 (OCR only). v²/g = 156,593 ft, so g = 2244²/156,593 = 32.157 ft/s²; 156,593 ft is 29.66 miles ("nearly 30 miles"). [derivation with a numerical value] `[units.py §9]` G: OCR only.

**(20.136)** S: The velocity of sound (OCR only). 2244/2 = 1122 ft/s. [derivation with a numerical value] `[units.py §9]` G: the writer reads the page and the observed value before printing any comparison.

**(20.137)** S: Plate 1 (PRINTED, IMG, leaf 109). A chart of vapours. [historical claim] G: Plate 2 (leaf 111) is not seen.

**(20.138)** S: The life (SEC). Waterston: born 1811 at Edinburgh; a naval instructor at Bombay; died Monday 18 June 1883, the body not found or drowned in a canal (D5). [historical claim] `[units.py §1]`

**(20.139)** S: What is not said. That the paper was "rejected as nonsense" (D15); that it was "anticipated" (D13); that Clausius read it. [historical claim]

**(20.140)** S: Pages not read on the image. pp. 8 to 9, 14 to 15, 35 to 41, the table of gases, Plate 2. [historical claim]

**(20.141)** S: The images. The page head and Plate 1; `File:Waterston.jpg` (CC BY 4.0 and PD-old on one page) is not used (D22). [historical claim]

**(20.142)** S: The question of this episode. The print gives one speed for air and one factor that changes by √2 between two pages; no measurement. [historical claim]

**Reserved numbers:** (20.143) to (20.180). **Consequence.** The chapter shows a paper that is read in 1846 and printed in 1892, and a speed that depends on one factor of 2.

## Episode 20.4. Six thousand feet a second: Joule at Manchester, 3 October 1848

**Situation.** Joule reads at Manchester on Tuesday 3 October 1848 (*Memoirs* 2nd series vol. 9 pp. 107 to 114; the title page of the volume is of 1851). The print gives 6225 ft/s for hydrogen at 60 °F and 6055 ft/s at 32 °F (p. 112); it names Herapath's hypothesis (pp. 111 to 112); it does not cite the density datum (36.927 grains per cubic foot) or the pressure (14,831,712 grains on a square foot); the abstract prints 1,5157 where 781,45/519 = 1,5057. In 1857 Clausius says in a footnote that he had not obtained the memoir. Joule's letter of Saturday 22 August 1857 sends the paper to the *Phil. Mag.* 14 p. 211 ("referred to by Professor Clausius ... inserted in your last Number"), 229 days after Clausius's date and 3245 days after the reading. The exchange is a printed exchange, not a relation. Joule's *Scientific Papers* vol. 1 does not name Krönig or Waterston.

**(20.181)** S: The reading and the print (PRINTED, IMG). Tuesday 3 October 1848; Memoirs vol. 9 pp. 107 to 114 (leaf = page + 14); the title page of the volume is of 1851. [historical claim]

**(20.182)** S: The weight (PRINTED, p. 111, IMG; RECOMPUTED). 36.927 grains per cubic foot of hydrogen; 36.927/3 = 12.309; 12.309 × 32 1/6 = 395.9395 (printed 395.938). [derivation with a numerical value] `[units.py §7]` G: 36.927 is not cited.

**(20.183)** S: The pressure (PRINTED, p. 111, IMG; RECOMPUTED). 14.714 lb × 144 × 7000 = 14,831,712 grains on a square foot. [derivation with a numerical value] `[units.py §0]` G: the pressure of 14.714 lb is not cited.

**(20.184)** S: The speed (PRINTED, p. 112, IMG; RECOMPUTED). v = √(14,831,712/395.938) × 32 1/6 = 6225.70 with the printed 395.938 and 6225.69 with the exact product (printed 6225). [measured finding and derivation by the author] `[units.py §7]` G: FLAG: the print gives the integer part; the quotient rounds to 6226.

**(20.185)** S: The speed at 32 F (PRINTED, p. 112, IMG; RECOMPUTED). 6225 √(491/519) = 6054.75 (printed 6055); 519 and 491 are printed on p. 112 (519 = 459 + 60 and 491 = 459 + 32 is the book's decomposition). [measured finding and derivation by the author] `[units.py §7]`

**(20.186)** S: The falls (PRINTED, p. 113, IMG; RECOMPUTED). 6225²/(2 × 32 1/6) = 602,341.3 (printed 602,342); (6225 √(520/519))²/(2 × 32 1/6) = 603,501.9 (printed 603,502). [measured finding and derivation by the author] `[units.py §7]` G: units of 32 1/6 as printed.

**(20.187)** S: The speed at one degree more (PRINTED, p. 113, IMG; RECOMPUTED). 6225 √(520/519) = 6230.99 (printed 6230.93). [measured finding and derivation by the author] `[units.py §7]` G: **FLAG: 6230.93 printed against 6230.99 recomputed.**

**(20.188)** S: The quotient (PRINTED, p. 113, IMG; RECOMPUTED). 603,502 − 602,342 = 1160; 1160/770 = 1.5065 (printed 1.506); the unrounded difference is 1160.6 (1.5072). [derivation with a numerical value] `[units.py §7]` G: the writer reads on p. 113 what 770 is before printing it.

**(20.189)** S: The abstract (PRINTED, IMG; RECOMPUTED). 781.45/519 = 1.5057 (the abstract prints 1.5157); 1.5157/16 = 0.09473. [comparison by this book] `[units.py §7]` G: **FLAG: 1.5157 against 1.5057.**

**(20.190)** S: The table of p. 114 (PRINTED, IMG; RECOMPUTED). 1.506/16 = 0.0941 (printed 0.094); 1.506/14 = 0.1076 (printed 0.107); 1.506/22 = 0.0685 (printed 0.068). The three printed values are the quotients cut at the third decimal. [comparison by this book] `[units.py §7]` G: a "Carbonic oxide" row agrees with the specific gravity 22; 22 is the specific gravity of carbonic acid (carbon dioxide), carbon monoxide is 14: a flag for the writer to read on the image. 2.352/1.506 = 1.56 (the writer reads what 2.352 is).

**(20.191)** S: The notes of May and June 1851 (PRINTED, p. 114, IMG). A second table with the first doubled (2 × 1.506 = 3.012). [historical claim] G: the writer reads the notes.

**(20.192)** S: The hypothesis named (PRINTED, pp. 111 to 112, IMG). Herapath's hypothesis is named; Joule gives the pressure as the impacts of particles. [historical claim] G: a use of work; Herapath's side has no document.

**(20.193)** S: The letter of 1845 (chapter 15). One line: the letter of September 1845 (*Phil. Mag.* 27 pp. 205 to 207) puts the pressure of an elastic fluid in "the centrifugal force of revolving atmospheres of electricity"; the paper of 1848 does not say that it is "my own endeavour". [historical claim] G: the link is the forerunners report's inference (H).

**(20.194)** S: Clausius 1857 on Joule (PRINTED, p. 354 fn. 1, IMG). Not obtained. [historical claim] G: see (20.5).

**(20.195)** S: Joule's letter (OCR; CC BY-NC). Saturday 22 August 1857 to the editors of the *Phil. Mag.*, 14 p. 211 ("referred to by Professor Clausius ... inserted in your last Number"). 229 days after Monday 5 January 1857; 3245 days after Tuesday 3 October 1848; 43 days after Friday 10 July 1857 (the Berlin Society hears the report on Hirn). [historical claim] `[units.py §1]` G: not read on the image.

**(20.196)** S: Clausius 1867 on Joule (type R, OCR). Joule "in sehr entgegenkommender Weise". [historical claim] G: after the paper of 1858.

**(20.197)** S: Joule beside Clausius (RECOMPUTED, TEST). 6055 ft/s is 1845.56 m/s; 1845.56/1844 = 1.0008; 6225 ft/s is 1897.38 m/s; 1897.38/1844 = 1.0290. The two prints are for hydrogen at 32 F and 0 °C (273.15 K). The modern value at 273.15 K is 1838.37 m/s [modern]; 6055 ft/s is 1.0039 of it. [comparison by this book] `[units.py §0, §7, §10; modern]` G: the density of Joule's hydrogen is not cited; no claim of an equal method.

**(20.198)** S: Days (RECOMPUTED). Tuesday 3 October 1848 to Friday 30 May 1856: 2796 days. Tuesday 3 October 1848 to Monday 5 January 1857: 3016 days. [historical claim] `[units.py §1]`

**(20.199)** S: "About 6000 ft/s". D16: "Joule calculated in 1848 the speed of hydrogen molecules, about 6000 feet a second" is supported; the print gives 6225 and 6055, not "about 6000". [historical claim]

**(20.200)** S: The exchange of 1856 (chapter 18, `18:L-V18-2`). Monday 20 October and Sunday 16 November 1856: 27 days. One line. [historical claim] `[units.py §1]`

**(20.201)** S: What is not said. That Joule and Clausius met on the gas; no letter on the paper of 1857 is found. [historical claim]

**(20.202)** S: Joule's scale. 491 degrees F is 272.78 on the scale of 100; Clausius takes 273 as an assumption. [comparison by this book] `[units.py §8]`

**(20.203)** S: The quantity of the print. The memoir is eight pages (107 to 114). [historical claim]

**(20.204)** S: The images. The page head of p. 107; Joule by reference to the chapter 15 manifest. [historical claim]

**(20.205)** S: The reprint. *Phil. Mag.* (4) 14 p. 211 (Sept. 1857) is OCR (CC BY-NC): text only. [historical claim]

**(20.206)** S: The question of this episode. The print gives a speed for hydrogen, with an input that it does not cite. [historical claim]

**Reserved numbers:** (20.207) to (20.240). **Consequence.** The chapter shows a speed of hydrogen printed eight years before the paper of Clausius, with a number that does not recompute by 0.06 ft/s and a density that is not cited.

## Episode 20.5. Straight lines: Krönig, read Friday 30 May 1856

**Situation.** The Fortschritte der Physik for 1855 (vol. XI, p. XIII, leaf 18, IMG) gives the sessions of the Physical Society at Berlin. The line "1856. 30. Mai. R. Hagen. Ueber allotrope Modificationen des Wasserstoffs. — Ueber Lactose." has a date and, after it with no date of its own, "Krönig. Grundzüge einer Theorie der Gase." The date stands once for a group. All 17 session dates on the page are Fridays, so the reading is placed on Friday 30 May 1856 by the layout (label H). Krönig signs "Berlin, im Juli 1856" (32 to 62 days after the reading). The paper is printed in the *Annalen* 99 No. 10 pp. 315 to 322, 8 pages; an 8-page pamphlet (Hayn) is not found. It gives gas as elastic spheres in straight flight, one third of the molecules in each of three directions, the pressure as p = n m c²/v with a factor 1/6 left out of the print, a ratio c_w = 4 c_s for hydrogen and oxygen atoms, and no number for a speed. It names no author. Clausius's sentence of 20.1 is 220 days after the reading and 158 to 188 days after the signature. **A printed answer of Krönig to Clausius or of Clausius to Krönig: not found; a letter: not found; no relation is found. "Clausius arrived at the model independently of Krönig" is not decided (D11).**

**(20.241)** S: The reading (PRINTED, IMG, Fortschritte XI p. XIII). Friday 30 May 1856 by the layout of a list of 17 Fridays. [historical claim] `[units.py §1]` G: label H on the date; the date stands once for a group (Hagen and Krönig).

**(20.242)** S: The signature (PRINTED, IMG). "Berlin, im Juli 1856": Tuesday 1 to Thursday 31 July 1856; 32 to 62 days after the reading. [historical claim] `[units.py §1]`

**(20.243)** S: The print (PRINTED, IMG). Annalen 99 No. 10 pp. 315 to 322; the month of No. 10 is not printed (October by the pattern, SEC). The pamphlet is not found. [historical claim]

**(20.244)** S: The model (PRINTED, IMG, pp. 316 to 317). Elastic spheres in straight flight; "Wahrscheinlichkeitsrechnung" (p. 316); one third of the molecules in each of three directions. [definition] G: the writer copies the opening letter by letter.

**(20.245)** S: The impulse on one wall (PRINTED, p. 317, IMG; RECOMPUTED). P = m c (c/(2x)) (n/3); p = P/(y z) = n m c²/(6v), v = x y z. [derivation by the author, restated] `[units.py §6]` G: the impulse m c per impact is the print's.

**(20.246)** S: The print's final form (PRINTED, IMG; RECOMPUTED). p = n m c²/v, six times the line before it; the print says that "den constanten Factor" is left out. [comparison by this book] `[units.py §6]` G: D21: the chapter shows the print's lines as printed and says that a factor 1/6 is left out.

**(20.247)** S: The impulse 2 m c (RECOMPUTED). With 2 m c per impact the same count gives n m c²/(3v), which is Clausius's (6) with u = c. [derivation] `[units.py §2, §6]` G: the print writes the impulse m c; the factor 2 is not in the print.

**(20.248)** S: The equal numbers (PRINTED, p. 318, IMG). With t = m c², p = n t/v; equal p, t and v give equal n. [derivation by the author, restated] `[units.py §6]`

**(20.249)** S: The atom and the earth (PRINTED, pp. 318 to 319, IMG; RECOMPUTED). Time of the rise c/g, impacts g/(2c) per unit time, impulse m c: weight m g/2 (with 2 m c it is m g). [derivation by the author, restated] `[units.py §6]` G: the writer reads the argument.

**(20.250)** S: The speeds of hydrogen and oxygen (PRINTED, p. 320, IMG; RECOMPUTED). Q = n m c²; m_s = 16 m_w and m_w c_w² = m_s c_s² give c_w = 4 c_s. [derivation by the author, restated] `[units.py §6]` G: the print gives no number for c_w.

**(20.251)** S: Beside Clausius (RECOMPUTED). Clausius's printed speeds 1844 and 461 give 1844/461 = 4.0; √(1,1056/0,0692) = 3.997 [units.py §3]. [comparison by this book] `[units.py §3, §6]` G: no claim of an equal method.

**(20.252)** S: Vis viva (RECOMPUTED). Krönig's "vis viva" m c² and Clausius's (1/2) m u²: a factor of 2 (D20). [definition]

**(20.253)** S: The print names no person and no number for a speed. [historical claim] G: "überrascht" in the Fortschritte (20.255) is the reviewer's word.

**(20.254)** S: The days (RECOMPUTED). Monday 12 May 1856 (Thomson's answer, chapter 18) to Friday 30 May 1856: 18 days. Friday 30 May 1856 to Monday 20 October 1856 (Joule's note): 143 days. Friday 30 May 1856 to Monday 5 January 1857: 220 days. [historical claim] `[units.py §1]`

**(20.255)** S: The notices (OCR). Fortschritte XII (for 1856, printed 1859) p. 352: "überrascht"; the reviewer "Hm." is Helmholtz by two keys (volumes VIII and XI) and the key of vol. XII was not found (D4: label H). Fortschritte XIII (for 1857) p. 283: the priority of Herapath and Joule "dem Verdienst der deutschen Physiker in keiner Weise Abbruch". [historical claim]

**(20.256)** S: The second reading (IMG, lives A2). Friday 20 March 1857, 74 days after 5 January 1857. [historical claim] `[units.py §1]`

**(20.257)** S: The life (SEC). Krönig: born Friday 20 September 1822 at Schildesche, died Thursday 5 June 1879; a teacher at Berlin; the editor of the *Fortschritte* from 1852, 1853 or 1855 and his retirement 1861 or 1864 are conflicts (D5). [historical claim] `[units.py §1]`

**(20.258)** S: The 17 session dates. Friday 30 May 1856 to Friday 15 May 1857; all Fridays. [historical claim] `[units.py §1]`

**(20.259)** S: Clausius's sentence (see 20.4). Clausius is not in the list of readings of the Berlin Society for 1855 to 1857. [historical claim]

**(20.260)** S: What is not said. That Clausius read Krönig before 5 January 1857; that Krönig "took" from Waterston (T10); that the pamphlet differs from the print. [historical claim]

**(20.261)** S: The images. The page head of p. 315 and the page of the Fortschritte. No portrait of Krönig was found (D22). [historical claim]

**(20.262)** S: The question of this episode. The print gives the pressure of a gas by impacts in straight flight, with a factor left out, and no speed. [historical claim]

**Reserved numbers:** (20.263) to (20.300). **Consequence.** The chapter shows the model of the paper of 1857 in print 220 days before it, with one factor left out and no speed.

## Episode 20.6. Every direction: the pressure and the speed

**Situation.** Clausius 1857 pp. 373 to 377. Two parallel walls at distance h and area a, volume v = a h; n molecules of mass m, all with the same speed u; the directions equally often, so that the share between θ and θ + dθ is sin θ dθ (p. 373); the reflection is elastic; collisions between molecules are not counted (p. 372) and "average out" (p. 356). Equations (1) to (6a) give the pressure; (7) and (8) give the speed. Krönig's one-third form gives "dieselbe Formel" (p. 375). The print gives 461, 492 and 1844 m/s for oxygen, nitrogen and hydrogen at 0 °C (p. 377, IMG), and the constant 235130 (p. 376). The print gives no density and no measured speed. The English print follows in the *Phil. Mag.* 14 pp. 108 to 127, No. 91, Aug. 1857 (OCR, CC BY-NC); the notice of Saturday 28 August 1858 (Jahresbericht for 1857, Fortschritte XIII) follows (OCR).

**(20.301)** S: The setting (PRINTED, pp. 372 to 373, IMG). Walls at distance h, area a, v = a h, n molecules of mass m and speed u; the share between θ and θ + dθ is sin θ dθ for θ from 0 to π/2. [assumption of the author, printed] `[units.py §2]` G: the sum of the shares is 1 (RECOMPUTED, SymPy).

**(20.302)** S: Equation (1) (PRINTED, IMG; RECOMPUTED). Impacts of one molecule on one wall per unit time: u cos θ/(2h) (a round trip of length 2h/cos θ). [derivation] `[units.py §2]`

**(20.303)** S: Equation (2) (RECOMPUTED). The impacts of the molecules of the interval: (n u/(2h)) cos θ sin θ dθ per unit time. [derivation] `[units.py §2]`

**(20.304)** S: Equation (3) (PRINTED, IMG; RECOMPUTED). The momentum given at one impact: 2 m u cos θ (the normal part m u cos θ is reversed; the part along the wall is unchanged). [derivation] `[units.py §2]`

**(20.305)** S: Equation (4) (RECOMPUTED). The momentum per unit time from the interval: (n m u²/h) cos²θ sin θ dθ. [derivation] `[units.py §2]`

**(20.306)** S: Equation (5) (RECOMPUTED, SymPy). ∫ cos²θ sin θ dθ from 0 to π/2 = 1/3, so the force on both walls is n m u²/(3h). [derivation] `[units.py §2]`

**(20.307)** S: Equation (6) (PRINTED, p. 375, IMG; RECOMPUTED). p = n m u²/(3 a h) = n m u²/(3 v). [derivation] `[units.py §2]`

**(20.308)** S: Equation (6a) (PRINTED, IMG; RECOMPUTED). (3/2) p v = n m u²/2. [derivation] `[units.py §2]` G: the vis viva of translation is half of n m u² (D20).

**(20.309)** S: The footnote (PRINTED, p. 375 fn. 1, IMG). "Lebendige Kraft" is half the product of mass and square of speed. [definition]

**(20.310)** S: The check by the whole sphere (RECOMPUTED). The mean of cos²θ over the whole sphere of directions is 1/3. [derivation] `[units.py §2]` G: modern check, not in the print.

**(20.311)** S: Krönig's form (PRINTED, p. 375, IMG; RECOMPUTED). One third of the molecules on the normal, each with the impulse 2 m u and u/(2h) impacts per unit time: (n/3)(u/(2h))(2 m u) = n m u²/(3h), the same force. The print says "dieselbe Formel". [comparison by this book] `[units.py §2]` G: Krönig's print has the impulse m c and a factor left out (20.246).

**(20.312)** S: The consequence (PRINTED, p. 375, IMG). p v = T times a constant, so the vis viva of translation is proportional to T. [derivation inside the model] G: the proportion follows from the law p v = constant T of chapter 1 and the absolute temperature from −273 °C (assumption, p. 357).

**(20.313)** S: Equation (7) (PRINTED, p. 376, IMG; RECOMPUTED). With n m = q/g: u² = 3 g p v/q. [derivation] `[units.py §3]`

**(20.314)** S: The constant (PRINTED, p. 376, IMG; RECOMPUTED). 3 × 9,80896 × 10333 × 0,7733 = 235135,75 (the print's own inputs); 3 × 9,80896 × 10333/1,293187 = 235130,7 (the unrounded volume); printed 235130. [derivation with a numerical value] `[units.py §3]` G: **FLAG 235130 against 235135,75 and 235130,7**; the difference of the print from the inputs is 5.75 (2.4 parts in 100,000); the root is 484.90 for the print and 484.91 for the product, so the printed 485 is unchanged.

**(20.315)** S: The inputs (PRINTED, IMG; chapter 14). g = 9,80896; p = 10333 kg per m² (RECOMPUTED 0,76 × 13596,02 = 10332,98); the volume of one kilogram of air at 0 °C and one atmosphere 0,7733 m³ "nach Regnault" with no volume and no page. [definition] `[units.py §3]` G: chapter 14 has 1,293187 g for the litre.

**(20.316)** S: Equation (8) (PRINTED, p. 377, IMG). u = 485 m √(T/(273 ρ)). [derivation with a numerical value] G: 273 is an assumption of the author (pp. 357, 375, 376). u = 485 m/s at T = 273 and ρ = 1 (RECOMPUTED).

**(20.317)** S: The speeds (PRINTED, p. 377, IMG; RECOMPUTED, TEST). With the densities of chapter 14 (oxygen 1,1056, nitrogen 0,9713, hydrogen 0,0692; the print gives none): 485/√1,1056 = 461.26; 485/√0,9713 = 492.11; 485/√0,0692 = 1843.69; with the exact constant √235130/√ρ gives 461.16, 492.01 and 1843.32. Printed 461, 492, 1844. [comparison by this book] `[units.py §3]` G: **FLAG: 1844 follows only from the 485 form with 0,0692; with the exact constant it is 1843; with 0,06926 it is 1843 in both forms.** With the longer densities 1,10563 and 0,97137 the exact form gives 461.16 and 492.00.

**(20.318)** S: The remark of p. 377 (PRINTED, IMG). The numbers are the mean speeds that give the same vis viva as the real speeds. [definition] G: no "root mean square" (D19).

**(20.319)** S: The ratio (RECOMPUTED). 1844/461 = 4.0; √(1,1056/0,0692) = 3.997. [comparison by this book] `[units.py §3]`

**(20.320)** S: The modern speeds (TEST, one table). At 273.15 K and with R = 8.314462618 J/(mol K) (NIST CODATA, exact) and the molar masses from the conventional atomic weights 1.008, 14.007 and 15.999: hydrogen 1838.37, nitrogen 493.16, oxygen 461.44 m/s. The printed 1844, 492 and 461 are 1.0031, 0.9976 and 0.9990 of them. [comparison by this book] `[modern]` G: the CIAAW page gives intervals ([1.00784, 1.00811] for H, [14.00643, 14.00728] for N, [15.99903, 15.99977] for O); the conventional values lie inside them but were not read from the page (Part 4.3).

**(20.321)** S: No test. The print gives no measured speed and no test of the speeds. [historical claim]

**(20.322)** S: The English print and the notice (OCR). Phil. Mag. (4) 14 pp. 108 to 127, No. 91, Aug. 1857 (the day is not printed; 1 August is the book's placeholder, 208 days after 5 January 1857); the Jahresbericht for 1857, "Ausgegeben am 28. August 1858" (Saturday). [historical claim] `[units.py §1]`

**(20.323)** S: The collisions (PRINTED, p. 356, IMG). The print says that the collisions "average out". [assumption of the author, printed] G: a gap, not a proof; chapter 22 takes it up.

**(20.324)** S: The reprint (OCR). Abhandlungen II (1867), XIV p. 230 (e-rara.ch). The Hirst volume of 1867 does not hold the paper. [historical claim] G: not read on the image.

**(20.325)** S: What is not said. That the speeds "agree with" any measurement; that the paper is "the kinetic theory". [historical claim]

**(20.326)** S: The question of this episode. The print gives a pressure from impacts and a speed for each of three gases, with one constant that differs from its own inputs by 5.75. [historical claim]

**Reserved numbers:** (20.327) to (20.360). **Consequence.** The chapter shows the pressure of a gas as a mean over directions and three speeds that no instrument of the time could test.

## Episode 20.7. What the heat of a gas is made of: K/H and equal numbers

**Situation.** Clausius 1857 pp. 367 to 370 and 377 to 380. The assumption of equal numbers of molecules in equal volumes is "aus anderen Gründen sehr wahrscheinlich" (p. 367); the print names neither Avogadro nor Ampère nor Gerhardt. The ratio K/H is the share of the heat that is the translation of the molecules. With H = c p v/(c′ − c), K = (3/2) p v and c′/c = 1,421 "angenähert" the print gets K/H = 0,6315 (p. 380), and says that other motions of the parts of the molecules exist besides the motion of the whole molecules. The source of 1,421 is not printed (Dulong 1829 by chapter 12; Clausius 1850: "k = 1,421 nach Dulong", Annalen 79 pp. 395 and 522). Later: the book of 1889 to 1891 uses 1,410. **Not said: that the paper "shows" a model; "shows" is the entry's word.**

**(20.361)** S: The heat of the gas (PRINTED, IMG; RECOMPUTED, SymPy). (9) H = (q c/A) T; (10) q (c′ − c) T/A = p v; (11) H = c p v/(c′ − c). [derivation] `[units.py §4]` G: H is the heat in units of work; c constant is an assumption (H proportional to T).

**(20.362)** S: The heat at constant pressure (RECOMPUTED). (q c/A) dT + (p v/T) dT = (q c′/A) dT gives (10). [derivation] `[units.py §4]`

**(20.363)** S: K (PRINTED, IMG). K = (3/2) p v from (20.308). [derivation] `[units.py §4]`

**(20.364)** S: Equation (12) (PRINTED, IMG; RECOMPUTED). K/H = (3/2)(c′/c − 1). [derivation] `[units.py §4]`

**(20.365)** S: The number (PRINTED, p. 380, IMG; RECOMPUTED). For c′/c = 1,421: K/H = (3/2) × 0,421 = 6315/10000 = 0,6315; 1 − K/H = 0,3685. [derivation with a numerical value] `[units.py §4]` G: the source of 1,421 is not printed.

**(20.366)** S: The conclusion (PRINTED, p. 380, IMG). Other motions of the parts exist besides the motion of the whole molecules. [historical claim] G: the print does not say what they are.

**(20.367)** S: The table of c′/c (RECOMPUTED). 1,421: 0,6315; 1,3748: 0,5622; 1,354: 0,5310; 1,4254: 0,6381; 1,410: 0,6150; 1,5: 0,7500; 1,3492: 0,5238; 5/3: 1,0000. [comparison by this book] `[units.py §4]` G: 5/3 is this book's value for point molecules, not printed in 1857; no model predicts 0,6315.

**(20.368)** S: The sources of c′/c (chapters 11 and 12). Laplace 1,5, 1,4254 and 1,3748; Clément and Desormes 1,354; Poisson 1,3492; Dulong 1829 1,421. [historical claim] G: cited, not redone.

**(20.369)** S: The number of Buijs-Ballot (PRINTED, Annalen 103 p. 252, IMG). K:H = 0,63 with the footnote "Pogg. Annal. Bd. C, S. 377 §. 19". 0,6315 rounds to 0,63. [comparison by this book] `[units.py §4]` G: the print of Clausius has the number on p. 380 by the evidence; Buijs-Ballot cites p. 377; the writer checks both pages.

**(20.370)** S: The equal numbers (PRINTED, pp. 367 to 370, IMG). An assumption of the author. [assumption of the author, printed] G: the print has no proof; the two-atom molecule is on pp. 367 to 370; the writer reads it.

**(20.371)** S: What the print does not name (OCR, 0 hits). Avogadro, Ampère, Gerhardt. [historical claim] G: chapter 10 has the earlier history; the episode does not repeat it.

**(20.372)** S: The words (PRINTED, IMG). "Ideelles Gas" (pp. 359, 365, 371, 379). [historical claim] G: not "ideal gas" (D19).

**(20.373)** S: The later book (type R, OCR). Die kinetische Theorie der Gase, Band III (1889 to 1891) uses 1,410. [historical claim] G: this is a title of a later book, not a word of the print.

**(20.374)** S: What the episode hands on (D24). K/H with no model; the inner motions; the source of 1,421; chapters 22, 28 and 38. [historical claim]

**(20.375)** S: The temperature (PRINTED, p. 357, IMG). The absolute temperature counted from −273 °C. [definition]

**(20.376)** S: Rankine (PRINTED, p. 357, IMG). Named once. [historical claim]

**(20.377)** S: The unit of H and K. Both are in units of work; c and c′ are by weight, γ and γ′ by volume. [definition]

**(20.378)** S: The limit case. At c′/c = 1 K/H = 0; at c′/c = 5/3 K/H = 1. [derivation] `[units.py §4]`

**(20.379)** S: The images. Page heads of pp. 367 and 380. [historical claim]

**(20.380)** S: The question of this episode. The print gives one number for the share of the heat that is translation, and the number depends on a ratio of specific heats with no printed source. [historical claim]

**(20.381)** S: The days. None new. [historical claim]

**(20.382)** S: The paper and Dulong. The paper of 1857 does not name Dulong; the chapter writes "Dulong 1829 by chapter 12" and says that the print does not name him. [historical claim]

**(20.383)** S: The check of units. K and H are in the same unit, so K/H has none. [definition]

**(20.384)** S: The consequence in one line. About 63 per cent of the heat is translation, with the print's number; the rest is not described. [derivation with a numerical value]

**Reserved numbers:** (20.385) to (20.420). **Consequence.** The chapter shows a number for the part of the heat that the model counts and an admission that the rest exists.

## Episode 20.8. Smoke in a room: a letter and an objection, 1857 to 1858

**Situation.** Buijs-Ballot speaks at Bonn on Tuesday 22 September 1857 (260 days after 5 January 1857; 31 days after Joule's letter of Saturday 22 August 1857): the molecules do not move in straight lines, "wider Clausius und Krönig"; he says that Clausius answered "meine Briefe" (the Bonn report p. 164, OCR, plural). His paper is in the *Annalen* 103 No. 2 pp. 240 to 259 (20 pages), the number of February 1858 (Clausius's word "Februarhefte", 1858 p. 239); it has no date line; its title is "IV. Ueber die Art von Bewegung, welche wir Wärme und Elektricität nennen; von Buijs-Ballot." He writes on p. 240 that Clausius "auf den Brief, worin ich ihm meine Ansichten entwickelte, mir freundlichst geantwortet hätte" (singular "Brief"). The objection is on pp. 250 to 251. **The letters are not found. The relation is a letter and a friendly answer before February 1858, known only from Buijs-Ballot's own printed statement. The two printed papers are a printed exchange, not a personal relation (D1, D2).**

**(20.421)** S: Bonn (PRINTED, OCR, Amtlicher Bericht pp. 164 to 165; CC BY-NC, text only). Tuesday 22 September 1857; Thursday 24 September 1857 he presides over the Thursday session (lives A5, OCR). [historical claim] `[units.py §1]` G: the year of printing of the report is not known; the objection was spoken in September 1857, not first made in February 1858 (D18).

**(20.422)** S: The days (RECOMPUTED). Monday 5 January to Tuesday 22 September 1857: 260 days. Saturday 22 August to Tuesday 22 September 1857: 31 days. Tuesday 22 September 1857 to Monday 1 February 1858: 132 days; to Sunday 28 February 1858: 159 days. [historical claim] `[units.py §1]`

**(20.423)** S: The title and the length (PRINTED, IMG). Annalen 103 No. 2 pp. 240 to 259; 18 numbered sections (1 on p. 240; the sections 16 and 17 on pp. 256 to 257 are OCR only); no date, no place, no signature. [historical claim] G: the day of issue is not printed.

**(20.424)** S: The letter (PRINTED, p. 240 §1, IMG). "... wenn nicht der Letztere selbst auf den Brief, worin ich ihm meine Ansichten entwickelte, mir freundlichst geantwortet hätte, dass er es bei der Schwierigkeit der Sache ... für das Beste halte, dass Jeder seine Ansicht dem wissenschaftlichen Publikum vorlege und sich dessen Urtheil unterwerfe." [historical claim] G: D2: a report of a letter by one party; the singular "Brief" in the print against the plural "Briefe" in the Bonn report.

**(20.425)** S: "Vor acht Jahren" (PRINTED, p. 240; p. 253 fn. 1, IMG; RECOMPUTED). He printed his view "vor acht Jahren in holländischer Sprache"; the footnote on p. 253 gives "Schets eener Physiologie van het onbewerktuigde ryk der Natuur, Utrecht. 1849". 1858 − 1849 = 9. [comparison by this book] G: FLAG: "acht Jahre" against the date of the footnote; he rounds.

**(20.426)** S: The objection, §10 (PRINTED, p. 250, IMG). "Eine geradlinige Bewegung allein, scheint mir jedoch nicht zulässig ...; ja die Ausarbeitung selbst, die Prof. Clausius der Hypothese gegeben hat, scheint mir durchaus zu zeigen, dass die geradlinige Bewegung nicht genügend sey." [historical claim] G: the writer copies the whole sentence.

**(20.427)** S: The objection, §11 (PRINTED, pp. 250 to 251, IMG). The smoke of tobacco stays long in rooms and in free air; hydrogen sulphide or chlorine developed in one corner of a room takes "ganze Minuten" to be smelled in the other, "während doch die Gastheilchen das Zimmer in einer einzigen Sekunde hunderte Male hätten durchlaufen müssen"; "Ich möchte demnach die Conclusion des Hrn. Clausius mit der Prämisse geradezu umkehren"; carbonic acid in an open vessel (continued on p. 251). [historical claim] G: no room size, no speed and no time in metres; the objection is a statement, not a measurement.

**(20.428)** S: The atmosphere and the heat waves (PRINTED, p. 251, IMG). "Und unsere Atmosphäre: wie könnte sie nach dieser Hypothese eine Gränze haben?"; "Wärmewellen von bestimmter Wellenlänge". [historical claim]

**(20.429)** S: K:H (PRINTED, pp. 252 to 253, IMG). §13 takes Clausius's own number to argue that straight-line motion is not enough: "K : H = 0,63" and "Wenn aber C andere Werthe als Null hat, so ergeben sich auch andere Verhältnisse". [historical claim] G: use of work and judgement in print.

**(20.430)** S: The judgement in print (PRINTED, IMG). pp. 241 and 252 name Clausius and Krönig together ("die HH."); p. 244 §6 "Bis auf den starren Zustand hat Hr. Clausius, wie mir scheint, die nämliche Vorstellung"; p. 245 §7 Clausius's picture of evaporation is "beinahe ganz die meinige"; p. 255 §15 he prefers Williamson's view; p. 258 §18 "der um die Theorie der Wärme- und Elektricitätsbewegung so hoch verdiente Prof. Clausius". [historical claim] G: judgements in print; no relation.

**(20.431)** S: The absolute zero (PRINTED, p. 243, IMG). "Einen absoluten Nullpunkt der Temperatur halte ich für etwas Ungereimtes." Clausius answers on p. 255 of Annalen 105 ("ich denke darin liegt nichts ungereimtes"). [historical claim]

**(20.432)** S: The page citations of Clausius, tested (PRINTED, IMG). Clausius cites "S. 250" for the smoke, the corner of a room and carbonic acid: the first two are on p. 250, the third begins at the foot of p. 250 and ends at the top of p. 251; "S. 251" for the atmosphere and the heat waves; "S. 243" for the absolute zero; "S. 253" for the constant of the integral. All hold. [comparison by this book] G: the check of the path report; the writer checks two of them on the image.

**(20.433)** S: The printed exchange (PRINTED, IMG). Buijs-Ballot, Annalen 103 pp. 240 to 259 (February 1858) and Clausius, Annalen 105 pp. 239 to 258 (dated Saturday 14 August 1858). 194 days from Monday 1 February to Saturday 14 August 1858. [historical claim] `[units.py §1]` G: whether Buijs-Ballot accepted the answer: not found.

**(20.434)** S: The spelling. "Buijs-Ballot" in his print and Clausius 1858; "Buys-Ballot" in the Bonn report and the reprint of 1867. [definition]

**(20.435)** S: The life (SEC). Buijs-Ballot: born Friday 10 October 1817 at Kloetinge, died Monday 3 February 1890; professor at Utrecht, a meteorologist. [historical claim] `[units.py §1]`

**(20.436)** S: Vettin. Buijs-Ballot names "Hrn. Dr. Vettin" on p. 250 (the laws of the winds from the smoke in glass cases). [historical claim] G: Hoppe's paper (Annalen 104 pp. 279 to 292) was not opened.

**(20.437)** S: The images. `File:Christophorus Henricus Diedericus Buys-Ballot.jpg` (PD-old-100-1923) or `File:Buys-Ballot 1857.png` (small, 320 × 394); the page head of p. 250. The licence is read in W1b (D22). [historical claim]

**(20.438)** S: What is not said. That the objection was "first made in February 1858" (it was spoken on 22 September 1857); that the letters held a particular argument; that Clausius's paper convinced him. [historical claim]

**(20.439)** S: The question of this episode. A smell takes minutes to cross a room, and the speed of a molecule is hundreds of metres a second. [historical claim]

**(20.440)** S: The consequence in one line. The objection is stated as a contradiction between two observations and not as a number. [historical claim]

**Reserved numbers:** (20.441) to (20.480). **Consequence.** The chapter ends at a question that the model of straight lines cannot answer without a length, and Clausius's next paper gives one.

## Episode 20.9. A sphere of action: dated Saturday 14 August 1858

**Situation.** Clausius's paper of 1858 is in the *Annalen* 105 No. 10 pp. 239 to 258, dated "Zürich den 14. August 1858" (Saturday). The first page names Buijs-Ballot's paper ("Februarhefte", p. 239) and the three facts that he quotes (smoke, hydrogen sulphide or chlorine in a corner, carbonic acid in an open vessel, "S. 250"); p. 240 says "Die Anregung ... ist mir sogar in sofern angenehm". The sphere of action has radius ρ (a mean limit distance, not the radius of a molecule); λ is the side of the lattice. W = e^(−π ρ² x/λ³) (eq. 5, p. 248); l′ = λ³/(π ρ²); l = (3/4) l′ with the proof left out (pp. 244 and 249); l : ρ = λ³ : (4/3) π ρ³ (p. 250). The example with a filling of 1/1000 gives λ/ρ = 16,12; 1333 ρ = 83 λ; 1000 ρ = 61 λ on p. 250 and 62 λ on p. 251; the quotient is 62,03. **The paper gives no value in metres. "Mean free path" is not a word of the print ("mittlere Weglänge"). It is not said that the paper "found the mean free path", nor that Buijs-Ballot accepted the answer.**

**(20.481)** S: The date and the print (PRINTED, IMG). Saturday 14 August 1858; Annalen 105 No. 10 pp. 239 to 258 (20 pages; leaf = page − 161); October by the pattern of the volume (to test). [historical claim] `[units.py §1]`

**(20.482)** S: The answer by name (PRINTED, pp. 239 to 240, IMG). The three facts and the page "S. 250"; "Die Anregung ... ist mir sogar in sofern angenehm". [historical claim] G: 20.8 has the check of the citations.

**(20.483)** S: The sphere of action (PRINTED, IMG). Radius ρ; lattice side λ; the molecules are at rest at the points of a cubic lattice. [assumption of the author, printed] G: overlaps of spheres are not treated.

**(20.484)** S: The probability (PRINTED, pp. 246 to 248, IMG; RECOMPUTED, SymPy). W(x + y) = W(x) W(y) for W = e^(−α x); in a thin layer W_δ = 1 − α δ (first order); 1 − (π ρ²/λ²)(δ/λ) = 1 − α δ; α = π ρ²/λ³; W = e^(−π ρ² x/λ³). [derivation] `[units.py §5]`

**(20.485)** S: The path with the others at rest (PRINTED, p. 249, IMG; RECOMPUTED). l′ = ∫ x α e^(−α x) dx from 0 to ∞ = 1/α = λ³/(π ρ²). [derivation] `[units.py §5]`

**(20.486)** S: The factor 3/4 (PRINTED, pp. 244 and 249, IMG). l = (3/4) l′; "Der Beweis ... würde nicht schwierig seyn". [assumption of the author, printed] G: the proof is left out of the print.

**(20.487)** S: The proof of 3/4 for equal speeds (RECOMPUTED, layer 2). For two molecules of equal speed u with directions equally often on the sphere the mean relative speed is (4/3) u, so l = l′/(4/3) = (3/4) l′. [derivation inside the model] `[units.py §5]` G: the proof is this book's, not the print's; the book of 1889 to 1891 pp. 63 to 65 has a proof (type R, OCR).

**(20.488)** S: Maxwell's factor (date only). 1/√2 = 0.7071 for a distribution of speeds; chapter 22. [historical claim] `[units.py §5]` G: not a result of 1858.

**(20.489)** S: Equation (7a) (PRINTED, p. 250, IMG; RECOMPUTED). l/ρ = λ³/((4/3) π ρ³). [derivation] `[units.py §5]`

**(20.490)** S: The example, (8) (PRINTED, p. 250, IMG; RECOMPUTED). For the filling (4/3) π ρ³/λ³ = 1/1000: λ/ρ = (4000 π/3)^(1/3) = 16.1199 (printed 16,12). [derivation with a numerical value] `[units.py §5]` G: the filling is assumed "in runder Zahl". Cross-check (RECOMPUTED): with this λ/ρ the filling (4/3) π ρ³/λ³ is 1/1000 to 1e-12.

**(20.491)** S: (9) (PRINTED, p. 250, IMG; RECOMPUTED). l′ = (4/3) × 1000 ρ = 1333.33 ρ = 82.71 λ (printed "1333 ρ = 83 λ"). [derivation with a numerical value] `[units.py §5]`

**(20.492)** S: (10) (PRINTED, pp. 250 and 251, IMG; RECOMPUTED). l = 1000 ρ = 62.035 λ (1000/16,12 = 62,03). The print has "61 λ" on p. 250 and "62 λ" on p. 251 ("83 λ und 62 λ"). (3/4) × 83 = 62.25. [derivation with a numerical value] `[units.py §5]` G: **FLAG 61 or 62 λ**: 61 is 1.7 per cent below the quotient, 62 is 0.06 per cent below it; both are given with their page and none is corrected (D7).

**(20.493)** S: The probabilities (PRINTED, IMG; RECOMPUTED). W₁ = e^(−1) = 0.3679 at x = l′; 1 − W₁ = 0.6321; e^(−10) = 0.000045. [derivation with a numerical value] `[units.py §5]`

**(20.494)** S: The meaning (PRINTED, IMG). A few molecules go far and fast; the main masses mix slowly at the boundary. [historical claim] G: the writer reads the sections.

**(20.495)** S: The atmosphere (PRINTED, pp. 253 to 254, IMG). Section 10 opens "Die ferneren Einwendungen, welche Buijs-Ballot gegen die geradlinige Bewegung der Molecüle macht, scheinen mir weniger erheblich zu seyn"; on the atmosphere without a limit (his p. 251) "so kann ich den Grund davon nicht einsehen". [historical claim] G: the German print of 1858 has a section 10 (the section 11 is on the paper of Hoppe); the section that is missing from the German print is in the paper of 1857 (20.1, 20.7).

**(20.496)** S: The absolute zero (PRINTED, p. 255, IMG). "Ich denke darin liegt nichts ungereimtes." [historical claim]

**(20.497)** S: No metres. The paper gives the length only as a ratio to the radius of the sphere of action. [historical claim] G: D23: the modern path of air in metres is not computed in this chapter (Part 4.1.10).

**(20.498)** S: Karlsruhe (OCR). Clausius reads on Saturday 18 September 1858, 35 days after the date of the paper; the report names Joule and Krönig and not Buijs-Ballot. [historical claim] `[units.py §1]`

**(20.499)** S: The English print (OCR, CC BY-NC). Phil. Mag. (4) 17 pp. 81 to 91, No. 112, Feb. 1859 (month to test), translation of Guthrie, sections 1 to 9, "62 λ". [historical claim] G: text only.

**(20.500)** S: The Berlin notice (PRINTED, IMG). Fortschritte for 1858 pp. 319, 324, 325: "61 λ" twice. [historical claim] G: page = leaf − 55.

**(20.501)** S: The later prints (type R, OCR). Abhandlung XV p. 260 (1867); the book of 1889 to 1891. [historical claim] G: a note of 1864 or 1867 on 61 or on 3/4 is not found.

**(20.502)** S: The days (RECOMPUTED). Tuesday 22 September 1857 to Saturday 14 August 1858: 326. Saturday 22 August 1857 to Saturday 14 August 1858: 357. Monday 1 February to Saturday 14 August 1858: 194. Saturday 14 August 1858 to Thursday 22 September 1859: 404. Saturday 14 August 1858 to Monday 24 April 1865: 2445. [historical claim] `[units.py §1]`

**(20.503)** S: What is not said (D18). That the paper "found the mean free path"; that Buijs-Ballot accepted the answer; that the paper answers the smell of a room with a number in metres. [historical claim]

**(20.504)** S: What is supported (D18). Clausius answers the "hundred crossings a second" by his path length; as a printed exchange. [historical claim]

**(20.505)** S: The question of this episode. How far does a molecule go before it meets another? The print gives λ³/(π ρ²) in units of the radius. [historical claim]

**(20.506)** S: The filling. 1/1000 of the space is the example's own assumption. [assumption of the author, printed]

**(20.507)** S: The images. The page head of p. 250 and a diagram of the lattice. [historical claim]

**(20.508)** S: The hands on. To chapters 22 and 23: the flag 61 or 62; the factor 3/4 with no proof in 1858; no length in metres; Maxwell's 1/√2. To chapters 22, 28 and 38: the inner motions that 20.7 leaves open. To chapter 21: no link of the paper to Cannizzaro 1858 is recorded; Clausius at Karlsruhe on Saturday 18 September 1858 is a different meeting from the congress of 1860. [historical claim]

**Reserved numbers:** (20.509) to (20.540). **Consequence.** The chapter ends at a path length in radii with two printed readings.

# Part 3. Joins

| Join | From | To | What the first sentence of the next episode does and does not do |
|---|---|---|---|
| 0 | End of 19.10 (19.554 and the last paragraph: "Chapter 20 takes the gas: it reads the paper of Clausius of 1857 on the kind of motion that heat is"; the last dated act is Monday 24 April 1865, 2041 days after Thursday 22 September 1859) | 20.1 | The first sentence of 20.1 does **not** repeat that sentence. It picks up the opening of the print: "Schon bevor ich meine erste, im Jahre 1850 veröffentlichte Abhandlung über die Wärme schrieb ...". It says in its first paragraph that the chapter goes back from Monday 24 April 1865 to Monday 5 January 1857, 3031 days. It does not say that the paper uses Hirn's 432, Table IV, −274 °C, art. 265 or Pambour's law (mark 5). |
| 1 | 20.1 (the sentence on Krönig; the footnote on Joule) | 20.2 | The paper named Krönig and, by report, Joule. The next episode goes back to the two earlier prints of the picture that the paper does not name: a proportion of 1738 and a memoir of 1820. It does not say that Clausius read either. |
| 2 | 20.2 (a lid held by particles; heat as momentum) | 20.3 | Herapath had no number for a speed. The next episode takes the first print that has a number for a speed of air (2244 ft/s) and that is read in 1846 and printed in 1892. |
| 3 | 20.3 (a speed that depends on a factor √2) | 20.4 | The next episode takes a speed for hydrogen that Joule reads in 1848 and prints with an input that it does not cite. |
| 4 | 20.4 (Joule 1848; Clausius's footnote of 1857) | 20.5 | The next episode takes a paper of 1856 that has a model and no number. It does not say that Joule and Krönig met. |
| 5 | 20.5 (Krönig 1856: 220 days before the paper of 1857) | 20.6 | The next episode starts at Clausius's two walls and proves the pressure for all directions. It does not say that Clausius took the model from Krönig. |
| 6 | 20.6 (the pressure; the speeds) | 20.7 | The speeds have no test; the next episode asks what part of the heat they count. |
| 7 | 20.7 (K/H; the inner motions) | 20.8 | The paper's conclusion is that other motions exist. The next episode takes the objection that says the motion in straight lines is not enough. |
| 8 | 20.8 (the objection of Buijs-Ballot) | 20.9 | The objection asks for a length. The next episode takes the answer, dated Saturday 14 August 1858. |
| 9 | 20.9 (61 or 62 λ) | chapters 21, 22, 23, 28, 38 | By the hands on of (20.508). The last sentence of 20.9 is the question that chapters 22 and 23 take; it does not name Cannizzaro. |

**What chapter 20 takes from chapter 19.** The join above; Rankine's art. 57 and *Manual* p. xxxi (judgements in print, by reference). **What chapter 20 hands on.** To chapters 22 and 23: the flag 61 or 62 λ, the factor 3/4, no value in metres, Maxwell's 1/√2 (chapter 22: date only). To chapters 22, 28 and 38: K/H = 0,6315 with no model, the inner motions, the source of 1,421. To chapter 21: no link recorded between the paper of 1857 and Cannizzaro 1858. To the open items: Krönig's pamphlet; the Fortschritte for 1850 and 1851; Abhandlungen II as a source for tables of differences.

# Part 4. Decisions, not found, doubts, words not used, points to check

## 4.1 Decisions of this file

1. **Part 1 is book text.** It has no working-file word and no ledger id. A citation or a printed answer is called a "printed exchange" or a "dispute", never a "tie". Parts 2 to 4 may use ledger ids and decision ids (D1 to D24 of CH20-PLAN.md section 4.2).
2. **61 and 62 λ.** Both readings are given with their page (p. 250 and p. 251). The quotient 1000/16,12 = 62,03 is given beside them. None is corrected (D7).
3. **235130.** It is given beside 235135,75 (the print's own inputs) and 235130,7 (the unrounded 1/1,293187). The root is 484,90 for 235130 and 484,91 for 235135,75. None is corrected.
4. **Hydrogen 1844.** It is shown to follow from the density 0,0692 in the 485 form (1843,69, rounded 1844), and not from 0,06926 (1842,9) or from the exact constant (1843,32). The densities are the book's (chapter 14); the print gives none.
5. **Krönig's missing factor (D21).** The print's lines are shown as printed. The chapter says that a factor 1/6 is left out between the line with n m c²/(6v) and the printed n m c²/v. It does not correct the print. The impulse 2 m c, which gives n m c²/(3v), is the book's.
6. **Equation blocks.** Each episode has 60 numbers; no episode fixes more than 30 of them; each block has at least 30 free numbers. Chapters 18 and 19 needed 7 to 20 more per episode.
7. **The layer 2 proof of 3/4.** The mean relative speed (4/3) u for equal speeds is this book's proof in SymPy [units.py §5]. The print leaves its proof out (pp. 244, 249). Maxwell's 1/√2 is a later result (chapter 22: date only).
8. **K/H.** The table of c′/c is this book's [units.py §4]. 5/3 is this book's value for point molecules and is not printed in 1857.
9. **Dates.** New Style. The weekdays and day counts are those of [units.py §1] (42 weekdays, 48 day counts, 17 Friday session dates). Krönig's reading on Friday 30 May 1856 has label H (a layout reading); the print's own dates win (D6).
10. **Modern values (D23).** One script, `code/ch20/ch20_modern_values.py`. It uses R = 8.314 462 618 J/(mol K) (NIST CODATA 2022, exact; page physics.nist.gov/cgi-bin/cuu/Value?r), T = 273.15 K, 1 ft = 0.3048 m (exact, as in code/ch13/ch13_modern_values.py) and the conventional atomic weights H 1.008, N 14.007, O 15.999 (CIAAW, Standard Atomic Weights 2024, ciaaw.org/atomic-weights.htm; the page gives the intervals [1.00784, 1.00811], [14.00643, 14.00728] and [15.99903, 15.99977]; the three conventional values lie inside them but were not read from the page). It computes the speeds of hydrogen, nitrogen and oxygen at 273.15 K and Joule's and Waterston's speeds against them. **It does not compute a modern mean path of air in metres**: no table of collision diameters is held and the paper of 1858 gives none. The chapter says so.
11. **Words.** "Kinetic theory" appears only as the title of a later book ("Die kinetische Theorie der Gase", 1889 to 1891) and as the entry's label; it is not a word of any print of 1738 to 1858.
12. **No priority verdict (D9).** The dates are given; "first in what I read" is the only claim.
13. **The scope of units.py.** It checks arithmetic and the SymPy chains of the proofs. It does not check a quotation, a page number or a reading of a page image. The 266 checks come from 100 `near` lines and 72 `chk` lines, some of them inside loops.

## 4.2 Not found

- Letters: any letter between Clausius and Krönig, Joule, Buijs-Ballot, Waterston or Herapath. The letters of Buijs-Ballot and Clausius are named twice in print and not found.
- Krönig: the pamphlet (Hayn, 1856, 8 pages); the Poggendorff entry and the obituaries; a printed answer to Clausius; the month of Annalen 99 No. 10; the key of reviewers of Fortschritte XII.
- Clausius: a reading of the paper before a Zürich society; the text of the lecture of Thursday 12 February 1857; the day of issue of Annalen 100 No. 3 and 105 No. 10; the French extract (Ann. chim. phys. (3) 50 p. 497), the Archives translation (36 p. 298) and Zeitschrift für Math. u. Phys. 2 p. 170; the source of 1,421 in the print; the densities used for 461, 492, 1844; a note of 1864 or 1867 on 61 or on 3/4.
- Buijs-Ballot: an answer to the paper of 1858; Hoppe's paper (Annalen 104 pp. 279 to 292); the Dictionary of Scientific Biography entry; the year of printing of the Bonn report.
- Joule: the density datum (36.927 grains) and the pressure used are not cited; the Swansea abstract in the Report of the British Association; a letter on the paper of 1848.
- Herapath: the account of the Royal Society promised "at the end of these papers"; the Society's record and Davy's letters; a number for a speed of a particle; pp. 274 to 277, 279 to 280, 282 to 292, 340 to 342, 344 to 345, 348 to 351, 401 to 416 on the image.
- Waterston: the referee reports; the obituary (Monthly Notices vol. 44); pp. 8 to 9, 14 to 15, 35 to 41, the table of gases on the image; Plate 2; the *Phil. Mag.* paper of May 1858 on the integral of gravitation; the Proceedings of 1846.
- Bernoulli: the scan (by reference); Fig. 57; Rayleigh's reference (Pogg. Ann. 107 p. 490, 1859).
- Abhandlungen II (1867) on archive.org; the Fortschritte for 1850 and 1851 (pp. 592 and 593).
- Places and instruments: the Utrecht observatory, Somerset House 1845 to 1846, the Manchester Society's building; a portrait of Krönig; a portrait of Waterston free of a CC label.

## 4.3 Doubts

1. The day of Krönig's reading (Friday 30 May 1856) is read from the layout of a list; it stands once for a group.
2. "Hm." as Helmholtz is an inference from two keys (volumes VIII and XI); the key of vol. XII was not found.
3. "Brief" (print, p. 240) against "Briefe" (Bonn report, OCR p. 164).
4. The page of the date line of the paper of 1857 is not given by the evidence read here; the writer reads leaf 27 (p. 380).
5. The month of Annalen 100 No. 3 (March by the pattern), of Annalen 105 No. 10 (October by the pattern) and of Phil. Mag. 17 (February 1859) are not printed on the pages read.
6. The Herapath pages not read on the image; the page of Prop. IX Cor. 3 (pp. 346 to 347) as read; the zero 579 below freezing is read on the image (the evidence marks it IMG, recomputed).
7. The Waterston pages 8 to 9, 14 to 15 and 35 to 41; the chain of p. 21 is the forerunners report's.
8. 1591 ft/s as the "modern value" of the forerunners report. It is not from a cited table. The chapter compares Waterston's 2244 ft/s with Clausius's 485 m/s for air (1591.2 ft/s) and does not call either a modern value; the book's own modern speed of dry air is not computed (no table of the molar mass of air was read).
9. 1844 against the hydrogen density (0,0692, not 0,06926).
10. The modern constants: R and the atomic weights come from two pages that were read (NIST, CIAAW); the three conventional atomic weights lie inside the intervals but were not read as numbers from the page.
11. Joule's 1,5157 for 1,5057; 6230,93 for 6230,99; the printed 6225 for 6225,69; the meaning of 770 and of 2,352 on pp. 113 and 114 is not recorded in the evidence read here.
12. The "Carbonic oxide" row of the table of Joule agrees with the specific gravity 22 (carbonic acid), and not with 14 (carbon monoxide).
13. The reading of Rankine's art. 57 as vis viva against Herapath's momentum.
14. The three-way count of "Brief" and "Briefe", "vor acht Jahren" against 1849, and the conflicts of D5.
15. No modern mean path in metres.

## 4.4 Words not used

As source words for these prints: "kinetic theory", "mean free path", "root mean square", "equipartition", "degrees of freedom", "ideal gas", "Maxwell distribution", "Boltzmann", "Avogadro number", "Loschmidt number", "entropy", "kelvin". Not used for any claim: "Clausius founded the kinetic theory" (D12), "Waterston anticipated" (D13), "Herapath began" (D14), "Davy refused" (D15), "rejected as nonsense" (D15), "Clausius read Joule before writing" (D17), "first made in February 1858" (D18), "the paper found the mean free path". The print's words: "Art der Bewegung", "Molecül", "Bestandtheile", "fortschreitende Bewegung", "lebendige Kraft", "Wirkungssphäre", "mittlere Weglänge", "ideelles Gas". In Part 1: no "tie", "frame", "agent", "ledger", "step", "plan", "brief", "the record" and no ledger or decision id.

## 4.5 Points every episode agent checks

1. **Read every quotation on the page image, letter by letter**, before the episode prints it, with the leaf rule of Part 2. A number that the evidence has from machine text only is "OCR only".
2. **Recompute every quotient.** Chapter 19's frame had 381.2 for 381.7 and 0.1153 for 0.1151. The numbers of this frame come from units.py; a writer who adds a number adds it to the episode's own script and prints PASS.
3. **Both readings of the flags.** 61 λ (p. 250) and 62 λ (p. 251); 3gn (p. 21) and 6gn (p. 29); 1844 and the density; 235130 and 235135,75; 1,5157 and 1,5057; 6230,93 and 6230,99.
4. **Free equation numbers.** Take the reserved numbers of the block; do not move a fixed number.
5. **Dates.** The day of Krönig's reading (label H); the day of the Bonn lecture (Tue. 22 Sept. 1857); "Brief" against "Briefe"; "Hm." as Helmholtz (H). Never write "Krönig read on Friday 30 May 1856" without "by the layout of the list".
6. **Pages not read.** Herapath (see Part 4.2); Waterston pp. 8 to 9, 14 to 15, 35 to 41; the month of the Annalen numbers and of Phil. Mag. 17.
7. **No relation without a document.** A citation is not a relation; a use of work is not a relation; a printed answer is a printed exchange. The one letter is Buijs-Ballot's, known from his own printed statement.
8. **Licences.** The congress report of Bonn and the volumes of the Phil. Mag. 14, 16 and 17 are CC BY-NC: text only. `File:Waterston.jpg` is not used.
9. **Chapter 19.** The paper of 1857 does not use 432, Table IV, −274 °C, art. 265 or Pambour's law. The first sentence of 20.1 does not repeat the last sentence of 19.10.
10. **Words.** No "kinetic theory", "mean free path" or the other words of 4.4 as a word of a print. In book text no working-file word.
11. **The modern values** are those of `code/ch20/ch20_modern_values.py` only: speeds at 273.15 K. No modern path length is printed.
12. **Spelling.** "Buijs-Ballot" in the chapter text; "Buys-Ballot" only inside a quotation of a source that has it.
