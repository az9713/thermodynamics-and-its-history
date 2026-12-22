# Chapter 35 plan. Statistical mechanics

Stage W1, 2026-12-22. Sources: EVIDENCE.md PART 39 (REPORT 39.1 lives, 39.2 Gibbs, 39.3 Einstein with Hertz and the Ehrenfests), LEDGER.md entries L35-V, G, E, LIVES.md "Chapter 35 persons". Rules for writers: `ch35/BRIEF.md`. Chapter head, symbols and fixed tags: `ch35/CH35-FRAME.md`. The numbers of this plan: `code/ch35/plan_numbers.py`.

## 1. The question and the claim

**Question for the reader.** Can the laws of heat be derived for any mechanical system, not only for a gas?

**Answer that the chapter can support.** For equilibrium, yes, under stated premises. For the approach to equilibrium, no: each argument needs an added assumption.
- Gibbs (March 1902) puts many copies of one system in the place of the one system. The motion preserves their density. For the canonical distribution, the averages obey an equation of the same form as $T\,dS=dU+dW$, exactly, for each number of degrees of freedom.
- The spread of the energy is given by the same distribution: $\langle(\varepsilon-\bar\varepsilon)^2\rangle=\Theta^2\,d\bar\varepsilon/d\Theta$. For the kinetic energy of $n$ squares the relative mean square is $2/n$.
- Einstein (June 1902, January 1903) starts from very many isolated systems with nearly one energy, an energy shell. A small part of such a system has the canonical distribution. The laws of equilibrium follow.
- Einstein (March 1904) gives the constant of the theory a number, and reads it as a measure of the thermal stability of a system.
- The increase of entropy: Gibbs needs the "general case" of mixing (p. 148) and the mean over cells of finite size. Einstein needs the assumption that more probable distributions follow less probable ones (1903, p. 184). The paper of 1902 has no argument for the increase.

**What stays open.** The proof that a given system mixes. The value of the specific heats: Gibbs calls the foundation "insecure" (p. x), because the theory gives each square the same energy.

**Main results of the chapter entry and their sections.** (1) Gibbs: 35.1, 35.2, 35.4, 35.6. (2) Einstein's foundations: 35.7 and 35.8; κ = R/2N: 35.9. (3) Fluctuation: 35.3 (Gibbs, 1902) and 35.9 (Einstein, 1904).

**Result ids and their sections.** D:Gibbs:R9: 35.1. R10: 35.2 and 35.4. R11: 35.4 (and 35.3 for the equality of large systems). R12: 35.5. R13: 35.6. R14: 35.3. E:Einstein:R1: 35.7 and 35.8. E:Einstein:R2: 35.9.

## 2. Story line

1. **Pick-up.** Chapter 34 ends in 1901 and is not planned yet. The chapter head names it with one sentence that does not depend on its last page. The physical pick-up is §28.8 (Maxwell, 1878 to 1879: many systems with one energy) and §31.8 (Boltzmann, August 1898, who set a sentence of Gibbs at the head of a book).
2. **35.1** (1884 to March 1902). New Haven. An abstract of 1884 has "statistical mechanics" in its title. The book of 1902 proves that the density of the copies does not change along the motion.
3. **35.2** One distribution is chosen for its simplicity. Its averages obey the equation of thermodynamics.
4. **35.3** The averages have a spread. Gibbs computes it, and concludes that it is in general not observable. The specific heats of gases do not fit.
5. **35.4** All copies get one energy. The canonical law returns for a small part of a large system.
6. **35.5** Colored liquid is stirred. The density does not change, and the liquid becomes uniform. Which statement is the second law? The later comment of the Ehrenfests stands here, with its date.
7. **35.6** Two equal gases are joined. The entropy must not rise. Gibbs counts phases without names for the molecules, and lets the number of molecules vary.
8. **35.7** (June 1902). Bern. A person who enters the Patent Office in the same month sends a paper on the same subject. It starts from systems with one energy.
9. **35.8** (January 1903). The mechanics is removed from the premises. The second law is added, with an assumption.
10. **35.9** (27 March 1904). The constant κ gets a number. Radiation in a small space is taken as the one system whose energy may fluctuate visibly. The section closes with the note of October 1910, in which Einstein prefers the way of Gibbs.
11. **Hand-over.** Chapter 36 receives the fluctuation formula, the relation $S=2\kappa\log\omega$ as Einstein writes it, and the question whether a space full of radiation is a system of the assumed kind (1904, p. 361). Chapter 37 receives κ and $N$.

## 3. Boundaries (exact)

**To Chapter 34.** Chapter 34 owns Planck's entropy formula, the count of energy elements, $h$, $k$, Planck's $N$, and Planck's reading of O. E. Meyer. Chapter 35 may say only this: the paper of 1904 names Planck on p. 354, as one who assumed an expression for the entropy in the theory of radiation; it uses no formula of Planck; it takes $N$ from O. E. Meyer and the constant of the total radiation as given. The fourth power is (33.121). The product $\lambda_mT$ is from Chapter 33; the print of 1904 gives 0,293 with no source. Do not name a source for it.

**To Chapter 36.** Chapter 35 ends its story at 27 March 1904 (received 29 March, issued 2 June 1904), plus the labeled note of 1910. Chapter 36 owns everything of Einstein from March 1905: the entropy of radiation and the volume, light quanta, the photoelectric effect, and the fluctuation formula of 1909 with two terms. The estimate of 1904 uses only the total energy $\bar E=cvT^4$ and an order of magnitude. Do not call it a step to the light quantum; do not compare it with the formula of 1909. Rayleigh and Jeans on equipartition for the ether are Chapters 34 and 36.

**To Chapter 37.** The thesis, the Brownian motion, and each later value of $N$. The number fluctuation (539) of Gibbs, p. 201, is stated in 35.6 with no application.

**To finished chapters: do not prove again.**

