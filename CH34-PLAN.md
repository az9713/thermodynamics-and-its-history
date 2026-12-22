# Chapter 34 plan. Planck 1900: the energy element and the count of atoms

Stage W1, 2026-12-22. Sources: EVIDENCE.md PART 40 (REPORT 40.1 formula, 40.2 element, 40.3 constants, 40.4 lives), LEDGER.md entries L34-F, E, N, V, LIVES.md "Chapter 34 persons". Rules for writers: `ch34/BRIEF.md`. Chapter head, symbols and fixed tags: `ch34/CH34-FRAME.md`. Numbers of this plan: `code/ch34/plan_numbers.py` and the six scripts in `code/ch34/step6-checks/`.

## 1. The question and the claim

**Question for the reader.** Which entropy of a resonator gives the measured spectrum, and what does it count?

**Answer that the chapter can support.**
- Which entropy: $S=k\left[(1+\frac{U}{h\nu})\ln(1+\frac{U}{h\nu})-\frac{U}{h\nu}\ln\frac{U}{h\nu}\right]$. In October 1900 Planck found its second derivative by a guess that joins two limits. No derivation is in that text.
- What it counts: the ways to give $P$ equal elements of energy to $N$ resonators. This is the count of 14 December 1900.
- What the count assumes: finite elements $\varepsilon=h\nu$; equal probability of the complexions, which Planck calls a hypothesis; entropy proportional to the logarithm of their number, which Planck calls a definition of the probability.
- What it gives beyond the spectrum: the constant $k$, and with it the number of molecules in a gram-molecule.

**What stays open in 1901.** Why the element is finite. What energies one resonator may have. How a count in elements agrees with the relation $u_\nu=8\pi\nu^2U/c^3$, which comes from a theory with continuous energy. Whether the link of entropy and probability holds for every system.

**Main results of the chapter entry and their sections.** (1) Formula of 19 October: 34.3. (2) Energy elements and count: 34.5; derivation of $\varepsilon=h\nu$: 34.6. (3) Atomic numbers: 34.8, from $k$ in 34.7.

**Result ids and their sections.** B:Rayleigh:R8 and B:Rayleigh:R5: 34.1. E:Planck:R5: 34.3. E:Planck:R6: 34.5 (law and count), 34.7 (constants). E:Planck:R7: 34.8. E:Planck:R8: 34.6. E:Planck:R9 (book of 1906): 34.6, last part.

## 2. Story line

1. **Chapter head.** It starts where §33.9 ends: on 19 October 1900 Planck puts the premise of March in doubt, so the entropy $S(U)$ is open again, and a formula drifts at long waves. It does not repeat the quotation of 19 October 1900 on $n$ resonators that closes §33.9.
2. **34.1** (January to June 1900). Rayleigh, who works on the partition of energy, doubts Wien's formula and gives another form for long waves.
3. **34.2** (18 September 1900). Lummer and Pringsheim report that Wien's formula fails between 12 and 18 μ at high temperatures. They fit the data with a formula of two free exponents and give no theory for it.
4. **34.3** (7 to 19 October 1900). Rubens tells Planck what the longest waves show (a recollection of 1922). Planck chooses a second derivative of the entropy and gets a formula with two constants.
5. **34.4** (25 October 1900). Rubens and Kurlbaum print five formulas beside their measurements. Two remain.
6. **34.5** (14 December 1900). Planck divides the energy into elements and counts.
7. **34.6** (7 January 1901, and Easter 1906). Planck withdraws the premise of March 1900, derives $\varepsilon=h\nu$ from the displacement law, and says what is a definition and what is a hypothesis.
8. **34.7** (June 1898 to January 1901). Two measured numbers give $h$ and $k$.
9. **34.8** (14 December 1900 to 3 May 1901). $k$ gives the atoms. Boltzmann's answer is known from Planck only.
10. **Hand-over to Chapter 35.** Planck writes that the link between entropy and probability has a physical meaning only if it holds generally (Ann. 4, p. 565). Chapter 35 asks if the laws of heat can be derived for any mechanical system.

**Why eight sections.** The material has eight different kinds of evidence: a derivation under a doubted premise (34.1), a measured failure (34.2), a guess (34.3), a comparison of formulas (34.4), a count (34.5), a derivation (34.6), a measurement of two constants (34.7), a chain from $k$ to the atoms (34.8).
- 34.2 with 34.4: refused. The prisms of 34.2 compare wavelengths. The residual rays of 34.4 compare temperatures at one wavelength. The formula of October stands between them in time.
- 34.3 with 34.4: refused. The guess must stand before its test, and the reader must see that its text prints no number.
- 34.5 with 34.6: refused. In December $\varepsilon=h\nu$ is prescribed. In January it is derived. One section would hide this.
- 34.7 with 34.8: possible, but refused. $h$ and $k$ are computed from measurements. The atoms need one more hypothesis.
- 34.2 and 34.3 can be shorter than 5,000 words. 34.5, 34.6 and 34.7 have the most material.

**Order in time.** 34.7 goes back to June 1898. 34.8 goes back to 14 December 1900. The first sentence of each must say so. The end of 34.6 goes forward to 1906, with a label.

### Boundaries (exact)

**To Chapter 33.** Chapter 33 ends with the paper signed March 1900 and one quotation from Verh. DPG 2, p. 203 (the doubt about $n$ resonators). Chapter 34 owns:
- all other content of Verh. DPG 2, 202–204;
- Verh. DPG 2, Nr. 12a, 163–180 (Lummer and Pringsheim), with the words "vollständig versagt" (p. 179), and the forms of Thiesen and of Lummer and Jahnke;
- Rayleigh, January and June 1900;
- the second function $\Phi=\gamma/U^2$ of §33.9. Part 7 of §33.9 prints its spectrum, $g(y)=8\pi k/[c^3(y-\kappa)]$ with $\kappa\le0$, of infinite total energy. 34.3 uses the case $\kappa=0$.

34.6 owns the printed withdrawal of the premise (Ann. 4, 554–555). The minutes of 2 February 1900 are in §33.9; 34.2 names them only.

**To Chapter 35.** Not in Chapter 34: ensembles, the sum over states, a general proof that $S=k\ln W$. The modern proofs of Chapter 34 use counting and concavity only. REPORT 40.2 section 5.2 step 4 and REPORT 40.3 section 4.4 use the canonical ensemble: do not copy these steps.

