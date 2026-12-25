<!-- CH24-FRAME.md. Frame of chapter 24 (stage W1a). Written 2026-12-19 by the frame agent (the main session). -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: ch24/BRIEF.md (all); CH24-PLAN.md (all); LEDGER.md lines 36158 to 37441 (marks of the S6c agent 36162; rows L-L24-E1..20, L24-H1..26, L-L24-L1..10); the step 6 reports (page maps of P1 to P4, symbol tables, chains, quote bank) in EVIDENCE.md Part 28; code/ch24/step6-checks/ (read, not run again); ch23/CH23-FRAME.md (form) and the end of ch23/chapter23.md (the join, 23.428). Not read again in this stage: the page images (no image was opened in this stage; the episode writer reads the page image of each print before it prints a form). -->
<!-- code: code/ch24/units.py (prints PASS). Every number of this file that is not a printed number of a source comes from it; the section is named in brackets, e.g. [units.py §3]. units.py sections: §1 dates, weekdays, day counts (26 weekdays, 19 day counts); §2 the conventions of h and of the vis viva (P1 section 1; P1 sections 2 and 3, P2, P4); §3 P1 section I (the equation of p. 523, the collision map of p. 527); §4 P1 section II (the marginal on the energy shell; n = 3, p = 600); §5 P2 (specific heats, beta); §6 P3 (the limit of p. 710); §7 P4 (three energies; the device and its limit; E* of p. 367); §8 Maxwell's being (two chambers); §9 leaf rules. The scripts of step 6 stay in code/ch24/step6-checks/ and are named by file when a smaller case is shown there (htheorem_collision.py for the collision sum). -->

# Part 1. Chapter head (book text)

## Chapter 24. Boltzmann: equilibrium and the H-theorem

