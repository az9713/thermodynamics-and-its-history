STATUS: COMPLETE
Verdict: 5 blocking items, 21 non-blocking items. Scope: §§33.6 to 33.9, Problems and Solutions 33.6 to 33.9, their symbol tables.

# Chapter 33 review A2 (proofs and numbers)

"Sec" is the line in the section file. "Ch" is the line in `chapter33.md`. The §§33.6 to 33.9 text of `chapter33.md` agrees with the section files line for line (links and figures stripped).

## 1. Blocking

### B1. §33.9 part 2: the angle ω is defined 90 degrees off (Sec ep339.md 39; Ch 1956; symbol table Ch 2255)

Wrong: "ω the angle between the polarization of 𝔎 and the plane through ray and axis". A reader takes polarization as the direction of the electric field. Then at ω = 0 the field of 𝔎 lies in the plane of ray and axis, so 𝔎 drives the resonator. (33.482) says that at ω = 0 the ray 𝔎 passes unchanged (𝔎'' = 𝔎) and 𝔎' drives it.

Evidence: (33.482) holds if ω is the angle between the electric field of 𝔎 and the normal of that plane. The print says "Winkel zwischen der Polarisationsebene von 𝔎 und der durch den Strahl und die Resonatoraxe gehenden Ebene" (read in the machine text of the scan, p. 727). The next sentence there says that the plane of polarization of 𝔎'', the ray that passes by, goes through the axis of the resonator. The plane of polarization of that usage stands at right angles to the electric field.

Replacement (section and chapter): "With $\theta$ the angle between ray and resonator, and $\omega$ the angle between the electric field of the ray $\mathfrak K$ and the normal of the plane through ray and axis,[^339-6]"
Add to note 339-6: "The paper names the angle between the plane of polarization of $\mathfrak K$ and that plane; the plane of polarization of that usage stands at right angles to the electric field."
Symbol table: replace "angle of its polarization" by "angle between its electric field and the normal of the plane through ray and axis".

### B2. §33.9 part 7: the counterexample is excluded by the finite total energy (Sec ep339.md 173; Ch 2095)

Wrong: "The premise is what excludes it." With Φ = γ/U², S = (5γ/3) ln U plus a linear term, so U = 5γ/(3(1/T + κ)); for κ = 0, U = 5γT/3 and u_ν grows as ν²T. With the displacement law every κ leaves the total energy divergent. So (33.121) excludes this function without the premise. Part 8 of the same section demands a finite total energy.

Replacement for the two sentences: "So there is a function that obeys the second law and not the premise. It does not pass every test of part 8: its spectrum has an infinite total energy, against (33.121). A function that passes those tests and still fails the premise is the entropy of the spectrum (33.181) with $g(x)=x^{-1/2}e^{-ax}$, $a>0$. Here $g'<0$ and $\int_0^\infty x^3g\,dx$ is finite. By part 8 (ii) the entropy is concave, and by part 4 it satisfies the second law. With $y=\nu/T$ one finds $\Phi=3/[5\nu U(a+\frac{1}{2y})]$. The product $U\Phi$ changes with $U$, so (33.490) fails. The premise excludes a function that the second law, the displacement law and a finite total energy allow."

