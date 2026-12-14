<!-- CH19-FRAME.md. Frame of chapter 19 (stage W1a). Written 2026-12-13 by the frame agent. -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: CH19-PLAN.md (all of it); ch19/BRIEF.md; LEDGER.md lines 23097 to 23960 (chapter 19 rows L-K19, L-R19, L-T19, L-V19, the usual stories, the quote bank, the doubts); LIVES.md lines 4293 to 4423 (A1 to A6); the step 6 reports .ignore/step6/ch19/ch19-clausius.md, ch19-engines.md and ch19-rankine.md (head, symbol tables, page maps and chain tables only); the scripts code/ch19/step6-checks/clausius/chain.py, rankine/numbers.py and engines/hirn_check.py; ch03/CH03-FRAME.md and ch18/CH18-FRAME.md (form); ch18/ep1810.md lines 60 to 102 (unfinished at the time of reading). -->
<!-- code: code/ch19/units.py (prints PASS; 224 checks). Every number of this file that is not a printed number of a source comes from units.py; the section is named in brackets, e.g. [units.py §4]. Sections: §0 constants and unit identities; §1 dates, weekdays, day counts (34 dates, 27 counts); §2 Clausius 1856 Part 1; §3 Clausius 1856 Part 2; §4 Rankine 1854; §5 Rankine, Manual of 1859; §6 Pambour and Rankine (Trans. RSE 20); §7 Hirn. No modern value is used in this chapter, so there is no ch19_modern_values.py (decision 4.1.9). The scripts in code/ch19/step6-checks/ are not rerun here: units.py repeats their arithmetic in its own code. -->
<!-- Reading of marks. PRINTED = a number or word printed in the source, with the page; IMG after it = read on the page image by a step 6 agent or by the S6c agent, OCR = machine text only. A number is called PRINTED only when the evidence quotes it from a page image. A number that is not quoted from an image is written "OCR only". RECOMPUTED = computed by this book from printed inputs, in units.py. TEST = a comparison that uses an input that the print does not give; the input is named. COMPUTED BY THIS BOOK = a number that no source prints. A FLAG is a printed number that differs from the recomputed one by more than one unit of its last digit; it is a doubt, and the chapter states it and does not resolve it. -->
<!-- Not read in this stage: the CHAPTER-LIST.md entry of chapter 19 (the plan quotes it); EVIDENCE.md Part 23 (only through the three reports and the ledger); LEDGER.md and LIVES.md only the lines named above; the page images (no image was opened in this stage; every page number below is the page number that the evidence gives, and each episode writer reads the page image before printing a number or a quotation). -->

# Part 1. Chapter head (book text)

## Chapter 19. The theory goes back to the engine

**Years.** 1853 to 1859, with two later books of Hirn (1862 and 1865) and the paper of Clausius that ends chapter 18. The main dated documents are of Thursday 9 June 1853 (patent No. 1416 of Napier and Rankine), Monday 5 December 1853 and Thursday 19 January 1854 (Rankine's paper, received and read), Wednesday 25 April 1855 (Hirn's memoir, read at Mulhouse), Wednesday 7 November 1855 (Rankine's commission as professor), the month of March 1856 and the month of April 1856 (Clausius, *Annalen der Physik und Chemie* vol. 97, Nos. 3 and 4), Sunday 22 March 1857 (Clausius signs a report on Hirn), Friday 10 July 1857 (the commission signs), Wednesday 28 October 1857 and Wednesday 31 March 1858 (the Institution of Engineers in Scotland), and Thursday 22 September 1859 (the preface of Rankine's *Manual*).[^190-1]

