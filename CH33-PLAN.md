# Chapter 33 plan. Radiation and the second law

Stage W1, 2026-12-22. Sources: EVIDENCE.md PART 37 (REPORT 37.1 lives, 37.2 laws, 37.3 Wien and the measurements, 37.4 Planck), LEDGER.md entries L33-K, W, P, V, LIVES.md "Chapter 33 persons". Rules for writers: `ch33/BRIEF.md`. Chapter head, symbols and fixed tags: `ch33/CH33-FRAME.md`.

## 1. The question and the claim

**Question for the reader.** What do the two laws alone say about the radiation in a closed cavity?

**Answer that the chapter can support.** They reduce an unknown function of two variables to an unknown function of one, and there they stop.
- Kirchhoff (January 1860): the radiation in a cavity of one temperature does not depend on the walls. For each frequency there is one function of the temperature.
- Boltzmann (1884): with the radiation pressure, one third of the energy density, the total energy density goes as the fourth power of the absolute temperature.
- Wien (February 1893): with a slowly moved mirror, the whole family of spectra follows from one of them. In modern form $u_\nu=\nu^3g(\nu/T)$.
- The function $g$ needs something more. Wien (1896) adds two hypotheses on molecules. Planck (May 1899) adds an entropy of a resonator and says that the second law makes it necessary. In March 1900 Planck says that the increase of entropy alone does not determine it.

**What stays open in March 1900.** The function $g$. Wien's form fits short waves; the constant of its exponent rises with the wavelength, by 22 per cent from 1.21 to 4.96 μ (February 1899). The entropy of a resonator rests on a premise that the second law does not give.

**Main results of the chapter entry and their sections.** (1) Displacement law: 33.4. (2) Distribution law: 33.5. (3) Resonator, entropy, constants a and b: 33.8, with the correction in 33.9.

**Result ids and their sections.** D:Boltzmann:R13: 33.3. E:Planck:R3: 33.7 and 33.8. E:Planck:R4: 33.8 and 33.9.

## 2. Story line

1. **Pick-up.** §31.8 ends with Planck's book of April 1897, which leaves the second law to experience, and with the hand-over: Planck looks for irreversibility without molecular chance, in radiation. The chapter head picks this up in one paragraph. It then goes back to 1859, because Planck's process takes place in Kirchhoff's cavity.
2. **33.1** (1859 to 1860). Kirchhoff proves that emission divided by absorption is one function for all bodies, and calls it a task of high importance to find the function.
3. **33.2** (1879). Stefan reads old cooling data and finds that a fourth power fits them. It is a regularity, tested on the numbers of other persons.
4. **33.3** (1876 to 1884). Bartoli shows that a second-law cycle with mirrors needs a pressure of radiation. Boltzmann takes the pressure from Maxwell's theory and derives the fourth power.
5. **33.4** (1893). Wien treats each color. A slowly moved mirror changes wavelength and energy together.
6. **33.5** (1896). Wien in Charlottenburg and Paschen in Hannover reach one formula by two ways, and exchange letters about it.
7. **33.6** (1895 to November 1899). A hole in a heated vessel replaces the black surface. The total radiation and the displacement agree with the theory. The formula of 1896 shows a drift.
8. **33.7** (February 1897 to July 1898). The section goes back. Planck claims a one-sided process from equations that have no preferred direction in time; Boltzmann objects three times; Planck concedes and adds the hypothesis of natural radiation.
9. **33.8** (18 May 1899). With natural radiation the energy of a resonator measures the density of the radiation. Planck defines an entropy, gets Wien's law, and computes two universal constants.
10. **33.9** (2 February to March 1900). Thiesen, Pringsheim and Planck speak in one meeting. Planck's new derivation replaces a definition by a premise on $n$ resonators. The premise is not a consequence of the second law.
11. **Hand-over.** Chapter 34 receives four things: $u_\nu=8\pi\nu^2U/c^3$; the rule $1/T=dS/dU$; the open function $S(U)$; a formula that drifts at long waves.

**Boundary to Chapter 34 (exact).** Chapter 33 ends with the paper signed "Berlin, März 1900" (Ann. Phys. (4) 1, 719–737). From later prints it takes only one point: on 19 October 1900 Planck doubted the premise of that paper (Verh. DPG 2, p. 203). This is said in the last paragraph, without the new formula and without the reason that the measurements gave. Chapter 34 owns:
- the formula of 19 October 1900, the energy elements of 14 December 1900 and the paper of 1901;
- Rayleigh's paper of June 1900, and the equations of Lummer and Jahnke;
- Thiesen's own formula for the spectrum (33.9 uses only p. 66 on the displacement law);
- Rubens and Kurlbaum;
- the text of Lummer and Pringsheim on long waves (Verh. DPG 2, Nr. 12a, 163–180) with the words "vollständig versagt". The lecture is of 2 February 1900. The printed text is later than 18 September 1900.
Section 33.9 can say that Pringsheim reported on long waves on 2 February. It cannot say what numbers were given.

**Why nine sections.** The entry has eight kinds of material. The paper of 18 May 1899 and the paper of March 1900 are kept apart, which makes nine.
- 33.8 with 33.9: refused. 33.8 holds the full proof of the resonator relation (Chapters 34 and 36 use it), the entropy, the law and the constants. Together with the argument on $n$ resonators and its gap the text goes far over 5,000 words, and the reader would lose the point that the necessity was claimed and then withdrawn.
- 33.2 with 33.3: possible, but refused. A fit to data and a derivation have different premises, and the usual name "Stefan–Boltzmann law" runs them together. 33.2 can be shorter than 5,000 words.
- 33.5 with 33.6: refused. A formula from hypotheses and its test are two kinds of evidence.
- 33.7 with 33.8: refused. The dispute is on reversal in time; the relation is on a steady state.

**Order.** 33.6 runs to 3 November 1899 and 33.7 begins on 4 February 1897. The first sentence of 33.7 must say that it goes back. 33.6 comes first because 33.8 uses its numbers.