(Derivation: U = νG(y), G = c³g/8π, S'' = 1/(ν²G'(y)), G'/G = -(a + 1/(2y)).) The numbers of part 7 and Problem 33.9 stay correct.

### B3. §33.6 part 3: the fitted exponent 3.93 depends on the weighting (Sec ep336.md 67; Ch 1144)

Wrong: "A least-squares fit of all thirteen printed deflections by this book gives 3.93." A least-squares fit of the deflections gives 4.02, on the other side of 4. A fit of the logarithms (or of the relative residuals) gives 3.93.

Replacement: "A least-squares fit by this book of the logarithms of all thirteen printed deflections gives 3.93; a fit of the deflections themselves, in which the hottest runs weigh most, gives 4.02."

### B4. §33.6 part 7: the table of lg J does not have four temperatures at six wavelengths (Sec ep336.md 162; Ch 1254)

Wrong: "The logarithms lg J are given at 373, 462.4, 577.1 and 723 degrees for six wavelengths". Page image of Paschen 1899, p. 416: 2.280 μ has no value at 373 degrees; 1.887 μ has values at 577.1 and 723 only.

Replacement: "The logarithms $\lg J$ are given for six wavelengths: at 373, 462.4, 577.1 and 723 degrees for the four longest, at the last three temperatures for 2.280 μ, and at the last two for 1.887 μ, where two points cannot test a straight line."

The fitted constants, the standard errors 22 to 84 and the printed c₂ values agree with my fit of the page.

### B5. §33.6 part 1 contradicts part 2 on the shape of the vessels (Sec ep336.md 33; Ch 1095)

Wrong: "The sphere and the numbers are this book's; the vessels of 1897 had other shapes." Part 2 says that one vessel of 1897 was a hollow copper sphere. Lummer and Pringsheim 1897, p. 400, confirms it: "kupfernen Hohlkugel B", with a neck.

Replacement: "The sphere with a flat opening and the numbers are this book's; of the vessels of 1897, one was a hollow copper sphere with a neck, and the correction was not computed for it."

## 2. Non-blocking

### §33.6

**N1. Printed numbers that do not recompute** (rule 9).
- November table, row 1646 (Sec 179; Ch 1276): B printed 2246; E_m T⁻⁵ = 2240. The page image of p. 218 confirms 2246. T_B = 1653.5 fits 2240. The printed mean 2188 follows from 2246 (with 2240 it would be 2187), so this is a slip in the authors' calculation and not a misprint of one figure. Add after the table: "In the first row $E_mT^{-5}$ is $2240\cdot10^{-17}$ against the printed 2246; the printed $T_B$ agrees with 2240."
- February table, row 1087 (Sec 100; Ch 1187): B printed 5227; recomputed 5239. Add: "For 1087 degrees $E_mT^{-5}$ is 5239 against the printed 5227; the mean of the recomputed values is 5348." The page was not opened.
- Table of 1897 (Sec 49; Ch 1126): the column "computed" is not exactly 116 (T⁴ − 290⁴). With 116 the rows at 799, 877, 1106, 1522 and 1561 give 4646, 6780, 17275, 62165, 68794 against 4660, 6810, 17200, 62400, 69100. With the unrounded mean 116.46 they give 4664, 6807, 17344, 62411, 69067. Replacement for "the computed column is": "the computed column, as printed, agrees within 0.5 percent with".

**N2. "November, round" and "37 percent"** (Sec 196 to 225; Ch 1298 to 1327). The values 13500 and 16500 are series I again, in round form (part 8). Only 18500 (series III, another radiator) is new. The 37 percent joins two series. Replace "and the round values of November by 37 percent" by "The round values of November are those of series I again, and about 18500 at 8.3 μ from series III, with another radiator." Label the column "November, round (series I; 8.3 μ: series III)".

**N3. The ratios** (Sec 160; Ch 1252). At 836.5 degrees the values are 1.63, 1.11, 1.005, 0.99, 0.87. "Values near 1 in between" hides 1.11. 4.96 μ lies on the falling branch there, so the point is not only "3 points beyond". Replacement: "At 836.5 degrees the ratio of the two is 1.63 at 1.21 μ, 1.11 at 1.96 μ and 0.87 at 4.96 μ; at 1416 degrees it is 1.14 at 1.21 μ and 1.07 at 4.96 μ. The paper says that deviations above 10 percent occur only at the extreme end of the rising branch; the value 0.87, on the falling branch, does not fit that statement."

**N4. 16 and 28 percent** (Sec 245; Ch 1347). The arithmetic is right. (33.312) is local, and 16510 is a slope over 836.5 to 1416 degrees, set here at 1100. Replace "stray light would have to make up" by "stray light would have to make up, as an estimate with the fitted slope taken as the local value at 1100 degrees,".

**N5. The list of errors reads as complete** (Sec 247; Ch 1349). A receiver whose deflection is not proportional to the power is also outside the three cases. Replace "One source of error remains outside these three:" by "Other errors lie outside these three cases, among them a deflection that is not proportional to the power, and".

**N6. α other than 5** (Sec 87; Ch 1174). The text does not say that the formula with α ≠ 5 violates (33.181). Add after (33.307): "With $\alpha\ne5$ this formula does not have the form (33.181); a radiator that follows it is not black, if (33.181) holds."

### §33.7

**N7. Corollary, domain** (Sec 72; Ch 1449). The proof holds on any interval of time, but the text does not say which times the reversed solution has. Add before the corollary: "A solution on an interval of time has its reverse on the mirrored interval."

**N8. Side condition** (Sec 96; Ch 1473). The condition concerns the intensity, hence the field; the text shows only that the function F is finite if f has one continuous derivative. Replacement for "It is finite and continuous if f has a continuous derivative.": "It has the form of a primary wave with $\varphi(t)=-g(t)$, so by (33.367) (part 5) its field at the center is $-4g'''(t)/3c^3$, beside that of $F^p$. Function and field stay finite and continuous if $f$ has a continuous third derivative."

**N9. "The condition of finiteness forces g = 0"** (Sec 88; Ch 1465) stands as a fact, and part 3 then shows that it does not follow. The missing premise is Planck's assignment of the incoming wave to the exciting wave (machine text of p. 717). Replacement: "Planck assigned the incoming wave $g$ to the exciting wave, which must be finite, and concluded that $g=0$; Planck called this statement in a certain sense the core of the theory."

**N10. "Receives a stronger one"** (Sec 96; Ch 1473) holds only where the forward resonator loses energy; part 8 shows equal means in a steady state. Replacement: "the resonator sends out a wave and takes energy from the exciting wave; where it lost energy in the forward motion, it gains in the reversed one."

**N11. "It is tuned in the sense of the definition"** (Sec 241; Ch 1628). The text does not test the equations (69). Replacement: "The reversed wave is therefore not natural radiation in the sense of the model of §33.8; this book has not tested it against the equations (69) of the paper."

**N12. "This is why the new theorem..."** (Sec 241; Ch 1628). No document gives this reason. Replacement: "This agrees with the new theorem of the paper, which speaks of radiation of variable intensity:"

**N13. Return theorem** (Sec 205 and 207; Ch 1587, 1589). "Less than ε²/8 of the energy" reads as a fraction; write "so that $\sum_{k>N}|z_k(0)|^2<\varepsilon^2/8$". The count M^N bounds the wait from above and cannot show that it is large; replace "shows how large the wait may become" by "gives only an upper bound for the wait, which grows exponentially with the number N of modes kept".

**N14. "Which by (33.367) means φ_u(t) = −φ(−t)"** (Sec 152; Ch 1529). (33.367) gives this up to a polynomial of second degree. Replace "which by (33.367) means" by "which by (33.367) holds for".

### §33.8

**N15. White noise** (Sec 123; Ch 1764). A field that is white only near ν does not have independent values at all times. Replacement for the first sentence of the premises: "Replace the field $Z$ by white noise whose intensity is that of $Z$ near the frequency $\nu$ of the resonator; this is an idealization for a spectrum that is flat over a band much wider than $\sigma\nu$."

**N16. Model premise and flat spectrum** (Sec 77 and 111; Ch 1718, 1752). A flat spectrum on (0, ∞) has no finite integral. The proofs use only a bounded S_E. Delete "has a finite integral, " from the model.

**N17. "Higher by 2.6 parts in 10,000"** (Sec 221; Ch 1877): 6.88674/6.885 gives 2.5.

**N18. Two small premises.** (a) (33.431) (Sec 151; Ch 1797) also needs that the exchanged energy stays evenly spread over Δν; add "and the exchanged energy is spread evenly over the band". (b) "From the two follow ... two universal constants" (Sec 241; Ch 1902): the constants are put into the definition. Replace by "From the two follow Wien's distribution law and the fourth power with the right relation between energy and entropy; two measurements fix the two universal constants."

### §33.9

**N19. Theorem of part 4** (Sec 103; Ch 2020). The integrals in (33.488) and (33.489) must exist; a concave S can tend to −∞ at zero energy, as ln U does. Add to the premises: "let the intensities in all directions lie between two positive bounds".

**N20. "A term of the first degree in x"** (Sec 165 and 141; Ch 2087 and 2063): write "a term $\alpha x+\beta$ with constants $\alpha$, $\beta$". Also, "One premise is needed: Φ is continuous" repeats the smoothness premise of part 2; write "The proof uses that Φ is continuous, which the premise of smoothness gives."

**N21. Symbol table of §33.8** (Ch 2248 block). Z stands twice, the second time as "a push"; the push is ∫Z dt. Replace the row "Z, Δ, t" by "$\int Z\,dt$, $\Delta$: a push of the field and the change of velocity that it makes."

## 3. The points to decide

- **§33.6 fits and drift.** (33.301) to (33.309) are right. The maxima, means, c = αA, C = 1569·10¹¹, the February ratios, the November mean and spread, the 22 and 19 percent, the overlap ranges and the Paschen fit recompute, apart from the items above.
- **Three cases (33.310) to (33.312).** The algebra is right. The premises are stated: k depends on λ only; all wavelengths are read at the same temperatures; s ≥ 0 grows as T^m. Shares 16.4 and 28.5 percent (N4).
- **§33.7.** (33.361) to (33.372), the reversal, uniqueness, the corollary (N7), the expansion at the center, the self-force 2f'''/3c³, (33.369) and the return theorem check. Natural radiation is stated as an assumption on the wave; irreversibility enters through it, and the text says so.
- **§33.8.** The response function, both integrals of the lemma, the limit σ → 0, the balance (33.429), (33.431) to (33.437), b = 6.773, 6.887 and 7.890·10⁻²⁷, the 1.1, 3.9 and 0.4 percent and the four natural units check.
- **§33.9.** The factor 3/5 is right: the solid-angle integrals are 8π/3 and 32π/15. The inequality of part 4 holds at each of its three uses of concavity and at the tangent step. Differentiability of S is used once, in the tangent step at U; the domain U, K, K' > 0 keeps every argument of S positive. For strictly concave S, equality holds if and only if, wherever sin θ ≠ 0, z = U and x = x' or sin 2ω = 0; the text claims only ≥, so this is not an error. (33.490), its solution for continuous Φ, (33.491) to (33.493) and both directions of the part 8 theorem check. The counterexample: B2.
- **Problems 33.6 to 33.9** have the data that the solutions use, and the solutions are right and complete.
- **Symbol tables** of §§33.6 to 33.9: no error found apart from B1. Figures drift-of-c, reversed-wave and entropy-slope agree with the numbers and formulas.

## 4. Not checked

Quotations, translations, dates from the documents, image captions of page scans, the printed values of Tables II and IV of February 1899, the November isochromate values, Paschen's table of the four bolometers, and the source sentences behind N1 (February). The scripts of the chapter were not run or imported. The day counts were checked by arithmetic only. The displays of §§33.7 to 33.9 were derived by hand; my script covers the numbers of §33.6 and the constants and units of §33.8.
