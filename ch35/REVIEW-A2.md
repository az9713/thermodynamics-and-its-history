STATUS: COMPLETE

# Chapter 35 review A2, sections 35.6 to 35.9 with Problems 35.6 to 35.9: 5 blocking, 13 non-blocking

**Verdict: 5 blocking items, 13 non-blocking items.** The numbered displays of the four sections agree with independent derivation, apart from the unstated premises below. The numbers agree with recomputation, apart from B1 (fourth digit). The blocking items are two false statements in §35.7 (A1, A2), one missing premise in §35.7 (A3), one false statement in §35.8 (A4) and one missing condition in Problem 35.8 (A5).

## 1. Scope

Text: `ch35/ep356.md` to `ep359.md`, the same sections in `ch35/chapter35.md`, their symbol tables, Problems and Solutions 35.6 to 35.9, the captions, `FIGURES.md`, and the code of `two_chains` and `size_of_space`. Cited results read: (28.9) to (28.11), (28.421) to (28.428) with the two oscillators, (27.361) to (27.364), (35.181), §34.8 on Meyer's number. Scan pages read: 1902 pp. 423, 427, 430; 1903 pp. 178, 184, 185; 1904 pp. 356, 357, 358. My numbers: `~/AppData/Local/Temp/claude/s/ch35/rev-a2/n.py`. It does not import `code/ch35`.

Not checked: Gibbs's page images and Gibbs's equation numbers; quotations other than those on the pages listed; 1902 pp. 431 to 432; 1903 pp. 170 to 174 and 179 to 182; 1904 pp. 354, 355, 359 to 362; the papers of Hertz and the note of 1910; dates and lives; image rights.

Each item gives the line in the section file and the line in `chapter35.md`. The chapter file was rebuilt while the review ran; the lines are those of the file with 2,454 lines, SHA-256 `fcda7342c624b5521dfda273a7ee33bd7c7a8021b5fb6473997e043772981892`. The body paragraphs of `ep356.md` to `ep359.md` all occur in that file.

How the displays were checked: derived by hand. `n.py` recomputes numbers only. `checks.py` in the same folder tests the Hamilton equations of B2 and the identity (35.432) numerically, and searches the four sections for working names and non-US spelling: none found (the one hit, "too brief", is ordinary English).

## 2. The points to decide

- **§35.6.** The factor 1/N!, (35.301) to (35.311), the mixing of equal and unequal gases, the bounds (35.309) and (35.310) from (28.10), and the numbers 13.863, 1.736, 1386.3, 4.026, 8.35e23, 27.95 are correct. Equality in (35.309) is not claimed. See B12.
- **Stirling.** (35.310) uses (28.10) correctly. (35.433) and (35.484) are correct; (35.484) has an error term 1/(6n) (checked at n = 10, 100, 1000, 10000). See B13.
- **§35.7.** Bath, temperature, equipartition, (35.376) to (35.381) are correct. The second law there is only the complete differential, as the text says. See A1 to A3.
- **§35.8.** The theorem on closed orbits and the examples (35.424), (35.425), (35.432) are correct. In (35.431) the product volume need not be assumed (B2). The modern inequality (35.440) is correct (A4, B3, B4).
- **Paper of 1902, assumed and derived.** Assumed: Hamilton's equations, stationarity, no other constant of motion, approach to the uniform shell, weak coupling, a large bath, the temperature scale, time average equal to ensemble mean. Derived: (35.361), h>0 for n>2, equal shares, dQ/T a complete differential, the entropy. The text keeps these apart (but see A1). "Fourth gap" names two statements (`ep357.md:180` and `:196`; the second is the modern form of the first); no item.
- **Paper of 1903, time means and B1.** The passage on time means states that B1 does not give equal τ/T for all systems; correct. (35.424) satisfies B1 among continuous functions and has no positive smooth stationary density; correct.
- **Equality cases.** Only (35.434) states one, and it is correct. (35.309), (35.440) and (35.441) state none.
- **Printed slips confirmed on the scans.** p. 427: the exponent lacks 1/2 (it would give 1/(8h)). p. 178: 1/(4h) without the factor 3. p. 358: the factor 1/2, the minus signs and 4κT₀. p. 430: the prime. p. 423: the unprimed first variable, and the inequality needs α>1.
- **§35.9.** S = 2κ log ω, the second law from the premise, (35.493), 0,42, 0,293, 1.43, 0.90 at q = 0.1, 0.33 and 0.42 are correct, and 1/T holds for each q. κ from Meyer: the text says per milligram of hydrogen and twice the number per gram-molecule, in agreement with §34.8.

## 3. Blocking items

### A1. The thin shell is never ergodic (§35.7)

`ep357.md:52`; `chapter35.md:1335`.

The paragraph moves (28.427) to the thin shell ("The same holds on the thin shell") and then says: "Einstein's assumption is the ergodic property, and uniqueness follows from (28.427)." The equivalence of (28.427) does hold for the shell measure. The last statement is false there. On a shell of finite width the energy is constant along each path and is not constant on the shell. So the motion is never ergodic there, each function of the energy is a stationary density, and Einstein's assumption, which permits functions of E, is not ergodicity of the shell. The constant is never the only stationary density.