## 3. The nine sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 33.1 | (33.1)–(33.60) | 331-n | `ep331_cavity.py` | `ch33/ep331.md` |
| 33.2 | (33.61)–(33.120) | 332-n | `ep332_stefan.py` | `ch33/ep332.md` |
| 33.3 | (33.121)–(33.180) | 333-n | `ep333_pressure.py` | `ch33/ep333.md` |
| 33.4 | (33.181)–(33.240) | 334-n | `ep334_displacement.py` | `ch33/ep334.md` |
| 33.5 | (33.241)–(33.300) | 335-n | `ep335_distribution.py` | `ch33/ep335.md` |
| 33.6 | (33.301)–(33.360) | 336-n | `ep336_measurements.py` | `ch33/ep336.md` |
| 33.7 | (33.361)–(33.420) | 337-n | `ep337_reversal.py` | `ch33/ep337.md` |
| 33.8 | (33.421)–(33.480) | 338-n | `ep338_resonator.py` | `ch33/ep338.md` |
| 33.9 | (33.481)–(33.540) | 339-n | `ep339_premise.py` | `ch33/ep339.md` |

Chapter head: notes 330-n. Scripts: `code/ch33/`.

**Rule for the numbers.** Five tags are fixed: (33.1), (33.121), (33.181), (33.241), (33.421). Each is the first numbered display of its section, so it cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words, and the assembly puts in the number.

### 33.1 Heidelberg and Berlin, December 1859 to January 1860. A function that no wall can change

**Question.** On what does the radiation in a closed vessel of one temperature depend?

**Persons.** Kirchhoff (short sheet, REPORT 37.1); Bunsen; Provostaye and Desains (brief); Planck as editor of 1898 (one note).

**Sources.** K60 = Pogg. Ann. 109, 275–301, signed "Heidelberg, im Januar 1860": pp. 275–283, 291–292, 298, 300–301. The note of 15 December 1859 is read in the reprint, Ostwald's Klassiker 100 (1898), pp. 6–10. REPORT 37.2.

**Content.** The proof with two plates of December 1859. The general proof of January 1860. The black body as a definition (p. 277). The task to find the function (p. 292). The statement on the cavity (pp. 300–301).

**Proofs and premises.**
- Original: list Kirchhoff's assumptions: perfectly black bodies, perfect mirrors, equilibrium, a thin plate that does not absorb, reciprocity of the paths. Name the gaps of the print: differentiation under the integral, uniqueness of the function, circular polarization left out (the paper says so, p. 283), and the silent need that the walls absorb at every wavelength (§ 16 of the print).
- Modern proof, the cavity argument: two cavities of one temperature, joined by a small hole with a filter for a narrow band of frequency. If the densities differed, energy would pass from one body to another of the same temperature, and a difference of temperature would arise without work. Premises: (i) each cavity reaches a steady state; (ii) the second law; (iii) an ideal filter for frequency, direction and polarization; (iv) at each frequency at least one wall absorbs; (v) the hole is small. Then the balance at a wall gives $E_\nu/A_\nu=B_\nu(T)$.
- $u_\nu=4\pi B_\nu/c$ and the emission of a hole, $cu/4$ for each unit of area (isotropy).

**Numbers.** Absorption of a hole: wall absorption 0.5 or 0.1 and hole 1 per cent of the wall give 0.990 and 0.917 (diffuse walls). This is a modern step.

**Ends with.** The function is not found: "Aufgabe von hoher Wichtigkeit" (p. 292). What does it do when the temperature rises?

**Do not claim.** That Kirchhoff was the first (the dispute with Stewart was not tested; Stewart is not named in K60). That a perfectly mirrored empty cavity reaches Kirchhoff's state: premise (iv) fails.

### 33.2 Vienna, 20 March 1879. A fourth power in other people's numbers

**Question.** Which law of the temperature do the measured rates of cooling follow?

**Persons.** Stefan (additions to the sheet of Chapter 24); Dulong and Petit, Provostaye and Desains, Draper, Ericsson, Tyndall, Wüllner (brief).

**Sources.** S79 = Wien. Ber. 79 II, 391–428: pp. 391–411, 416, 419–428; session on p. 387. REPORT 37.2.

