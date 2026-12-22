STATUS: COMPLETE
# Chapter 34 review A2, §§34.5 to 34.8 with Problems 34.5 to 34.8: 3 blocking, 14 non-blocking

**Verdict: 3 blocking items, 14 non-blocking items.** The counts, the law, the derivation of ε = hν, the constants and the atomic numbers agree with independent calculation. The blocking items are one gap with a false statement in the proof of (34.363) (A1), one sentence that reads as false because a letter changes its meaning (A2), and one false statement with missing premises in the proof of k = ωR (A3).

## 1. Scope

Read: `ch34/BRIEF.md`, the frame, `ep345.md` to `ep348.md` complete, and the Problems, Solutions and symbol tables of §§34.5 to 34.8 in `chapter34.md`. The body lines of the four section files stand unchanged in `chapter34.md` (line comparison; only the notes moved). Scripts in `~/AppData/Local/Temp/claude/s/ch34/rev-a2/` (`a2.py`); they do not import `code/ch34/`. I read and ran `code/ch34/ep347_constants.py` once, only to trace the last digit of run 8. Page images opened: Planck, *Verhandlungen*, pp. 242 and 243; Kurlbaum p. 749; Richarz p. 397. Figures viewed: 34.26, 34.28, 34.34, 34.36.

Not checked: all other page images and quotations; the values printed in the sources (table of the eight runs, resistances, Drude, Thomson, Meyer, the table of 1899); the history of §34.6 part 7 (Historians) and part 8; Boltzmann's Eq. (65) behind (34.422); Figures 34.24 and 34.31 as drawings; the Kangro note. These belong to reviewer B or were left out.

## 2. The points to decide

**§34.5.**
1. **Count of 100 elements among 10 resonators.** (34.241) is correct, with equality cases N = 1 (one complexion) and P = 0 (one complexion). C(109, 9) = 4,263,421,511,271. N^P = 10^100. The case of 3 and 4: 3 + 6 + 3 + 3 = 15.
2. **The formula and Stirling.** The bounds (34.248) are correct: the term i = N is the largest, and the deficit grows as ln N. The short form is 83.8 times the count; relative error of the logarithm 0.25 percent; g(10) = 3.351; 2.908, 3.344, 3.350. See B9 for one loose sentence in §34.6.
3. **Equal probability.** The text separates the definition (34.302) from the hypothesis and says that the print gives no proof. (34.254) holds at N = 2 (1/(P+1)) and at n = P; the limit (34.255) holds at x = 0. The tangent step of the maximum proof holds also at E_i = 0, since g is continuous and strictly concave there. N = 10, P = 100: Pr(0) = 9/109.
4. **Difference from 1877.** Total number against largest row: correct. ln M = 15.10, ln J = 29.08, ratio 0.52; 0.74 for 30 and 300; 6,292,069 rows. The bound (34.247) and the proof are correct. One difference is not stated (B4).
5. **Most probable distribution and all distributions.** Proved for the rows. Not proved for the divisions among frequencies, where the print states its theorem with the total number (B1).

**§34.6.**
1. **Entropy of one resonator.** (34.301) to (34.305), (34.309), the two limits and the numbers 0.9508, 0.582, 0.368, 0.0339, 0.0337 are correct.
2. **ε = hν.** The claim and its proof are correct under "ε depends on ν only". That premise is missing from the list of part 1 (B2).
3. **"The displacement law forces k."** True under the premises of the claim.
4. **"The step from c^-3 needs a function that can differ between media."** True. uc^3 = T^5 c^4 ψ(cT/ν)/ν^2 is free of c for one ψ only if ψ(z) ∝ z^-4. See B3 on the wording.
5. **Half an element.** Equal areas give equal energy intervals, so the mean in ring n is (n + 1/2)ε, and U gains ε/2 at every temperature. Correct. (34.310), the proof for whole numbers, (34.311) and 3c^3σU/4π²ν² are correct.