| Result | Where it is | What Chapter 35 adds |
|---|---|---|
| Invariance of the density for zero divergence, Boltzmann 1871 | (24.130) | Gibbs's three proofs; the invariant density $e^{-m}$ of 1903 for any divergence |
| Shell and small part, limit to the exponential, Boltzmann 1871 | (24.133) to (24.139) | Gibbs's bath (pp. 179 to 183); Einstein's $h=\omega'/2\omega$; the exact form for a finite bath |
| Many systems with one energy, Maxwell 1879 | §28.8, (28.421), (28.422) | copies with different energies |
| Equal mean for each square | (28.423), (28.424) | the spread |
| Time mean and shell mean | (28.426) to (28.428) | where Einstein uses the equality without proof |
| Volume preserved; return | (31.303), (31.308), (31.310) | return for a part of an ensemble; coarse cells |
| Entropy of mixing; equal gases give zero | (27.361) to (27.364) | the reason in the count of phases |

Chapter 27 has the life of Gibbs to the thermodynamic papers. Give only the years 1884 to 1903 here. The abstract of 1884, the word "ensemble" and the title of 1902 are not in Chapter 27.

**Chapter 32.** The entry has it under "depends on". The only use is in 35.3: the measured ratios of the specific heats. The chapter also uses (18.544) and (33.121).

**A gap in the finished chapters.** Boltzmann's paper of 1884 on ensembles (the names Ergode and Holode) is not in Chapter 24, 28 or 31, and no agent of this chapter read it. Chapter 35 must not state its content. See decision 3.

## 4. Why nine sections

The book of 1902 gives six kinds of material, and the three papers of Einstein give three.
- 35.2 with 35.3: refused. The analogy holds for averages; the spread says when an average stands for one body. The text on the specific heats needs its own place.
- 35.3 with 35.4: possible, but refused. The shell and the three pairs of analogues (pp. 167 to 179) need about 5,000 words.
- 35.5 with 35.6: refused. One is on time, the other on counting.
- 35.7 with 35.8: refused. The premises differ (mechanics; any equations with one integral), and only the second paper has the second law. One section would hide that the paper of 1902 has no argument for it.
- 35.8 with 35.9: refused. κ, the spread and the radiation have their own premises.
- A tenth section for the comment of 1910 to 1911: refused. The Ehrenfests write on Gibbs's Chapter XII, so they stand in 35.5. Hertz and Einstein's reply are on the papers of 1902 and 1903; the reply also closes the story, so it stands in 35.9. Both are labeled as later.

35.6 and 35.8 can be shorter than 5,000 words. The other seven have content for the full length.

## 5. The nine sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 35.1 | (35.1)–(35.60) | 351-n | `ep351_density.py` | `ch35/ep351.md` |
| 35.2 | (35.61)–(35.120) | 352-n | `ep352_canonical.py` | `ch35/ep352.md` |
| 35.3 | (35.121)–(35.180) | 353-n | `ep353_spread.py` | `ch35/ep353.md` |
| 35.4 | (35.181)–(35.240) | 354-n | `ep354_shell.py` | `ch35/ep354.md` |
| 35.5 | (35.241)–(35.300) | 355-n | `ep355_stirring.py` | `ch35/ep355.md` |
| 35.6 | (35.301)–(35.360) | 356-n | `ep356_generic.py` | `ch35/ep356.md` |
| 35.7 | (35.361)–(35.420) | 357-n | `ep357_bern.py` | `ch35/ep357.md` |
| 35.8 | (35.421)–(35.480) | 358-n | `ep358_general.py` | `ch35/ep358.md` |
| 35.9 | (35.481)–(35.540) | 359-n | `ep359_kappa.py` | `ch35/ep359.md` |

Chapter head: notes 350-n. Scripts: `code/ch35/`.

**Rule for the numbers.** Six tags are fixed: (35.1), (35.61), (35.121), (35.181), (35.241), (35.361). Each is the first numbered display of its section, so it cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words, and the assembly puts in the number.

G02 = J. W. Gibbs, *Elementary Principles in Statistical Mechanics* (New York and London, 1902). Pages without a name in 35.1 to 35.6 are pages of G02. Numbers in round brackets without "35." and with a page, as "(205), p. 72", are Gibbs's.

### 35.1 New Haven, 1884 to March 1902. The density that does not change

**Question.** What stays the same when very many copies of one system move, each by itself?

**Persons.** Gibbs (addendum, REPORT 39.1: Copley Medal 1901, preface of December 1901, death on 28 April 1903); Clausius, Maxwell, Boltzmann (named in the preface, p. viii); Bumstead (source).

**Sources.** Abstract of 1884, read in the reprint *Scientific Papers* II (1906), p. 16; the first printing (Proc. AAAS 33, 57–58) was not opened. G02: preface pp. vii–xii; Ch. I pp. 3–19; Ch. II and III pp. 20–31, only the invariance of extension-in-phase. REPORT 39.2.

**Content.** The abstract: the name of the subject, the variables $x$ and $\dot x$, "not claimed as new". The preface: one system followed in time, or many systems at one time; Boltzmann in 1871 "perhaps first" (p. viii); laws "exact" for each number of degrees of freedom (pp. viii–ix). Then density-in-phase $D$, extension-in-phase, probability $P=D/N$, index of probability $\eta=\log P$ (p. 16).

**Proofs and premises.**
- Original 1 (p. 9): conservation of density-in-phase from the balance of systems at the faces of a cell and Hamilton's equations. Original 2 (p. 10): conservation of extension-in-phase. Original 3 (pp. 13–15, (31)–(37)): the determinant of the change of phases is constant in time.
- Gibbs's premise, as printed: the forces are functions of the coordinates, alone or with the time (p. 9). No force-function is needed at this step. This is weaker than "Hamiltonian system".
- Modern proof, in the smallest form: $\dot z=X(z,t)$, $X$ continuously differentiable, solutions exist for the times used, $\operatorname{div}X=0$. Then the Jacobian $J$ obeys $\dot J=J\operatorname{div}X=0$, and $D(\Phi_tz,t)=D(z,0)$. Show that forces $F(q,t)$ give $\operatorname{div}X=0$ in the variables $q,p$. Cite (24.130) and (31.303) for the earlier statements.
- Consequence: a density is steady if it is a function of constants of the motion. Sufficient. For forces that depend on the time this fails; say so.
- Friction as a counterexample: $\dot p=-\gamma p$ gives $\dot J=-\gamma J$.

