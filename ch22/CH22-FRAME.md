<!-- CH22-FRAME.md. Frame of chapter 22 (stage W1a). Written 2026-12-18 by the frame agent (the main session). -->
<!-- Part 1 is book text (the chapter head, its notation and its notes). Parts 2 to 4 are the frame for the episode writers (internal). -->
<!-- Sources: ch22/BRIEF.md (all); CH22-PLAN.md (all); LEDGER.md lines 30681 to 30694 (marks of the S6c agent), the rows L-S22-1 to 29, L-F22-1 to 12, L-C22-1 to 34, L-V22-1 to 14 (claim, source and quote lines), and lines 31553 to 31878 (head summary of the lives report, ties B1 to B6, timeline, usual stories, quote bank, exchange table, episode proposals); LIVES.md lines 4881 to 4975 (persons); .ignore/step6/ch22/ch22-law1860.md (the page map of Part I pp. 19 to 25, the abstract p. 9, the tables T1 to T3, the chains R1, R2, R3, R5, R6, the inputs), ch22-viscosity.md (the symbol table, the chain of R4, the chain of R7, the table of the numbers, the claims about real gases, the dates), ch22-transport.md (the symbol table, the chains R8, R9, R10 and Clausius R8, the inputs), ch22-lives.md (E, F, G, H); code/ch22/step6-checks/ (not run: they fetch or search on the network); ch21/CH21-FRAME.md and ch21/chapter21.md (the end of 21.9: the join). Not read again in this stage: EVIDENCE.md Part 26 (only through the plan and the reports), the page images (no image was opened in this stage). -->
<!-- code: code/ch22/units.py (prints PASS; 162 checks; sympy) and code/ch22/ch22_modern_values.py (prints PASS). Every number of this file that is not a printed number of a source comes from one of the two scripts; the section is named in brackets, e.g. [units.py §3]. units.py sections: §0 units and identities (the grain, the foot, the pressure of the paper of 1867, T = mu/p, the inch in metres); §1 dates, weekdays and day counts (34 weekdays, 30 day counts); §2 the law of speeds (R1, R2, R3, R5, R6, the numbers of the Report and of Part II); §3 the prediction (R4: the chain of Prop. XIII, 1484.07, 447384, 441161, 1342152); §4 the Bakerian lecture (R7: 1220.83, the five cases, the Leahy factors 1.0693 to 1.0901, 59.8, 0.77 per cent, 1.26172, 463.4); §5 the paper of 1867 (R8: the exponents, the normalisation, the moments; R9: the exponent (n + 3)/(2(n - 1)); R10: the fourth moment; Clausius R8: 44.06, 11/4000000, 1414.1); §6 page and leaf rules. ch22_modern_values.py: the ICAO table (viscosity, mean path, speed, collision frequency of air at 15 C) against Maxwell's numbers (decision D13). -->

# Part 1. Chapter head (book text)

## Chapter 22. Maxwell: the law of speeds and the friction of gases