**§34.7.**
1. **Two constants.** (34.367) to (34.375) are correct; the integration by terms and the Parseval proof hold. With no rounding h = 6.54849·10^-27 and k = 1.345817·10^-16; with rounded steps 6.5495 and 1.3460.
2. **Root.** x = 4.965114; one maximum; the other root 2.821; factor 1.760.
3. **Kurlbaum and (34.363).** Run 8 reproduces (0.015683 against 0.01566). Units are consistent. The derivation of (34.363) is wrong as written (A1).
4. **Size of the errors.** Standard error 19 (0.65 percent) from the eight products of §33.6; 3.0 and 4.1 percent; 8.1 degrees; 4.95 and 5.6 percent; the factors 0.9340, 1.0444, 1.0596, 0.9748, 0.9883; 4.4 and 5.8 percent; 1912: 6.739 and 1.385. Last digits: B5, B6, B7, B8.

**§34.8.**
1. **Which rule joins the counts.** Planck's: one factor f for the gas, the resonators and both together. This book's: all pairs of complexions equally probable and the largest number taken. Both are labeled. The conclusion k = ωR is correct; see A3 for the second rule.
2. **Numbers.** 1/ω = 6.175·10^23; 6.174 and 6.173 from printed values; m_H = 1.64·10^-24; n_0 = 2.76·10^19; α = 2.02·10^-16; 9653 electromagnetic units; present values and percentages agree.
3. **Meyer.** 6.40·10^23 per gram; 1.29·10^24 per gram-molecule of H₂; 2.09 and 2.14 times; 109 percent. The reading "per milligram" rests on the quoted line, which I did not compare with the page.
4. **Drude, Richarz, Thomson.** n_0 α = 3p/2T: 5565 against 5575 (rounding). Richarz's page divides the charge of one kind by the number of molecules, as the text says. 4.68·10^-10. Thomson 39 and 35 percent. See B11.

**Problems and solutions 34.5 to 34.8.** Data complete; all values agree (34.5: (5 − n)/15, mean 4/3; 34.6; 34.7: 7.267, 1.2021, 1.385, 6.739, factor 1.029; 34.8: 1.295·10^-16, 6.418·10^23, 6.2 and 6.6 percent).

## 3. Blocking items

### A1. The strip does not fill the solid angle f/r1² (§34.7 part 2)

`ep347.md:50–59`; `chapter34.md:1661` and the display after it.

The text takes the diaphragm as a point source, says that the strip fills the solid angle f/r1², with r1 the distance to the corners, and derives M = s r1²/(f r2²). The premises give a solid angle of about f/e², not f/r1², and the emission toward a point of the strip carries the factor cos θ, which the step drops. Kurlbaum's p. 749 does this in two projections: the strip is carried from the center of the diaphragm onto the sphere through its four corners, and that patch is projected onto the plane of the diaphragm. The area F so obtained is exact for a point source. The text prints the formula with f, names F as "a projected area" without saying which, and then computes run 8 with F. For B₂ (3.533 cm, 3.196 cm, e = 18.94 cm) the exact F/f is 1.0052.

Replacement, from "Next, $s$ must be turned" to the end of the paragraph after (34.363):