**Numbers.** A pendulum: area of a small cell of phases before and after, by a symplectic integration; the same cell with friction shrinks as $e^{-\gamma t}$.

**Ends with.** Each function of the energy gives a steady ensemble. Which one is to stand for a body of a given temperature?

**Do not claim.** That Gibbs names Liouville: the name is not in the book. That the idea of many systems is new with Gibbs: the preface gives it to Boltzmann (1871), and Maxwell used it (§28.8). That the abstract of 1884 holds the ensembles of 1902.

### 35.2 New Haven, 1902. The most simple case conceivable

**Question.** Why an exponential, and what has it to do with temperature and entropy?

**Persons.** Gibbs.

**Sources.** Ch. IV pp. 32–45: (90)–(92) p. 33, modulus pp. 33–34, equal moduli pp. 35–37, other distributions pp. 37–42, (108)–(116) pp. 42–45. Ch. XI, theorems II and III. REPORT 39.2.

**Content.** The choice of $P=e^{(\psi-\varepsilon)/\Theta}$ (p. 33); it is postulated there. The reason that the print gives: with an index linear in the energy, the parts of a system with separate energies are again canonical with the same modulus. The modulus behaves as a temperature. The equation (112), (114) p. 43 beside the equation of thermodynamics (116) p. 44.

**Proofs and premises.**
- Why linear, modern form: let two systems without energy of interaction have densities that depend only on their own energies, $f_1(\varepsilon_1)f_2(\varepsilon_2)=F(\varepsilon_1+\varepsilon_2)$, for all energies in two intervals; $f_1,f_2$ positive and continuous. Then $\log f_i$ is linear with one common slope. Prove it from Cauchy's equation, with the interval stated. Say what the premise is: independence of the parts, and dependence on the energy only.
- A second ground (Th. II of Ch. XI): among all densities with the same mean energy the canonical one has the least mean index. Prove it with $x e^x+1-e^x\ge0$, as Gibbs does. Premises: finite normalization, finite mean energy.
- $d\bar\varepsilon=-\Theta\,d\bar\eta-\sum\bar A\,da$: differentiate the normalization by $\Theta$ and $a_i$. Premises: the integral $\int e^{-\varepsilon/\Theta}$ is finite on an open interval of $\Theta$ and of $a$; differentiation under the integral is allowed (give the bound); the forces are $A=-\partial\varepsilon/\partial a$. The result is exact for each $n$.
- Name the table: $\Theta$ with temperature, $-\bar\eta$ with entropy, $\psi$ with the free energy. An analogy, in Gibbs's words; an identification needs one constant, and Gibbs says that the theory cannot give it (p. 184).

**Numbers.** One particle in a box, and one oscillator: check the equation by numerical derivatives. A system without a finite normalization: the attraction $-1/r$ of two points.

**Ends with.** The equation holds for the averages. A body on the table is one system, not an average. How far can its energy be from $\bar\varepsilon$?

**Do not claim.** That Gibbs derives the canonical law in Ch. IV. That $-\bar\eta$ increases. That the book prints $k$.

### 35.3 New Haven, 1902. The spread, and six degrees against five

**Question.** When does an average stand for one body?

**Persons.** Gibbs; Einstein only in the last paragraph, by date.

**Sources.** Ch. V pp. 46–56 (mean kinetic energy $n\Theta/2$, (124), (130)); Ch. VII pp. 68–85: (205) p. 72, (207), (209)–(211) p. 73, footnote on harmonic motion p. 72, observability pp. 74–75, higher moments pp. 77–79. Preface pp. ix–x; p. 167. REPORT 39.2. The scan of p. 80 is not sharp.

**Content.** The mean square of the anomaly of the energy, (205). For the kinetic part $\tfrac12n\Theta^2$, relative $2/n$. Gibbs's conclusion: not observable in general; an exception at a change of phase (p. 75). Then the specific heats: the preface says that matter goes to its own constitution, "an insecure foundation" (p. x); six degrees against the five that measurement gives.

**Proofs and premises.**
- (205): differentiate the mean twice. Premises as in 35.2; the external coordinates are fixed, so $d\bar\varepsilon/d\Theta$ is the heat capacity at fixed coordinates. No large number is needed. Alternative: the second derivative of $\log Z$.
- $n\Theta/2$ and $n\Theta^2/2$: Gaussian integrals. Premise: the kinetic energy is a positive quadratic form in $n$ momenta. For the whole energy of a harmonic system $n\Theta$ and $n\Theta^2$, relative $1/n$. Compare (28.424).
- Chebyshev's inequality gives the share of systems far from the mean. Premise: finite second moment. This is modern; Gibbs uses higher moments.
- Where it fails to be small: a heat capacity that grows faster than $n$.

**Numbers.** One mole of point atoms: relative root mean square $\sqrt{2/3N}=1.05\times10^{-12}$; one atom: 0.816. For a diatomic gas with six squares against five: ratio of the heat capacities 4/3 against 7/5. Check in Chapters 24, 28 (§28.7) and 32 (the measured ratios for argon, 1·644 and 1·61, and the value 1·4 for nitrogen and oxygen) how the book has given these ratios; cite, do not repeat. A monatomic gas agrees with the theory: Gibbs says so on pp. 170–171.

**Ends with.** Almost all systems of a large canonical ensemble have nearly one energy. Then an ensemble with exactly one energy may do as well.

**Do not claim.** That Einstein was the first with the formula: Gibbs printed it in March 1902. That Einstein took it from Gibbs: the paper of 1904 does not name Gibbs. That Gibbs applied it to radiation or gave a number for a real body. That Gibbs explained the specific heats.

### 35.4 New Haven, 1902. One energy for all

**Question.** Does the choice of the ensemble matter?

**Persons.** Gibbs; Boltzmann 1871 by reference to Chapter 24.

**Sources.** Ch. VIII pp. 86–100, IX and X pp. 101–128 ((362), pp. 115–116, (416)–(418) p. 128); Ch. XIV pp. 165–186 (three pairs pp. 167–179; bath pp. 179–183; $K$ pp. 184–185). REPORT 39.2.