**Places.** Glasgow (Rankine's chair; the Institution of Engineers in Scotland; the works of R. Napier and Sons); London (the Royal Society; the patent office); Edinburgh (the Royal Society of Edinburgh, vol. 20); Colmar and Logelbach (Hirn's engines); Mulhouse (the Société industrielle, Bulletin 133); Zürich (Clausius from 1855); Berlin (the commission of 10 July 1857); Liège and Paris (Pambour's editions).[^190-1]

**Persons.**

- Core: Rudolf Clausius (the work of an engine with feed pump, 1856); William John Macquorn Rankine (the efficiency of the closed cycle, 1854; the *Manual*, 1859).
- Supporting: Gustave-Adolphe Hirn (the balance of heat of an engine; the claim of 1865); James Robert Napier (1821 to 1879; the patent of 1853; the steamer "Admiral").[^190-2]
- Also with a document: François-Marie Guyonneau de Pambour (the theory that both Clausius and Rankine restate; Equation (A)); Gustav Zeuner (named by Clausius in 1864 and by Hirn in 1862; his *Grundzüge* is dated 1859 or 1860); Joseph Wicksteed (the Old Ford trial; his book of 1841 was not found); William Thomson and J. Thomson (the patent of 1854); James Prescott Joule (the number 424 beside 432).
- Named only: Weisbach, Regnault, du Tremblay, Helmholtz (Clausius, a footnote), Tait (the memoir of Rankine).

### The question of the chapter

Chapter 18 ends with a paper of 24 April 1865 in which Clausius writes that he will not go into the applications of two equations, because they are treated at length in his first papers and in the paper on steam engines. The question of chapter 19 is: what does the theory of heat say about a real steam engine, and what does each print do about it? The prints give three different things under that question. Clausius computes the work of a steam engine from two statements and gives no ratio of work to heat and no test against a measured engine. Rankine states the efficiency of a closed cycle, tests two engines of 1859 with a number, and divides by a different quantity in 1854 and in 1859. Hirn measures the heat and the work of an engine and states a result that the two authors answer in print. Ten episodes add one document group each:[^190-3]

- 19.1: Pambour's Equation (A) of 1839; Rankine's sentence that his equation corresponds with it; the numbers that Rankine puts beside Pambour's (1853); the Old Ford trial.
- 19.2: Thursday 9 June 1853: patent No. 1416 of Napier and Rankine, a hot-air engine; the patent of 1854 for electrical conductors, which is not for an engine.
- 19.3: Rankine, *Phil. Trans.* 144 (received Monday 5 December 1853, read Thursday 19 January 1854): the cycle with the number 0.2424 and the engine of the table of p. 171; two printed numbers that do not recompute.
- 19.4: Hirn, Colmar and Mulhouse: the balance of heat; the memoir of Wednesday 25 April 1855; the three settings of one engine.
- 19.5: Clausius, *Annalen* 97 No. 3 (March 1856): the work of the closed cycle with feed pump; the bound with 0,157, 0,236, 0,287 and 0,746; the footnote on priority.
- 19.6: Clausius, *Annalen* 97 No. 4 (April 1856): Pambour's theory in Clausius's symbols; clearance and liquid in the cylinder; 14990 and 14450 kgm against 16000 and 15200.
- 19.7: Sunday 22 March 1857: Clausius signs a report on Hirn's essay; Hirn's answer; Hirn's claim of 1865.
- 19.8: 1855 to 1858: the chair at Glasgow; the Institution of Engineers in Scotland; Napier's request; Rankine's words on Clausius in the discussion printed under Wednesday 31 March 1858.
- 19.9: Thursday 22 September 1859: the *Manual*: dH = τ dφ, the adiabatic and the efficiency (τ₁ − τ₂)/τ₁ for any fluid.
- 19.10: The "Admiral" and the "Thetis": 13.03 against 13.10 and 21.15 against 21.00; Hirn's 432 against Joule's 424.

The chapter does not decide who was first. It writes what each print gives and the date of reading or of signature. It does not use "entropy" for any print of 1853 to 1859 (the word is not in the paper of Clausius, OCR only: 0 hits), "kelvin", or "Rankine cycle" as a word of the period (it is not printed on any page read). It does not write that the thermodynamic function φ of the *Manual* is the function F of 1854: the *Manual* does not say it. It hands on to chapter 20: Hirn's 432, the absolute zero −274 °C of the *Manual*, and the gas.[^190-4]

### Results that the chapter takes from outside

- **From chapter 4.** The steam engine, the indicator and the duties of Newcomen's and Smeaton's engines. Pambour's 70,000,000 foot-pounds for ten Cornish engines (episode 19.1) stands against those duties.
- **From chapter 14.** Regnault's data for steam: the pressure, the latent heat and the specific heat of water. Clausius's table of g (pp. 555 to 558) and Rankine's Table IV take Regnault's values. **Chapter 19 does not recompute Regnault.**
- **From chapter 15.** Joule's 838, 798, 772 and 772.692 and the table of units (15.303). **Chapter 19 cites (15.303) and does not redo the conversion.** One extra line: 772 × 1.8 = 1389.6, which is the number that the *Manual* prints for degrees Centigrade [units.py §0].
- **From chapter 17.** Clausius 1850 and the assumption that the energy of a gas does not depend on its volume (17.31); C = A(a + t) (17.63); Rankine's formula (17.137) for the engine; Thomson's figures for the Fowey Consols engine. The open question of chapter 17 on the source of the Cornish datum is answered in 19.1.
- **From chapter 18.** The three divisors: Q (Rankine, 1853 and 1854), t (Thomson, 1854) and T = a + t (Clausius, 1854). Clausius's equations (I) and (II) of 1854. The exchange of Clausius and Thomson (Thursday 20 March and Monday 12 May 1856, 53 days) and of Joule and Clausius (Monday 20 October and Sunday 16 November 1856, 27 days). The paper of Clausius against Hirn of 1863. The two statements on the *Welt* (p. 400 of the paper of 24 April 1865). **Chapter 19 does not retell these and does not repeat the last sentence of chapter 18.**

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (19.1) to (19.14) | Pambour (A), (B) and (1): the elimination of P′; Rankine's (50) and the work of expansion for P V^(1/σ) constant; the example of p. 183: s = 7.877, 107,260, 6,703,750, 5,865,781.25; 6,277,560/5,865,781.25 = 1.0702; Old Ford 9.663 − 9.235 = 0.428 (4.63 per cent) | [derivation inside the model]; [comparison by this book]; [measured finding] | 19.1 |
| (19.61) to (19.68) | Day counts 7, 179, 224, 541, 80; the two patents and a third | [historical claim] | 19.2 |
| (19.121) to (19.138) | H = Q dF; E/L₁ = (τ₁ − τ₂)/(τ₁ − κ); κ = 0 gives (τ₁ − τ₂)/τ₁; 100/412.5 = 0.2424; 171,484.75; 32.25; 0.288 against 0.2776; 119,669/847,245 = 0.14124 against 0.1413; 100/414 = 0.2415 | [definition]; [derivation inside the model]; [comparison by this book] | 19.3 |
| (19.181) to (19.196) | The balance q₀, q₁, δq; the seven cases against their printed values; 38.08 against 58.08 and 21.5 against 21.15; F/δq as a quotient of this book | [derivation with numerical data]; [comparison by this book] | 19.4 |
| (19.241) to (19.262) | (I), (II), (2), (3), (4); the five works (18) to (22) sum to (X); (X) with (VII) at T₂ = T₀ is (XI); the series (27); the bound; the cycle in numbers (TEST); N at T₂ = T₀ | [derivation]; [derivation inside the model]; [hypothesis] | 19.5 |
| (19.301) to (19.316) | Pambour's volume law in Clausius's symbols; (31) and (32); 14990, 14450 and 31080 against 16000, 15200 and 32640 (6.74, 5.19 and 5.02 per cent); 606,5 against 607; 0,305 − 1,013 = −0,708 | [derivation]; [comparison by this book] | 19.6 |
| (19.361) to (19.370) | Days 571, 697, 110, 807, 3; Hirn's m₁ = 0.85182 against 0.85165 | [historical claim]; [derivation with numerical data] | 19.7 |
| (19.421) to (19.428) | Days 541, 180, 56, 98, 14; the dates of the Institution | [historical claim] | 19.8 |
| (19.481) to (19.494) | dH = τ dφ; the efficiency (τ₁ − τ₂)/τ₁; φ of a perfect gas and τ v^(R/k) constant; γ; −274 °C and −461.2 °F; 540 days | [definition]; [derivation]; [derivation inside the model] | 19.9 |
| (19.541) to (19.554) | U′ of art. 287; the Admiral (13.03 against 13.10, 0.53 per cent) and the Thetis (21.15 against 21.00, 0.71 per cent); 432 against 424 against 423.55; 745,752 against 745,812 | [derivation inside the model]; [comparison by this book] | 19.10 |

### Units and scales of the time

The chapter keeps each author's unit and prints the author's number first. A conversion is the book's own, labelled [comparison by this book]. Clausius writes work in kilogram-metres (kgm) and heat in calories; Rankine writes foot-pounds and degrees of Fahrenheit or of Centigrade; Pambour writes pounds on the square inch and feet; Hirn writes kilogram-metres and calories. **No modern table is used.** [units.py §0]

| Scale or quantity | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Equivalent of heat | Clausius 1856, *Annalen* 97 p. 463 | 1/A = 423,55 kgm per heat unit, "von Joule gefunden" | none |
| Equivalent of heat | Rankine, *Manual* pp. 300, 332, 384 | J = 772 for Fahrenheit and 1389·6 for Centigrade | 772 × 9/5 = 1389.6 [units.py §0] |
| Equivalent of heat | Rankine 1854, art. 41 (p. 162) | 1398 in the formula 1398 hyp log 412.5/312.5 | 1398/1389.6 = 1.0060 [units.py §4] |
| Equivalent of heat | Hirn 1865, p. 56 | 432 kgm per calorie (friction of water) against Joule's 424 | 432/424 = 1.0189; 424/423.55 = 1.0011 [units.py §0] |
| Same quantity, two unit systems | this book | 772 foot-pounds per pound and degree Fahrenheit | 772 × 0.3048 × 9/5 = 423.55 kgm per heat unit; the foot is the book's input [units.py §0] |
| Zero of the scale of Rankine, 1853 and 1854 | Rankine, *Trans. RSE* 20 p. 584 (chapter 18); *Phil. Trans.* 144 | 272.5 degrees Centigrade below melting ice | 140 + 272.5 = 412.5; 40 + 272.5 = 312.5 [units.py §4] |
| Zero of the scale of Rankine, 1859 | *Manual*, art. 201 (p. 228) | −274 °C, −461.2 °F | 274 × 9/5 = 493.2; 493.2 − 32 = 461.2 [units.py §0] |
| Divisor of Clausius | *Annalen* 97 p. 448 | T = 273 + t | none |
| Temperature of Hirn | Hirn 1858 and 1865 | degrees Centigrade (t, T) | none |
| Pressure and volume of Pambour | Pambour 1839 and 1848 | pounds on the square inch; cubic feet | none |
| Dates | | New Style. Weekdays and day counts are those of [units.py §1] | |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. An author's letter is shown once in the author's form with its page, then in the chapter's form.
2. **Four divisors, four different quantities.** In 1853 and 1854 Rankine divides the heat of an isothermal change by **Q**, the "actual heat", Q = k(τ − κ), and writes F = ∫dH/Q. In 1854 he also writes a second function Φ = kF, whose divisor is (τ − κ). In the *Manual* of 1859 he writes dH = τ dφ, and the divisor is **τ**. Clausius in 1856 divides by **T = 273 + t**. The chapter never writes one for another and does not write that the φ of 1859 is the F of 1854.
3. The two books of Pambour are written **Pambour 1839** (the English book, London) and **Pambour 1848** (the edition of Liège). Pambour's Equation (A) is on p. 103 of the book of 1839.
4. Hirn's symbols q₀, q₁, δq, π₀, Π, f, i, S are shown with their pages; Hirn's t and T are temperatures in degrees Centigrade and are not Thomson's t or Clausius's T.
5. The decimal sign of Clausius is the comma (0,157); the chapter writes the comma when it quotes him and the point when it computes. The raised point of Rankine (0·2424) is written 0.2424.
6. Printed numbers are written as printed, with the page. A number that this book computes from printed inputs is labelled RECOMPUTED. A number that uses an input that the print does not give is labelled TEST.
7. The chapter writes "the closed cycle of art. 265" and "the cycle of art. 43 of 1854"; it does not write "Rankine cycle".
8. Every calculation is printed with `<!-- code: code/ch19/units.py §n -->` beside the number, or with the name of the script that the episode adds.

**Table of symbols.** "—" = the author has no symbol for it.

| Symbol | Meaning | Unit | Author's form (first use) |
|---|---|---|---|
| A, 1/A | heat equivalent of work; its inverse | heat unit per kgm; kgm per heat unit | A (Clausius 1856 p. 441 ff.); 1/A = 423,55 (p. 463) |
| Q, W | heat taken in; work done | calories; kgm | Q, W (Clausius 1856, (I) Q = A W) |
| N | uncompensated transformation of a cycle | — | N (Clausius 1856; (II) ∫dQ/T = −N) |
| T, t, T₀, T₁, T₂ | Clausius's divisor, T = 273 + t; the temperatures of the cycle | °C | T, t (Clausius 1856 p. 448) |
| M, m₁, m₂, r, u, c, g | total mass; mass of steam at the start and at the end; heat of vaporization; volume increase on vaporization; specific heat of liquid; the table g | kg; kg; calories per kg; m³ per kg; calories per kg and degree; — | M, m, r, u, c, g (Clausius 1856, Part 2 table pp. 555 to 558) |
| B, b, e, ε, v′ | constants of Pambour's volume law; ratio of cut-off; clearance fraction; end volume | — | B, b (Clausius 1856 p. 515); e, ε, v′ ((29) to (32)) |
| H, τ, κ, k | heat; temperature on the scale used; its zero; constant of the substance | — | H, τ, κ, k (Rankine 1854, *Phil. Trans.* 144 p. 149; *Manual* p. 309) |
| F, Φ, φ | function of 1854 with divisor Q; function of 1854 with divisor (τ − κ); thermodynamic function of the *Manual* with divisor τ | — | F (art. 10, p. 126); Φ = kF (p. 149); φ (art. 245, p. 309) |
| J | mechanical equivalent of heat | ft lb per lb per °F or per °C | J = 772, 1389.6 (*Manual* pp. 300, 332, 384); 1398 (1854 art. 41) |
| a, b (art. 287) | constants of the jacketed cylinder: a = 1109550 foot-pounds, b = 540.4 | ft lb | a, b (*Manual* art. 287) |
| (A), (B), (1), l, l′, c, n, q, P′, R, S, v, a | Pambour's equations and symbols: stroke, cut-off stroke, clearance, load constants, pressure of the steam, resistance, evaporation, speed, piston area | — | Pambour 1839 pp. 103 to 105; the forms are read on the image before printing |
| q₀, q₁, δq, π₀, Π, f, i, S, t | heat given to the steam; heat taken by the condensing water; difference; weight of steam; weight of water; the heat of the water in the condenser at the end and at the start; the superheat; the temperature | calories | q₀, q₁, δq, π₀, Π, f, i, S (Hirn 1865 pp. 44 to 46) |
| s, σ, c | ratio of expansion; exponent (σ = 6/7 for steam); clearance (1/21) | — | s, σ, c (Rankine, *Trans. RSE* 20 pp. 180 to 183) |

### Values that conflict

None is corrected silently. Each stays beside the number that conflicts with it, with its source. Clausius 606,5 (p. 542) against 607 in (52); three condenser rows of Clausius that differ by 17 to 57 kgm (0,05 to 0,19 per cent); Rankine 0.288 (art. 41, p. 162) against 0.2776 (the natural logarithm of 412.5/312.5) and 0.0502 (p. 159) against 0.0520; Rankine 0.1413 (p. 171) against 119,669/847,245 = 0.14124; Rankine 0.2424 (zero 272.5, 1854) against 0.2415 (zero 274, 1859; not printed); Rankine's gross effect of 112,004 (p. 183) against 111,996 by this book (111,996.4 with s = 7.877 and 111,996.2 with s exact); Rankine's 745,812 against 772 × 966 = 745,752; three cells of the table of p. 200 of the *Trans. RSE* 20; Pambour's u.E. 390,430 against 390,422; Pambour's volume constants of 1839 (m = 3,875,969, n = 163.84) against those of 1848 (4,100,000 and 250), which Clausius's B and b follow; Hirn's coefficient of S, 0.45 (1858 p. 21), 0.5 (1865 p. 44, and the data of the cases 1A, 1B, 1C, 2A) and 0.44 (1865 pp. 45 and 46, cases 2B, 3A, 3B); Hirn's 38.08 (case 1C) against 286.38 − 228.3 = 58.08, 21.5 (case 3A) against 127.96 − 106.81 = 21.15, and the steam weight "0 kil,24554" (p. 46, text) against 0,34554 (p. 44); Hirn's "m₁" 0.85165 (p. 140) against 0.85182; the absolute zero −274 °C (the *Manual*) against 273.7 (Thomson, chapter 18) against −272.5 (Rankine 1853); J = 1398 (Rankine 1854) against 1389.6 (the *Manual*, Centigrade) against 423,55 kgm (Clausius) against 424 (Joule, in Hirn 1865 p. 56) against 432 (Hirn); Rankine's page for "contemporaneously and independently", p. 166 (art. 45) against p. 165; Rankine's art. 283 on p. 386 (the page image decides); Hirn's "en 1853" (1865 p. 140) against his footnote of 25 April 1855; Zeuner's *Grundzüge* 1859 or 1860; Napier's leaving his father's firm in 1857 or in 1859; "J. Thomson" John or James.

### Uncertainty: the method for each measured finding

| Finding | What the print gives | What this chapter adds | Label |
|---|---|---|---|
| Old Ford load, 9.663 calculated against 9.235 observed lb per sq in (Pambour 1848 pp. 321 to 324) | one trial of one engine; the first source (Wicksteed 1841) was not found | difference 0.428, 4.63 per cent of 9.235 [units.py §6] | [measured finding] |
| The Admiral, 13.03 against 13.10; the Thetis, 21.15 against 21.00 (*Manual* pp. 405 to 406) | two engines; the source of the observations is not named on those pages | 0.07 (0.53 per cent) and 0.15 (0.71 per cent); (15.1 + 10.95)/2 = 13.025, printed 13.03 [units.py §5] | [measured finding] |
| 14990 and 14450 kgm against Pambour's 16000 and 15200 (Clausius 1856 pp. 545 to 552) | numbers of a computation, not of a measurement | 6.74 and 5.19 per cent of Clausius's numbers [units.py §3] | [comparison by this book] |
| δq in the cases of Hirn (1865 pp. 44 to 46) | seven cases; the data and the printed q₀, q₁, δq | recomputed q₀ and q₁; five cases differ by more than 0.011 [units.py §7] | [derivation with numerical data] |
| Hirn's F/δq | F measured only in part (1865 p. 47); no equivalent printed on pp. 44 to 47 | the quotients 278.9, 279.4, 295.4, 285.2 and 270.8 are the book's own and are not equivalents [units.py §7] | [comparison by this book] |

### Notes of the chapter head

[^190-1]: The documents of the head. Clausius, *Annalen der Physik und Chemie* 97, No. 3 pp. 441 to 476 and No. 4 pp. 513 to 558 (the head prints no date and no place), with the English print in the *Phil. Mag.* ser. 4 vol. 12 pp. 241, 338 and 426 (October to December 1856). Rankine, *Phil. Trans.* 144 pp. 115 to 175 (engine part pp. 136 to 173), *Trans. RSE* 20 pp. 180 to 183, 195 to 204 and 575, and the *Manual* (the preface is of Thursday 22 September 1859). Pambour, 1839 (London) and 1848 (Liège). Hirn, Bulletin 133 of the Société industrielle de Mulhouse, 1858 (Colmar), 1862 and 1865. Patent No. 1416 in the volume of abridgments of 1873 (p. 182). Thompson, *Life of Lord Kelvin* vol. 1 p. 349 and vol. 2 p. 1275. *Transactions of the Institution of Engineers in Scotland* vol. 1 pp. 105 to 115. Type D for the prints and the patents; type R for the lives written later; type H for the lists of a biographer. The title of each paper is read on the page image before an episode prints it.

[^190-2]: The lives of Hirn, Napier and Zeuner rest on secondary sources (Hirn: born Monday 21 August 1815 at Logelbach, died Tuesday 14 January 1890; Napier: born Wednesday 12 September 1821 at Camlachie, died Saturday 13 December 1879; Zeuner: born Sunday 30 November 1828 at Chemnitz). A citation is not a relation. A use of work is not a relation. A printed note that answers another person is a printed act or a dispute. No letter, visit or joint act is documented between Rankine and Hirn, between Clausius and Rankine, between Clausius and Hirn, or between Clausius and Zeuner.

[^190-3]: The ten episodes follow the order of the dates of the work, except that 19.8 runs on to 1858 after 19.7.

[^190-4]: The words not used are in Part 4.4.

### Numbering of the chapter

- Equations: `\tag{19.k}`. Each episode has a fixed block of 60 numbers. A number of this file is fixed and is not moved. A writer who needs more takes a reserved number of the block, or a letter after a fixed number, for example (19.62a). Blocks do not overlap. **Free numbers are left in every block: the episodes of chapter 18 each needed 7 to 20 more.**
- The numbers of equations printed in a source (for example Clausius's (27), Pambour's (A)) are the source's own and are independent of the numbers (19.k).
- Notes: `[^19k-n]` in episode 19.k (k = 1 to 10), so `[^191-1]` is note 1 of episode 19.1 and `[^1910-4]` note 4 of episode 19.10; `[^190-n]` in the chapter head. Results of chapters 1 to 18 are cited as (n.k).
- Episode files: `ch19/ep191.md` to `ch19/ep1910.md`; scripts `code/ch19/ep19k_*.py`.

| Episode | Place, years | Order | Block | Fixed in this file |
|---|---|---|---|---|
| 19.1 | London, Liège, Edinburgh, 1839 to 1853 | 1 | (19.1) to (19.60) | (19.1) to (19.14) |
| 19.2 | Glasgow, London, 1853 to 1855 | 2 | (19.61) to (19.120) | (19.61) to (19.68) |
| 19.3 | London, 1853 to 1854 | 3 | (19.121) to (19.180) | (19.121) to (19.138) |
| 19.4 | Colmar, Mulhouse, 1853 to 1858 | 4 | (19.181) to (19.240) | (19.181) to (19.196) |
| 19.5 | Zürich, 1856 | 5 | (19.241) to (19.300) | (19.241) to (19.262) |
| 19.6 | Zürich, 1856 | 6 | (19.301) to (19.360) | (19.301) to (19.316) |
| 19.7 | Zürich, Berlin, Colmar, 1855 to 1865 | 7 | (19.361) to (19.420) | (19.361) to (19.370) |
| 19.8 | Glasgow, 1855 to 1858 | 8 | (19.421) to (19.480) | (19.421) to (19.428) |
| 19.9 | Glasgow, 1859 to 1860 | 9 | (19.481) to (19.540) | (19.481) to (19.494) |
| 19.10 | Glasgow, Colmar, 1859 to 1865 | 10 | (19.541) to (19.600) | (19.541) to (19.554) |

# Part 2. Equation blocks and situations by episode (frame for the episode writers)

Form of a block. S = statement with its status label. O = the original form with page (reading label). C = chapter symbols. D = data with source. G = gaps and flags. `[units.py §n]` = the section of `code/ch19/units.py` that checks the numbers (§0 constants and unit identities; §1 dates, weekdays, day counts; §2 Clausius 1856 Part 1; §3 Clausius 1856 Part 2; §4 Rankine 1854; §5 Rankine, Manual of 1859; §6 Pambour and Rankine, Trans. RSE 20; §7 Hirn). Each fixed line says PRINTED, RECOMPUTED, TEST or OCR only for each number. A number is PRINTED only if the evidence quotes it from a page image; a number that the evidence has from machine text only is OCR only. A writer may add reserved numbers and may not move a fixed number. A writer does not copy an inference of step 6 whose input is not printed. A writer reads the page image of every French or German quotation letter by letter before the episode prints it (D7). The leaf rules, as the step 6 reports give them: Clausius, *Annalen* 97 No. 3, leaf = page − 337, and No. 4, leaf = page − 513; Rankine, *Phil. Trans.* 144, leaf = page + 20; Rankine, *Trans. RSE* 20, leaf = page + 30 at pp. 180 to 200 and page + 42 at p. 575 (the two rules differ; a writer tests one leaf before using either); *Manual*, leaf = page + 3 for roman pages and page + 35 for Arabic pages (a writer tests one leaf); Hirn 1858, leaf = page + 11; patent abridgments, leaf = page + 58; Thompson vol. 1, leaf = page + 40, vol. 2, leaf = page − 548; Institution of Engineers in Scotland vol. 1, leaf = page + 17. No rule is given for Pambour 1839, Pambour 1848, Hirn's Bulletin, Hirn 1862 and Hirn 1865.

## Episode 19.1. Equation A: 1839 to 1853

**Situation.** Pambour's English book of 1839 prints on p. 103 the equation (A) of the work of the steam in the cylinder, and on p. 105 a second equation (B) that gives the speed. Eliminating P′ between them gives the equation (1) for the speed v. Rankine writes in *Trans. RSE* 20 p. 180 that his equation (50) "corresponds with Equation A. of M. DE PAMBOUR's theory" (OCR only for the exact words; the image decides). On pp. 182 to 183 he works an example with P₁ = 7200, P₂ = 648, P₃ = 576, c = 1/21, V₁ = 8.7825 and s = 7.877, and puts beside his result "Pambour 6,277,560". That number is the third column of Pambour's table of p. 198: a calculated Watt engine at 50 lb per sq in and cut-off 0.11. It is not an engine test. Rankine's table of p. 200 recomputes within rounding with three FLAG cells. Pambour names Wicksteed's Old Ford trial only in the Liège edition of 1848 (pp. 321 to 324). The book of 1839 does not name Wicksteed. Wicksteed's book of 1841 was not found. This episode closes the open question of chapter 17 on the Cornish datum (D8); it does not change `ch17/ep177.md`. The last paragraph of chapter 18 names the engine of p. 385; the first sentence of this episode takes up the engine by Equation (A) and does not repeat the last sentence of chapter 18 (D8, Part 3 join 0).

**(19.1)** S: Pambour's Equation (A) (PRINTED, p. 103, IMG for the page; the form is typed from the engines report). a(l′ + c)(n/q + P′){l′/(l′ + c) + log (l + c)/(l′ + c)} − (n/q) a l = R a l. [definition] O: Pambour 1839 p. 103. C: the chapter's letters are Pambour's. G: the writer copies the equation letter by letter from the image; units.py §6 checks the structure (admission term plus the work of expansion minus the counter-pressure), not the print. `[units.py §6]`

**(19.2)** S: Pambour's Equation (B) (OCR only for the form; page 105). S/(n + q P′) = v a (l′ + c)/l. [definition] G: the form is read on the image before it is printed. units.py §6 solves it for P′ and gets P′ = (S l/(v a (l′ + c)) − n)/q (RECOMPUTED). `[units.py §6]`

**(19.3)** S: Equation (1) (RECOMPUTED from (19.1) and (19.2), symbolic). v = (S/a)(1/(n + q R)){l′/(l′ + c) + log (l + c)/(l′ + c)}. The elimination of P′ is SymPy exact. [derivation] O: Pambour 1839 p. 105 or the page that gives (1) (the page is not named by the evidence; the writer reads it). `[units.py §6]`

**(19.4)** S: Rankine's (50) (PRINTED in outline, *Trans. RSE* 20 p. 180, IMG). R A u = W V₁ {P₁ (1/(1 − σ) − σ/(1 − σ) · s^(1 − 1/σ) − c s) − P₃ (1 − c) s}. [derivation inside the model] O: p. 180. G: the form is that of the Rankine report; the writer copies it from the image and checks the signs of the terms. The sentence "corresponds with Equation A." is quoted in the plan from p. 180; the writer checks the words on the image. `[units.py §6]`

**(19.5)** S: The brace of (19.4) (RECOMPUTED). P₁V₁ plus the work of expansion of P V^(1/σ) constant from V₁ to s V₁ equals P₁ V₁ (1/(1 − σ) − σ/(1 − σ) s^(1 − 1/σ)); checked for σ = 6/7 (steam, P V^(7/6)). [derivation inside the model] C: σ = 6/7 is the exponent of the example; a writer states it with the page. `[units.py §6]`

**(19.6)** S: The example of pp. 182 to 183 (PRINTED in the plan from the image; RECOMPUTED). P₁ = 7200, P₂ = 648, P₃ = 576, c = 1/21, V₁ = 8.7825; s = (7200/648)^(6/7) = 7.877 (printed 7.877, RECOMPUTED 7.877 ± .0005); P₁V₁ = 63,234 (printed); V₁(1 − c)s = 65.886 (printed); f V₁(1 − c)s = 72 × 65.886 = 4,744 (printed). **FLAG: the gross effect of one pound printed 112,004 (p. 183) against 111,996.4 (s = 7.877) and 111,996.2 (s exact); difference 8, 0.007 per cent.** [comparison by this book] G: the cause is not decided. `[units.py §6]`

**(19.7)** S: The chain of p. 183 (PRINTED; RECOMPUTED). 112,004 − 4,744 = 107,260; 107,260 × 62.5 = 6,703,750; 6,703,750 × 7/8 = 5,865,781.25 (printed 5,865,781). [derivation with numerical data] `[units.py §6]`

**(19.8)** S: Rankine's number beside Pambour's (PRINTED; RECOMPUTED). 6,277,560 / 5,865,781.25 = 1.0702; (6,277,560 − 5,865,781.25)/6,277,560 = 1/15.24. [comparison by this book] G: 6,277,560 is Pambour's calculated number (table of p. 198, third column), not a measured one. `[units.py §6]`

**(19.9)** S: Pambour's table of p. 198 (PRINTED, IMG; RECOMPUTED). u.E. per cubic foot of water = u.E./S with S = .927: 4,238,480 → 4,572,250 (l′/l = .50), 5,356,860 → 5,778,700 (.25), 5,819,300 → 6,277,560 (.11), each within 7. [derivation with numerical data] G: three FLAG cells of Rankine's table of p. 200 (not recomputed here; see Part 4); Pambour's u.E. per lb of coal 390,430 against 390,422 is not recomputed in units.py. `[units.py §6]`

**(19.10)** S: The Old Ford trial (PRINTED, Pambour 1848 pp. 321 to 324, IMG; RECOMPUTED). Observed 9.235, calculated 9.663 lb per sq in; 9.663 − 9.235 = 0.428; 0.428/9.235 = 4.63 per cent. Effective evaporation .813 × 19/20 = .772 (RECOMPUTED). 39,901 strokes of 7.91 ft in 58.5 hours give 89.92 ft per minute (RECOMPUTED, TEST: the inputs are those of the engines report). [measured finding] G: the first source (Wicksteed 1841) was not found. `[units.py §6]`

**(19.11)** S: Pambour's volume constants (PRINTED, IMG; not recomputed). 1839: m = 3,875,969, n = 163.84; Liège 1848: 4,100,000 and 250. Clausius's B and b of 1856 (p. 515) follow the numbers of 1848. [historical claim] G: the ratio of two printed numbers is the book's: 76/70 = 1.0857 is in units.py §6 from the engines report (Pambour 1839 p. vii, "76,000,000 against 70,000,000"); the writer reads p. vii and the plan's row for the duty of ten Cornish engines (70,000,000 foot-pounds per 84 lb bushel) on the image or drops the line. `[units.py §6]`

**(19.12)** S: The answer to the open question of chapter 17 (D8). Pambour's Equation (A) is on p. 103 of the English book of 1839; Rankine's equation corresponds with it by structure; the datum of Rankine's p. 183 is a calculated Watt engine; the Old Ford trial enters Pambour's book only in 1848; Wicksteed's book of 1841 was not found. The claim of the plan of chapter 17 that Clausius, *Annalen* 79 p. 391, has a Cornish datum is not supported (the page cites Pambour on the temperature of the steam that leaves a locomotive). [historical claim]

**(19.13)** S: The join date (RECOMPUTED). Thursday 19 January 1854 to Monday 24 April 1865 is 4113 days; Thursday 20 March 1856 to Monday 24 April 1865 is 3322 days. [historical claim] `[units.py §1]`

**(19.14)** S: The engine of 1853 and the date (RECOMPUTED). Patent No. 1416 of Thursday 9 June 1853 is 7 days after Rankine's election (Thursday 2 June 1853; day from a dictionary of biography, year from the obituary). The date of reading of *Trans. RSE* 20 pp. 180 to 183 is not known to the evidence; the writer reads the head of the volume. [historical claim] `[units.py §1]`

**Reserved numbers:** (19.15) to (19.60). **Consequence.** The chapter starts at an equation that Rankine says his own equation corresponds with, and at a number of his that is a calculation, not a test.

## Episode 19.2. Patents: 1853 to 1855

**Situation.** Rankine is elected a Fellow of the Royal Society on Thursday 2 June 1853. Seven days later, on Thursday 9 June 1853, patent No. 1416 of Napier and Rankine is dated: "Developing mechanical power by the action of heat on air" (abridgment, p. 182, IMG; the quotation is checked letter by letter on the image). A built engine is not documented; Tait writes "afterwards abandoned". The patent No. 2547 of 1854 of Thomson, Rankine and "J. Thomson" is for "electrical conductors for telegraphic communication", a stranded multiple conductor, abandoned (Thompson vol. 1 p. 349 and vol. 2 p. 1275, IMG). The day is not printed; a date between Saturday 2 and Tuesday 5 December 1854 is an inference from the numbering (H). The patent No. 401 of Friday 23 February 1855 (Rankine and John Thomson, machinery for laying cables) is a third joint act. **The usual story that the joint patent of 1854 is for a steam engine is not supported** (D3). A patent is a legal act of the persons named; it is not a relation (D4 and D19); the episode says so. "Napier" is James Robert Napier (D1). Who "J. Thomson" is stays H (D12).

**(19.61)** S: Days (RECOMPUTED). Thursday 2 June to Thursday 9 June 1853: 7. Thursday 9 June 1853 to Saturday 2 December 1854: 541; to Tuesday 5 December 1854: 544. Tuesday 5 December 1854 to Friday 23 February 1855: 80. [historical claim] `[units.py §1]`

**(19.62)** S: Patent No. 1416 (PRINTED, abridgment p. 182, IMG; p. 183 OCR only). Napier and Rankine, Thursday 9 June 1853, "Developing mechanical power by the action of heat on air"; the abridgment ends "[Printed, 1s. Drawings.]" (p. 183, OCR only). [historical claim] D: type D. G: the specification is not seen; no trial of a built engine is found.

**(19.63)** S: Patent No. 2547 (PRINTED, Thompson vol. 2 p. 1275, IMG; vol. 1 p. 349, IMG). Thomson, Rankine, "J. Thomson" (the print gives "Thomson (J.)"): electrical conductors; abandoned. [historical claim] D: type H (a biographer's list). G: the specification is not seen; the day is an inference from the numbering; the first name of "J. Thomson" is not printed (D12).

**(19.64)** S: Patent No. 401 (OCR only, Chronological Index and abridgment p. 467). Rankine and John Thomson, Friday 23 February 1855, machinery for laying cables, both of 59 St. Vincent Street. [historical claim] G: outside the questions of the book; one line at most.

**(19.65)** S: The inference of the person (H). "J. Thomson" is John Thomson, the engineer of 59 St. Vincent Street, and not James Thomson, William Thomson's brother (the plan, D12). `CH18-PLAN.md`, `ch18/BRIEF.md` and `ch18/ep188.md` line 111 write "James Thomson"; the main agent decides whether chapter 18 changes. The episode writes "J. Thomson" and the label H. [hypothesis]

**(19.66)** S: Napier's birth and death (SEC). Born Wednesday 12 September 1821 at Camlachie; died Saturday 13 December 1879; partner of R. Napier and Sons from 1853; his leaving the firm in 1857 or in 1859 stays open (D2). [historical claim] `[units.py §1]`

**(19.67)** S: What the patent of 1853 is not (D19). The episode says that the engine of 1853 is a hot-air engine and that the engine of 19.10 is a steam engine built by Napier in 1859 or before; it does not write that the steamer's engine is the patent engine. [historical claim]

**(19.68)** S: The thanks of the *Manual* (PRINTED, preface p. vi, IMG; the page is the plan's). "MR. JAMES R. NAPIER" and "MESSRS. R. NAPIER & SONS" are separate entries. [historical claim] G: the writer reads the exact words on the image.

**Reserved numbers:** (19.69) to (19.120). **Consequence.** The chapter says that one patent is for a hot-air engine and one for wires, and that neither is a trial of the theory.

## Episode 19.3. A cycle with a number in it: 1853 to 1854

**Situation.** Rankine's paper (*Phil. Trans.* 144 pp. 115 to 175) is received on Monday 5 December 1853 and read on Thursday 19 January 1854, 45 days later (a date of chapter 18). The engine part is pp. 136 to 173. Art. 21 (p. 137) defines "Efficiency". Arts 43 and 44 (pp. 163 to 165) give the closed cycle of saturated water vapour between 140 and 40 degrees C with 100/412.5 = 0.2424, a duty of 171,484.75 foot-pounds per pound of water and an expansion ratio of 32.25. The engine of the table of p. 171 gives 0.1413 and "about 2.34 lbs. of coal". Art. 41 (p. 162) prints 0.288 where the natural logarithm of 412.5/312.5 is 0.2776, and p. 159 prints 0.0502 where the quotient is 0.0520. A second function Φ = kF with divisor (τ − κ) is on p. 149. The priority sentence "contemporaneously and independently, by M. CLAUSIUS and myself, about four years since" is on p. 166 (art. 45), and the ledger row for the *Manual* gives p. 165: the page image decides. The *Manual* writes (τ₁ − τ₂)/τ₁ for any fluid with no number (19.9).

**(19.121)** S: The function F (PRINTED, art. 10, p. 126, IMG). F = ∫dH/Q, with Q the "actual heat". [definition] O: p. 126. C: H heat, Q actual heat. `[units.py §4]`

**(19.122)** S: The hypothesis of the actual heat. Q = k(τ − κ) (chapter 18, 18.5). [hypothesis] G: not a measured fact; κ is 272.5 in 1853 and 1854 (§4).

**(19.123)** S: The second function (PRINTED, p. 149, IMG). Φ = k F, with the divisor (τ − κ). [definition] G: the *Manual*'s φ is not this Φ. `[units.py §4]`

**(19.124)** S: H = Q dF for an isothermal change (RECOMPUTED, symbolic). For two isothermals at τ₁ and τ₂ between the same two adiabatics dF is the same, so the heat taken in at τ₁ is H₁ = k(τ₁ − κ) dF and the heat given out at τ₂ is H₂ = k(τ₂ − κ) dF. [derivation inside the model] `[units.py §4]`

**(19.125)** S: The efficiency (RECOMPUTED, symbolic). (H₁ − H₂)/H₁ = (τ₁ − τ₂)/(τ₁ − κ). [derivation inside the model] O: art. 41 to 44 (the print's equation numbers are read on the image). `[units.py §4]`

**(19.126)** S: κ = 0 (RECOMPUTED, symbolic). The efficiency is (τ₁ − τ₂)/τ₁. The plan quotes "Mayer's hypothesis" on p. 147 (OCR only for the page). [derivation inside the model] G: the writer reads p. 147 before naming Mayer. `[units.py §4]`

**(19.127)** S: The number 0.2424 (PRINTED, p. 165, IMG; RECOMPUTED). 140 + 272.5 = 412.5; 40 + 272.5 = 312.5; (140 − 40)/412.5 = 0.2424 (exact 0.24242). [derivation with numerical data] `[units.py §4]`

**(19.128)** S: The duty (PRINTED, p. 165; RECOMPUTED). 0.2424 × 707,445.36 = 171,484.75 (printed 171,484.75; computed 171,484.76). 258.1/8.004 = 32.25 (printed). [derivation with numerical data] `[units.py §4]`

**(19.129)** S: **FLAG: art. 41 (p. 162).** Printed 402.624 = 8.2075 × 49.055 and 402.624/1398 = 0.288. The natural logarithm of 412.5/312.5 is 0.2776; 1398 × 0.2776 = 388.13. The book does not choose between a misprint of 0.2776 and another definition. [comparison by this book] D: type D. `[units.py §4]`

**(19.130)** S: **FLAG: the area with 0.288 and with 0.2776.** 1398 × (412.5 − 312.5 × (1 + 0.288)) = 13,980 (printed on p. 162); with the logarithm 18,510 (the plan's number; RECOMPUTED 18,509.6); ratio 1.324. [comparison by this book] G: TEST: the form of the area is the plan's and is read on the image. `[units.py §4]`

**(19.131)** S: **FLAG: p. 159.** Printed 0.0502; the quotient is 0.0520 (the inputs are on p. 159; the writer reads them). [comparison by this book] G: not in units.py (the inputs are not given in the evidence of this stage).

**(19.132)** S: The engine of the table of p. 171 (PRINTED; RECOMPUTED). 2818 + 68,601 + 48,250 = 119,669; 119,669/847,245 = 0.14124 (printed 0.1413); 0.1413 × 6,000,000 = 847,800; 1,980,000/847,800 = 2.34 (1,980,000 is not printed; it is 33,000 × 60). [derivation with numerical data] G: **FLAG of 0.00006** between the printed 0.1413 and 0.14124; the quotient rounds to 0.1412. `[units.py §4]`

**(19.133)** S: The other zero (TEST, not printed). With the zero of the *Manual*, 100/(140 + 274) = 100/414 = 0.2415 against 0.2424; difference 0.0009. [comparison by this book] G: the print of 1854 does not compute 0.2415. `[units.py §4]`

**(19.134)** S: Units (RECOMPUTED). 272.5 × 9/5 = 490.5 (p. 149, to be read); 1398/1389.6 = 1.0060. [comparison by this book] `[units.py §0, §4]`

**(19.135)** S: Days (RECOMPUTED). Monday 5 December 1853 to Thursday 19 January 1854: 45; Thursday 9 June 1853 to Thursday 19 January 1854: 224; Thursday 9 June 1853 to Monday 5 December 1853: 179. [historical claim] `[units.py §1]`

**(19.136)** S: The priority sentence (PRINTED, p. 166, art. 45, IMG, p. 165 in one row). "contemporaneously and independently, by M. CLAUSIUS and myself, about four years since". [historical claim] D: type D. G: **p. 166 or p. 165**; the quotation is checked letter by letter on the image; the episode writes the date of reading (D9), not who was first.

**(19.137)** S: The words not used (D9, D10, D11). "Entropy", "Rankine cycle", "kelvin". The episode writes "the cycle of art. 43 of 1854" and shows the divisor of each print: Q in 1853 and 1854, (τ − κ) in Φ, τ in the *Manual*. [historical claim]

**(19.138)** S: The links to other episodes. The divisor τ and the efficiency of the *Manual* are in 19.9; the Admiral and the Thetis in 19.10; Clausius's footnote on Rankine in 19.5. [historical claim]

**Reserved numbers:** (19.139) to (19.180). **Consequence.** The cycle of 1854 gives 0.2424 for a stated pair of temperatures, and two printed numbers of the same paper do not recompute.

## Episode 19.4. Colmar: 1853 to 1858

**Situation.** Hirn measures the heat given to the steam and the heat taken by the condensing water of an engine and says that heat disappears during expansion (1858 pp. 21 and 22, IMG). His letter of Saturday 21 October 1854 lists Regnault, Mayer and Joule (secondary source). His memoir is read at Mulhouse on Wednesday 25 April 1855 and printed in October 1855 (Bulletin 133; p. 139, footnote: "Ce phénomène singulier a été en quelque sorte prévu analytiquement par M. Clausius" — the accents are not confirmed; the image decides). It reports steam falling below saturation and forming water in a glass tube and in a Woolf engine without a jacket (pp. 138 to 140). The balance of 1858 and 1865 is q₀ = π₀(606.5 + 0.305 t + c S − f), q₁ = Π (f − i), δq = q₀ − q₁. Later Hirn writes (1865 p. 140) that he put the partial condensation beyond doubt "en 1853", "avant d'avoir eu connaissance" of Rankine and Clausius. That is a claim, not decided (D9). Hirn's life rests on secondary sources (D18).

**(19.181)** S: The balance of heat (PRINTED, 1858 p. 21 and 1865 pp. 44 to 46, IMG). q₀ = π₀(606.5 + 0.305 t + c S − f); q₁ = Π (f − i); δq = q₀ − q₁. Hirn's N = P(606,5 + 0,305 t + (T − t) 0,45 − f) A of 1858 p. 21 has the coefficient 0,45. [definition] O: 1858 p. 21; 1865 pp. 44 to 46. `[units.py §7]`

**(19.182)** S: The three coefficients of S. 0.45 (1858 p. 21); 0.5 (1865 p. 44; the brief; used in the cases 1A, 1B, 1C, 2A); 0.44 (1865 pp. 45 and 46; cases 2B, 3A, 3B). [historical claim] G: the writer reads the three pages; the coefficient 0.5 of the brief against 0.44 in cases 2B, 3A and 3B is a FLAG. `[units.py §7]`

**(19.183)** S: Case 1A (PRINTED, 1865 p. 44; RECOMPUTED). π₀ = 0.34554, Π = 5.8401, f = 37.28, i = 5.1, S = 91.7, t = 148.3; printed q₀ 228.16, q₁ 187.82, δq 40.34. Recomputed q₀ = 228.161 and q₁ = 187.934 (+0.114 against the print). 228.16 − 187.82 = 40.34. [derivation with numerical data] G: **FLAG: q₁ of 1A differs by 0.114.** `[units.py §7]`

**(19.184)** S: Case 1B (p. 44). π₀ = 0.41111; f = 44.2; printed q₀ 268.61, q₁ 228.35, δq 40.26. Recomputed q₀ = 268.612, q₁ = 228.348. 268.61 − 228.35 = 40.26. [derivation with numerical data] `[units.py §7]`

**(19.185)** S: Case 1C (p. 44, S = 0). π₀ = 0.46927, Π = 6.0912, f = 42.51, i = 5.03; printed q₀ 286.38, q₁ 228.3, δq 38.08. Recomputed q₀ = 285.889 (−0.491), q₁ = 228.298. **FLAG: 286.38 − 228.3 = 58.08, not 38.08.** [derivation with numerical data] `[units.py §7]`

**(19.186)** S: Cases 2A and 2B (p. 45, P = 5 atm, F = 8700 kgm per second = 116 horse-power, S = 93, t = 152.2). 2A: π₀ = 0.23548, f = 25.05, i = 3.2; printed q₀ 158.81, q₁ 128.3, δq 30.51; recomputed q₀ = 158.801. 2B: π₀ = 0.32307, f = 34.323; printed q₀ 214.88, q₁ 182.75, δq 32.13 (the print writes 0.44 × 93 here); recomputed q₀ = 213.070 (−1.810). [derivation with numerical data] G: **FLAG: 2B.** `[units.py §7]`

**(19.187)** S: Cases 3A and 3B (p. 46, P = 3.75 atm, F = 90 horse-power = 6750 kgm per second, t = 142). 3A: π₀ = 0.1902, f = 27.03, i = 9 in the data and 8.67 in q₁ as printed, S = 100; printed q₀ 127.96, q₁ 106.81, δq 21.5; recomputed q₀ = 126.822, q₁ = 106.736. **FLAG: 127.96 − 106.81 = 21.15, not 21.5.** 3B: π₀ = 0.229, f = 31.54, i = 9.24, S = 93; printed 152.23, 129.65, 22.58; recomputed q₀ = 150.955. The text of p. 46 prints "0 kil,24554" for the first steam weight where the data of p. 44 print 0,34554 (OCR only for p. 46). [derivation with numerical data] `[units.py §7]`

**(19.188)** S: The list of rows that differ by more than 0.011 (RECOMPUTED). 1A (q₁), 1C, 2B, 3A, 3B. The cause is not decided; the coefficient of S and the printed t are two candidates. [comparison by this book] `[units.py §7]`

**(19.189)** S: Hirn's own comparison (PRINTED, pp. 44 to 45). The steam spent rises 0.34554 → 0.41111 → 0.46927 kg per second while δq stays 40.34, 40.26 and 38.08 (printed). [measured finding] `[units.py §7]`

**(19.190)** S: F/δq (COMPUTED BY THIS BOOK; TEST). 11,250/40.34 = 278.9; 11,250/40.26 = 279.4; 11,250/38.08 = 295.4; 8,700/30.51 = 285.2; 8,700/32.13 = 270.8 kgm per calorie. F = 150 × 75 = 11,250; 116 × 75 = 8,700; 90 × 75 = 6,750 kgm per second. Hirn prints no equivalent on pp. 44 to 47, and says on p. 47 that F was measured only in part. [comparison by this book] G: the quotients are not equivalents. `[units.py §7]`

**(19.191)** S: The balance and Clausius's equation (VII) (RECOMPUTED, symbolic). For dry steam, m₂ r₂/T₂ = r₁/T₁ − c ln(T₂/T₁), the form Hirn uses (p. 140) is the same quantity written with ln(T₁/T₂). [derivation inside the model] G: the writer reads p. 140. `[units.py §7]`

**(19.192)** S: Days (RECOMPUTED). Thursday 19 January 1854 to Wednesday 25 April 1855: 461. Wednesday 25 April 1855 to Thursday 20 March 1856: 330. [historical claim] `[units.py §1]`

**(19.193)** S: Hirn's numbers of 1858 p. 26 (OCR only). 1/0.002691 = 371.6 (mean of table A); 1/0.00262 = 381.2 and 1/0.00278 = 359.7; 400 × 0.28 = 112; 112 × 1.8 = 201.6; 201.6/371.6 = 0.542; 0.985 = 1 − 0.015. [derivation with numerical data] G: OCR only for pp. 26 and 34. `[units.py §7]`

**(19.194)** S: Hirn's claim and his footnote (PRINTED, 1865 p. 140; Bulletin p. 139). "en 1853", "avant d'avoir eu connaissance"; footnote of 25 April 1855 on Clausius. [historical claim] G: the two do not agree in time; the episode states both and does not decide (D9).

**(19.195)** S: What the episode does not do. It does not say that Hirn "anticipated" Clausius or Rankine, and it does not use the word "tie" for the footnote. The 1858 Table D is not legible. [historical claim]

**(19.196)** S: Hand-forward. Hirn's 432 against Joule's 424 is in 19.10. [historical claim]

**Reserved numbers:** (19.197) to (19.240). **Consequence.** The episode shows a balance of heat of one engine in three settings and five printed rows that do not recompute.

## Episode 19.5. Two numbers and a letter: 1856

**Situation.** Clausius, *Annalen* 97 No. 3, pp. 441 to 476 (the head prints no date and no place). The paper starts from (I) Q = A W and (II) ∫dQ/T = −N, with T = 273 + t (p. 448). It derives the work of a closed cycle with feed pump with liquid M − m₁ and no clearance or wall exchange (pp. 465 to 467) as (X) and (XI), and a series (27) with a factor between 1/2 and 1. It names the "vollkommene Maschine" (p. 473) and prints (T₁ − T₀)/T₁ = 0,157, 0,236, 0,287 for 110, 150 and 180 degrees and 0,746 for a fire of 1000 degrees C (p. 474). It says that the full fall of temperature needs a 26-fold expansion against 3 to 4-fold in use and at most 10-fold (pp. 475 to 476). A footnote on pp. 469 to 470 says that Clausius lectured at Berlin in summer 1854, saw Rankine's paper at the beginning of 1855, and gives up the priority for "die vorstehenden Gleichungen" (type R for the lectures). The number ends "(Schluss im nächsten Heft.)" (the umlaut is checked on the image). The letter of Thursday 20 March 1856 to the *Phil. Mag.* names no engine (chapter 18). The paper does not use the word "Entropie" (OCR 0 hits) and has no word for work divided by heat. The paper has no test against a real engine.

**(19.241)** S: (I) and (II) (PRINTED, pp. 441 to 452; the form is Clausius's). Q = A W; ∫dQ/T = −N. [definition] O: *Annalen* 97 p. 444 fn. 1 cites Bd. XCIII p. 481 (chapter 18). `[units.py §2]`

**(19.242)** S: T = 273 + t (PRINTED, p. 448). [definition] C: T = 273 + t is the divisor; 1/A = 423,55 kgm (p. 463).

**(19.243)** S: (2) (RECOMPUTED, symbolic). W = (1/A)(Q₁ − T₀ J₁ − T₀ N) with J₁ = ∫₀^{Q₁} dQ/T. [derivation] O: p. 452 (the print's number and form are read on the image). `[units.py §2]`

**(19.244)** S: (3) (RECOMPUTED). With N = 0: W = (1/A)(Q₁ − T₀ J₁). The difference of (2) and (3) is −(T₀/A) N. [derivation] `[units.py §2]`

**(19.245)** S: (4) (RECOMPUTED). With J₁ = Q₁/T₁ and N = 0: W = (Q₁/A)(T₁ − T₀)/T₁. [derivation inside the model] `[units.py §2]`

**(19.246)** S: The five works (18) to (22) (RECOMPUTED, symbolic). The works of the five parts of the cycle sum to (X): W = (1/A)(m₁ r₁ − m₂ r₂ + M c (T₁ − T₂)) + m₂ u₂ (p₂ − p₀). [derivation] G: the print's numbers (18) to (22) are read on pp. 465 to 467. `[units.py §2]`

**(19.247)** S: (VII) and (XI) (RECOMPUTED, symbolic). m₂ r₂ = T₂ (m₁ r₁/T₁ − M c ln(T₂/T₁)); at T₂ = T₀ the work is W = (1/A)[m₁ r₁ (T₁ − T₀)/T₁ + M c (T₁ − T₀ + T₀ ln(T₀/T₁))]. The same (XI) follows from (3) with Q₁ = m₁ r₁ + M c (T₁ − T₀). [derivation inside the model] O: pp. 466 to 471. G: the writer copies (VII) and (XI) from the image; the chapter's form above is the book's. `[units.py §2]`

**(19.248)** S: The series (27) (RECOMPUTED, SymPy). f(z) = 1 + ((1 − z)/z) ln(1 − z) = Σ z^n/(n(n + 1)) to z⁷; Σ 1/(n(n + 1)) = 1; S(z) = f(z)/z lies between 1/2 and 1. [derivation] O: (27) p. 470 or the page on the image. `[units.py §2]`

**(19.249)** S: The bound (PRINTED, p. 474, IMG; RECOMPUTED). (T₁ − T₀)/T₁ = 0,157; 0,236; 0,287 for t₁ = 110, 150, 180 with t₀ = 50; 0,746 for 1000 degrees; computed 0.1567, 0.2364, 0.2870 and 0.7463 (rounded to three decimals they equal the print). The fire bound is 4.76 times the 110-degree bound. [derivation with numerical data] `[units.py §2]`

**(19.250)** S: The cycle in numbers (COMPUTED BY THIS BOOK; TEST). With r = 607 − 0,708 t and c = 1,0130 (inputs of Part 2, pp. 541 and 545) and 1/A = 423,55: Q₁ = 589.9, 602.1, 611.25 calories; W′ = 37,239, 55,672, 67,192 kgm; W′/(Q₁/A) = 0.1490, 0.2183, 0.2595; S(z) = 0.5284, 0.5448, 0.5562 for t₁ = 110, 150, 180. The paper prints no such work for Part 1. [comparison by this book] G: the inputs of Part 2 are used for a cycle of Part 1; the table shows the work, not a test. `[units.py §2]`

**(19.251)** S: The engine without expansion (RECOMPUTED, symbolic). (X) at T₂ = T₁ with m₂ r₂ = m₁ r₁, m₂ u₂ = m₁ u₁, p₂ = p₁ gives (23): W′ = m₁ u₁ (p₁ − p₀). [derivation] `[units.py §2]`

**(19.252)** S: Layer 2: the loss from incomplete expansion (COMPUTED BY THIS BOOK). With m₂ r₂ from (VII), N(T₂) = (Q₁ − A W)/T₀ − J₁ is zero at T₂ = T₀ with no pressure term, and ∂N/∂(m₂ u₂ (p₂ − p₀)) = −A/T₀. [derivation inside the model] G: the print says the loss follows from N and does not compute it (p. 529); the book adds the form above and says so. The words "unvollständige Expansion" are in Part 2 (pp. 529 and 551), not in the statement of p. 444 (D14). `[units.py §2]`

**(19.253)** S: Tables 1 to 3. Table 1: m/M = 1; 0,956; 0,911; 0,866; 0,821; 0,776 from 150 to 25 degrees; v/v₁ = 25,7 at 50 degrees from 150, against 29,7 by the usual assumption (the plan; the page is read on the image). 25,7 rounds to 26. Tables 2 and 3 need Regnault's data, which the print does not give; they are not recomputed. [measured finding] G: the numbers are the plan's; each is read on the image before it is printed. `[units.py §2]`

**(19.254)** S: The gas assumption and the gap at T₂ = T₀ (D14). The paper restates the assumption of 1850 (p. 443; chapter 17, (17.31)) and says the cycle with T₂ = T₀ is reversible (p. 471). The proof of N = 0 there is not given in the print. [derivation inside the model] G: the gap is named; the blotted digit in "März 1851" on p. 443 is read on the image.

**(19.255)** S: The footnote on pp. 469 to 470 (PRINTED, IMG; type R for the lectures). Clausius lectured at Berlin in summer 1854, saw Rankine's paper at the beginning of 1855 and gives up the priority for "die vorstehenden Gleichungen". [historical claim] G: the quotation is checked letter by letter; the episode writes the dates of the two papers (Rankine read Thursday 19 January 1854; Clausius's number of March 1856) and does not decide (D9). Also cited: p. 442, p. 453.

**(19.256)** S: The print dates. The paper is in *Annalen* 97 No. 3 (March 1856) and No. 4 (April 1856); the English print is in the *Phil. Mag.* ser. 4 vol. 12 pp. 241, 338, 426 (October to December 1856). Chapter 18 hands forward "October and December 1856" (the English print): the first printing is in the *Annalen*. Thursday 20 March 1856 is the date of the letter, not of the paper. [historical claim] `[units.py §1]`

**(19.257)** S: The words not used. "Entropie" (OCR 0 hits), "Wirkungsgrad", "Nutzeffect" are not in the paper; the episode writes "work divided by Q₁" only as the book's own quotient. [historical claim]

**(19.258)** S: Days (RECOMPUTED). Thursday 19 January 1854 to Thursday 20 March 1856: 791. [historical claim] `[units.py §1]`

**(19.259)** S: The cycle of Part 1 against the engine of Part 2. Part 1 has no clearance and no liquid in the cylinder; Part 2 adds them (19.6). [historical claim]

**(19.260)** S: A check of the sum 1/(n(n + 1)). The sum is 1 (SymPy, exact). [derivation] `[units.py §2]`

**(19.261)** S: Hand-forward. Clausius's footnote on pp. 469 to 470 and Rankine's words of 1858 (19.8) are two printed acts; the episode does not call either a tie. [historical claim]

**(19.262)** S: No test. The print has no test against a real engine; the only measurement named in Part 2 is two speed ratios of one experiment of Pambour (1,275 : 1 and 1,70 : 1, p. 547). [historical claim]

**Reserved numbers:** (19.263) to (19.300). **Consequence.** The paper computes the work of an engine and the bound of a perfect machine and tests neither against an engine.

## Episode 19.6. Pambour in new letters: 1856

**Situation.** Clausius, *Annalen* 97 No. 4, pp. 513 to 558 (April 1856). Part 2 restates Pambour's theory in Clausius's symbols ((28) to (35), (XII)). A footnote on p. 520 names Helmholtz's report of 1850 and 1851; the report was not read. The paper then treats the cycle with clearance and entrained liquid ((36) to (45), (XIII), (XIV)) and the mean pressure and counter-pressure ((XV) to (XVII)). It prints W = 14990 and 14450 kgm at the smallest V (0,3637 and 0,3690) against Pambour's 16000 and 15200, and a table of g with 161 rows (pp. 555 to 558; Regnault's p(t), Moritz's correction; c = 1,0130; r = 607 − 0,708 t). Friction is in (58); no number is given for the useful work. The paper does not test against an engine and does not compute the loss from incomplete expansion (p. 529). The English print is in the *Phil. Mag.* ser. 4 vol. 12 pp. 241, 338, 426 (October to December 1856; OCR only; the volume shows no licence label and is read as text, D6). Joule's note of Monday 20 October 1856 and Clausius's reply of Sunday 16 November 1856 are told in chapter 18; this episode cites them in one line (D13).

**(19.301)** S: Pambour's volume law in Clausius's symbols (PRINTED in form, (29), p. 517, IMG; the chapter's form is RECOMPUTED). For m kg of steam in the volume v the pressure is p = m B/v − b. [definition] O: (29), v = B/(b + p) per unit mass (the printed form is read on the page). C: B and b are Pambour's constants of the volume law. `[units.py §3]`

**(19.302)** S: (32) (RECOMPUTED, SymPy). W₂ = ∫ p dv from e v′ to v′ = m B ln(1/e) − v′(1 − e) b. [derivation inside the model] O: (32). `[units.py §3]`

**(19.303)** S: (31) (RECOMPUTED, SymPy). W₁ = (m B/(e v′) − b)(e − ε) v′ = m B (e − ε)/e − v′ (e − ε) b. [derivation inside the model] O: (31). G: the symbols e (cut-off) and ε (clearance) are read on the image. `[units.py §3]`

**(19.304)** S: B and b against Pambour (PRINTED, p. 515, IMG; not recomputed). Clausius's B and b follow Pambour's volume constants of 1848 (4,100,000 and 250), not those of 1839 (3,875,969 and 163.84). [comparison by this book] G: the writer reads p. 515 and the plan's D17; the numbers B = 20000 and b = 1200 are not confirmed in the evidence and are not used.

**(19.305)** S: The numbers of the cycle (PRINTED, pp. 545 to 552, IMG; RECOMPUTED differences). Smallest V 0,3637: 14990 against Pambour 16000 (1010 kgm, 6.74 per cent of Clausius's number). Smallest V 0,3690: 14450 against 15200 (750, 5.19 per cent). Condenser, V = 1,5: 31080 against 32640 (1560, 5.02 per cent). [comparison by this book] G: the numbers are those of a computation, not of a measurement. `[units.py §3]`

**(19.306)** S: The two speed ratios (PRINTED, p. 547). 1,275 : 1 and 1,70 : 1; their difference is 0.425; the ratio 1,70/1,275 = 1.3333. They are the only measurement named in Part 2. [measured finding] G: the experiment is one of Pambour's; the page is read on the image. `[units.py §3, §6]`

**(19.307)** S: The heat of vaporization (PRINTED, p. 542 and (52), IMG). The number 606,5 is printed on p. 542 and r = 607 − 0,708 t in (52). **FLAG: 606,5 against 607.** 0,305 − 1,013 = −0,708; at t = 100, 606,5 + 0,305 t − 1,013 t = 535.7 and 607 − 0,708 t = 536.2 (RECOMPUTED; the print's value at t = 100 is read on the page). [comparison by this book] `[units.py §2]`

**(19.308)** S: **FLAG: three condenser rows** differ from the recomputed work by 17 to 57 kgm (0,05 to 0,19 per cent). Ten of 13 rows of W are within 6 kgm (the step 6 script `wcheck.py`; not rerun). [comparison by this book] G: not in units.py; the rows are on pp. 548 to 552.

**(19.309)** S: The table of g (PRINTED pp. 555 to 558, IMG). 161 rows; c = 1,0130. [measured finding] G: the table needs Regnault's data, which chapter 14 gives; it is not recomputed.

**(19.310)** S: Days (RECOMPUTED). Thursday 20 March 1856 to Monday 12 May 1856: 53; to Monday 20 October 1856: 214; Monday 20 October to Sunday 16 November 1856: 27; Thursday 20 March 1856 to Sunday 22 March 1857: 367. [historical claim] `[units.py §1]`

**(19.311)** S: The loss that is not computed (D14). The words "unvollständige Expansion" are in Part 2 (pp. 529 and 551) and not in the statement of p. 444; the loss is said to follow from N and is not computed (p. 529). The book's own computation is (19.252). [historical claim]

**(19.312)** S: Friction (58). The print has no number for the useful work, so the ratio of useful work to heat is not in the paper. [historical claim]

**(19.313)** S: The footnote of p. 520 (PRINTED, IMG). Helmholtz's report of 1850 and 1851 is named; the report was not read, and the Fortschritte volumes of 1855 and 1856 were not found. [historical claim]

**(19.314)** S: The builder of the "double-vapour engine" of p. 446 (OCR only). Du Tremblay is named in the literature; no name appears on pp. 441 to 446. [historical claim] G: the writer does not name a builder.

**(19.315)** S: The English print and the first printing. The *Annalen* of March and April 1856 print first; the *Phil. Mag.* 12 prints the English version from October 1856. [historical claim]

**(19.316)** S: Hand-forward. The comparison with Pambour (19.305) uses Pambour's theory of 19.1; Zeuner's book and Hirn's French version of 1862 are in 19.9 and 19.10. [historical claim]

**Reserved numbers:** (19.317) to (19.360). **Consequence.** The paper puts Pambour's engine in Clausius's symbols and finds numbers 5 to 7 per cent lower than Pambour's own, without a test against an engine.

## Episode 19.7. A judge and a candidate: 1855 to 1865

**Situation.** Clausius has been at Zürich since his call of Wednesday 29 August 1855 (OCR only). On Sunday 22 March 1857 he signs a report on Hirn's essay, printed in Hirn 1858 pp. 126 to 138: "l'auteur est tombé dans une singulière et manifeste erreur" about the work of expansion. The commission (du Bois-Reymond, Clausius, Wilhelmy) proposes "les 250 thalers d'or" and asks Hirn to reduce his results again "d'après les principes exacts de la théorie mécanique de la chaleur" (Berlin, Friday 10 July 1857). Du Bois-Reymond writes to Hirn on Monday 13 July 1857. Hirn answers in chapter X of 1858 (OCR only). In 1865 (p. 140) Hirn names "MM. Clausius et Rankine". **These are printed acts (D4). No letter, visit or joint act of Clausius and Hirn is documented.**

**(19.361)** S: Days (RECOMPUTED). Wednesday 29 August 1855 to Sunday 22 March 1857: 571. Wednesday 25 April 1855 to Sunday 22 March 1857: 697. Sunday 22 March 1857 to Friday 10 July 1857: 110. Wednesday 25 April 1855 to Friday 10 July 1857: 807. Friday 10 July to Monday 13 July 1857: 3. [historical claim] `[units.py §1]`

**(19.362)** S: The sentence of the report (PRINTED, Hirn 1858 p. 132, IMG; the accents were compared on the image by the S6c agent). "l'auteur est tombé dans une singulière et manifeste erreur". [historical claim] D: type D. G: the writer checks the letters again (D7).

**(19.363)** S: The proposal (PRINTED, 1858 p. 138, IMG). "les 250 thalers d'or"; "d'après les principes exacts de la théorie mécanique de la chaleur". [historical claim] G: **the accent of "thalers" is not certain; the date "22" on p. 138 is blurred.** The writer reads both on the image.

**(19.364)** S: The letter of Monday 13 July 1857 (SEC, OCR). Du Bois-Reymond to Hirn. [historical claim] G: type R or H; the source is a secondary one.

**(19.365)** S: Hirn's priority statement (PRINTED, 1865 p. 140, IMG). Partial condensation put beyond doubt "en 1853", "avant d'avoir eu connaissance" of Clausius and Rankine. [historical claim] G: against his footnote of 25 April 1855 (Bulletin p. 139): D9.

**(19.366)** S: Hirn's m₁ (PRINTED, 1865 p. 140, IMG; RECOMPUTED). m₁ = (372.85/536.5)(464.3/472.85 + 1.026 ln(47285/37285)) printed 0.85165 and 1 − m₁ = 0.14835; recomputed 0.85182 and 0.14818. 372.85 = 272.85 + 100, 472.85 = 272.85 + 200. [derivation with numerical data] G: **FLAG of 0.00017 between 0.85165 and 0.85182.** `[units.py §7]`

**(19.367)** S: The same quantity in Clausius's symbols (RECOMPUTED, symbolic). For dry steam, m₂ r₂/T₂ = r₁/T₁ − c ln(T₂/T₁). [derivation inside the model] `[units.py §7]`

**(19.368)** S: Three statements side by side (D9). Rankine: "contemporaneously and independently" (1854 p. 166; *Manual* art. 283); Clausius: priority for the equations given up (1856 pp. 469 to 470); Hirn: "en 1853" (1865 p. 140). The order of the acts is not decided. [historical claim]

**(19.369)** S: The paper of 1863. Clausius answers Hirn in *Annalen* 120 (chapter 18). This episode cites it in one line and does not retell it (D21). [historical claim]

**(19.370)** S: What the episode does not say. It does not write "Hirn anticipated Clausius", does not call the report or the claim a tie, and does not give the du Bois-Reymond letter more weight than a secondary source. [historical claim]

**Reserved numbers:** (19.371) to (19.420). **Consequence.** The chapter shows two printed acts between two men who have no documented contact.

## Episode 19.8. The Chair and the Institution: 1855 to 1858

**Situation.** Rankine's commission as Regius Professor is dated Wednesday 7 November 1855 (the commission itself not seen; secondary sources). His inaugural discourse is of Monday 10 December 1855 (Tait only; OCR). The Institution of Engineers in Scotland holds its general meeting on Friday 1 May 1857 and its first meeting with Rankine as President on Wednesday 28 October 1857; Napier is a Vice-President in 1858 to 1859 (OCR only). Napier asks Rankine and Thomson for advice on the power to propel ships; Rankine writes in August 1858 "on the 23rd of December, 1857, I communicated ..." (the *Phil. Mag.* page was not opened; the text is at second hand). Rankine's words on Clausius's credit are printed under "The Seventh Meeting ... Wednesday, 31st March, 1858" (pp. 105, 114, 115, IMG). The meeting for office-bearers is of Wednesday 14 April 1858 (not read on the page).

**(19.421)** S: Days (RECOMPUTED). Wednesday 7 November 1855 to Friday 1 May 1857: 541. Friday 1 May to Wednesday 28 October 1857: 180. Wednesday 28 October to Wednesday 23 December 1857: 56. Wednesday 23 December 1857 to Wednesday 31 March 1858: 98. Wednesday 31 March to Wednesday 14 April 1858: 14. [historical claim] `[units.py §1]`

**(19.422)** S: The offices (OCR only). Rankine President of the Institution from 28 October 1857 to 1859; Napier Vice-President 1858 to 1859. A common office is a joint office. It is not evidence of a personal relation. [historical claim] G: the lists are OCR only.

**(19.423)** S: Napier's request (PRINTED, *Proc. R. S.* 21 p. ii, IMG; Tait p. xxxiii OCR only). Rankine and Thomson are asked for advice on the power to propel ships; no answer of Thomson was found. [historical claim] G: the date "23 December 1857" is Rankine's own, in a letter of August 1858 read at second hand.

**(19.424)** S: Rankine's words on Clausius (PRINTED, Institution *Transactions* 1 p. 115, IMG). The speaker is "The PRESIDENT". The wording is read on the page image; the evidence of this stage gives no quotation. [historical claim] G: D20: the print stands under the Seventh Meeting of Wednesday 31 March 1858 by position, and its own head says the discussion is on papers "read at the preceding meeting"; the episode writes "in the discussion printed under the Seventh Meeting of Wed. 31 Mar. 1858".

**(19.425)** S: The chair and the date of the commission. Wednesday 7 November 1855 (OCR only, secondary). [historical claim] G: the commission is not seen.

**(19.426)** S: The same meeting at Glasgow in 1855. Section G of the British Association: Rankine as President of the Section, Thomson reading six papers (chapter 18, lives A1). [historical claim] G: type OCR; one line.

**(19.427)** S: What is not found. No letter of Thomson to Napier or to Rankine for 1853 to 1859; Rankine's letters to Thomson are in Cambridge University Library, MS Add. 7342 (not opened). [historical claim]

**(19.428)** S: The thanks of 1859. Napier's name is in the thanks of the *Manual* (19.2, (19.68)). [historical claim]

**Reserved numbers:** (19.429) to (19.480). **Consequence.** The chapter places Rankine's words on Clausius in a dated discussion, with the limit of D20.

## Episode 19.9. The first textbook: 1859 to 1860

**Situation.** The preface of Rankine's *Manual* is of Thursday 22 September 1859, 540 days after the Seventh Meeting of 31 March 1858. It says that the book is "the first systematic treatise on that science" (the exact words are read on the image) and thanks Weisbach, du Tremblay, James R. Napier, Fairbairn, Joule, William Thomson, James Thomson and R. Napier and Sons as separate entries. The Historical Sketch (OCR only) names Carnot, Thomson's account of 1849, Joule, Mayer, Helmholtz, Waterston, Pambour and Clausius. Art. 245 (p. 309) writes dH = τ dφ; art. 251 (p. 319) defines the adiabatic as the curve on which φ is constant; arts 265 to 267 (pp. 342 to 344) give the efficiency (τ₁ − τ₂)/τ₁ of the elementary engine of two isothermals and two adiabatics for any fluid; art. 267 names no person. The words "Rankine cycle" are not printed on any page read.

**(19.481)** S: Day count (RECOMPUTED). Wednesday 31 March 1858 to Thursday 22 September 1859: 540. [historical claim] `[units.py §1]`

**(19.482)** S: The general equation (PRINTED, art. 245, p. 309, IMG). dH = τ dφ, "General Equation of Thermodynamics". [definition] O: art. 245. C: φ is the thermodynamic function with divisor τ. `[units.py §5]`

**(19.483)** S: The adiabatic (PRINTED, art. 251, p. 319, IMG). φ constant on the curve; no transmission of heat. [definition] `[units.py §5]`

**(19.484)** S: The efficiency (PRINTED, arts 265 to 267, pp. 342 to 344, IMG; RECOMPUTED, symbolic). With dH = τ dφ, the heat taken in at τ₁ is τ₁ (φ₂ − φ₁), the heat given out at τ₂ is τ₂ (φ₂ − φ₁), and (H₁ − H₂)/H₁ = (τ₁ − τ₂)/τ₁. [derivation inside the model] G: **the divisor is τ; the paper of 1854 divides by Q and has Φ with divisor (τ − κ). The *Manual* does not say that its φ is the F of 1854 (D11).** `[units.py §5]`

**(19.485)** S: A perfect gas (RECOMPUTED, symbolic). φ = k ln τ + R ln v; φ constant gives τ v^(R/k) constant; with R = K_p − K_v, γ = K_p/K_v = 1 + R/k. In the *Manual* the adiabatic is τ₂/τ₁ = (v₁/v₂)^(γ − 1) (art. 251). [derivation inside the model] G: the print's own form is read on p. 319. `[units.py §5]`

**(19.486)** S: Steam as a gas (TEST). K_p of steam = 772 × 0.475 = 366.7; p₀v₀/τ₀ = 42141/493.2; γ = 1.304 (as the Rankine report gives them, p. 320; the inputs 0.475 and 42141 are read on the page). [comparison by this book] `[units.py §5]`

**(19.487)** S: The zero and J (PRINTED, art. 201, p. 228, IMG; RECOMPUTED). −274 °C = −461.2 °F; 100/0.365 = 274 (TEST: the input 0.365 per 100 degrees is the book's, to be read on the page); 274 × 9/5 = 493.2; 493.2 − 32 = 461.2; J = 772 and 1389.6 (772 × 9/5). [comparison by this book] G: −274 °C of the *Manual* against 273.7 (chapter 18) against −272.5 (Rankine 1853). `[units.py §0]`

**(19.488)** S: Table IV (PRINTED, IMG). 45 rows, 32 to 428 degrees F; the pressure agrees with the print's formula within 0.05 per cent (the step 6 script `table_iv.py`; not rerun). [measured finding] G: not recomputed in units.py.

**(19.489)** S: Art. 283 (OCR or IMG; the reports differ). "contemporaneously and independently" for Clausius and Rankine on p. 386. [historical claim] G: the writer reads p. 386 on the image and states the label; the page of the same words in 1854 is p. 166 (19.136).

**(19.490)** S: Zeuner and the reprint of 1864. Zeuner's *Grundzüge* is dated 1860 by Clausius's footnote and 1859 on one site; Clausius's reprint of 1864 has eleven bracketed notes and a Zusatz on Zeuner (OCR only). [historical claim] G: the first printing of Zeuner's book was not found.

**(19.491)** S: The steam diagram of art. 278. It is not the cycle of art. 265. [historical claim] G: the writer does not draw it as the cycle of 1854.

**(19.492)** S: The phrase "Rankine cycle" (D10). Not printed on any page read; three items of 1912 to 1920 carry it and were not opened. The chapter writes "the closed cycle of art. 265" and "the cycle of art. 43 of 1854". [historical claim]

**(19.493)** S: The four divisors (D11). Q (1853, 1854, F); (τ − κ) (1854, Φ); τ (the *Manual*, φ); T = 273 + t (Clausius 1856). [definition] G: no equation here; one table of the four.

**(19.494)** S: The Manual's page rules and the pages not read. The pages 316 to 318, 321 to 324, 328 to 331, 349 to 351, 353 to 361, 364 to 369, 371 to 374, 381 to 382, 388 to 395, 400 to 403, 408 to 423, 425 to 444, 446 to 447, Tables V and VI and the index were not read; the episode says so in one note. [historical claim]

**Reserved numbers:** (19.495) to (19.540). **Consequence.** The *Manual* states the efficiency for any fluid with the divisor τ and gives no number for a cycle in it.

## Episode 19.10. Admiral and Thetis: 1859 to 1865

**Situation.** Art. 287 of the *Manual* gives, for one pound of dry saturated steam in a jacketed cylinder, U′ = a ln(τ₁/τ₂) − b(τ₁ − τ₂) + v₂(p₂ − p₃), with a = 1109550 foot-pounds and b = 540.4 (the page of art. 287 is not given by the evidence of this stage; the examples of art. 289 are on pp. 405 to 407). Art. 289, Example I, is the double-cylinder engines of Randolph, Elder and Co. for the steamer "Admiral", built by James R. Napier: 744 indicated horse-power, 13.03 lb per sq in calculated against 13.10 observed (difference 0.07, 0.53 per cent), efficiency 0.123, coal 2.97 lb per indicated horse-power hour, furnace and boiler 0.542. Example II is the "Thetis": 226 indicated horse-power, 21.15 against 21.00 (the source of the observations is not named on those pages; a use of work, not a relation). Hirn 1865 pp. 44 to 47 give three settings of one engine. Hirn 1865 p. 56 gives 432 kgm per calorie for the friction of water against Joule's 424 (a hand-forward to chapter 20). Hirn 1862, Zeuner's text in French (pp. 50 and 226), calls Pambour's proposition on expanding saturated steam false and names Clausius and Rankine as the discoverers. The chapter ends here and gives the gas to chapter 20.

**(19.541)** S: Art. 287 (PRINTED, IMG). U′ = a ln(τ₁/τ₂) − b(τ₁ − τ₂) + v₂(p₂ − p₃); a = 1109550, b = 540.4. [derivation inside the model] O: art. 287. G: the page of the table of art. 287 is read on the image; the efficiency of art. 289 uses J = 772 (p. 399). `[units.py §5]`

**(19.542)** S: **FLAG: 745,812.** H′ at τ = 673.2: 1109550 − 540.4 × 673.2 = 745,753 (RECOMPUTED); 772 × 966 = 745,752; printed 745,812 (the evidence gives p. 300; the writer reads the page). Difference 60. [comparison by this book] `[units.py §5]`

**(19.543)** S: The approximation (TEST). ln(673.2/600) = 0.1153 and 2(τ₁ − τ₂)/(τ₁ + τ₂) = 0.1151 for τ₁ = 673.2 and τ₂ = 600 (tolerance 0.001). [comparison by this book] G: the writer reads whether art. 287 uses the approximation. `[units.py §5]`

**(19.544)** S: The Admiral (PRINTED, pp. 405 to 406, IMG). 13.03 calculated against 13.10 observed; 13.03 − 13.10 = −0.07; 0.07/13.10 = 0.53 per cent. (15.1 + 10.95)/2 = 13.025 (printed 13.03). [measured finding] G: the rounding of 13.025 to 13.03 is the print's. `[units.py §5]`

**(19.545)** S: The Admiral's efficiency (PRINTED 0.123; RECOMPUTED). (125 + 86.4)/2 = 105.7; 13.03/105.7 = 0.123; 15.1/125 = 0.121; 10.95/86.4 = 0.127. [derivation with numerical data] G: TEST: the inputs 125 and 86.4 are those of the Rankine report; the writer reads the page. `[units.py §5]`

**(19.546)** S: The coal (PRINTED 2.97 and 0.542; RECOMPUTED). 1,980,000/0.123 = 16.1 million; 16.1 million/2.97 = 5.42 million; 5.42 million/10 million = 0.542. 1,980,000 = 33,000 × 60 is the work of one horse-power in one hour. [derivation with numerical data] G: TEST: the 10 million is the book's input and is to be read on the page. `[units.py §5]`

**(19.547)** S: The Thetis (PRINTED, pp. 406 to 407, IMG). 21.15 calculated against 21.00 observed; 0.15; 0.15/21.00 = 0.71 per cent. (20.7 + 21.6)/2 = 21.15. 20.7/105 = 0.197; 21.6/115 = 0.188; (0.196 + 0.188)/2 = 0.192. [measured finding] G: TEST: the inputs 105 and 115 are as the Rankine report gives them; the writer reads the page. `[units.py §5]`

**(19.548)** S: The sources of the observations. Not named on pp. 405 to 407. The episode writes "built by Mr. James R. Napier" (PRINTED, p. 405) and does not call the use of the numbers a relation. [historical claim]

**(19.549)** S: Hirn's three settings (PRINTED, 1865 pp. 44 to 47). The same heat for the same work in the three settings; see (19.183) to (19.190). [measured finding]

**(19.550)** S: Three numbers for one quantity (RECOMPUTED). Clausius 423,55 kgm per heat unit; Joule 424; Hirn 432 (1865 p. 56): 432/424 = 1.0189; 424/423.55 = 1.0011; 432/423.55 = 1.0200. Chapter 15 (15.303) governs Joule's numbers. [comparison by this book] G: Hirn's 432 is for the friction of water; the objection of 1862 to 1865 is not decided here. `[units.py §0]`

**(19.551)** S: Hirn 1862 (PRINTED, pp. 50 and 226, IMG). Zeuner's text in French calls Pambour's proposition on expanding saturated steam false and names Clausius and Rankine as the discoverers. [historical claim] G: the page of the text of Zeuner and of Hirn's translation is read; the first printing of Zeuner's book is not found.

**(19.552)** S: Day count (RECOMPUTED). Thursday 22 September 1859 to Monday 24 April 1865: 2041. [historical claim] `[units.py §1]`

**(19.553)** S: What the print of 1856 to 1859 does not do. No print compares Clausius's work of the engine with a measured engine; Rankine's two engines are tested against observed pressures, not against Clausius's work. [historical claim]

**(19.554)** S: The hand-forward. To chapter 20: Hirn's 432 and the objection of 1862 to 1865; Rankine's Table IV and the zero −274 °C; the closed cycle of art. 265 for a gas (art. 272); Pambour's law of volume for steam. [historical claim]

**Reserved numbers:** (19.555) to (19.600). **Consequence.** The chapter ends at two engines of 1859 with a number on each and at a number of Hirn's that is not Joule's.

# Part 3. Joins

A join is the last paragraph of one episode and the first paragraph of the next. Kind: person, dated document, object, or "two dates only". The writer of the second paragraph names the link in its first sentence.

| Join | Last paragraph (end of) | First paragraph (start of) | Kind and link |
|---|---|---|---|
| 0 | chapter 18, `ch18/ep1810.md` (unfinished when this file was written): the statements on the *Welt* and the sentence of p. 385 "weil in meinen ersten Abhandlungen und in der Abhandlung über die Dampfmaschinen weitläufig davon die Rede gewesen ist"; the last paragraph of the plan of chapter 18 hands on to chapter 19 | 19.1, from Pambour's Equation (A), p. 103 of 1839 | object. **The first sentence of 19.1 does not repeat the last sentence of chapter 18.** It takes up the engine by Equation (A). The main agent rereads `ch18/ep1810.md` when it is finished. Thursday 19 January 1854 to Monday 24 April 1865: 4113 days; Thursday 20 March 1856 to Monday 24 April 1865: 3322 days [units.py §1]. |
| 19.1 to 19.2 | Rankine's "Pambour 6,277,560" and the Old Ford trial; the date of the reading of *Trans. RSE* 20 is not known | Thursday 9 June 1853 | dated document: patent No. 1416, seven days after Thursday 2 June 1853 (Rankine elected). The object is Rankine's name; "a hot-air engine" is not the engine of 19.1. |
| 19.2 to 19.3 | the patent for wires, not for engines; "J. Thomson" (H) | Monday 5 December 1853 and Thursday 19 January 1854 | two dates only: 179 days from 9 June to 5 December 1853, 45 days to the reading, 224 days from 9 June [units.py §1]. |
| 19.3 to 19.4 | the cycle with 0.2424 and the engine with 0.1413; the printed 0.288 and 0.0502 | Wednesday 25 April 1855 | two dates only: 461 days from the reading of Rankine's paper to the reading of Hirn's memoir [units.py §1]. The object is "heat that disappears in expansion" against "efficiency of a cycle". |
| 19.4 to 19.5 | Hirn's balance; five rows that do not recompute; "en 1853" | the number of *Annalen* 97 of March 1856 | two dates only: 330 days from 25 April 1855 to Thursday 20 March 1856 (the letter of chapter 18; the date of the number of the *Annalen* is a month) [units.py §1]. |
| 19.5 to 19.6 | the paper of March 1856; "(Schluss im nächsten Heft.)"; the bound and the 26-fold expansion | the number of April 1856, p. 513 | object: the same paper, "Schluss". The first sentence names Pambour. |
| 19.6 to 19.7 | W = 14990 and 14450 against 16000 and 15200; no test | Sunday 22 March 1857 | two dates only: 367 days from Thursday 20 March 1856 to Sunday 22 March 1857 [units.py §1]. |
| 19.7 to 19.8 | Clausius's report; the commission of Friday 10 July 1857; Hirn's claim | Wednesday 28 October 1857 (first meeting, Rankine as President) | two dates only: 110 days from 22 March to 10 July 1857, then 110 days to 28 October 1857 [units.py §1]. The object is the word "exact principles" against "the Institution". |
| 19.8 to 19.9 | Rankine's words printed under the Seventh Meeting of 31 March 1858 (D20) | Thursday 22 September 1859 | two dates only: 540 days [units.py §1]. The object is the preface of the *Manual*. |
| 19.9 to 19.10 | the thanks of the preface (James R. Napier; R. Napier and Sons) and the efficiency (τ₁ − τ₂)/τ₁ | art. 289, "built by Mr. James R. Napier" | object: Napier's name on p. vi and on p. 405 (the plan's pages). Not a relation of Napier and the theory. |
| 19.10 to chapter 20 | Hirn's 432 against Joule's 424 and the absolute zero −274 °C | chapter 20 | object: the gas. The first sentence of chapter 20 takes the number 432 or the zero of the *Manual*. |

**Date-check paragraph.** The join dates and day counts are those of [units.py §1]: the weekday of each of the 34 dates and each of the 29 day counts are asserted. A writer who prints another date or count adds it to the script of the episode with its weekday.

# Part 4. Decisions, records with no source, doubts

## 4.1 Decisions

1. **Napier** is James Robert Napier (1821 to 1879) (D1). 2. His leaving his father's firm in 1857 or 1859 stays open (D2); the chapter does not write that he was still a partner in 1859. 3. **Patent No. 2547** is for electrical conductors and not for an engine (D3); the engine patent is No. 1416. 4. **Printed acts are not ties** (D4): Clausius's report on Hirn, Hirn's claim of 1865, Rankine's remark of 31 March 1858, Clausius's footnote of 1856 and Rankine's sentence of 1854 are printed acts. The word "tie" and the ledger ids do not stand in the book text. 5. **Licences** (D5, D6): `sim_*` scans of the 19th century are public domain by age; *Phil. Mag.* 11 is CC BY-NC and text only. No image is collected in this stage (D15 is for W1b). 6. **French and German quotations** are read letter by letter on the image (D7); the lives report and the quote bank write several without accents. 7. **No priority verdict** (D9). 8. **"Rankine cycle"** is not used (D10). 9. **No modern value** (D16): there is no `ch19_modern_values.py`; the Carnot bound of p. 474 and the 26-fold expansion are computed from the print's own inputs in units.py §2. 10. **Open flags** are stated and not resolved (D17). 11. **Hirn's life** rests on secondary sources (D18). 12. **J. Thomson** is written as "J. Thomson" with the label H (D12). 13. **Clausius's reply to Joule** is cited from chapter 18 (D13). 14. **Words "with incomplete expansion"**: the print uses them in Part 2 (D14). 15. **The paper of 1863** is cited in one line (D21). 16. **Rankine's speech on Clausius** is dated by the Seventh Meeting with the limit of D20.

## 4.2 Records with no source (not found)

Clausius: a test against a real engine; a word for work divided by heat; a number for the loss from incomplete expansion (p. 529); the Fortschritte reports of 1855 and 1856; a French printing; the *Silliman's Journal* printings; Helmholtz's report; the builder of the double-vapour engine of p. 446. Rankine: the pages of the *Manual* not read (19.494); the pages of *Phil. Trans.* 144 not read (131 to 135, 140 to 144, 148, 150 to 153, 155, 156); the date of reading of *Trans. RSE* 20 pp. 180 to 183; the *Phil. Mag.* 16 p. 238; a print of "Rankine cycle" before 1912; Rankine's commission. Engines: Wicksteed's book of 1841; Pambour's Paris print of 1844; the 1858 Table D; Hirn 1858 pp. 23 to 39 and 1865 pp. 36 to 43, 53 to 55 on images. Lives: Hirn's obituaries of 1890 and 1901; any letter of Clausius to Rankine, Hirn or Zeuner; the text and the day of patent No. 2547; a built engine of patent No. 1416; Zeuner's first printing.

## 4.3 Doubts

1. units.py §6 holds the line "Pambour 1839 p. vii: 76,000,000 against 70,000,000" from the engines report; the evidence of this stage gives 70,000,000 only (the duty of ten Cornish engines per 84 lb bushel). The episode writer confirms both numbers on the image or drops the line.
2. The Manual p. 386 (art. 283) is IMG in ledger row L-R19-19 and OCR only in the brief; the page image decides.
3. Hirn 1858 p. 76: IMG in the engines report, OCR in ledger row L-T19-9.
4. The page of "contemporaneously and independently": p. 166 (art. 45) in L-R19-9, p. 165 in L-R19-19.
5. Rankine's leaf rule of *Trans. RSE* 20: +30 at pp. 180 to 200, +42 at p. 575.
6. Hirn's coefficient of S: 0.5 (brief), 0.45 (1858) and 0.44 (cases 2B, 3A, 3B); five cases differ by more than 0.011.
7. Hirn's steam weight "0 kil,24554" (p. 46 text) against 0,34554 (p. 44).
8. Clausius: 606,5 against 607; three condenser rows 17 to 57 kgm; the blotted digit in "März 1851" on p. 443.
9. Rankine: 0·288 against 0.2776; 0·0502 against 0·0520; 0.2424 against 0.2415 (not printed); 119,669/847,245 = 0.14124 against 0.1413; the gross effect 112,004 against 111,996; 772 × 966 = 745,752 against 745,812; −274 against 273.7 against −272.5.
10. Pambour: 390,430 against 390,422; the volume constants of 1839 against 1848.
11. The 0.365 per 100 degrees that gives −274 °C (units.py §0, TEST) is the book's input; the evidence of this stage gives −274 °C and −461.2 °F only.
12. units.py §3 and §5 use inputs (125, 86.4, 105, 115, 10 million; the speeds 39,901 strokes of 7.91 ft in 58.5 hours) from the step 6 reports; each is a TEST until read on the image.
13. Napier left the firm in 1857 or in 1859. "J. Thomson" is John or James. Zeuner's book is dated 1859 or 1860. The old claim in `ch17/ep177.md` [^177-28] and `ch18/ep188.md` line 111 ("James Thomson") stays unchanged for the main agent.
14. The page of the table of art. 287 (745,812) and of the engine tests is that of the Rankine report; the plan gives pp. 404 to 406 for the examples of art. 289, and the number 745,812 is on p. 300 in the Rankine report. The page of art. 287 is not given by the evidence of this stage. The writer reads the page.
15. The date of reading of *Trans. RSE* 20 pp. 180 to 183 is unknown. Rankine's *Phil. Mag.* 16 p. 238 was not opened.
16. `ch18/ep1810.md` was unfinished when this file was written (it ends at about eq. (18.551)); the join text uses `CH18-PLAN.md` and `CH19-PLAN.md`.

## 4.4 Words not used in the book text

"Entropy" and "Entropie" for any print of 1853 to 1859; "kelvin"; "Rankine cycle" as a word of the period; "first law" and "second law" as names of the statements of 1854 to 1859; "Wirkungsgrad" for a print that does not use it; "Rankine took", "Clausius proved", "Hirn anticipated"; "tie" for a citation, a report, a claim or an exchange of printed notes; "the first to". The words "record", "frame", "agent", "ledger", "step" and the ledger ids do not stand in Part 1 or in the episodes.

## 4.5 Points that every episode agent checks

1. Read every page image before printing a number, a page or a quotation; write PRINTED only for a number quoted from an image; write "OCR only" otherwise.
2. Copy a paper's title from the page image, or write "title to be read on the page image". Do not take a title from memory.
3. Page numbers are those that the evidence gives; where two rows differ, read the image and say which page.
4. Keep Part 1 text free of working-file words. A citation or a printed dispute is an "exchange" or a "dispute".
5. Use the free equation numbers of the block; 7 to 20 more were needed in each episode of chapter 18.
6. Check each French and German quotation letter by letter on the image (D7).
7. Show the divisor of each print (Q, τ − κ, τ, T); never write one for another.
8. For each FLAG, print the printed number beside the recomputed one and do not choose.