**To Chapter 36.** Not in Chapter 34: Rayleigh's letters of 1905, Jeans, the absolute constant of the count of modes and its factor 8, the infinite total energy as an argument, Einstein 1905 and 1906, light quanta, the failure of equipartition as a conclusion. From the book of 1906, Chapter 34 uses pp. 135–137, 140 and 148–156. Pages 177–179 (the answer to Jeans) go to Chapter 36.

**To Chapter 37.** The later counts of molecules. One labeled sentence can say that they follow.

## 3. The eight sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 34.1 | (34.1)–(34.60) | 341-n | `ep341_modes.py` | `ch34/ep341.md` |
| 34.2 | (34.61)–(34.120) | 342-n | `ep342_longwaves.py` | `ch34/ep342.md` |
| 34.3 | (34.121)–(34.180) | 343-n | `ep343_formula.py` | `ch34/ep343.md` |
| 34.4 | (34.181)–(34.240) | 344-n | `ep344_five.py` | `ch34/ep344.md` |
| 34.5 | (34.241)–(34.300) | 345-n | `ep345_count.py` | `ch34/ep345.md` |
| 34.6 | (34.301)–(34.360) | 346-n | `ep346_element.py` | `ch34/ep346.md` |
| 34.7 | (34.361)–(34.420) | 347-n | `ep347_constants.py` | `ch34/ep347.md` |
| 34.8 | (34.421)–(34.480) | 348-n | `ep348_atoms.py` | `ch34/ep348.md` |

Chapter head: notes 340-n. Scripts: `code/ch34/`.

**Rule for the numbers.** Six tags are fixed: (34.1), (34.61), (34.121), (34.241), (34.242), (34.361). Each stands at the start of its section, where the section states its result before the proof; (34.242) is the second display of 34.5. So they cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words, and the assembly puts in the number.

### 34.1 The Philosophical Magazine, January to June 1900. The graver modes

**Question.** What does the equal division of energy say about radiation of long waves?

**Persons.** Rayleigh (sheet of Chapter 32; events of 1900 in REPORT 40.4); Maxwell, Boltzmann, Kelvin (their doctrine and doubts); Planck, Paschen, Rubens (named by Rayleigh).

**Sources.** RJ = Phil. Mag. (5) 49, 98–118 (No. 296, January 1900). RU = the same volume, 539–540 (June 1900: the month is from a catalogue record, the pages do not print it). Reprint with a note dated 1902: *Scientific Papers* 4, 484–485. REPORT 40.1.

**Content.** The January paper defends and develops Maxwell's deduction of equal partition; at its end (pp. 117–118) it states the difficulty of the specific heats and asks for "some escape from the destructive simplicity of the general conclusion". The June note calls Wien's formula "little more than a conjecture", objects that by it the radiation of one wavelength reaches a limit as the temperature rises, and puts another form in its place.