**Content.** The volume of phase $V(\varepsilon)$ below an energy and $\phi=\log dV/d\varepsilon$. The microcanonical ensemble as the limit of a thin shell. The three pairs of analogues: $(\Theta,-\bar\eta)$, $(e^{-\phi}V,\log V)$, $(d\varepsilon/d\phi,\phi)$. The canonical ensemble stands for a body in contact with a large bath (p. 183).

**Proofs and premises.**
- The first display is the exact law for a part of a shell, (35.181), and its limit. Proof: $E=\varepsilon_1+\varepsilon_2$ with no energy of interaction; uniform density on the shell; integrate the second system out: density of the first $=\omega_2(E-\varepsilon_1)/\omega(E)$. Limit: if $\log\omega_2(E-x)-\log\omega_2(E)\to-\beta x$ for each $x$, with a bound that is integrable, the density goes to $e^{-\beta\varepsilon_1}/Z$. Give the case of a bath with $m$ squares in full. Compare with (24.133)–(24.139).
- $d\varepsilon=e^{-\phi}V\,d\log V-\sum\bar A\,da$ (p. 128): exact for each $n$. Premises: $V$ finite and differentiable, $V=0$ at the least energy, the force averaged on the shell. Prove by differentiating $V(\varepsilon,a)$.
- $\overline{e^{-\phi}V}=\Theta$ (362): partial integration; premise: $Ve^{-\varepsilon/\Theta}\to0$.
- Show with $n$ squares that the three temperatures are $2\varepsilon/n$, $2\varepsilon/(n-2)$ and $\Theta$, and when they agree.
- Parts of one microcanonical system: the shell means of $e^{-\phi_1}V_1$ and $e^{-\phi_2}V_2$ are equal to $e^{-\phi}V$, exactly, for parts with separate energies (pp. 121–123, 170–171). But two isolated systems with equal $e^{-\phi}V$, when joined, do not in general keep that value (pp. 171–172); they keep it if the energies are sums of squares. For $d\varepsilon/d\phi$ the equality holds at the most probable division, for $n_1,n_2>2$ (pp. 174–175). Two canonical systems with one modulus, joined, keep it exactly. State these three separately.

**Numbers.** One square with the energy $3\Theta$ against a bath of $m$ squares: exact over canonical density 0.797 for $m=10$, 0.992 for 100, 0.9992 for 1000.

**Ends with.** For equilibrium the ensembles agree when the number of squares is large. All this is at rest. How does an ensemble come to rest?

**Do not claim.** That the three pairs are equal for small systems. That Gibbs gives a value of $K$ (p. 184: it cannot be determined). That the bath argument is Gibbs's invention.

### 35.5 New Haven, 1902. Coloring matter in a liquid

**Question.** If the density never changes along the motion, how can an ensemble approach equilibrium?

**Persons.** Gibbs; P. and T. Ehrenfest (later comment, short sheet for P. Ehrenfest in REPORT 39.1); P. Hertz (one sentence).

**Sources.** Ch. XII pp. 139–151; Ch. XIII pp. 152–164; Ch. XI theorems VII to IX. P. and T. Ehrenfest, Encyklopädie der mathematischen Wissenschaften IV 2 II, art. 32 (closed December 1909, additions September 1911), pp. 60–62, 69–70, 77–78. P. Hertz, Ann. (4) 33 (1910), p. 552. REPORT 39.2 and 39.3 (part 6). §§31.6 to 31.8.

**Content.** The return of an ensemble (pp. 139–142). The mean index is constant (p. 144). The stirred liquid; two orders of the limits (pp. 145–146). The cylinder with a black sector of 90° (pp. 146–147). Cells $DV$ and the "general case" (pp. 148–150). The same argument toward the past (p. 150) and the remark on prior and subsequent events (pp. 150–151). Contact and the analogue of the second law (pp. 157–163). Then the later comment.

**Proofs and premises.**
- (35.241), first line: the integral of $P\log P$ is constant. Premise: (35.1) and a finite integral. Second line: the mean over cells never exceeds the fine value (convexity of $x\log x$). Exact, for each time. It compares fine with coarse at one time.
- So, if the density is constant in each cell at $t'$, the coarse value at any later or earlier time is not greater than at $t'$. This does not say that the coarse value falls from each time to the next. Print both sentences.
- What an approach needs: mixing on each energy surface. Then the coarse density goes to the density that depends on the energy only. Premises: finite invariant measure on the surfaces, square-integrable density, cells fixed before the limit of long times. No proof of mixing for a gas is given.
- The energy of each copy is constant, so the distribution of the energies stays. The limit is in general not canonical: this is the second remark of the Ehrenfests (p. 62).
- The cylinder: angular speed a strictly monotonic function of the radius; the share of black in a fixed cell goes to 1/4 (Riemann–Lebesgue). The harmonic oscillator: all periods equal, no mixing. The pendulum: periods differ.
- The later comment, in three statements side by side and not merged: Gibbs states the order of limits and claims only the limit; the Ehrenfests write that the calculation uses "Dichte" in two senses, ρ and P (pp. 61–62); Hertz calls the proof correct (p. 552). Say what this book proves: the inequality yes, the approach only with mixing.

**Numbers.** The sector mixed over the circle: the mean index falls by $\log4=1.386$. A computed run of the cylinder with fixed cells, forward and backward in time.

**Ends with.** The laws of equilibrium do not depend on this gap. One property of real entropy is still missing: two equal bodies together have twice the entropy.

**Do not claim.** That Gibbs proves the second law. That Gibbs overlooked the difference of fine and coarse: it is on pp. 145–146. That the Ehrenfests refute the book: they grant the statements on equilibrium (p. 60). That they influenced the persons of 1902 to 1904.

### 35.6 New Haven, 1902. Molecules without names

**Question.** What is one state, when the molecules are alike?

**Persons.** Gibbs.

