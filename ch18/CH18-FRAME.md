<!-- CH18-FRAME.md. Step 8, frame of chapter 18 (stage W1a). Written 2026-12-13 by the frame agent. -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: CH18-PLAN.md; ch18/BRIEF.md; EVIDENCE.md Part 22 (lines 58157 to 60905; reports in .ignore/step6/ch18/: ch18-plug.md, ch18-cycle.md, ch18-entropy.md, ch18-lives.md); LEDGER.md lines 20966 to 23093 (chapter 18); LIVES.md lines 4200 to 4289; ch16/CH16-FRAME.md and ch03/CH03-FRAME.md (form); ch16/chapter16.md and ch17/chapter17.md (ends); ch17/ep178.md (last paragraph). -->
<!-- code: code/ch18/units.py (prints PASS; 705 checks, of which 400 are exact-fraction trials of sections 9 and 11). Every number of this file that is not a printed number of a source comes from units.py; the section is named in brackets, e.g. [units.py §3]. Day counts and weekdays are in [units.py §1]. No modern value is used in this chapter, so there is no ch18_modern_values.py (decision 4.1.9). The scripts in code/ch18/step6-checks/ are not rerun here: units.py repeats their arithmetic in its own code. -->
<!-- Reading of marks. PRINTED = a number or word printed in the source, with the page (IMG = read on the page image by a step 6 agent, OCR = machine text only). RECOMPUTED = computed by this book from printed inputs, in units.py. TEST = a comparison that uses an input that the print does not give. An input that the print does not give is named as such. A printed number is never called a reconstruction. A FLAG is a printed number that differs from the recomputed one; it is a doubt, and the chapter states it and does not resolve it. -->
<!-- Not read in this stage: the chapter 17 entry of CHAPTER-LIST.md (the join uses the end of ch17/chapter17.md, ch17/ep178.md and CH18-PLAN.md section 2, which quote it); EVIDENCE.md Part 22 only through the four reports; LEDGER.md and LIVES.md only the lines named above (LIVES 4200 to 4289 in full). -->

# Part 1. Chapter head (book text)

## Chapter 18. Absolute temperature, dissipation and entropy