**Proofs and premises.**
- Equal energy in each mode. State it as a premise with its source (§28.8 has Maxwell's proof and its postulate; RJ, pp. 110–113, has Rayleigh's form). For a harmonic mode the mean potential energy equals the mean kinetic energy: prove it in two lines for a time mean.
- Rayleigh's own limit: the doctrine fails in general and "may apply to the graver modes". It is a hope in the print, not a result.
- Count of modes: standing waves in a cube; $k^2=p^2+q^2+r^2$; the number of whole triples between $k$ and $k+dk$ goes as $k^2dk$. Give the proof that the print does not give: for the positive triples inside radius $R$ the number is $\frac{\pi}{6}R^3+O(R^2)$. Premises: cube with reflecting walls; the side long against the wavelength; the analogy of air and radiation (Rayleigh's); a shell thick against one unit.
- $\theta k^2dk$ becomes $\theta\lambda^{-4}d\lambda$. It has the form that the displacement law (33.181) requires. No constant is printed.
- The factor $e^{-c_2/\lambda\theta}$ is a guess with no argument in the print. With it the total is finite, $2c_1\theta^4/c_2^3$: compute it.
- Check from this book's side: (33.421) with $U$ proportional to $T$ gives $u_\nu\propto\nu^2T$, the same form. Do not give the constant: Chapter 36 owns it.

**Numbers.** At 60 μ and 1000° the limit by Wien's formula is 1.27 times the value at 1000° ($c_2=14455$). Lattice points against the volume: 0.888 for radius 20, 0.977 for radius 100. Ratios of specific heats: 1·67 needs 3 degrees of freedom, 1·4 needs 5.

**Ends with.** "It is to be hoped that the question may soon receive an answer at the hands of the distinguished experimenters who have been occupied with this subject" (RU, p. 540).

**Do not claim.** That the January paper speaks of radiation. That the "escape" sentence asks for quanta. That the June note finds an infinite energy, or a "catastrophe": it says nothing on the total. That the form had a constant or the names Rayleigh and Jeans. A tie of Rayleigh with Planck: none was found.

### 34.2 Aachen, 18 September 1900. The formula that failed at long waves

**Question.** Does Wien's distribution formula hold between 12 and 18 μ?

**Persons.** Lummer, Pringsheim (sheets of Chapter 33); Rubens (his prism); Thiesen, Jahnke; Paschen, Wanner (their opponents in print).

**Sources.** LP = Verh. DPG 2, Nr. 12a, 163–180. The head gives the session of 2 February 1900; footnote 1 gives Aachen, 18 September 1900. The day of issue is not shown. REPORT 40.1.

**Content.** The isochromates: intensity at one wavelength against temperature. The instruments: sylvite prism, bolometer, bodies from liquid air to 1772° absolute. The failure (pp. 169–172). The search for a formula (pp. 172–180). The answer to Paschen and Wanner on accuracy (p. 172).

**Proofs and premises.**
- The family (34.61), $E=CT^{5-\mu}\lambda^{-\mu}e^{-c/(\lambda T)^{\nu}}$, has the form of the displacement law for all $\mu,\nu$. Show it, and derive $c=\frac{\mu}{\nu}(\lambda_mT)^\nu$ and $C$ from the maximum. Table of the members: Wien (5; 1), Thiesen (4,5; 1), Rayleigh (4; 1), Lummer and Jahnke (4; 1,3).
- Limit at large $\lambda T$: $E\propto T^{5-\mu}$. Only $\mu=4$ gives a line in $T$.
- Total energy finite if $\mu>1$ and $\nu>0$: one line.
- Measured finding, four items (REPORT 40.1, section 5).
- What an isochromate can show: "nur negative, keine positiven Schlüsse" (p. 174).

**Numbers.** Table II: shortfall 40 to 50 per cent at the highest temperature; $c$ from 24800 to 31700. Table III complete in the report. At 1650° and 12,3 μ: observed 1,96, Wien 1,23. The apparent constant from 1,29 and 1,96 (1200° and 1650°, 12,3 μ) is 22640 (this book). Median deviation from the observed values of Table III, one free scale for each formula, $\lambda_mT=2940$ (this book): Lummer–Jahnke 3.0, Thiesen 3.7, Wien 22 per cent. The printed column for 700° and 16,5 μ has 0,18 where the formula gives 0,20.

**Ends with.** A formula with two exponents fits from 1 to 18 μ. The text gives no reason for the exponents ("Vielleicht ist der wahre Wert von ν nicht genau 1,3").

**Do not claim.** That "vollständig versagt" was said on 2 February 1900: the printed text is later than 18 September. That the text is earlier or later than 19 October: neither is shown. That Wien's formula fails at low temperatures: p. 179 says that it holds there. A judgement on Planck's formula: this belongs to 34.4. There say that with one free scale its median deviation from this table is 6.1 per cent at $c_2=14700$ and 3.9 at 14000, against 3.0 for Lummer–Jahnke (this book).

### 34.3 Berlin, 7 to 19 October 1900. A second derivative

**Question.** Which entropy joins the two limits?

**Persons.** Planck; Rubens (sheet), Kurlbaum (sheet); Hettner (as witness of 1922); Warburg (chair); Paschen (letter).

**Sources.** O = Verh. DPG 2, Nr. 13, 202–204; minutes p. 181. Hettner, *Naturwissenschaften* 10 (1922), 1036. Planck 1943, reprint, p. 20 (machine text). REPORT 40.1 and 40.4.

**Content.** The visit of Sunday 7 October and the postcard, told as Hettner's account. The session of Friday 19 October: Kurlbaum reports, Planck speaks in the discussion. The words "ganz willkürlich". The three grounds for the choice (p. 204): the simplest that gives $S$ as a logarithmic function of $U$; the calculus of probability suggests a logarithm; Wien's expression for small $U$. "Wird an einigen Zahlen erläutert": the numbers are not printed. Planck's own account of the next morning. Lummer and Pringsheim in March 1901: "Auf Grund unserer Versuche".

**Proofs and premises.** Every step.
1. The function of §33.9, part 7, in the case $1/T\to0$ as $U\to\infty$: $S''=-\frac{5\gamma}{3U^2}$ gives $1/T=\frac{5\gamma}{3U}$, so $U\propto T$. With (33.421) and (33.181), $\gamma$ does not depend on $\nu$ and $u_\nu\propto\nu^2T$: the form of 34.1. The integration constant is zero, because $1/T\to0$ as $U\to\infty$.
2. Wien's formula has $S''=-\frac{1}{a\nu U}$. So the reciprocal of $S''$ goes as $U$ in one limit and as $U^2$ in the other. The choice $S''=\frac{\alpha}{U(\beta+U)}$ adds the two reciprocals. This way of saying it is this book's; the print says "ganz willkürlich".
3. First integration by partial fractions; the constant from $1/T\to0$ as $U\to\infty$ (gap of the print).
4. $U=\beta/(e^{-\beta/\alpha T}-1)$. Signs: $\beta>0$, $\alpha<0$ (not stated in the print).
5. Second integration: $S=-\alpha\left[(1+\frac U\beta)\ln(1+\frac U\beta)-\frac U\beta\ln\frac U\beta\right]$, constant zero for $S(0)=0$. The print does not have it. 34.5 meets this form again.
6. Displacement law $S=f(U/\nu)$: prove it from §33.9, part 8, then $\beta\propto\nu$ and $\alpha$ constant.
7. $E=C\lambda^{-5}/(e^{c_2/\lambda T}-1)$. The print writes $c$ for $c_2$: it is not the speed of light.
8. The theorem of §33.9, part 4 applies: $S$ is concave, so the entropy increases. And the premise on $n$ resonators fails for this $S$: show it.
9. The choice is not forced. Give one other function with the same two limits, for example $1/S''=-(AU^p+BU^{2p})^{1/p}$ with $p\ne1$, and say that no print discusses it (this book's step).

**Numbers.** None from the print. Day of the week of 7 and 19 October: Sunday and Friday.

**Ends with.** On the evening of 19 October the formula has two constants and no reason. The rival formula fits the same numbers.

**Do not claim.** That Planck fitted the formula to the numbers of Rubens: the print does not say so; the link rests on Hettner. That the two accounts of Rubens's visits agree: Hettner has the agreement before the session, Planck has it on the morning after. Print both, each with its teller. That Hettner was present. That the postcard exists today. That the text of 19 October has $h$, $k$, an energy element or a count.

### 34.4 Berlin, 25 October 1900. Fifty-one microns

**Question.** Which of the five formulas gives the temperature law of the longest waves?

**Persons.** Rubens, Kurlbaum (sheets); Beckmann; Kohlrausch (presented the paper); Rayleigh, Planck, Thiesen, Jahnke (formulas).

**Sources.** RK1 = Sitzungsber. Berlin 1900, 929–941 (presented 25 October, issued 1 November). RK2 = Ann. Phys. (4) 4, 649–666 (received 10 February 1901). Verh. 2, p. 237, footnote 2. *Scientific Papers* 4, p. 485 (note of 1902). REPORT 40.1.

**Content.** Residual rays: a crystal reflects one narrow band strongly; after four or six reflections little else is left. Six black bodies from −188° to 1500°. The five formulas in one notation. The tables. The judgement of 25 October, with its condition "falls sie dasselbe leistet"; the judgement of 1901 without it.

**Proofs and premises.**
- What is measured: the difference against the shutter at 20°, scaled to 132 at 1000°. So a test of the shape in $T$ and not of the absolute amount (REPORT 40.1, section 5).
- Long-wave expansions with $x=c_2/\lambda T$: Wien → constant; Thiesen → $\sqrt T$; Rayleigh, Lummer–Jahnke and Planck → a line in $T$. Give the next term, this book's step: Planck's form is $T-\frac{c_2}{2\lambda}+O(1/T)$ and Rayleigh's is $T-\frac{c_2}{\lambda}+O(1/T)$. A series that is set to zero at 293° and to 132 at 1273° shows these offsets only through the curvature.
- Recompute the columns from the formulas (rock salt: one band at 51,2 μ; fluorite: two bands, 24,0 and 31,6 μ, the second with weight 2,0). The weights and $\lambda_mT=2890$ are in the print; the rule for the sum is this book's inference.
- Measured finding, four items.

**Numbers.** Rock salt, 1500°: observed 196,8; Wien 147,5, Thiesen 175, Rayleigh 202, Lummer–Jahnke 198, Planck 200. Limit of Wien for infinite temperature: 194 for rock salt, 226 for fluorite. Deviation from Planck's column, root mean square: 1.1, 1.5, 1.5 on the scale of 132 (this book). Three printed cells do not recompute: 174,5 (169.8), 96 (98.3), 53,4 (52.1); the page does not decide between a misprint and a slip. The quartz table is of 1901 only.

**Ends with.** Two formulas are left, and one of them is simpler. The print prefers it for its simplicity. No print of October gives a derivation; 14 December brings one.

**Do not claim.** That the measurement was made to test Planck's formula: the authors say that the experiments were finished before it (RK1, p. 931; "im wesentlichen" is added in RK2, p. 652). That Rayleigh's formula agreed with them: it is the best of the three older ones and is outside the errors (RK1, p. 940). That the authors state a numerical error.

### 34.5 Berlin, 14 December 1900. A hundred elements among ten resonators

**Question.** What is counted, and how does the count give the spectrum?

**Persons.** Planck; Boltzmann (his paper of 1877: use of work); Warburg, Lummer (chairs); Wien (his objection from Paris, answered in a footnote).

**Sources.** D = Verh. DPG 2, Nr. 17, 237–243; minutes p. 235. Boltzmann 1877, pp. 391 and 428 (Chapter 28). Letter of 13 November 1900, quoted by a historian (machine text). REPORT 40.2 and 40.4.

**Content.** The minutes: two talks of Planck, first on "Wien's paradox". The path from disorder to probability (pp. 237–238). "Der wesentlichste Punkt der ganzen Berechnung" (p. 239). The example with 10 resonators and 100 elements (p. 240). The number of complexions. The largest number over all splits between the frequencies (p. 241). The temperature. The formula, with the words that the calculation is "durchaus mühelos" and with no calculation (p. 242). The two propositions (p. 243).

**Proofs and premises.**
- Premises, in the order of the print: $N,N',\dots$ resonators of different frequencies; energy $E$ of one kind made of $P$ equal elements $\varepsilon=h\nu$, prescribed; if $E/\varepsilon$ is not whole, take a whole number near it (p. 240); each complexion counts once.
- (34.241) $\mathfrak R=\binom{N+P-1}{P}$: it is the number $J$ of (28.183) with $\lambda=P$ and no cap ($b\ge P$). §28.4 has the proof with marks and bars: repeat it in two sentences with Planck's words (resonators, elements) and show that the same words are counted.
- What differs from 1877. Boltzmann uses $J$ as the denominator and seeks the row with the largest number of complexions. Planck uses the total number itself. Prove that both give the same entropy for each resonator in the limit: the largest term is at least $J$ divided by the number of rows, and the logarithm of the number of rows is small against $N$ (give the bound). Planck printed the relation in 1906 (34.6).
- Stirling: "mit genügender Annäherung" $(N+P)^{N+P}/N^NP^P$. Give the error: the logarithm for one resonator converges, the number itself does not. Premise: $N\to\infty$ with $P/N$ fixed.
- The unprinted calculation, this book's reconstruction. Maximize $\sum\ln\mathfrak R_i$ at fixed $E_0$. Each term is strictly concave, so there is one maximum. It gives $\frac{k}{h\nu_i}\ln(1+\frac{N_i}{P_i})=\frac1\vartheta$, then $U$, then (34.242) through (33.421). $P$ is treated as a continuous number: say so and give the size of the error.
- The distribution among the resonators that the count implies: the probability that one resonator has $n$ elements is $\binom{N+P-n-2}{N-2}/\binom{N+P-1}{N-1}$, with a geometric law in the limit. This is this book's step. It needs the premise that the elements of one resonator can be told as a number $n$; the print does not say what energies a resonator may have.

**Numbers.** $\binom{109}{9}=4.263\times10^{12}$. The short form is 83.8 times larger for $N=10$, $P=100$; its logarithm has a relative error of 0.25 per cent for $N=1000$, $P=3000$. $h=6{,}55\cdot10^{-27}$ and $k=1{,}346\cdot10^{-16}$ stand in this print as given numbers; 34.7 computes them.

**The exponents of p. 242.** On the one scan opened both small exponents look like 8. The algebra needs 3, and p. 241 and the paper of 1901 have 3. One note, no story.

**Ends with.** The second proposition: any complexion is as probable as any other. "Sein Beweis kann in letzter Linie nur durch die Erfahrung geliefert werden" (p. 243). And $\varepsilon=h\nu$ is still a rule: the print only names the displacement law as its ground (p. 242).

**Do not claim.** That "S = k log W" stands in this print: it has $k\log\mathfrak R_0$, the entropy of the system. That Planck cites Boltzmann's p. 391 or took the count from it. That Planck said a resonator has only the energies 0, $h\nu$, $2h\nu$. That a discussion followed: none is printed. The addressee of the letter of 13 November.

### 34.6 Berlin, 7 January 1901. The entropy of one resonator

**Question.** Why must the element be $h\nu$, and what is assumed?

**Persons.** Planck; Wien and Lummer (critics in Paris, 1900); Boltzmann; Thiesen; v. Kries (brief).

**Sources.** A9 = Ann. Phys. (4) 4, 553–561 (received 7 January 1901). B6 = *Vorlesungen über die Theorie der Wärmestrahlung* (1906), pp. 135–137, 140, 148–156. REPORT 40.2.

**Content.** The premise of March 1900 "aus der Theorie zu entfernen" (pp. 554–555). $S_N=k\log W+\text{const.}$ (p. 556) with the words that it is at bottom a definition of $W$. The hypothesis of equal probability (pp. 557–558). The derivation of $\varepsilon=h\nu$ (p. 561). Then the book of 1906: the logarithm from additivity, the sum over all distributions, the name "elementares Wirkungsquantum", the plane of states.

**Proofs and premises.**
- $S_N=NS$, $U_N=NU=P\varepsilon$; from (34.241): $S=k\left[(1+\frac U\varepsilon)\ln(1+\frac U\varepsilon)-\frac U\varepsilon\ln\frac U\varepsilon\right]$. Compare with 34.3, step 5: $\alpha=-k$, $\beta=\varepsilon$.
- Displacement law in the form $S=f(U/\nu)$: follow the print (pp. 558–561), name its step on the speed of light in a medium, and use §33.9, part 8 for the short proof. Gap of the print: a term that depends on $\nu$ alone; it is zero here because $S(0)=0$.
- $\varepsilon=h\nu$: $S$ depends on $U/\varepsilon$ only and, by the displacement law, on $U/\nu$ only. Prove that $\varepsilon/\nu$ is constant: the function of $U/\varepsilon$ is strictly increasing, so equal values need equal arguments. Premise: $k$ is the same for all frequencies.
- The law again as (34.242), and in wavelength.
- Limits, this book's: $\varepsilon\to0$ at fixed $U$ gives $U=kT$, the form of 34.1; $\varepsilon\gg kT$ gives Wien's formula with $a=h/k$ and $b=h$ of §33.8. Neither paper discusses $\varepsilon\to0$ (pages read); the book of 1906 does (p. 156).
- What the count assumes: table with three columns (statement; status in the print; page). Elements finite: "notwendig" for a count, p. 556. $S$ and $W$: definition. Equal probability: hypothesis. $u_\nu=8\pi\nu^2U/c^3$: from electrodynamics with continuous energy; no sentence on the pages read discusses the conflict.
- 1906: from $S=f(W)$ and $W=W_1W_2$ follows $f=k\ln W+$ const. Give Planck's proof (two derivatives) and state the premise that $W$ takes a continuum of values. Rings of equal area in the plane of $f$ and its impulse: the ellipse of energy $U$ has the area $U/\nu$. The equality of the area $h$ for all resonators is put in.

**Numbers.** 3 resonators and 4 elements: 15 complexions (B6, p. 152).

**Ends with.** $h$ and $k$ are "universelle Constante" (p. 561) and have no number yet in this argument.

**Do not claim.** What Planck believed about discrete energies. Give the words of the prints and this list: the energy of the whole group is a whole number of elements; a quotient that is not whole is rounded; no page read says what one resonator may have; the book of 1906 speaks of regions of the plane. Then one labeled sentence: historians have disagreed on what this means. **This sentence needs an opened source** (section 9, decision 3). Until then leave it out. That the withdrawal answers the measurements only: p. 555 names both the experience and the critics. That "act of desperation" is a phrase of 1900: it is of a letter of 1931 that no one here opened, and the quotations in print differ; do not quote it.

### 34.7 Charlottenburg and Berlin, June 1898 to January 1901. Two numbers, two constants

**Question.** How do two measured numbers give $h$ and $k$, and how well?

**Persons.** Kurlbaum (sheet); Lummer, Pringsheim; Planck; Paschen (the number that was replaced).

**Sources.** K = Wied. Ann. 65, 746–760 (received 14 June 1898). A9, §§ 11–12, pp. 562–563. LP, p. 176. D, p. 242. Kurlbaum, Verh. DPG 14 (1912), 576–580: p. 580. §33.8 for 1899. REPORT 40.3.

**Content.** Kurlbaum's bolometer: radiation and electric current give the same deflection. Eight runs. The two equations of January 1901. The comparison with May 1899. The correction of 1912.

**Proofs and premises.**
- Measurement equation of K, four items, with K's own words on platinum black: "eine Abweichung von einigen Procenten".
- Total density: $u=\frac{48\pi k^4}{c^3h^3}\zeta(4)T^4$. Term by term integration is allowed because all terms are positive. $\zeta(4)=\pi^4/90$; the print has 1,0823.
- Maximum in wavelength: $(1-\frac x5)e^x=1$ has one positive root, $x=4.9651$. Prove existence and uniqueness.
- $h=Xr^4$ and $k=Xr^3$ with $X=k^4/h^3$ and $r=h/k$. So $k\propto\sigma(\lambda_mT)^3$ and $h\propto\sigma(\lambda_mT)^4$.
- The change from 1899: $b$ and $h$ are one constant. $h/b=0.9509=0.9239\times0.9896\times1.0400$: the law ($1/\zeta(4)$); Kurlbaum's number (0,0731 Watt of p. 759 for 0,01763 calories of p. 754); the wavelength number (2940 with 4,9651 for 14455, to the fourth power). No reason for the change of the second and third is printed.

**Numbers.** Compute with no rounding between the steps: $k^4/h^3=1.1682\times10^{15}$, $h/k=4.8658\times10^{-11}$, $h=6.5485\times10^{-27}$, $k=1.3458\times10^{-16}$. Rounded steps do not give the printed 1,1682 and 6,175 together. K, p. 759: 0,0731 against 0.0734 from the same page's $\sigma=5{,}32\cdot10^{-12}$; with 0.0734, $k=1.352\times10^{-16}$. The page does not decide between a misprint and a slip; no erratum was found. Modern values: $h$ −1.15, $k$ −2.51 per cent. The errors of the inputs, −6.6 per cent in $\sigma$ and +1.46 per cent in $\lambda_mT$, partly cancel. With Kurlbaum's 5,45 of 1912: $k=1.385\times10^{-16}$, $h=6.739\times10^{-27}$ (this book).

**Ends with.** $k$ stands in an entropy of resonators. The gas has a constant in the same place.

**Do not claim.** That Planck printed an uncertainty. A motive for the change from Paschen's number to 2940. That Kurlbaum's body was hot: it was a cylinder in steam or ice.

### 34.8 Berlin, 14 December 1900 to 3 May 1901. A count of molecules from radiation

**Question.** Why does a constant of radiation give the number of molecules?

**Persons.** Planck, Boltzmann; O. E. Meyer, Drude, Richarz, J. J. Thomson (comparison values); Rubens.

**Sources.** D, 244–245. A10 = Ann. Phys. (4) 4, 564–566 (received 9 January 1901). Meyer, English edition of 1899, p. 335. Drude, Ann. Phys. (4) 1, 577–578. Richarz, Wied. Ann. 52, 397. Thomson, Phil. Mag. (5) 46, 528–545. Planck's lecture of 1920. Verh. DPG 3, 75–76. REPORT 40.3 and 40.4.

**Content.** The numbers were first printed in the paper of 14 December 1900; the Annalen paper repeats them with a longer derivation. The claim of accuracy (D, p. 245). The four comparisons and what each rests on. Boltzmann's letter in Planck's words. The election of 3 May 1901: Boltzmann chairman, Planck treasurer.

**Proofs and premises.**
- Boltzmann's gas entropy $\omega R\ln\mathfrak P_0$ from §28.6; A10, p. 564: follow the factor $\frac23$ and the change from mean kinetic energy to temperature.
- Planck's step: one factor $f$ for gas, resonators and both together; the numbers of complexions multiply because the velocities do not depend on the radiation. So $\omega R=f=k$. Premise in A10, p. 565: the link has a physical sense "nur dann ..., wenn er allgemein gilt".
- This book's proof with a weaker premise: gas and resonators share an energy; the equilibrium is the split with the largest product $\mathfrak P_0\mathfrak R_0$. For the gas $\ln\mathfrak P_0=\frac{3n}{2}\ln E+$ const., with $E=\frac32n\omega RT$; for the resonators $d\ln\mathfrak R_0/dE=1/kT$. Equality of the two derivatives at one $T$ gives $k=\omega R$. Premises: equal probability for the joint complexions; fixed volume; weak exchange; ideal gas.
- Then arithmetic: $1/\omega$, the mass of the H atom, the number in 1 cm³, $\alpha=\frac32k$, $e$.
- Propagation: relative errors of $1/\omega$ and $e$ follow $k$. +1 per cent in $\lambda_mT$ gives −2.9 per cent in $1/\omega$; +1 per cent in $\sigma$ gives −1 per cent. An estimate of the total is about 5 per cent (this book: 3 per cent for $\sigma$, 0.65 per cent for $\lambda_mT$).

**Numbers.**

| Quantity | Planck | Comparison printed by Planck | What the source says |
|---|---|---|---|
| molecules in a gram-molecule | 6,175·10²³ | Meyer 640·10²¹, "nahe übereinstimmend" | Meyer: 640 trillion in 1 **milligram** of hydrogen, so 6.4·10²³ per gram and 1.29·10²⁴ per gram-molecule |
| molecules in 1 cm³ | 2,76·10¹⁹ | Drude 2,1·10¹⁹ | rests on Thomson's charge as input |
| $\alpha$, mean energy at 1° | 2,02·10⁻¹⁶ | Drude 2,65·10⁻¹⁶ | the same input |
| charge, electrostatic | 4,69·10⁻¹⁰ | Richarz 1,29·10⁻¹⁰; Thomson 6,5·10⁻¹⁰ | Richarz: an assumed number of about 10²⁰; Thomson: a cloud of drops |

Modern: 6.022·10²³ (Planck +2.5 per cent), 4.803·10⁻¹⁰ (−2.4 per cent). The charge of a gram-ion is not printed; the value implied is 9653 electromagnetic units. $R$ and H = 1,01 are printed with no source. $\alpha$ is the "Boltzmann-Drude'sche Constante"; $k$ has no name in the print. Planck's $\alpha/e=4{.}31\cdot10^{-7}$ against Drude's measured 4,42·10⁻⁷ is the one comparison that does not need Thomson's charge (this book).

**Ends with.** In print the agreement was with a number that Planck had misread. The numbers that were near came later (one labeled sentence, Chapter 37). The premise that the link of entropy and probability holds for all systems goes to Chapter 35.

**Do not claim.** 1901 as the year of the first print. "Close agreement" with Meyer. That a date, a title or a text of Boltzmann's letter is known: only Planck's statement of 1920 is. That the election is a sign of the letter. That Planck "explained" the number of atoms: it is computed from a hypothesis and two measurements.

## 4. Dependencies and waves

| Section | Needs | Can start |
|---|---|---|
| 34.1 | (33.181), (33.241), (33.421); §28.8 | wave 1 |
| 34.2 | (33.181), (33.241); §33.6 | wave 1 |
| 34.3 | (33.421), (33.487), (33.490), (33.493); (34.1) from the frame | wave 1 |
| 34.5 | (28.183), §28.4; (33.421) | wave 1 |
| 34.7 | (34.242) from the frame; §33.8 | wave 1 |
| 34.4 | (34.1), (34.61), (34.121) from the frame; text of 34.2 and 34.3 | wave 2 |
| 34.6 | (34.121), (34.241), (34.242) from the frame; text of 34.3 (step 5) and 34.5 | wave 2 |
| 34.8 | (34.241), (34.361) from the frame; §28.6; text of 34.7 (constants, errors) and 34.5 (premises) | wave 2 |

Five writers can work at one time in wave 1 and three in wave 2.

**Boundary of 34.2 and 34.4.** 34.2 has the prisms, the family with two exponents and its table. 34.4 has the residual rays and the comparison of five formulas.
**Boundary of 34.3 and 34.4.** 34.3 has the formula and the two accounts of the visits of Rubens. 34.4 has the measurements and says that they were finished before the formula. 34.3 names this in one sentence.
**Boundary of 34.5 and 34.6.** 34.5 prescribes $\varepsilon=h\nu$ and counts. 34.6 derives $\varepsilon=h\nu$ and has the table of what the count assumes. 34.5 must not say that the derivation follows from the displacement law; it ends with the rule.
**Page 242 of the December paper.** 34.5 owns the law; 34.7 owns the two constants and their input data. **Pages 244–245** belong to 34.8.

## 5. Ties: what is proved

| Pair | Class | Document | Use |
|---|---|---|---|
| Planck – Rubens | **Tie**: visit of 7 October 1900 and postcard (Hettner 1922, type R); call on the morning after 19 October (Planck 1943, type R) | L34-V04, V05 | 34.3 |
| Planck – Kurlbaum | **Tie**: one session, 19 October 1900, talk and discussion | L34-V02; Verh. DPG 2, p. 181 | 34.3 |
| Planck – Boltzmann | use of work (D, p. 238; A9; A10); a letter of Boltzmann, known from Planck's lecture of 1920 only (type R); Boltzmann chairman and Planck treasurer, elected 3 May 1901 | L34-V01; Verh. DPG 3, 75–76 | 34.5, 34.8 |
| Planck – Paschen | **Tie**: a letter of Paschen, reported by Planck | Verh. DPG 2, p. 202, footnote | 34.3 |
| Planck – Lummer, Pringsheim | **Tie**: sessions of 2 February and 14 December 1900; judgement in print, 1 March 1901; an oral remark of Pringsheim (Planck 1943, type R) | Verh. DPG 2, 37 and 235; 3, 39 | 34.3, 34.5 |
| Rubens – Kurlbaum | **Tie** (co-authors) | RK1, RK2 | 34.4 |
| Rubens – Lummer, Pringsheim | **Tie**: the sylvite prism of Rubens. The print states the ownership; the loan is Hettner's word (type R) | LP; Hettner 1922 | 34.2 |
| Rubens – Beckmann | use of work: Beckmann's measurements of 1898 | RK1, RK2 | 34.4 |
| Planck – Wien | dispute in print: Paris report of 1900; answer of 14 December 1900 | D, p. 243, footnote | 34.5, 34.6 |
| Planck – Meyer, Drude, Richarz, Thomson | use of numbers | D, 244–245; A10, 566 | 34.8 |
| Rayleigh – Planck | citation in print (RU names Planck); no letter or meeting found in the pages read | REPORT 40.4 | do not claim, do not deny |

## 6. Images

Rules: `PIPELINE.md` W1b. Nothing is downloaded yet. Links: REPORT 40.4, "Images".

| Image | Section | What the reader must see |
|---|---|---|
| Phil. Mag. 49, p. 539 | 34.1 | the title, and a formula in words of doubt |
| Verh. DPG 2, p. 171 or 178 | 34.2 | observed and computed columns that part |
| Verh. DPG 2, p. 181 (L34-I3) | 34.3 | the minute: Kurlbaum reports, Planck speaks in the discussion |
| Verh. DPG 2, p. 204 | 34.3 | the formula in its earliest print found |
| Ann. (4) 4, p. 655, Fig. 1 (L34-I4) | 34.4 | the path of the rays over the crystal faces |
| Ann. (4) 4, p. 659, Fig. 2 (L34-I5) | 34.4 | measured points beside four curves |
| Verh. DPG 2, p. 240 | 34.5 | the row of ten numbers that adds to 100 |
| Ann. (4) 4, p. 561 | 34.6 | $\varepsilon=h\nu$ as a result |
| Wied. Ann. 65, p. 759 | 34.7 | 0,0731 beside 5,32 |
| Verh. DPG 2, p. 245 | 34.8 | the elementary charge and the claim of accuracy |
| Verh. DPG 3, p. 76 (L34-I7) | 34.8 | Boltzmann and Planck in one list |

**Persons and places to look for.** Rayleigh: only an image that Chapter 32 does not show. O. E. Meyer, Drude, Richarz: portraits of a named maker who died before 1956. The physical institute at the Reichstagufer in Berlin; the Technische Hochschule in Charlottenburg; the hall of the meeting in Aachen. Planck by Dührkoop, about 1910: use with the date in the caption, if no other chapter shows it.

**Not found or not to use.** A portrait of Planck of about 1900 and a portrait of Rubens that pass the rules. The Solvay group of 1911 by Couprie (died 1962): the image list of Chapter 33 has already rejected it. The portrait of Kurlbaum, the Reichsanstalt and the Berlin university are in Chapter 33: refer to them, do not print them again.

**Figures to draw.** Whole triples in one octant and the shell (34.1). An isochromate at 12,3 μ: Wien's limit and the observed points (34.2). $-1/S''$ against $U$: a line, a parabola and their sum (34.3). The five formulas against the readings at 51,2 μ (34.4). Marks and bars for 3 resonators and 4 elements, all 15 (34.5). The staircase of the geometric distribution, labeled as this book's (34.5). $S(U)$ for three frequencies and the one curve against $U/\nu$ (34.6). Rings of equal area in the plane of states (34.6). Two measured numbers and the two lines $k^4/h^3$ and $h/k$ on logarithmic scales (34.7). The chain from $k$ to $e$ (34.8).

## 7. What must not be claimed

1. What Planck believed about discrete energies. Print what the pages say and what they do not say (34.6).
2. "S = k log W" as words of 14 December 1900.
3. That the formula was fitted to the numbers of Rubens. The two accounts of the visits do not agree on the day.
4. That the measurements of Rubens and Kurlbaum were made to test Planck's formula.
5. An "ultraviolet catastrophe" of 1900. Rayleigh's formula of June 1900 has a finite total energy, and the January paper does not speak of radiation. Planck's prints read here do not name Rayleigh's argument as a reason.
6. That Planck took the number of complexions from Boltzmann's p. 391. The two numbers are equal; the print has no such citation.
7. That the energy element of December 1900 was derived from the displacement law.
8. That the atomic numbers were first printed in 1901.
9. That Meyer's number agreed with Planck's. Do not claim either that this book found the slip: a historian noted it in 1972 (search extract only; see section 9).
10. The date, title or text of Boltzmann's letter. The addressee of the letter of 13 November 1900.
11. The walk in the Grunewald as a dated event: no written witness of the time is known to the historian read (REPORT 40.4).
12. A motive that no document gives.
13. A statement as "first" without a limit to the prints read.
14. The content of a source that nobody here opened.

## 8. Worked exercises, one for each section

1. 34.1: from $c_1\theta\lambda^{-4}e^{-c_2/\lambda\theta}$ find the total over all wavelengths ($2c_1\theta^4/c_2^3$), and the wavelength of the maximum ($\lambda\theta=c_2/4$).
2. 34.2: at 12,3 μ the observed intensity grows from 1,29 to 1,96 between 1200 and 1650 absolute. Find the factor by Wien's formula with 14455 (1.306, observed 1.519) and the constant that would fit (22640).
3. 34.3: for Planck's $S$ find $n\,\Phi(nU)/\Phi(U)$ (it is $(\beta+U)/(\beta+nU)$; for $n=10$, $U=\beta$: 2/11). Say which premise of March 1900 fails and in which limit it returns.
4. 34.4: expand Planck's formula for large $\lambda T$ and find the size of the second term at 51,2 μ and 1500 absolute (9.4 per cent of the first with $c_2=14455$).
5. 34.5: list the 15 complexions of 3 resonators and 4 elements by rows. Find the largest row (6) and compare $\ln6$ with $\ln15$.
6. 34.6: find $U/kT$ for $h\nu=kT$ (0.582) and $5kT$ (0.0339). Compare each with the two limits.
7. 34.7: compute $h$ and $k$ from 5,45·10⁻¹² and 2940 (6.739 × 10⁻²⁷; 1.385 × 10⁻¹⁶).
8. 34.8: compute $k$ and the number of molecules from 5,32·10⁻¹² and 2898 (1.295 × 10⁻¹⁶; 6.42 × 10²³). Say what this shows about the errors of the two inputs in 1900.

The numbers were computed for this plan. The writers check them again in their scripts.

## 9. Gaps and decisions

**Not opened (the item exists; no agent of this chapter read it).** O. E. Meyer, German second edition, p. 337 (read in the English edition of 1899, p. 335). Kangro 1972, note 45 (a search extract only). The letter to R. W. Wood of 7 October 1931. The separate print of Planck's lecture of 1920 (read in two later prints). The original letter of 13 November 1900. Jeans 1905 and Einstein 1905 and 1906 (Chapter 36). Thiesen 1900 after p. 66 (Chapter 33). The Paris reports of Wien and Lummer (known from Planck's footnotes).

**The historians on discrete energy: no source is read.** The record of step 5 (`EVIDENCE.md`, from line 1486) has the title and preface pages of Thomas S. Kuhn, *Black-Body Theory and the Quantum Discontinuity, 1894–1912* (1978) in machine text, and Peter Galison's review in *British Journal for the Philosophy of Science* 32 (1981). A symposium of 1979 in *Isis* (Klein, Shimony, Pinch) was not opened. The record does not hold the argument of any of them. So this plan states no position of a named historian.

**Searched and not found.** An erratum of Kurlbaum to 0,0731; a printed reason for the change from Paschen's number to 2940; a printed discussion after the talk of 14 December 1900; the postcard of 7 October 1900; the day of issue of Verh. DPG 2, Nr. 12a; a second scan of Verh. DPG 2, p. 242.

**Weak access (look at the image before a quotation).** Planck 1943, reprint, p. 20; Verh. DPG 2, p. 37; the preface of the book of 1906; the letter of 13 November 1900 (quoted by a historian).

**Decided on 2026-12-22 (main session):** yes to all eight points below. The source task of point 3 is in work (`ch34-late.md`).

**Decisions for the lead, with a recommendation.**
1. **Eight sections as in section 3.** Recommended: yes. If seven are wanted, join 34.7 with 34.8, before wave 1.
2. **The book of 1906.** Pages 135–137, 140 and 148–156 at the end of 34.6; pp. 177–179 (Jeans) in Chapter 36. Recommended: yes. Then the name of $h$ stands in the chapter that introduces it.
3. **A small source task before wave 2** (one sonnet agent): the argument of Kuhn 1978, Klein and Galison 1981 on what Planck assumed in 1900, with pages; Kangro 1972, note 45. Recommended: yes. Without it 34.6 has no sentence on historians, and 34.8 says only that Meyer's page does not support Planck's reading.
4. **The constant of the count of modes.** 34.1 proves the number of modes and stops at "proportional to". The factor 8 and $8\pi kT/\lambda^4$ go to Chapter 36. Recommended: yes.
5. **The distribution among resonators** (34.5, last proof). It is this book's step and goes beyond the prints. Recommended: keep it with its label; the reader then sees which added premise gives discrete energies of one resonator.
6. **Persons.** Brief mentions with no life sheet: Thiesen, Jahnke, Beckmann, Hettner, v. Kries, O. E. Meyer, Drude, Richarz, J. J. Thomson, Warburg, Kohlrausch. Recommended: yes.
7. **Meyer's number.** The full account in 34.8; §35.9 refers to it. The plan of Chapter 35 recommends the same. Recommended: yes.
8. **Couprie's photograph.** The image list of REPORT 37.1 still calls it usable; the manifest of Chapter 33 rejects it. PART 37 is not changed; the introduction of PART 40 says it. Recommended: no other act.

## 10. Contradictions settled before the copy (2026-12-22)

| Report | Was | Is now | Ground |
|---|---|---|---|
| 40.4 (time line) | receipt of the law paper on 9 January 1901 | 7 January 1901 for Ann. 4, 553–563; 9 January 1901 for 564–566 | Ann. 4, pp. 563 and 566 (reports 40.2 and 40.3) |
| 40.4 (four places) | the Academy paper of 25 October 1900 not opened | read by task `formula`; its p. 931 has no "im wesentlichen", which stands in 1901 only | REPORT 40.1, L34-F17 |
| 40.4 | the town Aachen is not in a footnote | not in this footnote; Lummer and Pringsheim print it | Verh. DPG 2, p. 163, footnote 1 |
| 40.4 | June 1900 for Rayleigh's note, page not opened | read by task `formula`; the month is from a catalogue record | REPORT 40.1 |
| 40.4 | pointers to parts that do not exist | section names | — |
| 40.1 | "Rubens lent the prism", type D | the print states the ownership; the loan is an inference and Hettner's word (type R) | LP; Hettner 1922 |
| 40.1 | one account of the visit | a pointer to Planck's account of 1943 | L34-V05 |
| 40.2 (section 5.1) | $h$ = 6.5495, $k$ = 1.34596 and $k^4/h^3$ = 1.16813 beside other values in 40.3 | a note: these start from rounded values; the chapter uses 6.54849, 1.34582 and 1.16821 | only the chain with no rounding gives the printed 1,1682 and 6,175 together |
| 40.1 (summary item 10; checks) | Lummer–Jahnke fits the observed values of Table III to a median of 0,57 per cent, Planck's form to 5,8 | 0,57 is the agreement of the printed column with its own formula. Against the observed values: 3,0 and, at 14700, 6,1; at 14000, 3,9. Corrected in the report and in PART 40 after the copy | `code/ch34/plan_numbers.py` |
| 40.3 | Boltzmann 1877, p. 428, not opened | read by task `element` | REPORT 40.2 |

**Compared with Chapter 33.** The date of the text with "vollständig versagt", the constants of May 1899, the claim of necessity, its correction and the doubt of 19 October agree. REPORT 37.1 has two statements that this chapter does not follow: "the one letter found is Boltzmann's thanks for the 1900 paper" (a catalogue says so; no letter was read) and the use of the Couprie photograph. PART 37 is not changed.

**Points compared with no change.** Hettner's account in 40.1 and 40.4; Planck's three grounds of 19 October; the formula with its exponents on p. 242; the four comparison values; the factor 0.951.

**Compared with the page image for this plan.**

| Item | Page | Result |
|---|---|---|
| the count, the table of ten resonators, "nahe gelegene ganze Zahl" | Verh. DPG 2, p. 240 | agrees |
| number: $k=1{,}346\cdot10^{-16}$; quotation: the product is the entropy of the system of resonators | Verh. DPG 2, p. 241 | agrees |
| numbers: 1,62 and 1,64·10⁻²⁴; 6,175·10²³; Meyer 640·10²¹, "nahe übereinstimmend" | Verh. DPG 2, p. 244 | agrees |
| numbers: 5,32·10⁻¹² and 0,0731 | Wied. Ann. 65, p. 759 | agrees |
| date and quotation for a tie: 7 October 1900, the postcard | Naturwiss. 10, p. 1036 | agrees |
| quotation: "bereits abgeschlossen waren" | Sitzungsber. Berlin 1900, p. 931 | **not compared**: the page image is not in the folder; task `formula` read it on the image |

**Older text not changed.** Rows of EVIDENCE.md before PART 40 (E:Planck:R7, B:Rayleigh:R8); the introduction of PART 40 says how to read them. The six check scripts in `code/ch34/step6-checks/` ran again after the corrections, all with PASS.