Replace the text from "The same holds on the thin shell" to "and uniqueness follows from (28.427)." with:

> The thin shell of the paper is a stack of such surfaces. On it the energy is constant along each path and is not constant on the shell, so the shell as a whole is not ergodic, and each function of the energy is a stationary density. If the motion is ergodic on each surface of the shell, a stationary density depends on the energy alone, and on a thin shell the paper treats such a function as constant. So everything turns on the word “function”. If it includes every measurable function, for instance the function that is 1 on an invariant set and 0 outside it, then Einstein's assumption is the ergodic property of the surfaces of the shell, apart from surfaces that together have no volume, and the result just stated follows from (28.427).

### A2. The kinetic energy of two oscillators (§35.7)

`ep357.md:56`; `chapter35.md:1339`.

"the average of the kinetic energy along one motion then differs from its average over the whole shell". False for the kinetic energy of the system. For two harmonic oscillators both averages are E/2. §28.8 states the difference for the kinetic energy of one oscillator: E_i/2 along the motion, E/4 over the shell. The next sentence ("what (28.426) to (28.428) require") is also wrong: (28.428) is a formula for an error.

Replace the second and third sentences of the paragraph with:

> Two uncoupled harmonic oscillators keep their two energies separately, and the average of the kinetic energy of one of them along one motion is half its own energy, which in general differs from its average over the whole shell, a quarter of the total energy (§28.8). The equality of the two averages is the subject of (28.427), and it concerns one system over a long time.

### A3. The maximum is assumed to lie inside the range (§35.7)

`ep357.md:133`; `chapter35.md:1416`.

"Its largest value is where the derivative ... vanishes". The premise is missing, and without it the sentence is false. If part 1 has two squares, ω₁ is constant, the density is proportional to (1−u)^(a₂−1), and for a₂>1 its largest value is at E₁=0, where the derivative is not zero.

Replace "Its largest value is where the derivative of $\ln\omega_1(E_1)+\ln\omega_2(E-E_1)$ vanishes, that is, where" with:

> Suppose that $\omega_1$ and $\omega_2$ have derivatives and that the largest value of this density lies inside the range of $E_1$, not at an end. Then at the largest value the derivative of $\ln\omega_1(E_1)+\ln\omega_2(E-E_1)$ vanishes, that is,

### A4. "At that time, and not at others" (§35.8)

`ep358.md:225`; `chapter35.md:1751`.

"at that time, and not at others, the entropies of the parts add to the entropy of the whole." False in general: parts without interaction stay independent, and their entropies add at each time. Also, (35.440) holds for t before 0 as well as after, so it gives no direction from one time to another. The text says this for (35.439) and not here.

Replace the first two sentences of the paragraph ("Nothing is assumed ... to the entropy of the whole.") with:

> Apart from the preservation of $dp_1\,dp_2$, nothing is assumed about the interaction, and nothing about mixing or about the state at time $t$. The premise that singles out one time is the independence of the parts at time 0. At that time the entropies of the parts add to the entropy of the whole, and at each other time, later or earlier, their sum is not smaller than at time 0. The inequality does not compare two later times with each other.

### A5. Problem 35.8 lacks "does not depend on the time"

`END-MATTER.md:161` and `:190`; `chapter35.md:2149` (solution `:2178`).

The definition "the number of systems in each region that moves with them stays the same" holds for each density that is carried by the motion, also one that changes with time. It does not give (35.422). Then part (b) is false: $D(x,t)=e^{t}e^{-x^2e^{2t}}$ keeps the number in each moving region, and it is continuous, positive and finite at x=0. The solution uses a time-independent D.

Replace the second sentence of the problem with:

> A density $D$ that does not depend on the time is preserved if the number of systems in each region that moves with them stays the same, which gives (35.422) for a smooth density.

## 4. Non-blocking items

### B1. Which κ gives 0.4190 (§35.9)

`ep359.md:139`; `chapter35.md:1921`. The printed κ = 6,5·10⁻¹⁷ with the printed c gives 0.4192. The value 0.4190 belongs to 6.49·10⁻¹⁷. No conclusion changes. Replace the sentence with:

> With the printed $c$, the constant is 0.4192 for the printed $\kappa$ and 0.4190 for the recomputed $\kappa=6.49\times10^{-17}$.

### B2. The coupling in (35.431) can be half constructed (§35.8)

`ep358.md:134`; `chapter35.md:1650`. With $\pi_1=\int_0^{p_1}e^{-\lambda s^2/2}ds$ and $\pi_2=p_2$, each pair obeys Hamilton's equations with Hamiltonian E. So a small term in the Hamiltonian preserves the product volume. Only "no other constant" needs to be assumed. The canonical density also needs β>0 and β+λ>0. Replace "Now let a system consist of ... with $\beta=2h$, describes it." with:

> In the variables $\pi_1=\int_0^{p_1}e^{-\lambda s^2/2}\,ds$ and $\pi_2=p_2$ each pair obeys Hamilton's equations with the Hamiltonian $E$. Now let a system consist of a large number $n$ of such pairs, coupled by a very small term in this Hamiltonian. The preserved volume is then the product of those of the pairs. Assume that only the total energy $E$ is kept; this is not proved here. The coupling energy is neglected. The energy is then sharp, and the canonical distribution in the preserved volume, $\propto e^{-\beta E-\lambda\sum p_1^2/2}$ with $\beta=2h$, $\beta>0$ and $\beta+\lambda>0$, describes it.

The rest of the paragraph stays.

### B3. The cycle needs preserved volume (§35.8)

`ep358.md:225`; `chapter35.md:1751`. (35.431) shows that the premise can fail for the general equations of this section, and the paragraph does not repeat it. Replace "if a system starts in the canonical density $\rho_h$ and its parameters run through a cycle, then" with:

> if a system starts in the canonical density $\rho_h$, its parameters run through a cycle, and the motion preserves the volume $dp$ at each value of the parameters, then

### B4. Premises of (35.440)

`ep358.md:208`; `chapter35.md:1734`. The existence of $h_i'$ is not stated. Replace "let $h_i'$ be the value for which the canonical density of part $i$ has the mean energy that part $i$ has at $t$." with:

> assume that there is a value $h_i'$ for which the canonical density of part $i$ has the mean energy that part $i$ has at $t$, and that the entropies used are finite.

### B5. The theorem and the machine (§35.9)

`ep359.md:76`; `chapter35.md:1843`. The theorem needs a map of one shell onto itself. The reservoirs act through a machine, and this premise is not stated. After "by narrow intervals of the energies of the reservoirs." add:

> To apply the theorem to the cycle, assume also that the change from before the cycle to after it is a map, which keeps volume, of the shell of fixed total energy of the reservoirs onto itself. The variables of the machine are left out by this assumption.

### B6. Two temperatures among reservoirs in one surrounding (§35.9)

`ep359.md:68`; `chapter35.md:1835`. The step uses reservoirs at T and T_h after the text has put all of them in surroundings at T₀. Replace "Work from one reservoir follows with one more step (this book's):" with:

> Work from one reservoir follows with one more step (this book's). The law (35.486) holds for each choice of the energies, so two reservoirs may have different temperatures at the start of the cycle:

### B7. Premises of (35.492) (§35.9)

`ep359.md:104`; `chapter35.md:1881`. Before "Differentiate with respect to $T$." add:

> Assume that the integrals converge for $T$ in an interval and may be differentiated under the integral.

### B8. Problem 35.7 does not say which mean

`END-MATTER.md:159`; `chapter35.md:2147`. Replace "Compare this with the mean energy of one square." with:

> Compare this with the mean energy of one square when the large system alone has the energy $x$ and its shell is weighted uniformly.

### B9. A sentence that cannot be parsed (§35.8)

`ep358.md:61`; `chapter35.md:1577`. Replace "What B3 does not state is more than its sentence on small regions: that the limit goes ... The theorem asks for that." with:

> The theorem asks for more than B3 states: that the limit go to zero in proportion to the volume of the region, with a factor that is positive and smooth.

### B10. L and its mean (§35.7)

`ep357.md:176`; `chapter35.md:1459`. (35.375) gives $\bar L$, not $L$. The print (p. 430) has L. Replace "With $T=1/(4\kappa h)=L/(n\kappa)$, from (35.375)," with:

> With $T=1/(4\kappa h)=\bar L/(n\kappa)$, from (35.375) (the print writes $L$ for this mean),

### B11. Symbol tables

`chapter35.md:2086` (§35.7) and `:2096` (§35.8); in `END-MATTER.md` lines 98 and 108. $a$ is also the external parameters of (35.380), and in (35.431) $n$ is the number of pairs. Replacement entries: "$a=n/2-1$; in subsection 10 also the external parameters; ..." and "Any variables of state (not momenta); their rates of change; their number. In (35.431), $n$ is the number of pairs."

### B12. Two small premises (§35.6)

`ep356.md:29`; `chapter35.md:1130`. Replace "the converse cannot happen, since a sum of densities at rest is at rest." with:

> the converse cannot happen: the equations treat like particles alike, so each exchanged copy of a density at rest is at rest, and a sum of densities at rest is at rest.

`ep356.md:64`; `chapter35.md:1170`. The vessels are not said to be equal. Replace "for one system of twice the size" with:

> for one system made of the two vessels

### B13. Which Stirling formula

`ep358.md:156`; `chapter35.md:1672`. Replace "The second form holds for large $N_i$ by Stirling's formula." with:

> The second form holds for large $N_i$ by Stirling's formula (28.11), with terms of the order of $\log N_i$ for each cell dropped.

`ep359.md:37`; `chapter35.md:1804`. Replace "and Stirling's formula gives" with:

> and Stirling's formula (§28.1; for odd $n$ as in §35.3) gives

## 5. Data of the problems

35.6 and 35.9 give all data that their solutions use. 35.7 needs B8. 35.8 needs A5. The four solutions are otherwise complete, and their numbers agree (13.863, 1.736, 1.724, 1.748, 1.002, 0.419, 0.90).