**Years.** 1851 to 1868. The main dated documents are of Monday 15 December 1851 (Thomson's Part V in the *Transactions of the Royal Society of Edinburgh* vol. 20), Monday 19 April 1852 (the dissipation paper), Friday 3 September 1852 (Belfast), Saturday 11 December 1852 (Rankine to Joule), Monday 17 January 1853 and Thursday 19 January 1854 (Rankine's heat-potential, read), Wednesday 15 and Thursday 16 June 1853 (Joule and Thomson, Part I), Thursday 15 June 1854 (Part II), Monday 1 May 1854 (Thomson's Part V in vol. 21), the number 12 of volume 93 of the *Annalen der Physik und Chemie* (1854), Thursday 20 March and Monday 12 May 1856 (Clausius and Thomson), Monday 20 October and Sunday 16 November 1856 (Joule and Clausius), Monday 27 January, Monday 28 April and Thursday 19 June 1862, Tuesday 25 August 1863, Monday 24 April 1865 and Tuesday 22 August 1865.[^180-1]

**Places.** Edinburgh (the Royal Society); Glasgow (Thomson's chair; Rankine's letters and papers); Manchester and Salford (Joule's experiments); Belfast (the British Association, Friday 3 September 1852); Creuznach (Thomson and Helmholtz, August 1855); Zürich (Clausius); Samaden (Clausius, 1863); Geneva (Clausius, 1865).[^180-1]

**Persons.**

- Core: William Thomson (the plug experiments and the sum of H over t); Rudolf Clausius (the Grundsatz of 1854, the papers of 1862, 1863 and 1865, the name "Entropie").
- Supporting: James Prescott Joule (the joint experiments from 1852; the note of 20 October 1856); William John Macquorn Rankine (the heat-potential; the letter of 11 December 1852; the footnote with "entropie" in 1865).
- Named, with the act that a document gives: Hermann Helmholtz (the invitation of 24 July 1855; the dispute with Clausius of 1852 to 1854 on the discharge potential, which is not a priority dispute); Peter Guthrie Tait (the sign of 1868); Gustave-Adolphe Hirn (the objection answered in 1863); Julius Robert Mayer (a hypothesis named by Joule and Thomson; one letter of June 1862); Sadi Carnot, Clapeyron, Regnault (named in the prints of 1854).[^180-2]

### The question of the chapter

A gas flows through a narrow plug. Will it emerge warmer or cooler? What would either result tell us about the gas?

Joule and Thomson forced gas through cotton wool and measured its temperature on either side. The pressure fell across the plug. Unlike the free expansion in Chapter 17, this experiment required work to push gas in and out. In steady flow, with negligible heat exchange, no shaft work and negligible changes in kinetic and potential energy, the gas keeps the same enthalpy. Its temperature can still change.

They tested air and carbonic acid gas. In one series with air, the temperature fell by an average of 0.0170 °C for each pound per square inch of pressure drop. The question of scale from Chapter 16 returns in §18.4, where the calculation on p. 349 of Part II gives 273.68.

In 1854 Rankine, Thomson and Clausius each chose a divisor for heat in a cycle. Rankine used Q, Thomson used t and Clausius used T. In 1865 Clausius gave the name "Entropie" to a quantity that depends only on the state of the system. Its change can be calculated by integrating the heat absorbed along a reversible path divided by the absolute temperature at each step. The ten sections follow the documents behind these choices.[^180-3]

- 18.1: Monday 15 December 1851: a gas through "a very narrow passage" (Part V in vol. 20); the chain of equations (3) to (19), the one place where the print's equation (10) lacks a factor; the footnote with 4.4 degrees.
- 18.2: Monday 19 April 1852: the dissipation paper; four propositions and three conclusions; no experiment.
- 18.3: 1852: Manchester, Belfast and Glasgow; the Supplement; Rankine's letter of 11 December 1852 with 274.6.
- 18.4: 1853 to 1862: Parts I, II, III and IV; Table I of p. 325; the table of p. 349; 273.68, 273.7 and the flags that stay open.
- 18.5: 1853 to 1854: Rankine's function in three prints; the divisor Q.
- 18.6: Monday 1 May 1854: Thomson's Part V in vol. 21: Law I and Law II; the scale of 1854; the sum H/t = 0.
- 18.7: 1854: Clausius, number 12 of volume 93: the Grundsatz, the equivalence values, T = a + t.
- 18.8: 1855 and 1856: three letters from three towns: Thomson and Helmholtz; Clausius and Thomson (53 days); Joule and Clausius (27 days).
- 18.9: 1862 and 1863: Zürich and Samaden: Clausius's internal work and his answer to Hirn; Thomson's Earth paper.
- 18.10: 1865 to 1868: a name: eq. (59) to (71) of the paper of 24 April 1865; the two statements on the Welt; Rankine and Tait.

The chapter does not decide who was first. It writes "first in what I read", with the date of reading of each print (Rankine, Thursday 19 January 1854; Thomson, Monday 1 May 1854, 102 days later). It does not use "entropy" for a print of 1853 to 1863, "kelvin", "first law" for the prints of 1854 (Thomson prints Law I and Law II), "reversible" for Clausius 1854 (the print has "umkehrbar"), or "absolute zero" for Thomson 1854. It does not write "Thomson proved 273.7": 273.68 is on p. 349 of Part II and "probably about 273·7" on p. 352. It hands on to chapter 19 (Rankine's engine; the statements on the Welt).[^180-4]

### Results that the chapter takes from outside

- **From chapter 15.** Joule's 838, 798, 772 and 772.692 and the table of units (15.303). **Chapter 18 cites (15.303) and does not redo the conversion.** One extra line: 772 × 1.8 = 1 389.6 against J = 1390 in Part II [units.py §0].
- **From chapter 16.** The scale of 1848 (the definition of p. 316), Table II of the Account, and the formula θ = 100 (log T − log 273) / (log 373 − log 273) of the reprint p. 106, note of 4 November 1881 (type R, 33 years after the paper). The scale of 1854 is not the scale of 1848; the formula is of 1881 and is not in the print of 1848.
- **From chapter 17.** Clausius 1850 and the assumption (17.31) that the energy of a gas does not depend on its volume; C = A(a + t) (17.63); μ = J/(a + t) (17.140); Thomson's proposal of 21 April 1851 and the plan of Part IV (17.146); the formula (17.160) for a perfect gas through an orifice; the ten days at Manchester, 14 to 24 May 1852 (E16, letter of 7 June 1852); Clausius and Thomson in 1856 (E17, dates and the two quotations; both texts are read again in 18.8). **Chapter 18 does not restate (17.160) and does not repeat the last sentence of chapter 17.**
- **From chapters 13 and 14.** Regnault's E = .003665 for air (1/E = 272.851) [units.py §0].

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (18.1) to (18.10) | Day counts 238, 126, 362, 868, 487; the chain (3) to (19) of Part V (vol. 20) in SymPy; equation (10) lacks a factor 1/J; the footnote 4.4 against the table of μ (ratio .976) | [historical claim]; [derivation inside the model]; [comparison by this book] | 18.1 |
| (18.61) to (18.67) | R = (T + a)/(S + a); 1 − R = (S − T)/(S + a); the weight a/(t + a); the printed T against the engine condition (0.6 against 1) | [derivation inside the model]; [comparison by this book] | 18.2 |
| (18.121) to (18.127) | The Supplement means 1.51, 1.46, 1.65, 2.12, 9.60; 1416/1390; 274.6 − 2.1 = 272.5; the days 52, 99, 13, 404 | [measured finding]; [comparison by this book] | 18.3 |
| (18.181) to (18.200) | Table I means and .0170; p. 329 mean .0176; the table of p. 349: mean 289.68, 273.68, the sum rule (rows III to VIII off by −.28 to −.63); p. 350: 288.82, correction −.03; eq. (30) 273.72; Part IV theory column; .0474 against .0479 | [derivation with numerical data]; [measured finding]; [comparison by this book] | 18.4 |
| (18.241) to (18.250) | F, H = Q dF, Q = k(τ − κ); with T = t − κ the sum H/T is 0; 274.6 − 2.1 = 272.5; the gaps G1 to G3 | [definition]; [derivation inside the model]; [hypothesis] | 18.5 |
| (18.301) to (18.312) | Law I, Law II; the definition of §99; 273.7 and 373.7; Σ H/t = 0 (eq. (1)); W + J ΣH = 0; eqs (13) to (19) of the thermo-electric section; the three divisors side by side | [definition]; [derivation]; [hypothesis] | 18.6 |
| (18.361) to (18.370) | (I) to (II) of Clausius 1854: F(t, t′) = f(t′) − f(t); N = ΣQ/T = 0; C = A(a + t); T = a + t from the Nebenannahme; a = 272.851 | [derivation]; [derivation from an assumption] | 18.7 |
| (18.421) to (18.425) | Days 13, 50, 53, 27, 161; the quotations of the three exchanges | [historical claim] | 18.8 |
| (18.481) to (18.499) | Clausius 1862: (I) to (29) and N = 0; the sign relation of 1862 and 1865; Thomson 1862: t = V²/(πκG²) with 198.9 and 97.5 million years; the limits 20 and 400 against 50 and 500; the Hirn operation | [derivation]; [derivation with numerical data]; [measured finding] | 18.9 |
| (18.541) to (18.550) | (59) to (71) of 1865: dS = dQ/T, S = Y + Z, the name, (65) to (67), N = S − S₀ − ∫dQ/T; the statements of p. 400; the sign of Tait | [definition]; [derivation]; [historical claim] | 18.10 |

### Units and scales of the time

The chapter keeps each author's unit and prints the author's number first. A conversion is the book's own, labelled [comparison by this book]. Pressures of the plug papers are in pounds on the square inch (one atmosphere is 2117 pounds on the square foot, 14.70 pounds on the square inch; Part II p. 348 reading); the Supplement of 1852 gives cooling in degrees Fahrenheit and pressure in atmospheres; Joule's J = 1390 is in foot-pounds per pound per degree Centigrade (Part II); the Earth paper of 1862 uses feet, years and degrees Fahrenheit (κ = 400 square feet per year). **No modern table is used.** [units.py §0]

| Scale or quantity | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Zero of Rankine's heat scale (κ) | Rankine, *Trans. RSE* 20 p. 584 and p. 578 (OCR) | "about 272½ centigrade degrees" below melting ice; κ = 2.1 °C above the zero of the gas thermometer, which is 274.6 (p. 578, OCR) | 274.6 − 2.1 = 272.5 [units.py §7] |
| Zero of the gas thermometer | Rankine to Joule, 11 December 1852 | 274.6 "the true absolute temperature of melting ice"; κ "somewhere about 2° Centigrade" (24 December) | none |
| Zero of the absolute scale | Thomson 1854 §100 p. 125 | "273·7 on the absolute scale", the boiling point "373·7" | 373.7 = 273.7 + 100 [units.py §0] |
| Zero by the reduction of Part II | Joule and Thomson, *Phil. Trans.* 144 pp. 349, 350, 352, 358 | 273.68 and "272·85 + t" (p. 349); 288.82 and "a correction of only −·03" (p. 350); "probably about 273·7" (p. 352); eq. (30) 273.72 (p. 358, OCR) | 289.68 − 16 = 273.68; 1/E = 272.851 [units.py §3] |
| Divisor of Clausius | Clausius 1854 p. 506 | T = a + t, "nahe 273" (a = 1/α) | a = 272.85 for α = .003665; 272.48 for α = .00367 [units.py §0] |
| Temperature in the Earth paper | Thomson 1862 pp. 157 to 169 | degrees Fahrenheit; κ = 400 ft² per year; V = 7000 and 10 000 °F; G = 1/50 °F per foot | [units.py §14] |
| Dates | | New Style. Weekdays and day counts are those of [units.py §1] | |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. An author's letter is shown once in the author's form with its page, then in the chapter's form.
2. **Two papers are printed "Part V".** The paper of Monday 15 December 1851 (*Trans. RSE* 20, pp. 475 to 482, art. XXXI) is written **Part V (vol. 20)** and short **V-20**. The paper of Monday 1 May 1854 (*Trans. RSE* 21, pp. 123 to 171) is written **Part V (vol. 21)** and short **V-21** (the *Phil. Mag.* of 1856 calls it Part VI). The joint papers of Joule and Thomson are **Part I (1853)**, **Part II (1854)**, **Part III (1860)**, **Part IV (1862)**, always with the volume of the *Phil. Trans.* in the first citation.
3. Three divisors, three different quantities. **Q** is Rankine's "actual heat", Q = k(τ − κ), a hypothesis. **t** is Thomson's absolute temperature of §99, defined by the ratio of the heats of a reversible cycle. **T** is Clausius's T = a + t, put in by the Nebenannahme (a = 1/α). The chapter never writes one for another.
4. The air-thermometer reading is **t_a** where it must be told apart from Thomson's t; the number of the print is quoted as printed.
5. The decimal point of the print is the English point (raised in the print: 273·7); the chapter writes 273.7.
6. J is the mechanical equivalent (1390 foot-pounds per pound-degree C in Part II); μ is Carnot's function (chapter 16); E is the expansion of air per °C (.003665); K is the specific heat of air at constant pressure (.238); H is the number 26224 of Part II.
7. Heat counts: in the prints of 1854 and 1862 the sign of dQ differs (Clausius 1862 counts heat given out as positive; the paper of 1865 counts heat taken in as positive). The chapter says which.
8. Every calculation is printed with `<!-- code: code/ch18/units.py §n -->` beside the number, or with the name of the script that the episode adds.

**Table of symbols.** "—" = the author has no symbol for it.

| Symbol | Meaning | Unit | Author's form (first use) |
|---|---|---|---|
| J | mechanical equivalent of heat | ft lb per lb per °C | J (V-20 §81; Part II p. 348) |
| μ | Carnot's function | ft lb per thermic unit per °C | μ (V-20; Part II); μ = J/(a + t) as a hypothesis (chapter 17) |
| E | expansion of air per °C | per °C | E (Part I p. 357; Part II p. 348) |
| K, H | specific heat of air at constant pressure (.238); the number 26224 | lb-degree; ft lb | K, H (Part II p. 348) |
| P, P′, δ | pressure before and after the plug; cooling | lb per sq. in.; °C | P, P′, δ (Part II p. 325) |
| F | Rankine's heat-potential | — | "heat-potential" (*Trans. RSE* 20 p. 569, art. 50, eqs (76), (77)); F unnamed in *Phil. Mag.* 5 p. 111 |
| Q, τ, κ, k | actual heat; temperature on the scale used; its zero; specific constant of the substance | — | Q = k(τ − κ) (*Trans. RSE* 20 p. 573, eq. (81)) |
| H_t | heat taken in at the temperature t | — | ±H_t (V-21 §101 p. 126) |
| N, T | Clausius's sum of transformations; Clausius's divisor | —; °C + a | N, T (Annalen 93 pp. 499, 506) |
| Z, H, Y, S | disgregation; heat in the body; ∫dH/T; entropy | — | Z, H (Annalen 116 pp. 87, 85); Y, S (Annalen 125 pp. 388, 387) |
| V, G, κ | initial excess of temperature; gradient at the surface; conductivity | °F; °F per ft; ft² per year | V, κ (*Trans. RSE* 23 pp. 161 to 162) |

### Values that conflict

None is corrected silently. Each stays beside the number that conflicts with it, with its source. 289.68 (printed mean of the table of p. 349) against 289.33 (mean of the sum rule 1/E + 16 + col. 6 − col. 7 − col. 8; rows III to VIII off by −.28 to −.63); 273.68 (p. 349) against 273.72 (eq. (30), p. 358, OCR) against "probably about 273·7" (p. 352) against 272.85 + t (p. 349) against 272.82 (288.82 − 16, not printed as such); 288.82 (p. 350) against 288.851 (1/E + 16); .0474 (Part IV p. 579) against .0479 (3.586/74.938); 8.27 (printed theoretical cooling at 12.844 °C, from the general eq. (15)) against 7.35 (Rankine's simplified formula of p. 337 with the book's reading of the units); eq. (10) of Part V (vol. 20) without the factor 1/J; the two equations printed (8) in the same paper; the printed T of the dissipation paper (T + a the harmonic mean, 0.6 in the two-element case) against the engine condition (T + a the geometric mean, 1); the print's "(18)" for the second expression of V-21 p. 136 (a misprint for (19)); 1/141 (Thomson 1862) against 1/137.7; the limits 20 and 400 million years (paper) against 50 and 500 million (notice of 28 April 1862, *Proc. RSE* 4 pp. 610 to 611); 274.6 (Rankine 1852, the gas zero) against 272½ (Rankine 1853 p. 584, his κ below it) against 273.7 (Thomson) against "nahe 273" (Clausius); Joule's J 1390 against 772 × 1.8 = 1 389.6 and 1416/1390 = 1.0187; volume "xcvi" against "cxvi" for Annalen p. 73 (the citation of Rankine and of Clausius); Reynolds's "till 1859" for the joint research against the heads of Part III (21 June 1860) and Part IV (19 June 1862); the address "Oakfield, Moss Side" on Thomson's letter of 12 May 1856 and on Joule's note of 20 October 1856.

### Uncertainty: the method for each measured finding

| Finding | What the print gives | What this chapter adds | Label |
|---|---|---|---|
| Cooling .108 degree for P − P′ = 6.345 lb/in² (Part II Table I, p. 325) | seven rows; means 20.969, 14.624, .108 | the means of the seven rows: .1079; .1079/6.345 = .0170 [units.py §2] | [measured finding] |
| Mean .0176 per lb/in² (p. 329) | seven values .0165 to .0196 | the mean of the seven is .01761 [units.py §2] | [measured finding] |
| 273.68 (p. 349) | eight rows; no repeat of one row; one gas (air) | the mean of the printed column 289.68; the sum rule reproduces rows I and II and not rows III to VIII [units.py §3] | [derivation with numerical data] |
| 4.4 degrees at 0 °C and 10 atmospheres (V-20 p. 482) | one number; the inputs for μ are those "used formerly" | TEST: μ(0) = 4.97 against J E = 5.09, ratio .976; the inputs K .24, J 1390, E 1/273, p₀v₀ = 2116.3 × 12.39 are the book's [units.py §7] | [derivation with data of other persons] |
| 98 million years (Thomson 1862 p. 160) | V = 7000 °F, G = 1/50, κ = 400 | 97.5 million; 198.9 million for V = 10 000 [units.py §14] | [derivation with numerical data] |

### Notes of the chapter head

[^180-1]: The documents of the head: Thomson, art. XXXI, "On the Quantities of Mechanical Energy contained in a Fluid ...", *Trans. RSE* 20, pp. 475 to 482 (read Monday 15 December 1851); Thomson, "On a Universal Tendency in Nature to the Dissipation of Mechanical Energy", *Proc. RSE* 3 pp. 139 to 142 and *Phil. Mag.* ser. 4 vol. 4 pp. 304 to 306 (read Monday 19 April 1852); Joule and Thomson, *Phil. Mag.* ser. 4 vol. 4 pp. 481 to 492 (Supplement, Belfast, 3 September 1852), *Phil. Trans.* 143 pp. 357 to 365 (Part I, 1853), 144 pp. 321 to 364 (Part II, 1854), 150 pp. 325 to 336 (Part III, 1860), 152 pp. 579 to 589 (Part IV, 1862); Rankine, *Trans. RSE* 20 pp. 565 to 589, *Phil. Mag.* ser. 4 vol. 5 pp. 6 to 9 and pp. 106 to 117, *Phil. Trans.* 144 pp. 115 to 175; Thomson, *Trans. RSE* 21 pp. 123 to 171 (read Monday 1 May 1854); Clausius, *Annalen der Physik und Chemie* 93 No. 12 pp. 481 to 506, 116 pp. 73 to 112, 120 No. 11 pp. 426 to 452, 125 No. 7 pp. 353 to 400; Clausius and Thomson, *Phil. Mag.* ser. 4 vol. 11 pp. 388 to 390 and 447 to 448; Joule and Clausius, vol. 12 pp. 385 and 462 to 463; Thomson, *Trans. RSE* 23 pp. 157 to 169 (read Monday 28 April 1862). Type D for the prints and the letters; type R for the notes written later; type H for the lives of Thompson and Knott.

[^180-2]: The lives come from Thompson, *Life of Lord Kelvin* (1910), Reynolds, *Memoir of James Prescott Joule* (1892), Knott, *Life and Scientific Work of Peter Guthrie Tait* (1911). A citation is not a tie; a use of work is not a tie. Hirn is known through Clausius's footnotes and Hirn's book; no act of Hirn toward Thomson, Joule or Rankine is documented.

[^180-3]: The ten episodes follow the order of the dates of the documents.

[^180-4]: The words not used are in Part 4.4.

### Numbering of the chapter

- Equations: `\tag{18.k}`. Each episode has a fixed block of 60 numbers. A number of this file is fixed and is not moved. A writer who needs more takes a reserved number of the block, or a letter after a fixed number, for example (18.62a). Blocks do not overlap.
- Notes: `[^18k-n]` in episode 18.k (k = 1 to 10), so `[^181-1]` is note 1 of episode 18.1 and `[^1810-4]` note 4 of episode 18.10; `[^180-n]` in the chapter head. Results of chapters 1 to 17 are cited as (n.k).
- Episode files: `ch18/ep181.md` to `ch18/ep1810.md`; scripts `code/ch18/ep18k_*.py`.

| Episode | Place, years | Plan no. | Block | Fixed in this file |
|---|---|---|---|---|
| 18.1 | Edinburgh, 1851 | 1 | (18.1) to (18.60) | (18.1) to (18.10) |
| 18.2 | Edinburgh, 1852 to 1853 | 2 | (18.61) to (18.120) | (18.61) to (18.67) |
| 18.3 | Manchester, Belfast, Glasgow, 1852 | 3 | (18.121) to (18.180) | (18.121) to (18.127) |
| 18.4 | Manchester, Salford, 1853 to 1862 | 4 | (18.181) to (18.240) | (18.181) to (18.200) |
| 18.5 | Glasgow, Edinburgh, London, 1853 to 1854 | 5 | (18.241) to (18.300) | (18.241) to (18.250) |
| 18.6 | Edinburgh, 1854 | 6 | (18.301) to (18.360) | (18.301) to (18.312) |
| 18.7 | Zürich, Berlin, 1854 | 7 | (18.361) to (18.420) | (18.361) to (18.370) |
| 18.8 | Creuznach, Zürich, Oakfield, 1855 to 1856 | 8 | (18.421) to (18.480) | (18.421) to (18.425) |
| 18.9 | Zürich, Edinburgh, Samaden, 1862 to 1863 | 9 | (18.481) to (18.540) | (18.481) to (18.499) |
| 18.10 | Zürich, Geneva, Glasgow, 1865 to 1868 | 10 | (18.541) to (18.600) | (18.541) to (18.550) |

# Part 2. Equation blocks and situations by episode (frame for the episode writers)

Form of a block. S = statement with its status label. O = the original form with page (reading label). C = chapter symbols. D = data with source. G = gaps and flags. `[units.py §n]` = the section of `code/ch18/units.py` that checks the numbers (§0 constants; §1 dates and day counts; §2 Table I and means of Part II; §3 the table of p. 349; §4 Part I; §5 Part IV; §6 Supplement; §7 Part V (vol. 20); §8 the dissipation paper; §9 V-21 sum H/t; §10 V-21 thermo-electric chain; §11 Rankine and the three divisors; §12 Clausius 1854; §13 Clausius 1862 and 1865; §14 Thomson 1862). Each fixed line says PRINTED, RECOMPUTED or TEST for each number. A writer may add reserved numbers and may not move a fixed number. A writer does not copy an inference of step 6 whose input is not printed. A page marked OCR is read on the image first, or the label OCR stays beside the number. The page rules, as the step 6 reports give them: V-20 leaf = page + 36; *Trans. RSE* 20 art. IV (Rankine) leaf = page + 42; Supplement leaf = page + 26; Part I leaf = page + 18; Part II leaf = page + 30; V-21 leaf = page + 24; Annalen 93 page = leaf + 481; Annalen 116 page = leaf − 11; Annalen 120 leaf = page − 337; Annalen 125 page = leaf + 353; *Trans. RSE* 23 leaf = page + 40; *Proc. RSE* 4 leaf = page − 539. The reports give both forms of these rules as written; a writer tests one leaf before using a rule.

## Episode 18.1. 1851: a gas through "a very narrow passage"

**Situation.** The first paragraph takes up the last paragraph of chapter 17 ("Joule and Thomson took up the question with experiments from 1852; chapter 18 begins there.") and does not repeat its sentence or (17.160). It opens at Monday 15 December 1851, 238 days after the proposal of Monday 21 April 1851 and 126 days before the dissipation paper [units.py §1]. The paper of the day is Thomson's Part V of the series on the dynamical theory of heat, *Trans. RSE* 20 pp. 475 to 482, §§81 to 96, equations (3) to (19) (IMG; the footnote of p. 475 prints "Part ii."; the leaf of the page image is page + 36). It treats a gas that flows in a pipe through "a very narrow passage (a nearly closed stopcock, for instance)" and the "rapids" (§94, PRINTED); **the words "porous plug" do not occur in the print**; the plug of cotton wool is the plan of Part I (1853). J is "known, probably within 1/300 of its own amount" (§87, PRINTED): 1390/300 = 4.63 [units.py §7]. The same sitting lists Thomson's thermo-electric abstract (*Proc. RSE* 3 pp. 91 to 98). The footnote of p. 482 gives the prediction "if the values of μ I have used formerly be correct": 4.4 degrees of cooling at 0 °C and 10 atmospheres and 5.2 for 100 °C (PRINTED; the writer reads the footnote again before quoting the second number, which the report gives in a clause that the writer must check). Two equations are printed (8). Ties: Thomson and Joule (the joint papers from 1852; chapter 17 E16, not retold; see the ties H1 to H12 of `CH18-PLAN.md` section 4.1).[^181-1]

**(18.1)** S: Days (RECOMPUTED). Monday 21 April 1851 to Monday 15 December 1851: 238. Monday 15 December 1851 to Monday 19 April 1852: 126; to Saturday 11 December 1852: 362; to Monday 1 May 1854: 868. Thursday 15 August 1850 (Thomson's diary: the letter to Rankine with Clausius's paper) to 15 December 1851: 487. [historical claim: counted by this book] `[units.py §1]`

**(18.2)** S: The gas law of the paper (PRINTED). p = p₀v₀(1 + Et)/v. [definition] O: V-20 §90 p. 479 (IMG; read from the report, the writer rereads the page). C: p, v, t, E. `—`

**(18.3)** S: From (4) de/dv = JM − p and (6) dp/dt = μM follows the second equation printed (8): de/dv = (J/μ)(dp/dt) − p (RECOMPUTED, symbolic). [derivation] O: V-20 pp. 478 to 479. C: e, M, J, μ. G: M is the heat taken in per unit increase of volume at constant temperature; the book reads M, N, K from the equations, and the writer checks the page for the print's own wording. `[units.py §7, 7.1]`

**(18.4)** S: Equation (9) (RECOMPUTED, symbolic). e = p₀v₀{JE/μ − (1 + Et)} log(v/v₀) + J ∫₀ᵗ N₀ dt satisfies de/dv = second (8). [derivation inside the model] O: V-20 p. 479. `[units.py §7, 7.1]`

**(18.5)** S: Equations (13) and (14) (RECOMPUTED, symbolic). N = N₀ + (1/J) p₀v₀ log(v/v₀) d/dt{JE/μ − (1 + Et)}; K = N + E²p₀v₀/(μ(1 + Et)). [derivation] O: V-20 pp. 479 to 480. `[units.py §7, 7.2, 7.3]`

**(18.6)** S: The cross-derivative identity (7) (RECOMPUTED, symbolic): d(JM − p)/dt − d(JN)/dv = J dM/dt − dp/dt − J dN/dv. [derivation] O: V-20 p. 478. `[units.py §7, 7.7]`

**(18.7)** S: Equation (10) (FLAG). The print's integrand is μ(de/dv)e^(−φ) with φ = (1/J)∫μ dt. From the second (8), dp/dt = (μ/J)(p + de/dv); the integrand of (10) must carry μ/J. With the factor 1/J the expression satisfies the second (8); without it the term in de/dv is J times too large. [derivation; the printed equation differs from the recomputed one] O: V-20 p. 479 (IMG, crop). G: **FLAG.** The error is in (10); the result (12) is the one that needs the factor. `[units.py §7, 7.4, 7.5, 7.6]`

**(18.8)** S: Equation (19) and its link with Part I (RECOMPUTED, symbolic). H = {1/J − E/(μ(1 + Et))} p u log(u′/u). Part I, p. 357 of *Phil. Trans.* 143, prints 1/μ = (1/E + t)/J + Kδ/(E p₀v₀ log P); the two agree if Kδ = −H. [derivation] O: V-20 p. 481; Part I p. 357 (IMG). `[units.py §7, 7.8]`

**(18.9)** S: The footnote of p. 482 (PRINTED: 4.4 degrees at 0 °C and 10 atmospheres) against the table of μ of the Account (PRINTED: 4.967 at 0 °C, chapter 16). TEST: with K = .24, J = 1390, E = 1/273 and p₀v₀ = 2116.3 × 12.39 the printed 4.4 gives μ(0) = 4.97; J E = 5.09; the ratio is .976. The print does not give these four inputs. [comparison by this book] G: the Part V paper does not print K, E or p₀v₀; the step 6 agent took K and J from p. 487 of the Supplement. 2116.3 × 12.39 = 26 221 against H = 26224 of Part II (a TEST, same section). `[units.py §7, 7.9, 7.10, 7.11, 7.12]`

**(18.10)** S: J (PRINTED and RECOMPUTED). Part II prints J = 1390; 772 × 1.8 = 1 389.6, from (15.303). 1390/300 = 4.63 is the size of "1/300" (§87). [comparison by this book] `[units.py §0, §7]`

**Reserved numbers:** (18.11) to (18.60). **Consequence.** The chapter has the first paper on the flow of a gas, with its chain checked and one printed equation that does not follow from the others. Episode 18.2 takes the paper of the next April.

## Episode 18.2. Monday 19 April 1852: the dissipation paper

**Situation.** The Royal Society of Edinburgh, Monday 19 April 1852, Dr Christison in the chair, 126 days after Part V (vol. 20) [units.py §1]. The paper "On a Universal Tendency in Nature to the Dissipation of Mechanical Energy" (*Proc. RSE* 3 pp. 139 to 142, IMG; *Phil. Mag.* ser. 4 vol. 4 pp. 304 to 306, "Communicated by the Author", October 1852, IMG; reprint art. LIX pp. 511 to 514, whose note says "lviii") has four propositions (I to IV) and three conclusions (1 to 3, p. 306). **It has no experiment and no word "entropy".** Thomson's note of Friday 14 January 1853 (270 days later) replaces "statical" and "dynamical" by Rankine's "potential" and "actual" and says that the formulae "require Corrections" [units.py §1]. A footnote names Mayer's hypothesis (see 18.3). The paper of 1862 cites it (18.9). Ties: none new.[^182-1]

**(18.61)** S: Days (RECOMPUTED). Monday 15 December 1851 to Monday 19 April 1852: 126; to Friday 3 September 1852: 137 from 19 April. Monday 19 April 1852 to Friday 14 January 1853: 270. [historical claim] `[units.py §1]`

**(18.62)** S: The four propositions and three conclusions (PRINTED; the words are not reproduced here). O: *Proc. RSE* 3 pp. 139 to 142; *Phil. Mag.* 4 pp. 304 to 306. G: the writer quotes the print's words, and does not use "entropy". `—`

**(18.63)** S: The quantity R (PRINTED form, RECOMPUTED value). R = exp{−(1/J) ∫_T^S μ dt}. With μ = J/(t + a), R = (T + a)/(S + a) and 1 − R = (S − T)/(S + a). [derivation inside the model] O: *Phil. Mag.* 4 p. 305 (IMG, formula read from the report). C: S, T (temperatures), a. G: μ = J/(t + a) is the hypothesis of chapter 17 (17.140), not a result of the paper. `[units.py §8, 8.1, 8.2]`

**(18.64)** S: A number (TEST). With S = 160, T = 40 and a = 273.7, 1 − R = 0.277. The print says that the best steam engines are "not more than about 1/4" (p. 305, from the report; the writer rereads). The inputs 160 and 40 are the book's; the print gives no temperatures. [comparison by this book] `[units.py §8, 8.3]`

**(18.65)** S: The weight (RECOMPUTED). exp{−(1/J) ∫₀ᵗ μ dt} = a/(t + a). [derivation inside the model] `[units.py §8, 8.4]`

**(18.66)** S: The printed T of the paper (FLAG). With the weight a/(t + a), the printed T is the harmonic form T + a = (Σc)/(Σ c/(t + a)); for two elements of equal c at t + a = 1 and 4 it gives T = 0.6 (T + a = 1.6). The condition that perfect engines return no heat gives T + a = √(1 × 4) = 2, T = 1. The two forms of the print agree with each other (0.6) and differ from the engine condition. [comparison by this book; the printed formula differs from the recomputed one] G: **FLAG.** The note of 14 January 1853 says that the formulae "require Corrections". The writer states the flag and does not decide which is intended. `[units.py §8, 8.5, 8.6, 8.7, 8.8]`

**(18.67)** S: The dates of the note and of the reprint (PRINTED and RECOMPUTED). Friday 14 January 1853; the reprint art. LIX pp. 511 to 514, with a note that says "lviii". 270 days after 19 April 1852. [historical claim] `[units.py §1]`

**Reserved numbers:** (18.68) to (18.120). **Consequence.** The chapter has the dissipation paper with its one doubtful formula and no experiment. Episode 18.3 goes to the experiments of the same year.

## Episode 18.3. 1852: Manchester, Belfast, Glasgow

**Situation.** Joule and Thomson "commenced ... jointly in Manchester last May" (the ten days of 14 to 24 May 1852: chapter 17, E16; not retold). Thomson's letter of Tuesday 13 July 1852 to his sister: "Margaret Crum has consented to be mine, and to-day we are engaged to be married" (Thompson vol. 1 p. 232, IMG; home life, 52 days before Belfast). The British Association at Belfast, Friday 3 September 1852: the Supplement (*Phil. Mag.* ser. 4 vol. 4 pp. 481 to 492; CC BY-NC, **text only, no image**) says that Joule "continued the research alone" and used a leather diaphragm; "a very considerable discrepancy from Mayer's hypothesis for temperatures from 40° to 170° Fahr." (PRINTED); J = 1390 "at about 33° Cent." (PRINTED). Rankine writes to Joule from Glasgow on Saturday 11 December 1852 (99 days after Belfast), postscript Friday 24 December 1852 (13 days later): the zero 274.6, carbonic acid suggested, "the experiments just published by Thomson and yourself", κ "somewhere about 2° Centigrade" (*Phil. Mag.* ser. 4 vol. 5 pp. 6 to 9, IMG, public domain by age). **"Adopted at Rankine's suggestion" is not supported**: the letter comes before Part II and no document links them. The letter of 11 December 1852 is the only tie in this episode that goes from one man to another (Rankine to Joule, one direction; Joule's side is not found). Ties: H2, H3 (`CH18-PLAN.md` section 4.1).[^183-1]

**(18.121)** S: Days (RECOMPUTED). Tuesday 13 July 1852 to Friday 3 September 1852: 52. Friday 3 September to Saturday 11 December 1852: 99. Saturday 11 December to Friday 24 December 1852: 13. Saturday 11 December 1852 to Thursday 19 January 1854: 404; to Monday 1 May 1854: 506. [historical claim] `[units.py §1]`

**(18.122)** S: The Supplement's means (RECOMPUTED from printed rows). D/log₁₀P of the series S7 to S11: 1.51, 1.46, 1.65, 2.12 and 9.60 (PRINTED means); each mean is the mean of the printed column; each printed value of D/log₁₀P is recomputed to within 0.02. D is the cooling in degrees Fahrenheit, P in atmospheres; at 10 atmospheres log₁₀P = 1. [measured finding] O: *Phil. Mag.* 4 pp. 481 to 492 (OCR; rows with clear digits only). G: the mean 9.60 of S11 is of a different size from 1.46 to 2.12; the writer reads pp. 487 to 490 for the reason before saying more. `[units.py §6, 6.1, 6.2, 6.6]`

**(18.123)** S: The footnote on J (PRINTED, RECOMPUTED). 1416/1390 = 1.0187 (print 1.019); 1430.6/1390 = 1.0292. [comparison by this book] O: p. 491. `[units.py §6, 6.3, 6.4]`

**(18.124)** S: The table of means, p. 490 (PRINTED, IMG). For the first entry of each row: 1.81 at 41½ and .98 at 171; the ratio .98/1.81 = .54 (RECOMPUTED). [measured finding] G: the writer rereads the column heads of p. 490 before using a column. `[units.py §6, 6.5]`

**(18.125)** S: Rankine's letter (PRINTED). "274.6" for "the true absolute temperature of melting ice"; κ "somewhere about 2° Centigrade" (postscript). [historical claim] O: *Phil. Mag.* ser. 4 vol. 5 pp. 6 to 9 (IMG). `[units.py §1]`

**(18.126)** S: The numbers fit (RECOMPUTED). 274.6 − 2.1 = 272.5, "about 272½" of *Trans. RSE* 20 p. 584 (read in 18.5); 1/E = 272.851 is 1.75 below 274.6. [comparison by this book] `[units.py §7, 7.13; §0, 0.1, 0.9]`

**(18.127)** S: The letter of 11 December 1852 comes 506 days before Thomson's reading of 1 May 1854 and 404 days before Rankine's reading of 19 January 1854. [historical claim] `[units.py §1]`

**Reserved numbers:** (18.128) to (18.180). **Consequence.** The chapter has the first measured departure from Mayer's hypothesis (40° to 170° F) and the letter that gives 274.6. Episode 18.4 follows the experiment to the number 273.7.

## Episode 18.4. 1853 to 1862: 273.7

**Situation.** Part I (*Phil. Trans.* 143 pp. 357 to 365; received Wednesday 15, read Thursday 16 June 1853; postscript Friday 14 October 1853, 121 days after receipt): the porous plug "adopted instead of a single orifice"; the table of p. 363: cooling .377, .362, .348 for P − P′ = 21.314, 21.157, 21.145 lb/in² at 19.19 °C (the print gives the P − P′ values; the book recomputes the quotients). Part II (*Phil. Trans.* 144 pp. 321 to 364; received and read Thursday 15 June 1854, 364 days after Part I): Table I of p. 325; the means of p. 329; the formula of p. 348 (J/μ = 1/E + t + [JKδ − (P′V′ − PV)]/(E H log(P/P′))); the table of p. 349 (eight rows; the printed "273·68", "272·85 + t", "an augmentation of ·83"); p. 350 second calculation (mean 288.82; "a correction of only −·03"); p. 352 "probably about 273·7"; p. 358 eq. (30) 273.72 (OCR); pp. 361 to 364 the specific heats. Part III (read Thursday 21 June 1860, 2198 days after Part II). Part IV (read Thursday 19 June 1862, 728 days after Part III; 2926 after Part II): p. 586 "within a few tenths of a degree of 273.7"; p. 587 the inverse-square law with c₀ = .92 (air) and 4.64 (carbonic acid); p. 589 t₀ = 273.7; it cites p. 350 and p. 352 of 1854. **The number 273.68 is on p. 349; the mean 288.82 is on p. 350.** One gas (air) gives the reduction; **"273.7 was measured on carbonic acid" is not supported.** Rankine's letter of Tuesday 9 May 1854 is quoted on p. 336 (37 days before the reading; C = 274). Ties: H2, H3 (`CH18-PLAN.md` section 4.1).[^184-1]

**(18.181)** S: Days (RECOMPUTED). Wednesday 15 June 1853 to Friday 14 October 1853: 121. Thursday 16 June 1853 to Thursday 15 June 1854: 364. Tuesday 9 May 1854 to 15 June 1854: 37. 15 June 1854 to Thursday 21 June 1860: 2198; to Thursday 19 June 1862: 2926; to Monday 24 April 1865: 3966. 21 June 1860 to 19 June 1862: 728. Friday 14 October 1853 to Thursday 15 June 1854: 244. [historical claim] `[units.py §1]`

**(18.182)** S: Part I second series (RECOMPUTED from printed rows). P total, bath, issuing, printed cooling: (36.069, 19.186, 18.810, .377), (35.912, 19.194, 18.832, .362), (35.900, 19.202, 18.854, .348); bath − issuing = .376, .362, .348, each within .0015 of the print. With the barometer P′ = 14.755: δ/(P − P′) = .01769, .01711, .01646. Last row of the third series p. 365: 15.270 − 15.238 = .032 (printed). [derivation with numerical data] O: Part I pp. 363 and 365 (IMG). `[units.py §4]`

**(18.183)** S: Table I of Part II, p. 325 (PRINTED rows, RECOMPUTED means). Seven rows; each cooling is bath − issuing. The means: water .5729, P 20.969, P′ 14.624, bath 17.006, issuing 16.898 (PRINTED means); cooling .1079 (print .108). .1079/(20.969 − 14.624) = .1079/6.345 = .0170 (print .0170). [measured finding] O: p. 325 (IMG). `[units.py §2, 2.1 to 2.8]`

**(18.184)** S: The means of p. 329 (RECOMPUTED). The seven values .0170, .0179, .0165, .0196, .0177, .0172, .0174 have the mean .01761 (print .0176). [measured finding] `[units.py §2, 2.9]`

**(18.185)** S: The formula of p. 348 (PRINTED). J/μ = 1/E + t + [JKδ − (P′V′ − PV)]/(E H log(P/P′)), with J = 1390, K = .238, H = 26224, E = .003665; this is the formula of Part I p. 357 with the term in P′V′ − PV kept. [definition] O: p. 348 (IMG). C: J, μ, E, K, δ, P, P′, H. `[units.py §0]`

**(18.186)** S: The table of p. 349 (PRINTED; RECOMPUTED mean). The eight values of the last column (J/μ at the temperature of the experiments, 16 °C by the book's reading of the subtraction of 16): 289.4, 289.3, 289.97, 290.065, 289.705, 289.59, 289.69, 289.73; mean 289.68; 289.68 − 16 = 273.68 (the print gives 273.68 on p. 349). [derivation with numerical data] O: p. 349 (IMG). `[units.py §3, 3.2, 3.3]`

**(18.187)** S: The sum rule (RECOMPUTED, FLAG). The last column should equal 1/E + 16 + col. 6 − col. 7 − col. 8 (E = .003665; 1/E + 16 = 288.851). Rows I and II give 289.418 and 289.334 (print 289.4, 289.3). Rows III to VIII give 289.341, 289.532, 289.340, 289.307, 289.152, 289.189, which differ from the print by −.63, −.53, −.37, −.28, −.54, −.54. The mean of the recomputed column is 289.33. [comparison by this book] G: **FLAG.** The cause of the difference is not found; the chapter shows the table and says so. `[units.py §3, 3.4 to 3.8]`

**(18.188)** S: Columns 6 and 7 (RECOMPUTED). Column 6 = J K δ/(E H ln(P/P′)) and column 7 = 1/E − 1/Ē with Ē = .0036534 + (.0000441/3.81)(P − P′)/(Π ln(P/P′)), Π = 2117/144, each within .03 of the printed value in every row. [comparison by this book] G: the book's reading of the symbols of columns 6 and 7; the formula for Ē is read from p. 349. `[units.py §3, 3.9, 3.10]`

**(18.189)** S: The second calculation, p. 350 (PRINTED; RECOMPUTED). The eight values 289.044, 289.008, 288.849, 289.112, 288.787, 288.722, 288.505, 288.559 have the mean 288.8232 (print 288.82). 288.82 − 288.851 = −.0313 (print "−·03"). 288.82 − 16 = 272.82 (not printed as such). [derivation with numerical data] O: p. 350 (IMG). `[units.py §3, 3.11, 3.12, 3.13]`

**(18.190)** S: Equation (30) (PRINTED, OCR). t₀ = 273.72 (p. 358); 273.72 − 273.68 = .04, "within one-twentieth of a degree" (print). 1/.003653431 = 273.72. [comparison by this book] G: OCR; the writer reads p. 358 on the image. `[units.py §3, 3.14; §0, 0.8]`

**(18.191)** S: The words (PRINTED). "probably about 273·7" (p. 352); 373.7 = 273.7 + 100 (Thomson 1854, §100). [definition] `[units.py §0, 0.5]`

**(18.192)** S: The air coefficient (RECOMPUTED). 1/.003665 = 272.851; for .00367, 272.48. [comparison by this book] `[units.py §0, 0.1, 0.6, 0.7]`

**(18.193)** S: The carbonic acid table, p. 336 (PRINTED rows, RECOMPUTED). Reduced cooling per 100 lb = cooling × 100/excess: 8.332, 7.888, 4.785 (print 8.33, 7.89, 4.78); the pure-gas step (3.472 × 100 − 1.052 × 4.49)/95.51 = 3.586 (print). [measured finding] O: p. 336 (IMG). `[units.py §2, 2.10, 2.11]`

**(18.194)** S: Rankine's simplified formula of p. 337 (FLAG). δ = 3P₀V₀aC/(K_p(T + C)²) with P₀V₀ = 17116, a = 1.9, C = 274, K_p = 300.7 gives 7.350, 7.041, 4.527 per 100 lb against the printed theoretical 8.27, 8.07, 4.96. The table used the general eq. (15), not this simplified formula; the book's reading of the units may differ. The ratio (T + C)² between 12.844 and 91.516 is 1.624; the printed reduced values give 8.33/4.78 = 1.743. [comparison by this book] G: **FLAG, not a failure.** The writer states that the table of p. 336 is from the general formula. `[units.py §2, 2.12 to 2.17]`

**(18.195)** S: Part IV, p. 587 (PRINTED, RECOMPUTED). The theoretical cooling c₀(273.7/(273.7 + t))² with c₀ = .92 (air) gives .92, .87, .70, .51 at 0, 7.1, 39.5, 92.8 (print .92, .87, .70, .51); with c₀ = 4.64 (carbonic acid) it gives 4.64, 4.4, 3.63, 3.23, 2.57, 2.52 at 0 to 97.5 °C (print the same, each within .015); the actual values for carbonic acid fall below: 3.41 against 3.63, 2.95 against 3.23, 2.16 against 2.57, 2.14 against 2.52. [comparison by this book] O: p. 587 (IMG). `[units.py §5, 5.1]`

**(18.196)** S: Part IV, p. 579 (FLAG). 5.049/60.601 = .0833 (print .0833); 3.586/74.938 = .0479 against the printed .0474. [comparison by this book] G: **FLAG.** `[units.py §5, 5.2, 5.3, 5.4]`

**(18.197)** S: The factor of p. 587 (RECOMPUTED). 2114/.299218 = 7065.1 pounds on the square foot for 100 inches of mercury; 49.06 pounds on the square inch. [comparison by this book] `[units.py §5, 5.5, 5.6]`

**(18.198)** S: Three zeros in a row (PRINTED). Rankine 272½ (p. 584) and 274.6 (11 December 1852; p. 578 OCR); Thomson 273·7 (p. 125 of V-21); Clausius "nahe 273" (p. 506). The plug gives 273.68 on p. 349. These are three definitions of the zero, not three measurements of one number (Part 1, units table). [comparison by this book] `[units.py §3, §0]`

**(18.199)** S: What Part IV says of 273.7 (PRINTED). p. 586: "within a few tenths of a degree of 273.7"; p. 589: t₀ = 273.7. The words "demonstrated" or "proved" are the print's only where the page prints them; the writer rereads p. 586 before quoting. [historical claim] `—`

**(18.200)** S: The 1854 number is 16 °C: the reduction at 16 °C to 0 °C uses 1/E + t (the book's reading: 273.68 = 289.68 − 16). [comparison by this book] `[units.py §3]`

**Reserved numbers:** (18.201) to (18.240). **Consequence.** The chapter has the number 273.68 with its three flags (the sum rule, eq. (30), the Rankine formula), the number 273.7 of 1862, and the Part IV table that departs for carbonic acid.

## Episode 18.5. 1853 to 1854: Rankine's heat-potential

**Situation.** Rankine's function F in three prints. (a) *Phil. Mag.* ser. 4 vol. 5 no. 30 (February 1853) pp. 106 to 117, read at Glasgow on Wednesday 5 January 1853, signed 31 December 1852: the cycle, H₁ = Q₁(F_B − F_A); F unnamed (p. 111). (b) *Trans. RSE* 20 art. IV Section VI, read Monday 17 January 1853, signed Glasgow 27 December 1852 (21 days before the reading): "heat-potential" F = ∫(dP/dQ) dV at constant Q (art. 50 p. 569, eqs (76), (77)); the cycle p. 570; (81) Q = k(τ − κ) p. 573; (82); (86) p. 575; κ = 2.1 °C and "about 272½ centigrade degrees" p. 584; 274.6 p. 578 (OCR). (c) *Phil. Trans.* 144 pp. 115 to 175, received Monday 5 December 1853, read Thursday 19 January 1854 (45 days later): "Thermo-dynamic function" art. 10 p. 126, eqs (11) to (14a); eq. (35) p. 147; Prop. XII p. 148; concluding remarks p. 175; "contemporaneously and independently" pp. 166 to 167 (OCR; type H). The divisor is Q, "actual heat"; the tie to a thermometer is a hypothesis (the print says "a law known by induction ... aided by a hypothesis"). Ties: H1 (Thomson to Rankine, 15 August 1850), H2.[^185-1]

**(18.241)** S: Days (RECOMPUTED). Monday 27 December 1852 to Monday 17 January 1853: 21. Wednesday 5 January 1853 to Monday 17 January 1853: 12. Monday 5 December 1853 to Thursday 19 January 1854: 45. Monday 17 January 1853 to Thursday 19 January 1854: 367. Thursday 19 January 1854 to Monday 1 May 1854: 102. [historical claim] `[units.py §1]`

**(18.242)** S: The heat-potential (PRINTED). F = ∫(dP/dQ) dV at constant Q, "heat-potential". [definition] O: *Trans. RSE* 20 art. 50 p. 569, eqs (76), (77) (IMG). C: F, P, Q, V. `—`

**(18.243)** S: The cycle (PRINTED). H₁ = Q₁(F_B − F_A); the efficiency is (Q₁ − Q₂)/Q₁ (eq. (79)). [derivation from an assumption] O: p. 570 (IMG). C: H₁, Q₁, Q₂. G: G1 to G3 (below). `—`

**(18.244)** S: Actual heat (PRINTED). Q = k(τ − κ), eq. (81) p. 573; (86) p. 575; κ = 2.1 °C; "about 272½". [hypothesis] O: *Trans. RSE* 20 pp. 573 to 575, 584. `—`

**(18.245)** S: The zero of Rankine (RECOMPUTED). 274.6 − 2.1 = 272.5. [comparison by this book] G: 274.6 is the zero of the gas thermometer on p. 578 (OCR); the book reads κ as 2.1 below it. `[units.py §7, 7.13]`

**(18.246)** S: The three divisors on one cycle (RECOMPUTED, exact fractions, 200 trials). With H₁ = Q₁dF, H₂ = Q₂dF, Q = k(t − κ): (H₁ − H₂)/H₁ = (Q₁ − Q₂)/Q₁; with T = t − κ, H₁/T₁ − H₂/T₂ = 0; H₁/Q₁ = (H₁/T₁)/k. With κ ≠ 0, H₁/t₁ − H₂/t₂ ≠ 0 (the sum H/t is constant only if t is counted from absolute cold). [derivation inside the model] C: k, κ, t, T. `[units.py §11]`

**(18.247)** S: The paper of 1854 (PRINTED). F = ∫dH/Q, "Thermo-dynamic function" (art. 10 p. 126, eqs (11) to (14a)); eq. (35) p. 147; Prop. XII p. 148; the closing remark p. 175. [definition; hypothesis] O: *Phil. Trans.* 144 (IMG). `—`

**(18.248)** S: The gaps (PRINTED, by the step 6 reading). G1: the two parts of the heat act independently; G2: the cycle with F_C − F_D = F_B − F_A; G3: the existence of F. [historical claim] G: not recomputed in units.py; the writer names the three and does not claim a proof. `—`

**(18.249)** S: The F of 1853 and the F of 1854 differ (the step 6 reading: the F of 1853 is constant on a curve of no transmission only if φ′ = −1). [historical claim] G: **not recomputed in units.py**; the writer rereads p. 111 and art. 10 before writing this. `—`

**(18.250)** S: Judgement in print (PRINTED, type H). Clausius judges Rankine's proof insufficient in the paper read at Samaden (Annalen 120 pp. 435 to 439; 18.9). Rankine's own words "contemporaneously and independently" (pp. 166 to 167) are OCR. [historical claim] `—`

**Reserved numbers:** (18.251) to (18.300). **Consequence.** The chapter has Rankine's divisor Q and the hypothesis that ties it to a thermometer. Episode 18.6 takes a divisor that is defined, not assumed.

## Episode 18.6. Monday 1 May 1854: "Part V" of volume 21

**Situation.** Thomson's paper, *Trans. RSE* 21 pp. 123 to 171, "(Read 1st May 1854.)", read 102 days after Rankine's reading [units.py §1]. The Phil. Mag. of 1856 calls it Part VI. Law I and Law II are printed on p. 124; §99 gives the definition of the absolute temperature by the ratio of heats of a perfectly reversible cycle; §100 the convention, "273·7 on the absolute scale ... boiling point 373·7" (p. 125; no data and no formula in this paper); §101 p. 126 the sum Σ H_t/t = 0, eq. (1), proved by a chain of engines; eq. (2) p. 127; §106 p. 128 "only a hypothesis"; §§111 to 112 eqs (3) to (9), pp. 130 to 132; eqs (10), (11) p. 134; (13) to (17) p. 135; (18), (19) p. 136; table of neutral points §134 p. 145, "Inserted September 15, 1854"; additions dated 13, 15 and 27 September 1854, printed after 27 September, 149 days after the reading; §172 p. 167 "absolute temperature". The print names neither Clausius nor Rankine nor Helmholtz; it names "Mr Joule's conjecture" and the "joint communication" with Joule (pp. 124 to 126); a footnote of p. 124 says the scale of 1854 is "a more convenient assumption" pointed to by Joule's conjecture and that the scale of 1848 had "very wide discrepance". "Reversible" and "irreversible" are printed; "dissipation of energy by conduction" is on p. 129 (OCR). **Chapter 16 hands forward the scale of 1848 against the scale of 1854 (reprint p. 106, note of 4 November 1881, type R): this episode pays that debt.** Ties: H3.[^186-1]

**(18.301)** S: Days (RECOMPUTED). Thursday 19 January 1854 to Monday 1 May 1854: 102. Monday 1 May 1854 to Wednesday 27 September 1854: 149. Monday 15 December 1851 to 1 May 1854: 868. Monday 1 May 1854 to Thursday 15 June 1854 (Part II read): 45. [historical claim] `[units.py §1]`

**(18.302)** S: Law I and Law II (PRINTED). The words of p. 124 are quoted by the writer; the chapter writes "Law I" and "Law II" as the print does, and not "first law". [definition] O: V-21 p. 124 (IMG). `—`

**(18.303)** S: The definition of the scale (PRINTED). §99 p. 125: the temperatures t₁ and t₂ are in the ratio of the heats taken in and given out by a perfectly reversible cycle between them. [definition] O: V-21 §99 p. 125 (IMG). C: t (Thomson's), H_t. `—`

**(18.304)** S: The convention (PRINTED). §100 p. 125: "273·7 on the absolute scale", the boiling point "373·7"; 273.7 + 100 = 373.7. [definition] O: p. 125 (IMG). `[units.py §0, 0.5]`

**(18.305)** S: Equation (1) (PRINTED; RECOMPUTED chain). Σ H_t/t = 0 for a closed cycle, p. 126. A chain of n − 1 engines at the intermediate temperatures leaves heat only at the last two temperatures; Law II with §99 gives Σ H_k/t_k = 0 (symbolic, n = 5; 200 exact trials). The line printed for H_t(n) has a minus sign and no multiplication sign; the book reads it as a product with a minus sign. [derivation] O: p. 126 (IMG). C: H_k, t_k. G: **FLAG**: the print's index "n − 2" is one off from the book's chain. `[units.py §9, 9.1 to 9.5]`

**(18.306)** S: A Carnot cycle of two temperatures (RECOMPUTED). From h₁/h₂ = t₁/t₂, h₁/t₁ − h₂/t₂ = 0. [derivation] `[units.py §9, 9.6]`

**(18.307)** S: Equation (2) (PRINTED). W + J Σ H = 0 (p. 127). [derivation from an axiom] O: p. 127 (IMG). `—`

**(18.308)** S: Section 106 (PRINTED). p. 128: the result for a body that undergoes a change of volume is "only a hypothesis". [hypothesis] `—`

**(18.309)** S: The thermo-electric chain (RECOMPUTED, symbolic). (14) differentiated gives (15); (16) σ₁ − σ₂ = Π/t − dΠ/dt; (17) F = J ∫ Π/t dt; (19) F = J Π τ/t. [derivation] O: V-21 pp. 135 to 136 (IMG). G: the second expression is printed "(18)"; it is the misprint for (19) (p. 136). `[units.py §10, 10.1 to 10.4]`

**(18.310)** S: Section 120 (RECOMPUTED). If σ₁ = σ₂ then Π/t is a constant, Π proportional to t. [derivation inside the model] `[units.py §10, 10.5]`

**(18.311)** S: The table of neutral points, §134 p. 145 (PRINTED): 15 columns from −14 to 280, "Inserted September 15, 1854" (Friday 15 September 1854). [measured finding or table of the print; the writer reads the page] `[units.py §1, 1.f]`

**(18.312)** S: The three divisors side by side (PRINTED and RECOMPUTED). Q = k(t − κ) (Rankine; hypothesis; 18.5); t (Thomson; defined by the ratio of the heats); T = a + t (Clausius; Nebenannahme; 18.7). With T = t − κ the three sums agree on one cycle (18.246). The scale of 1854 is not the scale of 1848; the formula of the reprint p. 106 (1881) is type R. [comparison by this book] `[units.py §11]`

**Reserved numbers:** (18.313) to (18.360). **Consequence.** The chapter has the absolute temperature as a definition, the number 273.7 given without data, and the sum Σ H/t = 0 with its proof by engines.

## Episode 18.7. 1854: number 12 of volume 93

**Situation.** Clausius, "Ueber eine veränderte Form des zweiten Hauptsatzes der mechanischen Wärmetheorie", *Annalen der Physik und Chemie* 93 No. 12 pp. 481 to 506 (page = leaf + 481). "Decemberheft 1854" is Clausius's own word of 1864; no issue day was found. (I) Q = U + A W (p. 484). The Grundsatz is on p. 488: "es kann nie Wärme aus einem kälteren in einen wärmeren Körper übergehen, wenn nicht gleichzeitig eine andere damit zusammenhängende Aenderung eintritt". The equivalence is defined on p. 493; "Aequivalenzwerth" p. 494; (4) to (9) pp. 495 to 497; the theorem p. 497 to 498; N and (10), (11) p. 499; (II) ∮dQ/T = 0 p. 500; (12), (13), (13a), (14) pp. 502 to 503; "uncompensirte Verwandlung" p. 504 ("nur positiv"; no formula for the non-reversible case); T = a + t eq. (18) p. 506 by the "Nebenannahme". The print names Carnot, Clapeyron, Regnault, Mariotte and Gay-Lussac; **it names neither Thomson nor Rankine.** "Umkehrbar" is the print's word; "reversible" is not. Clausius's footnote of p. 502 on the Clapeyron memoir gives the volume of the first printing (19) and the reprint (14). The print has no word "Entropie". Ties: none documented for 1854.[^187-1]

**(18.361)** S: Pages and dates (PRINTED, RECOMPUTED). Annalen 93 No. 12 pp. 481 to 506; the first reading dates of the three papers: Thursday 19 January 1854 (Rankine), Monday 1 May 1854 (Thomson); no reading date of Clausius's paper is found. [historical claim] `[units.py §1]`

**(18.362)** S: The first law of the paper (PRINTED). Q = U + A W, p. 484; (1) to (3) pp. 485 to 487. [definition] O: IMG. G: the chapter writes "the equivalence of heat and work" and not "first law" for the print of 1854. `—`

**(18.363)** S: The Grundsatz (PRINTED, p. 488). The German words are quoted by the writer; the 1850 form is in chapter 17. [definition] `—`

**(18.364)** S: The functional equation (RECOMPUTED, symbolic). From (5) −Qf(t) + Q₁F(t₁, t₂) = 0, (6) Q′f(t′) + Q₁F(t₂, t₁) = 0 and (4) F(t₂, t₁) = −F(t₁, t₂): (7) −Qf(t) + Q′f(t′) = 0 and (8) F(t, t′) = f(t′) − f(t). [derivation] O: pp. 495 to 497 (IMG). `[units.py §12, 12.1, 12.2]`

**(18.365)** S: The passage of Q from T₁ to T₂ equals the double transformation (RECOMPUTED). Q(1/T₂ − 1/T₁) = Q/T₂ + (−Q)/T₁. [derivation] O: p. 498 (IMG). `[units.py §12, 12.3]`

**(18.366)** S: N and the cycle (PRINTED; RECOMPUTED). N = Σ Q/T (p. 499); for a reversible cycle of two reservoirs N = 0 gives Q_c/Q_h = T_b/T_a; (II) ∮dQ/T = 0 is on p. 500. [derivation] G: the paper says that (II) holds for "umkehrbar" cycles; no formula for the other case. `[units.py §12, 12.4]`

**(18.367)** S: The complete-differential step (RECOMPUTED, symbolic). (12) the condition (Q_v T′ − T(Q_vt − Q_tv)) = 0; (13) Q_v dT/dt = A T dp/dt; (14) with T = a + t, C = A(a + t). [derivation] O: pp. 502 to 503 (IMG). C: C = A(a + t) is (17.63). `[units.py §12, 12.5, 12.6]`

**(18.368)** S: The assumption of p. 505 (RECOMPUTED). With dQ/dv = A p, (15) (dT/dt)/T = (dp/dt)/p; with p = (a + t)/v times a constant, (16) (dp/dt)/p = 1/(a + t); (17) T = (a + t) times a constant; (18) T = a + t (p. 506). a = 1/α = 272.851 for α = .003665 and 272.48 for α = .00367. [derivation from an assumption] G: the print says T = a + t "die absolute Temperatur"; the assumption is the "Nebenannahme" (p. 505). `[units.py §12, 12.7, 12.8; §0, 0.1, 0.6, 0.7]`

**(18.369)** S: Uncompensated transformation (PRINTED). p. 504: "uncompensirte Verwandlung" is "nur positiv", in words. [historical claim] O: p. 504 (IMG). `—`

**(18.370)** S: The names (PRINTED). Carnot, Clapeyron, Regnault, Mariotte, Gay-Lussac; not Thomson, Rankine or Helmholtz. [historical claim] `—`

**Reserved numbers:** (18.371) to (18.420). **Consequence.** The chapter has the Grundsatz and the integral ∮dQ/T = 0, a divisor T given by an assumption, and a print that names none of the other two.

## Episode 18.8. 1855 and 1856: three letters from three towns

**Situation.** Thomson to Helmholtz from Creuznach, Tuesday 24 July 1855: "I would look forward on my own account with the greatest pleasure to such an opportunity of making your acquaintance, which I have been anxious to do ever since I first had the 'Erhaltung der Kraft' in my hands" (Thompson vol. 1 p. 309, OCR); Helmholtz writes to his wife on Monday 6 August 1855: "He far exceeds all the great men of science ..." (p. 310, OCR; document of one side). The British Association at Glasgow, Wednesday 12 September 1855 (50 days after the letter), where Thomson "communicated no fewer than six papers" (p. 310, OCR). Clausius writes from Zürich on Thursday 20 March 1856 (*Phil. Mag.* ser. 4 vol. 11 pp. 388 to 390; CC BY-NC, **text only**); Thomson answers from Oakfield, Moss Side, Manchester on Monday 12 May 1856 (53 days; vol. 11 pp. 447 to 448); Joule's note of Monday 20 October 1856 (vol. 12 p. 385; public domain by age) and Clausius's reply of Sunday 16 November 1856, signed Zürich (27 days; vol. 12 pp. 462 to 463): "an inaccuracy of expression" and "his beautiful investigations"; closing "misunderstanding". Chapter 17 (E17) has the first exchange; the images are compared again here and the exchange with Joule is new. The dispute of Clausius and Helmholtz (1852 to 1854; Annalen 89 pp. 568 to 579, 91 p. 241) is on the discharge potential, on central forces and on Holtzmann; **it is not a priority dispute** (the word "Priorität" is not in Clausius's note). The Joule–Clausius exchange is the first tie of Joule with Clausius in a document. Ties: H5, H6, H6b, H7.[^188-1]

**(18.421)** S: Days (RECOMPUTED). Tuesday 24 July 1855 to Monday 6 August 1855: 13; to Wednesday 12 September 1855: 50. Thursday 20 March 1856 to Monday 12 May 1856: 53. Monday 12 May 1856 to Monday 20 October 1856: 161. Monday 20 October 1856 to Sunday 16 November 1856: 27. Sunday 16 November 1856 to Monday 24 April 1865: 3081. [historical claim] `[units.py §1]`

**(18.422)** S: The two exchanges (PRINTED). The quotations are those of the print (*Phil. Mag.* 11 pp. 388 to 390, 447 to 448; 12 pp. 385, 462 to 463); the writer reads each on the page (vol. 11 text only). [historical claim] `—`

**(18.423)** S: The dispute of 1852 to 1854 (PRINTED, OCR for the notes). Clausius and Helmholtz: Helmholtz's note of 1853, Clausius's note (Annalen 89 pp. 568 to 579), Helmholtz's reply (91 p. 241). [historical claim] `—`

**(18.424)** S: The address (FLAG). Thomson's letter of 12 May 1856 carries the head "Oakfield, Moss Side, Manchester" and Joule's note of 20 October 1856 is dated "Oakfield, Moss Side". The book infers that Thomson wrote from Joule's house on 12 May; no document read says that Thomson was there on that day. [historical claim; inference] `—`

**(18.425)** S: Part II and 1856 (RECOMPUTED). Thursday 15 June 1854 (Part II read) to Thursday 20 March 1856: 644 days. The joint patent No. 2547 of 1854 (Thomson, Rankine, James Thomson) was abandoned (Thompson vol. 1 p. 349, OCR; PRINTED in the book, no day count). [historical claim] `[units.py §1]`

**Reserved numbers:** (18.426) to (18.480). **Consequence.** The chapter has three exchanges of letters in print and their dates. Episode 18.9 goes to the papers of 1862 and 1863.

## Episode 18.9. 1862 and 1863: Zürich and Samaden

**Situation.** Clausius reads the paper "Ueber die Anwendung des Satzes von der Aequivalenz der Verwandlungen auf die innere Arbeit" at Zürich on Monday 27 January 1862 (Annalen 116 pp. 73 to 112; 91 days before Thomson's reading). Thomson reads "On the Secular Cooling of the Earth" at the Royal Society of Edinburgh on Monday 28 April 1862, Professor Christison in the chair (*Trans. RSE* 23 pp. 157 to 169; the notice, *Proc. RSE* 4 pp. 610 to 611). Part IV of Joule and Thomson is read on Thursday 19 June 1862 (52 days after 28 April). Clausius reads his answer to Hirn at Samaden on Tuesday 25 August 1863 (*Annalen* 120 No. 11 pp. 426 to 452; 484 days after the Earth paper). The Earth paper cites the dissipation paper (§4, footnote) and the Joule-Thomson papers (§22); **it names neither Clausius nor Rankine.** "Dissipation" and "energy" are in the print; "entropy" is not. The notice prints 50 to 500 million years, the paper 20 to 400 million. A letter of Mayer to Clausius (June 1862) is one line. Ties: H9 (Clausius against Hirn, one side seen), H11.[^189-1]

**(18.481)** S: Days (RECOMPUTED). Monday 27 January 1862 to Monday 28 April 1862: 91. 28 April to Thursday 19 June 1862: 52. 28 April 1862 to Tuesday 25 August 1863: 484. 25 August 1863 to Monday 24 April 1865: 608. 27 January 1862 to 24 April 1865: 1183. [historical claim] `[units.py §1]`

**(18.482)** S: The integral of 1862 (PRINTED). (I) ∮dQ/T = 0 and (Ia) ≥ 0 (heat given out positive), p. 77; "Disgregation" named p. 79. [definition] O: Annalen 116 (IMG). `—`

**(18.483)** S: The equations of the paper (PRINTED). (1) dQ + dH + A dL = 0 p. 85; (2) dZ = A dL/T p. 87; (3) Z = Z₀ + A ∫dL/T; (4), (5), (II) pp. 88 to 89, reversible only; Rankine's F (8) to (12) pp. 91 to 92; (14) p. 94. [definition; derivation] O: IMG. `—`

**(18.484)** S: The premise on H (PRINTED). p. 95: that the heat H in the body depends on T only is stated as an assumption shown "hinreichend und nothwendig" for (III) ∮dH/T = 0. The paper of 1863 p. 439 states the same sentence as a "Schluss" of the Grundsatz and the law "wirksame Kraft der Wärme proportional der absoluten Temperatur". **The words differ between 1862 and 1863.** [historical claim] O: IMG. `—`

**(18.485)** S: (17) to (22) (RECOMPUTED, symbolic). (20) with (18) leaves N/T², so N = 0 (22). [derivation from an assumption] O: pp. 95 to 97. `[units.py §13, 13.1, 13.2]`

**(18.486)** S: The signs (RECOMPUTED, symbolic). Clausius 1862 counts heat given out as positive: dQ₁₈₆₂ = −dQ₁₈₆₅. (II) of 1862 is dS − dQ/T = 0 of 1865 for dS = dH/T + dZ. (2a), (5a), (IIa) pp. 107 to 109: "Uncompensirte Verwandlungen können nur positiv seyn" (p. 109). [derivation] `[units.py §13, 13.3]`

**(18.487)** S: Equations (23) to (29) (PRINTED; RECOMPUTED). (29) Z − Z₀ = m c log(T₀/T) p. 112 with the absolute-zero sentence; for a perfect gas Z = A R log v gives (1/A) dZ/dv = dp/dT. −dH/T₁ + dH/T₂ = dH(T₁ − T₂)/(T₁T₂) > 0 for T₁ > T₂. [derivation] O: pp. 110 to 112. `[units.py §13, 13.4, 13.5, 13.6]`

**(18.488)** S: The model of the Earth paper (PRINTED, RECOMPUTED symbolic). dv/dt = κ d²v/dx²; dv/dx = V/√(πκt) e^(−x²/(4κt)); v = v₀ + (2V/√π)∫₀^(x/(2√(κt))) e^(−z²) dz; ∫₀^∞ e^(−z²) dz = √π/2. [derivation] O: *Trans. RSE* 23 pp. 161 to 162 (IMG). C: κ = 400 ft²/yr (the print, from Thomson 1860). `[units.py §14, 14.1 to 14.3]`

**(18.489)** S: The numbers of §15 and §16 (PRINTED, RECOMPUTED). √(π · 400) = 35.4; e^(−5.6) = 1/270; 3 000 000 ft = 568 miles; √(π κ t) at t = 10⁸ years: 354 491 (print 354 000); 4κt = 1.6 × 10¹¹; 354000/7000 = 50.57 (print 1/50.6); 7000/(√π/2) = 7899 (print 7900); the surface gradient 1/50.64 (print 1/51); at 800 000 ft the ratio is .0183 (< 1/50) and the gradient below 1/2550. [derivation with numerical data] `[units.py §14, 14.4 to 14.16]`

**(18.490)** S: The gradient at 400 000 ft (FLAG). Print: 1/141. Recomputed: 1/137.7. [comparison by this book] G: **FLAG**, 2.4 per cent. `[units.py §14, 14.13, 14.14]`

**(18.491)** S: The table of p. 164 (PRINTED, RECOMPUTED). The gradient is 2 °F per foot at 10 000 years (recomputed 1.975); 1, 1/2, 1/10, 1/50 °F per foot at 40 000, 160 000, 4 000 000, 100 000 000 years (exact by the inverse square root); 96 000 000 = 10⁸ − 4 × 10⁶; the thickness of the crust has grown from 1/5 of its present value (√(4 × 10⁶/10⁸) = 1/5). [derivation with numerical data] `[units.py §14, 14.17 to 14.19]`

**(18.492)** S: The ages (RECOMPUTED). t = V²/(π κ G²) with κ = 400 and G = 1/50: 198.9 million years for V = 10 000 °F (print 200 million); 97.5 million for V = 7000 °F (print 98 million). 200/98 = 2.0408 = (10 000/7000)². The print writes "98 000 000 years ago" without "most probable". [derivation with numerical data] O: p. 160 (IMG). `[units.py §14, 14.20 to 14.22]`

**(18.493)** S: Poisson's transit (RECOMPUTED). With G = 1/50 and κ = 400, a transit 1250 and 5000 years ago needs an excess of 25.07 and 50.13 °F (print 25 and 50). [derivation with numerical data] `[units.py §14, 14.23, 14.24]`

**(18.494)** S: The limits (FLAG). The print gives 20 000 000 and 400 000 000 years (p. 161). With V = 7000 and κ = 400, G = 1/15 gives 8.8 million; 1/20 gives 15.6; 1/50 gives 97.5; 1/100 gives 389; 1/110 gives 471. The print does not give the inputs of the two limits. The notice of 28 April 1862 gives 50 and 500 million: ratios 2.5 and 1.25. [comparison by this book] G: **FLAG.** `[units.py §14, 14.25 to 14.30]`

**(18.495)** S: The words (PRINTED). p. 157 §2: "the irrevocable loss (by dissipation, not by *annihilation*) of a very considerable proportion of the entire energy initially in store" (solar system, not "the world"); p. 158 §4 cites "On a Universal Tendency in Nature to the Dissipation of Mechanical Energy". [historical claim] O: IMG. `—`

**(18.496)** S: Hirn's operation (PRINTED; RECOMPUTED). The gas at 0 °C in cylinder A is driven slowly into B through a tube at 100 °C; the first small quantity expands by about 100/273 = .366 of its volume; the mean temperature is "etwa 120°" (pp. 442 to 443). Clausius's answer: the heat of the steam warmed the gas first from 0° to 100° and then from 100° to 120° (pp. 445 to 447). [historical claim] `[units.py §14, 14.31]`

**(18.497)** S: The last page of 1863 (PRINTED, p. 452). The sum of the "Verwandlungswerthe" of the heat in the bodies concerned increases or, as a limiting case, stays unchanged, "aber nie ... abnimmt". The Verwandlungswerth is ∫ m c dT/T = m c log(T/T₀) (pp. 450 to 451). There is no "Entropie" and no symbol S in the paper. [definition] `—`

**(18.498)** S: The Grundsatz of 1863 (PRINTED). The 1850 form on p. 431 and p. 439, and "ohne eine andere bleibende Veränderung, welche als ein Aequivalent anzusehen ist" (p. 433). [definition] `—`

**(18.499)** S: Rankine's proof (judgement in print). pp. 435 to 439: Clausius judges the proof unproved (Rankine's "real specific heat" as a quantity independent of the volume). Rankine's two quoted sentences are from *Phil. Mag.* ser. 4 vol. 7 p. 10 and the Manual (1859) p. 307, by Clausius's footnotes (type H for the quotation). [historical claim] `—`

**Reserved numbers:** (18.500) to (18.540). **Consequence.** The chapter has Clausius's quantity Z and the Verwandlungswerth, Thomson's Earth paper with its numbers, and the sentence of 1863 on a sum that cannot decrease. Episode 18.10 gives the name.

## Episode 18.10. 1865 to 1868: a name

**Situation.** Clausius reads "Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie" at Zürich on Monday 24 April 1865 (*Annalen* 125 No. 7 pp. 353 to 400; the month of print from the Hirst footnote, OCR). On Tuesday 22 August 1865 (120 days later) he reads at Geneva (disgregation and the true capacity for heat; *Phil. Mag.* 31 p. 28, footnote). Rankine's paper of Monday 4 September 1865 (13 days later) prints "entropie" in a footnote (*Phil. Mag.* October 1865, p. 244, pp. 407 to 410). Rankine's letter of Wednesday 15 November 1865 (85 days after Geneva) and Clausius's English print of January 1866 (*Phil. Mag.* 31 pp. 28 and 33, editor's footnote pointing back to p. 407). Clausius's lecture of Monday 23 September 1867 ("Die Entropie der Welt strebt einem Maximum zu"). Hirst's print of 1867 renders "Welt" as "universe" (p. 365; OCR). Tait's *Sketch of Thermodynamics* (1868) uses "entropy" with the opposite sign (pp. 29, 102; OCR). Ties: H10 (Rankine and Clausius, 1865 to 1866, both directions; the order of acts is the reverse of the order of the prints).[^1810-1]

**(18.541)** S: Days (RECOMPUTED). Monday 24 April 1865 to Tuesday 22 August 1865: 120. 22 August to Monday 4 September 1865: 13. 22 August 1865 to Wednesday 15 November 1865: 85. 24 April to 15 November 1865: 205. 4 September to 15 November: 72. 24 April 1865 to Monday 23 September 1867: 882. [historical claim] `[units.py §1]`

**(18.542)** S: The first step (PRINTED). (57), (58) p. 386 (U); (59) dS = dQ/T and (60) S = S₀ + ∫dQ/T p. 387; the complete-differential step is asserted ("so muß ... seyn"), not shown; (61) p. 387. [definition] O: Annalen 125 (IMG). `—`

**(18.543)** S: H, Y, Z (PRINTED). H, Y, Z p. 388; (62), (63) p. 389: S = Y + Z, dS = dH/T + dZ, S − S₀ = (Y − Y₀) + (Z − Z₀); dH/T is a complete differential when H depends on T only. [definition] O: pp. 388 to 389 (IMG). `[units.py §13, 13.11]`

**(18.544)** S: The name (PRINTED, p. 390). Equation (64) ∫dQ/T = S − S₀; the word "Entropie" with "ἡ τροπή" and "absichtlich dem Worte Energie möglichst ähnlich gebildet". Six quantities pp. 390 to 391. [definition] O: IMG. G: the name is explained by Clausius in the print; "Clausius named entropy to honour Thomson or Rankine" is not supported. `—`

**(18.545)** S: (65) to (67) (RECOMPUTED, symbolic). With p v = R T and C = c + A R, (65) dS = (C/T)dT − A(∂v/∂T)_p dp gives (66) dS = c dT/T + A R dv/v; (65) is integrable; (67) S − S₀ = c log(T/T₀) + A R log(v/v₀), independent of the path (TEST: c = 3/2 and A R = 1, T from 1 to 2 and v from 1 to 3: 2.138). [derivation] O: pp. 392 to 393. G: C = c + A R is the book's input; the print's relation is on a page the step 6 agent did not read. `[units.py §13, 13.7, 13.8, 13.10]`

**(18.546)** S: (68) to (71) (PRINTED; RECOMPUTED). (68), (69) p. 395; (70) N = −∫dQ/T p. 396; (71) N = S − S₀ − ∫dQ/T p. 397 (from (70) and (64) for a reversible return). For no heat taken, S − S₀ = N, which is not negative if N is not (the book's inference, not printed). [derivation] O: IMG. `[units.py §13, 13.9]`

**(18.547)** S: The two statements (PRINTED, p. 400). "1) Die Energie der Welt ist constant. 2) Die Entropie der Welt strebt einem Maximum zu." Given "als ein Resultat" with no derivation; "Welt" occurs only on p. 400 ("Weltall" pp. 398 to 400). Thomson's credit with *Phil. Mag.* ser. 4 vol. 4 p. 304 is on p. 398. No Rankine is named in the paper. [historical claim] O: IMG. `—`

**(18.548)** S: The dates of the exchange with Rankine (RECOMPUTED). See (18.541). [historical claim] `[units.py §1]`

**(18.549)** S: Tait and Hirst (PRINTED, OCR). Hirst 1867 p. 365: "Welt" as "universe". Tait 1868 pp. 29 and 102: "entropy" with the opposite sign. [historical claim] `—`

**(18.550)** S: The sign of 1862 against 1865 (RECOMPUTED). See (18.486): dQ₁₈₆₂ = −dQ₁₈₆₅ and dS = dQ/T. [derivation] `[units.py §13, 13.3]`

**Reserved numbers:** (18.551) to (18.600). **Consequence.** The chapter ends on a name that Clausius defines in print and on two statements that he gives as a result.

# Part 3. Joins

A join is the last paragraph of one episode and the first paragraph of the next. Kind: person, dated document, object, or "two dates only". The writer of the second paragraph names the tie in its first sentence.

| Join | Last paragraph (end of) | First paragraph (start of) | Kind and tie |
|---|---|---|---|
| 0a | chapter 17, `ch17/ep178.md`: the question of the expanding gas and (17.31), C = A(a + t), μ = J/(a + t); the last sentence "Joule and Thomson took up the question with experiments from 1852; chapter 18 begins there." | 18.1, from Monday 15 December 1851 | dated document. **The first sentence of 18.1 must not repeat that sentence or (17.160).** It says that the paper of 15 December 1851 comes 126 days before the dissipation paper and before the experiments of May 1852. The main agent rereads `ch17/ep178.md` if its last sentence changes. |
| 0b | chapter 16, `ch16/chapter16.md`: the scale of 1848 against the scale of 1854 (reprint p. 106, note of 4 November 1881, type R) | 18.6 (the debt is paid there); the chapter head says in one sentence that the debt is paid in 18.6 | object. The first sentence of 18.6 names the footnote of V-21 p. 124 ("a more convenient assumption") and the formula of 1881, and says that the formula is not in the print of 1848. |
| 18.1 to 18.2 | the footnote of p. 482; equation (10) without 1/J | Monday 19 April 1852 | two dates only: 126 days. The object is Thomson's name on both papers and "dissipation" against "energy". |
| 18.2 to 18.3 | the dissipation paper; the printed T that disagrees with the engine condition; the note of 14 January 1853 | Manchester and Belfast, 1852 | person and dated document: Joule and Thomson, the British Association at Belfast, Friday 3 September 1852, 137 days after 19 April. |
| 18.3 to 18.4 | the Supplement; Rankine's 274.6 | Part I, Wednesday 15 June 1853 | object: the porous plug "adopted instead of a single orifice". Friday 3 September 1852 to Wednesday 15 June 1853 (Part I received): 285 days [units.py §1]. **Not "adopted at Rankine's suggestion".** |
| 18.4 to 18.5 | 273.68 and its three flags; the zero 273.7 | Rankine, Monday 17 January 1853 and Thursday 19 January 1854 | two dates only and one object: the number 274.6 and "272½" both in prints before Part II; the first sentence names Rankine's heat-potential. |
| 18.5 to 18.6 | Rankine's divisor Q; the gaps G1 to G3 | Thomson, Monday 1 May 1854 | dated document: 102 days after Rankine's reading. V-21 does not name Rankine. |
| 18.6 to 18.7 | the sum Σ H/t = 0 and the definition of §99; 273.7 | Annalen 93, No. 12 | object: the same relation Σ Q/T = 0, with a different divisor, in a print that names neither Thomson nor Rankine. |
| 18.7 to 18.8 | Clausius's Grundsatz and T = a + t | Thomson's letter to Helmholtz of 24 July 1855 | two dates only: the German print, then the first letter of the pair in the record (the Annalen print is the object that all three letters later refer to). |
| 18.8 to 18.9 | the exchange of letters; "misunderstanding" | Zürich, Monday 27 January 1862 | two dates only: 3 081 days from 16 November 1856 to 24 April 1865; 1862 comes between (Clausius reads again). |
| 18.9 to 18.10 | the sentence on the sum of Verwandlungswerthe (1863); Thomson's Earth paper | Monday 24 April 1865 | dated document: the paper of 1865 follows the paper of 1863 after 608 days. |
| 18.10 to chapter 19 | the statements on the Welt; Rankine's and Tait's uses of the word | chapter 19 | object: Rankine's engine (17.137) goes to chapter 19; the writer of 19.1 names the two statements of p. 400. |

**Date check of the joins.** Monday 21 April 1851 to Monday 15 December 1851: 238. Thursday 15 August 1850 to 15 December 1851: 487. Monday 15 December 1851 to Monday 19 April 1852: 126; to Saturday 11 December 1852: 362; to Monday 1 May 1854: 868. 19 April 1852 to Friday 3 September 1852: 137; to Friday 14 January 1853: 270. Friday 3 September to Saturday 11 December 1852: 99. Saturday 11 December 1852 to Thursday 19 January 1854: 404; to Monday 1 May 1854: 506. Monday 17 January 1853 to Thursday 19 January 1854: 367. Monday 5 December 1853 to 19 January 1854: 45. 19 January 1854 to 1 May 1854: 102. 1 May to Thursday 15 June 1854: 45; to Wednesday 27 September 1854: 149. Thursday 16 June 1853 to Thursday 15 June 1854: 364. 15 June 1854 to Thursday 21 June 1860: 2198; to Thursday 19 June 1862: 2926; to Monday 24 April 1865: 3966. Thursday 20 March 1856 to Monday 12 May 1856: 53. Monday 20 October 1856 to Sunday 16 November 1856: 27. Monday 27 January 1862 to Monday 28 April 1862: 91; 28 April to Thursday 19 June 1862: 52; 28 April 1862 to Tuesday 25 August 1863: 484. Monday 24 April 1865 to Tuesday 22 August 1865: 120; to Wednesday 15 November 1865: 205. All by `[units.py §1]`.

---

# Part 4. Changes of fact, records with no source, doubts

**4.1 Decisions of this frame.**

1. **Episodes: 10, as in the plan.** Each has a document group of its own and between 5 and 20 fixed lines (18.1: 10; 18.2: 7; 18.3: 7; 18.4: 20; 18.5: 10; 18.6: 12; 18.7: 10; 18.8: 5; 18.9: 19; 18.10: 10; total 110). Episodes 18.4 and 18.9 are long; the main agent may split 18.4 at (18.193) (Table I and the table of p. 349 up to (18.192); carbonic acid, Part IV and the zeros from (18.193)) and 18.9 at (18.488) (Clausius 1862 and 1863 up to (18.487); the Earth paper from (18.488)). If it splits, the block keeps its numbers.
2. **D1 Tait and Hirn.** They stay only where a documented act was found. Hirn: Clausius's footnotes and his book. Tait: the sign of 1868.
3. **D2 Priority.** "First in what I read", with the dates of reading: Rankine, Thursday 19 January 1854; Thomson, Monday 1 May 1854 (102 days later). Clausius, Annalen 93 No. 12: "Decemberheft 1854" is his own 1864 word; no issue day. **No verdict.**
4. **D3 Clausius and Helmholtz.** A dispute on the discharge potential, central forces and Holtzmann. The word "Priorität" is not in Clausius's note.
5. **D4 Licences.** *Phil. Mag.* vol. 4 (Supplement) and vol. 11 (letters of 1856) are CC BY-NC: text only, no image. Vol. 12 and vol. 5 are public domain by age. `sim_*` scans with no rights field are public domain by age.
6. **D5 Chapter 17 boundary.** 18.1 begins at 15 December 1851 and does not repeat (17.160) or the last sentence of chapter 17.
7. **D6 The 273.7 chain.** 273.68 is on p. 349; 288.82 on p. 350; "probably about 273·7" on p. 352. The chapter shows the chain with the print's words and the three flags (the sum rule; eq. (30); the Rankine formula). **One gas, air, gives the number.**
8. **D7 Three zeros.** A table with Rankine 272½ (and 274.6), Thomson 273.7, Clausius "nahe 273", and the plug's 273.68 (part 1, units table).
9. **D15 Modern values.** None. There is no `ch18_modern_values.py`: no modern value or table is used in this chapter.
10. **D8 "Entropy".** In none of the prints of 1850 to 1863 read; the chapter writes "Rankine's F" and "Clausius's N" for 1853 and 1854.
11. **D9 The Welt.** The two statements of p. 400 as printed, with the print's "als ein Resultat"; "Welt" stays German in the quotation.
12. **D10 The date of the Earth paper.** Monday 28 April 1862 (Trans. RSE 23 "(Read 28th April 1862.)"; Proc. RSE "Monday, 28th April 1862").
13. **D11 Units.** (15.303) for Joule's numbers; J = 1390; 772 × 1.8 = 1 389.6.
14. **D12 Words.** The print's words: "absolute temperature", "dissipation", "Disgregation", "Verwandlungswerth", "Entropie", "umkehrbar".
15. **D13 The usual stories.** Each told with its source type.
16. **D14 Images.** After W1b: the four portraits (Thomson 1852, Tait 1870, Joule, Rankine), Plates III and IV of Part II, the heads of Parts I to IV (lives report part D). Excluded: two CC BY-NC items. No portrait of Clausius, Helmholtz or Hirn was found.
17. **D16 Open flags.** The sum rule of p. 349; eq. (10) of V-20; .0474 against .0479; the limits 20 and 400 million and 1/141 against 1/137.7; the printed T of the dissipation paper; the volume "xcvi" against "cxvi".
18. **D17 Visitor tie.** Default: Clausius and Thomson 1856 (20 March and 12 May, 53 days), then Joule and Clausius 1856 (20 October and 16 November, 27 days), then Rankine and Clausius 1865 to 1866.
19. **Notation.** V-20 and V-21 keep the two "Part V" apart; Part I (1853), Part II (1854), Part III (1860), Part IV (1862) for the joint papers; Q, t, T for the three divisors.
20. **Leaf rules.** Copied from the step 6 reports, unchanged; two forms ("page = leaf + n" and "leaf = page + n") occur because the reports wrote them so; a writer tests one leaf.
21. **Page of eq. (II).** p. 500 (not 501 to 502).
22. **The misprint of V-21.** The second expression printed "(18)" is the (19) (p. 136).

**4.2 Records with no source (the page says so).** The day of issue of Annalen 93 No. 12 and of *Trans. RSE* 21; the day of issue of the *Phil. Mag.* of October 1852 and of the number with Rankine's paper of 4 September 1865; a reading date of Clausius's paper of 1854; Hirn's two replies in the *Cosmos* (known only from Clausius's footnotes); Joule's side of the letter of 11 December 1852; any reply of Rankine to Clausius after January 1866; the plate of the Earth paper (not found in the scan); the page 616 of the index of *Proc. RSE* 4 (the notice is on pp. 610 to 611; the index gives 616); the date of issue of *Proc. RSE* 4 No. 58 and of *Trans. RSE* 23 Part I; the portrait of Clausius, Helmholtz and Hirn; Tait's acts toward Clausius before 1866; the years of Hirn's birth and chair; the letters of Thomson to Rankine from 1852 to 1866; Mayer's letter of June 1862 (one line, OCR); Thomson's Royal Medal of 1856 (no document read); Rankine's election to the Royal Society and his chair at Glasgow (task lists only).

**4.3 Doubts for the main agent.**

1. **The sum rule of p. 349** (rows III to VIII off by −.28 to −.63; the recomputed mean 289.33 against 289.68) ((18.187)). The cause is not found.
2. **Eq. (30)** 273.72 on p. 358 (OCR) against 273.68 ((18.190)).
3. **Rankine's formula of p. 337** (7.35 against 8.27) ((18.194)).
4. **Part IV p. 579**: .0474 against .0479 ((18.196)).
5. **Eq. (10) of Part V (vol. 20)** lacks 1/J ((18.7)).
6. **The two equations (8)** of Part V (vol. 20).
7. **The printed T of the dissipation paper** ((18.66)); the note of 14 January 1853 says "require Corrections".
8. **The "n − 2" of V-21 p. 126** one off from the chain; the line has no multiplication sign ((18.305)).
9. **Footnote of V-20 p. 482**: the writer reads "5.2" again; the number is the report's.
10. **The F of 1853 and the F of 1854** differ (the report's φ′ = −1); not recomputed ((18.249)).
11. **The limits of the Earth paper** ((18.494)) and **1/141** ((18.490)).
12. **The notice and the paper** of 28 April 1862 give different limits; the order of the two prints is not established.
13. **OCR items**: Rankine p. 578 (274.6) and pp. 166 to 167; V-21 p. 129; Annalen 120 footnote text on Hirn; Thompson pp. 309 to 310; Tait and Hirst. Each is read on the image before the page is cited without a label.
14. **The address "Oakfield, Moss Side"** ((18.424)); an inference.
15. **Reynolds's "till 1859"** against the heads of Part III (1860) and Part IV (1862) (not reconciled).
16. **Volume "xcvi" against "cxvi"** for Annalen p. 73 in the citation of Rankine and Clausius.
17. **"Priority" of the Annalen print.** The Annalen number 12 of 1854 has no issue day; the "Decemberheft" is Clausius's own word of 1864.
18. **The step 6 inputs of TEST lines** ((18.9), (18.64), (18.545)): K, J, E and p₀v₀ for the footnote of V-20; S = 160 and T = 40; C = c + A R. They are the book's; the print does not give them.
19. **Not read in this stage:** the chapter 17 entry of CHAPTER-LIST.md, and the parts of EVIDENCE.md, LEDGER.md and LIVES.md outside the lines named at the head. The join to chapter 17 uses `ch17/ep178.md` and the plan's section 2.
20. **units.py does not rerun the step 6 scripts.** It repeats their arithmetic; the scripts stay in `code/ch18/step6-checks/`.
21. **Titles of Clausius 1854 and 1865** ((18.7 situation) and episode 18.10): "Ueber eine veränderte Form des zweiten Hauptsatzes der mechanischen Wärmetheorie" and "Ueber verschiedene für die Anwendung bequeme Formen der Hauptgleichungen der mechanischen Wärmetheorie" are written from the known titles; the step 6 reports do not give them. The writer copies each title from the page image.
22. **The "J/μ at 16 °C" label** of the last column of the table of p. 349 is the book's reading; the print's column head is read again on p. 349.

**4.4 Words that the record does not support** (BRIEF rule 16, copied; the writers do not use them). "Thomson proved 273.7"; "273.7 was measured on carbonic acid"; "Joule and Thomson adopted carbonic acid at Rankine's suggestion"; "Part V of 1851 describes the porous plug" (the words "porous plug" are not in it); "Rankine's F is entropy"; "Clausius knew Thomson's paper of 1854" (the print does not name it); "the Clausius–Helmholtz dispute was about priority"; "Clausius named entropy to honour Thomson or Rankine"; "20 to 400 million years" without the notice's "50 to 500"; "98 million is the most probable" (the print has no ranking word); "Hirn exchange seen both ways" (one side only). Added by this frame: "entropy" for the prints of 1853 to 1863; "kelvin" for any print of 1851 to 1865; "first law" for the print of 1854 (Thomson prints Law I and Law II; Clausius's first law is "der Satz von der Aequivalenz von Wärme und Arbeit"); "reversible" for Clausius 1854 ("umkehrbar"); "absolute zero" for Thomson 1854 (not printed); "the scale of 1848 is the scale of 1854"; "Thomson's formula of 1848"; "the porous plug" for Part V (vol. 20); "Part V" without the volume.

**4.5 Note ids by episode** (the notes themselves are written in the episode files; each id has the sources the note must give).

| Episode | Ids | What each note cites |
|---|---|---|
| 18.1 | `[^181-1]` to `[^181-4]` | 1: *Trans. RSE* 20 pp. 475 to 482 (leaf = page + 36; IMG), `Proc. RSE` 3 pp. 91 to 98; ledger ids `18:L-P18-5`, `18:L-C18-18`; 2: the footnote p. 482 and the table of μ (chapter 16, Account); 3: Part I p. 357 (leaf = page + 18); 4: (15.303) |
| 18.2 | `[^182-1]` to `[^182-3]` | 1: *Proc. RSE* 3 pp. 139 to 142, *Phil. Mag.* 4 pp. 304 to 306, reprint art. LIX; ids `18:L-P18-6`, `18:L-P18-7`, `18:L-P18-8`; 2: the note of 14 January 1853; 3: Mayer's footnote |
| 18.3 | `[^183-1]` to `[^183-4]` | 1: *Phil. Mag.* 4 pp. 481 to 492 (CC BY-NC, text only); 2: Thompson vol. 1 p. 232; 3: *Phil. Mag.* 5 pp. 6 to 9; 4: Reynolds (the Brewery at Salford); ids `18:L-P18-3`, `18:L-P18-4`, `18:L-P18-14`, `18:L-V18-3`, `18:L-V18-5` |
| 18.4 | `[^184-1]` to `[^184-6]` | 1: Part I pp. 357 to 365; 2: Part II pp. 321 to 364 (leaf = page + 30); 3: Part III p. 325 (head); 4: Part IV pp. 579 to 589; 5: Table I and the table of p. 349 (`plug_reduction.py`, `tableI_check.py`, `partI_check.py`, `partIV_check.py`); 6: Rankine's letter of 9 May 1854 on p. 336; ids `18:L-P18-1`, 2, 9, 10, 12, 13 |
| 18.5 | `[^185-1]` to `[^185-4]` | 1: *Phil. Mag.* 5 pp. 106 to 117; 2: *Trans. RSE* 20 pp. 565 to 589 (leaf = page + 42); 3: *Phil. Trans.* 144 pp. 115 to 175; 4: Clausius, Annalen 120 pp. 433 to 439; ids `18:L-C18-11` to 17 |
| 18.6 | `[^186-1]` to `[^186-4]` | 1: *Trans. RSE* 21 pp. 123 to 171 (leaf = page + 24); 2: the proof of §101 (`sumHt_chain.py`); 3: the thermo-electric chain (`thermoelectric_chain.py`); 4: the reprint of 1882 p. 106 and the note of 1881; ids `18:L-C18-1` to 6 |
| 18.7 | `[^187-1]` to `[^187-4]` | 1: Annalen 93 pp. 481 to 506; 2: `clausius_chain.py`; 3: the reprint of 1864 (bracketed notes, OCR); 4: Clapeyron p. 502; ids `18:L-C18-7` to 10 |
| 18.8 | `[^188-1]` to `[^188-5]` | 1: *Phil. Mag.* 11 pp. 388 to 390, 447 to 448; 2: vol. 12 pp. 385, 462 to 463; 3: Thompson vol. 1 pp. 308 to 310; 4: Annalen 89 pp. 568 to 579, 91 p. 241; 5: Reynolds; ids `18:L-V18-1`, 2, 4, `18:L-C18-19` |
| 18.9 | `[^189-1]` to `[^189-6]` | 1: Annalen 116 pp. 73 to 112; 2: Annalen 120 pp. 426 to 452 (leaf = page − 337); 3: *Trans. RSE* 23 pp. 157 to 169 (leaf = page + 40); 4: *Proc. RSE* 4 pp. 610 to 611; 5: `chain_1862.py`, `earth_cooling.py`; 6: Hirn, *Exposition* (OCR); ids `18:L-S18-4` to 13, 16, `18:L-V18-8` |
| 18.10 | `[^1810-1]` to `[^1810-5]` | 1: Annalen 125 pp. 353 to 400 (page = leaf + 353); 2: *Phil. Mag.* 30 pp. 244, 407 to 410; 3: *Phil. Mag.* 31 pp. 28, 33; 4: Hirst 1867 p. 365; Tait 1868 pp. 29, 102; 5: `s_check.py`; ids `18:L-S18-1` to 3, 14, 15 |