**Years.** 1868, with the prints of 1871, 1872 and the earlier and later documents of 1867 and 1873. The main dated documents are of Wednesday 11 December 1867 (Maxwell writes to Tait about a finite being), Thursday 8 October 1868 (the session in which, according to Maxwell in 1879, Boltzmann's paper of 1868 is laid before the Vienna Academy), Thursday 13 April 1871 (Boltzmann's paper on the hypothesis is presented), Tuesday 16 May 1871 (Boltzmann signs his note on priority against Clausius), Thursday 10 October 1872 (the paper on the equilibrium of heat among gas molecules is presented), Monday 22 September 1873 (Maxwell speaks at Bradford) and Thursday 25 September 1873 (the discourse in print). Earlier dates the chapter uses: Tuesday 20 February 1844 (Boltzmann is born) and Thursday 8 February 1866 (Boltzmann's first paper on the second law). Later date, by date only: Thursday 9 April 1874 (the first print of "demons"; chapter 28).[^240-1]

**Places.** Vienna (the mathematical-natural-science class of the Academy; the Physical Institute where Boltzmann is assistant in 1868 and again professor from 30 August 1873); Graz (Boltzmann's chair from 17 June 1869; the note of 16 May 1871 is signed there); Edinburgh and Cambridge (Maxwell and Tait write from them); Bradford (the discourse of 22 September 1873). **No document of the time places Boltzmann and Maxwell in one room before 1874.**

**Persons.**

- Core: Ludwig Boltzmann (the papers of 1868, 1871 and 1872) and James Clerk Maxwell (the letter of 1867, the book of 1871, the discourse of 1873).
- Supporting: Rudolf Clausius (the priority exchange of 1871; he is also the author of the argument on the specific heats that P2 p. 418 names); Peter Guthrie Tait (the addressee of the letter of 11 December 1867 and of the letters of 1873); William Thomson (a pencilled note on the letter; the print of 9 April 1874, by date only); Josef Stefan (Boltzmann's teacher; by a post and a speech).
- Named only: Jacobi (the last multiplier, P3), Krönig, Lagrange, Beez.[^240-2]

### The question of the chapter

If every collision can run backward, why should a gas approach a particular distribution of speeds? What must we assume about the colliding pairs?

In a letter of 11 December 1867, Maxwell imagined a being that could sort molecules at a small opening between two vessels. On 22 September 1873, 2112 days later, he named Boltzmann in a claim about priority.<!-- code: code/ch24/units.py §1 -->

Between 1868 and 1871 Boltzmann asked when collisions leave Maxwell’s distribution unchanged. The phrase "only this law" makes a stronger claim. Could a different distribution also persist? The eight sections trace that distinction through the collision count in the 1872 equation and the behaviour of the quantity E.

- 24.1: Wednesday 11 December 1867: a finite being.
- 24.2: Thursday 8 October 1868: Maxwell's law for points in a field and for a finite number.
- 24.3: Vienna, 1871: molecules of many atoms, and the hypothesis.
- 24.4: Tuesday 16 May 1871: Boltzmann and Clausius, who saw it first.
- 24.5: Thursday 10 October 1872: the equation for the change of f.
- 24.6: The quantity E and the theorem.
- 24.7: The device of discrete energies.
- 24.8: Mondays and Thursdays of September 1873: Maxwell names Boltzmann.

The chapter writes what each print gives, the date of the signature or of the session, and the page. **It does not write that Boltzmann proved the "H-theorem" in 1872 under that name (the print writes E, not H); that the print says "Stosszahlansatz", "molecular chaos" or "independent" for the number of collisions; that Boltzmann printed "−E is the entropy" (the print says "bis auf einen constanten Factor und Addenden", pp. 368, 370); that Maxwell wrote "demon" (the first print of the word is Thomson's, 9 April 1874); that P2 or P3 proves the uniqueness of the distribution; that the hypothesis of 1871 is called "ergodic" in the print; or that Maxwell and Boltzmann had any tie before the citations of 1868 and 1873.** It does not use "Boltzmann factor", "Boltzmann distribution", "Boltzmann equation", "ensemble" or "Gibbs" as words of a print.

### Results that the chapter takes from outside

- **From chapter 22.** Maxwell's law of speeds (1860, by the functional equation) and the paper of 1866 with the equal mean vis viva of two kinds of particles. **Cited; the circles of 24.2 are proved again in the smallest case** because P1 p. 523 solves the same kind of equation for the speed.
- **From chapter 20.** Clausius's mean path and the molecule with internal motion; the ratio of specific heats. **By page and by row only**; the numbers 1.33, 1.41, 1.63 and 0.81 are recomputed in 24.3.
- **From chapter 18.** Clausius's entropy of 1865 and the second law in the form ∫dQ/T ≤ 0. **By date only.**
- **From chapter 23.** Maxwell's sentence of 22 September 1873 (23.308, 23.428). **Cited and picked up in 24.8.** Boltzmann's speeches of 1895 and 1899 (Erdberg, Stefan) by reference.
- **From outside the book.** Jacobi's last multiplier (named only; P3 sections 1 and 2 recompute it in its own terms); Lagrange's strings (named in P4 p. 309; not read for this book); the Wissenschaftliche Abhandlungen I (1909) and Brush's translation (1966) were **not** reached.

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (24.1) to (24.8) | The date step (2112 days); Maxwell's letter and the print of 1871 as two documents; the being's rule in two smallest cases (the letter's rule and the print's rule) with exact fractions; what is undefined | [historical claim]; [derivation] | 24.1 |
| (24.61) to (24.80) | P1: the circles (the equation of p. 523 and its solution, b = 2h); the sphere on a line and the collision map (determinant −1); the sphere in space (b = √(2h³/π), mean 3/(2h)); the count on the energy shell for n points (marginal, limit e^(−k/κ), n = 3, p = 600); the claim of uniqueness (p. 559) and the periodic exception (p. 560) | [derivation]; [historical claim] | 24.2 |
| (24.121) to (24.141) | P2 and P3: the trial form f = A e^(−hφ); its stationarity; the mean vis viva 3/(2h); the specific heats 1.63 and 0.81 recomputed; P3 section 2 in the smallest case; the limit of p. 710; the hypothesis of p. 707 and the print's own limit of p. 711 | [derivation]; [historical claim] | 24.3 |
| (24.181) to (24.189) | The priority exchange: dates, the claim of 8 February 1866, the points of difference, the letter fragment | [historical claim] | 24.4 |
| (24.241) to (24.252) | The equation of 1872: the model, the collision number as printed (p. 283), the smallest case of two hard disks (collision sum), (13) proved and (14) quoted without proof, the stationary form (16a) | [derivation]; [historical claim] | 24.5 |
| (24.301) to (24.312) | E and dE/dt ≤ 0 in the smallest case (three energies, one collision type), the four equal forms of p. 306, the words "strenge bewiesen", the places of the word "Entropie", the sentences that are not printed | [derivation]; [historical claim] | 24.6 |
| (24.361) to (24.369) | The device: the systems (36) and (37) as printed, dE/dt for random rates, the root of (42), the limit ε → 0 with the print's own caveat | [derivation]; [model] | 24.7 |
| (24.421) to (24.427) | The letter to Tait of August 1873 and the print of 25 September 1873; who names which paper; what is open | [historical claim]; [comparison by this book] | 24.8 |

### Units and scales of the time

The chapter keeps each print's unit and letter and prints the print's number first. **The vis viva.** In P1 section 1 the vis viva of a circle of mass 1 is c² (no factor 1/2); in P1 sections 2 and 3, P2, P3 and P4 it is m c²/2 (P4 p. 280: x = m v²/2). **The constant h.** P1 section 1 writes e^(−h c²) and so h = 1/α² of Maxwell's law of speeds (chapter 22); P1 sections 2 to 3 write e^(−h m c²/2), so that h is twice the first h divided by m (m = 3 gives h = 2h₁/m; [units.py §2]); P2 and P3 write e^(−h(χ + Σ m c²/2)); P4 writes e^(−h x), with the mean vis viva of one point 3/(2h) (p. 368: T = 3/(2h)). **A modern 1/(kT) equals h of P1 sections 2 and 3, P2, P3 and P4, and 2h₁ of P1 section 1 (the plane; the mean c² is 1/h₁ and the mean vis viva is 1/(2h₁)).** The chapter does not write k or T of a modern text for a print's number. **Dates** are New Style; weekdays and day counts are the book's own, computed by program [units.py §1].

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. A print's letter is shown once in the print's form with its page, then in the chapter's form.
2. **The quantity of 1872 is written E, as in the print (p. 295, eq. (17)). The chapter does not write H for it.** It says once that Boltzmann's *Vorlesungen über Gastheorie* (1896; type R) call the theorem the "H-Theorem" with the quantity H, and that the first print of the letter H was not found in this task.
3. $f$ is a distribution: in P2 and P3 it is a density in the variables of a molecule or of a system; in P4 $f(x,t)\,dx$ is the number of molecules per unit volume with vis viva between $x$ and $x+dx$ (p. 281). **The chapter writes the print's meaning with each use.**
4. **χ keeps both signs.** In P1 (p. 557) $\chi$ is the "Kraftfunction" with force $+\partial\chi/\partial x$; in P2 (p. 413) and P3 (p. 704) $\chi$ is a function whose negative derivative is the force (the potential energy). The chapter writes "the force function of P1" and "the potential energy of P2" and never adds the two.
5. $h$ is shown with the print's factor each time (the section "Units and scales" above). $\kappa$ is the mean vis viva of one point in P1 section II ($n\kappa$ the total, p. 545). $k$ in P1 section II is the vis viva $m c^2/2$ of one point and **not** the constant of a modern text.
6. In P4, $\tau$ is a short time, $\psi(x,x',\xi)$ the factor of proportion of the collision number (p. 283, eq. (2)), $\xi$ the vis viva of one molecule after a collision, $\varepsilon$ and $p$ the energy element and the number of levels of the device (p. 310). In the smallest cases of the chapter, $K$ is a rate coefficient and $x = f_1 f_3$, $y = f_2^2$.
7. **Mathematics** is the chapter's own. Numbers are as printed, with the page; English prints with a raised point are written with the point on the line.
8. The words of rule 6 of the brief are not used as words of a print. "First" appears only as "first in what I read" or in a quote with its page. The words "Stosszahlansatz", "molecular chaos" and "demon" are not words of any print read for this chapter (before the print of 9 April 1874).
9. Pages: Wien. Ber. **58** (II) pp. 517 to 560 (P1); **63** (II) pp. 397 to 418 (P2) and 679 to 711 (P3); **66** (II) pp. 275 to 370 (P4); Pogg. Ann. **143** pp. 211 to 230 and **144** pp. 265 to 274; Maxwell, *Theory of Heat* (1871, 1872) pp. 308 to 309; Knott 1911 pp. 213 to 214 and 114 to 115; *Nature* **8** pp. 437 to 441 and **9** p. 442.

**Table of symbols.** "—" = the print has no symbol for it.

| Symbol | Meaning | Unit | Print's form (first use) |
|---|---|---|---|
| $c$, $\varphi(c)$ | speed; time fraction that the speed lies between $c$ and $c+dc$ | speed | "Wahrscheinlichkeit, daß c zwischen c und c+dc liegt" (P1 p. 518) |
| $h$ | constant of the factor | per vis viva | $e^{-hc^2}$ (P1 p. 523); $e^{-hmc^2/2}$ (p. 528); $e^{-h\varphi}$ (P2 p. 414) |
| $\chi$ | force function (P1) / potential energy (P2, P3) | energy | P1 p. 557; P2 p. 413; P3 p. 704 |
| $n$, $\kappa$, $k$ | number of points; mean vis viva of one point; vis viva of one point | energy | P1 pp. 545 to 547 |
| $f$ | distribution in the variables of a molecule (P2), of a system (P3), of the vis viva (P4) | — | eq. (1) P2 p. 399; eq. (2) P3 p. 680; $f(x,t)dx$ P4 p. 281 |
| $\varphi_k$, $a_n$ | integrals of the motion; the total vis viva and work | — | P3 pp. 682, 704 |
| $\lambda$, $\rho$ | number of atoms of the system; $\rho = a_n/\lambda$ | — | P3 pp. 705, 708 |
| $x, x', \xi$ | vis viva of two colliding molecules before and the first after | energy | P4 pp. 280 to 283 |
| $\psi$, $\tau$ | factor of proportion of the collision number; a short time | — | P4 p. 283 |
| $E$ | $\int f(\log(f/\sqrt x) - 1)\,dx$ | — | P4 p. 295, eq. (17) |
| $\varepsilon$, $p$, $w_k$, $u_k$ | energy element; number of levels; number of molecules of energy $k\varepsilon$; $w_k=\sqrt k\,u_k$ | — | P4 pp. 310 to 315 |
| $K$, $x$, $y$ | smallest case: rate; $f_1 f_3$; $f_2^2$ | — | the chapter's |

### Values that conflict

None is corrected silently. Each stays beside the number that conflicts with it, with its source. **P3 p. 708** prints the denominator exponent of $dt_5$ as "3λ/1 − 1"; it must be 2 (image compared, mark 1a); the chapter prints the slip once and the corrected exponent after it. **P3 p. 710**: the exponent of $e^{(f'/f)\chi_1}$ has no minus sign in the print; the limit is $e^{-h\chi_1}$ with $h = f'(\rho)/f(\rho)$ ([units.py §6]). **P1 section 1 and sections 2 to 3** use two values of $h$ for one law (the section "Units and scales"). **Clausius's letter quote** has "dafs" and "hiedurch" in the print (the blurred glyph); the chapter keeps "dass" only in its translation. **The date of P1:** the print has no session date; "8 October 1868" is Maxwell 1879 p. 713 (type R); the date of P2 is **not found**. **The two dates of the priority note**: the print of Ann. 143 has both "8 Februar 1866" and "6. Februar 1866" for Boltzmann's paper.[^240-3]

### Uncertainty: the method for each finding

| Finding | What the print gives | What this chapter adds | Label |
|---|---|---|---|
| P1: the solution of the circles | $\varphi = b c e^{-hc^2}$, $b=2h$ | the equation of p. 523 holds for it; the step "differentiate" needs differentiability, which the print does not state [units.py §3] | [derivation] |
| P1: the marginal on the energy shell | $(n-1)(n\kappa-k)^{n-2}dk/(n\kappa)^{n-1}$ | the count by compositions for $n=2$ to 7 (exact); $n=3$, $p=600$ gives 0.44334 against 0.44444; the assumption "all splits equally probable" is not derived on the pages [units.py §4] | [derivation] |
| P2: specific heats | $\gamma$ 1.41, 1.33; 1.63 and 0.81 | $\beta=2/(3(\gamma-1))$ gives 1.6260 and 0.8130 [units.py §5] | [derivation] |
| P3: the limit of p. 710 | $e^{-h\chi_1}$ with $h=f'/f$ | $(1-\chi_1/a)^{3(\lambda-1)/2-1}\to e^{-3\chi_1/(2\rho)}$; difference 0.00048 at $\lambda=1000$ [units.py §6] | [derivation] |
| P4: dE/dt ≤ 0 | "strenge bewiesen" (p. 306) | the smallest case: E falls from −0.74603 to −0.94041; the general proof rests on (13) and (14) [units.py §7] | [derivation] |
| P4: the device | the limit ε → 0 (pp. 321 to 323) | the limit −1.710490 and errors 0.0409, 0.0157, 0.0057, 0.0021, 0.0007 for ε = 0.4 to 0.025 [units.py §7] | [model] |
| Maxwell's being | "a finite being" | two chambers in exact fractions: the means 3/2 and 9/2; 11/2 and 3/2 [units.py §8] | [derivation] |

### Notes of the chapter head

[^240-1]: The documents of the head. P1: Boltzmann, "Studien über das Gleichgewicht der lebendigen Kraft zwischen bewegten materiellen Punkten", Wien. Ber. 58 (II) pp. 517 to 560 (Vienna Academy; the session date is given by Maxwell 1879, *Trans. Cambridge Phil. Soc.* 12; Scientific Papers II p. 713; type R). P2: "Über das Wärmegleichgewicht zwischen mehratomigen Gasmolekülen", Wien. Ber. 63 (II) pp. 397 to 418 (no "Vorgelegt" line). P3: "Einige allgemeine Sätze über Wärmegleichgewicht", Wien. Ber. 63 (II) pp. 679 to 711, "Vorgelegt in der Sitzung am 13. April 1871". P4: "Weitere Studien über das Wärmegleichgewicht unter Gasmolekülen", Wien. Ber. 66 (II) pp. 275 to 370, "Vorgelegt in der Sitzung am 10. October 1872". The episode writer checks each title against its page image.

[^240-2]: The lives rest on the lives report of step 6 (`LIVES.md` from line 5155): Boltzmann, born Tuesday 20 February 1844 in Vienna (WEB); the paper of 8 February 1866; assistant at the Physical Institute (head of P1, 1868); venia confirmed Thursday 19 March 1868 (WEB); ordinary professor at Graz Thursday 17 June 1869 (WEB); Berlin 1 November 1871 (WEB); appointed in Vienna Saturday 30 August 1873 (WEB). The ties of the chapter are in the table of `CH24-PLAN.md` section 4.1: **Clausius and Boltzmann: a tie by two letters of 1871, known through Clausius's print, and a printed exchange; Maxwell and Tait: a tie by letters printed in 1911; Maxwell and Boltzmann: citations only, not a tie.**

[^240-3]: The order of the episodes is the order of the first print in each, with one exception (D9 of the plan): 24.4 stands after 24.3 although P3 (13 April 1871) is older than the note of 16 May 1871 by 33 days and P2 has no session date. The days of the head are computed by the program [units.py §1]: Wednesday 11 December 1867 to Thursday 8 October 1868, 302 days; to Thursday 13 April 1871, 1219 days from the letter (917 from P1); to Tuesday 16 May 1871, 33 days after P3; to Thursday 10 October 1872, 546 days after P3; to Monday 22 September 1873, 2112 days after the letter and 347 days after P4; to Thursday 25 September 1873, 3 days; to Thursday 9 April 1874, 196 days. Thursday 8 February 1866 to Wednesday 11 December 1867 is 671 days; Thursday 17 June 1869 to Thursday 13 April 1871 is 665 days.

### Numbering of the chapter

- Equations: `\tag{24.k}`. Each episode has a fixed block of 60 numbers. A number of this file is fixed and is not moved. A writer who needs more takes a reserved number of the block. Blocks do not overlap. **At least 20 numbers are left free in every block.**
- The numbers of equations printed in a source are the source's own and are independent of the numbers (24.k). The chapter writes "eq. (12) of P4" for a print's equation.
- Notes: `[^24k-n]` in episode 24.k (k = 1 to 8), so `[^245-3]` is note 3 of episode 24.5; `[^240-n]` in the chapter head. Results of chapters 1 to 23 are cited as (n.k).
- Episode files: `ch24/ep241.md` to `ch24/ep248.md`; scripts `code/ch24/ep24k_*.py`.

| Episode | Place, years | Order | Block | Fixed in this file |
|---|---|---|---|---|
| 24.1 | Edinburgh and Cambridge, 1867 to 1871 | 1 | (24.1) to (24.60) | (24.1) to (24.8) |
| 24.2 | Vienna, 1868 | 2 | (24.61) to (24.120) | (24.61) to (24.80) |
| 24.3 | Vienna, 1871 | 3 | (24.121) to (24.180) | (24.121) to (24.141) |
| 24.4 | Graz, 1871 | 4 | (24.181) to (24.240) | (24.181) to (24.189) |
| 24.5 | Vienna, 1872 | 5 | (24.241) to (24.300) | (24.241) to (24.252) |
| 24.6 | Vienna, 1872 | 6 | (24.301) to (24.360) | (24.301) to (24.312) |
| 24.7 | Vienna, 1872 | 7 | (24.361) to (24.420) | (24.361) to (24.369) |
| 24.8 | Bradford, Vienna, 1873 | 8 | (24.421) to (24.480) | (24.421) to (24.427) |

# Part 2. Equation blocks and situations by episode (frame for the episode writers)

Form of a block. S = statement with its status label. G = gaps and flags. `[units.py §n]` = the section of `code/ch24/units.py` that checks the numbers. Each fixed line says PRINTED (read on a page image in step 6, label IMG), OCR only (machine text only), RECOMPUTED (by units.py) or TEST for each number. A writer may add reserved numbers and may not move a fixed number. A writer reads the page image of every print before the writer prints its form; the pages come from the step 6 page maps (`EVIDENCE.md` Part 28). **Licences:** P1 (BSB scan, NoC-NC) and P4 (OEAW scan, CC BY-SA 4.0) are read, not copied: the book prints no plate from them and quotes short passages as text. P2 and P3 (archive.org scans), Annalen 143 and 144, Knott 1911 and Nature 9 may give plates by age, flagged (D13).

## Episode 24.1. Wednesday 11 December 1867: a finite being

**Situation.** The first sentence repeats the sentence of 23.428 with its date and page (Nature 8 p. 438; discourse of Monday 22 September 1873; 23.308), says that the sentence names no paper of Boltzmann and that the theorem it speaks of is the equal mean energy of molecules of different masses, and goes back 2112 days to a letter. Maxwell writes to Tait, who had asked for hints for his book on thermodynamics (Knott 1911 pp. 213 to 214, IMG). The print of 1871 (*Theory of Heat*, pp. 308 to 309, section "Limitation of the second law of thermodynamics") has the same case with "a being". **The word "demon" is in none of them.**

**(24.1)** S: The date step (RECOMPUTED [units.py §1]). Wednesday 11 December 1867 is 2112 days before Monday 22 September 1873, 302 days before Thursday 8 October 1868 and 671 days after Thursday 8 February 1866. [comparison by this book]

**(24.2)** S: The letter (PRINTED, IMG Knott p. 214; type R: the print of 1911; the original not seen). "a finite being who knows the paths and velocities of all the molecules by simple inspection but who can do no work except open and close a hole in the diaphragm by means of a slide without mass"; the close "Only we can't, not being clever enough." [historical claim] G: Knott p. 213 calls it "probably the first occasion on which he put in writing his conception".

**(24.3)** S: The case of the letter (RECOMPUTED, smallest case [units.py §8]). Two vessels A and B, two molecules each, with $v^2$ equal to 2 and 6 in A and 1 and 5 in B (the letter's rule compares the square of the velocity with the "mean sq. vel."); the means of $v^2$ at the start are 4 and 3. The being passes the slower molecule of A (2 < 3) to B and the swifter of B (5 > 4) to A. After: A has 6 and 5, B has 1 and 2; the numbers are as before and the total vis viva is kept (no work); the mean of A is 11/2 and that of B 3/2: the hotter has become hotter. [derivation]

**(24.4)** S: The case of the print (RECOMPUTED [units.py §8]). Equal means at the start (A: 1 and 5; B: 2 and 4; the means are 3). The being lets one swifter molecule of A pass to B and one slower molecule of B pass to A. After: A has 1 and 2 (mean 3/2), B has 4 and 5 (mean 9/2). [derivation] G: the print says "if we conceive a being whose faculties are so sharpened ..." (p. 308 at leaf 326 of the 1970 reprint; leaf = page + 18; IMG, mark 1e).

**(24.5)** S: What is undefined (flag F). The rule of the being in the letter does not say whether the means are taken at the start or are recomputed after each pass; with recomputed means the second pass finds no molecule in the smallest case (A has 6, B has 1, 5, 2: nothing in B exceeds 6). Neither print gives the work or the energy to see a molecule, the rate of passes, the number of passes for a given difference of temperature, or the entropy of the being. [historical claim]

**(24.6)** S: The pencilled note (PRINTED, IMG Knott p. 214; type R). Thomson's "Very good" (undated). The Catechism (undated) says that Thomson named the demons: **conflict F5, undecided**; the chapter does not use the Catechism as a source of the letter (D10). [historical claim]

**(24.7)** S: The first print of "demons" (PRINTED, IMG Nature 9 p. 442; leaf = page − 441; date only). Thomson, Thursday 9 April 1874, 196 days after the issue of 25 September 1873. The chapter says: the word is Thomson's and chapter 28 takes up the word and the reversal objection. [historical claim]

**(24.8)** S: The tie (class by the S6c rule). Maxwell and Tait: tie by letters printed in 1911 (letters of 11 and 23 December 1867, August and 1 December 1873; Knott pp. 213 to 215 and 114 to 115). Maxwell and Boltzmann: not a tie. [historical claim]

**Reserved numbers:** (24.9) to (24.60) except the fixed (24.1) to (24.8). **Consequence.** The episode ends with the being at a hole and no calculation of its cost, and hands to 24.2: 302 days after the letter a paper is laid before the Vienna Academy that does not mention the being.

## Episode 24.2. Thursday 8 October 1868: Maxwell's law for points in a field and for a finite number

**Situation.** P1, Wien. Ber. 58 (II) pp. 517 to 560, by "Dr. Ludwig Boltzmann, Assistenten am k. k. physikalischen Institute" (head, IMG); session date from Maxwell 1879 p. 713 only (type R). Boltzmann says on p. 517 that Maxwell has solved similar and much more general problems ("Maxwell, phil. mag. march. 1868"), and that he treats the simplest again "weil Maxwell's Deduction wegen ihrer großen Kürze schwer verständlich ist und durch einen Druckfehler (in den Formeln (20) und (21) soll es statt dV², dV heißen) noch schwerer verständlich wird". **The first sentence picks up the letter of 11 December 1867 only by the date: the paper does not name the being.** The chapter reads the three parts in this order: section I (three cases of stationarity), section II (a finite number of points) and section III (the claim of uniqueness).

**(24.61)** S: The date (RECOMPUTED [units.py §1]). Thursday 8 October 1868 is 302 days after 11 December 1867 and 917 days before Thursday 13 April 1871. [comparison by this book]

**(24.62)** S: The aim (PRINTED, IMG p. 517). The theory of the change of position and velocity of moving points over a long time "noch fast gar nichts weiß"; the plan: several examples and then "ein allgemeines Theorem für die Wahrscheinlichkeit der verschiedenen Lagen und Geschwindigkeiten". [historical claim]

**(24.63)** S: The word "probability" (PRINTED, IMG p. 518). $\varphi(c)\,dc$ is "die Summe der Zeitmomente, während welcher die Geschwindigkeit irgend eines Kreises im Verlaufe einer sehr großen Zeit zwischen c und c+dc liegt, dividirt durch diese sehr große Zeit, also die Wahrscheinlichkeit": **a time fraction**. [historical claim]

**(24.64)** S: The criterion (PRINTED, IMG p. 521). A distribution does not change if the first values of the variables are changed into the second as often as the reverse; the print calls the solution of $J = J'$ "die gesuchte". [historical claim] G: the criterion is sufficient; the print does not show that no other distribution satisfies it (uniqueness) in section I.

**(24.65)** S: The circles (PRINTED, IMG pp. 522 to 524; RECOMPUTED [units.py §3]). The equation $\dfrac{\varphi(c_1)}{c_1}\dfrac{\varphi(c_k)}{c_k} = \dfrac{\varphi(c_1')}{c_1'}\dfrac{\varphi(c_k')}{c_k'}$ with $c_1^2+c_k^2 = c_1'^2 + c_k'^2$; the solution $\varphi(c) = b\,c\,e^{-hc^2}$ with $b = 2h$; the proof in the smallest case: the equation holds for this $\varphi$ (symbolic), and for $w = c^2$ the function $\chi(w) = -hw + \text{const}$ solves $\chi(w_1)+\chi(w_k) = \chi(w_1') + \chi(w_1+w_k-w_1')$. [derivation] G: that the solution is the only one needs differentiability, which the print states as "ergibt sich" and not as an assumption.

**(24.66)** S: The mean (RECOMPUTED [units.py §2]). For $\varphi = 2hc\,e^{-hc^2}$: $\int_0^\infty\varphi\,dc=1$, mean $c^2 = 1/h$. [derivation]

**(24.67)** S: The sphere on a line (PRINTED, IMG pp. 526 to 529; RECOMPUTED [units.py §3]). A sphere $M$ drawn toward $O$ by a force that is a function of the distance, spheres $m$ shot at it. The collision map $(c,C)\to(c',C')$ with $C' = (2mc + (M-m)C)/(M+m)$ and $c' = (2MC + (m-M)c)/(M+m)$ has determinant $-1$ (exact, four pairs of masses), and keeps $m c^2 + M C^2$ and $mc + MC$. The result (p. 529): the time fraction of $M$ is $2B\,e^{h[\chi(x) - MC^2/2]}\,dx\,dC$, with $\chi$ the force function. [derivation] G: the form of $A'$ (p. 528) was not recomputed in step 6; only the map is.

**(24.68)** S: Product form (PRINTED, IMG p. 529). The probability of $x$ is proportional to $e^{h\chi(x)}$ for every $C$, and that of $c$ to $e^{-hMC^2/2}$ for every $x$; "die mittlere lebendige Kraft der Kugel M ... gleich der mittleren lebendigen Kraft der Kugeln m". [historical claim]

**(24.69)** S: The sphere in space (PRINTED, IMG pp. 529 to 534; RECOMPUTED [units.py §2]). For mass 1: $\varphi(c) = b\,c^2 e^{-hc^2/2}$, $b = \sqrt{2h^3/\pi}$; the mean vis viva "beide sind gleich 3/(2h)". [derivation] **Maxwell's form in P2 p. 397**: $4\sqrt{h^3/\pi}\,c^2 e^{-hc^2}$ (normalised to 1; [units.py §2]).

**(24.70)** S: The two $h$ (RECOMPUTED [units.py §2]). Section 1: $e^{-hc^2}$, $h=1/\alpha^2$; sections 2 to 3: $e^{-hmc^2/2}$, $h = 2/(m\alpha^2)$; so $h_{2} = 2h_1/m$ and the mean vis viva is $3/(2h)$ in the second form. [derivation] G: flag 4 of the early report.

**(24.71)** S: Forces that act at a distance (PRINTED, IMG pp. 535 to 538). "die Wirkung der Punkte II auf I soll nicht momentan, sondern eine beliebige Function ihrer Entfernungen sein ... daß ihre Wirksamkeit erst bei einer bestimmten Annäherung l beginne"; p. 538: $\varphi$ and $\Phi$ "haben daher allgemein denselben Werth". [historical claim] G: pp. 538 to 544 (space; eight variables) read on the image, not recomputed.

**(24.72)** S: Section II: the finite number (PRINTED, IMG p. 544 to 549). Heading "II. Gleichgewicht der lebendigen Kraft zwischen einer endlichen Zahl materieller Punkte"; $n$ points in a closed plane region; the total vis viva $n\kappa$ is divided into $p$ equal parts; all splits are taken as equally probable ("Da nun alle diese Fälle gleich wahrscheinlich sind", p. 547). The probability that the first has between $k$ and $k+dk$: $2(3\kappa-k)\,dk/(3\kappa)^2$ for $n=3$; $3(4\kappa-k)^2dk/(4\kappa)^3$ for $n=4$; $(n-1)(n\kappa-k)^{n-2}dk/(n\kappa)^{n-1}$; the mean is $\kappa$. [historical claim] G: **"gleich wahrscheinlich" is an assumption not derived on these pages.**

**(24.73)** S: The count (RECOMPUTED [units.py §4]). The number of ways to put $j$ of $p$ parts on point 1 is $\binom{p-j+n-2}{n-2}$ of $\binom{p+n-1}{n-1}$ in all; for $n=2$ to 7 and $p=10, 40, 120$ the marginal sums to 1 and has the mean $p/n$ (exact fractions). For $n=3$, $p=600$, at $k=\kappa$: 0.44334 against the formula 0.44444. [derivation]

**(24.74)** S: The limit (PRINTED, IMG pp. 548 to 553; RECOMPUTED [units.py §4]). For $n\to\infty$: $e^{-k/\kappa}$; "Führt man noch m c²/2 statt k ein, so erhält man genau die in der ersten Aufgabe gefundene Formel". For $n$ large the formula with $\kappa = 1$ at $k=0.5, 1, 2, 4$ differs from $e^{-k}$ by less than $10^{-3}$ at $n = 10^5$. [derivation]

**(24.75)** S: Section II in space (PRINTED, IMG pp. 550 to 553). $\psi = h\sqrt{k_1k_2\cdots k_n}$; the marginal with Gamma functions (p. 552); the limit $3\sqrt{3k/(2\pi\kappa^3)}\,e^{-3k/(2\kappa)}dk$, "also mit dem früher gefundenen identisch". [historical claim]

**(24.76)** S: Section III (PRINTED, IMG pp. 555 to 559). Forces that depend on the positions and have a potential function; the time fraction $f$; $m\,du = (\partial\chi/\partial x)\,dt$; from $c_nf(x_1,\ldots) = c_n'f(x_1',\ldots)$ at equal distance in time the print concludes (p. 558) "daß $c_n f$ eine Constante ist" **by the independence of the variables "im Allgemeinen"**. The probability of positions: proportional to $(n\kappa - \chi)^{(3n-2)/2}$ (checked: the exponent $3n/2 - 1$ for $n=1,2,3,6$); "n kappa ist die ganze im System enthaltene Arbeit". [historical claim] G: the independence is stated, not proved.

**(24.77)** S: The claim of uniqueness (PRINTED, IMG p. 559). "Dieser Beweis füllt aber auch eine in der Lösung aller übrigen Aufgaben gelassene Lücke aus; er zeigt nämlich nicht nur, daß für diese Vertheilung der Geschwindigkeiten Gleichgewicht der lebendigen Kraft stattfindet, sondern auch, daß dasselbe in keiner andern Weise möglich ist. Eine Ausnahme hievon tritt nur ein, wenn die Variabeln $x_1,\ldots$ nicht von einander unabhängig sind." [historical claim] G: this is a claim; the proof is the independence step of (24.76).

**(24.78)** S: The periodic exception (PRINTED, IMG p. 560). "Als stabiles Gleichgewicht ist dieser Fall nur möglich, wenn das Punktesystem so beschaffen ist, daß die Variabeln für alle möglichen Anfangswerthe nach einer bestimmten Periode stets wieder zu den Anfangswerthen zurückkehren, ohne dabei alle mit dem Principe der lebendigen Kraft vereinbaren Werthe angenommen zu haben": then infinitely many kinds of "Wärmegewicht" are possible, which "erst in ihrem Vereine dem oben gefundenen Gesetze gehorchen würden" (the print has "Wärmegewichtes"). [historical claim] G: the print has no word for "passes through every state".

**(24.79)** S: Maxwell's judgement (PRINTED, IMG Maxwell 1879, Scientific Papers II p. 713; type R). The paper of 1868 is "ingenious, and, as far as I can see, satisfactory"; the session date 8 October 1868 is given there. [historical claim] G: the only source of the date.

**(24.80)** S: What the paper does not print. The word "Entropie"; "H"; a name of the principle of least action; the being of the letter. The chapter does not say that a sentence naming Clausius is absent from P1 (P1 was not searched in full text). [historical claim]

**Reserved numbers:** (24.81) to (24.120) except the fixed (24.61) to (24.80). **Consequence.** The episode ends on the page that names the case of a periodic return and hands to 24.3: the next prints are of 1871 and take a molecule of many atoms.

## Episode 24.3. Vienna 1871: molecules of many atoms, and the hypothesis

**Situation.** P2 (archive.org `sbaww_63_2_0397-0418`, leaf = page − 397), Wien. Ber. 63 (II) pp. 397 to 418; **the session date is not found**. P3 (`sbaww_63_2_0679-0711`, leaf = page − 679), pp. 679 to 711, "Vorgelegt in der Sitzung am 13. April 1871" (Thursday; 917 days after P1; mark 1c). **The first sentence picks up the periodic exception of P1 p. 560.** The chapter reads P2 first (the date of P2 is unknown, so the order is that of the content: P2 names P1's atoms, and P3 names "die Abhandlung über das Wärmegleichgewicht mehratomiger Gasmoleküle" on p. 679).

**(24.121)** S: The date of P3 (RECOMPUTED [units.py §1]). Thursday 13 April 1871 is 917 days after 8 October 1868, 665 days after 17 June 1869, 33 days before 16 May 1871 and 546 days before 10 October 1872. [comparison by this book]

**(24.122)** S: The model of P2 (PRINTED, IMG pp. 397 to 399). Molecules of several atoms ("Systeme mehrerer materieller Punkte (der sogenannten Atome)"); $6r - 3$ variables; Maxwell's result quoted (p. 398) with "h eine die Temperatur bestimmende Constante"; eq. (1) $dN = f(\xi_1,\ldots,w_r)\,d\xi_1\cdots dw_r$. [historical claim]

**(24.123)** S: The free motion of the atoms (PRINTED, IMG pp. 401 to 405). The Jacobian of the change of variables $\xi\to\xi'$ is $1 + \sum\partial\delta/\partial\text{var} = 1$ because each term is zero (p. 403); so $f(\xi_1', \ldots) = f(\xi_1, \ldots)$. [derivation] G: p. 402 "eine leichte Überlegung" for dropping higher powers of $\delta$ (not shown); the converse has its proof only as a note (p. 404 to 405, footnote 1).

**(24.124)** S: The three gaps of the collision count (PRINTED, IMG pp. 405 to 413). (i) p. 408: the number of pairs is the product $dN\cdot dN^*$ ("Dieser Ausdruck, mit dN multiplicirt, liefert die Anzahl der Molekülpaare"); **the print has no sentence that says that the states of the two molecules are independent before the collision**. (ii) p. 410: "Es erhellt unmittelbar aus den Bewegungsgleichungen" that a collision that starts in the limits (F) ends in the limits (E); no proof; the reversed collision is taken to start with the variables $P, Q$ (not with reversed velocities). (iii) p. 412: "nach einer zwar etwas weitläufigen Rechnung, die aber nicht die mindeste Schwierigkeit darbietet" the sum of the derivatives is $-\delta\omega/\omega$; not printed. [historical claim]

**(24.125)** S: The Jacobian in the smallest case (RECOMPUTED, `htheorem_collision.py` and the step 6 script of the early report). Two single atoms and a fixed normal give a 6×6 matrix of absolute determinant 1 (exact). [derivation] G: the general calculation of p. 412 is not redone.

**(24.126)** S: The trial form (PRINTED, IMG p. 414). With $\varphi, \varphi^*$ the sums of vis viva and force function of two colliding molecules before and $\Phi, \Phi^*$ after, "wie immer der Zusammenstoss beschaffen sein mag, $\varphi + \varphi^* = \Phi + \Phi^*$". "Setzen wir daher: $f = A e^{-h\varphi}$ und entsprechend $f^* = A^*e^{-h\varphi^*}$, wobei $A$, $A^*$ und $h$ Constante sind". For this form $ff^* = FF^*$, so the number of collisions into a range equals the number out of it. **The form is a trial ("Setzen wir daher"), not derived from eq. (20).** [derivation] [TEST: the sum $\varphi_A + \varphi_B$ is equal before and after a collision of two spring molecules, exact, step 6]

**(24.127)** S: The constants (PRINTED, IMG p. 415). Eq. (22): $A = N/\int e^{-h\varphi}$; the print says that the proof of uniqueness "bis jetzt noch nicht gelungen" (p. 415). Factors $e^{\pm ku}$ ($u$ the velocity of the centre of mass along $x$) and an exponential of the areal velocity "könnte als Factor zu dN hinzugefügt werden, ohne dass das Wärmegleichgewicht gestört würde". [historical claim] G: this is the print's own statement that stationarity does not give uniqueness.

**(24.128)** S: The mean vis viva (PRINTED, IMG pp. 416 to 417; RECOMPUTED [units.py §2]). Eq. (23) $dN = A e^{-h(\chi + m_1c_1^2/2 + \cdots)}d\xi_1\cdots dw_r$; the mean of $m_1c_1^2/2$ is $3/(2h)$, "für alle Atome der in Wechselwirkung stehenden Moleküle gleich"; per axis $1/(2h)$ for any mass (exact). [derivation]

**(24.129)** S: The specific heats (PRINTED, IMG p. 418; RECOMPUTED [units.py §5]). "wie Clausius zuerst nachwies": from the ratio 1.41 of air, the total vis viva of the molecule is 1.63 times the progressive; each atom of a two-atom molecule has 0.81. $\beta = 2/(3(\gamma-1))$: for $\gamma=4/3$, $\beta = 2$; for 1.41, $\beta = 1.6260$ and $\beta/2 = 0.8130$ (the print has 1.63 and 0.81; half of 1.63 is 0.815); for 1.33, 2.0202. [derivation] G: the print says that the observed 1.41 stands "mit der Erfahrung in Widerspruch" against 1.33 and that Boltzmann thinks a second heat balance (the ether) improbable.

**(24.130)** S: P3 section 1 and the multiplier (PRINTED, IMG pp. 679 to 689). "Der erste Satz ... steht im innigsten Zusammenhange" with Jacobi's last multiplier; a very large number of systems of points with no action between points of different systems (p. 680: "Was man also in der Gastheorie die Zusammenstösse der Moleküle nennt, soll bei unserer gegenwärtigen Untersuchung ausgeschlossen sein"); eq. (2) $dN = f(t, s_1,\ldots,s_n)\,ds_1\cdots ds_n$; $Z = e^{\int dt/X\,(dX/dt + \sum dX_k/ds_k)}$ (p. 685); "womit das Princip des letzten Multiplicators in seiner ganzen Allgemeinheit gewonnen ist" (p. 687). [historical claim] G: p. 682 "weil diese und nur diese mit wechselnder Zeit constant bleiben" assumes that the integrals $\varphi_k$ are all the constants; **section 1 averages over a set of systems at one time, not over time**.

**(24.131)** S: The condition of the time share (PRINTED, IMG pp. 688 to 689). "so wird sich die Vertheilung der verschiedenen Bewegungsphasen dann mit der Zeit nicht ändern, wenn sie durch die Proportion $dN : M = dt : \int dt$ bestimmt ist" (p. 689); eq. (17) $dN = f(\varphi_2,\ldots,\varphi_n)\,ds_1\cdots ds_n$. [historical claim] G: the print does not state that the time average equals the average over systems; it states a condition for the distribution to stay unchanged.

**(24.132)** S: Section 2: the time of one system (PRINTED, IMG pp. 690 to 699). Heading "2. Wärmegleichgewicht zwischen einer endlichen Zahl materieller Punkte"; the arc-sine sentence: "wie etwa die Gleichung arc sin x = A arc sin y, wenn A irrational ist, bei gegebenem x bloss aussagt, dass y zwischen −1 und +1 liegt" (p. 690); the example of one point in a plane with force function $a/r$ (rosette orbit, Fig. 1, p. 691); $F(s_1,\ldots,s_k)$ is "die Zeit, während welcher durchschnittlich die Variabeln ... zwischen den Grenzen (E) liegen" (p. 693); $F = C/\Sigma\pm\ldots$ (22) (p. 699). [historical claim] TEST (step 6): for $A=2$, $y^2 = 4x^2(1-x^2)$ (exact), so $y$ takes finitely many values; for $A=\sqrt2$ an 8×8 grid is filled (64 of 64 cells), for $A=2$ 40 of 64. G: p. 698 "Es ist bereits ersichtlich, wie der Beweis fortzuführen ist" (the induction is not written); pp. 700 to 703 are OCR only; the printed slip "s₂' = s₁ + S₂dt" (p. 694).

**(24.133)** S: The case of the energy alone (PRINTED, IMG p. 704). "nehmen wir an, es sei möglich, dass die auf sie wirksamen Kräfte so beschaffen sind, dass blos die Gleichung der lebendigen Kraft ... die Eigenschaft der ... Integrale besitzt, also die Variabeln alle mit der Gleichung der lebendigen Kraft verträglichen Werthe durchlaufen, was natürlich bei blos inneren Kräften nicht der Fall sein könnte." [historical claim] G: **the print itself says that for internal forces only, this cannot occur**.

**(24.134)** S: The time fraction for $\lambda$ atoms (PRINTED, IMG pp. 705 to 706). $dt_4 = (a_n - \chi)^{3\lambda/2 - 1}\,dx_1\cdots dz_\lambda\big/\int(\cdots)$ (24); the mean vis viva of an atom is the same for all, eq. (25) $= \tfrac1\lambda\int(a_n-\chi)^{3\lambda/2}\big/\int(a_n-\chi)^{3\lambda/2-1}$. P3 p. 705: "Die letzte Formel fand ich bereits in einer der Akademie im Jahre 1868 vorgelegten Abhandlung, in welcher die dieser Formel zu Grunde liegende Voraussetzung gemacht wurde." [derivation] TEST (step 6): the coefficient of $dt_3$ normalises for $\lambda = 2, 3, 5, 10$ and the mean is $E/\lambda$ (numeric). G: P1 is named by year only.

**(24.135)** S: The hypothesis (PRINTED, IMG p. 707, section 3 "unter einer Hypothese"; mark 1b). "alle möglichen mit der Gleichung der lebendigen Kraft vereinbaren Positionen und Geschwindigkeiten durchlaufen" and "nicht unwahrscheinlich"; the heading and the words agree letter by letter with the early report. [historical claim] G: the print does not use "ergodic" (Ehrenfest 1911; chapter 35: name only).

**(24.136)** S: The slip (PRINTED, IMG p. 708, leaf 29; mark 1a). The formula for $dt_5$ has the numerator exponent $3\lambda/2 - 1$ and the denominator exponent "$3\lambda/1 - 1$"; it must be $3\lambda/2 - 1$. The exponent of $dt_6$ reads "$5\lambda/2 - 1$" on the scan (a blurred glyph); the numerator has $3\lambda/2 - 1$. [historical claim] G: the chapter prints the slip once.

**(24.137)** S: The limit (PRINTED, IMG pp. 709 to 710; RECOMPUTED [units.py §6]). For $\lambda$ large and $r$ small against $\lambda$: $\psi(\rho,\chi_1) = F(\rho - \chi_1/\lambda)/F(\rho)$; $F(\sigma) = C[f(\sigma)]^\lambda$; $\psi = [1 - (f'(\rho)/f(\rho))\chi_1/\lambda]^\lambda = e^{(f'/f)\chi_1}$ **as printed, without the minus sign**; the limit is $e^{-h\chi_1}$ with $h = f'(\rho)/f(\rho)$. In the smallest case $(1-\chi_1/a)^{3(\lambda-1)/2-1}\to e^{-3\chi_1/(2\rho)}$ with $a = \lambda\rho$; at $\chi_1 = 0.7$, $\rho = 1$: the difference from the limit is 0.00048 at $\lambda = 1000$. [derivation] G: the print's $\psi$ uses the limit formula for $\lambda\to\infty$ without a stated error.

**(24.138)** S: The result (PRINTED, IMG p. 710). "$dt_5 = C'e^{-h\chi_1}\,dx_1dy_1\cdots dz_r$"; with the velocities: $C''e^{-h(\chi_1+\sum mc^2/2)}c_1^2\cdots c_r^2\,dx_1\cdots dc_r$; "Diese Gleichung muss unter unserer Hypothese für jeden beliebigen in einer Gasmasse befindlichen Körper ... gelten". [historical claim] G: **the print calls $h$ a new constant defined by $f'/f$**, not by a temperature.

**(24.139)** S: The print's own limit (PRINTED, IMG p. 711; copied in the early report, chain R4). The proof of the hypothesis is "noch nicht geliefert"; the print says it is not yet shown whether it holds or can be satisfied. [historical claim]

**(24.140)** S: The sign of $\chi$ (PRINTED). P1: force function with force $+\partial\chi/\partial x$ (p. 557); P2 p. 413 and P3 p. 704: potential energy (negative derivative gives the force). The two are shown with their pages. [historical claim]

**(24.141)** S: The ensemble (PRINTED). The set of systems of P3 section 1 (pp. 679 to 683) is a counting device without action between systems; the chapter does not call it Gibbs's ensemble and does not say that section 2 repeats it. [historical claim]

**Reserved numbers:** (24.142) to (24.180) except the fixed (24.121) to (24.141). **Consequence.** The episode ends on the print's own admission (p. 711) and hands to 24.4: 33 days after P3 a note signed in Graz claims that Boltzmann was first.

## Episode 24.4. Tuesday 16 May 1871: Boltzmann and Clausius, who saw it first

**Situation.** Boltzmann, Ann. 143 pp. 211 to 230 ("Zur Priorität der Auffindung der Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und dem Principe der kleinsten Wirkung"; the print writes "Principe"), signed Graz, Tuesday 16 May 1871 (33 days after P3). Clausius, Ann. 144 pp. 265 to 274 ("Bemerkungen zu der Prioritätsreclamation des Hrn. Boltzmann"). **The first sentence picks up the 33 days from the presentation of P3 to the signature.** The plate rule: archive.org scans without a licence field are used by age, flagged (D13).

**(24.181)** S: The dates (RECOMPUTED [units.py §1]). Tuesday 16 May 1871 is 33 days after Thursday 13 April 1871 and 1923 days after Thursday 8 February 1866 (5.3 years: Boltzmann's "more than four years earlier" holds); 169 days before Wednesday 1 November 1871. [comparison by this book]

**(24.182)** S: The claim (PRINTED, IMG Ann. 143; leaf = page − 161). Boltzmann claims for his paper "über die mechanische Bedeutung des zweiten Hauptsatzes der Wärmetheorie" (Wien. Ber. 53 (II) pp. 195 to 220) the relation between the second law and the principle of least action; the print has both "8 Februar 1866" and "6. Februar 1866" for the paper; he answers Clausius's paper of 7 November 1870 (Ann. 142 p. 433). [historical claim] G: the two dates; the chapter keeps both.

**(24.183)** S: The concession (PRINTED, IMG Ann. 144 p. 265). Clausius concedes the priority "in allen Punkten, in welchen seine Abhandlung mit der meinigen übereinstimmt" (the first page). [historical claim]

**(24.184)** S: The argument (PRINTED, IMG pp. 266 to 273). The term $\mu(\bar V - V_1)$ is missing in Boltzmann's equations; p. 270: Boltzmann's letters "brieflich mitgetheilt". [historical claim]

**(24.185)** S: The fragment of Boltzmann's letter (PRINTED, IMG Ann. 144 p. 271, leaf 110; mark 1d). "Das Glied μ(V̄ — V₁) fehlt meinen Gleichungen allerdings ... kann und werde ich Ihnen daher nicht abstreiten." The print has "dafs" and a blurred "hiedurch". [historical claim] G: this is the only text of a letter of Boltzmann to Clausius found; **two letters attested; the letters themselves not found**; the edition of Boltzmann's letters (Höflechner 1994) is in copyright and closed.

**(24.186)** S: The points of difference (PRINTED, IMG p. 274; OCR only for the second). Clausius names two: the time per period and the definition of temperature. [historical claim] G: p. 274 OCR only.

**(24.187)** S: Boltzmann's last word (PRINTED, IMG Ann. 143 p. 230). "meine Freude". [historical claim]

**(24.188)** S: The tie (class by the S6c rule). **A tie by two letters of 1871, known through Clausius's print, and a printed exchange (Ann. 143, Ann. 144).** P2 p. 418 names Clausius for the specific-heat argument; no sentence naming Clausius, Krönig or the principle of least action was seen in P1 or P3. [historical claim]

**(24.189)** S: What the exchange does not print. The word "Entropie" in a way that joins to 24.6; any date of a letter; any reply to the points of difference. [historical claim]

**Reserved numbers:** (24.190) to (24.240) except the fixed (24.181) to (24.189). **Consequence.** The episode ends on the unfinished question of whom the relation belongs to, and hands to 24.5: 546 days after P3 (344 days after Boltzmann is in Berlin, 1 November 1871, WEB) he presents the paper that sets up an equation for $f$.

## Episode 24.5. Thursday 10 October 1872: the equation for the change of f

**Situation.** P4, Wien. Ber. 66 (II) pp. 275 to 370 (OEAW scan; canvas = page + 9; read as text, no plate), "Weitere Studien über das Wärmegleichgewicht unter Gasmolekülen. Von Ludwig Boltzmann in Graz. (Mit 4 Holzschnitten.) (Vorgelegt in der Sitzung am 10. October 1872.)" (p. 275; the head has no title for the author). **The first sentence picks up the end of 24.4: the note of 1871 did not use an equation for $f$; P4 does.** The chapter proves the smallest case first (D12), then the print's general step.

**(24.241)** S: The date (RECOMPUTED [units.py §1]). Thursday 10 October 1872 is 546 days after 13 April 1871, 1463 days after 8 October 1868 and 347 days before 22 September 1873. [comparison by this book]

**(24.242)** S: The aim (PRINTED, IMG pp. 275 to 277). "Die Probleme der mechanischen Wärmetheorie sind daher Probleme der Wahrscheinlichkeitsrechnung" (the print has "Wahr-scheinlichkeitsrechnung", with "Moleküle", "Durchschnittswerthe"); "Es wäre aber ein Irrthum, zu glauben, dass der Wämetheorie [sic: the print has no r] deshalb eine Unsicherheit anhafte"; "Man verwechsle nicht einen unvollständig bewiesenen Satz ... mit einem vollständig erwiesenen Satze der Wahrscheinlichkeitsrechnung"; "Es wurde dieses Problem bereits von Maxwell und mir in verschiedenen Abhandlungen behandelt, ohne dass jedoch bis jetzt eine vollständige Lösung gelungen wäre." [historical claim] G: the print defines "die Wahrscheinlichkeit der verschiedenen Zustände" by two things said to be the same ("d. h."): the probability of a state of one molecule over a long time and the ratio of numbers of molecules at one time; the identification is stated, not argued.

**(24.243)** S: The model (PRINTED, IMG pp. 277 to 281). Molecules are single points ("materieller Punkt"), "Zusammenstoss" is any action at short distance with any law ("Wirkungsgesetz"); the walls reflect like elastic spheres; $x = mv^2/2$ (the print's vis viva has the factor 1/2); $f(x,t)\,dx$ is the number of molecules per unit volume with vis viva between $x$ and $x+dx$; two restrictions: every direction of the velocity equally probable and the distribution uniform in space ("gleichförmig"). [historical claim] G: that both hold "für alle folgende Zeit" is called "klar" (p. 281) and is not argued.

**(24.244)** S: The judgement of Maxwell's proofs (PRINTED, IMG p. 278 and footnote 1 pp. 278 to 279). The first proof "wird von ihm selbst als unrichtig bezeichnet"; the later one shows that the law once set up is not changed by collisions; the proof that it is the only one has two gaps named in the footnote; "Es ist somit noch nicht bewiesen" (p. 278) that the gas approaches the law from every start; this P4 "gelingt aber leicht mittelst der Auffassungsweise des Problems" of the paper (p. 279). [historical claim] G: the print gives neither the titles nor the years of Maxwell's papers; the identification with the papers of 1860 and 1866 (chapter 22) is the book's own, label H.

**(24.245)** S: The collision (PRINTED, IMG p. 282). Before: vis viva $x$ and $x'$; after: $\xi$ and $\xi' = x + x' - \xi$; eq. (1) $x+x'=\xi+\xi'$ "nach dem Principe der Erhaltung der lebendigen Kraft"; the print uses only the sum of vis viva (and says nothing of momentum). [historical claim]

**(24.246)** S: The collision number (PRINTED, IMG p. 283). "Es fragt sich jetzt, wie viele Zusammenstösse geschehen, während der Zeit $\tau$ in der Volumeinheit"; eq. (2): $dn = \tau\cdot f(x,t)dx\cdot f(x',t)dx'\cdot d\xi\,\psi(x,x',\xi)$; the result "so einfach ist, dass man fast sagen möchte, es verstehe sich von selbst". [historical claim] G: **the print gives for the second factor only "denn was von dem einen der zusammenstossenden Moleküle gilt, gilt natürlich auch vom andern"; the words "unabhängig", "Zufall" and "Wahrscheinlichkeit" do not stand in the passage; the factor $\psi$ is not computed ("Da wir jedoch diese Function ψ nicht brauchen werden").** The word "Stosszahlansatz" is not in the print (D2).

**(24.247)** S: The limits (PRINTED, IMG p. 284 and footnote 2). Eq. (3): $\int dn = \tau\,dx\int_0^\infty\!\int_0^{x+x'} f(x,t)f(x',t)\psi(x,x',\xi)\,dx'\,d\xi$; inequalities (3a): $x'\ge0$, $\xi\ge0$, $x+x'-\xi\ge0$; the first of the four woodcuts is the geometrical way. [historical claim] TEST: $\xi$ runs from 0 to $x+x'$ because $\xi' = x+x'-\xi\ge 0$.

**(24.248)** S: Loss and gain (PRINTED, IMG pp. 285 to 291). Each collision with before-range $x$ takes one molecule out of the range (the loss, p. 285); the gain is the collisions whose after-range is $x$; eq. (12) (p. 292). [historical claim] G: pp. 285 to 291 read in the page map, formulas not recomputed.

**(24.249)** S: The symmetries (PRINTED, IMG pp. 293 to 294). (13) proved; **(14) not proved** (quoted without proof, p. 294). [historical claim] G: the exact words of (14) are read from the page image by the episode writer.

**(24.250)** S: The stationary form (PRINTED, IMG pp. 294 to 295). Eq. (16a): $f = C\sqrt x\,e^{-hx}$ is stationary; "Dies und nichts anderes ist von Maxwell bewiesen worden". [historical claim] G: the line is the print's way of saying that Maxwell proved stationarity of this form, not that no other form exists (24.6 handles this).

**(24.251)** S: The collision sum in the smallest case (RECOMPUTED, `code/ch24/step6-checks/htheorem/htheorem_collision.py`). Two equal hard disks in a plane, collision along a normal $n$: $a' = a - \frac{(a-b)\cdot n}{n\cdot n}\,n$, $b' = b + \frac{(a-b)\cdot n}{n\cdot n}\,n$; momentum and vis viva exact; the map is an involution of modulus 1 (the matrix $[[I-P, P],[P, I-P]]$ with $P = nn^T/n^Tn$, symbolic); the weight $|g\cdot n|$ is equal for the reversed collision; the collision sum over 49 integer velocities keeps number, momentum and vis viva exactly. The product form of the collision number is **stated as the assumption** (24.246). [derivation]

**(24.252)** S: The many-atom assumption (PRINTED, IMG pp. 338 and 340 to 341). The number of collisions of molecules of many atoms is computed with an assumption on the phases of the inner motion stated in words. [historical claim] **CHAPTER-LIST had said that the assumption is named only in 1895 to 1896: corrected: it is named in words in 1872 for many atoms and as "es verstehe sich von selbst" for points.**

**Reserved numbers:** (24.253) to (24.300) except the fixed (24.241) to (24.252). **Consequence.** The episode ends with the collision sum and the stated assumption and hands to 24.6, which uses the equation to define E.

## Episode 24.6. The quantity E and the theorem

**Situation.** The same paper, section I pp. 295 to 307. **The first sentence picks up the equation (12) with (13) and (14) as premises.** The chapter takes the quantity E as the print defines it, and the proof of dE/dt ≤ 0 in the smallest case first (three energies, one collision type), then the print's four forms.

**(24.301)** S: The definition (PRINTED, IMG p. 295, eq. (17)). $E = \int f\left(\log\dfrac{f}{\sqrt x} - 1\right)dx$. [historical claim]

**(24.302)** S: The derivative (PRINTED, IMG p. 296). $dE/dt = \int\log(f/\sqrt x)\,\partial f/\partial t\,dx$. [derivation] G: the existence of the limit and footnote 6 (p. 297) on the interchange are not shown.

**(24.303)** S: The smallest case (RECOMPUTED [units.py §7]). Three energies 1, 2, 3 and the one collision $(1,3)\leftrightarrow(2,2)$: $n = K(f_1f_3 - f_2^2)$; $\dot f_1 = -n$, $\dot f_2 = 2n$, $\dot f_3 = -n$ (number and energy sum kept); with $E_3 = \sum f\log f$: $dE_3/dt = -K(x-y)(\log x - \log y)$, $x = f_1f_3$, $y = f_2^2$. [derivation]

**(24.304)** S: The sign (RECOMPUTED [units.py §7]). $(x-y)(\log x - \log y) = (x-y)^2/\xi\ge0$ with $\xi$ between $y$ and $x$ (mean value theorem); so $dE_3/dt\le 0$, and $=0$ only for $f_1f_3 = f_2^2$. [derivation]

**(24.305)** S: The trajectory (RECOMPUTED [units.py §7]). RK4 with step 0.01 and 4000 steps from $(0.7, 0.05, 0.25)$: $E_3$ falls monotonically from −0.74603 to −0.94041; the number and the energy sum are kept; the end satisfies $f_1f_3 = f_2^2$ to $10^{-6}$. [derivation] G: the three-energy $E_3$ is the sum $\sum f\log f$ and not the print's integral; the two agree in form (24.307).

**(24.306)** S: The stationary state (RECOMPUTED, `htheorem_discrete.py`). $f_1f_3 = f_2^2$ means $f_k = f_1\gamma^{k-1}$; the mean energy $(1+2\gamma+3\gamma^2)/(1+\gamma+\gamma^2)$ rises from 1 to 3 with $\gamma$, so number and energy fix $\gamma$. [derivation]

**(24.307)** S: The print's four forms (PRINTED, IMG pp. 296 to 306). The sum of four equal expressions for $dE/dt$, by exchanging the colliding molecules and the before and after ranges, divided by 4, is $\le0$ (p. 306: "strenge bewiesen"). [derivation] G: **exact given (13) and (14); (14) is quoted without proof (p. 294)**; the existence of the limit as the time grows is not shown.

**(24.308)** S: The print's number (PRINTED, IMG; RECOMPUTED, `htheorem_collision.py`). The two-bump example: $dE/dt = -299.655957$ from the collision sum and from the symmetrised form. [derivation] G: the example is the script's, not the print's.

**(24.309)** S: The word "Entropie" (PRINTED, IMG pp. 325, 367, 368, 370). First on p. 325 as "proportional"; on pp. 368 and 370 "bis auf einen constanten Factor und Addenden". **"−E is the entropy" is never printed** (D3). [historical claim]

**(24.310)** S: E* of p. 367 (RECOMPUTED [units.py §7]). With $f^*$ normalised, $E^* = -\log[V(4\pi T/3m)^{3/2}] - 3/2$ for $N=1$ (exact); $E^* - E = -N\log N$. [derivation]

**(24.311)** S: Section VI and the second law (PRINTED, IMG pp. 361 to 370). The print names the second law as $\int dQ/T<0$ and the agreement "bis auf einen constanten Factor und Addenden"; probability is a time fraction (p. 367); the last sentence is p. 370. [historical claim]

**(24.312)** S: The letter H (PRINTED, type R). Boltzmann's *Vorlesungen* (1896) call the theorem the "H-Theorem" with the quantity H and cite section II of the paper of 1872; the first print of H was not found (D11). [historical claim]

**Reserved numbers:** (24.313) to (24.360) except the fixed (24.301) to (24.312). **Consequence.** The episode ends with E and its sign and hands to 24.7: p. 307 calls the proof "mathematischer Kunstgriff" and repeats it with sums.

## Episode 24.7. The device of discrete energies

**Situation.** Section II, pp. 307 to 324, "Ersetzung der Integrale durch Summen". **The first sentence picks up p. 307.** Fence: chapter 34 owns the later energy element: **name only; no sentence of any print read ties this device to the energy element of 1900** (D4).

**(24.361)** S: The device (PRINTED, IMG pp. 307 to 310). Energies $\varepsilon, 2\varepsilon,\ldots,p\varepsilon$ (eq. (26)); "mathematische Fiction" (p. 310); the limit caveat on p. 322. [historical claim] G: P1 pp. 547 to 549 already divides the vis viva into $p$ equal parts.

**(24.362)** S: The numbers (PRINTED, IMG pp. 312 to 315). $w_k$ molecules of energy $k\varepsilon$; $w_k=\sqrt k\,u_k$; the collision number $\tau w_kw_l$ (28); losses and gains (33), (34), (35). [historical claim]

**(24.363)** S: The system for $p=3$ (PRINTED, IMG; RECOMPUTED [units.py §7] and `htheorem_discrete.py`). (36): number sum $\sum\sqrt k\,u_k$ and vis viva sum $\sum k\sqrt k\,u_k$ exactly constant (symbolic); $dE_1/dt = B(u_2^2 - u_1u_3)\log(u_1u_3/u_2^2)$ with $E_1 = \sum\sqrt k\,u_k\log u_k$. [derivation]

**(24.364)** S: The system for $p=4$ (PRINTED, IMG p. 318; `htheorem_discrete.py`). (37): $dE_1/dt = a(u_2^2-u_1u_3)\log(u_1u_3/u_2^2) + c(u_3^2-u_2u_4)\log(u_2u_4/u_3^2) + b(u_2u_3-u_1u_4)\log(u_1u_4/(u_2u_3))$, each term $\le0$. [derivation]

**(24.365)** S: The general $p$ (RECOMPUTED, `htheorem_discrete.py`). Random symmetric rates for every collision $(k,l)\to(m,n)$ with $k+l=m+n$: for $p = 3, 4, 5, 8$ (200 trials each) the number and vis viva sums stay constant and $dE_1/dt\le10^{-12}$. [derivation] TEST.

**(24.366)** S: The bound and the root (PRINTED, IMG pp. 319 to 321). $u\log u\ge-1/e$ (39); one positive root of (42): the coefficients $\sqrt k(k-\kappa)$ have one change of sign for $1<\kappa<p$ (the print's words "nur einen Zeichenwechsel"; checked for $p=3,4,6$). [derivation]

**(24.367)** S: The limit $\varepsilon\to0$ (PRINTED, IMG pp. 321 to 323; RECOMPUTED [units.py §7]). With $u_k = \varepsilon^{3/2}Ce^{-hk\varepsilon}$: $E_1\to \tfrac12\sqrt{\pi/h^3}\,C(\log C - 3/2)$; for $C=1.7$, $h=0.9$ the limit is $-1.710490$ and the errors for $\varepsilon = 0.4,0.2,0.1,0.05,0.025$ are 0.0409, 0.0157, 0.0057, 0.0021, 0.0007 ($\Gamma(5/2) = 3\sqrt\pi/4$). [model] G: the passage assumes $f$ continuous (Riemann sum), $p\varepsilon\to\infty$ (tail), the collision coefficients converging to the kernel, and the limits $\varepsilon\to0$ and $\tau\to0$ commuting; **the print names the order of limits as a caveat on p. 322**.

**(24.368)** S: What the print says of the device (PRINTED, IMG pp. 309 and 323). "Übergangsstadium"; "viel einfacher und durchsichtiger" (p. 323); Lagrange's strings, Stefan and Beez as models (p. 309). [historical claim]

**(24.369)** S: What is not said. That the device is a hypothesis of nature; any tie to Planck. [historical claim]

**Reserved numbers:** (24.370) to (24.420) except the fixed (24.361) to (24.369). **Consequence.** The episode ends on the limit and its caveat and hands to 24.8: 347 days after the paper, Maxwell speaks.

## Episode 24.8. Mondays and Thursdays of September 1873: Maxwell names Boltzmann

**Situation.** **The first sentence picks up the last paragraph of 24.7 and the sentence of 23.428.** Maxwell to Tait, August 1873 (Knott 1911 p. 114, IMG; leaf = page + 21): "By the study of Boltzmann I have been unable to understand him. He could not understand me on account of my shortness, and his length was and is an equal stumbling-block to me." and "Hence I am very much inclined to join the glorious company of supplanters and to put the whole business in about six lines." The discourse of Monday 22 September 1873 is printed in *Nature* 8 pp. 437 to 441, issue of Thursday 25 September 1873 (3 days later); the sentence is on p. 438.

**(24.421)** S: The dates (RECOMPUTED [units.py §1]). Monday 22 September 1873 is 2112 days after 11 December 1867 and 347 days after 10 October 1872; Thursday 25 September 1873 is 3 days later; Saturday 30 August 1873 (Boltzmann appointed in Vienna, WEB) is 23 days before; Thursday 9 April 1874 is 196 days after 25 September 1873. [comparison by this book]

**(24.422)** S: The letter (PRINTED, IMG Knott p. 114; type R). The two sentences above. [historical claim] G: the original letter was not seen; Knott's print is the source.

**(24.423)** S: The sentence (PRINTED, IMG Nature 8 p. 438; as in 23.308). "in which I claim the priority, has recently been greatly developed and improved by Dr. Ludwig Boltzmann"; on the same page: Krönig's paper contains no improvement and Clausius gave most of what has been accomplished. [historical claim] G: **the sentence names no paper of Boltzmann; the theorem it speaks of is the equal mean energy of molecules of different masses, not the theorem on E.**

**(24.424)** S: Maxwell 1879 (PRINTED, IMG Scientific Papers II p. 713; type R). Names only the print of 8 October 1868. [historical claim]

**(24.425)** S: Boltzmann 1896 (PRINTED, type R). *Vorlesungen* I p. 34 cites section II of the paper of 1872 as the proof "ganz ohne Einführung bestimmter Integrale". [historical claim]

**(24.426)** S: Who names whom. Boltzmann names Maxwell in 1868 (P1 p. 517), 1871 (P2 p. 398), 1872 (P4 pp. 277, 278, 295); Maxwell names Boltzmann in a letter of August 1873 and in print on 25 September 1873. **A citation chain, not a tie: no letter, visit or meeting before 1874 found.** Tait and Boltzmann: no tie found before 1873. [historical claim]

**(24.427)** S: What is open (the chapter's last paragraph). The assumption on the number of collisions (24.246, 24.252); the hypothesis of 1871 and its limit (24.139); the sentence on the entropy that is not printed (24.309). The chapter names chapters 28 (the being, the demons) and 31 (H and the reversal objection) as the places that take them up. [historical claim]

**Reserved numbers:** (24.428) to (24.480) except the fixed (24.421) to (24.427). **Consequence.** The chapter ends on Thomson's date (9 April 1874, date only) and the statement of what is open, and hands to chapter 25 (Mendeleev, 1869), which depends on none of the papers of this chapter.

# Part 3. Joins

| From | To | What the first sentence of the second picks up |
|---|---|---|
| 23.8 (23.428; end of chapter 23) | 24.1 | The sentence of 22 September 1873 with its date and page; one sentence that it names no paper; the step back of 2112 days |
| 24.1 | 24.2 | The being at the hole; 302 days later a paper laid before the Academy that does not name the being |
| 24.2 | 24.3 | The periodic exception of P1 p. 560 |
| 24.3 | 24.4 | The print's own limit (P3 p. 711); 33 days later the note of 16 May 1871 |
| 24.4 | 24.5 | The unfinished question of whom the relation belongs to; 546 days after P3 the paper of 1872 |
| 24.5 | 24.6 | The equation (12) with (13) and (14) as premises |
| 24.6 | 24.7 | p. 307 "mathematischer Kunstgriff" |
| 24.7 | 24.8 | The limit and its caveat; 347 days after P4 the discourse |
| 24.8 | chapter 25 | By dates only: Thomson 9 April 1874 and the statement of what is open |

# Part 4. Decisions applied, corrections to the plan, doubts

- **D1 to D13 of `CH24-PLAN.md` section 4.2 apply.** OEAW and BSB scans read only, no plates (D1); the year 1873 added (D2); no "−E is the entropy" (D3); "Stosszahlansatz" and "demon" not words of a print (D4, D5); the visitor tie, Maxwell and Boltzmann a citation only, Maxwell and Tait (D6 to D8); order (D9); letter quoted from Knott (D10); symbols E not H, $h$ and $\chi$ with each print's form (D11); smallest cases first (D12); images (D13). Numbering of the references D1 to D5 in Part 2 above follows the lines of the plan's decision list as printed there; the episode writer reads section 4.2 of the plan.
- **Decisions of the frame agent (reversible).** (F1) The chapter writes $K$, $x$, $y$ for the smallest case of 24.6 so that $E$, $f$, $\psi$ keep the print's meaning. (F2) The equations of the prints are named here from the step 6 page maps and scripts; the episode writer reads the page image of each before the chapter prints its form. (F3) The two cases of the being in 24.1 use the letter's rule with means taken at the start and the print's rule with equal means; the second pass with recomputed means is printed as the undefined point. (F4) The three-energy $E_3 = \sum f\log f$ is the chapter's smallest case; the print's $E$ has $\log(f/\sqrt x) - 1$ and the continuous $x$. (F5) The dates in the head are computed by `units.py` §1 (26 weekdays, 19 day counts).
- **Corrections to the plan found while writing the frame.** (a) The plan's gap "P3 and P2 do not name Clausius" was already corrected (P2 p. 418 names him). (b) The head's 1219 days from the letter to P3 (not in the plan) is $302 + 917$ and is asserted in `units.py` §1. (c) The days from 8 February 1866 to 16 May 1871 are 1923 [units.py §1]; a first draft of `units.py` had 1924 and was corrected.
- **Corrections found by the writer of 24.1 and 24.2 (2026-12-19; ep241.md, ep242.md rule over the frame).** (d) Frame (24.72) says that "gleich wahrscheinlich" is not derived on the pages: pp. 545 to 547 derive a constant density h from the balance of pair collisions (gaps named in (24.86) of ep242); the words "Da nun alle diese Fälle gleich wahrscheinlich sind" are on p. 548. (e) P1 p. 529: the print has the factor 2B; with dA = MC dC the factor computes to MB; the two agree only if M = 2; shown side by side in (24.85), not corrected. (f) Nature 9 pp. 441 to 442 carry no signature on the pages read; the attribution to William Thomson rests on a source that the episode names (check it again in W3). (g) 15 of the 44 pages of P1 were not opened (525, 530 to 533, 536, 537, 539 to 543, 550, 551, 554); the claims about those pages rest on the step 6 page map.
- **Corrections found by the writer of 24.3 and 24.4 (2026-12-19; ep243.md, ep244.md rule over the frame).** (h) Maxwell's formula quoted in P2 is at the top of p. 398 (and repeated on p. 399), not p. 397. (i) P3 p. 708: the exponent "5λ/2 − 1" of dt6 reads clearly on the image (not a blurred glyph); the dt5 denominator is "3λ/1 − 1"; the episode flags both and does not decide whether the "5" is a slip. (j) Annalen 144: pp. 265 to 271 are leaves 104 to 110, but p. 274 is leaf 115 and p. 275 leaf 116 (two leaves inserted). (k) Clausius's sentence on p. 271 prints μ(V₁ − V̄); Boltzmann's quoted letter prints μ(V̄ − V₁). (l) The difference 0.00048 at λ = 1000 is for the exponent 3(λ−1)/2 − 1; the exponent 3λ/2 − 1 of p. 708 gives 0.00012. (m) The print of Ann. 143 has "8 Februar 1866" on p. 211 and "6. Februar 1866" on p. 212; Clausius's footnote reads "Bd. 53". (n) The Annalen pages 213 to 229 and 266 to 269, 272, 273 were not opened; P3 pages 681, 684, 686, 688, 692, 695 to 697, 700 to 703 not opened.
- **Corrections found by the writer of 24.5 and 24.6 (2026-12-19; ep245.md, ep246.md rule over the frame).** (o) P4 p. 306: the print says the derivative is "nothwendig negativ", not "nicht positiv"; continuity of the integrand is not stated. (p) P4 p. 294: the proof of (14) needs a central force that is a function of the distance, with action equal to reaction; p. 279 says "gar keine beschränkende Annahme". (q) P4 slips: "Wämetheorie" p. 276, "Glasmolekülen" p. 278, "Molekühle" p. 285, "Gleichung 13)" for (60) p. 348. (r) The gain derivation of 24.5 is the book's own algebra, not compared with pp. 286 to 291; pages not opened in 24.5 and 24.6: 277, 286 to 291, 298 to 304, 308 to 324, 326 to 346, 349, 352 to 366. (s) The Vorlesungen of 1896 ("H-Theorem" pp. 32 to 33, footnote p. 34) are OCR only.
- **Corrections found by the writer of 24.7 and 24.8 (2026-12-19; ep247.md, ep248.md rule over the frame).** (t) The errors of the device limit (0.0409 ... 0.0007) are for $u_k=\varepsilon^{3/2}Ce^{-hk\varepsilon}$; the print's (43) read literally ($u_1=\varepsilon^{3/2}C$) gives 0.0667, 0.0175, 0.0053, 0.0020, 0.0009; the limit is the same; both are in the text. (u) The name "Maxwell" stands on P2 p. 397; the formula at the top of p. 398. (v) Maxwell 1879: the image prints no page number; 713 is from the signature "VOL. II. 90" ((90 − 1)·8 + 1); the date 22 September is REC from chapter 23 (Nature p. 438 prints only "Sept. 25, 1873"). (w) Seven slips of P4 in pp. 308 to 321 are listed in (24.383) of ep247. (x) Chapter 26's dependency list (14, 18, 20, 22) does not include chapter 24: check at chapter 26. (y) Not checked on an image in 24.7 and 24.8: Vorlesungen I p. 34 (OCR), the count of zero for "Boltzmann" in Theory of Heat (OCR), 30 August 1873 (WEB).
- **Doubts.** Whether P2 p. 418 names Clausius in the passage or only in the sentence "wie Clausius zuerst nachwies" (the chapter copies the words); the formula of $dt_6$ (blurred glyph "5λ/2 − 1" on the scan); the title of P2 (read from the page image in 24.3; note 240-1 says so); the exact wording of (14) of P4 and of the footnote on p. 297 (read from the page image in 24.5 and 24.6); the "dafs" of the fragment (the print's spelling). **For the user (record only):** whether to give a plate of Maxwell's letter (Knott p. 214) or only the text; the date of the Catechism (F5, undecided).