**Sources.** Ch. XV pp. 187–207: generic and specific phases pp. 187–189, grand ensemble pp. 189–193 ((498)–(508)), number fluctuation (539) p. 201, relation of the indices p. 203, equal fluids and valve pp. 206–207. §27.7. REPORT 39.2.

**Content.** An exchange of two like molecules: a new phase or the same? Gibbs calls the two definitions specific and generic (pp. 187–188). The grand ensemble: petits ensembles with different numbers. The final example: a valve between two equal volumes of gas.

**Proofs and premises.**
- $\eta_{\rm gen}=\eta_{\rm spec}+\sum\log\nu_i!$ (p. 203): one generic phase joins $\nu!$ specific phases with equal density. Premise: a density symmetric in like molecules.
- Joining equal halves of $\nu$ molecules each: the specific value rises by $2\nu\log2$; the generic value by $2\nu\log2-\log\binom{2\nu}{\nu}$, between 0 and a term of order $\log\nu$. Prove the bounds of the binomial coefficient. Premises: ideal gas, no interaction, fixed numbers in the halves before the valve opens.
- The number fluctuation (539): differentiate the normalization of the grand ensemble. Premise: finite sum on an open interval.

**Numbers.** $\nu=10$: 13.863 against 1.736. $\nu=1000$: 1386.3 against 4.026. Compare $\tfrac12\log\pi\nu$.

**Ends with.** Gibbs died on 28 April 1903. By then two papers on the same subject had been printed in Leipzig, by a person of whom this book has found no sign that the two knew of each other.

**Do not claim.** That Gibbs had a quantum reason: the reasons printed are convenience (p. 188) and the entropy of like fluids (pp. 206–207). That Gibbs solves the "paradox" in these words: the print does not use the name in the pages read. Misprints: p. 206 lacks a "log"; (544) has $\Theta/2$ for $2\Theta$.

### 35.7 Bern, June 1902. Many systems, one energy

**Question.** Can one start from an isolated system of fixed energy and arrive at the same laws?

**Persons.** Einstein (full sheet in REPORT 39.1); Grossmann, Besso (brief); Boltzmann, Maxwell (use of work).

**Sources.** E02 = Ann. d. Phys. (4) 9, 417–433, signed "Bern, Juni 1902", received 26 June, issued 18 September 1902. REPORT 39.3 (parts on 1902). Lives: many rows are secondary; the source rank is in the sheet.

**Content.** Ulm, Munich, the entrance examination of 1895, Aarau, the Polytechnic in Zurich, the diploma of July 1900, two years without a permanent post, the Patent Office of June 1902. Then the paper.

**Proofs and premises.** Follow the print and name each assumption where it enters.
- The start: infinitely many systems of one kind with energies between two near values (p. 418), so also Einstein uses an ensemble. The print has $p$ for the coordinates and $q$ for the momenta.
- A1: the energy is the only integral (p. 418). Gap G1: the step from "a function of $E$" to the uniform shell is an ergodic premise. See (28.426)–(28.427).
- Liouville's theorem, by name (p. 420). A2: the energy of interaction is negligible. A3: the bath is very large (pp. 420–421). Gap G2: the second order of the expansion is dropped without an estimate; (35.181) closes it for a stated class.
- $h=\omega'(E)/2\omega(E)$ and $dW\propto e^{-2h\varepsilon}$ (p. 422). $h>0$ (pp. 423–424), with its premise.
- Two systems in contact have one $h$ (pp. 425–427). Equipartition: $1/4h$ for each square (p. 428). $\kappa T=1/4h$ (p. 428). κ has no number here.
- $dQ/T$ is a complete differential (pp. 429–432). $S=E/T+2\kappa\log\int e^{-2hE}$ (p. 432). Gap G3: slow separation of the states; gap G4: the mean over time equals the mean over the ensemble.
- Table of translation: $\Theta=2\kappa T=1/2h$.

**Numbers.** Check $h=\omega'/2\omega$ for $n$ squares. The slips of the print on pp. 420, 427, 430, 431 and 432: give the corrected line and say so in a note.

**Ends with.** The last page has laws of equilibrium and no word on the increase of the entropy. The paper itself asks how much of the mechanics it needed.

**Do not claim.** That the paper has the second law as a law of increase. That Einstein knew Gibbs's book: Einstein says in 1910 that it was not known. That Einstein had read a given paper of Boltzmann beyond those in the footnotes (pp. 420, 427). That h is Planck's constant. A motive for the work.

### 35.8 Bern, January 1903. Without mechanics

**Question.** What is left of the premises, and what must be added to get the second law?

**Persons.** Einstein; Besso (the letter of January 1903, secondary access); P. Hertz (one sentence, forward to 35.9).

**Sources.** E03 = Ann. d. Phys. (4) 11, 170–187, signed "Bern, Januar 1903", received 26 January, issued 16 April 1903. REPORT 39.3.

**Content.** Any equations $dp_i/dt=\varphi_i(p)$ with one integral $E$ (pp. 170–171). The steady state as an assumption (B2) and the mean over time (B3), pp. 171–172. Canonical law and temperature (p. 176). Entropy (pp. 180–182). The probability of a distribution (p. 183). The assumption (p. 184). $\sum S'\ge\sum S$ (p. 186). No perpetual motion of the second kind (p. 187).

**Proofs and premises.**
- The invariant density: $\sum\partial(\epsilon\varphi_i)/\partial p_i=0$ has a solution $e^{-m}$ (pp. 173–174). Modern form: say when a smooth positive invariant density exists; it is a premise, not a theorem for each system. Give a counterexample with a sink. Gaps H1 to H3 as in REPORT 39.3.
- $dQ/T=dS$ for slow changes, with the forces as means (H4: the print treats a varying bracket as constant).
- The increase: B6 says that $W$ always grows (p. 184). H5: the integral that the print uses is constant in the exact motion. This is (35.241), first line, in the variables of p. 174, for which the extension is preserved; (35.241) does not hold in variables with a divergence. So B6 is not a consequence of the equations. Use the coarse form of 35.5 to say what could replace it.
- Compare with Gibbs: same inequality for contact; different added premise.