**Years.** 1859, with the earlier prints of 1850 and Feb. 1859, and the later prints and letters of 1860, 1862, 1865, 1866, 1867 and 1879. The main dated documents are of Monday 30 May 1859 (Maxwell writes to Stokes from Glenlair), Wednesday 21 September 1859 (the day that the first page of Part I gives for the reading at Aberdeen), Wednesday 25 April 1860 (Clausius dates a letter at Zürich), Monday 21 April 1862 (a sentence in a letter to Lewis Campbell), Thursday 5 January 1865 (a letter to C. H. Cay), Thursday 23 November 1865 and Thursday 8 February 1866 (the Bakerian lecture is received and read), Wednesday 16 May and Thursday 31 May 1866 (the second paper is received and read) and Monday 17 December 1866 (the Addition). Earlier dates that the chapter uses: Monday 9 December 1850 (Stokes's memoir on pendulums is read at Cambridge), Friday 12 March 1858 (the Sunto of chapter 21). Later dates: Thursday 7 March 1867 (a note added to the paper of 1867) and Wednesday 5 November 1879 (Maxwell dies).[^220-1]

**Places.** Aberdeen (Marischal College, where Maxwell is professor in 1859 and 1860; the meeting of the British Association, Wednesday 14 to Wednesday 21 September 1859); Glenlair, Springholm, Dumfries (the letter of 30 May 1859 and that of 5 January 1865); Oxford (the meeting of 1860); Zürich (Clausius's letter of 1860 and his paper dated October 1861); Kensington (8 Palace Gardens Terrace, where the discs hang in a garret); London (the Royal Society, where the lecture of 8 February 1866 and the paper of 31 May 1866 are read); Breslau (O. E. Meyer's paper dated April 1865); Karlsruhe (the congress of chapter 21, 348 days after the reading at Aberdeen; **no document of the time names the two meetings together**).[^220-1]

**Persons.**

- Core: James Clerk Maxwell (the law of speeds, 1859 to 1860; the prediction that the friction of a gas does not depend on its density; the Bakerian lecture of 1866; the second paper of 1867 and its Addition).
- Supporting: Rudolf Clausius (a letter of 1860 and a paper of 1862 that judge Maxwell by name; his mean path of 1859, the premise of Part I); George Gabriel Stokes (the friction of air from pendulums, 1850; the letters of 1859 and 1866); Oskar Emil Meyer (a paper of 1865 that states and tests Maxwell's result); Thomas Graham (experiments on the passage of gases, used by Maxwell).
- Brief: Katherine Maxwell (named in the Life only: "Mrs. Maxwell acted as stoker").
- Also with a document: William Thomson (the problem set to him in January 1865, in a letter of Maxwell to a third person; the thanks in the lecture; "Thomson's report on mine", 18 December 1866); C. H. Cay (the addressee of the letter of 5 January 1865); Lewis Campbell (the addressee of the sentence of 21 April 1862); Mr. Leahy of Pembroke College (a correction printed in the reprint of 1890).
- Named only: Bernoulli, Herapath, Joule, Krönig (named on p. 19 of Part I); Jochmann (named by Clausius as the author of objections); Poisson, Forbes, Everett, Graham's source Brande, Peclet, Rankine, Regnault (inputs of the paper of 1867).[^220-2]

### The question of the chapter

How widely do molecular speeds vary in a gas at one temperature? Can a measurement of friction test the proposed distribution?

In 1864 Lothar Meyer quoted Clausius’s result that two gases at the same temperature have the same mean living force per molecule. This fixes a ratio of root mean square speeds. To infer the same ratio for mean speeds, one must also know how the speeds are distributed.

The printed paper dates Maxwell’s presentation to 21 September 1859, 348 days before the Karlsruhe congress opened on 3 September 1860.<!-- code: code/ch22/units.py §1 -->

In January 1860 Maxwell derives a law of speeds from an assumption about independence (Prop. IV of Part I). He finds the same mean living force for two kinds of particles (Props. V and VI). For the mean path he obtains a factor $\sqrt{2}$ where Clausius has $4/3$. His model predicts that the viscosity of a dilute gas is independent of density (Prop. XIII), a result that Maxwell calls "very startling" and that he first states in a private letter of 30 May 1859.

Clausius answers in a letter dated 25 April 1860, printed in June 1860, and again in 1862. Maxwell measures the friction of air in 1865, reads the result on 8 February 1866, compares it with Meyer's value, and prints a second paper in 1867 that says that his first assumption "may appear precarious" and replaces it. Nine sections trace the debate.[^220-3]

- 22.1: Aberdeen, Wednesday 21 September 1859, and Part I of January 1860: the law of speeds, the equal living force, the path.
- 22.2: Clausius's letter of Wednesday 25 April 1860, and Parts II and III of July 1860.
- 22.3: the sentence on the specific heats: "seems decisive against the unqualified acceptation".
- 22.4: the prediction that startled its author: Prop. XIII, and the letter of 30 May 1859.
- 22.5: Thomson's problem of January 1865, and the apparatus.
- 22.6: the Bakerian lecture of Thursday 8 February 1866: forty experiments, one erratum, one critic.
- 22.7: Clausius, 1862: the conduction of heat.
- 22.8: the new proof of 1867 and the molecules that repel as the fifth power.
- 22.9: the Addition of Monday 17 December 1866, and what was acknowledged.

The chapter does not decide who was first. It writes what each print gives and the date of the signature, the reading or the issue. **It does not write that the experiment of 1866 tested the law of speeds**: it tested the consequence that the friction does not depend on the density. It does not write that Maxwell "answered" Clausius in 1860 (no printed answer was found). It does not write that Thomson set Maxwell a problem (the letter of 1865 says the reverse). It does not use "mean free path", "Maxwellian distribution", "root mean square", "kinetic theory" or "entropy" as a word of these prints; the prints say "the mean length of path", "the mean distance travelled", "the law of the distribution of velocities", "the theory of the 'method of least squares'", "the dynamical theory of gases" and "internal friction". It hands on to chapter 23 (the mean path and the number of collisions, by dates only) and to chapter 24 (the law and its proofs, by dates only).[^220-4]

### Results that the chapter takes from outside

- **From chapter 18.** The absolute temperature. The lecture writes "461 + $\theta$" with $\theta$ in degrees of the Fahrenheit scale and the print's zero point is 461 degrees below 0 F; the chapter cites the scale and does not rebuild it.
- **From chapter 20.** Clausius's papers of 1857 and 1858: all molecules with one speed; his mean path of 1858 with its ratio of the path to the radius of the sphere of action (Part I cites "Philosophical Magazine, February 1859" on p. 28). **Chapter 22 cites them and does not redo them.**
- **From chapter 21.** The Sunto of Friday 12 March 1858 and the congress of Karlsruhe, Monday 3 to Wednesday 5 September 1860; Meyer's book of 1864 p. 29 (the ratio of mean speeds). **By dates only**: the Sunto is 558 days before the reading at Aberdeen, the congress 348 days after it [units.py §1].
- **From outside the book.** Stokes's memoir on the friction of fluids on pendulums (read Monday 9 December 1850), whose number $\sqrt{\mu/\rho} = .116$ for air Maxwell uses; Graham's passage of gases (1846, 1849, 1863, second hand through Herapath for one experiment); the law of errors ("the method of least squares"), cited by name only.

### Results that the chapter proves

| No. | Result | Status | Episode |
|---|---|---|---|
| (22.1) to (22.40) and (22.50) | The date step (348, 114, 558 days); the law of speeds $f(x) = C e^{-x^2/\alpha^2}$, with its derivation from the independence of the three components (Prop. IV, R1), the Gauss integral, the speed law, the mean speed and mean square; the relative velocities (5); the equal mean living force (6), (7) (R2); the path (R3: the law $e^{-x/\ell}$, $\sqrt{2}$ against $4/3$) and the equal numbers in equal volumes (R6) | [derivation]; [historical claim] | 22.1 |
| (22.61) to (22.90) | The letter of Wednesday 25 April 1860: the mean relative speed for one common speed (4/3) and for the law of Prop. IV ($\sqrt{2}$); what Part II and Part III do and do not answer; the Report of 1860 | [derivation]; [comparison by this book]; [historical claim] | 22.2 |
| (22.121) to (22.150) | The rotation of bodies that are not spherical, $\beta = 2$ against $\beta = 2/(3(\gamma - 1))$ with $\gamma = 1.408$ (R5); the verbs of Part III and of the Report of 1860 | [derivation]; [historical claim] | 22.3 |
| (22.181) to (22.215) | The friction of a gas: $\mu = \tfrac13 \rho \ell \bar{c}$, independent of the density (R4); the numbers 930, 1505, 1/447000 inch, 8,077,200,000; the flags 1484.07 and 441161 | [derivation]; [comparison by this book] | 22.4 |
| (22.241) to (22.270) | Thomson's problem; the apparatus; the numbers of the discs; the units | [historical claim]; [derivation with a numerical value] | 22.5 |
| (22.301) to (22.340) | The Bakerian lecture: the measurement equation, the data, the inference, the uncertainty (R7); $(\pi/2) r^4$ 1112.8 against 1220.83; the five cases; Meyer's paper | [measured finding]; [comparison by this book] | 22.6 |
| (22.361) to (22.390) | Clausius's paper of 1862: the model, the result (XIII), the numbers (XVIII) and (60), the sentence on Maxwell (Clausius R8) | [derivation]; [historical claim] | 22.7 |
| (22.421) to (22.455) | The new proof of 1867 (R8); the molecules that repel as $r^{-5}$ (R9); the time of relaxation and the numbers for air | [derivation]; [historical claim] | 22.8 |
| (22.481) to (22.510) | The Addition: the fourth moment and the temperature of a column of gas (R10); the acknowledgements; what is not found | [derivation]; [historical claim] | 22.9 |

### Units and scales of the time

The chapter keeps each author's unit and prints the author's number first. A conversion is the book's own and is labelled [comparison by this book]. Part I and the Report give no unit for a length except "inch" and for a speed except "feet per second". The paper of 1867 works in the foot, the grain and the second (pressure $p = 477\,360\,000$ in these units; $\mu = 0.0936$); the lecture works in the inch, the grain and the second ($\mu = .007802$ at 62 F, which is $.093624$ in foot units) and also gives a metric form $\mu = .01878\,(1 + .00365\,\theta)$ with $\theta$ in degrees of the centigrade scale. Clausius works in the metre, the kilogram and the heat unit of the time. [units.py §0; ch22_modern_values.py]

| Quantity | Author, place | What the source prints | Conversion used by the book |
|---|---|---|---|
| Speed of a particle | Report p. 9; Part I p. 32 | "about 1505 feet per second" | $1505 \times 12 = 18\,060$ inch/s; $\times\,0.0254 = 458.7$ m/s [ch22_modern_values.py] |
| Mean path | Report p. 9; Part I p. 32; the letter of 30 May 1859 | "1/447,000th of an inch"; $\ell = 0.00000256$ inch $= 1/389\,000$ inch (Part II p. 31, olefiant gas) | $1/447\,000$ inch $= 5.682 \times 10^{-8}$ m; Clausius p. 53 prints Maxwell's path as "1/400000 English inch = 1/16 000 000 m" [units.py §0] |
| Collisions in one second | Report p. 9; Part I p. 32 | "8,077,200,000"; the letter of 1859 has "8,077,000,000" | $1505 \times 12 \times 447\,000 = 8\,072\,820\,000$ [units.py §2] |
| Friction | Part I p. 31 | $\mu$ for "the ordinary coefficient of internal friction"; $\sqrt{\mu/\rho} = .116$ (Stokes), no unit printed | the unit is the inch and the second (the only reading that gives the print's $1/447\,000$) [units.py §3] |
| Friction | Bakerian lecture pp. 258, 264, 267 | $.00001492\,(461 + \theta)$ ($\theta$ in F); $.007802$ at 62 F; $.01878\,(1 + .00365\,\theta)$ (gram, metre, second; $\theta$ in C); Meyer $.0360$; Stokes $.00417$ | $.007802 \times 12 = .093624$; in SI [ch22_modern_values.py] |
| Friction and pressure | Paper of 1867 p. 83 | $\mu = 0.0936$; $p = 477\,360\,000$; $T = 1/5\,099\,100\,000$ s | $T = \mu/p = 1/5\,100\,000\,000$ s, ratio 1.00018 [units.py §0]; $p$ is 1.0016 atmosphere with the grain of 64.79891 mg and the foot of 0.3048 m (TEST) |
| Moment of area of a disc | Bakerian lecture p. 263 | $(\pi/2) r^4$ "in inches = 1112.8"; $I = 175337$ (inch, grain) | from the printed diameter 10.56 in: $(\pi/2) \times 5.28^4 = 1220.83$ [units.py §4] |
| Temperature | Bakerian lecture pp. 256 to 257 | 51 F and 185 F; "ratio 1.2605" of the absolute temperatures; viscosities "1.2624" | $(185 + 461)/(51 + 461) = 1.26172$ [units.py §4] |
| Heat conduction | Clausius p. 53; Maxwell 1867 p. 88 | $K = 11/4\,000\,000$ for air; lead 14 heat units per hour per square metre; iron 3525 times air | $14/3600 \div 11/4\,000\,000 = 1414.1$ [units.py §5] |
| Weights | Part I p. 28; Part I p. 30 | "$\alpha = \sqrt{2}\,\pi s^2 N$"; the pound is not used | the pound of 7000 grains is this book's (TEST) |
| Modern table | the ICAO standard atmosphere at 15 C, 101 325 Pa | not in any print | $\mu = 1.7894 \times 10^{-5}$ kg/(m s); mean path $6.6317 \times 10^{-8}$ m; speed 458.94 m/s; $6.9204 \times 10^{9}$ collisions/s [ch22_modern_values.py] |
| Dates | | New Style. Weekdays and day counts are those of [units.py §1] | |

### Notation of the chapter

**Rules.**

1. One symbol has one meaning in the chapter. A print's letter is shown once in the print's form with its page, then in the chapter's form. **The prints use several letters for several things; the chapter's symbols below are the book's.**
2. **Speeds.** The print's $v$ is a speed, a mean speed and a root of a mean square in different pages of Part I; the chapter writes $c$ for the speed of one particle, $\bar{c} = 2\alpha/\sqrt{\pi}$ for the mean speed (eq. 3 of Part I) and $\langle c^2 \rangle = \tfrac32 \alpha^2$ for the mean of the squares (eq. 4).
3. **The modulus.** $\alpha$ is Part I's constant of the law of speeds ($f(x) \propto e^{-x^2/\alpha^2}$), written $\alpha_1$ and $\alpha_2$ for two kinds of particles (the print's $\alpha$ and $\beta$ in Prop. V). The print writes $\alpha$ again for the probability per unit path of a particle being stopped (Prop. X), for $\sqrt{2}\pi s^2 N$ (p. 28) and for a thickness (Part II); **the chapter writes $\omega$ for that probability per unit path, so that $\omega = 1/\ell$.**
4. **The mean path.** $\ell$ (the print's $l$): the mean distance travelled between collisions.
5. **The pressure constant.** $\kappa$ (the print's $k$): $p = \kappa \rho$, $\alpha^2 = 2\kappa$. The print's $k$ also stands for other things (Clausius's $k$, Maxwell 1867's $k$); the chapter writes $k$ only inside a quotation.
6. **The ratio of energies.** $\beta$ is the ratio of the whole living force to that of translation (Part III p. 36 and the paper of 1867 p. 55: "$\beta = 2/(3(\gamma - 1))$"). $\gamma$ is the ratio of the specific heats.
7. **Temperature.** $t_F$ is a temperature in degrees of the Fahrenheit scale (the lecture's $\theta$) and $461 + t_F$ is the lecture's absolute temperature; $\Theta$ is the absolute temperature in the paper of 1867 (the print's $\theta$ in pp. 84, 86 to 87). **The angle** of an encounter, which that paper also calls $\theta$, is written $\vartheta$: the relative velocity is turned through $2\vartheta$.
8. **Friction.** $\mu$ is the coefficient of internal friction; $F = \mu\, du/dz$ is the stress. The time of relaxation is $T$ (the paper of 1867 p. 53); $p$ is the pressure; $\rho$ is the density; $M$ the mass of a particle; $N$ the number of particles in unit of volume; $s$ the sum of the radii of two spheres (the distance of their centres at collision).
9. **Mathematics** is the chapter's own; each equation of a print is shown once in the print's form with the page. Decimals: the English prints use a raised point (1112·8, 0·0936); the chapter writes the point on the line. Numbers are as printed, with the page.
10. The words "mean free path", "Maxwellian", "root mean square", "kinetic theory" and "entropy" are not used as words of a print (ledger mark 5). "Distribution of velocities" is the print's.
11. Pages: Phil. Mag. (4) **19** (Jan. 1860) Part I pp. 19 to 32 and Clausius's letter pp. 434 to 436; (4) **20** (July 1860) Parts II and III pp. 21 to 37; Phil. Trans. **156** (1866) pp. 249 to 268; **157** (1867) pp. 49 to 88; the Report of the 29th Meeting (Aberdeen, 1859), Transactions of the Sections p. 9; of the 30th Meeting (Oxford, 1860) pp. 15 to 16; Annalen **115** (1862) pp. 1 to 56; the Life pp. 318, 332, 335 to 336, 341; the Stokes Memoir vol. 2 pp. 8 to 10, 27. The reprint is "Scientific Papers" vol. 1 (1890) pp. 377 to 409 and vol. 2 (1890) pp. 1 to 25 and 26 to 78 (its editor's notes are type R).

**Table of symbols.** "—" = the print has no symbol for it.

| Symbol | Meaning | Unit | Print's form (first use) |
|---|---|---|---|
| $N$ | number of particles in unit of volume (Prop. IV: the whole number) | per volume | "the whole number of particles" (Part I p. 22) |
| $x, y, z$ | components of the velocity of a particle | speed | "the components of the velocity of each particle in three rectangular directions" (p. 22) |
| $f$, $\phi$ | the function of one component ($f$ "always stands for the same function"); the function of $x^2 + y^2 + z^2$ | — | $f(x) f(y) f(z) = \phi(x^2 + y^2 + z^2)$ (p. 22) |
| $\alpha$, $C$, $A$ | modulus of the law; normalising constant; $A = -1/\alpha^2$ | speed; —; — | $f(x) = C e^{A x^2}$ (p. 23) |
| $c$, $\bar{c}$, $\langle c^2\rangle$ | speed; mean speed $2\alpha/\sqrt{\pi}$; mean of $c^2$ $= \tfrac32\alpha^2$ | speed | (3), (4) of Part I (p. 23) |
| $P, Q$; $p, q$; $p', q'$ | masses of the particles of two systems; their mean speeds before and after one impact | mass; speed | Prop. VI (p. 25) |
| $\omega$, $\ell$ | probability per unit path of being stopped; mean path $= 1/\omega$ | per length; length | "the probability of a particle being stopped while passing through a distance $dx$, is $\alpha\,dx$" (p. 27); "$l$" (p. 28) |
| $s$ | sum of the radii of two spheres | length | "the sum of the radii of the balls" (p. 21) |
| $\kappa$, $p$, $\rho$ | $p = \kappa\rho$; pressure; density | — | $p = \tfrac13 M N v^2$ (22), $\alpha^2 = 2k$ (23) (p. 30) |
| $\beta$, $\gamma$ | ratio of the whole living force to that of translation; ratio of the specific heats | — | $\beta = 2/(3(\gamma - 1))$ (Part III p. 36) |
| $\mu$ | coefficient of internal friction | mass/(length time) | "the ordinary coefficient of internal friction" (p. 31) |
| $B$, $F$ | $B = du/dz$, the shear; $F$ the friction per unit area | speed/length; force/area | "$u = A + Bz$", "$F$" (p. 31) |
| $z, z'$ | heights of a layer and of the layer where a particle ends | length | "$z$ and $z'$" (p. 31) |
| $n$ | in Prop. XIII: a number of mean paths; in 1867: the exponent of the force $r^{-n}$ | —; — | "$n\,l$" (p. 29), "$r^{-n}$" (1867 p. 60) |
| $K_1, K_2$, $Q$, $L$ | the wire's damping constants; the quantity of the lecture's working formula; the logarithmic decrement | per time; —; — | pp. 263 to 264 |
| $b$, $\beta_s$ | gap between a moving and a fixed disc; the slip length | length | "$b - \beta$" (p. 263); the slip $\beta = .0027$ inch (p. 264); **the chapter writes $\beta_s$ for the slip** |
| $a, b$; $a', b'$ | speeds of the two kinds of molecule before and after an encounter (1867) | speed | "$OA$, $OB$, $OA'$, $OB'$" (p. 62) |
| $f_1, f_2$ | number of velocity points per element of volume of velocity space | — | $f(r)\,dV$ (p. 62) |
| $\xi, \eta, \zeta$ | velocities of agitation | speed | pp. 64, 68 |
| $T$, $E$ | time of relaxation; coefficient of elasticity | time; pressure | "$T$", "$E$" (pp. 52 to 54, 82) |
| $K$ (Clausius) | the conduction constant of the paper of 1862 | heat/(time length degree) | (XIII) to (XVIII) (pp. 47 to 53); the chapter writes $K_C$ |
| $R$, $3R$ | molar gas constant | — | not in any print; used only in 22.4 and 22.6 of the modern comparison if at all |

### Values that conflict

None is corrected silently. Each stays beside the number that conflicts with it, with its source. **Bakerian lecture.** $(\pi/2) r^4$ is printed **1112.8** (p. 263, in the first printing and the reprint) and is **1220.83** from the printed diameter 10.56 inches ($r = 5.28$); the printed value is **0.9115** of it, **8.85** per cent less; the five printed cases are 1112.8 plus the edge effect to 0.011 [units.py §4]. The erratum of Mr. Leahy (errata leaf of the reprint, vol. 2) corrects it; a refit with the corrected values gives $\mu$ **8.6** per cent smaller (unweighted) or **8.1** per cent (weighted), the factors 1.0693 to 1.0901 [units.py §4]. The sign of eq. (7): $p^2 - q^2 = \rho\ell/\mu$ (first printing) against $q^2 - p^2 = \rho\ell/\mu$ (reprint, the derived one). The coefficients of $c^4$ in eq. (9): printed 7/16, 215/16, 145/4 against $-3$, 30, $-15$ (the step 6 agent's derivation; both prints agree with each other). The probable error: **0.36** per cent (the lecture) against **.036** (the Proceedings abstract). The temperature ratio **1.2605** (printed) against **1.26172** (recomputed from 185 F and 51 F) and the viscosity ratio **1.2624** [units.py §4]. Mean decrement **.1588574** printed against **.1589191** recomputed. Experiment 80: **+279** printed against **+298** recomputed. Meyer's value is **1.8** times Maxwell's (.0360 against .0200 in gram per metre per second) and Stokes's is about half (.00417 against .007802). **Part I.** $\sqrt{k} = 930$ feet per second gives $\bar{c} = 930\sqrt{8/\pi} =$ **1484.07**; the print has **1505**, which is 1.0141 of it; with 1505 and $.116$ the formula $\ell = 3(\mu/\rho)/\bar{c}$ gives $1/447\,384$ inch, with 1484.07 it gives $1/441\,161$ inch, and the print has **1/447000** [units.py §3]. **8,077,200,000** (Part I, the Report) against **8,077,000,000** (the letter of 1859) against **8,072,820,000** (computed). The letter of 30 May 1859 prints $\mu = M N \ell v = \rho \ell v$ with no factor 1/3; with that formula and $\sqrt{\mu/\rho} = .116$ the mean path would be **1/1 342 152** inch, three times shorter than the **1/447000** that the same page prints [units.py §3]. **The path of Maxwell as Clausius prints it** is 1/400000 inch; Maxwell prints 1/447000 (ratio 1.1175) [units.py §0]. Part II p. 31: $\ell =$ **0.00000256** inch $=$ **1/389000** inch (390 625 against 389 000, 0.4 per cent). **Part I p. 28 against Clausius.** $\alpha = \sqrt{2}\,\pi s^2 N$ (Maxwell) against $\alpha = \tfrac43 \pi s^2 N$ (Clausius, in Maxwell's note); ratio $3\sqrt{2}/4 = 1.0607$ [units.py §2]; the print does not say which assumption on the speeds p. 28 uses. **The specific heats.** $\gamma = 1.408$ (Part III; no source printed) against $1.409$ (the paper of 1867, p. 79, 87). **Paper of 1867.** The table of 15 rows on p. 61: row 10 degrees not consistent ($\theta = 1°\,53'$ against $2.08695°$ from eq. (14)) and the cell .71433 of row 35 degrees against **.91452** from eq. (14) (step 6 script; units.py does not rerun it); the table p. 75 ($p_1/p$): at $t = T$ eq. (90) gives $5.4\times10^{-5}$ against the printed .01193 (step 6 script); iron **3525** (printed) against **3459.8** (recomputed from the printed inputs 0.0127, $1.9157\times10^{10}$, 60, 1172) [units.py §5b]; $A_1$ and $A_2$ differ from the integrals by **0.32** and **0.15** per cent; the abstract of 1866 (temperature varies with height) against the Addition of 17 Dec. 1866 (the same temperature throughout). **Clausius 1862.** Eq. (47) prints $\mu$ where $u$ is meant. **Dates and lives.** Stokes born **13 Aug. 1819** (image) against **18th** (OCR); Maxwell's birth **13 June 1831** (Life p. 1) against a July in a pedigree note; the marriage "early June 1858" (the Life; the day 2 June 1858 is the usual statement and is not found); the day of the readings at Aberdeen and at Oxford is not found (21 Sept. 1859 is the day that Part I's footnote names); the thread between Maxwell and Clausius is "one direction" (the lives report) or "judgement in print on each side" (the law report): the chapter writes the sentence of decision D2.

### Uncertainty: the method for each finding

| Finding | What the print gives | What this chapter adds | Label |
|---|---|---|---|
| The law of speeds (Prop. IV) | the independence of the three components "since these are all at right angles to each other and independent" (p. 22); the solution "we find" (p. 23) | the functional equation is solved in two lines with differentiability assumed; the Gauss integral; the moments [units.py §2]; the same law re-derived in 1867 with the earlier assumption called "precarious" | [derivation] |
| The mean path and the collision number | 1/447,000th of an inch and 8,077,200,000 per second (the Report; Part I p. 32); no uncertainty printed | $\pm 1$ in the third figure of 447,000 is 0.22 per cent; the print's 1505 is 1.41 per cent above 1484.07; table of the ICAO standard atmosphere gives 0.857 of the mean path and 1.167 of the collision number [ch22_modern_values.py] | [derivation]; [comparison by this book] |
| The friction of a gas does not depend on the density (R4) | a derivation from the model with the assumptions (a) to (f) of the report; "very startling" (p. 32) | the integrals are redone [units.py §3]; the lecture tests the density over a ratio of 59.8 and finds L differing by 0.77 per cent | [derivation]; [measured finding] |
| The Bakerian lecture (R7) | forty experiments, Tables I to V; a probable error of 0.36 per cent for the final $\mu$; 40 per cent for the slip | the spread of the twelve differences of Table IV is 2.8 per cent (the step 6 agent's) and is not the same quantity as the formal probable error; the Leahy correction moves $\mu$ by 8.1 to 8.6 per cent; against the modern table: 1.106 as printed, 1.011 to 1.016 with the Leahy factor [ch22_modern_values.py] | [measured finding]; [comparison by this book] |
| The transport results for $r^{-5}$ (R9) | numbers for air; "These numbers are to be regarded as doubtful" for mixtures | the exponent $(n + 3)/(2(n - 1))$ is 1 for $n = 5$; two tables fail their own arithmetic (p. 61, p. 75); iron 3525 against 3459.8 | [derivation]; [comparison by this book] |
| Clausius's conduction (Clausius R8) | $K = 11/4\,000\,000$ for air; lead 1400 times | the arithmetic is recomputed; the second-order constants $r$ and $r'$ are not [units.py §5] | [derivation] |

### Notes of the chapter head

[^220-1]: The documents of the head. Maxwell, "Illustrations of the Dynamical Theory of Gases", Part I "On the Motions and Collisions of Perfectly Elastic Spheres", *Philosophical Magazine* (4) 19 (Jan. 1860) pp. 19 to 32, with the footnote "Communicated by the Author, having been read at the Meeting of the British Association at Aberdeen, September 21, 1859"; Parts II and III, *Philosophical Magazine* (4) 20 (July 1860) pp. 21 to 37; the abstract "On the Dynamical Theory of Gases" in the *Report of the Twenty-ninth Meeting of the British Association* (Aberdeen, 1859), Transactions of the Sections, p. 9, and "On the Results of Bernoulli's Theory of Gases" in the *Report of the Thirtieth Meeting* (Oxford, 1860), Transactions of the Sections, pp. 15 to 16; Clausius, "On the Dynamical Theory of Gases" (a letter dated Zürich, April 25, 1860), *Philosophical Magazine* (4) 19 pp. 434 to 436; Maxwell, "The Bakerian Lecture. On the Viscosity or Internal Friction of Air and other Gases", *Philosophical Transactions* 156 (1866) pp. 249 to 268 (received Thu. 23 Nov. 1865, read Thu. 8 Feb. 1866; a postscript received Thu. 7 Dec. 1865) and the notice in the *Proceedings of the Royal Society* 15 pp. 14 to 17; Maxwell, "On the Dynamical Theory of Gases", *Philosophical Transactions* 157 (1867) pp. 49 to 88 (received Wed. 16 May 1866, read Thu. 31 May 1866; the Addition dated Mon. 17 Dec. 1866; a note of Thu. 7 Mar. 1867) and the abstract in the *Proceedings* 15 pp. 167 to 171; Clausius, "Ueber die Wärmeleitung gasförmiger Körper", *Annalen der Physik und Chemie* 115 (1862) pp. 1 to 56 (dated "Zürich, October 1861"); Stokes, "On the Effect of the Internal Friction of Fluids on the Motion of Pendulums", *Transactions of the Cambridge Philosophical Society* 9 part 2 (read Mon. 9 Dec. 1850); O. E. Meyer, "Ueber die innere Reibung der Gase", *Annalen der Physik und Chemie* (Poggendorff) 125 (1865), dated "Breslau, im April 1865". Letters: Maxwell to Stokes, Glenlair, 30 May 1859 (Stokes, *Memoir and Scientific Correspondence*, 1907, vol. 2 pp. 8 to 10); Maxwell to Lewis Campbell, 21 Apr. 1862 (Campbell and Garnett, *The Life of James Clerk Maxwell*, 1882, pp. 335 to 336); Maxwell to C. H. Cay, Glenlair, 5 Jan. 1865 (Life p. 341); Maxwell to Stokes, 18 Dec. 1866 (Memoir vol. 2 p. 27). Type D for these prints and letters as printed; type R for the Life (1882), the Memoir (1907), the editor's notes of the reprint (1890) and the erratum; type H for a historian's reading. **The title of each paper is read on the page image before an episode prints it.**

[^220-2]: The lives rest on the Life of 1882, the Memoir of 1907 and the prints (the lives report; LIVES.md lines 4881 to 4975). Maxwell: born Monday 13 June 1831 in Edinburgh (the Life p. 1); professor at Marischal College, Aberdeen, in 1859 and 1860 (the title of Part I); at King's College London from 1860; married early June 1858 (the Life p. 276); died Wednesday 5 November 1879 (*Nature* 13 Nov. 1879). Stokes: born Friday 13 August 1819 (read on the image of the Memoir vol. 1 p. 3). A citation is not a relation. A use of work is not a relation. A name on a list is a place, not a relation. A printed paper or letter that answers another person is a printed exchange or a judgement in print. Relations found: **Maxwell and Thomson** (the letter of 5 January 1865 to a third person says that Maxwell set the problem and that Thomson sent 18 pages and then found the way "on Jan 3, in the railway from Largs"; the thanks of the lecture p. 261; Thomson's letters are not found); **Maxwell and Stokes** (letters of 1859 to 1866 in the Memoir, Maxwell's side only). **No personal contact was found** between Maxwell and Clausius (a letter in print of 1860 and a paper of 1862 on the side of Clausius; the acknowledgement of 1867 on Maxwell's side; one private sentence of 1862), between Maxwell and O. E. Meyer (use of work and judgements), or between Maxwell and Graham (use of work).

[^220-3]: The episodes follow the order of the work: the law and the path of 1859 and 1860 (22.1), the first answer by Clausius and the sentence on the specific heats (22.2 and 22.3), the prediction (22.4), the apparatus and the lecture (22.5 and 22.6), Clausius's paper of 1862 (22.7) and Maxwell's paper of 1867 with its Addition (22.8 and 22.9). Episode 22.1 comes first because chapter 21 ends at the book of 1864 and the sentence "The next chapter reads what Maxwell read in September 1859".

[^220-4]: The days in the head are computed in [units.py §1]: Wednesday 21 September 1859 to Monday 3 September 1860 is 348 days; Monday 30 May 1859 to Wednesday 21 September 1859, 114 days; Friday 12 March 1858 to Wednesday 21 September 1859, 558 days; Wednesday 21 September 1859 to Wednesday 25 April 1860, 217 days; Wednesday 25 April 1860 to Monday 21 April 1862, 726 days; Monday 21 April 1862 to Thursday 31 May 1866, 1501 days; Thursday 31 May to Monday 17 December 1866, 200 days; Monday 1 January 1860 to Thursday 8 February 1866, 2230 days (6.11 years).

### Numbering of the chapter

- Equations: `\tag{22.k}`. Each episode has a fixed block of 60 numbers. A number of this file is fixed and is not moved. A writer who needs more takes a reserved number of the block. Blocks do not overlap. **At least 20 numbers are left free in every block**, so that no letter after a number (22.62a) is needed.
- The numbers of equations printed in a source are the source's own and are independent of the numbers (22.k). Part I numbers its equations (1) to (60) or so; the lecture (1) to (24); the paper of 1867 (1) to (150); Clausius (I) to (XVIII) and (1) to (60). The chapter writes "eq. (4) of Part I" for a print's equation.
- Notes: `[^22k-n]` in episode 22.k (k = 1 to 9), so `[^224-3]` is note 3 of episode 22.4; `[^220-n]` in the chapter head. Results of chapters 1 to 21 are cited as (n.k).
- Episode files: `ch22/ep221.md` to `ch22/ep229.md`; scripts `code/ch22/ep22k_*.py`.

| Episode | Place, years | Order | Block | Fixed in this file |
|---|---|---|---|---|
| 22.1 | Aberdeen and Glenlair, 1859 to 1860 | 1 | (22.1) to (22.60) | (22.1) to (22.40) and (22.50) |
| 22.2 | Zürich, Aberdeen, Oxford, 1860 | 2 | (22.61) to (22.120) | (22.61) to (22.90) |
| 22.3 | Aberdeen, 1860 | 3 | (22.121) to (22.180) | (22.121) to (22.150) |
| 22.4 | Glenlair and Aberdeen, 1859 to 1860 | 4 | (22.181) to (22.240) | (22.181) to (22.215) |
| 22.5 | Glenlair and Kensington, 1863 to 1865 | 5 | (22.241) to (22.300) | (22.241) to (22.270) |
| 22.6 | London and Breslau, 1865 to 1866 | 6 | (22.301) to (22.360) | (22.301) to (22.340) |
| 22.7 | Zürich, 1861 to 1862 | 7 | (22.361) to (22.420) | (22.361) to (22.390) |
| 22.8 | London, 1866 | 8 | (22.421) to (22.480) | (22.421) to (22.455) |
| 22.9 | London, 1866 to 1867 | 9 | (22.481) to (22.540) | (22.481) to (22.510) |

# Part 2. Equation blocks and situations by episode (frame for the episode writers)

Form of a block. S = statement with its status label. G = gaps and flags. `[units.py §n]` = the section of `code/ch22/units.py` that checks the numbers (§0 units and identities; §1 dates, weekdays, day counts; §2 the law of speeds; §3 the prediction; §4 the lecture; §5 the paper of 1867 and Clausius; §6 page and leaf rules). `[modern]` = `code/ch22/ch22_modern_values.py`. Each fixed line says PRINTED (read on a page image in step 6, label IMG), OCR only (machine text only), RECOMPUTED (by units.py) or TEST for each number. A writer may add reserved numbers and may not move a fixed number. A writer reads the page image of every quotation letter by letter before the episode prints it, and does not copy an inference of step 6 whose input is not printed.

**Leaf rules** (tested on a page image by the step 6 agents): Phil. Mag. 19 (`londonedinburghp19maga`) leaf = page + 16; Phil. Mag. 20 (`bub_gb_UFRGAAAAcAAJ`) leaf = page + 14; Phil. Trans. 156 leaf = page + 15; Phil. Trans. 157 leaf = page + 13; Annalen 115 leaf = page + 11; Life (`lifeofjamesclerk00campuoft`) leaf = page + 40; Stokes Memoir vol. 2 (`memoirscientific02stokuoft`) leaf = page + 16; Aberdeen Report (`reportofbritisha60adva`) p. 9 is leaf 407; Oxford Report (`reportofbritisha61brit`) p. 15 is leaf 351 [units.py §6]. **Licence:** the BHL scans (Phil. Mag. 19, the Reports of 1859 and 1860) are CC BY-NC: text only, never a figure; the Memoir (1907) is text only; the Zenodo copies of any Annalen article are CC0 deposits: reading only. W1b decides the images.

## Episode 22.1. Aberdeen, Wednesday 21 September 1859, and Part I of January 1860

**Situation.** Chapter 21 ended on Meyer's page of 1864: a ratio of mean speeds taken from a ratio of mean living forces, and no word on the spread. Part I answers for a gas of equal elastic spheres. Its first page carries a footnote: "Communicated by the Author, having been read at the Meeting of the British Association at Aberdeen, September 21, 1859"; the author is "Professor of Natural Philosophy in Marischal College and University of Aberdeen". The Report of that meeting prints a 20-line abstract on p. 9 of the Transactions of the Sections with four numbered results. Maxwell wrote the first three to Stokes on Monday 30 May 1859. **The first sentence picks up the last paragraph of 21.9** (Meyer's ratio) **and does not repeat it.**

**(22.1)** S: The date step (RECOMPUTED [units.py §1]). Wednesday 21 September 1859 is 348 days before Monday 3 September 1860, 558 days after Friday 12 March 1858, 114 days after Monday 30 May 1859 and 217 days before Wednesday 25 April 1860. [comparison by this book] G: **no document of the time names Aberdeen and Karlsruhe together**; the Aberdeen meeting ran Wednesday 14 to Wednesday 21 September 1859 (the Report, OCR) and the day of the sectional reading is not found (the footnote of Part I names 21 September).

**(22.2)** S: The head and the footnote (PRINTED, IMG p. 19). "V. *Illustrations of the Dynamical Theory of Gases.*--Part I. *On the Motions and Collisions of Perfectly Elastic Spheres.* *By* J. C. MAXWELL, *M.A., Professor of Natural Philosophy in Marischal College and University of Aberdeen*" and the footnote of the asterisk (IMG; the print is blurred, OCR and image agree on the year). [historical claim] G: the writer reads the last digit of the year on the image.

**(22.3)** S: The abstract in the Report of 1859 (PRINTED, IMG p. 9, leaf 407). "The velocities of the particles are not uniform, but vary so that they deviate from the mean value by a law well known in the 'method of least squares.'"; "Two different sets of particles will distribute their velocities, so that their *vires vivae* will be equal; and this leads to the chemical law, that the equivalents of gases are proportional to their specific gravities"; "From Prof. Stokes's experiments on friction in air, it appears that the distance travelled by a particle between consecutive collisions is about 1/447,000th of an inch, the mean velocity being about 1505 feet per second; and therefore each particle makes 8,077,200,000 collisions per second"; the diffusion laws "as established by the Master of the Mint" are "deduced from this theory". The print spells "Claussens". [historical claim] G: no day, place or "read" line on the page; the check of the product is (22.50) [units.py §2].

**(22.4)** S: Maxwell as a Secretary (OCR only, officers of Section A, Aberdeen 1859). "Secretaries.--Professor Stevelly, LL.D.; H. J. S. Smith, M.A.; J. Pope Hennessy, M.P.; Professor Maxwell, F.R.S.E." [historical claim] G: OCR only; Professor William Thomson is a Vice-President of the section: a name on a list, not a tie.

**(22.5)** S: The letter of Monday 30 May 1859 (Memoir vol. 2 pp. 8 to 10; the sentences OCR only unless the writer reads the image). "I saw in the Philosophical Magazine of February, '59, a paper by Clausius on the 'mean length of path ...'"; "Of course my particles have not all the same velocity, but the velocities are distributed according to the same formula as the errors are distributed in the theory of least squares"; "If two sets of particles act on each other the mean vis viva of a particle will become the same for both, which implies, that equal volumes of gases at same press. and temp. have the same number of particles, that is, are chemical equivalents. This is one satisfactory result at least"; "I have done so as an exercise in mechanics". [historical claim] G: the law and the equal living force stand in the letter 114 days before the reading; the friction result of the same letter is the subject of 22.4; Stokes's answer is not found.

**(22.6)** S: The names of the first paragraph (PRINTED, IMG p. 19). "Daniel Bernouilli, Herapath, Joule, Krönig, Clausius, &c. have shown that the relations between pressure, temperature, and density in a perfect gas can be explained by supposing the particles to move with uniform velocity in straight lines"; "M. Clausius has determined the mean length of path in terms of the average distance of the particles, and the distance between the centres of two particles when collision takes place." [historical claim] G: the print's spelling "Bernouilli"; no paper is cited at this place; p. 28 cites "Philosophical Magazine, February 1859"; a use of work is not a tie.

**(22.7)** S: The model and the plan (PRINTED, IMG p. 20). "I shall demonstrate the laws of motion of an indefinite number of small, hard, and perfectly elastic spheres acting on one another only during impact"; "If experiments on gases are inconsistent with the hypothesis of these propositions, then our theory, though consistent with itself, is proved to be incapable of explaining the phaenomena of gases"; "We have at present no means of ascertaining either of these distances"; the alternative of "centres of force". [historical claim]

**(22.8)** S: Prop. I (PRINTED, IMG pp. 20 to 21). For two spheres with velocities inversely as the masses, the components along the line of centres are exactly reversed and the perpendicular components are unchanged; each ball keeps its speed. [derivation] G: the case is that of the centre of mass at rest; the print gives no derivation of the reversal.

**(22.9)** S: Prop. II (PRINTED, IMG p. 21). The probability that the line of motion passes at a distance between $r$ and $r + dr$ from the centre of the other ball is $2r\,dr/s^2$; with $r = s\sin(\phi/2)$ it becomes $\tfrac12\sin\phi\,d\phi$; the area of a zone of the unit sphere is $2\pi\sin\phi\,d\phi$; so the probability of a direction through a small area $\omega$ is $\omega/4\pi$: all directions of rebound are equally likely. [derivation] G: "Within this circle every position is equally probable" is stated and not justified.

**(22.10)** S: The step of (22.9) written out (RECOMPUTED, step 6 script; PASS). $dr = \tfrac s2\cos(\phi/2)\,d\phi$, so $2r\,dr/s^2 = \tfrac12\sin\phi\,d\phi$; dividing by $2\pi\sin\phi\,d\phi$ gives $1/4\pi$ per unit area. [derivation]

**(22.11)** S: Prop. III (PRINTED, IMG pp. 21 to 22). After impact each ball has the velocity of the centre of gravity plus its velocity relative to it, the latter in any direction with equal probability. [derivation]

**(22.12)** S: Prop. IV, the question (PRINTED, IMG p. 22). "To find the average number of particles whose velocities lie between given limits, after a great number of collisions among a great number of equal particles." [historical claim] G: no argument that a final state is reached or that it is unique; **Props. I to III are not used in the proof of Prop. IV** (the step 6 agent's check).

**(22.13)** S: The setting (PRINTED, IMG p. 22). The number of particles with component $x$ between $x$ and $x + dx$ is $N f(x)\,dx$; "$f$ always stands for the same function"; the same for $y$ and $z$. [derivation]

**(22.14)** S: The one sentence of independence (PRINTED, IMG p. 22). "Now the existence of the velocity *x* does not in any way affect that of the velocities *y* or *z*, since these are all at right angles to each other and independent, so that the number of particles whose velocity lies between *x* and *x* + *dx*, and also between *y* and *y* + *dy*, and also between *z* and *z* + *dz*, is $N f(x) f(y) f(z)\,dx\,dy\,dz$." [historical claim] G: **the only reason printed is the right angles of the axes**; the word "precarious" is Maxwell's word of 1867 and is not in Part I.

**(22.15)** S: Isotropy (PRINTED, IMG p. 22). "If we suppose the N particles to start from the origin at the same instant, then this will be the number in the element of volume ($dx\,dy\,dz$) after unit of time ... But the directions of the coordinates are perfectly arbitrary, and therefore this number must depend on the distance from the origin alone, that is $f(x)f(y)f(z) = \phi(x^2 + y^2 + z^2)$." [derivation] G: "start from the origin at the same instant" is a device (the print's word is "suppose"); the particles do not start from the origin.

**(22.16)** S: The solution as printed (PRINTED, IMG p. 23). "Solving this functional equation, we find $f(x) = C e^{A x^2}$, $\phi(r^2) = C^3 e^{A r^2}$." [derivation] G: **the solution is not derived on the page**; differentiability is not stated.

**(22.17)** S: The solution written out (this book; RECOMPUTED [units.py §2]). With $g = \ln f$ and $h = \ln\phi$ (positive differentiable $f$): $g(x) + g(y) + g(z) = h(x^2 + y^2 + z^2)$. Differentiating in $x$ and in $y$ gives $g'(x) = 2x\,h'$ and $g'(y) = 2y\,h'$ with the same $h'$, so $g'(x)/x = g'(y)/y$ is a constant $2A$; $g = A x^2 + c$ and $f = C e^{A x^2}$. [derivation] G: positivity and differentiability are assumptions of this book's layer.

**(22.18)** S: The sign and the constant (PRINTED, IMG p. 23; RECOMPUTED). $A$ positive makes the number of particles infinite; so "$A$ negative and equal to $-1/\alpha^2$"; $\int_{-\infty}^{\infty} e^{-x^2/\alpha^2}dx = \alpha\sqrt{\pi}$ gives $C = 1/(\alpha\sqrt{\pi})$ [units.py §2]. [derivation] G: the chapter proves the Gauss integral (the square in polar coordinates) in its own line.

**(22.19)** S: Eq. (1) of Part I (PRINTED; RECOMPUTED). The number with component between $x$ and $x + dx$ is $N\dfrac{1}{\alpha\sqrt{\pi}}e^{-x^2/\alpha^2}dx$. [derivation]

**(22.20)** S: Eq. (2) (PRINTED; RECOMPUTED). The number with speed between $c$ and $c + dc$ is $N\dfrac{4}{\alpha^3\sqrt{\pi}}c^2e^{-c^2/\alpha^2}dc$; its integral over $c$ from 0 to infinity is $N$. [derivation]

**(22.21)** S: Eq. (3), the mean speed (PRINTED; RECOMPUTED). $\bar c = 2\alpha/\sqrt{\pi}$. [derivation]

**(22.22)** S: Eq. (4), the mean of the squares (PRINTED; RECOMPUTED). $\langle c^2\rangle = \tfrac32\alpha^2$; "greater than the square of the mean velocity, as it ought to be"; the ratio $\langle c^2\rangle/\bar c^2 = 3\pi/8 = 1.1781$ [units.py §2]. [derivation]

**(22.23)** S: The comparison with errors (PRINTED, IMG p. 23). "the velocities are distributed among the particles according to the same law as the errors are distributed among the observations in the theory of the 'method of least squares.'" No author is named in the print. [historical claim]

**(22.24)** S: What the proof uses (this book). (a) the same $f$ for the three axes; (b) independence of the three components; (c) isotropy; (d) positivity and differentiability of $f$; (e) a final state, reached and unique, for which the print gives no argument. [derivation] G: **22.8 returns to this list when Maxwell writes "As this assumption may appear precarious".**

**(22.25)** S: Prop. V, the relative velocity (PRINTED, IMG p. 24; RECOMPUTED [units.py §2]). For two systems with moduli $\alpha_1$ and $\alpha_2$ the number of pairs with relative component between $y$ and $y + dy$ follows the law with $\alpha^2 = \alpha_1^2 + \alpha_2^2$ (eq. 5); the integral over $x$ of $\exp(-x^2/\alpha_1^2 - (x + y)^2/\alpha_2^2)$ is $\sqrt{\pi}\,\alpha_1\alpha_2(\alpha_1^2 + \alpha_2^2)^{-1/2}e^{-y^2/(\alpha_1^2 + \alpha_2^2)}$ (checked numerically at two points). [derivation] G: the print gives the result and not the integration.

**(22.26)** S: The mean relative speed (PRINTED; RECOMPUTED). $\sqrt{\bar c_1^2 + \bar c_2^2} = (2/\sqrt\pi)\sqrt{\alpha_1^2 + \alpha_2^2}$. [derivation]

**(22.27)** S: Prop. VI, the geometry (PRINTED, IMG p. 25). Masses $P$, $Q$; mean speeds $p$, $q$ before and $p'$, $q'$ after one impact; $AO = p$, $OB = q$ at a right angle; $OG = \sqrt{P^2p^2 + Q^2q^2}/(P + Q)$; $aGb$ at right angles to $OG$; the printed $p'$ and $q'$ [units.py §2: the printed forms agree with $|Oa|^2 = |OG|^2 + |Ga|^2$]. [derivation] G: **one geometry is chosen**; the average over the directions is not printed.

**(22.28)** S: Eq. (6) (PRINTED; RECOMPUTED). $Pp'^2 - Qq'^2 = \left(\dfrac{P - Q}{P + Q}\right)^2(Pp^2 - Qq^2)$; the factor is below 1 for positive $P$, $Q$ with $P \ne Q$ ($1/9$ for $P = 2Q$). [derivation] G: for $P = Q$ the factor is 0 and the print's argument covers the case without a remark.

**(22.29)** S: The conclusion and eq. (7) (PRINTED, IMG p. 25). "It appears therefore that the quantity $Pp^2 - Qq^2$ is diminished at every impact in the same ratio, so that after many impacts it will vanish, and then $Pp^2 = Qq^2$"; for any number of kinds $Pp^2 = Qq^2 = Rr^2$, &c. [derivation] G: the proof is for mean values with one geometry and a repeated impact; "it appears" is the print's verb.

**(22.30)** S: The same condition in the paper of 1867 (pointer to 22.8). $M_1\alpha^2 = M_2\beta^2$ [units.py §5]; with (3) it is $Pp^2 = Qq^2$ of (22.29). [derivation]

**(22.31)** S: Prop. X (PRINTED, IMG pp. 27 to 28; RECOMPUTED [units.py §2]). "The probability of a particle being stopped while passing through a distance $dx$ is $\alpha\,dx$" (the chapter writes $\omega\,dx$); the number reaching $x$ is $Ne^{-\omega x}$; $\ell = 1/\omega$; the fraction reaching $n\ell$ is $e^{-n}$. [derivation] G: constant probability per unit path is an assumption; the print has "Let us suppose".

**(22.32)** S: The count of collisions (PRINTED, IMG p. 28). For a particle of speed $v_1$ among others at rest the number of collisions per unit path is $\pi s^2N$; with relative speed $v$ it is $(v/v_1)\pi s^2N$. [derivation]

**(22.33)** S: The two numbers (PRINTED, IMG p. 28; RECOMPUTED [units.py §2]). "If $v_2$ be the actual velocity of the other particles, then $v = \sqrt{v_1^2 + v_2^2}$. If $v_1 = v_2$, then $v = \sqrt2\,v_1$, and $\alpha = \sqrt2\,\pi s^2N$"; and the note "M. Clausius makes $\alpha = \tfrac43\pi s^2N$." The ratio $3\sqrt2/4 = 1.0607$. [derivation] G: **the print does not say which assumption on the speeds the line uses**; the writer reads the words on the image.

**(22.34)** S: Two exact results for two assumptions (this book; RECOMPUTED [units.py §2]). For all speeds equal to $w$ and all directions equally likely the mean relative speed is $\tfrac43w$ (Clausius's number); for the law of Prop. IV in both systems with $\alpha_1 = \alpha_2$ it is $\sqrt2\,\bar c$ (Maxwell's number, from (22.26)). [derivation] G: the chapter does not say which is right for a gas; 22.2 gives what Clausius printed.

**(22.35)** S: Prop. XII (PRINTED, IMG p. 30; RECOMPUTED). $p = \tfrac13MNv^2$ (22); with $MN = \rho$ and $v^2 = 3\kappa$: $p = \kappa\rho$, "which is Boyle and Mariotte's law"; $\alpha^2 = 2\kappa$ (23). [derivation] G: the letter $v$ changes meaning between p. 30 (root of the mean square) and p. 32 (mean speed): see 22.4.

**(22.36)** S: Equal numbers in equal volumes (PRINTED, IMG p. 30). "From this it appears that $N$ ... is the same for all gases at the same pressure and temperature. This result agrees with the chemical law, that equal volumes of gases are chemically equivalent." [historical claim] G: the first premise (the square of the velocity proportional to the absolute temperature and inversely to the specific gravity) has no source in the print; **no name of Avogadro, Ampere or Gay-Lussac occurs in Parts I to III** (0 hits).

**(22.37)** S: Meyer's ratio (this book; RECOMPUTED). With the law of Prop. IV for each gas and $P\alpha_1^2 = Q\alpha_2^2$, the mean speeds $2\alpha_i/\sqrt\pi$ are in the ratio $\alpha_1/\alpha_2 = \sqrt{Q/P}$: the step from the mean of the squares to the mean of the speeds is exact **because Prop. IV gives every gas the same shape of law**. [derivation by this book] G: this closes the doubt of 21.9 **inside the assumptions (22.24)**; Meyer's page of 1864 does not cite Maxwell.

**(22.38)** S: What the abstract and the letter share. Results 1 to 3 of the abstract are in the letter of 30 May 1859 with the same numbers (the letter has 8,077,000,000 and the abstract 8,077,200,000). [historical claim] G: result 4 (diffusion) is not in the letter pages read.

**(22.39)** S: What is not said. That Maxwell derived the law from the collisions (Props. I to III are not used in Prop. IV); that the hearers at Aberdeen heard the four results (the Report prints a written abstract); that Aberdeen and Karlsruhe were linked. [historical claim]

**(22.40)** S: The question of this episode. Part I states a law of speeds, derives it from one sentence of independence, derives the equal living force of two kinds of particles for one geometry, and gives a path with the factor $\sqrt2$ where Clausius has $4/3$. [historical claim]

**(22.50)** S: The product in the abstract (RECOMPUTED [units.py §2]). $1505\times12 = 18\,060$ inch/s; $18\,060\times447\,000 = 8\,072\,820\,000$; the print gives 8,077,200,000 (ratio 1.00054); the print's figure equals $18\,060\times447\,243$. [comparison by this book] G: not an error flag; the print gives one significant figure of uncertainty at most.

**Reserved numbers:** (22.41) to (22.49) and (22.51) to (22.60). **Consequence.** The episode shows the law, the proof and the assumption it rests on, and hands to the first person who writes about the factor: Clausius, in a letter dated 25 April 1860, 217 days after the reading.

## Episode 22.2. The letter of Wednesday 25 April 1860, and Parts II and III

**Situation.** The number of June 1860 of the *Philosophical Magazine* prints, on pp. 434 to 436 of vol. 19, a letter of Clausius "Zurich, April 25, 1860", "On the Dynamical Theory of Gases". It says that Maxwell arrives at the ratio $1:\sqrt2$ where Clausius had $1:4/3$ and proves the $4/3$. Maxwell's Parts II and III stand in the number of July 1860 (vol. 20, pp. 21 to 37). **The first sentence picks up the note of p. 28 that ended 22.1.**

**(22.61)** S: The letter (PRINTED, IMG pp. 434 to 436). Dated "Zurich, April 25, 1860", a Wednesday; 217 days after Wednesday 21 September 1859 and 131 days before Monday 3 September 1860 [units.py §1]. [historical claim] G: the day of issue of the number is not found; the letter's opening ("Having waited in vain for the promised continuation") is read on the image before it is quoted.

**(22.62)** S: The two ratios (PRINTED, IMG p. 434 or 435; the writer finds the line). Clausius states that Maxwell "arrives at the ratio 1 : $\sqrt2$ instead of 1 : 4/3" and that he feels "called upon to prove the accuracy of my former statement". [historical claim] G: the exact words are those of the ledger rows L-S22-14 to 16; the writer copies from the image.

**(22.63)** S: The sentence of p. 436 (PRINTED, IMG, read by the S6c agent). "According to Prof. Maxwell, the value in question is $r = \sqrt{u^2 + v^2}$; whence, when $u = v$, follows $r = v\sqrt2$. This value is incorrect, however, as will be seen from the following considerations", and at the end "... both results coincide in value with $r = 4/3\,v$, and thus verify my assertion". [historical claim]

**(22.64)** S: The two means (RECOMPUTED [units.py §2]). For two particles of one speed $w$ and every direction equally likely, the mean relative speed is $\tfrac43w$; for the law of Prop. IV it is $\sqrt2\,\bar c$ ((22.34) of 22.1). [derivation] G: **the two are exact for two assumptions about the speeds**; the letter does not name the assumption behind Maxwell's number.

**(22.65)** S: The class (this book). The letter is a judgement in print on Part I by name; Part I's note of p. 28 is a use of work and a stated difference. [historical claim] G: **no printed answer of Maxwell was found**: "Clausius" has 0 hits in vol. 20 of the Phil. Mag. (both scans; the only "Clausi" hit is "Clausilia", a snail); later volumes were not searched.

**(22.66)** S: Parts II and III (PRINTED, IMG, vol. 20 pp. 21 to 37). Part II (pp. 21 to 33): diffusion, conduction and friction of mixed gases, Props. XIV to XXI; Graham's passage of gases "directly as the square roots of their specific gravities" (p. 27); one experiment on olefiant gas gives $\ell = 0.00000256$ inch $= 1/389\,000$ inch (390 625 against 389 000) [units.py §2]. Part III (pp. 33 to 37): collision of bodies of any form. [historical claim] G: the olefiant-gas datum is second hand (Herapath, from Brande's *Quarterly Journal of Science* vol. xviii p. 76).

**(22.67)** S: What Parts II and III do not contain (OCR search, vol. 20). 0 hits for "Clausius"; no sentence on the ratio $4/3$; no new derivation of the factor $\sqrt2$. [historical claim] G: OCR search; the writer reads the heads of Parts II and III on the image.

**(22.68)** S: The Oxford abstract (IMG p. 15). Report of the Thirtieth Meeting (Oxford, 1860), Transactions of the Sections p. 15: "On the Results of Bernoulli's Theory of Gases as applied to their Internal Friction, their Diffusion, and their Conductivity for Heat. By Professor MAXWELL, F.R.S.E. The substance of this paper is to be found in the 'Philosophical Magazine' for January and July 1860." The lives report finds Stokes and Graham named in it; **"Clausius" occurs 0 times in the Report of 1860** (`22:L-V22-4`). The Life pp. 314 to 315 (OCR) says that in June 1860 Maxwell "presented to Section A a most important paper on Bernoulli's Theory of Gases". [historical claim] G: the day of the sectional reading is not found; Maxwell was in Oxford on Sunday 1 July 1860 (Life p. 334, OCR); the meeting began Wednesday 27 June 1860.

**(22.69)** S: Counts (RECOMPUTED [units.py §1]). Wednesday 25 April to Wednesday 27 June 1860: 63 days; 27 June to Monday 3 September 1860: 68 days; the letter to Monday 21 April 1862: 726 days. [comparison by this book]

**(22.69a)** S: Niven's note of 1890 (reprint vol. 1 p. 387, footnote, IMG leaf 435; `22:L-S22-17`; type R). "This step is, however, open to objection, and in fact if we take the expressions given above for the mean velocity, treating $u$ and $v$ as the velocities of two particles which may have any values between 0 and infinity, to calculate the mean relative velocity we should proceed as follows:" [historical claim] G: an editor 30 years later; the note names the letter as "Vol I. pp. 434--6" (the volume is vol. 19 of the fourth series); the chapter marks it as type R and rests no claim on it. A second note, p. 392 (`22:L-S22-24`): "The methods and results of this paper have been criticised by Clausius in a memoir published in Poggendorff's Annalen, Vol. cxv., and in the Philosophical Magazine, Vol xxiii."

**(22.70)** S: What is not said. That Maxwell "answered" Clausius in 1860; that either was persuaded; that $4/3$ is right and $\sqrt2$ wrong. [historical claim]

**Reserved numbers:** (22.71) to (22.120) except the fixed (22.61) to (22.70). **Consequence.** The episode closes the first printed exchange (one direction) and hands to the sentence of Part III that no print before it had: the specific heats.

## Episode 22.3. The sentence on the specific heats

**Situation.** Part III (Phil. Mag. 20, pp. 33 to 37) carries Prop. XXII (collision of bodies of any form) and Prop. XXIII (the average living force of translation and of rotation). Maxwell concludes against "the unqualified acceptation of the hypothesis that gases are such systems of hard elastic particles". **The first sentence picks up the same July 1860 number.**

**(22.121)** S: The reason for rotation (PRINTED, IMG p. 33). For bodies that are not spherical the force of impact does not pass through the centres, so translation and rotation exchange living force; "the reasoning of Prop. IV. will apply to rotation as well as velocity". [derivation] G: **no separate argument for the rotations**; the three rotations are taken to be "related to each other in the same way" as the three velocities.

**(22.122)** S: Prop. XXII (PRINTED, IMG p. 35, leaf 49). Velocities after impact, eqs. (65) to (69); (66) $v_1 + v_1' - v_2 - v_2' = 0$ and (67) $v_1 - v_2 = v_2' - v_1'$. [derivation] G: the equations are **not re-derived by the step 6 agent**; the writer derives them from conservation of momentum, of angular momentum and of living force.

**(22.123)** S: Prop. XXIII (PRINTED, IMG pp. 35 to 36). Square the equation, take means; "this equation cannot subsist unless $M_1U_1^2 = M_2U_2^2 = A_1p_1^2 = A_2p_2^2 = \&c.$" "since there are collisions in every possible way"; "the average vis viva of translation along each of the three axes is the same in all the systems, and equal to the average vis viva of rotation about each of the three principal axes". [derivation] G: the argument is for mean values; the writer states the assumptions.

**(22.124)** S: The number (PRINTED, IMG p. 36; RECOMPUTED [units.py §2]). $\beta = 2$ by the hypothesis; $\beta = 2/(3(\gamma - 1))$; $\gamma = 4/3$ for $\beta = 2$; $\beta = 1.634$ for $\gamma = 1.408$ and $1.630$ for $\gamma = 1.409$. The print calls $\gamma = 1.408$ "the ascertained fact" and gives no source. [derivation] G: **1.408 has no citation**; the paper of 1867 prints 1.409 (pp. 79, 87).

**(22.125)** S: The sentence (PRINTED, IMG p. 36). "This result (which is true, however nearly the bodies approach the spherical form, provided the motion of rotation is at all affected by the collisions) seems decisive against the unqualified acceptation of the hypothesis that gases are such systems of hard elastic particles." [historical claim] G: **the verb is "seems decisive", the object is "the unqualified acceptation"**; the chapter does not write "refuted" or "proved".

**(22.126)** S: The last page (PRINTED, IMG p. 37). "a system of such particles could not possibly satisfy the known relation between the two specific heats of all gases"; "the resistance of air to the conduction of heat is 10,000,000 that of copper, a result in accordance with experience" (the reprint has "10,000,000 times that of copper": a word added). [historical claim] G: no test is printed; Niven's note on p. 405 of the reprint (type R, 1890) gives Clausius's figure "about 7000 times greater than that of copper"; $10\,000\,000/7000 = 1428.6$ [units.py §2].

**(22.127)** S: The Oxford abstract (OCR p. 16). "This relation would make the ratio of specific heat at constant pressure to that at constant volume to be 1.33, whereas we know that for air it is 1.408. This result of the dynamical theory, being at variance with experiment, overturns the whole hypothesis, however satisfactory the other results may be." [historical claim] G: OCR only; "overturns" is the abstract's verb and not Part III's.

**(22.128)** S: The three wordings (this book). "seems decisive against the unqualified acceptation" (p. 36); "could not possibly satisfy" (p. 37); "overturns the whole hypothesis" (Oxford abstract). The writer prints the three and does not choose. [comparison by this book]

**(22.129)** S: What is not said. That Maxwell gave up the model in 1860 (the paper of 1867 changes it, 22.8); that the sentence addresses Clausius (Part III does not name him here). [historical claim]

**Reserved numbers:** (22.130) to (22.180) except the fixed (22.121) to (22.129). **Consequence.** The episode ends the law of 1860 with its limits and hands to the result that Part I called "very startling": the friction.

## Episode 22.4. The prediction that startled its author

**Situation.** Prop. XIII (Part I, pp. 31 to 32) derives $\mu = \tfrac13\rho\ell v$ from the model and so predicts that the friction of a gas does not depend on its density. The print calls the result "very startling" and says the only experiment its author knows "does not seem to confirm it" (the writer copies the words from p. 32). The same result stands in the letter to Stokes of Monday 30 May 1859, 114 days before the reading at Aberdeen: "One curious result is that $\mu$ is independent of the density ..." and "Have you the means of refuting this result of the hypothesis?" **The first sentence picks up the last sentence of 22.3 (the friction is the first consequence the Oxford abstract does not name).**

**(22.181)** S: The setting (PRINTED, IMG p. 31). Two layers of gas slide with mean velocity $u = A + Bz$; $F$ is the friction per unit area; $\mu$ the coefficient with $F = \mu\,du/dz$. [derivation] G: the unit is not printed.

**(22.182)** S: The collision count (PRINTED p. 29, eqs. (18), (19)). Particles of a stratum $dz$ make $N\,dz\,v/\ell$ collisions per unit time; those that travel $n\ell$ before the next collision are $N(v/\ell)e^{-n}dz\,dn$. [derivation] G: **assumption (c)**: one speed $v$ for every particle and one path law $e^{-n}$ with one $\ell$; the print does not flag it.

**(22.183)** S: The layer where the particle ends (PRINTED, p. 31; RECOMPUTED [units.py §3]). The number that end in the layer $dz'$ is $\dfrac{Nv}{2n\ell^2}e^{-n}dz\,dz'\,dn$ (eq. 19 times $dz'/(2n\ell)$). [derivation] G: **assumption (a)**: the directions of the paths are uniform over the sphere; the print does not say so.

**(22.184)** S: The momentum carried (PRINTED, p. 31). Each particle carries $MB(z - z')$ ("mean velocity ... before impact $A + Bz$, and after impact $A + Bz'$"). [derivation] G: **assumption (b)**: the particle takes the mean velocity of the layer where it started and gives it up in the layer where it ends, with no collision on the way. **Sign:** the print writes $(z - z')$ with limits 0 to $z - n\ell$, which gives $(z^2 - n^2\ell^2)/2$, opposite to $(n^2\ell^2 - z^2)/2$ of the step before; the result $\tfrac16MNB\ell vn^2e^{-n}dn$ is the same [units.py §3].

**(22.185)** S: The three integrals (PRINTED, p. 31; RECOMPUTED with sympy [units.py §3]). Integral over $z'$: $\tfrac12NMB\dfrac{v}{2n\ell^2}(n^2\ell^2 - z^2)e^{-n}dz\,dn$; over $z$ from 0 to $n\ell$: $\tfrac16MNB\ell vn^2e^{-n}dn$; over $n$ from 0 to infinity ($\int n^2e^{-n}dn = 2$): $F = \tfrac13MN\ell vB$. [derivation]

**(22.186)** S: The coefficient (PRINTED, eq. (24); RECOMPUTED). $\mu = \tfrac13\rho\ell v$; with $\ell = 1/(\sqrt2\pi s^2N)$ and $\rho = MN$: $\mu = Mv/(3\sqrt2\pi s^2)$; $\partial\mu/\partial N = 0$ at fixed $M$, $v$, $s$ [units.py §3]. [derivation] G: **the factor $1/3$ is exact only inside (a) to (c)**; the print does not say it is approximate.

**(22.187)** S: The independence (PRINTED, p. 32). "the coefficient of friction is independent of the density." [historical claim] G: it holds for fixed $v$; $v^2$ is proportional to the temperature and inversely to the specific gravity (p. 30), so the speed at a given temperature does not depend on the density: a premise.

**(22.188)** S: The formula for the path (PRINTED, eq. (25); RECOMPUTED). $\ell = \tfrac32(\mu/\rho)\sqrt{\pi/(2\kappa)}$ with $v = 2\alpha/\sqrt\pi$ and $\alpha^2 = 2\kappa$. [derivation] G: **two speeds under one letter**: (24) needs the speed of every particle and takes the mean speed $2\alpha/\sqrt\pi$; Prop. XII's $v$ is the root of the mean square, $v^2 = \tfrac32\alpha^2$.

**(22.189)** S: The numbers (PRINTED, IMG p. 32). $\sqrt{\mu/\rho} = .116$ "Professor Stokes finds by experiments on air" (no unit, no citation); "$\sqrt k = 930$ feet per second" for air at 60 degrees ("If we suppose": no source); $v = 1505$ feet per second; $\ell = 1/447\,000$ inch; 8,077,200,000 collisions per second. [historical claim] G: the unit of $.116$ is not printed; **only the reading in inch and second gives the print's $1/447\,000$**: $3\times(.116)^2/18\,060 = 2.2352\times10^{-6}$ inch, $1/\ell = 447\,384$ (0.09 per cent from the print); in foot and second it would be 3107 inch [units.py §3].

**(22.190)** S: The flag (RECOMPUTED [units.py §3]). The print's own formula with $\sqrt\kappa = 930$ gives $\bar c = 930\sqrt{8/\pi} = 1484.07$ feet per second; the print has 1505, which is 1.0141 of it; with 1484.07 the formula gives $1/441\,161$ inch, 1.31 per cent below the print's number. [comparison by this book] G: the arithmetic of the pair (1505, .116) is not in error; the input 1505 disagrees with eq. (23) to (25).

**(22.191)** S: The letter of 1859 has no factor $1/3$ (RECOMPUTED [units.py §3]). Its $\mu = MN\ell v = \rho\ell v$ with $\sqrt{\mu/\rho} = .116$ would give $1/1\,342\,152$ inch, three times shorter than the $1/447\,000$ of the same page of the Memoir. [comparison by this book] G: the letter's formula is read from OCR; the writer reads the image of Memoir vol. 2 p. 10 before the episode prints it.

**(22.192)** S: What is not said. That Prop. XIII was confirmed in 1860 (the print says the one experiment known "does not seem to confirm it"); that the number $1/447\,000$ is a measurement of a path (it is Part I's formula applied to Stokes's number and a supposed speed). [historical claim]

**(22.193)** S: The letter to Campbell of Tuesday 28 January 1862 (Life p. 332, OCR): "I was surprised to find ..." [historical claim] G: the full sentence is read on the image before the episode prints it; **the letter of 28 January 1862 is the Life's date**, the weekday is by `dates.py`.

**Reserved numbers:** (22.194) to (22.240) except the fixed (22.181) to (22.193). **Consequence.** The episode ends on the question to Stokes and hands to the answer by experiment.

## Episode 22.5. Thomson's problem of January 1865, and the apparatus

**Situation.** From 1 January 1860 to 8 February 1866 is 2230 days [units.py §1]. The lecture says a first attempt used brass discs in November 1863 (the print's own account; the writer reads the sentence on p. 250 or 251). In January 1865 Maxwell set a problem that bears on the edge of the discs. **The first sentence picks up the question to Stokes that ended 22.4.**

**(22.241)** S: The apparatus (PRINTED, IMG pp. 250 to 253, 263). A glass disc $A$ hung by a wire between two discs $B$ and $C$ (Plate XXI), moved to oscillate; mirror and scale; five arrangements of fixed discs with $N$ surfaces and gaps $b - \beta_s$ of 1.0, 0.5, 0.683, 0.425, 0.1847 inch; diameter of each movable disc 10.56 inches (p. 251); apparatus constructed by "Mr. Becker, of Messrs. Elliott Brothers" (p. 251). [historical claim] G: the Plate is not reproduced here; W1b decides.

**(22.242)** S: The edge. The disc has an edge, so the pressure near the rim is not that of the infinite plane; Maxwell treats it with a transformation of Thomson: "For the method of treating these conditions I am indebted to Professor W. Thomson, who has shown me how to transform these conditions into another set with which we are more familiar" (p. 261). [historical claim] G: **no letter, date or place is printed**; eq. (19) for the thick edge is not re-derived.

**(22.243)** S: The private letter (Life p. 341, IMG; Maxwell to C. H. Cay, Glenlair, Thursday 5 January 1865). Maxwell set Thomson the problem of "a set of lines ... so that the ultimate reticulations shall all be squares"; Thomson sent 18 pages and then solved it on Tuesday 3 January 1865 "in the railway from Largs". [historical claim] G: **the letter says Maxwell set the problem**, which is the reverse of "Thomson set Maxwell a problem"; whether the problem is the edge problem of the lecture is **an inference that no source states**; "thickdom" is Maxwell's private word. Thomson's letters are not found.

**(22.244)** S: The garret (Life p. 318, IMG). "Mrs. Maxwell acted as stoker" at 8 Palace Gardens Terrace; no month is on the page. [historical claim] G: Katherine is not named in the lecture, the abstract or the reprint (OCR search for "Mrs", "my wife", "Katherine").

**(22.245)** S: The date of experiment 62 (Table I head, IMG p. 265). Tuesday 9 May 1865; 198 days to Thursday 23 November 1865 (paper received) [units.py §1]. [historical claim] G: the lecture says "May 1865" for the room temperatures; the day is the table head's.

**(22.246)** S: The units (RECOMPUTED [units.py §0, §4; modern]). The lecture works in the inch, the grain and the second: $I = 175\,337$; $\mu = .00001492(461 + t_F)$; $.007802$ at 62 F. In foot units $.007802\times12 = .093624$, the $0.0936$ of 1867 [units.py §0]. In gram, metre and second the lecture gives $.01878(1 + .00365\,t_C)$; at 15 C it agrees with the inch-grain form to 0.5 per cent [units.py §4]. [comparison by this book]

**(22.247)** S: The thanks (PRINTED, IMG). Only W. Thomson is thanked in the lecture (p. 261). Stokes's pointer to Meyer in the Postscript is not worded as thanks; Becker is credited as maker. [historical claim]

**Reserved numbers:** (22.248) to (22.300) except the fixed (22.241) to (22.247). **Consequence.** The episode ends on the apparatus and the thanks; 22.6 begins with the lecture.

## Episode 22.6. The lecture of Thursday 8 February 1866: forty experiments, one erratum, one critic

**Situation.** "The Bakerian Lecture. On the Viscosity or Internal Friction of Air and other Gases", Phil. Trans. 156 pp. 249 to 268, received Thursday 23 November 1865 and read Thursday 8 February 1866 (77 days) [units.py §1]. The Note of Tuesday 6 February 1866 (2 days before the reading) says the moment of inertia was 1.012 of the true value. A Postscript is "Received December 7, 1865". **The first sentence picks up the apparatus of 22.5.**

**(22.301)** S: The measurement equation (PRINTED, p. 263, eq. (24)). $Q = NA/(2I(b - \beta_s)\ln10)$ with $A = \tfrac\pi2r^4 + 2\pi r^3\alpha_e$ (the edge term); $K_1 = .01568$, $K_2 = .01901$ (p. 264). [derivation] G: eq. (7) differs in sign between prints: first printing $p^2 - q^2 = \rho\ell/\mu$, reprint $q^2 - p^2 = \rho\ell/\mu$ (the derived one); the $c^4$ coefficients of (9) are printed 7/16, 215/16, 145/4 in both prints and are $-3$, 30, $-15$ in the step 6 derivation; the writer re-derives or states the gap.

**(22.302)** S: The slip (PRINTED, p. 264). $\beta_s = .0027$ inch with a probable error of 40 per cent; "I have no doubt that the true value of $\beta_s$ is zero". [measured finding] G: the statement rests on the printed 40 per cent.

**(22.303)** S: The number $(\pi/2)r^4$ (PRINTED p. 263; RECOMPUTED [units.py §4]). Printed 1112.8; from the printed diameter, $r = 5.28$: $(\pi/2)\times5.28^4 = 1220.83$; the printed value is 0.9115 of it (8.85 per cent less). The five printed values of $A$ are $1112.8$ plus the edge term to 0.011. [comparison by this book] G: the Leahy erratum on the errata leaf of the reprint vol. 2 (leaf 10 of `scientificpapers02maxwuoft`, type R; read on the image in W1b): "In the Bakerian Lecture at page 18, line 21, the value of $\frac\pi2 r^4$ is given as 1112.8, where $r$ is the radius of each of the movable discs ... with the value of the diameter as given at page 4, line 14, this number should be 1220.8. The values of the quantity $A$ in the fourth line of the Table given at page 19 should therefore all be increased by 108 ... Hence according to equations (23) and (24) the values of $\mu$ will be smaller than in the text and approximate to those obtained by more recent experiments. ... pointed out by Mr Leahy, Pembroke College, Cambridge." (the writer copies the exact words; $1220.83 - 1112.8 = 108.03$ [units.py §4]).

**(22.304)** S: The refit (RECOMPUTED [units.py §4]). With the Leahy factors (1.0693 to 1.0901 on the five arrangements) $\mu$ becomes 0.9144 (unweighted) or 0.9191 (weighted) of the printed value: 8.6 or 8.1 per cent smaller. [comparison by this book] G: this is the step 6 agent's refit; the lecture's own probable error is 0.36 per cent, which does not include this correction.

**(22.305)** S: The result (PRINTED, pp. 258, 264, 267). $\mu = .00001492\,(461 + t_F)$ with a probable error of 0.36 per cent; $.007802$ at 62 F; the Proceedings abstract prints the error as $.036$ per cent, a printer's slip or a different statement (the writer reads both). [measured finding] G: the print gives no spread for a single experiment; the forty residuals of Table III reach $-6.4$ per cent (row 2).

**(22.306)** S: The pressure test (PRINTED, Table IV p. 266; RECOMPUTED [units.py §4]). Twelve experiments at 0.50 to 29.90 inches (ratio 59.8). The printed differences of the logarithmic decrement $L - L'$ in units of $10^{-5}$ are $+167, -118, +279, -52, -37, +10, -133, -155, -69, -21, -134, +8$. The observed $L$ at 29.90 and 0.50 inch is .15377 and .15260 (+0.77 per cent; +0.49 per cent per second). The step 6 agent's largest spread over the twelve is 2.8 per cent and it is not the same quantity as the formal probable error. [measured finding] G: experiment 80 is printed $+279$ and recomputes to $+298$; $L'$ is a calculated value that uses $\mu$ independent of the pressure, so the table tests the density only through the fit.

**(22.307)** S: The temperature ratio (PRINTED p. 256 to 257; RECOMPUTED [units.py §4]). "The ratio of the upper temperature (185 F) to the lower (51), measured from $-461$ F, was 1.2605. The ratio of the viscosity at the upper temperature to that at the lower was 1.2624." $(185 + 461)/(51 + 461) = 1.26172$; zero point 463.4 gives 1.2605. [comparison by this book] G: 185 and 51 may be roundings of measured temperatures.

**(22.308)** S: Against the modern table (RECOMPUTED [modern]). $\mu = .007802$ (inch, grain, second) at 62 F converts to $1.9904\times10^{-5}$ kg/(m s); by the lecture's law at 59 F, $1.9790\times10^{-5}$; the ICAO standard value at 15 C is $1.7894\times10^{-5}$ (label SEC; read in the Wikipedia table that cites Tennent, *Science Data Book* 1971, not in Tennent itself); ratio 1.106; with the Leahy factors 1.011 to 1.016. [comparison by this book] G: the table is a standard atmosphere, not a measurement; the chapter says so.

**(22.309)** S: Meyer (PRINTED, Postscript p. 267 and p. 268). "Professor STOKES has directed my attention to a more recent memoir of M. O. E. MEYER"; Meyer's value is $.0360$ at 18 C in gram, metre, second against Maxwell's $.0200$, **1.8 times**; Meyer finds $\mu$ falls 28.9 per cent when the pressure falls to 1/3 and calls Maxwell's law "approximately right"; Maxwell: "I shall not say anything of this part of his paper". [historical claim] G: **no answer of Meyer to Maxwell was found**; the class is judgements in print on each side; **Stokes's own value $.00417$ is about half of Maxwell's $.007802$ ($0.5345$)** [units.py §4]. The unit identity of the print: both prints are read letter by letter.

**(22.310)** S: What is not said. That the experiment of 1866 tested the law of speeds (it tested only that the friction does not depend on the density, and the proportion to the absolute temperature); that Maxwell's number was confirmed by Meyer's. [historical claim]

**Reserved numbers:** (22.311) to (22.360) except the fixed (22.301) to (22.310). **Consequence.** The episode ends on Meyer's finding against the pressure test; 22.7 turns to the other critic, Clausius.

## Episode 22.7. Clausius, 1862: the conduction of heat

**Situation.** Annalen 115 (1862) pp. 1 to 56, dated "Zürich, October 1861", "Ueber die Wärmeleitung gasförmiger Körper". **The first sentence picks up the end of 22.6 (two critics, Meyer and Clausius).**

**(22.361)** S: The sentence on Maxwell (PRINTED, IMG p. 5, leaf 16). "Im *Philosophical Magazine* vom vorigen Jahre befindet sich eine interessante Abhandlung von Maxwell ... indessen halte ich den Inhalt nicht in allen Punkten für richtig." Footnote 1: "Vol. XIX, p. 19 und Vol. XX, p. 21." The writer copies the full sentence from the image; the print writes "dafs". [historical claim] G: translation of the step 6 agent: "I do not hold the content to be correct in all points"; "the agreement of the final formula" is called "only an accident".

**(22.362)** S: The model (PRINTED, pp. 6 to 21). Clausius's model of §§3 to 7: molecules of one speed with a small common motion. His value for the strength of the conduction is $\tfrac5{12}$ of the product in the model; Maxwell's, in Clausius's account, is $\tfrac12$; the ratio is $5/6$ [units.py §5]. [derivation] G: **Clausius states that the root-mean-square speed used in §27 is strictly "nicht der richtige"** (p. 51).

**(22.363)** S: The result (PRINTED, pp. 47 to 53; RECOMPUTED [units.py §5]). Eq. (XIII): $G = -\tfrac5{12}kmN_0u^2(du/dx)\varepsilon$; $K_C = 202.1\,\gamma/\sqrt\sigma\cdot\varepsilon$ with the symbols of the print; for air $K = 11/4\,000\,000$ in the print's units; $202.1\times0.21803 = 44.06$ and $44.06/16\,000\,000$ agrees with $11/4\,000\,000$ within 0.14 per cent. [derivation] G: Clausius's mean path of Maxwell's value is "1/400000 English inch = 1/16 000 000 m" (p. 53), against Maxwell's 1/447 000 inch (ratio 1.1175) [units.py §0]; the second-order constants $r$ and $r'$ (p. 45 note 2) are not recomputed; eq. (47) prints $\mu$ where $u$ is meant.

**(22.364)** S: The two errors (PRINTED, pp. 47 to 48, footnote). Clausius names two errors in Maxwell's treatment that "partly cancel". [historical claim] G: the writer copies the footnote.

**(22.365)** S: The comparison with metals (PRINTED, pp. 53 to 56; RECOMPUTED [units.py §5]). Lead 14 heat units per hour per square metre against air $11/4\,000\,000$ per second: $14/3600\div11/4\,000\,000 = 1414.1$ (the print "1400 times"); p. 54 note 2 names two oversights in the comparison with copper (the unit of weight and of time). [derivation] G: the pound and the kilogram, and the hour and the second: the numbers of Part III p. 37 "have still to be multiplied by 4356" (Niven's note p. 405, type R).

**(22.366)** S: What Clausius uses and what he does not (PRINTED, pp. 10, 17, 50 to 51, 53, 56). He uses Maxwell's propositions on collisions and the mean path; **he does not use Maxwell's law of speeds** (pp. 17, 50 to 51). The paper does not cite the letter of 1860. [historical claim]

**(22.367)** S: The sentence to Campbell (Life p. 336, letter of Monday 21 April 1862, 726 days after the letter of 25 April 1860 [units.py §1]). "Hr. Clausius of Zurich, one of the heat philosophers, has been working at the theory of gases being little bodies flying about, and has found some cases in which he and I don't tally, so I am working it out again." [historical claim] G: this is the only private sentence found; the class is a private sentence, not a tie.

**Reserved numbers:** (22.368) to (22.420) except the fixed (22.361) to (22.367). **Consequence.** The episode ends on that sentence; 22.8 begins with the paper that Maxwell reads 1501 days later.

## Episode 22.8. The new proof and the molecules that repel as the fifth power

**Situation.** "On the Dynamical Theory of Gases", Phil. Trans. 157 pp. 49 to 88, received Wednesday 16 May 1866 and read Thursday 31 May 1866 (15 days); the number is of 1867. It changes the model and gives a second proof of the law. **The first sentence picks up the sentence to Campbell that ended 22.7 (1501 days between 21 April 1862 and the reading) and names the paper.**

**(22.421)** S: The programme (PRINTED, IMG p. 50). "I propose in this paper to apply this theory to the explanation of various properties of gases ... the Law of Equivalent Volumes. It also explains the diffusion of one gas through another, the internal friction of a gas, and the conduction of heat through gases." [historical claim]

**(22.422)** S: The sentences on persons (PRINTED, IMG p. 51). "It is to Professor CLAUSIUS, of Zurich, that we owe the most complete dynamical theory of gases"; "After reading his investigation of the distance described by each molecule between successive collisions, I published some propositions on the motions and collisions of perfectly elastic spheres"; **"I also gave a theory of diffusion of gases, which I now know to be erroneous, and there were several errors in my theory of the conduction of heat in gases which M. CLAUSIUS has pointed out in an elaborate memoir on that subject"** with the footnote "POGGENDORFF, Jan. 1862; Phil. Mag. June 1862". [historical claim] G: "erroneous" attaches to the theory of diffusion and the print does not say who showed it; **the print does not name the ratio of 1860** ($\sqrt2$ against $4/3$); no sentence of the paper accepts or rejects it (0 hits: see 22.9).

**(22.423)** S: The change of model (PRINTED, IMG p. 51). "... not as elastic spheres of definite radius, but as small bodies or groups of smaller molecules repelling one another with a force whose direction always passes very nearly through the centres of gravity ... I have made this modification of the theory in consequence of the results of my experiments on the viscosity of air at different temperatures, and I have deduced from these experiments that the repulsion is inversely as the *fifth* power of the distance." [historical claim] G: the reason is the experiment of 22.6 (the viscosity proportional to the absolute temperature); the print uses the same fact as a confirmation on p. 83 (22.449).

**(22.424)** S: The doubt about the earlier proof (PRINTED, IMG p. 62). The proof of 1860 assumed that the probability of a velocity component along $x$ is not affected by knowledge of the component along $y$; **"As this assumption may appear precarious, I shall now determine the form of the function in a different manner."** [historical claim] G: this is the assumption (b) of (22.24).

**(22.425)** S: The geometry (PRINTED, IMG pp. 62 to 63). Two kinds of molecule, masses $M_1$, $M_2$; the velocity of a molecule is a line $OA$ from a fixed point $O$; $f(r)$ is the number of line ends per element of volume; relative velocity $BA$, centre of gravity $G$ dividing $AB$ inversely as the masses, $GA = GA'$, $GB = GB'$ after the encounter, the relative velocity turned through $2\vartheta$. [derivation]

**(22.426)** S: The count of encounters (PRINTED, p. 63). The number of encounters of one kind per unit time is $f_1(a)f_2(b)\,dV^2\,F\,d\epsilon$ (20); the reverse encounters number $f_1(a')f_2(b')\,dV^2\,F'\,d\epsilon$ (21) with $F = F'$; when direct and reverse are equal, $f_1(a)f_2(b) = f_1(a')f_2(b')$ (22). [derivation] G: **G-R8-1** the equality of the volume elements of the four ends is asserted; **G-R8-2** $F = F'$ needs the symmetry of the orbit about the line of apses (p. 56 states it for the orbits).

**(22.427)** S: The energy equation (PRINTED, p. 63). (23) $M_1a^2 + M_2b^2 = M_1a'^2 + M_2b'^2$ "is the only relation". [derivation] G: **G-R8-3** the print does not use the conservation of momentum at this step.

**(22.428)** S: The solution (PRINTED, p. 63; RECOMPUTED [units.py §5]). (24) $f_1(a) = C_1e^{-a^2/\alpha^2}$, $f_2(b) = C_2e^{-b^2/\beta^2}$ with (25) $M_1\alpha^2 = M_2\beta^2$. The step from (22) and (23) to (24) is not shown in the print. With $g = \ln f$ and differentiability, (22) and (23) give $g_1'(u) - (M_1/M_2)g_2'(w) = 0$, so both derivatives equal one constant; the exponentials satisfy (22) when $M_1\alpha^2 = M_2\beta^2$ and fail otherwise [units.py §5]. [derivation] G: **G-R8-4** differentiability, a speed-only $f$ and every pair of speeds on the energy surface being reached are premises of this book's layer.

**(22.429)** S: The constant and the moments (PRINTED, pp. 64 to 65; RECOMPUTED [units.py §5]). (26) $dN_1 = N_1\alpha^{-3}\pi^{-3/2}e^{-(\xi^2+\eta^2+\zeta^2)/\alpha^2}d\xi\,d\eta\,d\zeta$; (28) mean speed $(2/\sqrt\pi)\alpha$; (29) mean square $\tfrac32\alpha^2$; (30) mean $\xi^2 = \alpha^2/2$; (31) mean $\xi^4 = 3(\text{mean }\xi^2)^2$. [derivation]

**(22.430)** S: Uniqueness (PRINTED, p. 64). The cycle $OA, OA', OA'', \ldots$ returning to $OA$; "Now it is impossible to assign a reason why the successive velocities of a molecule should be arranged in this cycle, rather than in the reverse order"; so "the distribution we have determined is the only one possible". [historical claim] G: **G-R8-5** a statement that a reason is lacking, not a derivation; the print limits it: the final state is reached "only when the molecules have had a great number of encounters", and for a gas in motion the form changes "only slightly".

**(22.431)** S: The stress and the time of relaxation (PRINTED, pp. 52 to 54 and 82; RECOMPUTED [units.py §0, §5]). $F = ES$; relaxation at the rate $F/T$; the coefficient of viscosity is $ET$; for a gas $E = p$; $\mu = pT$. For air $\mu = 0.0936$, $p = 477\,360\,000$ give $T = 1/5\,100\,000\,000$ s against the printed $1/5\,099\,100\,000$ s (ratio 1.00018). [derivation] G: the print's $p$ is 2119.5 pounds-weight per square foot, 1.0016 atmosphere (TEST: 7000 grains, $g = 32.174$ ft/s$^2$).

**(22.432)** S: The fifth power (PRINTED, pp. 54, 60 and 83; RECOMPUTED [units.py §5]). The viscosity temperature exponent for a force $r^{-n}$ is $(n + 3)/(2(n - 1))$: 1 at $n = 5$ ("proportional to the absolute temperature") and $1/2$ as $n \to \infty$ (hard spheres: "the square root of the absolute temperature"); the factor $V^{(n-5)/(n-1)}$ in the integrals is 1 at $n = 5$, so $V$ "will disappear" (p. 60). The independence of the density holds for every force law (p. 83). [derivation] G: **G-R9-3** the print's reason for $n = 5$ is the experiment of the viscosity and the print also gives the same fact as confirmation (p. 83: "This result is confirmed by the experiments"); the temperature exponent is the only test of $n = 5$.

**(22.433)** S: The table of p. 61 (PRINTED, IMG p. 61; the step 6 script). Fifteen rows for $\theta$ against $\phi$; $A_1 = 2.6595$ and $A_2 = 1.3682$; step 6 finds row $\phi = 10°$ not consistent ($\theta = 1°\,53'$, columns .01464 and .03689 against eq. (14): $2.08695°$, .011337 and .045287) and row $\phi = 35°$ column 2 printed .71433 against .91452 (neighbours .62942 and 1.02427); with .91452 the table gives $A_2 = 1.3631$, with .71433 $1.2596$; the quadratures of eq. (13) give $A_1 = 2.6511$ and $A_2 = 1.3703$ (differences $-0.32$ and $+0.15$ per cent). [comparison by this book] G: **the .71433 is probably a misprint** (the step 6 agent's inference, no print statement); this book's units.py does not rerun these quadratures (they need eq. (14)).

**(22.434)** S: The mixtures and diffusion (PRINTED, pp. 73 to 76, 84 to 85). $D = .0235$ from eq. (91) with $a = 0.57$ m and $T = 500$ s (Graham's tube); "only one third" of a value of .00682 (ratio 3.45); Table 2 on p. 85: rows sum to 100 per cent; calculated minus observed up to 0.0313; "These numbers are to be regarded as doubtful". [historical claim] G: **the table of $p_1/p$ on p. 75 does not follow from eq. (90) with the printed $T$** (at $t = T$: $5.4\times10^{-5}$ against the printed .01193; at $t = 12T$: .08779 against .08845); eq. (90) as read on the image has no factor $1/k^2$ for the terms $k = 2, 3$ while eq. (89) has $1/2^2$.

**(22.435)** S: The numbers of the conduction (PRINTED, pp. 85 to 88; RECOMPUTED [units.py §5b]). Eq. (149) $C = \dfrac{5}{3(\gamma - 1)}\dfrac{p/\rho}{\theta_0}\dfrac\mu s$ with $\gamma = 1.409$, $\sqrt{p/\rho} = 918.6$, $\theta_0 = 274.6$, $\mu = 0.0936$, $s = 1$ gives 1172.07; "2344 grains" is $2\times1172$; iron 3525 times air against 3459.8 recomputed from 0.0127, $1.9157\times10^{10}$, 60 and 1172 (ratio 1.0188); lead 1400 times (Clausius); oxygen, nitrogen and air equal; hydrogen about seven times; carbon dioxide about 7/9 (0.8012 recomputed). [comparison by this book] G: which input gives 3525 is not printed.

**(22.436)** S: What is not said. That Maxwell accepted Clausius's ratio of 1860 (not found); that the new proof is a proof of the first (it is a proof of the same law under other assumptions: the encounters, the symmetry and the energy equation); that the fifth power is a measurement (it is a choice with one test). [historical claim]

**Reserved numbers:** (22.437) to (22.480) except the fixed (22.421) to (22.436). **Consequence.** The episode ends on the first version of the temperature of a column of gas; 22.9 begins with the Addition.

## Episode 22.9. The Addition of 17 December 1866, and what was acknowledged

**Situation.** The Addition is dated Monday 17 December 1866, 200 days after the reading [units.py §1]. It corrects the result for a vertical column of gas. A footnote on p. 49 carries Thursday 7 March 1867. **The first sentence picks up the first version named at the end of 22.8.**

**(22.481)** S: The quantity (PRINTED, p. 85). The conduction rests on $\tfrac12\beta\rho(\xi^3 + \xi\eta^2 + \xi\zeta^2)$ (means over the molecules in an element); (142) $Q = M(u + \xi)\{\ldots\}$; (143) from (75), (77), (54), neglecting $\xi\eta$, $\xi^3$ and $\xi\eta^2$ when not multiplied by $k_1$. [derivation] G: **G-R10-1** (143) and the identities behind it are not derived or recomputed (pp. 71 to 77 are OCR).

**(22.482)** S: The fourth moments (PRINTED, p. 86; RECOMPUTED [units.py §5]). (144) mean $\xi^4 = 3(\text{mean }\xi^2)^2 = 3p^2/\rho^2$; (145), (146) $= p^2/\rho^2$ from the law of p. 64 (the print cites (29), (31), (32)). [derivation]

**(22.483)** S: The corrected equation (PRINTED, p. 86). (147) $5\beta\dfrac{p^2}{\rho\theta}\dfrac{d\theta}{dx} = -3k_1\rho^2A_2\beta\{\xi^3 + \xi\eta^2 + \xi\zeta^2\}$ with no $dp/dx$ term; the footnote: "The last term on the left-hand side was not multiplied by $\beta$"; the term it leaves is $2(\beta - 1)(p/\rho)(dp/dx)$. [derivation] G: the step 6 script reproduces both [units.py §5].

**(22.484)** S: The result (PRINTED, p. 86). "the flow of heat depends on the variation of temperature only, and not on the direction of the variation of pressure. A vertical column would therefore, when in thermal equilibrium, have the same temperature throughout." [historical claim]

**(22.485)** S: The history (PRINTED, pp. 86 to 87). The first result, "as sent to the Royal Society": the temperature falls with the height faster than by expansion, from $\xi^4$ taken as $\xi^2\cdot\xi^2$; **"I wrote to Professor Sir W. THOMSON about this result"**; the second result: the temperature increases with the height, "equally inconsistent with the second law". [historical claim] G: **the print gives no equation for either result; the letter's date and any answer are not printed** (G-R10-2, G-R10-5); the Proceedings abstract (Proc. R. Soc. 15 pp. 167 to 171) carries the first result.

**(22.486)** S: The argument in words (PRINTED, p. 87). Two columns of different substances in thermal contact at the bottom must have the same temperature at every height; so the temperature function of the height is the same for all substances. [derivation] G: **G-R10-3** a plausibility argument in words; not recomputed.

**(22.487)** S: The tie to the law (PRINTED, p. 87). "We may therefore regard this law of temperature, if true, as in some measure a confirmation of the law of distribution of velocities." [historical claim] G: **G-R10-4** one way: equal temperature needs $\overline{\xi^4} = 3\overline{\xi^2}^2$; the print does not claim the converse.

**(22.488)** S: What was acknowledged (PRINTED, IMG; the writer reads each sentence). Clausius: the sentences of (22.422) only. Thomson: "I wrote to Professor Sir W. THOMSON about this result" (p. 86). The letter to Stokes of Tuesday 18 December 1866 (Memoir vol. 2 p. 27, IMG): "I enclose a report on Mr Tarn's paper and Thomson's report on mine" (the editor's footnote names the paper: type R); the day after the Addition (1 day) [units.py §1]. [historical claim] G: Thomson's report is not found (the edition is in copyright).

**(22.488a)** S: The note of 7 March 1867 (PRINTED, IMG p. 49, foot; read in W1b). "[In glass, according to Dr. EVERETT's second series of experiments (1866), the ratio of the elasticity of form to that of volume is greater than that given by the theory. In brass and steel it is less.--March 7, 1867.]" [historical claim] G: the note is on solids (the theory of an elastic body), not on gases; the writer reads the full note on the image.

**(22.489)** S: What the paper does not name (0 hits in the OCR of the paper): Boltzmann, Loschmidt, Krönig (Krönig only in the abstract); the ratio of 1860 ($\sqrt2$ against $4/3$). [historical claim] G: a search of one print, not a search of the literature.

**(22.490)** S: The hand-over. The mean path and the number of collisions go to chapter 23 by dates only (Loschmidt, date only); the law of speeds and its proofs go to chapter 24 by dates only. [historical claim]

**Reserved numbers:** (22.491) to (22.540) except the fixed (22.481) to (22.490). **Consequence.** The episode ends the chapter on what Maxwell printed about Clausius and Thomson, and on what he did not print.

# Part 3. Joins

| Join | From | To | Rule |
|---|---|---|---|
| 0 | Chapter 21, end of 21.9: Meyer 1864 p. 29, "die mittleren Werthe der Geschwindigkeiten also sich umgekehrt verhalten wie die Quadratwurzeln aus den Molekulargewichten"; the step from the mean of the squares to the mean of the speeds needs the same spread of speeds; "The next chapter reads what Maxwell read in September 1859" | 22.1 | 22.1 opens with the question of the spread; states the date step once (348 days, (22.1)); does not repeat 21.9's last paragraph; does not say that Maxwell knew of Karlsruhe or of the Sunto |
| 1 | 22.1 ends on the ratio of Clausius and Maxwell (the note of p. 28) | 22.2 | 22.2 opens with the letter that names it |
| 2 | 22.2 ends with Part III (July 1860) | 22.3 | 22.3 opens with the sentence on p. 36 |
| 3 | 22.3 ends with the Oxford abstract's "overturns" | 22.4 | 22.4 opens with the first consequence the abstract does not name: the friction (Prop. XIII) |
| 4 | 22.4 ends with the question to Stokes (30 May 1859) | 22.5 | 22.5 opens with the answer by experiment: the apparatus |
| 5 | 22.5 ends on the apparatus and the thanks to Thomson | 22.6 | 22.6 opens with the lecture of 8 February 1866 |
| 6 | 22.6 ends on Meyer's finding against the pressure test | 22.7 | 22.7 turns to the other critic: Clausius |
| 7 | 22.7 ends on the sentence to Campbell (21 April 1862) | 22.8 | 22.8 opens with the paper read on 31 May 1866 (1501 days later) |
| 8 | 22.8 ends on the first version of the column of gas | 22.9 | 22.9 opens with the Addition |
| 9 | 22.9 ends handing to chapter 23 (mean path and numbers, by dates only) and chapter 24 (the law and its proofs, by dates only) | chapter 23 | no forward result is proved here; the chapter states nothing about Loschmidt, Boltzmann or Krönig beyond the dates |

# Part 4. Decisions applied, corrections to the plan, doubts

**Decisions applied.** D1 to D12 of `CH22-PLAN.md` section 4.2 are applied as the plan states them: D1 the direction of the Thomson letter (22.5, (22.243)); D2 "judgement in print, one direction" for Clausius and Maxwell (22.2, (22.65)); D3 "read at Aberdeen" and "abstracted again at Oxford" (22.1, 22.2); D4 the prediction first stated privately on Monday 30 May 1859, first in print in Part I, measured in 1866 (22.4); D5 both values of $(\pi/2)r^4$ and the final $\mu$ both ways (22.6, (22.303), (22.304)); D6 both signs of eq. (7) (22.6, (22.301)); D7 the images rule (W1b); D8 only Maxwell's two statements for the motive (22.1, (22.5), (22.422)); D9 the lecture tests the independence of the density and not the law of speeds (22.6, (22.310)); D10 the mean path of Part I and Meyer's number in one sentence for chapter 23 (22.4, (22.189)); D11 the flags of the tables of 1867 once each (22.8); D12 O. E. Meyer is not called the younger brother of Lothar Meyer (not said).

**D13 (new, made by the frame agent; reversible).** The chapter compares Maxwell's numbers with the ICAO standard atmosphere at 15 C (label SEC; read in the Wikipedia table "International Standard Atmosphere", which cites Tennent, *Science Data Book*, 1971, p. 79; Tennent was not read; the NASA 1976 document was fetched and its OCR was unusable). The comparison is stated as a ratio with the label [comparison by this book] and with the statement that a standard atmosphere is not a measurement [ch22_modern_values.py]. If the user wants a different modern source, only (22.308) and the table of units change.

**D14 (new).** The tables of 1867 and the Table IV of 1866 are not re-fitted in the book; the step 6 agent's numbers are reported with the label "step 6 script" and the book's own scripts recompute only what [units.py] lists. The chapter does not claim that a table was "corrected".

**Corrections to the plan.**

1. The plan's day counts include 1611 and 1811 (1 January 1862 to 31 May and 17 December 1866); units.py asserts 1501 and 200 for the counts that the episodes use. If the writer needs 1611 or 1811 it adds them with `dates.py` or to units.py.
2. `units.py` §5b adds the checks C = 1172.07 and iron 3459.8 (the plan's transport report has them as step 6 results).
3. The head sentence "Karlsruhe is 348 days after the reading" is the book's own count; no document names both.

**Doubts (named, not settled).**

- The unit of $\sqrt{\mu/\rho} = .116$ (inch and second is the only reading that gives the print's $1/447\,000$; the print states none).
- Whether Maxwell's $\sqrt2$ in Part I p. 28 is the mean over the law of Prop. IV or the right-angle estimate of the sentence "$v = \sqrt{v_1^2 + v_2^2}$" (both give $\sqrt2$; the print does not say).
- Whether the problem set to Thomson in January 1865 is the edge problem of the lecture (no source states it).
- The day of the sectional readings (Aberdeen, Oxford) and the days of issue of the numbers of January, June and July 1860.
- The reading of the abstract of 1859 as "read" at a sitting of Section A: the Report prints a written abstract.
- The source of $\gamma = 1.408$ and of "10,000,000 that of copper" (not printed).
- The licence of images (W1b).