**Content.** The law of Dulong and Petit, $m a^{u}$ with $a=1.0077$. Wüllner's report of Tyndall's platinum wire, 11·7 to 1, as the first prompt (p. 421, in Stefan's words). The tables. The absolute amount. The Sun.

**Proofs and premises.** No derivation exists here. Give the four items of a measured finding for each table that is used: the equation of cooling (loss = heat capacity × rate, one temperature in the body, conduction by the gas removed), the printed data, the inference, the uncertainty. Show with the data of p. 392 that the fit does not decide: the sum of the absolute differences is 0.33 for the old law against 0.40 for the fourth power, with one constant fitted for the fourth power (this book's sums of the printed differences). Show what decides more: the range from 798 to 1473 absolute.

**Numbers.** $(1473/798)^4=11.6$ against 11·7. The old law gives $1.0077^{675}=177$ for the same pair. The exponent from 11·7 is 4.01. $H_{100}-H_0=1$, about 11 per cent below a modern value. The Sun: 5586° and 10147°, with the premise of each. Misprints: p. 416, 0·3416 for 0.3146; p. 419, 0·915 for 0.905; twelve values for thirteen rows of Draper.

**Ends with.** A power with no reason. 33.3 gives the reason, from another side.

**Do not claim.** That Stefan measured the law, or proved it by experiment (one biography says so and is wrong). That platinum is black: the agreement of 11.6 with 11·7 is partly chance, because the emission of platinum changes with temperature (modern remark; give it only with the source decision of section 9).

### 33.3 Florence and Graz, 1876 to 1884. Radiation that pushes

**Question.** Why must radiation press on a mirror, and what does the pressure do to the energy in a cavity?

**Persons.** Bartoli (short sheet), Boltzmann, E. Wiedemann, Maxwell (use of work), Eddy (brief), Christiansen (brief).

**Sources.** Bartoli, Nuovo Cimento (3) 15, 193–202 (Firenze, 1 May 1884), which prints the argument of 1876 again. B84a = Wied. Ann. 22, 31–39 (Graz, März 1884). B84b = the same volume, 291–294. REPORT 37.2.

**Content.** The cycle with moving mirrors; pressure as the simplest of four ways out (Bartoli); the experiments that showed none (p. 200). Wiedemann's reference (B84a, p. 31, footnote 2). Boltzmann's first paper, with the factor error on p. 35. The second paper: $f=\psi/3$, $t\,df-f\,dt=\psi\,dt$, $\psi=ct^4$ (p. 292). "Vielfach provisorischen Charakter" (p. 293).

**Proofs and premises.**
- Radiation pressure: $p=u/3$. Premises: the momentum of radiation is energy divided by $c$ (Maxwell's theory; taken over, not proved from the two laws); isotropic field; perfect or black wall in equilibrium. Integrate $\cos^2\theta$ over directions. State that the pressure is an input. The two laws alone do not give the factor 1/3.
- Fourth power: $U=u(T)V$, $p=u/3$, $dS=(dU+p\,dV)/T$ exact. Then $Tu'=4u$, $u=\bar aT^4$, $s=\tfrac43\bar aT^3$. Premises: $u$ depends on $T$ only (33.1); $u$ differentiable and positive; reversible changes exist for cavity radiation (a piston and black walls); $T$ is the absolute temperature. The constant of integration $\bar a$ is not determined.
- General pressure $p=wu$ gives $u\propto T^{(1+w)/w}$: it shows what the factor 1/3 does.
- Boltzmann's cylinder has black walls and two pistons (p. 294).

**Numbers.** 4φ/c against the printed πφ/c, ratio 1.27; the pressure numbers 2.5 × 10⁻⁵ mg (printed factor) and 3.2 × 10⁻⁵ mg (correct); Bartoli's 0.84 mg/m². At 300 K the pressure is about 2.0 × 10⁻⁶ Pa.

**Ends with.** The false conjecture of pp. 293–294: that each kind of ray would be a fixed fraction of the total at every temperature. It is false because the spectrum shifts, which is the subject of 33.4.

**Do not claim.** That Boltzmann derived the spectrum. That Bartoli and Boltzmann exchanged letters (none found; the exchange is in print). That Boltzmann's use of a hole in 1884, or the cavity of 1895, was the first. That the radiation pressure was measured in this period: no source opened.

### 33.4 Berlin, 9 February 1893. The slow mirror

**Question.** If one spectrum is known, are all the others known?

**Persons.** Wien (full sheet, REPORT 37.1: the farm, the sale of 1890, the Reichsanstalt), Helmholtz, H. F. Weber (brief).

**Sources.** W93 = Sitzungsber. Berlin 1893, 55–62 (session 9 February, issued 16 February, "Vorgelegt von Hrn. von Helmholtz"). W94 = Wied. Ann. 52, 132–165: pp. 133, 138, 152, 155–159, 161–162. Wien's recollection of 1927 (read in a transcription; type R). REPORT 37.3 and 37.1.

**Content.** Wien's life to 1893. Helmholtz's hesitation (type R, thirty-four years later). The cube, the piston, the count of reflections. The sentence in spaced print (p. 62) and the rule $\varphi=\varphi_0\vartheta^5/\vartheta_0^5$.

**Proofs and premises.** Every step, in this order.
1. Black before and after: a slow adiabatic change of volume leaves cavity radiation in equilibrium at each frequency. Argument by the second law, with a filter (W93, p. 57). Premises: the change is reversible; an ideal filter exists; the total density is that of the temperature by (33.121).
2. One reflection at a mirror that recedes with speed $v$: $\nu'=\nu\,(1-2(v/c)\cos\theta)$ to first order. Exact form for normal incidence: $\nu'=\nu(c-v)/(c+v)$. Say that the error is of the order $(v/c)^2$ for one reflection.
3. The energy of the ray changes in the same ratio, because the work is the pressure times the path. So the energy divided by the frequency stays the same.
4. Number of hits in unit time: $c\cos\theta/2L$. Rate of change of one ray: $\dot\nu/\nu=-(v/L)\cos^2\theta$.
5. Mean over directions: $\langle\cos^2\theta\rangle=1/3$, if the walls mix the directions many times during the change. The spread between rays goes to zero as $v/c\to0$: show it. Then $\dot\nu/\nu=-\tfrac13\dot V/V$, so $\nu V^{1/3}$ is constant.
6. $V u_\nu\,d\nu/\nu$ is constant along the change, so $u_\nu/\nu^3$ keeps its value on the moved frequency.
7. From $s=\tfrac43\bar aT^3$ and constant entropy, $TV^{1/3}$ is constant. So $\nu/T$ is constant and $u_\nu=\nu^3g(\nu/T)$.
8. In wavelength: $u_\lambda=T^5\psi(\lambda T)$; $\lambda_mT=A$ if a maximum exists.
- Gaps of W93, to be named: the cube with one third of the energy normal to the piston; the linear step; a slip of sign in $h$ that compensates; the scaling of each band by the fourth power; the footnote that prints volume 32 for 22.
- Thiesen's judgement in the print of the lecture of 2 February 1900 (Verh. DPG 2, p. 66, footnote 2): the split into three directions is not allowed without more, and an unproved assumption compensates the error. Use it as the source for the gap.
- The second modern route (standing waves; energy over frequency of each mode is constant) can be given in one paragraph as a check.

**Numbers.** Exact reflections for a doubled length in one dimension: 35 hits and frequency ratio 0.4966 at $v/c=0.01$; 347 and 0.49957 at 0.001; 3466 and 0.49997 at 0.0001. For a cube of volume ratio 8 the wavelength doubles and the temperature halves.

**Ends with.** One curve is enough. No one can calculate that curve from the two laws.

**Do not claim.** That the paper prints $\nu^3g(\nu/T)$ or $T^5\psi(\lambda T)$: the earliest print found with $E=T^5\psi[\lambda T]$ is Thiesen, Verh. DPG 2, p. 66, who writes that this form is absent in Wien. That the paper has the name "Verschiebungsgesetz". That the law gives a maximum: that is an extra property of $g$. That Wien's law of 1893 and Wien's law of 1896 are one law.

### 33.5 Hannover and Charlottenburg, May and June 1896. One formula, two ways

**Question.** What must be added to the two laws to get a spectrum?

**Persons.** Wien, Paschen (short sheet), W. A. Michelson (brief).

**Sources.** W96 = Wied. Ann. 58, 662–669 (Charlottenburg, Juni 1896). P96 = Wied. Ann. 58, 455–492 (Hannover, Mai 1896, with an addition of June). P97 = Wied. Ann. 60, 662–723 (January 1897): p. 711. REPORT 37.3.

**Content.** Wien's sentence that the distribution cannot be found without hypotheses (p. 662). The hypothesis on molecules (p. 665). Paschen's iron oxide surface and the empirical form $c_1\lambda^{-\alpha}e^{-c_2/\lambda T}$. The two reports of the letters.

**Proofs and premises.**
- Original chain: (H1) each molecule sends out one wavelength, set by its speed; (H2) the intensity depends on that speed only; the speeds follow Maxwell's law (22.20). Then $\varphi_\lambda=F(\lambda)e^{-f(\lambda)/\vartheta}$. The displacement law and the fourth power then give $f\propto1/\lambda$, $F\propto\lambda^{-5}$.
- Give the step in full in modern form: put $u_\lambda=F(\lambda)e^{-f(\lambda)/T}=T^5\psi(\lambda T)$ for all $\lambda,T>0$ and derive both functions. Premises: $f$ and $F$ are smooth and positive. This part is exact; the hypotheses are in the exponential form.
- Gaps of W96: the factor $\alpha^{-3}$ of Maxwell's law is dropped; the scaling of the ordinates; a series is assumed.
- $\lambda_mT=c_2/5$ from the maximum of $u_\lambda$. The maximum of $u_\nu$ is at another place: $\lambda T=c_2/3$.

**Numbers.** P96: $\lambda_mT$ from 2512 to 2801 on iron oxide. P97: mean 2562 for copper oxide; the exponent $\alpha$ for a black body at most 5,24. With $c_2=14455$: 2891 and 4818.

**Ends with.** Both persons need a black body. Paschen's bodies of 1896 and 1897 (platinum, oxides, carbon) are not black.

**Do not claim.** Who was first. Print both statements: Paschen writes that Wien had derived the law earlier; Wien writes that Paschen found the formula independently; in January 1897 Paschen writes that the formula was there "bevor ich von Wien's Ableitung Kenntniss hatte" (p. 711). Do not give days for the letters. Do not say that they met. Do not say that Wien stated a range of validity: none is in the print.

### 33.6 Charlottenburg, 1895 to 3 November 1899. A hole in a heated vessel

**Question.** Do the three laws hold for a cavity?

**Persons.** Lummer, Pringsheim, Wien, Paschen (short sheets); Kurlbaum, Wanner, Beckmann, Rubens (brief); Planck (presented two papers of Paschen).

**Sources.** Wien and Lummer, Wied. Ann. 56, 451–456 (1895). L&P, Wied. Ann. 63, 395–410 (21 October 1897). L&P, Verh. DPG 1, 23–41 (3 February 1899) and 215–235 (3 November 1899). Paschen, Sitzungsber. Berlin 1899, 405–420 (27 April 1899). REPORT 37.3.

**Content.** The proposal of 1895. Spring 1896: Lummer and Wien begin; Wien leaves for Aachen; Pringsheim joins from autumn 1896 (Lummer's note, p. 395). The vessels of 1897. The spectra of February, April and November 1899.

**Proofs and premises.** The four items of a measured finding for each of the three laws.
- Total radiation: the reading is proportional to $T^4-290^4$, because the bolometer radiates too. Premise: the shutter is black at 290.
- Displacement: product $\lambda_mT$, and the height of the maximum over $T^5$.
- Distribution: at one wavelength the logarithm of the intensity is a straight line in $1/T$ with slope $-c/\lambda$. The constant $c$ from each line must be one number. This is the test that shows the drift. It does not need the exponent 5.

**Numbers.**
- 1897: 13 runs, 373.1 to 1561 absolute; mean C 116, spread 110 to 127, deviations −8 to +5,6 per cent (p. 408); best exponent 3.93 (this book).
- February 1899: $\lambda_mT=2879$; $c$ = 13510, 13810, 14240, 14800, 16510 at 1.21, 1.96, 2.20, 3.63, 4.96 μ, a rise of 22 per cent.
- April 1899: $c_2=5\times2891=14455$, with an estimated largest error of 40 (p. 419).
- November 1899: 2940 (Verh. DPG 1, p. 218); $c$ up to 18500 at 8.3 μ; "systematischer Natur" (p. 222).
- Beckmann's 24000 near 24 μ and Rubens's 24250 are numbers reported by others; the originals were not opened.

**Ends with.** 3 November 1899: the deviations are called systematic. Paschen's data of the same year agree with the formula from 2 to 9 μ (as reported by L&P, p. 226, machine text). The prints of 1899 do not settle it.

**Do not claim.** That the drift was found first here: write "the earliest printed drift in the prints read". That the cavity of 1895 was the first use of a hole. That the failure at long waves was stated in 1899. "Vollständig versagt" belongs to Chapter 34. The body of 1897 is not one iron sphere: a copper sphere for the lower range and an iron vessel for the higher range (pp. 400–401).

### 33.7 Berlin, 4 February 1897 to 7 July 1898. The reversed wave

**Question.** Can equations with no preferred direction in time give an irreversible process?

**Persons.** Planck, Boltzmann (sheets of Chapters 31 and 24; additions in REPORT 37.1); Zermelo (one footnote).

**Sources.** Planck's communications 1 to 4: Sitzungsber. Berlin 1897, 57–68, 715–717, 1122–1145; 1898, 449–476. Boltzmann's notes: 1897, 660–662 and 1016–1018; 3 March 1898, read in *Wissenschaftliche Abhandlungen* 3, 622–628. REPORT 37.4.

**Content.** The three objections and the two answers by name. The communication of 16 December 1897 with the words "absolut ausgeschlossen" (p. 1139) does not name Boltzmann. The concession (pp. 475–476). Natural radiation (pp. 468–469).

**Proofs and premises.**
- Reversal of Maxwell's equations: $E(t)\to E(-t)$, $H(t)\to-H(-t)$, no resistance, mirror walls. Premise: a unique solution.
- The sphere with a resonator at its center: $\varphi(t+\tau)-\varphi(t)=f(t)$, $\tau=2R/c$ (the print has $T$). Planck's reversed pair $\varphi_u(t)=-\varphi(-t)$ does not satisfy it. Boltzmann's pair $f_u(t)=f(-t)$, $\varphi_u(t)=-\varphi(-t)-f(-t)$ does: prove it in two lines.
- What replaces the theorem: a hypothesis on the exciting wave (its unmeasurable quantities may be replaced by their mean values). State it as a condition, not a result. Name its gap: it must hold at all later times, and § 25 of the print shows that the solution cannot keep it for all times.

**Numbers.** Day counts between the notes. No measured number.

**Ends with.** 7 July 1898: irreversibility has moved from the equations to a hypothesis. What can be computed with it?

**Do not claim.** That Planck took natural radiation from Boltzmann: Planck compares it with molecular disorder in the journal version (Ann. (4) 1, p. 75); no print says where it came from. A motive for either person. That the two met on this subject in these years. The meeting at Düsseldorf in September 1898 is a recollection and had another subject. Tone of private letters: only as Planck's recollection.

### 33.8 Berlin, 18 May 1899. An entropy for a resonator

**Question.** What does the entropy of a resonator have to be, so that its equilibrium with radiation gives a spectrum?

**Persons.** Planck; Kurlbaum, Paschen, Wien (their numbers and laws).

**Sources.** C5 = Sitzungsber. Berlin 1899, 440–480 (issued 1 June). A1 = Ann. Phys. (4) 1, 69–122 (received 7 November 1899): pp. 75, 88–91, 117–118, 121–122. REPORT 37.4.

**Content.** The relation between a resonator and the field. The entropy as a definition (C5, p. 465). Wien's law (p. 475). The claim that it is necessary (pp. 476–477). The constants and the natural units (pp. 479–480). Boltzmann's oral remark (A1, p. 88, footnote 1).

**Proofs and premises.**
- $u_\nu=8\pi\nu^2U/c^3$: original route in eight steps, with the place where natural radiation enters (table in REPORT 37.4). Then the modern proof, labeled: linear response with spectrum $S_E$; the two integrals; $\sigma\to0$; $\langle Z^2\rangle=\langle E^2\rangle/3$. Premises: small dipole, damping by radiation only, small decrement $\sigma$, stationary random field with a continuous spectrum, time mean equal to ensemble mean, isotropy, no polarization.
- Balance of a resonator: $dU/dt+2\sigma\nu U$ = absorbed power. 33.9 uses it.
- Entropy (41): $S=-\dfrac{U}{a\nu}\ln\dfrac{U}{eb\nu}$, a definition. $1/T=dS/dU$ gives $U=b\nu e^{-a\nu/T}$ and $u_\nu=\dfrac{8\pi b\nu^3}{c^3}e^{-a\nu/T}$. Show that this has the form (33.181) and is (33.241).
- The claim of necessity rests on a failed search (p. 476), not on a theorem. Say so with the words of the print.
- Total density: $u=48\pi bT^4/(c^3a^4)$.

**Numbers.** $a=c_2/c=0.4818\times10^{-10}$ s·°C; $b=6.885\times10^{-27}$ erg s as printed, 6.8867 from the printed inputs (Kurlbaum 0·01763 cal, 419 × 10⁵ erg/cal, Paschen 14455, $c=3\times10^{10}$). $b/a^4=1.278\times10^{15}$. The units 4.13 × 10⁻³³ cm, 5.56 × 10⁻⁵ g, 1.38 × 10⁻⁴³ s, 3.50 × 10³² °C. With 14395 (February 1899) in place of 14455, $b$ is 6.773 × 10⁻²⁷; with 14955 it is 7.890 × 10⁻²⁷ (this book). $b$ goes as the fourth power of $c_2$.

**Ends with.** "Eine nothwendige Folge" (p. 477): the limits of Wien's law would be the limits of the second law.

**Do not claim.** That $b$ was an energy element or a quantum in 1899. It is a constant in an entropy. One labeled sentence can say that the later letters are $h$ and, for $a$, $h/k$. That the constants were derived from theory: they are computed from two measurements.

### 33.9 Berlin, 2 February to March 1900. The premise that the second law does not give

**Question.** Does the increase of entropy fix the entropy of a resonator?

**Persons.** Planck, Pringsheim, Thiesen (brief), Lummer, Boltzmann (molecular disorder).

**Sources.** Minutes of 2 February 1900, Verh. DPG 2, 37 (machine text: look at the image). Thiesen, Verh. DPG 2, Nr. 5, 65–66, the print of the lecture of that day (day of issue not seen). Lecture and print are two dates here too. A2 = Ann. Phys. (4) 1, 719–737 (signed "Berlin, März 1900", received 22 March). Verh. DPG 2, 202–203, for one sentence. REPORT 37.4 and 37.3, section K and the part on Thiesen.

**Content.** One meeting with three speakers. Thiesen's print says what the displacement law does: it reduces the function “von zwei Variabeln” to a function “von nur einer Variable” (Verh. DPG 2, p. 66). This is the answer of the chapter in the words of the time. The correction (pp. 730–731). The new argument with $n$ resonators (pp. 731–733). The end of the chapter.

**Proofs and premises.**
- From the balance of 33.8: a small disturbance gives $dS_t=\tfrac35\,dU\,\Delta U\,S''(U)$, with $dU\,\Delta U<0$. So the increase of entropy asks only $S''(U)<0$. Premises: near equilibrium, second order in $\Delta U$, natural radiation, the relations (9a) to (11) of the print.
- Planck writes $\tfrac35S''=-f(U)$, $f>0$ (this $f$ is $\Phi$ in the frame), and says that no more follows from the second law (p. 730). The proof that every positive $f$ is allowed is not printed; the page says that it would take too much space.
- The new premise: for $n$ equal resonators the same function $f$ holds with $U_n=nU$. Then $n\,f(nU)=f(U)$, so $f=\alpha'/U$ and the entropy of 1899 returns.
- The gap (this book's step): for independent resonators $S_n(x)=n\,S(x/n)$, so $f_n(x)=f(x/n)/n$ for every $f$, and the total change agrees with no condition on $f$. The premise "$f_n$ is the same function as $f$" is an extra one.
- What the two laws and the resonator relation (33.421) leave open, as the answer to the question of the chapter: any $S(U,\nu)=\Sigma(U/\nu)$ with $\Sigma''<0$ gives a spectrum of the form (33.181). Prove it: $1/T=\Sigma'(U/\nu)/\nu$, so $U/\nu$ is a function of $\nu/T$.

**Numbers.** A second function, $f=\beta/U^2$, passes the test of the second law in the script and fails the premise. Do not say which spectrum it gives or who used it: Chapter 34 needs that.

**Ends with.** March 1900: the entropy of a resonator is open again. On 19 October 1900 Planck doubted the premise before the German Physical Society (Verh. DPG 2, p. 203). The formula of that day is in Chapter 34.

**Do not claim.** What Pringsheim's numbers were on 2 February. That A2 cites the text on long waves: it cites Verh. DPG 1, 215 (1899). That Planck gave up Wien's law in March 1900: the paper keeps the law and changes the ground for it. That A2, p. 733, is the source of the displacement law: that footnote names the paper of 1896.

## 4. Dependencies and waves

| Section | Needs | Can start |
|---|---|---|
| 33.1 | §18.10 (the second law and entropy) | wave 1 |
| 33.2 | — | wave 1 |
| 33.3 | (18.544); (33.1) from the frame | wave 1 |
| 33.4 | (33.121) from the frame | wave 1 |
| 33.7 | §28.1, §31.6 to §31.8 for the join | wave 1 |
| 33.5 | (22.20); (33.181) from the frame; text of 33.4 | wave 2 |
| 33.8 | (33.1), (33.181), (33.241) from the frame; text of 33.7 (natural radiation) | wave 2 |
| 33.6 | (33.121), (33.181), (33.241) from the frame; text of 33.5 (Paschen) | wave 3 |
| 33.9 | (33.421); text of 33.8 (balance, entropy) and 33.6 (drift) | wave 3 |

Five writers can work at one time in wave 1, because the frame fixes the shared tags. §31.8 is not written yet. The writer of 33.7 uses `CH31-PLAN.md` for the join and does not quote §31.8.

**Boundary of 33.5 and 33.6.** 33.5 has the formula and Paschen's oxide surfaces. 33.6 has all cavities, also Paschen's of April 1899.
**Boundary of 33.8 and 33.9.** 33.8 ends with the claim of necessity. 33.9 has its correction. 33.8 must not say that the claim was later withdrawn; it ends with the claim as Planck's.

## 5. Ties: what is proved

| Pair | Class | Document | Use |
|---|---|---|---|
| Planck – Boltzmann | **Tie**: dispute in print by name in both directions (1897, 1898); an oral remark before 7 November 1899 | prints of the Berlin Academy; Ann. (4) 1, p. 88, footnote 1 | 33.7, 33.8 |
| Planck – Boltzmann, private letters | recollection of Planck (type R); no letter opened | REPORT 37.1 | 33.7, one sentence |
| Wien – Paschen | **Tie** (letters both ways, reported by both) | Ann. 58, pp. 492 and 669 | 33.5 |
| Wien – Helmholtz | **Tie** (assistant; presentation of the paper) | W93, head; recollection of 1927 | 33.4 |
| Wien – Lummer | **Tie** (joint paper 1895, joint start in spring 1896) | Ann. 56, 451; Ann. 63, 395, note 1 | 33.6 |
| Lummer – Pringsheim | **Tie** (co-authors) | Ann. 63, 395 | 33.6 |
| Planck – Paschen | **Tie** (Planck presented papers of 12 January and 27 April 1899; a letter before 19 October 1900) | heads of the papers (machine text); Verh. DPG 2, p. 202, footnote 1 | 33.6 |
| Planck, Pringsheim, Thiesen | **Tie** (one meeting, 2 February 1900) | Verh. DPG 2, 37 (machine text) | 33.9 |
| Boltzmann – E. Wiedemann | **Tie** for the reference to Bartoli | Ann. 22, p. 31, footnote 2 | 33.3 |
| Boltzmann – Stefan | **Tie** (student, assistant) | Chapter 24; L33-K12 | 33.3 |
| Boltzmann – Kirchhoff | one brief contact, about 1870 | L33-K13 | 33.1 or 33.3, one sentence |
| Boltzmann – Bartoli | judgement in print, both directions; no letter found | Ann. 22; Nuovo Cimento 15, p. 202 | 33.3 |
| Kirchhoff – Bunsen | **Tie** (joint work) | REPORT 37.1 | 33.1 |
| Stefan – Tyndall, Dulong and Petit and others | use of work | S79 | 33.2 |
| Wien – Planck; Wien – Boltzmann | no tie found before 1900 in the pages read | REPORT 37.1 | do not claim, do not deny |

## 6. Images

Rules: `PIPELINE.md` W1b. Candidates and caveats: REPORT 37.1, "Images". Nothing is downloaded yet.

**Persons and places.** Kirchhoff: engraving 1888 (I6) or photograph (I7); with Bunsen and Roscoe (I5; the photographer is not shown). Wien: portrait by Zumbusch (I1) and the Solvay group (I3): check the death years of the makers. Wien 1911 (I2) is anonymous. The Reichsanstalt: postcard of 1913 (I8), later than the events; the caption must say so. Planck and Boltzmann: use only an image that Chapters 24, 28 and 31 do not show.

**Pages and drawings to look for.** The age of the print does not clear the terms of the scan; check each one.

| Image | Section | What the reader must see |
|---|---|---|
| Pogg. Ann. 109, Taf. III | 33.1 | Kirchhoff's openings and mirrors |
| Pogg. Ann. 109, p. 292 or 300 | 33.1 | the task; the statement on the cavity |
| Wien. Ber. 79 II, p. 392 | 33.2 | two formulas beside one column of data |
| Wied. Ann. 22, pp. 292–293 | 33.3 | the fourth power in three lines; "provisorischen Charakter" |
| Sitzungsber. Berlin 1893, p. 62 | 33.4 | the spaced sentence |
| Ann. 58, pp. 492 and 669 (I12, I13) | 33.5 | two authors name each other |
| Ann. 56, p. 451 (I11); Ann. 63, p. 401, Figs. 2 and 3 (I9) | 33.6 | the cavity as an idea and as a vessel |
| Verh. DPG 1, the curves of February and November 1899 | 33.6 | measured and calculated curves that part at long waves |
| Sitzungsber. Berlin 1897, p. 660; 1898, pp. 475–476 | 33.7 | the objection; the concession |
| Sitzungsber. Berlin 1899, pp. 465 and 479–480 | 33.8 | the entropy; the constants and the units |
| Ann. (4) 1, pp. 730–731 | 33.9 | the correction |

**Not found:** portraits of Pringsheim and Bartoli; a usable portrait of Paschen; Gaffken and Drachenstein; the institutes in Heidelberg, Vienna, Graz, Würzburg and Aachen. **Not to use:** the rejected rows of REPORT 37.1. Portraits of Stefan and Lummer have no shown publication: hold.

**Figures to draw:** two cavities with a filter (33.1); fourth power and the law of Dulong and Petit from 300 to 1500 absolute (33.2); the cylinder with two pistons (33.3); a ray and the receding mirror (33.4); one curve scaled to three temperatures (33.4); the two maxima, in wavelength and in frequency (33.5); $c$ against the wavelength, February 1899 (33.6); the wave and the resonator in the sphere, forward and backward (33.7); $S(U)$ and its slope (33.8).

## 7. What must not be claimed

1. A first use, a first proof or a first drift. Limit each such sentence to the prints read.
2. Priority between Wien and Paschen.
3. That the two laws give the pressure $u/3$. It comes from Maxwell's theory.
4. That Wien's law of 1896 follows from thermodynamics.
5. That natural radiation is a theorem.
6. That Planck's $b$ was a quantum in 1899.
7. That "ultraviolet" divergence, a "catastrophe" or a crisis was seen in these years. No print read says it.
8. That Planck's work of 1897 to 1900 was a response to measurements: the prints name reversibility as the aim (Sitzungsber. 1897, p. 57). A motive only in the words of a document.
9. A statement of 2 February 1900 with words or numbers from the text printed after 18 September 1900.
10. The content of a source that nobody here opened.
11. A biography's error: Stefan's "experiment", one iron sphere of 1897, Wien's school in Heidelberg, the marriage "1894".

## 8. Worked exercises, one for each section

1. 33.1: a cavity with diffuse walls of absorption 0.1 has a hole of 1 per cent of the wall. Find the absorption of the hole (0.917; with 0.5 it is 0.990).
2. 33.2: from the ratio 11·7 between 798 and 1473 absolute, find the exponent (4.01) and the ratio by the law of Dulong and Petit with 1.0077 (177).
3. 33.3: at which temperature is the radiation pressure one atmosphere? (1.42 × 10⁵ K.) Which power of $T$ follows from $p=wu$? ($(1+w)/w$.)
4. 33.4: a cavity expands slowly to eight times its volume. Find the changes of temperature, wavelength, density and total energy (1/2, 2, 1/16, 1/2).
5. 33.5: show that $u_
u$ and $u_\lambda$ have their maxima at $\lambda T=c_2/3$ and $c_2/5$ (4818 and 2891 with 14455).
6. 33.6: at 4.96 μ, find the ratio of intensity at 1500 and 1000 absolute for $c=13510$ and $c=16510$ (2.48 and 3.03).
7. 33.7: show that Boltzmann's reversed pair satisfies the equation of the sphere, and that Planck's does not.
8. 33.8: compute $a$ and $b$ from Kurlbaum's 0·01763 and 14395 (0.4798 × 10⁻¹⁰; 6.773 × 10⁻²⁷).
9. 33.9: show that $S=n\,S_1(U/n)$ leaves $f$ free, and that Planck's premise forces $f\propto1/U$.

The numbers of exercises 1 to 6 and 8 were computed for this plan. The writers check them again in their scripts.

## 9. Gaps and decisions

**Not opened (the item exists; no agent of this chapter read it).** Bartoli's memoir of 1876 (only copy found at HathiTrust, which refuses scripts; read in the reprint of 1884). Kirchhoff's note in the Monatsberichte, December 1859 (read in the reprint of 1898). Maxwell's *Treatise*, Art. 792 (cited as Boltzmann cites it). W. A. Michelson 1887; H. F. Weber 1888; Wüllner's textbook; Beckmann's dissertation of 1898; Rubens 1899; Thiesen 1900 after p. 66; Planck's papers on resonators of 1895 and 1896 (opened since then, see `ch33-late.md` section 1: they give the resonator and its damping; the relation $u_\nu=8\pi\nu^2U/c^3$ is built in 1899). Boltzmann's third note was read in the reprint of 1909.

**Known only from the prints.** The letters of Wien and Paschen of 1896: both authors report them; the letters were not opened.

**Searched and not found.** A letter between Planck and Boltzmann of 1897 to 1899; a letter of Paschen to Planck; a document of a meeting of Wien and Paschen; the first printing of Boltzmann's third note on archive.org; the day of issue of Verh. DPG 2, Nr. 12a.

**Weak access (machine text; look at the image before a quotation).** Verh. DPG 2, p. 37; Verh. DPG 1, pp. 223–226; Sitzungsber. 1899, p. 405; Boltzmann 1897, pp. 661 and 1017, and 1898, pp. 623–627; C5, pp. 443–453, 467–469 and 472–475; A2, pp. 722–728; Wien's recollection (a transcription).

**No source at all.** A measurement of the radiation pressure; the emission of platinum against temperature; the dispute between Stewart and Kirchhoff.

**Modern constants.** Chapter 21 cites the CODATA values. Use $h$, $k$, $c$ exact in the SI and compute the others from them.

**Decisions for the lead, with a recommendation.**
1. **Nine sections as in section 3.** Recommended: yes. If eight are wanted, join 33.2 with 33.3, before wave 1.
2. **Boundary.** The text of L&P with "vollständig versagt" goes to Chapter 34, although its head says 2 February 1900. Recommended: yes.
3. **A small source task before wave 2** (one sonnet agent): images of the weak pages above, first Verh. DPG 2, p. 37; Planck's papers of 1895 and 1896 on resonators (communication 1, p. 59, footnote, cites Sitzungsber. 1895, p. 301, and Wied. Ann. 57, p. 14); Maxwell, Art. 792; Rubens 1899. Recommended: yes.
4. **Radiation pressure.** One labeled sentence on a later measurement needs a source. Recommended: add it to the task of decision 3; without a source the text says nothing.
5. **Stewart.** Recommended: leave the dispute out and claim no priority.
6. **Persons.** Add as brief: E. Wiedemann, Helmholtz, Tyndall, Wüllner, Draper, Ericsson, H. F. Weber, W. A. Michelson, Kurlbaum, Wanner, Beckmann, Rubens, Thiesen. Recommended: yes, no life sheets.
7. **Portraits.** Check the death years of Zumbusch and Couprie before use. Recommended: in the image task.

**Decided by the lead, 2026-12-22 05:20:** 1 yes (nine sections). 2 yes. 3 yes and 4 yes: agent `ch33-src`, report `.ignore/step6/ch33/ch33-late.md`. 5: no account of the dispute, but one sentence in 33.1 that names Stewart's paper of 1858, if `ch33-src` opens it; no priority is decided. 6 yes. 7 yes, in the image task.

## 10. Contradictions settled before the copy (2026-12-22)

| Report | Was | Is now | Ground |
|---|---|---|---|
| 37.3 (sections K, 7, 10, flags, L33-W12) | L&P "wrote" on 2 February 1900 that Wien's formula fails completely at long waves; Nr. 12 | the lecture is of 2 February; the text is Nr. 12a, later than 18 September 1900 | Verh. DPG 2, p. 163, footnote 1, and p. 179 (images) |
| 37.3 | the drift of February 1899 is the "first" | the earliest in the prints opened; Beckmann 1898 not opened | Verh. DPG 1, 222 |
| 37.3 | — | the minutes of 2 February 1900 added (Thiesen, Pringsheim, Planck) | Verh. DPG 2, 37 (machine text) |
| 37.1 | no tie of Paschen and Planck before 1900 | Planck presented two papers of Paschen in 1899; a letter in 1900 | REPORT 37.3, section I; Verh. DPG 2, p. 202 (image) |
| 37.1 | Wien and Lummer, "Sep 1895" | 1895; no day or month is printed | Ann. 56, 451 |
| 37.1 | letters of Wien and Paschen "in May and June 1896" | reported in papers signed in these months | Ann. 58, 492 and 669 |
| 37.1 | Bartoli's title with "calore" and "della" | "Il calorico raggiante e il secondo principio di termodinamica" | the print |
| 37.1 (also L33-V09) | the reference of Wiedemann known from a historian only | Boltzmann names it; the year 1883 stays with the historian | Ann. 22, p. 31, footnote 2 |
| 37.1 | the deviations of 1899 belong to Chapter 34; papers of Stefan and Planck "not opened"; two notes of Boltzmann | they belong to Chapter 33; read in REPORT 37.2 and 37.4; three notes | the reports |
| 37.4 | the oral remark fell "between May and November 1899"; no contact outside the prints | before 7 November 1899; the order after 18 May is an inference; the remark is a contact | Ann. (4) 1, p. 88 |
| 37.4 | the footnote on Zermelo on p. 59 in one place, p. 58 in another | p. 58 | Sitzungsber. 1897, p. 58 (image) |
| 37.3 | deviations of 1897 up to +5.9 per cent | +5,6 | Ann. 63, p. 408 (image) |
| 37.3 | no print of $T^5\psi(\lambda T)$ found | Thiesen prints it; L33-W14 | Verh. DPG 2, p. 66 (image) |
| 37.2, 37.4 | pointers to files that do not exist | section names | — |

**Points compared with no change.** Stefan's law as a regularity; Boltzmann's factor error on p. 35 and the false conjecture; the two statements of Paschen and Wien; Planck's claim of May 1899, its correction and its doubt; the concession of 7 July 1898. The reports of Chapter 31 on Planck and on the lives agree with these four on all shared dates and pages. None needed a change.

**Compared with the page image for this plan.**

| Item | Page | Result |
|---|---|---|
| number: $c_2=5\times2891=14455$, error 40 | Sitzungsber. 1899, p. 419 | agrees |
| quotation: Wien's spaced sentence, and $\varphi=\varphi_0\vartheta^5/\vartheta_0^5$ | Sitzungsber. 1893, p. 62 | agrees |
| date: 2 February and 18 September 1900 | Verh. DPG 2, p. 163 | REPORT 37.3 was wrong; corrected |
| quotation for a tie: Planck's concession to Boltzmann | Sitzungsber. 1898, p. 475 | agrees |
| quotation for a tie: Boltzmann's oral remark | Ann. (4) 1, p. 88, footnote 1 | agrees |

**Older text not changed.** Rows of EVIDENCE.md before PART 37 (D:Boltzmann:R13, E:Planck:R4); the introduction of PART 37 says how to read them. The 17 check scripts in `code/ch33/step6-checks/` ran again on 2026-12-22, all with PASS.