**Numbers.** p. 178 prints $1/4h$ where $3/4h$ is right for one molecule. A linear system with a divergence: the invariant density and its failure at a sink.

**Ends with.** The proof rests on one sentence of assumption. Einstein wrote in 1910 that this derivation "hatte mich schon damals nicht befriedigt". Fourteen months later comes a second one: leave it to 35.9.

**Do not claim.** That the paper removes every assumption. That it proves irreversibility. That the paper of 1902 already had this part.

### 35.9 Bern, 27 March 1904. A constant that measures fluctuation

**Question.** What does the constant κ mean, and can the spread be seen in nature?

**Persons.** Einstein; Grossmann (letter of 6 April 1904, secondary access); O. E. Meyer, Planck, Stefan, Boltzmann (use of work); P. Hertz (tie of 1910).

**Sources.** E04 = Ann. d. Phys. (4) 14, 354–362, signed 27 March, received 29 March, issued 2 June 1904. E11 = Ann. (4) 34, 175–176, signed "Zürich, Oktober 1910", received 30 November 1910, printed 1911. P. Hertz, Ann. (4) 33, 225–274 and 537–552: pp. 226, 247–248, 552. REPORT 39.3.

**Content.** $S=2\kappa\log\omega$ (p. 355). The second derivation of the second law (pp. 355–357), with the assumption on probable distributions. $N\cdot2\kappa=R$ (p. 359). The spread $\overline{\varepsilon^2}=2\kappa T^2\,d\bar E/dT$ (p. 360): the paper calls it a measure of thermal stability. The one system for which experience suggests a spread: a space with radiation (p. 361). The end: the oral discussion with Hertz and the note of October 1910.

**Proofs and premises.**
- $S=2\kappa\log\omega$ from $1/T=2\kappa\,\omega'/\omega$: integrate; the additive constant is open. Compare with (35.181) and the third pair of 35.4.
- $3\kappa T$ for the mean kinetic energy of an atom (p. 358) and $pv=\tfrac23N\bar L$ give $2\kappa=R/N$. Premise: ideal gas, gram-molecule.
- The spread is (35.121) with $\Theta=2\kappa T$. Give Einstein's differentiation and cite the proof. Say that Gibbs printed it in 1902 and that the paper names no Gibbs.
- The estimate: put $\overline{\varepsilon^2}=\bar E^2$ and $\bar E=cvT^4$. Then $v^{1/3}=2(\kappa/c)^{1/3}/T$. Premises: canonical law for the radiation; the choice of ratio one is a convention; the volume is of the size of $\lambda_m^3$ only as an order of magnitude. The paper states the doubt itself (p. 361) and says that only orders of magnitude matter. The law $1/T$ follows from the fourth power alone, for each fixed ratio: state it, because it shows which part of the agreement is a test.

**Numbers.** κ = 6,5·10⁻¹⁷ from 8,31·10⁷ and 6,4·10²³ (recomputed 6.492 × 10⁻¹⁷). $2\kappa=1.298\times10^{-16}$ erg/°C, 6 per cent below the modern $k$. 0,42/T (recomputed 0.419) against 0,293/T: ratio 1.43. With modern constants 0.418. Meyer's page (English edition of 1899, p. 335) gives 640 × 10¹⁸ molecules in one milligram of hydrogen. That is 6.4 × 10²³ for one gram and 1.29 × 10²⁴ for one gram-molecule. With the last number κ = 3.22 × 10⁻¹⁷ and the estimate is 0.332/T. This computation is this book's; the source is the report of Chapter 34 on the constants. The same page is the subject of Chapter 34: agree on one note.

**Ends with.** October 1910: Einstein grants Hertz's criticism of the derivation of 1903 as fully right, prefers the way of Gibbs, and writes that the papers would not have been published if Gibbs's book had been known. The footnote with the papers of 1902 and 1903 stands on p. 175, at the sentence on the equilibrium of temperature. The words "jene Arbeiten" on p. 176 have no footnote. That they mean these two papers is a reading; the note also mentions the "zweite Ableitung", which is of 1904. The last paragraph goes back to March 1904: is a space full of radiation a system of the assumed kind? Chapter 36 takes this up.

**Do not claim.** That the estimate derives the displacement law. That it shows light quanta. That the paper uses Planck's formula. That Einstein measured or that anyone observed the spread. That "jene Arbeiten" includes, or excludes, the paper of 1904. The day of issue of Ann. 34, Heft 1.

## 6. Dependencies and waves

| Section | Needs | Can start |
|---|---|---|
| 35.1 | §28.8; (24.130), (31.303) | wave 1 |
| 35.2 | (35.1) from the frame | wave 1 |
| 35.4 | (35.61) from the frame; (24.133)–(24.139), (28.422) | wave 1 |
| 35.7 | (35.181) from the frame; (28.426)–(28.427) | wave 1 |
| 35.3 | (35.61); text of 35.2 (differentiation under the integral) | wave 2 |
| 35.5 | (35.1), (35.181); text of 35.1; §§31.6–31.8 | wave 2 |
| 35.6 | (35.61); text of 35.2; §27.7 | wave 2 |
| 35.8 | (35.241), (35.361); text of 35.7 | wave 2 |
| 35.9 | (35.121), (35.181), (35.361); text of 35.8 and 35.3; the note on Meyer in Chapter 34 | wave 3 |

Four writers in wave 1, four in wave 2, one in wave 3. The frame fixes the shared results, so no writer waits for a number.

## 7. Ties: what is proved