> Next, $s$ must be turned into the emission of the source. Write $M$ for the energy that 1 cm² of a black surface sends into the half space each second. A black surface follows the cosine law of Lambert: into a small solid angle $d\Omega$ at the angle $\theta$ to its normal it sends the power $M\cos\theta\,d\Omega/\pi$ per unit area. Let the diaphragm, of radius $r_2$, be small against its distance from the strip, so that it acts as a point source of area $\pi r_2^2$. Then $s=Mr_2^2\int\cos\theta\,d\Omega$, the integral over the directions from the diaphragm to the strip. Draw the sphere about the center of the diaphragm that passes through the four corners of the strip, and let $r_1$ be its radius. Carry the strip onto this sphere along straight lines from the center, and project the patch so obtained onto the plane of the diaphragm. An element $r_1^2\,d\Omega$ of the sphere projects to $r_1^2\cos\theta\,d\Omega$. So the area of the projection is $F=r_1^2\int\cos\theta\,d\Omega$, and $s=Mr_2^2F/r_1^2$, or
>
> $$
> \begin{gathered}
> M=s\,\frac{r_1^2}{F\,r_2^2},\\
> r_1^2=e^2+\frac{a^2}{4}+\frac{b^2}{4},
> \end{gathered}\tag{34.363}
> $$
>
> with $e$ the distance of the strip from the diaphragm and $a$, $b$ the sides of the strip. The print states the ratio $f:\pi r_1^2$, with $f=ab$, first, and then says that strictly $F$ must stand for $f$; for its data $F$ is 1/2 percent larger.[^347-5] For a strip that faces the diaphragm, $F=f\,[1+(a^2+b^2)/12e^2]$ to the first order in $(a^2+b^2)/e^2$, which is $1.0053\,f$ for the second bolometer (this book's estimate). The derivation above is this book's, in modern form.

### A2. "w_j = w_0 x^j" uses another x (§34.5 part 8)

`ep345.md:280`; `chapter34.md:1315`.

The paragraph sets x = P/N, the mean number of elements, and x = 10. The sentence then says that the limit is "the form w_j = w_0 x^j that Boltzmann's most probable row takes (§28.5)". In §28.5 x is the ratio w_1/w_0. With this section's x the row would rise by the factor 10 at each step; the ratio is x/(1+x).

Replacement:

> This is the form $w_j=w_0q^j$ that Boltzmann's most probable row takes (§28.5, where the ratio $q$ is written $x$), here with $q=x/(1+x)$, and it comes out with no search for a largest row.

Also enter $q$ (the ratio $x/(1+x)$) in the §34.5 row of the symbol table (`END-MATTER.md`).

### A3. The number of pairs is not 𝔓0 ℜ0, and two premises are missing (§34.8 part 4)

`ep348.md:89–92`; `chapter34.md:2018–2021`.

𝔓0 is defined in part 2 as the number of complexions of the most probable distribution of velocities, and ℜ0 in §34.5 as the number for the best division among the frequencies. Premise 2 says that all pairs are equally probable and that "the number of pairs for one division of the energy is then" 𝔓0(E_g) ℜ0(E_r). That number is the product of the two totals; 𝔓0 ℜ0 is only its largest part. For the velocities the gap is that between the largest row and all rows (the kind of gap of §34.5 part 4: 6 against 15). For the resonators it is that between the largest division among the frequencies and all divisions (B1). The proof also uses (34.251) and premise 4, which hold for large numbers and a continuous energy. The list does not say so. The conclusion stands.

Replacement for premise 2:

> 2. A complexion of the whole is a pair, one complexion of the velocities and one of the resonators. All pairs that belong to the energy $E$ are equally probable. The numbers of atoms and of resonators of each frequency are large, and the energies are treated as continuous variables. Then the logarithm of the number of pairs for one division of the energy is, to leading order, $\ln\mathfrak P_0(E_g)+\ln\mathfrak R_0(E_r)$: for the gas the largest distribution of the velocities stands for all of them, as the largest row does in §34.5; for the resonators this is the leading form (34.249), and among the frequencies the largest division stands for all of them.

## 4. Non-blocking items

**B1. Largest division against total number (§34.5 parts 6 and 9).** `ep345.md:293`; `chapter34.md:1328`. Part 6 takes the entropy as k ln ℜ0, the largest division. Part 9 quotes the theorem of p. 242 with "the total number" of complexions (the page has "Gesamtzahl"). A reader can take this as the sum over all divisions, and the text does not connect the two. Add at the end of the first paragraph of part 9: "The total number is the sum over all divisions, and part 6 keeps the largest term. This book's remark: with a fixed number $m$ of classes, each with a number of elements proportional to $N$, the number of divisions grows at most as $N^{m-1}$. So the logarithm of the total exceeds $\ln\mathfrak R_0$ by at most a multiple of $\ln N$, and per resonator the two agree in the limit."

**B2. §34.6 premises.** `ep346.md:32` and `:108`; `chapter34.md:1384`, `:1465`. (a) In (iii), after "equal elements $\varepsilon$" add ", of a size that depends on the frequency only". The premise matters: an element ε = ν q(U/ν) with any suitable function q also gives an entropy in U/ν. (b) "Turned round, $T=\nu\times$ a function of $U/\nu$" needs F strictly monotone, which is stated only in the next paragraph. Write: "Turned round, where $F$ rises strictly, ...".

**B3. §34.6 part 4.** `ep346.md:106`; `chapter34.md:1463`. "and that is no law of black radiation" can be read against (34.1), where u_λ ∝ Tλ^-4 is the long-wave limit. Replace with: "and that is the long-wave limit (34.1), not the law at all wavelengths".

**B4. §34.5 part 4.** `ep345.md:116`; `chapter34.md:1141`. One difference from 1877 is missing. Add after "The use differs.": "Boltzmann's unit of energy is an aid to the count, and at the end it is made to tend to zero (§28.5); Planck's element keeps a finite size."

**B5. (34.371) and the table of §34.7.** `ep347.md:163`, `:226`; `chapter34.md:1779`, `:1842`. 4·7.31·10^5 / (3·10^10·(373^4 − 273^4)) = 7.0616·10^-15, which rounds to 7.062. The print has 7,061. Write 7.062 in both places and add after the display: "(the print has 7,061, the same value cut after the third decimal)".

**B6. Table of §34.7 part 8.** `ep347.md:251`; `chapter34.md:1872`. σ(373^4 − 273^4) with the present σ is 0.078264 watt/cm². Write 0.07826, not 0.07827. The percent and the factors are right.

**B7. "0.45 percent" (§34.7 parts 3 and 10).** `ep347.md:112`, `:292`; `chapter34.md:1728`, `:1913`. 0,0731 is smaller than 0.07343 by 0.45 percent and than 0.07346 by 0.49 percent; the factor 0.9951 in part 10 is the latter. Part 3: "smaller than these by 0.45 and 0.49 percent". Part 10: "the discrepancy of 0.49 percent".

**B8. h/b (§34.7 part 10).** `ep347.md:282`; `chapter34.md:1903`. 0.9509 and the factor 1.0400 hold with a = 14455·10^-4/c = 4.81833·10^-11 and the b computed from the inputs. The printed a = 0.4818·10^-10 and b = 6.885·10^-27, both given just above, give 1.0403 and 0.9511. Add after (34.378): "Here $a$ is computed from 14455; the rounded values printed in 1899 give 0.9511."

**B9. §34.6 part 2.** `ep346.md:56`; `chapter34.md:1408`. N!/N^N is e^-N times about √(2πN), so "leaves out a factor close to e^-N" is loose, and the root does not cancel. Write: "The formula $N!=N^N$ leaves out the factor $e^{-N}$ and a factor that grows only as $\sqrt N$. The powers of $e$ cancel between numerator and denominator."

**B10. §34.5 Consequence.** `ep345.md:309`; `chapter34.md:1344`. "four premises" is followed by a list that counts (33.421) as the fourth and leaves out (iv). Write: "The law (34.242) follows from it with the four premises of part 1 and the relation (33.421). The print states the two premises on probability as its underlying theorem, lays down $\varepsilon=h\nu$ as a rule, and takes (33.421) from a theory in which the energy of a resonator varies continuously."

**B11. α/e (§34.8 part 7).** `ep348.md:184`; `chapter34.md:2133`. The two printed figures do not fit each other. 4.31·10^-7 (from the rounded α and e) is 2.5 percent below 4.42·10^-7; the stated 2.6 percent belongs to 4.304·10^-7, which (34.431) gives. Write 4.30.

**B12. Figure 34.36 and §34.8 part 5.** `chapter34.md:2054`. The figure shows "charge of a gram-ion, 9654 emu" as an input. The text says that the print gives no value. Add to the caption: "The value 9654 is this book's assumption; the print does not give it."

**B13. Figure 34.28.** `chapter34.md:1444`. The curves are S of one resonator. The caption cites (34.304), which is S_N. Write "(34.301)".

**B14. §34.8 part 4, premise 1.** `ep348.md:89`; `chapter34.md:2018`. The vessel holds radiation too, and its energy is left out of E without a word. Add at the end of premise 1: "The energy of the radiation in the vessel is held apart."
