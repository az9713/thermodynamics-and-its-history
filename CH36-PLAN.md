# Chapter 36 plan: Light quanta and the failure of equipartition

Written 2026-12-22 by `ch36-plan`. Sources: `EVIDENCE.md` PART 41 (REPORT 41.1 modes, 41.2 quanta, 41.3 later, 41.4 lives), `LEDGER.md` L36-M, Q, F, V, `LIVES.md` "Chapter 36 persons". Numbers of this plan: `code/ch36/plan_numbers.py` (PASS).

## 1. The question and the claim

**Question.** Equal shares of energy, applied to radiation, give an infinite total. Which premise fails, and what does the measured law say about light?

**Claim of the chapter.**
1. The infinite total has two printed origins in 1905 that do not cite each other. Einstein (signed 17 March, issued 9 June) uses resonators. Rayleigh (signed 6 May, issued 18 May) counts modes.
2. Four answers are given between March 1905 and Easter 1906 (the date of Planck's preface). Rayleigh: the law of equal shares fails in these extreme cases. Jeans: the law holds, but the exchange with the fast vibrations is so slow that the state is not reached, and $h=0$. Planck: finite elementary regions, $h$ not zero. Einstein: keep the measured law and ask what its entropy says.
3. Einstein's result of 1905 holds in the range of Wien's formula. The volume enters the entropy as it does for $n=E/h\nu$ independent points. This is a comparison ("so, wie wenn"), not a proof that light consists of such points.
4. In 1906 whole multiples of $h\nu$ are shown to be sufficient for Planck's law. In 1908 Lorentz accepts Planck's theory as the only tenable one, after the objection that soot and platinum black do not glow at room temperature.
5. In 1909 Planck's law gives fluctuations of two terms. One is that of independent quanta, one that of interfering waves. No equations that hold both are found.

## 2. Story line

**From the end of Chapter 35.** Section 35.9 ends with the paper of 27 March 1904 and with its last question: is a space full of radiation a system of the assumed kind? The head of Chapter 36 repeats this question in its own words. It does not depend on the text of 35.9.

1. **36.1.** Bern, 17 March 1905. Einstein lets gas molecules, electrons and resonators exchange energy. Equal shares give $u_\nu\propto\nu^2T$ and an infinite total.
2. **36.2.** April to July 1905. Rayleigh and Jeans count the vibrations of the ether in a cube. Rayleigh's coefficient is eight times Planck's; Jeans finds the reason on 7 June. Rayleigh says that the law of equal shares fails.
3. **36.3.** Jeans keeps the law and gives up the equilibrium. For Jeans the true value of $h$ is zero. Planck answers in the book of 1906.
4. **36.4.** Back to 17 March 1905, second part of the same paper: the law of experiment is taken as given, and its entropy is read backward. The chapter says that it goes back by twelve weeks (issue 9 June against 17 March).
5. **36.5.** The consequence for single acts: Stokes's rule, the electrons that light sets free, ionization. Lenard's measurements of 1902 and Lenard's other reading.
6. **36.6.** March 1906: Planck's resonator needs energies in whole multiples. Planck to Einstein, 6 July 1907: the quantum belongs to emission and absorption, not to the vacuum.
7. **36.7.** Rome, 8 April 1908: Lorentz derives the law of Rayleigh and Jeans from the most general mechanics of the time and does not decide. Lummer and Pringsheim answer that black bodies at 300 degrees absolute would have to give at least one sixth of the visible light of a black body at the melting point of steel; soot and platinum black do not glow. On 19 July Lorentz accepts Planck's theory.
8. **36.8.** January 1909: the energy fluctuation with two terms. Ritz disagrees on the arrow of time.
9. **36.9.** Salzburg, 21 September 1909: the mirror that is pushed by radiation. Planck, Stark, Rubens and Einstein speak in one room.

**To the opening of Chapter 37.** Einstein's footnote of January 1909 (p. 189) says that the motions of the mirror are "durchaus analog" to the Brownian motion of suspended particles. Chapter 37 begins with those particles. The hand-over names the question only: can such pushes be seen, and can they count the molecules?

## 3. Boundaries (exact)

| Subject | Belongs to | Chapter 36 does |
|---|---|---|
| Fourth power law, displacement law, Wien's law, relation resonator to field | 33: (33.121), (33.181), (33.241), (33.421) | cites; does not prove again |
| Entropy of a resonator and of radiation in Wien's range | 33: (33.430) to (33.433) | cites; proves only the step with the volume (36.4) |
| Rayleigh 1900 and the $\lambda^{-4}T$ form without coefficient; lattice count of positive triples | 34: (34.1) to (34.4) | cites the bounds (34.2); adds constant, polarization, boundary conditions, total |
| Planck's formula, count of energy elements, $h$, $k$ | 34: (34.121), (34.241), (34.242), (34.361) | cites |
| Planck's book of 1906 | 34, except pp. 177–179 | pp. 177–179 in 36.3 (REPORT 40.2) |
| Canonical law, spread of the energy, Einstein 1902 to 1904 | 35: (35.61), (35.121), (35.181), (35.361) | cites. The papers of 1909 do not use (35.121); only the modern proof does |
| Brownian motion, displacement law, thesis, Perrin, counts of molecules | 37 | one sentence of analogy; one sentence on the values of the elementary charge that Einstein compares in 1909 |
| Einstein 1907 on specific heats, its canonical sum, Nernst, solids | 38 | 36.6 owns the mean energy from the count and the proof of necessity; no solids |
| Brussels 1911, Poincaré's proof | 39 | one labeled sentence of later knowledge at most |
| Relativity | no chapter | the invariance of $I/\nu^3$ is a stated premise in 36.9 |

## 4. Why nine sections

There are nine separate results, and each has its own proof or its own finding: infinite total from resonators; count of modes; slow exchange; entropy and volume; the single act; whole multiples; the decision of 1908; two terms in the energy; two terms in the momentum. With about 5,000 words each, a smaller number would join two proofs with different premises.

**Why Einstein's paper is in two places.** Sections 1 and 2 of the paper lead to the infinite total. Sections 3 to 9 take the measured law as given. Between the signature and the issue come the letters of Rayleigh and Jeans. The order 36.1, 36.2, 36.3, 36.4 puts the three failures of equal shares together and then the way out. If the lead wants the paper in one piece, 36.4 and 36.5 can move behind 36.1; the tags must then be changed before wave 1.

## 5. The nine sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 36.1 | (36.1)–(36.60) | 361-n | `ep361_resonators.py` | `ch36/ep361.md` |
| 36.2 | (36.61)–(36.120) | 362-n | `ep362_modes.py` | `ch36/ep362.md` |
| 36.3 | (36.121)–(36.180) | 363-n | `ep363_slow.py` | `ch36/ep363.md` |
| 36.4 | (36.181)–(36.240) | 364-n | `ep364_volume.py` | `ch36/ep364.md` |
| 36.5 | (36.241)–(36.300) | 365-n | `ep365_electron.py` | `ch36/ep365.md` |
| 36.6 | (36.301)–(36.360) | 366-n | `ep366_multiples.py` | `ch36/ep366.md` |
| 36.7 | (36.361)–(36.420) | 367-n | `ep367_lorentz.py` | `ch36/ep367.md` |
| 36.8 | (36.421)–(36.480) | 368-n | `ep368_energy.py` | `ch36/ep368.md` |
| 36.9 | (36.481)–(36.540) | 369-n | `ep369_mirror.py` | `ch36/ep369.md` |

Chapter head: notes 360-n. Scripts: `code/ch36/`.

**Rule for the numbers.** Five tags are fixed: (36.1), (36.61), (36.181), (36.301), (36.421). Each is the first numbered display of its section, so it cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words.

Short names: E05 = Einstein, Ann. d. Phys. (4) 17, 132–148. E06 = Ann. d. Phys. (4) 20, 199–206. E09a = Phys. Z. 10, 185–193. E09b = Phys. Z. 10, 817–826. L02 = Lenard, Ann. d. Phys. (4) 8, 149–198. J05 = Jeans, Phil. Mag. (6) 10, 91–98.

### 36.1 Bern, 17 March 1905. No definite share

**Question.** What does the law of equal shares say about radiation that stands in equilibrium with matter?

**Persons.** Einstein (core; sheet REPORT 41.4); Planck (author of the resonator relation).

**Sources.** E05, pp. 133–137 (§§ 1, 2) and p. 148 (signature); REPORT 41.2. Receipt 18 March, issue 9 June 1905. The Introduction (pp. 132–133) belongs to 36.4; here one sentence at most.

**Content.** The space with reflecting walls, gas molecules, free electrons and bound electrons ("Resonatoren"). Mean energy $(R/N)T$ of a resonator that moves in one line. Planck's relation of 1900 for the resonator in the field (33.421), with Einstein's assumption of disorder (note 2, p. 135). The law, and the sentence that "von einer bestimmten Energieverteilung zwischen Äther und Materie nicht die Rede sein kann" (p. 136). Section 2: Planck's formula for large $T/\nu$ goes over into the same form, so $N$ follows from two radiation constants. The print says that this is independent of Planck's theory "bis zu einem gewissen Grade" (p. 136).

**Proofs and premises.**
- Original: resonator with mean energy $kT$; no net gain or loss from the field; so $u_\nu=8\pi\nu^2kT/c^3$; the integral over all $\nu$ diverges. Fixed tag (36.1).
- Premises: classical law of equal shares for a resonator that also radiates; resonators of each frequency; (33.421) from Maxwell's equations with disordered radiation; the total is the sum over all frequencies.
- Gap: equal shares were proved for collisions with the gas; the print applies them to a body that also exchanges energy with the field. Name it.
- The step to $N$: $N=8\pi R\beta/(\alpha c^3)$. It uses the measured law at long waves only, and the law (36.1) there.

**Numbers.** $N=6{,}17\cdot10^{23}$ and $1/N=1{,}62\cdot10^{-24}$ g, as printed. The printed $\alpha=6{,}10\cdot10^{-56}$ gives $6.17\cdot10^{22}$; the printed result needs $10^{-57}$. This book's example: at 300 degrees the law (36.1) summed only up to the frequency of 0.5 µ gives 2.71 erg/cm³ against $5.72\cdot10^{-5}$ erg/cm³ from Planck's formula for all waves, a ratio of 47 000.

**Ends with.** The total has no limit. In England the same total is found in the same spring, by a count of waves.

**Do not claim.** That E05 counts modes, or names Rayleigh or Jeans. That E05 speaks of a "catastrophe". Priority. That § 2 is free of Planck's theory without the limit of the print. Length: about 3,500 words are enough.

### 36.2 London and Terling Place, 13 April to 13 July 1905. The factor 8

**Question.** How many vibrations can the ether in a box carry, and how much energy does the law of equal shares give to them?

**Persons.** Rayleigh (core); Jeans (supporting).

**Sources.** Rayleigh, Nature 71, 559 (issue 13 April); Jeans, Nature 71, 607 (27 April; only what is needed to understand Rayleigh's answer); Rayleigh, Nature 72, 54–55 (signed 6 May, issue 18 May); J05, § 10, postscript of 7 June, pp. 97–98; Rayleigh, Nature 72, 243–244 (Terling Place, Witham, 7 July, issue 13 July). REPORT 41.1. London is the place of issue of *Nature*; Terling Place is the dateline of 7 July. The letter of 6 May prints no place.

**Content.** Rayleigh counts points of a cubic lattice, first for a string, then for a cube. The result (9), $128\pi e\lambda^{-4}d\lambda$, with $e$ the kinetic energy of one mode. "This result is eight times as large as that found by Planck." Rayleigh writes of "not having succeeded in following Planck's reasoning". The total "would be infinite"; "we must admit the failure of the law of equipartition in these extreme cases". Jeans: positive integers only. Rayleigh: "I hasten to admit the justice of this correction."

**Proofs and premises.**
- Original: $R^2=\xi^2+\eta^2+\zeta^2$, $f=aR/2l$, points in the whole shell $4\pi R^2dR$. The error: a standing wave with $-\xi$ is the same wave as with $\xi$, so one octant counts. Then $8\pi k\theta\lambda^{-4}$.
- This book's exact count. Cube of side $\ell$ with perfectly conducting walls. A vibration is a triple of integers $\ge0$, with two independent polarizations if all three are positive, one if exactly one is zero, none if two are zero. With (34.2): $\mathcal N(\nu)=\frac{8\pi V\nu^3}{3c^3}+O(\nu^2)$. The writer proves the main term and this bound. The leading parts of order $\nu^2$ cancel between the triples with positive numbers and those with one zero: $2(\pi R^3/6-3\pi R^2/8)+3\pi R^2/4=\pi R^3/3$ with $R=2\ell\nu/c$. Show this as a remark, without a bound for the rest. Fixed tag (36.61).
- Premises: Maxwell's equations in empty space; cube; perfect conductor; wavelength small against the side. For other shapes the main term is a later theorem (Weyl, 1912): one labeled sentence, no proof.
- Then the canonical law: each mode has two squares, so $kT$ (cite 28.423, 35.61). Equation (36.1) returns, now without resonators.
- The infinite total: Rayleigh's words, "an inevitable consequence of applying the law of equipartition to a uniform structureless medium".

**Numbers.** Exact count: 1027 modes for $2\ell\nu/c=10$ against 1047.2; 130 751 against 130 899.7 for 50; ratio 0.99989 for 200. Rayleigh's remark that $N$ would come out eight times too large: $8\times2.76\cdot10^{19}=2.2\cdot10^{20}$ per cm³.

**Ends with.** Rayleigh, 13 July: "there must be some limitation on the principle of equi-partition". Jeans does not accept this.

**Do not claim.** That Rayleigh wrote the infinite total only in July. That Jeans alone found the law. That Rayleigh counted polarization wrongly: the error is the sign of the integers. That anyone in these letters names Einstein.

### 36.3 London, 27 April 1905, to Munich, Easter 1906. Slow exchange and h = 0

**Question.** Can the law of equal shares be true and the infinite total still never be seen?

**Persons.** Jeans (supporting); Rayleigh, Planck (core).

**Sources.** Jeans, Nature 71, 607; 72, 101–102 (signed 20 May, issue 1 June); J05, §§ 1–9 (main text of March 1905, by its own footnote) and p. 98; Nature 72, 293–294 (27 July); abstract, Nature 72, 261–262. Rayleigh's objections, Nature 72, 55. Planck, *Vorlesungen* (1906), pp. 177–179, REPORT 40.2; preface "München, Ostern 1906". London is the place of issue of *Nature*. J05 names Jeans as a Fellow of Trinity College; no letter read here prints a dateline of Jeans.

**Content.** Final ratio of the energies of matter and ether $5:\infty$. Slow vibrations reach their share "after a moderate time"; for the quick ones "millions of years would hardly suffice for any perceptible change". Three stages (J05, p. 97). Rayleigh: a small opening, and the thermopile: "Why, then, does the thermopile not itself shine in the dark?" Jeans, 27 July: Planck's formula is right only for $\varepsilon\to0$; "the true value of h is h=0"; the author's own law "cannot possibly agree with experiment", because the radiation is not in equilibrium. Planck: "Einer solchen Annahme kann ich mich aber nicht anschließen."

**Proofs and premises.**
- Original: Jeans's estimate that the change of a fast vibration vanishes "to the same order as $e^{-n}$", $n$ the time of the encounter divided by the period. It is stated, not proved in the pages read.
- Modern model: an oscillator at rest, force $F_0/(1+t^2/\tau^2)$. The energy taken is $(\pi F_0\tau)^2e^{-2\omega\tau}/2m$. Premises: linear oscillator at rest before; one smooth encounter; the force does not depend on the oscillator. The exponential needs a force that is analytic in a strip; a force with a jump gives a power of $1/\omega$. Give this as the limit of Jeans's argument.
- Planck's formula with $h\to0$ at fixed $\nu$ and $T$: $U\to kT$. Order of the limits: at fixed $h$, $U/kT\to0$ for $\nu\to\infty$. So $h\to0$ does not commute with the sum over $\nu$.
- What the two views need. Jeans: equal shares and no equilibrium. Then the spectrum depends on how long the space was closed; Rayleigh says this on 18 May. Kirchhoff's universal function would lose its basis (Chapter 33).

**Numbers.** At 0.5 µ and $\tau=10^{-13}$ s: $\omega\tau=377$ and $e^{-2\omega\tau}=10^{-327}$ (this book's example; $\tau$ is chosen). Jeans's ratio $4\pi/(243\cdot10^7)=5.17\cdot10^{-9}$, printed $5\times10^{-9}$. Jeans's $R=9{\cdot}3\times10^{-17}$ is 0.67 of the modern constant and follows from the value of the number of molecules that J05 uses.

**Ends with.** Planck's open question of 1906 (p. 179): the element of action must also have a direct meaning in electrodynamics. The chapter then goes back to 17 March 1905 with one plain sentence.

**Do not claim.** That Jeans denied Planck's formula as a description of the measurements. That the passage "takes" a stated number of years: Jeans gives a lower limit in words. That the model proof is Jeans's.

### 36.4 Bern, 17 March 1905. The volume in the entropy

**Question.** If the measured law is taken as given, what does its entropy say about light?

**Persons.** Einstein; W. Wien (author of the law); Boltzmann (principle).

**Sources.** E05, pp. 132–133 (Introduction), 137–144 (§§ 3–6). REPORT 41.2.

**Content.** The Introduction: matter is described by a finite number of quantities, light by continuous functions; the wave theory "wird wohl nie durch eine andere Theorie ersetzt werden" for optical averages; for emission and absorption localized "Energiequanten". Section 3: entropy as a sum over frequencies. Section 4: the entropy in Wien's range. Section 5: $W=(v/v_0)^n$ for $n$ independent points. Section 6: the comparison and the central sentence (p. 143), quoted in full with its limit ("von geringer Dichte (innerhalb des Gültigkeitsbereiches der Wienschen Strahlungsformel)") and with "so, wie wenn".

**Proofs and premises.**
- $1/T=\partial\varphi/\partial\rho$ gives the entropy density in Wien's range; in modern letters this is the entropy that Planck had written in 1899 (33.430). Say that the comparison is this book's.
- Section 5 of the print: $S=\varphi(W)$ and independent systems, $W=W_1W_2$, give $\varphi(W_1W_2)=\varphi(W_1)+\varphi(W_2)$, so $S-S_0=k\ln W$. Gap: this needs $\varphi$ continuous or monotonic, which the print does not state. Then $n$ independent points, each with a uniform chance over $V_0$: $W=(V/V_0)^n$ and $S-S_0=kn\ln(V/V_0)$. Premises: independence and uniform chance; the law of motion of the points plays no part. The comparison of this with (36.181) gives $n=E/h\nu$.
- At fixed energy $E$ and fixed narrow band: $S-S_0=(E/\beta\nu)\ln(V/V_0)$. Fixed tag (36.181). With $S-S_0=k\ln W$: $W=(V/V_0)^{E/h\nu}$.
- Premises: Wien's formula; the entropy is additive over frequencies and over the volume; the band and the frequency do not change (this is no compression by moving walls: these change $\nu$); the entropy of a state with all energy in $V$ is read as the logarithm of the chance that it occurs by itself.
- Gaps to name: (a) the reading of $W$ for radiation; (b) $E/h\nu$ need not be an integer; (c) independence is read from the form of $W$; a power law does not exclude other models; (d) nothing here says how large a quantum is.
- Limit, this book's: with Planck's formula $\partial S/\partial V$ at fixed $E$ is smaller by the factor $\ln(1+\bar n)/\bar n$, $\bar n=1/(e^{h\nu/kT}-1)$. It is 0.995 for $\bar n=0.01$ and 0.69 for $\bar n=1$. So the independence ends with Wien's range.
- Modern statement, labeled: a number of quanta with the distribution of the modes goes over to Poisson's law for $\bar n\to0$, and each quantum is in $V$ with the chance $V/V_0$.
- Mean quantum in Wien's range $3kT$ against $\tfrac32kT$ for a molecule (print p. 143). With Planck's formula 2.70 $kT$ (this book).

**Numbers.** $2.54\cdot10^{11}$ quanta in 1 erg at 0.5 µ. For 10 quanta and half of the volume $W=1/1024$.

**Ends with.** "so liegt es nahe, zu untersuchen, ob auch die Gesetze der Erzeugung und Verwandlung des Lichtes" are of this kind (pp. 143–144; complete the quotation from the page).

**Do not claim.** That Einstein proved light quanta. That the result holds for all densities. That E05 uses "Photon": "Lichtquant" stands first on p. 144. That Wien's formula is exact.

### 36.5 Kiel 1902 and Bern 1905. One quantum, one electron

**Question.** What must be seen in single acts of light and matter if light is exchanged in portions $h\nu$?

**Persons.** Einstein; Lenard (supporting); Stark (ionization, brief); Stokes (name of the rule).

**Sources.** L02 (signed Kiel, received 17 March, issue 29 April 1902), pages read: 149, 150, 162–170, 175, 176, 184, 198 and plate; E05, pp. 144–148 (§§ 7–9). REPORT 41.2. The letters of Einstein and Lenard, 1905 and 1909: secondary, REPORT 41.4, T4.

**Content.** Lenard's finding as four items: measurement equation (stopping potential), data (Tables VIII, IX, X, XVIII), inference (velocity does not depend on the intensity), uncertainty (what was not measured: no frequency on the pages read). Lenard's reading: the light only triggers a motion that is already in the atom (pp. 150, 169–170). Einstein's reading: one quantum gives its energy to one electron. Side by side, no verdict from these data.

**Proofs and premises.**
- Stokes's rule: one quantum in, one quantum out, no other energy: $h\nu_2\le h\nu_1$ (pp. 144–145). Two exceptions that the print names: many quanta at one time; radiation outside Wien's range.
- Photoelectric equation: $\Pi\varepsilon=h\nu-P$; for a gram-equivalent $\Pi F=R\beta\nu-P'$. Premises: one quantum, one electron; the whole energy goes over; $P$ the least work at the surface; the contact potential is counted correctly. The prediction: a straight line with a slope that does not depend on the substance. It is a prediction in 1905, not a result.
- Independence of the intensity: more light, more electrons, same greatest energy. Einstein's condition: each quantum acts independently.
- Ionization: $R\beta\nu\ge J$; number of ionized gram-molecules $j=L/R\beta\nu$ if each absorbed quantum ionizes one molecule (pp. 147–148).

**Numbers.** 4,3 V as printed for $\nu=1{,}03\cdot10^{15}$ and $P'=0$; recomputed 4.34 V. Slope $4.21\cdot10^{-15}$ V s, modern $4.136\cdot10^{-15}$. Ionization at 1,9·10⁻⁵ cm: $6{,}4\cdot10^{12}$ erg, in volts 6.65; Stark's 10 V gives $9{,}6\cdot10^{12}$, a ratio of 1.50. Range of intensity in L02: 67 to 1 for the carbon arc (print: about 70). Printed errors on pp. 144, 146, 147: list them once in a note.

**Ends with.** A line that nobody has yet drawn. The author returns to Planck's theory a year later.

**Do not claim.** That Lenard measured the dependence on the frequency as a line. That Lenard's data prove the quantum. That the Nobel Prize was for E05 (outside the chapter). On Lenard's later acts: one labeled sentence at most, with the source of REPORT 41.4. On Stark's later acts: nothing, because no source was read.

### 36.6 Bern, March 1906. Whole multiples

**Question.** What does Planck's own theory assume about the energy of a resonator?

**Persons.** Einstein; Planck.

**Sources.** E06 (signed Bern, March 1906; received 13 March). REPORT 41.3. Planck to Einstein, 6 July 1907: secondary, with variants (REPORT 41.4, T3).

**Content.** In 1905 Planck's theory had seemed to be a "Gegenstück" to the author's; now it uses the light-quantum hypothesis implicitly (p. 199). Section 1: entropy of $n$ resonators from the author's general theory; continuous energies give (36.1); whole multiples of $(R/N)\beta\nu$ give Planck's count (34.241). The postulate (p. 202). The second postulate (p. 203): the mean energy in the field is still taken from Maxwell's theory, although that theory is not applicable. Section 2: the Volta effect and the photoelectric threshold, a prediction. The letter of 1907: Planck looks for the quantum of action at absorption and emission, not in the vacuum.

**Proofs and premises.**
- Continuous: volume of the shell $H^{n-1}\Delta H/(n-1)!$, so $U=kT$.
- Whole multiples: number of tuples with sum $P$ is $(n+P-1)!/P!(n-1)!$; $U=\varepsilon/(e^{\varepsilon/kT}-1)$. Fixed tag (36.301) gives the mean energy and the premises. Compare with (34.242): there Planck counts distributions; here each allowed tuple has equal weight. State that equal weight is a new premise.
- **Sufficient, not necessary.** The print says "müssen" (p. 202); the argument shows sufficiency. Modern proof of necessity, labeled: if $U(T)$ has Planck's form for all $T>0$ and the states have a fixed weight with the canonical law, then the Laplace transform of the weight is $C e^{-aE_0}/(1-e^{-\varepsilon/kT})$, and by uniqueness the weight sits in equal amounts at $E_0+n\varepsilon$. Premises: canonical law, weight independent of $T$, all $T$. Poincaré and the year 1911: Chapter 39.
- Volta: two metals, $V_{12}=(R\beta/F)(\nu_2-\nu_1)$. Premise: threshold frequencies and work at the surface as in 36.5.

**Numbers.** 3 resonators and 4 elements: 15 tuples. $h\nu/kT=5$: $U/kT=0.0339$, 99.3 per cent of the resonators have no energy. The constant 4,2·10⁻¹⁵ (print), recomputed $4.21\cdot10^{-15}$: 1 volt for $2.4\cdot10^{14}$ per second.

**Ends with.** Planck's letter, 6 July 1907. Two years later both speak in one room (36.9). Before this, Lorentz tries to do without the quantum.

**Do not claim.** That E06 proves necessity. That E06 speaks of free localized quanta: its summary speaks of emission and absorption. Solids (Chapter 38). An argument on the word "Lichtquant" in the letter of 1907: the quotations differ there.

### 36.7 Rome, 8 April, to Leiden, 19 July 1908. The only tenable theory

**Question.** Does the law of Rayleigh and Jeans follow also from the electron theory in its most general form, and what decides against it?

**Persons.** Lorentz (supporting); Lummer, Pringsheim, W. Wien (to be added as supporting); Jeans; Einstein (letters of 1909).

**Sources.** Lorentz, lecture of 8 April 1908, Atti (Rome, 1909), pp. 145–165: images of pp. 155, 158, 159, 161, 162, 164; the rest in machine text. Lummer and Pringsheim, Phys. Z. 9, 449–450 (Breslau, May 1908, received 1 June, issue 15 July). Lorentz, Phys. Z. 9, 562–563 (Leiden, 19 July, received 21 July). REPORT 41.1. Letters Wien to Lorentz 17 May 1908, Lorentz to Wien 6 June 1908 and 12 April 1909, Einstein and Lorentz 1909: quoted by Kox 2013 (REPORT 41.4, T7, T8), secondary.

**Content.** Gibbs's canonical ensemble for matter and ether together; field in Hamilton's form; positive integers $u,v,w$ and two directions; law (16). Page 161: the escape that the theorem does not apply to the ether is closed. Page 162: the maximum of the measured curve would be "illusoire". Page 163: no decision. The answer from Breslau: steel melts at 1600 to 1700 degrees absolute; a black body at 300 degrees would have at least one sixth of the visible radiation of that temperature, so soot and platinum black would glow in a room. The formula is called "Jeans-Lorentzsche"; Rayleigh is not named. Lorentz on 19 July: "muß ich die Plancksche Theorie als die einzig haltbare betrachten" (take the full sentence from the page). The remaining difficulty (p. 563): free electrons in metals also absorb long waves. The added note in the Atti (p. 164): polished silver at 15 °C. Then 1909: Lorentz to Einstein, 6 May: no individuality of the quanta during propagation.

**Proofs and premises.**
- Original: each coordinate of the field has the mean energy $\Theta/2$; the count of (36.61); $F=16\pi\alpha T/3\lambda^4$, which is $8\pi kT/\lambda^4$ with $\alpha=3k/2$.
- Gap: the system has infinitely many coordinates. Lorentz replaces it by one with $n$ coordinates and treats the real one as the limit (p. 157). The limit is not proved. State what fails: for $n\to\infty$ at fixed total energy the energy per coordinate goes to zero, and at fixed $T$ the energy has no limit. This is a statement of this book.
- The test as a proof: (a) the law is linear in $T$ at each wavelength; (b) Kirchhoff's law with a measured absorption; (c) so a body at 300 degrees must send out at least 300/1700 of the visible light of a body at 1700 degrees with the same absorption; (d) it does not. Premises: thermal equilibrium at each visible wavelength; the absorption is measured. Jeans's escape denies the first premise. Say so: the test decides against equal shares in equilibrium, and Lorentz's print treats the slow exchange separately (p. 563).

**Numbers.** 1700/300 = 5.67, print "6ten Teil". $(15/0.5)^4=810\,000$, print 800 000. Silver: $E_1/E_2=1/51.1$, print 1/50. Absorption not less than 0,99999 (print; no uncertainty printed).

**Ends with.** Lorentz to Wien, 12 April 1909: no more doubt that only Planck's energy elements lead to the right formula, which can still be understood in different ways. Which way? Einstein had asked this in January.

**Do not claim.** That Lorentz in Rome chose Jeans. That Lummer and Pringsheim alone changed Lorentz's mind: the print names Wien's letter. That Lorentz accepted light quanta. The words "ultraviolet catastrophe" as a term of 1908.

### 36.8 Bern, January 1909. Two terms

**Question.** If Planck's law is exact, how much does the energy in a small part of the space go up and down?

**Persons.** Einstein; Ritz (to be added, brief); Laub (brief); Lorentz, Jeans, Planck (named in the print).

**Sources.** E09a (signed “Bern, Januar 1909”, received 23 January, issue 15 March 1909), pp. 185–189, 191–193. Ritz, Phys. Z. 10, 224–225 (Göttingen, February 1909, received 24 February). Ritz and Einstein, Phys. Z. 10, 323–324 (Zürich, April 1909, received 13 April). REPORT 41.3. Life: habilitation, REPORT 41.4.

**Content.** Situation: an application that was deferred in October 1907, Privatdozent in Bern from 27–28 February 1908, joint papers with Laub in 1908. The critique of $W$ (p. 187): the probability must be a fraction of time. The principle read backward (p. 188). The formula (p. 189). The caveat of p. 191 in full: the quantum theory does not follow from Planck's law, it is "die einfachste Interpretation". The dimensional argument on $h$ and $\varepsilon^2/c$ with three missing decimals (p. 192): two sentences. No equations found (p. 193). Ritz: direction of time; the joint note states the difference and does not remove it. The momentum formula of pp. 189–190 goes to 36.9; here one sentence.

**Proofs and premises.**
- Original: $dW\propto e^{S/k}dE$; expansion to second order; $\langle\Delta E^2\rangle=-k/\sigma''$; $\sigma''$ from Planck's formula. Fixed tag (36.421): $\langle\Delta E^2\rangle=\big[h\nu u_\nu+c^3u_\nu^2/8\pi\nu^2\big]V\,d\nu$.
- Premises: the small space has its own entropy, additive with the rest; $V\gg\lambda^3$; second order; the band is narrow and $V^{1/3}d\nu/c$ is large (not printed).
- The same from (35.121), $kT^2\,\partial E/\partial T$: this book's second route. The print does not use it.
- Modern proof: $Z=8\pi\nu^2Vd\nu/c^3$ independent modes, each with variance $(h\nu)^2(\bar n+\bar n^2)$. Limit: for a sharply cut part of a space the modes are not independent; the formula is the leading term.
- First term alone: Poisson's law for $E/h\nu$ quanta; Wien's formula gives this term only. Second term alone: $E^2/Z$, random waves; the law (36.1) gives this term only. Einstein gives the second by dimensions; the modern proof for complex Gaussian amplitudes takes three lines.
- The sum has the form of two independent causes. This does not prove two causes.

**Numbers.** At 0.5 µ and 1700 degrees: first/second $=e^{h\nu/kT}-1=2.87\cdot10^7$. Equal terms at $h\nu/kT=\ln2$, that is $\bar n=1$. For 1 mm³ and a band of 1 per cent (this book's example): $2.0\cdot10^9$ modes, 70 quanta, relative root mean square 0.12 from the first term, $2.2\cdot10^{-5}$ from the second.

**Printed errors.** One sign slip in two formulas (pp. 188–189); "kleine Werte von ν/T" (p. 188). In a note, not as a story.

**Ends with.** The joint note, received 13 April 1909. In September the author has to speak before the physicists of the German language.

**Do not claim.** That E09a uses the formula of 1904. That the quantum follows from Planck's law. That Ritz speaks on quanta. That the letters to Lorentz show another view than the prints unless the text says "in English translation, secondary".

### 36.9 Salzburg, 21 September 1909. The mirror

**Question.** What pushes a mirror in a space that is full of radiation, and does Planck's quantum live in the light or in the matter?

**Persons.** Einstein, Planck; Stark, Rubens (brief); H. Ziegler (named speaker only).

**Sources.** E09b, pp. 817, 820–826 (talk on Tuesday, 21 September, third session, 3 p.m., chair Voigt, p. 778; received 14 October, issue 10 November); E09a, pp. 189–190. REPORT 41.3.

**Content.** Thesis: a "Verschmelzung von Undulations- und Emissionstheorie des Lichtes" (p. 817). "Der Elementarvorgang der Strahlungsemission scheint gerichtet zu sein" (p. 821). The plate between gas and radiation (p. 823). The formula for the momentum (p. 824). The picture of singular points, and its author's statement that it has no value until it leads to an exact theory. The discussion in the order of the print: Planck, Ziegler, Stark, Rubens, Planck, Stark, Einstein. Planck: "Das scheint mir ein Schritt, der in meiner Auffassung noch nicht als notwendig geboten ist." Interference over hundreds of thousands of wavelengths. Einstein: quanta that do not act on each other are not possible.

**Proofs and premises.**
- Original: $\langle\Delta^2\rangle=2\Gamma\tau\,kT$ for the momentum $\Delta$, from a steady mean square of the speed. Premises: $\langle w\Delta\rangle=0$; $\tau$ long against the correlation time and short against $m/\Gamma$; the plate obeys equal shares although the radiation does not; $w\ll c$.
- **The friction is not derived in either print** ("der Kürze halber", January, p. 190). This book proves $\Gamma=\frac{3}{2c}\big[u_\nu-\frac\nu3\frac{du_\nu}{d\nu}\big]A\,d\nu$. Premises: isotropic radiation; $I/\nu^3$ is the same in both frames (from relativity, stated); perfect reflection in the band; first order in $w/c$; both faces.
- With Planck's law: $\langle\Delta^2\rangle=\frac1c\big[h\nu u_\nu+\frac{c^3u_\nu^2}{8\pi\nu^2}\big]A\,\tau\,d\nu$.
- Second proof, this book's, without the equal shares of the plate: independent modes on both faces, $2h\nu\cos\vartheta/c$ for each quantum, variance $\bar n(\bar n+1)$; integral of $\cos^3$ over the half sphere is $\pi/2$. Same result. This answers in part Planck's objection that the bridge from matter to radiation is missing; label this as later.
- Check with (36.421): the same bracket. Say that the bracket is the same and the two derivations are different.

**Numbers.** The print has 6,5·10⁷ for the ratio of the terms (pp. 822, 824); recomputed $2.87\cdot10^7$; origin unknown. $10^5$ waves of 0.5 µ are 5 cm. Momentum of one quantum at 0.5 µ: $1.3\cdot10^{-22}$ g cm/s.

**Ends with.** No equations that hold both terms. The motions of the mirror are, in the words of January, "durchaus analog" to the Brownian motion. Chapter 37 asks what such motions count.

**Do not claim.** That the lecture prints the formula for the energy: it says only that another consideration gives corresponding results. That Planck denied quanta: Planck stressed their necessity in matter. That Planck and Einstein met here for the first time: not searched. "Wave-particle duality" as a term of 1909. Relativity as a subject.

## 6. Dependencies and waves

- **Wave 1, in parallel:** 36.1, 36.2, 36.4, 36.6, 36.8. They need only the frame and finished chapters.
- **Wave 2, in parallel:** 36.3 (after 36.2), 36.5 (after 36.4), 36.7 (after 36.2), 36.9 (after 36.8).
- 36.7 cites 36.3 for the slow exchange. This is a citation by section and content, so both can be written in wave 2.
- 36.8 uses (35.121), which is fixed. No section needs the text of 35.9.
- The head (`ch36/CH36-FRAME.md`) is ready. The assembly compares it with the last page of Chapter 35.

## 7. Ties: what is proved

| Tie | Kind | Document | Access |
|---|---|---|---|
| Rayleigh and Jeans | dispute in print, both directions, by name | Nature and Phil. Mag., 13 April to 27 July 1905 | image |
| Planck to Einstein, 6 July 1907 | letter | Straumann 2005; Hentschel (variants) | secondary |
| Planck, Stark, Rubens, Einstein | meeting in person | Phys. Z. 10, 825–826; programme p. 778 | image |
| Einstein and Lenard, 16 November 1905; 5 June (or 5 May) 1909 | letters, both directions | Kleinert and Schönbeck 1978 | secondary |
| Einstein and Laub | two joint papers, 1908; visit to Bern | Ann. 26, 532–550 | image |
| Einstein and Stark, 1907 to 1909 | letters; postcard 2 December 1908 | museum record; secondary | record |
| Lorentz and W. Wien, 1908 | letters, and print | Phys. Z. 9, 562; Kox 2013 | image; secondary |
| Lorentz against Lummer and Pringsheim | dispute in print, both directions | Phys. Z. 9, 449–450, 562 | image |
| Einstein and Lorentz, 30 March to 23 May 1909 | letters, both directions | Kox 2013 | secondary |
| Einstein and Ritz | dispute in print and joint note | Phys. Z. 10, 185, 224, 323 | image |

**No tie found:** Einstein with Rayleigh or Jeans (no letter searched). E05 does not name them. A citation (Einstein cites Lenard, Planck, W. Wien, Stark) is not a personal relation.

## 8. Images

Rules: `PIPELINE.md` W1b. Candidates: REPORT 41.4, rows I1 to I17. Nothing is downloaded.

| Image | Section | Status |
|---|---|---|
| E05, p. 132, first page (I2) | 36.1 | use |
| E05, p. 143, central sentence; p. 136, printed $\alpha$ | 36.4; 36.1 | to cut from the scan; author died 1955 |
| Einstein at the Patent Office, photograph by L. Chavan (I1) | 36.1 or 36.4 | **lead decides:** REPORT 41.4 says use, `CH35-PLAN.md` section 8 says hold; give the date conflict |
| Rayleigh's letter, Nature 72, p. 54 (I3), and p. 55 | 36.2 | use; crop to Rayleigh's text |
| Jeans, painted by de László, 1924 (I17) | 36.3 | use; caption: after the chapter years |
| L02, a table or the plate | 36.5 | to cut; Lenard died 1947 |
| Lorentz, by Kamerlingh Onnes 1916 (I15) or by Veth about 1895 (I16) | 36.7 | use one; both small |
| Lorentz, Phys. Z. 9, p. 562 (I7) | 36.7 | use; crop |
| E09a, p. 189 (energy formula) | 36.8 | to cut |
| E09b, p. 817 (I4), p. 824, p. 825 (I5) | 36.9 | use; crop p. 817 to Einstein's text |
| E09b, p. 826 (I6); Ann. 26, p. 532 (I8); I9 to I14 | – | hold: Stark died 1957, Laub 1962; others without a dated publication or maker |

**To look for (one image task):** Rayleigh's laboratory at Terling; the Patent Office in Bern; Salzburg about 1909; Leiden and the Breslau institute; portraits of Lummer, Pringsheim, Ritz, W. Wien, Rubens with maker and date. **Not found:** Laub; the Salzburg meeting.

**Figures to draw:** classical law against Planck's at 300 degrees (36.1); one octant of the lattice against eight (36.2); energy given to an oscillator against $\omega\tau$, smooth force and force with a jump (36.3); $\ln(1+\bar n)/\bar n$ against $h\nu/kT$ (36.4); Einstein's straight line for two metals, marked as a prediction (36.5); weights at whole multiples (36.6); a black body at 300 and at 1700 degrees in both laws (36.7); the two terms against $h\nu/kT$ with the crossing at $\ln2$ (36.8); the mirror with both faces (36.9).

## 9. What must not be claimed

1. Priority of Einstein, Rayleigh or Jeans for the infinite total or for the law.
2. That Einstein answers a crisis that others had named: no document of March 1905 read here says so.
3. That the paper of 1905 proves that light consists of quanta, or that its result holds outside Wien's range.
4. That Lenard's data of 1902 confirm the photoelectric equation, or that Lenard agreed or objected in 1905.
5. That Einstein in 1906 proves the whole multiples to be necessary.
6. That Lorentz decided in Rome.
7. That the formula with two terms for the energy was printed at Salzburg, or that it was derived from the formula of 1904.
8. That "photon", "ultraviolet catastrophe" or "wave-particle duality" are words of these years.
9. A motive for any person without a document. "Not opened" is not "missing".
10. The later test of the photoelectric line: one labeled sentence only if a source has been read; none was read. Recommended: leave it to a later chapter.

## 10. Worked exercises, one for each section

1. 36.1: find $\alpha$ from the printed $N$, $\beta$, $R$, and show that the exponent must be −57.
2. 36.2: count the modes of a cube for $2\ell\nu/c\le3$ by hand. (7 triples with all numbers positive, two polarizations each; $3\times4$ with one zero; together 26, against $\pi R^3/3=28.3$ for $R=3$.)
3. 36.3: a force with a jump, $F_0e^{-t/\tau}$ for $t>0$: energy $F_0^2\tau^2/2m(1+\omega^2\tau^2)$. Compare with the smooth force at $\omega\tau=10$.
4. 36.4: find the chance that 10 quanta are all in one half (1/1024) and the volume for which it is $e^{-1}$ ($0.905\,V_0$).
5. 36.5: the light of 0.29 µ sets electrons free with $P=2$ V. Find the stopping potential (2.36 V with the print's constants).
6. 36.6: 3 resonators and 4 elements: 15 tuples; share of tuples in which the first resonator has no element (5/15).
7. 36.7: polished silver at 288 degrees absorbs 1/10. By the law (36.1), what part of the light of a black body at 1473 degrees does it send out? (1/51.1; the print has 1/50.)
8. 36.8: show that both terms are equal for $\bar n=1$; find the wavelength at 1700 degrees (12.4 µ with $h/k=4.866\cdot10^{-11}$).
9. 36.9: show that a spectrum $u_\nu\propto\nu^3$ gives no friction. Explain why.

## 11. Comparison with the page images (2026-12-22, by `ch36-plan`)

| Item | Kind | Page image | Result |
|---|---|---|---|
| "verhält sich in wärmetheoretischer Beziehung so, wie wenn sie aus voneinander unabhängigen Energiequanten von der Größe $R\beta\nu/N$ bestünde", with the bracket on Wien's range | quote | E05, p. 143 | agrees |
| $\alpha=6{,}10\cdot10^{-56}$, $\beta=4{,}866\cdot10^{-11}$; "bis zu einem gewissen Grade" | number, quote | E05, p. 136 | agrees |
| "we must admit the failure of the law of equipartition in these extreme cases"; "May 6."; issue of 18 May; "eight times as large"; "would be infinite" | quote, date | Nature 72, p. 55 | agrees |
| "Postscript, added June 7th."; "millions or billions of years"; $9{\cdot}3\times10^{-17}$ | date, quote, number | J05, p. 97 | agrees |
| Session of Tuesday, 21 September, 3 p.m., chair Voigt, talk no. 17 | date | Phys. Z. 10, p. 778 | agrees with REPORT 41.3; REPORT 41.4 had another session and is corrected |
| Formula for the energy with $R/Nk$; note on the Brownian motion | formula, quote | E09a, p. 189 | agrees; the printed sign of the formula before it is wrong, as reported |
| Formula for the momentum; 6,5·10⁷ | formula, number | E09b, p. 824 | agrees |
| Planck: "Das scheint mir ein Schritt, der in meiner Auffassung noch nicht als notwendig geboten ist." | tie quote | E09b, p. 825 | agrees |

Not compared by `ch36-plan`: E06, Phys. Z. 9 (1908), L02, Nature 71 and the letters of June and July 1905. The reports give them as read on the image. The writers compare each quotation that they use.

## 12. Contradictions settled before the copy (2026-12-22)

**Corrected in the reports.**

| Report | Was | Now | Reason |
|---|---|---|---|
| lives, T2 | session "vormittags 9 Uhr" | third session, "nachmittags 3 Uhr", chair Voigt | image, p. 778 |
| lives, T2 | meeting 19 to 25 September | heading 21 to 25; contents box 19 to 25 | REPORT 41.3 |
| lives, flags, T9 | Nature 13 April 1905 "not opened" | read by task modes | REPORT 41.1 |
| lives, timeline | paper of 1905 from a secondary source; Rayleigh and Jeans "May to July" | from the image; 13 April to 27 July | REPORT 41.1, 41.2 |
| lives, V-N5 | laws of the photoelectric effect 1900 | 1900 by NDB; the page read is L02, 1902 | REPORT 41.2 |
| quanta, flags 3, Q05, episode 1 | task modes "in work" | complete; J05 written in March 1905, with a paper of 1901 named; no priority in either direction | REPORT 41.1 |
| quanta, flag 6 | Lenard's reading "the opposite"; "measured no frequency" | another reading; no measured frequency on the pages read | L02, pages read |
| quanta, doubts | "three misprints" | five printed errors | its own flag 1 |
| quanta, ledger | L36-Q16 stood after Q21 | in order | copy script |
| later, flags, section 10 | Lorentz 1908, Planck pp. 177–179 and the letters "not opened" | read by another task, with the place | REPORT 40.2, 41.1, 41.4 |
| later, first term | "relative size does not depend on the volume" | for a given energy, the percentage fluctuation does not | E09a, p. 189 |
| modes, summary, M02 | the final state "takes millions of years" | "millions of years would hardly suffice for any perceptible change" | Nature 71, p. 607 |
| modes, M19 | Wien's letter not opened | date and one sentence known from Kox 2013 | REPORT 41.4 |

**Open contradiction with Chapter 35.** Einstein's photograph by L. Chavan: REPORT 39.1 and 41.4 say "use" (maker died 1942; REPORT 39.1 adds a flag), `CH35-PLAN.md` sections 8 and 12 say "hold" until the rights are checked. See decision 7.

**After the corrections** the four check scripts were run again: PASS for each.

**Checked, no contradiction.** The infinite total and the "failure" stand in the letter of 6 May in all reports. The formula for the energy stands in E09a only. The chapters 33 to 35: Einstein's entropy in Wien's range agrees with (33.430); the count agrees with (34.2); the spread agrees with (35.121).

**Old rows of step 5 with errors** are not changed. The introduction of PART 41 lists them: B:Rayleigh:R7, E:Einstein:R3, R4, R9, R11, and the letter of 1907. `CHAPTER-LIST.md` has ten dated notes in the entry of Chapter 36.

## 13. Gaps and decisions

**Not opened (the item exists; no agent of this chapter read it).** Jeans, Proc. R. Soc. A 76, 296 (1905) and *The Dynamical Theory of Gases* (1904), §§ 236–247; Jeans, Phys. Z. 9, 853; Ritz, Phys. Z. 9, 903; Maxwell, *Scientific Papers* II, 433; Stark, Phys. Z. 9, 767 (1908) and the book of 1902, p. 57; Lenard's Vienna paper before 1902; the modern editions of Einstein's papers and of Lorentz's letters; the manuscript of Planck's letter of 1907; the other printings of the Rome and Salzburg lectures.

**Weak access.** All letters are secondary, except the postcard to Stark (museum record). Lorentz in Rome: six pages on the image, the rest in machine text. L02: pages not listed in 36.5 were searched in machine text only.

**Open numbers.** The origin of 6,5·10⁷. The source of Lenard's 1,9·10⁻⁵ cm. Whether the errors of E05 are in an errata list.

**Decided on 2026-12-22 (main session):** yes to points 1 to 6. Point 7: p. 825 is printed, p. 826 is quoted only, no page of Laub; the photograph attributed to Chavan is NOT used (the holder is reported to name no photographer, no year of publication). The source task of point 3 is in work (`ch36-late.md`).

**Decisions for the lead, with a recommendation.**
1. **Nine sections, with Einstein's paper of 1905 in 36.1 and in 36.4 to 36.5.** Recommended: yes. The other order (36.4 and 36.5 directly after 36.1) must be chosen before wave 1.
2. **Persons.** Add W. Wien, Lummer, Pringsheim and Ritz; Rubens as brief. `LIVES.md` has sheets for W. Wien, Lummer, Pringsheim (Chapter 33) and Rubens (Chapter 34); none for Ritz. Recommended: yes, without new sheets, except one short sheet for Ritz.
3. **A small source task before wave 2** (one sonnet agent): Jeans's paper in Proc. R. Soc. A 76 and the book §§ 236–247 (for 36.3); Stark 1908 (for 36.5); two historians on the reading of March 1905 (for 36.1 and 36.4); life data of Ritz. Recommended: yes. Wave 1 does not wait for it.
4. **Lenard's later acts.** Recommended: one labeled sentence in 36.5 with the source of REPORT 41.4. Stark: no sentence, because no source was read.
5. **Millikan's test of the photoelectric line.** Recommended: no sentence here; a later chapter decides.
6. **The prediction of 1906 (Volta effect)** has no result id. Recommended: put it in 36.6 without a new id.
7. **Images.** p. 826 (Stark, died 1957) and Ann. 26, p. 532 (Laub, died 1962) stay on hold. Recommended: quote the text of p. 826 and print p. 825. The photograph by Chavan needs one rule for Chapters 35 and 36. Recommended: check the holder's record in the image task; use it once, in the chapter that you choose; without a clear result use it in neither.