| Pair | Class | Document | Use |
|---|---|---|---|
| Einstein – P. Hertz | **Tie**: an oral discussion, printed by one side | Ann. (4) 34, p. 175, "das Resultat einer mündlichen Besprechung mit Hrn. Hertz" | 35.9 |
| Einstein – Grossmann | **Tie** (friend; recommendation for the Patent Office; letter of 6 April 1904, secondary access) | REPORT 39.1 | 35.7, 35.9 |
| Einstein – Besso | **Tie** (friend; letter of January 1903, secondary access) | REPORT 39.1 | 35.7 or 35.8, one or two sentences |
| P. Ehrenfest – T. Ehrenfest | co-authors | the article | 35.5 |
| P. Ehrenfest – Boltzmann | teacher (secondary access) | REPORT 39.1 | 35.5, one clause |
| Einstein – P. Ehrenfest | **Tie** from 1912 | REPORT 39.1 | not needed; if used, with the year |
| Gibbs – Einstein | no tie found; judgement in print in one direction | Ann. (4) 34, p. 176 | 35.9 |
| Gibbs – Boltzmann | use of work and judgement in print (preface p. viii; Gastheorie II, 1898). LIVES.md and Chapter 27 decide on a visit | G02; §31.8 | 35.1 |
| Einstein – Boltzmann; Einstein – Planck (to 1904) | use of work | E02 to E04 | do not call it a relation |

## 8. Images

Rules: `PIPELINE.md` W1b. Candidates and caveats: REPORT 39.1, rows I1 to I14. Nothing is downloaded yet.

| Image | Section | Status |
|---|---|---|
| Title page of G02 (I4) | 35.1 | use; the scan has a library stamp |
| Gibbs, portrait (I14, `ch27/img/gibbs-portrait.jpg`) | 35.1 | in Chapter 27 already; do not repeat without a reason |
| G02, p. 33 (canonical law) and p. 43 or 44 | 35.2 | to cut from the scan |
| G02, p. 72 ((205)) | 35.3 | to cut; pair it with E04, p. 360 |
| G02, p. 145 or 146 (order of limits) | 35.5 | to cut |
| Bern, telegraph building, 1895 (I3) | 35.7 | use; the Patent Office was there: check the caption against REPORT 39.1 |
| Einstein, about 1904, photograph by L. Chavan (I1); Einstein 1898 (I2) | 35.7 | hold: flags in REPORT 39.1 |
| First pages of E02, E03, E04; E04, pp. 359 to 362 | 35.7 to 35.9 | use |
| Ann. (4) 34, p. 176 (I8) | 35.9 | use |
| Ehrenfest, article p. 62 | 35.5 | to cut; the death year of T. Ehrenfest is not in our reports: see decision 6 |

**To look for (one image task):** Yale and New Haven about 1900; Gibbs's home; the Polytechnic in Zurich (I13: pending); streets of Bern before 1905; Aarau, the cantonal school; the Einstein family; Marcel Grossmann with a dated publication. **Not found:** a usable portrait of Ehrenfest, Besso or Grossmann. **Not to use:** I10, I11 and the rejected rows.

**Figures to draw:** a cell of phases of the pendulum at four times (35.1); $e^{(\psi-\varepsilon)/\Theta}$ times $e^{\phi}$ for $n=2,20,200$ (35.3); shell and bath, with the exact and the limit density (35.4); the black sector at four times, with fixed cells (35.5); pendulum against oscillator (35.5); generic and specific phases of two molecules (35.6); the chain of assumptions of 1902 and 1903 side by side (35.8); size of the space against $\lambda_m$ (35.9).

## 9. What must not be claimed

1. That Einstein was the first with the fluctuation formula, or took it from Gibbs.
2. "The same foundations" without its limits: shell against canonical ensemble; no increase of entropy in 1902; κ = R/2N in 1904 only.
3. "Independent" as a finding of this book: it is Einstein's statement of 1910; the three papers do not name Gibbs, and no tie was found.
4. That the second law is proved by any text of this chapter.
5. That the coarse density is an idea of the Ehrenfests only, or that Gibbs's text has no gap.
6. That the ergodic premise holds for a gas.
7. That Gibbs or Einstein (1904) solved the specific heats.
8. That the estimate for radiation is a derivation, or a quantum argument.
9. That Boltzmann's $k$ stands in G02 or in the papers of 1902 to 1904. Gibbs has $1/K$, Einstein $2\kappa$.
10. That Einstein read a source that the papers do not name.
11. The content of a source that nobody here opened.

## 10. Contradictions settled before the copy (2026-12-22)

| Report | Was | Is now | Ground |
|---|---|---|---|
| 39.3 (part 2, L35-E12), 39.1 (ties, L35-V04) | the statement of 1910 is about "1902-1904", "the earlier papers", "the papers" | about the papers of 1902 and 1903. This is a reading: the footnote stands on p. 175, and "jene Arbeiten" on p. 176 has none | Ann. 34, pp. 175–176 (images) |
| 39.3 "six to eight years"; 39.1 "8 years" | two intervals | about eight years (8.3 and 7.8) | June 1902, January 1903, October 1910 |
| 39.1, L35-V04 type D; 39.3, L35-E12 type R | two types for one sentence | R in both. The page itself is a document of October 1910 | rule: what it says of 1902 and 1903 is a later statement |
| 39.3 (summary, point 5) | Einstein starts from "one system" on a shell | from very many isolated systems with nearly one energy | Ann. 9, p. 418 (image); the report's own symbol table and 1903, section 2 |
| 39.3 (symbol map) | open whether Gibbs prints the fluctuation formula | (205), p. 72 | G02, p. 72 (image) |
| 39.2, 39.3 | "not opened" for Einstein, the Ehrenfests, Gibbs | "by this task", with the report that read them | the reports |
| 39.2 (row R12) | the difference of fine and coarse is Gibbs's own | the same, plus the charge of the Ehrenfests and the judgement of Hertz; three statements side by side | G02, pp. 145–146; Encykl., pp. 61–62; Ann. 33, p. 552 |
| 39.3 (L35-E08) | Meyer's 6,4·10²³ taken as the number for a gram-molecule | the number for one gram of hydrogen | report `ch34-constants`, Meyer p. 335 |
| 39.1 (timeline) | book of 1902, title page | published March 1902 | copyright leaf, REPORT 39.2 |

**The step-5 text of the chapter entry** is corrected by nine dated lines in `CHAPTER-LIST.md`.

**Points compared with no change.** Dates of signature, receipt and issue of the three papers; the pages of the canonical law; κ, $N$, 0,42 and 0,293; $\Theta=2\kappa T$ and $1/K=2\kappa$; Gibbs's death on 28 April 1903. The three reports agree.

**Compared with the page image for this plan.**

| Item | Page | Result |
|---|---|---|
| formula: (205) and the footnote on harmonic motion | G02, p. 72 | agrees |
| quotation: the "general case" | G02, p. 148 | agrees |
| quotation: prior and subsequent events | G02, pp. 150–151 | agrees |
| quotation: $W$ always grows | Ann. 11, p. 184 | agrees |
| numbers: 8,31·10⁷; 6,4·10²³; 6,5·10⁻¹⁷ | Ann. 14, p. 359 | agrees |
| formula: $2\kappa T^2\,d\bar E/dT$ | Ann. 14, p. 360 | agrees; the bar in the integral is a misprint |
| numbers: 7,06·10⁻¹⁵; 0,42; the author's doubt | Ann. 14, p. 361 | agrees |
| number and dates: 0,293; 27 and 29 March 1904 | Ann. 14, p. 362 | agrees; no source is printed |
| quotation for a tie: the oral discussion with Hertz | Ann. 34, p. 175 | agrees; the numbers of the two footnotes are exchanged in the print |
| quotation and date: Gibbs's way; October 1910 | Ann. 34, p. 176 | agrees |
| quotation: remarks on (XVI) and footnote 186 | Encykl. IV 32, p. 62 | agrees |

The "vorletzte Absatz" of Chapter XII in footnote 186 is, in the first printing, the paragraph on prior and subsequent events (pp. 150–151). The Ehrenfests cite p. 153, so they probably used another edition. The German edition of 1905 was not opened and its paragraphs were not compared.

## 11. Worked exercises, one for each section

1. 35.1: show that $\dot p=F(q,t)$ preserves the extension-in-phase and $\dot p=F-\gamma p$ does not. Find the rate ($e^{-\gamma t}$ for each momentum).
2. 35.2: find $\psi$, $\bar\varepsilon$ and $\bar\eta$ for one oscillator, and check $d\bar\varepsilon=\Theta\,d(-\bar\eta)$ at fixed frequency.
3. 35.3: find the number of squares for which the relative root mean square is 1 per cent ($n=20\,000$).
4. 35.4: for $n$ squares find $e^{-\phi}V$ and $d\varepsilon/d\phi$ ($2\varepsilon/n$; $2\varepsilon/(n-2)$).
5. 35.5: a density is 4 on a quarter of a circle of measure 1. Find the mean index before and after mixing ($\log4$; 0).
6. 35.6: compute both changes for $\nu=10$ (13.863; 1.736).
7. 35.7: show that $h=\omega'/2\omega$ gives $\kappa T=\varepsilon/(n-2)$ for a bath of $n$ squares with energy $\varepsilon$.
8. 35.8: find the invariant density of $\dot x=y,\ \dot y=-x$, and show that $\dot x=-x$ has none that is continuous, positive and finite at 0.
9. 35.9: show that $\overline{\varepsilon^2}=q\bar E^2$ gives $v^{1/3}\propto1/T$ for each fixed $q$; compute the constant for $q=1$ (0.419) and $q=0.1$ (0.90).

The writers check the results in their scripts.

## 12. Gaps and decisions

**Not opened (the item exists; no agent of this chapter read it).** Boltzmann's paper of 1884 on ensembles; the sections of *Gastheorie* II that Einstein cites (§§ 32 to 37, 42), as far as Chapter 31 did not use them; the first printing of the abstract of 1884; Gibbs in Zermelo's German edition of 1905; Zermelo 1906; P. and T. Ehrenfest 1906 and 1907; Kroó 1911; Lorentz on Gibbs; the German edition of O. E. Meyer; modern editions of Einstein's papers and letters; Gibbs's papers at Yale.

**Not checked.** The year of issue of the Ehrenfests' article: write "closed in December 1909, with additions of September 1911". The day of issue of Ann. 34, Heft 1. The source of 0,293.

**Weak access.** The letters to Besso (January 1903) and Grossmann (6 April 1904) and many rows of Einstein's sheet are secondary. Ehrenfest article pp. 63–69: machine text in part. Page 80 of the scan of G02 is not sharp.

**Known misprints of G02.** (41), (42), (45), (225), (354), (369), (407), p. 127 ("n < 2" for "n > 2"), (508), p. 175, p. 206, (544). The list with the corrected forms is in REPORT 39.2.

**Decided on 2026-12-22 (main session):** yes to all points below. The source task of point 3 is in work (`ch35-late.md`). Tatiana Ehrenfest died in 1964: no page of the article of the Ehrenfests as an image.

**Decisions for the lead, with a recommendation.**
1. **Nine sections as in section 5.** Recommended: yes. If eight are wanted, join 35.3 with 35.4 before wave 1.
2. **Later comment.** The Ehrenfests in 35.5, Hertz and the note of 1910 in 35.9, both labeled; no tenth section. Recommended: yes.
3. **A small source task before wave 1** (one sonnet agent): Boltzmann's paper of 1884 on ensembles (names, pages, what it proves); the sections of *Gastheorie* II that Einstein cites; the year of issue of the Ehrenfests' article. Recommended: yes. Without it 35.1 and 35.4 say nothing on the paper of 1884.
4. **Meyer's number.** Chapters 34 and 35 use one page. Recommended: the full account in Chapter 34, two sentences and a reference in 35.9.
5. **Persons.** Add P. Hertz as supporting; O. E. Meyer and Boltzmann need no sheet. Recommended: yes.
6. **Images.** Einstein's two portraits and the page of the Ehrenfests need a check of rights (the death year of T. Ehrenfest is not in our reports). Recommended: in the image task; without a clear result use neither.
7. **Order with Chapter 34.** 35.1 to 35.8 do not need its text. 35.9 needs its note on Meyer, and the head needs its last page. Recommended: start waves 1 and 2 before Chapter 34 is complete.
8. **Status line.** Settled. `ch35-gibbs.md` had the first line "STATUS: IN WORK" because its `assemble_and_check.py` had been run again as a check. The lead confirmed on 2026-12-22 that the report is complete; the line is COMPLETE and the copy in PART 39 is final. Do not run that script again: it removes the corrections of section 10.
