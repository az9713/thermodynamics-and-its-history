# Chapter 38 plan. Specific heats and the heat theorem

Stage W1, 2026-12-22. Sources: EVIDENCE.md PART 43 (REPORT 43.1 Nernst 1906 and the ammonia dispute; 43.2 Weber 1875, Einstein 1907 and 1911; 43.3 Nernst, Eucken, Koref and Lindemann, 1909 to 1911; 43.4 lives), LEDGER.md entries L38-T, H, M, V, LIVES.md "Chapter 38 persons". Rules for writers: `ch38/BRIEF.md`. Chapter head, symbols and fixed tags: `ch38/CH38-FRAME.md`. The numbers of this plan: `code/ch38/plan_numbers.py` (PASS; it writes no file).

## 1. The question and the claim

**Question for the reader.** What do the heats of solid bodies near the absolute zero tell about chemical forces, and about the energy of an atom?

The question of the chapter entry, "Why does the heat of an atom go to zero in the cold?", is the question of 1910 and 1911. The chapter states the question by year:

| Year | Question | Section |
|---|---|---|
| 1872 to 1875 | Why do carbon, boron and silicon break the rule of Dulong and Petit? | 38.1 |
| December 1905 | Which constant do the two laws of heat leave free in a chemical equilibrium, and what fixes it? | 38.2, 38.3 |
| November 1906 | Why is the atomic heat of light elements below 5,94? | 38.4 |
| 1906 to 1908 | Does the new rule give the true equilibrium of ammonia? | 38.5 |
| 1910 to 1911 | Do the atomic heats go to zero, and by which law? | 38.6 to 38.9 |

**Answer that the chapter can support.**
- The two laws of heat fix the work $A$ of a reaction from its heats up to a term $BT$. No measurement of heat can give $B$.
- Nernst's postulate of December 1905 (for reactions between pure solid or liquid bodies) sets the slopes of $A$ and $U$ equal at the absolute zero. With the two laws this gives $B=0$, and it makes both slopes zero (this book's step; premises in 38.2).
- Einstein's formula of 1907 follows from the canonical law with energies in whole multiples of $h\nu$, for independent oscillators with one frequency. It goes to zero in the cold, faster than every power of $T$.
- The measurements of 1910 and 1911 show a fall toward zero down to about 23 K. The fall is slower than the formula. Copper at 23,5 K has 0,223 cal, where the formula with $\beta\nu=240$ gives 0,023.
- The formula with two terms (1911) fits better. It was found by trial. Its authors then add an assumption of half quanta, which they do not derive from mechanics.

**What the chapter does not show.** That vanishing heats prove the heat theorem: they leave $B$ free. That the theorem of 1906 makes heats vanish: the memoir takes 1,5 cal for every solid at zero. That heats prove whole multiples: other distributions of frequencies fit the same points.

**Main results of the chapter entry and their sections.** (1) Heat theorem: 38.2, 38.3; what the heats add: 38.9. (2) Einstein's formula: 38.4. (3) Measurements and the two-term formula: 38.6, 38.8. Result ids: E:Nernst:R4: 38.2, 38.3. R5, R6: 38.6. R7: 38.8. R8: 38.8, 38.9. E:Einstein:R10: 38.4. R12: 38.7, 38.9.

## 2. Story line

1. **Pick-up.** §37.10 ends with the equal share of energy, $\tfrac12kT$ for each square. Grains obey it. The heat of solids in the cold does not. The chapter head goes back to 1872.
2. **38.1** Berlin and Hohenheim, 1872 to 1875. H. F. Weber measures the heat of diamonds from −80 to about 1000 degrees. The heat of a gram-atom rises from 0,76 to 5,5 cal. Weber reads the numbers as the end of three exceptions. The same numbers later serve Einstein.
3. **38.2** Göttingen, 23 December 1905. Nernst writes that the two laws leave a constant free, and adds a hypothesis.
4. **38.3** The same memoir. The hypothesis reaches gases through their vapor pressures. "Chemical constants", mostly estimated, give equilibria. For ammonia the memoir finds 893 K where Haber found 1293 K.
5. **38.4** Bern, November 1906 to March 1907. Einstein applies Planck's whole multiples to the atoms of a solid, and finds Weber's diamonds near one curve.
6. **38.5** Berlin, Karlsruhe and Hamburg, autumn 1906 to July 1908. Nernst writes to Haber; both sides measure ammonia again; they argue at Hamburg in May 1907. The old value of 1905 falls. The remaining difference stays open.
7. **38.6** Berlin and Zurich, July 1909 to March 1910. The theorem needs heats at low temperature. Eucken makes the sample its own calorimeter. On 17 February 1910 Nernst reports a fall, "qualitativ im Einklang" with Einstein. In March Nernst visits Einstein in Zurich.
8. **38.7** Berlin, Göttingen and Zurich, June 1910 to January 1911. Can the frequency of the formula be found without a measurement of heat? Lindemann takes the melting point. Einstein takes the compressibility, then gives the priority to Madelung.
9. **38.8** Berlin, February to April 1911. With liquid hydrogen the fall is slower than the formula. A second term is found by trial.
10. **38.9** Prague and Berlin, May to August 1911. Einstein shows that an atom in a solid has no sharp frequency. Nernst corrects the numbers of 1910 and says what the heats prove of the theorem, and what they make probable.
11. **Hand-over.** Two failures now stand side by side: radiation (Chapter 34) and the heats of solids. Both ask for energy in quanta, and nobody derives the quanta from mechanics. In July 1910 Nernst proposed a meeting to Solvay (Berends and Lambert 2011, secondary). Chapter 39 opens at Brussels.

Order in time: 38.5 begins before 38.4 ends (autumn 1906 against March 1907). Open 38.5 with its date and one sentence that goes back.

## 3. Boundaries (exact)

| Chapter | It owns | Chapter 38 may say |
|---|---|---|
| 12 | The rule of Dulong and Petit, table and law, 12 April 1819 (§12.5) | One sentence and the citation. New: the exceptions and Weber's measurements. |
| 27 | Free energy, (27.242): $F=U-TS$, $dF=-S\,dT-p\,dV+\dots$ | Cite for the exact proof of (38.61). Chapter 27 writes $U$ for the internal energy; here it is $E$. |
| 28 | $\gamma=1+2/f$, (28.425) | Cite only if a count of squares is needed. |
| 29 | Work of a reaction; slope of $F$ or $G$ along the reaction (29.197); $W=q(T_{tr}-T)/T_{tr}$ (29.241) | Cite. Van 't Hoff's symbol $A$ is $W$ in Chapter 29. New: the free constant, with (29.241) as a case with constant heat. |
| 30 | Nernst's cells and electromotive force (§30.7); Nernst's life to 1904; $\ln K$ from entropy (30.196), Planck's $\Phi$ (30.197) | One sentence in 38.2: a cell measures $A$. In Chapter 30, $\beta=1/(k_BT)$ in some displays; here $\beta=h/k$ in Einstein's and Nernst's prints. |
| 32 | Specific heats of gases, argon and one atom in the molecule (§§32.5, 32.6) | Nothing new. Nernst's gas heat of 3,5 cal is an assumption of the memoir. |
| 34 | $h$ and $k$ (34.361), $N$ (34.421) | Cite. $\beta=h/k=4{,}86\cdot10^{-11}$ s K is the print of 1907. |
| 35 | Canonical law (35.61); spread of energy and heat capacity (35.121); six against five degrees (§35.3); Einstein's life (§35.7) | Cite. New: a weight that is not constant, applied to atoms. |
| 36 | §36.6: whole multiples. Mean energy (36.301); continuous energies give $kT$ (36.304); weights (36.307), (36.308); the theorem on uniqueness (36.309), (36.310) | Cite; prove none of these again. New: three oscillators for each atom, the derivative, the limits, the fit, and what heats can say about the weight. §36.6 hands this subject over by name. |
| 37 | The equal share for grains; the numbers $N_A$ | Pick-up in the chapter head only. |
| 39 | Brussels, 30 October to 3 November 1911; the reports of Nernst and Einstein; Planck's $h\nu/2$; the later lives of Nernst and Einstein | Nothing of the reports. In 38.4 say only that heats do not see a constant energy; do not name $h\nu/2$. Nernst's proposal to Solvay in one sentence, in 38.9. |
| Later | Debye 1912; Born and von Kármán; Planck, 16 December 1911 | One labeled sentence each, no proof, in 38.9. No other use. |

**Dependencies on finished text.** 12.5, 27, 29, 30, 32, 34, 35, 36.6. All are written. §37.10 is in work; the pick-up rests on `CH37-PLAN.md`. The assembly must compare the last paragraph of 37.10 with the head of Chapter 38.

## 4. Why nine sections

- The chapter has five arguments with different premises: the free constant and the postulate (38.2); gases (38.3); the heat of an oscillator (38.4); two mechanical estimates of a frequency (38.7); the loss of a sharp frequency (38.9).
- It has four measurements, each with four items (measurement equation, data, inference, uncertainty): Weber (38.1), ammonia (38.5), the calorimeter of 1909 and 1910 (38.6), liquid hydrogen (38.8).
- 38.2 and 38.3 are two sections because a reader must see which part is a postulate on condensed bodies and which part is estimated constants for gases. The tests of 1906 test both together.
- Weber has a section of its own. The material is complete (nine groups at low temperature, four pairs at high temperature), and Weber's own reading is the opposite of Einstein's.
- 38.6 and 38.8 are not joined: the first ends with the visit of March 1910, the second begins in February 1911 with a new cold bath and a new calibration.
- Nine keeps one digit for the section number. The build and check scripts of Chapter 36 then work with the chapter number changed.
- Expected lengths: 38.2, 38.4, 38.6 and 38.9 about 5,000 words; 38.1, 38.3, 38.5, 38.7 and 38.8 between 3,500 and 5,000. No text for length alone.

## 5. The nine sections

| Section | Equation tags | Note prefix | Script | File |
|---|---|---|---|---|
| 38.1 | (38.1)–(38.60) | 381-n | `ep381_diamond.py` | `ch38/ep381.md` |
| 38.2 | (38.61)–(38.120) | 382-n | `ep382_constant.py` | `ch38/ep382.md` |
| 38.3 | (38.121)–(38.180) | 383-n | `ep383_gases.py` | `ch38/ep383.md` |
| 38.4 | (38.181)–(38.240) | 384-n | `ep384_oscillator.py` | `ch38/ep384.md` |
| 38.5 | (38.241)–(38.300) | 385-n | `ep385_ammonia.py` | `ch38/ep385.md` |
| 38.6 | (38.301)–(38.360) | 386-n | `ep386_calorimeter.py` | `ch38/ep386.md` |
| 38.7 | (38.361)–(38.420) | 387-n | `ep387_frequency.py` | `ch38/ep387.md` |
| 38.8 | (38.421)–(38.480) | 388-n | `ep388_hydrogen.py` | `ch38/ep388.md` |
| 38.9 | (38.481)–(38.540) | 389-n | `ep389_theorem.py` | `ch38/ep389.md` |

Chapter head: notes 380-n. Scripts: `code/ch38/`.

**Rule for the numbers.** Eight tags are fixed: (38.61), (38.62), (38.121), (38.181), (38.301), (38.361), (38.362), (38.421). They are the first one or two numbered displays of their sections, so they cannot break the order. A section numbers its other displays in reading order. Another section cites such a display by section and words.

Short names: W75 = Weber, Ann. d. Phys. 154, 367–423 and 553–582. N06 = Nernst, Nachr. Göttingen 1906, 1–40. E07 = Einstein, Ann. d. Phys. (4) 22, 180–190; E07n = p. 800. E11a = Ann. 34, 170–174; E11n = p. 590. E11b = Ann. 35, 679–694. I, II = Sitzungsber. Berlin 1910, 247–261 and 262–282. III, V = Sitzungsber. Berlin 1911, 306–315 and 494–501. Eu09 = Eucken, Phys. Z. 10, 586–589. L10 = Lindemann, Phys. Z. 11, 609–612. FV = Nernst's lecture of 26 January 1911, Sitzungsber. 1911, 65–90. A11 = Nernst, Ann. 36, 395–439. D07 = Nernst with Jost and discussion, Z. Elektrochem. 13, 521–524. HR07, HR08 = Haber and Le Rossignol, Ber. 40, 2144–2154, and Z. Elektrochem. 14, 181–196. J08 = Jost, Z. Elektrochem. 14, 373–380.

### 38.1 Berlin and Hohenheim, 1872 to 1875. The heat of a diamond

**Question.** Does the atomic heat of carbon break the rule of Dulong and Petit, or does it reach the rule at a high temperature?

**Persons.** H. F. Weber (supporting; short life here, with the exit on 24 May 1912); Helmholtz, Rose, Rammelsberg, Tschermak (brief, by thanks in print). Not here: Weber as Einstein's teacher (one sentence in 38.4).

**Sources.** W75, pp. 367–368, 374–376, 390–404, 411–419, 575, 581–582 (page images); pp. 405–410, 414, 420–423 and the running text of 553–582 (machine text). REPORT 43.2, parts B.1 to B.8; REPORT 43.4, part 5.

**Content.** The exceptions and earlier values. The material: six diamonds, 3,562 g, lent from the university collection; three of them "offenbar nicht ganz homogen" and kept in the runs (p. 395). Bunsen's ice calorimeter. Nine groups from −79,7 to 282,0 degrees (pp. 397–399). The passage from heats per gram to a "true" heat (p. 400), with the inflection near 60 degrees. Platinum and a water calorimeter above 500 degrees (pp. 385–404). The second check, diamond against graphite (pp. 417–419). Weber's conclusion: 5,5, 5,5 and 5,8 for C, B and Si, and a "strenges Gesetz" (p. 575). Weber's hypothesis: a changeable atom (pp. 581–582). The road to 1906: the tables of Landolt and Börnstein, 1905, table 139a, p. 384.

**Proofs and premises.**
- *Measurement equation, low range.* $W=N/N_0$, $C_{0-T}=W/(GT)$. Premises: the ice stays at 0°; the drift of the thread is steady; the diamond has the bath temperature; the calibration number $N_0$ rests on calc-spar.
- *From a mean to a true heat.* With $h(T)=\int_0^T\gamma\,dT$: the difference quotient of $h$ equals $\gamma$ at some point of the interval (mean value theorem), and equals $\gamma$ at the **midpoint** exactly if $\gamma$ is linear there. Error for a smooth $\gamma$: $\gamma''(\xi)\,(\Delta T)^2/24$. Prove this. It is the reason why the label of the last interval matters.
- *High range.* $Q\,\delta t/G=C_{t-T}(T-t)$ for diamond, with $T$ from the platinum piece.

**Numbers.** All nine groups and the twelve final values. Scatter in repeated runs 0.27 to 2.4 percent. The slip: the interval 232,0 to 282,0 has the midpoint 257,0, not 247,0 (print, p. 400). 165,78/3,562 = 46,54 (print 46,57). Pairs at high temperature differ by 1.4 to 2.0 percent. Weber's own statement on p. 415: heats to 1/2 percent; an error of 1 percent in $W$ can change the rate by nearly 100 percent.

**Ends with.** October 1874, signed at Hohenheim; print 1875. The rule holds for hot carbon. Weber's paper gives no law that explains the fall in the cold.

**Do not claim.** That Weber was the first to see the change with temperature (Dewar and others: not examined). That Weber's law gives a finite or a zero heat at the absolute zero: the formula is not legible in the machine text. That the call to Zurich came before this work.

### 38.2 Göttingen, 23 December 1905. The constant that two laws leave free

**Question.** The heats of a reaction are known at every temperature. Is its chemical work then known?

**Persons.** Nernst (core; Berlin from April 1905; life to 1904 is in Chapter 30). Haber, Le Chatelier, Berthelot, Helmholtz (by citation in the memoir).

**Sources.** N06, pp. 1–8, 36–39 (page images). REPORT 43.1, parts 3, 4 and 5; REPORT 43.4, part 2. Silliman lectures, p. 56 (page image), for Richards.

**Content.** Berthelot's principle and its failure (p. 1). $A-U=T\,dA/dT$ and the sentence that $BT$ is free (p. 2). The memoir's own route to the constant (pp. 3–5). "Fundamentalhypothese" (p. 7) and (8), p. 5. What the memoir says of Le Chatelier 1888 and Haber 1905 (pp. 7–8). Condensed reactions: (46), p. 37. The closing sentence with "tangieren", and "die dringlichste Aufgabe" (p. 39).

**Proofs and premises.**
- Fixed tag (38.61): $A-U=T\,dA/dT$ with the general solution $A=-T\int U/T^2\,dT+BT$. Two proofs. (a) A cycle between $T$ and $T+dT$; say that the two legs that change the temperature are neglected to first order, and why. (b) Exact: $A=-\Delta F$, $U=-\Delta E$, (27.242). Premises: reversible paths at each $T$; constant volume.
- *The free constant.* $d(A/T)/dT=-U/T^2$. Two solutions differ by $BT$. With $U=U_0+aT+bT^2$: $A=U_0-aT\ln T-bT^2+BT$.
- Fixed tag (38.62), the postulate: $\lim dA/dT=\lim dU/dT$ for $T\to0$, for reactions between pure solid or liquid bodies.
- *What it gives, first with the series (the memoir).* $a\neq0$ makes $dA/dT$ diverge. So $a=0$, then $B=0$.
- *The same without the series (this book's step).* Let $D=A-U=TA'$. Then $D'=A'-U'$. Premises: $D\to0$ and $D'\to0$. The mean value theorem gives $A'=D/T\to0$. So $U'\to0$. The premise $D\to0$ holds if $A$ stays bounded near zero. So the equality of the two limits already makes both zero. Equation (8) does not print "= 0"; pp. 6-7 of the memoir draw both zeros from (8) and the series, in words ("Konvergenz ... zum Werte Null", p. 7; page images read 2026-12-22). The paper of February 1910 prints both as equations (38.6).
- *Counterexample 1.* Replace the free energy $F$ of one body by $F-kT$. Its energy and its heat do not change at any temperature. So no measurement of heat gives $B$.
- *Counterexample 2.* The atomic heat 1,5 cal for every solid at zero (N06, pp. 12, 22) obeys $a=0$ by Kopp's additivity. So the postulate does not force the single heats to vanish. The entropy of each single body then has no finite limit; only differences have one.
- *$A=U$ at zero is not the postulate.* It follows if $TA'\to0$, also with the term $aT\ln T$.
- *Condensed bodies.* $U=U_0+\beta_1T^2$ gives $A=U_0-\beta_1T^2$, and a transition point $T_0=\sqrt{U_0/\beta_1}$. The heat of transition alone gives the temperature.

**Numbers.** A worked case with sulphur from II, p. 281 ($1{,}57$ and $1{,}15\cdot10^{-5}$ per gram): $A=0$ at 369.5 K. Label the data as of 1910. The slip on p. 36 (a factor 2 in $c_0$).

**Ends with.** For solids and liquids the constant is zero. But most measured equilibria are equilibria of gases.

**Do not claim.** "Third law": the name is later. "Nernst predicted vanishing heats in 1906": A11, pp. 396 and 435, says in 1911 that this was suspected earlier; the memoir has 1,5 as provisional. That (8) says that the limits are zero. That the memoir proves (8).

### 38.3 Göttingen, December 1905. From heats to gas equilibria

**Question.** How does a rule for solid bodies reach a reaction between gases, and how good are the numbers?

**Persons.** Nernst; by citation v. Wartenberg, Haber, Kopp, van der Waals.

**Sources.** N06, pp. 3–6, 8–36, 40 (page images). REPORT 43.1, parts 4 and 5.4.

**Content.** The route: evaporate, react, condense (pp. 5–6). The constants $i$ of the vapor pressures. The vapor curves and Fig. 1 (pp. 8–22, 40). The estimates: 3,5 cal as "vorläufige Annahme" (p. 11); 1,5 cal (p. 12); Table 10 of "chemische Konstanten", "provisorische" (p. 22). Trouton's rule corrected, and $C=1{,}1\,a$ (pp. 19, 21). The approximate equation and its tests: water, carbon dioxide, nitric oxide, hydrogen chloride, ammonia, calc-spar (pp. 23–32).

**Proofs and premises.**
- Fixed tag (38.121), the approximate gas equation.
- *Why the constants add.* Vapor pressure of each body: $\ln p=-\lambda_0/RT+\dots+i$. The work of the condensed reaction by way of the gases, (9), p. 6. With (38.62): $J=\sum\nu i$. So the constant of a gas equilibrium is a sum of constants, one for each substance. Premises: (38.62) for the condensed reaction; ideal gases; vapor curves that can be continued to zero; heats as power series.
- *Direction of $K$.* The memoir's $K$ is the inverse of the modern one, and its $Q$ is heat given out. State this at the first display.
- *What is a rule.* 3,5, 1,5 and $C=1{,}1a$ are empirical. No proof exists, and none is claimed.

**Numbers.** Table of tests, calculated against observed: water 1473 and 1760 against 1480 and 1802 K; carbon dioxide 1369 and 1552 against 1300 and 1478 K; nitric oxide printed 1624 and 1898, recomputed 1526 and 1770, observed 1825 and 2205 K; hydrogen chloride cell 1,168 against 1,160 volt; ammonia printed 893, recomputed 871, against Haber 1293 K; calc-spar 1091 K. Slips: sign in (26); "2,302" (p. 11); a sign on p. 31.

**Ends with.** Page 28: 893 K against 1293 K for the same yield. One of the two is wrong, or both.

**Do not claim.** That the tests confirm the postulate alone: they test it together with the estimated constants. That Nernst measured ammonia before the memoir.

### 38.4 Bern, November 1906 to March 1907. The heat of an atom

**Question.** What is the heat of a solid if its atoms, like Planck's resonators, take only whole multiples of $h\nu$?

**Persons.** Einstein (core; life in §35.7; here the patent office at Bern in November 1906). Weber (one sentence: Einstein's teacher at Zurich, 1896 to 1900). Drude (by citation).

**Sources.** E07, pp. 180–190 (page images); E07n, p. 800. Landolt and Börnstein 1905, p. 384. REPORT 43.2, parts A.1 to A.4, B.7.

**Content.** The aim (p. 180). The weight $\omega(E)$ and the change of the assumption (pp. 182–183): in one sentence, with §36.6. The step that is new in 1907: "müssen wir erwarten, auch auf anderen Gebieten der Wärmetheorie Widersprüche ... zu finden" (p. 184). Atoms as sine oscillators with three degrees of freedom. The two difficulties: light elements, and Drude's movable electrons (p. 185). The formula and the figure (p. 186). The rule for 300 K: wavelengths below 4,8 µm do not count, above 48 µm they count in full (p. 187). The reservations of p. 188, with "ohne Zweifel unzulässig". The infrared table (p. 189). Diamond (p. 190). The correction of 3 March 1907.

**Proofs and premises.**
- Fixed tag (38.181): $C=3R\,g(\theta/T)$, $g(u)=u^2e^u/(e^u-1)^2$, $\theta=\beta\nu=h\nu/k$. From (36.301) by one derivative. Premises: canonical law with the weights (36.307); each atom is three independent oscillators; one frequency, which does not depend on the energy or on $T$; constant volume.
- *Limits.* $g(u)=1-u^2/12+\dots$ for small $u$. $g(u)\,e^u/u^2\to1$ for large $u$, so $C$ falls faster than every power of $T$. Prove that $g$ falls monotonically with $u$, since $g=\big(\tfrac{u/2}{\sinh(u/2)}\big)^2$.
- *The classical premise that fails.* For quadratic energies with a continuous weight (36.304) gives $3R$ at every temperature, for every frequency. So a falling heat contradicts at least one of: quadratic energy, independence, constant weight, canonical law. Weber's changeable atom rejects the first.
- *What heats say about whole multiples (this book's step).* A heat known at all $T$ fixes $U(T)$ up to a constant. With (36.309) and (36.310) the weight is then unique, up to a constant factor and a shift of all energies. The shift does not show in any heat. Twelve points with scatter between $T/\theta=0.17$ and 0.95 do not fix the weight: 38.8 fits diamond with another function.

**Numbers.** 11,0 µm gives $\theta=1325.5$ K. Exact inversion of 1,838 at 331,3 K gives 1314 K and 11.09 µm. Residuals: +0.213 at 222,4 K (0.55 against 0,762), rms 0.145; best single value 1293 K, rms 0.123. The point 520,0 belongs to 530 K: residual +0.080 becomes +0.023. Misprint 9,6638 for 0,6638. The table of p. 188 recomputed (S and P: 45.2 against 42).

**Ends with.** March 1907: diamond absorbs at 11 µm, or has no infrared frequency that optics can show. The formula stands. No heat below 222 K is in the paper.

**Do not claim.** "1300 K" as printed. That Einstein knew whose pupil supplied the numbers (nothing in the paper). That the paper distinguishes $C_p$ and $C_v$. That Einstein measured. That the fit is exact at the cold end: it is 28 percent low there.

### 38.5 Berlin, Karlsruhe and Hamburg, autumn 1906 to July 1908. Ammonia

**Question.** How much ammonia stands in equilibrium with nitrogen and hydrogen at 1000 degrees, and what does the number say about the theorem?

**Persons.** Haber (supporting; short life here with the exit in 1934), Nernst, Le Rossignol, Jost, van Oordt, Jellinek (brief).

**Sources.** Haber and van Oordt 1905 (in part), D07, HR07 (in part), HR08 (in part), J08: machine text. Haber, *Thermodynamics of Technical Gas-Reactions*, 1908, pp. 84, 202, 204, and Silliman lectures, p. 93: page images. Johnson 2022: secondary. REPORT 43.1, part 4b; REPORT 43.4, part 7.

**Content.** The value of 1905: a choice between 0,52 and 1,3, "und wir wählten 1,2" (times $10^{-2}$ volume percent). Nernst's letter of autumn 1906, attested by Haber (1908 book, p. 202, page image). New measurements on both sides: Jost under 50 to 70 atmospheres; Haber and Le Rossignol at 1 atmosphere. Hamburg, 9 to 12 May 1907. The measurement at 30 atmospheres, issued 10 April 1908. Jost's reply, 10 July 1908. What each side conceded.

**Proofs and premises.**
- *Measurement equation.* Yield $x$ (small), pressure $P$, mixture 1 : 3: $K_p=x/(0.325\,P)$ from the law of mass action, with $K_p=p_{\rm NH_3}/(p_{\rm N_2}^{1/2}p_{\rm H_2}^{3/2})$ as in HR07; the memoir's $K$ belongs to 2 NH₃ and is inverse. So a pressure of 30 atmospheres multiplies the yield by 30. Premises: ideal gases; $x\ll1$; equilibrium.
- *Why two sides.* A run from the elements gives a lower bound, a run from ammonia gives an upper bound. Equality of the two shows equilibrium. Premise: the catalyst does not move the equilibrium.
- *What the test tests.* (38.121) with constant $Q'$ and estimated constants. Not (38.62) alone. The heat $Q$ and the 3,5 enter with it.

**Numbers.** Table at 1000 degrees, volume percent at 1 atmosphere: equation of 1906: 0.00069 (this book's); Jost 1907: 0,0032; Haber and Le Rossignol 1907: 0,0048; Haber and van Oordt at 1020 degrees: 0,012. Ratios: 0,0048/0,0032 = 1.5; 0,012/0,0048 = 2.5. Temperature for $x=1{,}2\cdot10^{-4}$: 871, 1023 (Jost's fit) and about 1068 K, against 1293 K in 1905. Haber's "about 200°" for the remaining difference.

**Ends with.** July 1908: 0,0032 against 0,0048. The equation of 1906 lies below both. Better heats are needed, also at low temperature.

**Do not claim.** Which side reached equilibrium: it stays open. "Humiliation": a word of historians, and disputed (Johnson). That the theorem predicted the right yield. That Haber's process followed from the theorem. A quotation in German from D07, HR07, HR08 or J08 before the page image is read (decision 2).

### 38.6 Berlin and Zurich, July 1909 to March 1910. The sample is the calorimeter

**Question.** How does one measure the heat of a body at one temperature, near −210 degrees?

**Persons.** Nernst; Eucken, Koref (supporting; short lives here); Lindemann, Pollitzer, Magnus (brief). Einstein in the last part.

**Sources.** Eu09, p. 586 (page image; 587–588 machine text); I and II (page images); A11, pp. 395–398 (page images); FV, pp. 74, 79 (page images). Letter of Einstein to Laub, 16 March 1910: Eckert and Pricha, Phys. Bl. 40 (1984), note [27] (open printing, machine text). REPORT 43.3, papers I and II; REPORT 43.4, part 7.

**Content.** The motive, in two documents with their dates: II, p. 276 (February 1910), "eine relativ scharfe Prüfung des von mir aufgestellten Wärmetheorems"; A11, p. 395 (1911), "Doch war dies nicht der spezielle Anlaß". The copper calorimeter (I) gives means over an interval; Koref's envelope (p. 249). Eucken's method (Eu09, p. 586; II, p. 262). The apparatus (pp. 263–265). The lead run (pp. 266–267). The tables (pp. 268–275). Page 276, word for word: "qualitativ im Einklang", and the first "= 0" for both limits. Tests of the theorem (pp. 277–281). The visit: before 16 March 1910; the letter to Laub; no document states a purpose.

**Proofs and premises.**
- Fixed tag (38.301), the measurement equation. Premises: all electric energy heats the sample, the vessel and the wire; the leak is steady and is extrapolated to the middle of the heating; the wire has the temperature of the sample; the resistance curve is known.
- *Mean against true heat.* The same lemma as in 38.1 (cite it): the error of a step $\Delta T$ is $C''(\Delta T)^2/24$. So a short step gives a true heat. A drop from 0 to −77 degrees does not.
- *What II, p. 276, argues.* Vanishing heats give $\lim dU/dT=0$: this follows. For $dA/dT$ the paper argues that atoms at rest cannot change the forces: this is a physical argument with an unstated premise, not a proof. Use counterexample 1 of 38.2.
- *Tests.* $U=U_0+\beta_1T^2$, $A=U_0-\beta_1T^2$ for salts with water of crystallization and for sulphur.

**Numbers.** The run: 10,853 to 11,260 ohm in 240 s; 13,13 cal; 12,99 after the leads; rise 1,195°; atomic heat of lead 5,61 at −212 degrees. Silver 3,72 at −209. Stated accuracy "1 Prozent"; silver at −190 degrees has 4,31 (p. 273) and 4,40 (p. 274). Tests: 4487 against 4247; 486 against 518; 1555 against 1496 cal.

**Ends with.** March 1910: Nernst "der eben bei mir war" (letter to Laub). Einstein writes "glänzend"; the paper of February wrote "qualitativ".

**Do not claim.** That Nernst began in order to test Einstein. That the visit had this purpose, or that Rubens came too (secondary, and the letter does not say it). The letter to Schuster by a day: "March 1910" only. Any text marked "HOLD: archive copy". Mix no value of 1910 with a value of 1911.

### 38.7 Berlin, Göttingen and Zurich, June 1910 to January 1911. A frequency without heat

**Question.** The formula has one free number, the frequency. Can another property of the body give it?

**Persons.** Lindemann (supporting; short life here), Einstein, Zangger, Sutherland, Madelung (brief).

**Sources.** L10, pp. 610–612 (page images; 609 machine text); III, pp. 310–311; E11a, pp. 170–174, and E11n, p. 590 (page images); Sutherland, Phil. Mag. (6) 20, 657–660; Madelung, Phys. Z. 11, 898, 903–905 (page images). REPORT 43.2, parts C and F; REPORT 43.3, Lindemann.

**Content.** Lindemann's picture: at the melting point the atoms swing so far that they touch (p. 610). The constant 2,06, later 2,12, later 2,80 ($10^{12}$). Zangger points out Sutherland's paper. Einstein's cubic model with 26 neighbours. Silver: 73 against 90 µm, "wahrhaft überraschend" (p. 174). The note of January 1911: Madelung was first with this relation.

**Proofs and premises.**
- Fixed tag (38.361): $\lambda=1{,}08\cdot10^3M^{1/3}\rho^{1/6}\kappa^{1/2}$ cm. Derivation (pp. 171–173): 26 neighbours on a sphere, spring $a$ to each, $\sum\cos^2=26/3$; the work of a uniform compression in two ways gives $\kappa=\tfrac{18}{26}\,v/(ad^2N)$; eliminate $a$ and $d$. Premises: monatomic cubic lattice; only neighbours act, all at one distance; central forces; the neighbours stay at rest; no polymerization.
- Fixed tag (38.362): $\nu=\text{const}\,\sqrt{T_s/(MV^{2/3})}$. Premises: at $T_s$ the amplitude is a fixed part of the spacing, the same for all bodies; energy $3RT_s$ per gram-atom for the oscillation, higher powers of $\theta/T_s$ dropped.
- *Dimensions.* With $m$, $d$, $\kappa$ alone $\nu=C\sqrt{d/(m\kappa)}$ is forced; the model gives $C$. (E11b, §3, takes this up: leave it to 38.9.)

**Numbers.** Prefactor 1.075 (print 1,08). Silver: 73 µm from Grüneisen's 0,92; 90 µm from 162 K; ratio 1.23. Table I of III: iodine 1.25 by the formula, print 1,4. Sutherland's calculated wavelengths are 8.00 times the measured ones, as the paper itself says (p. 659).

**Ends with.** 30 January 1911: two mechanical roads give the frequency within about 25 percent for silver. The next question is the formula itself.

**Do not claim.** That Sutherland found agreement. A priority beyond Einstein's note. "Doctoral student" for Lindemann as a fact of a document of the time: later sources only. That the melting rule is derived from mechanics.

### 38.8 Berlin, February to April 1911. Liquid hydrogen and a second term

**Question.** Does the heat fall as the exponential formula says?

**Persons.** Nernst, Lindemann; Pollitzer, Wiener, Lilienfeld, the jeweler Marcus (brief, by thanks in print).

**Sources.** III and V (page images); FV, pp. 84, 86 (page images); A11, pp. 411, 418, 424–427 (page images). REPORT 43.3, papers III and V and the parts "Fall toward zero" and "The formula".

**Content.** Hydrogen from Leipzig and from small home-built apparatus (III, pp. 306–307). The thermometer: lead and platinum curves (pp. 311–313). "eine glänzende Bestätigung der Quantentheorie" and, on the same pages, the slower fall (pp. 309–310). The story of the copper spiral (FV, p. 86). April 1911: "durch Probieren gefundene Formel" (V, p. 496). 22 g of diamonds from the court jeweler Marcus (p. 497). The optical frequencies for KCl and NaCl (pp. 498–499). Half quanta for the potential energy (p. 500).

**Proofs and premises.**
- Fixed tag (38.421): $C=\tfrac32R\,[\,g(\theta/T)+g(\theta/2T)\,]$. It is the derivative of the energy on p. 500. Premises of the authors: kinetic and potential energy each have half of the heat; potential energy comes in quanta $h\nu/2$. They say that this does not follow from mechanics.
- *An inconsistency to show (this book's step).* For one harmonic oscillator the mean kinetic and the mean potential energy are equal over each period, at every energy. (38.421) makes them unequal at low $T$. So it is no result of the mechanics of an oscillator.
- *Exponential against measured fall.* Local power $p=d\ln C/d\ln T$. For copper between 33,4 and 23,5 K the data give 2.5; the formula with 240 gives 6.6. Two points give no law.
- *$C_p$ and $C_v$.* $C_p-C_v=9\alpha^2VT/\kappa$ per gram-atom (A11, p. 425), from (27.242) with a mixed derivative. Give the proof. Size for copper: about 0.12 cal at 273 K and 0.014 at 88 K. The tables of V are not corrected.

**Numbers.** Copper: 3,31/3,38, 0,234/0,538, 0,023/0,223 (calculated/observed). Two terms with 320: rms 0.041 cal; best single term 233, rms 0.169. Diamond 1940: 0,00 at 42 and 30 K. KCl at 26,9 K: print 0,70, formula 0.95, observed 0,76. NaCl at 83,4 K: print 3,61, formula 3.55. How far one term, set at the middle of the curve, fails at the coldest point: copper 8.5, aluminum 3.9, KCl 2.9, NaCl 2.1, silver 1.34, lead 1.07 times. Lead is a weak case.

**Ends with.** 4 May 1911, the paper is issued. On the same day the *Annalen* receive a paper from Prague.

**Do not claim.** That V is the first print of (38.421): V, p. 500, cites Z. Elektrochem. 17, 268, not opened. "No derivation": the authors offer an assumption. That the two frequencies are real (A11, p. 427, leaves it open for compounds). That $T\to0$ was measured: the coldest runs are near 16 to 23 K.

### 38.9 Prague and Berlin, May to August 1911. What the heats prove

**Question.** Why does one frequency fail, and does the fall to zero prove the heat theorem?

**Persons.** Einstein (Prague from 1911), Nernst; Eucken (thermal conductivity, by citation).

**Sources.** E11b, pp. 679–694 (page images); A11, pp. 395–396, 406–411, 424–427, 435–436, 439 (page images). Planck, 16 December 1911, Ber. 45, 5 (machine text), as later knowledge. REPORT 43.2, part D; REPORT 43.3, Annalen; REPORT 43.1, parts 5.5 to 5.8.

**Content.** The proof sheet that Nernst sent (p. 685). The neighbours move: an atom exchanges its own energy in half a period (pp. 681–683). The two-term formula read as half of the time $\nu$, half $\nu/2$ (p. 686). A distribution of frequencies (p. 694). Heat conduction, which neither mechanics nor quanta explain (pp. 690–694). August 1911: the numbers of 1910 are "etwas zu hoch" (p. 411). Page 435: the first part of the theorem is "eine experimentelle Tatsache"; the second part gains a "hohen Grad von Wahrscheinlichkeit".

**Proofs and premises.**
- *No sharp frequency.* Energy gain in half a period: $\sqrt{\langle\Delta^2\rangle}=\sqrt{\tfrac18\sum\cos^2\varphi_n}\;\pi a\langle A^2\rangle$; energy $\tfrac12\sum\cos^2\varphi_n\,a\langle A^2\rangle$. With the print's $\sum=10$ the ratio is 0.70. Premises: phases random and independent; same mean amplitude; sine motion over half a period. Einstein says that the last premise then fails.
- *A distribution (p. 694).* $C=3R\int_0^\infty g(\nu_0x\beta/T)\,\varphi(x)\,dx$, with $\varphi\ge0$ and total 1. The two-term formula is $\varphi$ at $x=1$ and $x=\tfrac12$, half each. *This book's step:* if $\varphi(x)\sim cx^{s}$ near zero with $s>-1$, then $C$ falls as $T^{s+1}$, not as an exponential. Prove it by the substitution $y=\nu_0x\beta/T$ and dominated convergence. One later sentence: Debye 1912 has $s=2$ and the third power.
- *What the heats prove.* From $C\to0$ for each body: $dU/dT\to0$. This is (6), p. 435. From this the equality (7) does not follow: $A=U_0+BT$. If $\int_0C/T\,dT$ converges, the entropy difference has a finite limit, and (38.62) says that this limit is zero. State the three statements side by side: (i) two laws; (ii) vanishing heats; (iii) the postulate. (i) and (ii) do not give (iii). (i) and (iii) do not give (ii) for single bodies. Counterexamples 1 and 2 of 38.2.
- *Quantum theory and (7).* Nernst writes that (6) and (7) follow from quantum theory, with three citations (p. 435, note 2). None was opened: write "Nernst asserts". This book's step for one case: for oscillators with the weights (36.307) the entropy goes to zero with $T$, since one state remains. Premise: each state counts once.

**Numbers.** Ratio 0.70; with $\sum=26/3$ of the cubic block 0.75. $N^{1/3}=8.9\cdot10^7$ for $7\cdot10^{23}$, print 1,9. Copper: 5,7 from compressibility, 6,6 and 5,0 ($10^{12}$) from heat. KCl: $0{,}0007\,\alpha$ against 0,016. The lead run with a new calibration: rise 1,219°, atomic heat 5,50 instead of 5,61; silver 3,63 instead of 3,72.

**Ends with.** August 1911: the formula with half quanta is "der allein brauchbare" at present (A11, p. 425), and Einstein asks for a new molecular mechanics (E11b, p. 694). Radiation and heats ask for the same thing. In the autumn both go to Brussels.

**Do not claim.** That the theorem is proved by the heats. That Einstein accepts half quanta. Any content of the Brussels reports. "Third law". That Debye's formula was known. That (7) was "a fact" for Nernst.

## 6. Dependencies and the order of writing

| Section | Needs | Reason |
|---|---|---|
| 38.1 | – | |
| 38.2 | – | cites 27, 29, 30 |
| 38.3 | 38.2 | (38.61), (38.62) |
| 38.4 | 38.1 (data only) | the twelve points are also in E07, p. 190 |
| 38.5 | 38.3 | (38.121), the numbers 893 and 871 |
| 38.6 | 38.1, 38.2 | the lemma on means; counterexample 1 |
| 38.7 | 38.4 | (38.181) |
| 38.8 | 38.4, 38.6 | (38.181), (38.301) |
| 38.9 | 38.2, 38.7, 38.8 | (38.62), (38.361), (38.362), (38.421) |

With the fixed tags, the writers can work in parallel: **wave 1:** 38.1, 38.2, 38.4, 38.6. **Wave 2:** 38.3, 38.7, 38.8. **Wave 3:** 38.5, 38.9. If five writers are free, 38.7 can join wave 1. In wave 1, 38.6 cites the lemma of 38.1 and the counterexample of 38.2 by section and words. 38.9 last: it closes the chapter.

## 7. Ties

| Tie | Kind | Document | Access | Section |
|---|---|---|---|---|
| Weber with Helmholtz; stones lent by Rose, Rammelsberg, Tschermak | assistant; loan | W75, p. 376 | page image | 38.1 |
| Weber and Einstein | teaching, 1896 to 1900 | Chapter 35 (finished) | finished text | 38.4 |
| Nernst writes to Haber, autumn 1906 | letter, attested by the receiver | Haber 1908, p. 202, note; HR07 | page image; machine text | 38.5 |
| Nernst and Haber at Hamburg, May 1907 | dispute in person | D07 | machine text | 38.5 |
| Jost and Jellinek with Nernst | work in one laboratory | D07; J08; Silliman, p. 93 | machine text; page image | 38.5 |
| Nernst prompts Eucken | suggestion, help | Eu09, pp. 586, 589; II, p. 262 | page images | 38.6 |
| Nernst and Koref | teacher; joint paper | Koref's thesis, p. 30; I, pp. 249, 253 | page images | 38.6 |
| Nernst visits Einstein, March 1910 | visit | Einstein to Laub, 16 March 1910 (Eckert and Pricha 1984) | machine text of an open printing | 38.6 |
| Nernst and Lindemann | joint papers, direction | I; V; FV, p. 84; L10, p. 612 | page images | 38.7, 38.8 |
| Zangger tells Einstein of Sutherland's paper | information | E11a, p. 170 | page image | 38.7 |
| Pollitzer, private assistant | joint work, thanks | II, p. 262; III, p. 315; A11, p. 439 | page images | 38.6, 38.8 |
| Wiener and Lilienfeld supply hydrogen | supply | III, p. 306 | page image | 38.8 |
| Marcus lends diamonds | loan | V, p. 497; A11, p. 418 | page images | 38.8 |
| Nernst sends Einstein a proof sheet | exchange of papers | E11b, p. 685 | page image | 38.9 |

**Judgements in print, no contact shown by them:** Nernst on Einstein (II, p. 276; V, p. 495; A11, pp. 423–424); Einstein on Lindemann's formula (E11b, p. 689); Haber on Nernst's hypothesis (1908 book). **Use of work:** Einstein uses Weber's numbers through Landolt and Börnstein; Einstein uses Grüneisen; Nernst uses Rubens and Hollnagel.

**HOLD: archive copy** (plan no text on these): Einstein to Marić, 16 February 1898 and 27 March 1901; the note of the Princeton edition on Lausanne; the day 17 March 1910 for the letter to Schuster.

**No tie found:** Einstein and Haber before 1911; Weber and Nernst; Einstein and Lindemann before Brussels.

## 8. Images

Rules: `PIPELINE.md` W1b. Public domain by the death of the maker; no Gallica files; no CC licences; no US-only status.

| For | Image | Source | State |
|---|---|---|---|
| 38.1 | W75, pp. 398 and 400 (tables) | `sim_annalen-der-physik_1875_154_3`, leaf = p − 321 | usable (Weber died 1912) |
| 38.2 | N06, pp. 1, 5, 39 | GDZ, leaf = p + 6 | usable (Nernst died 1941) |
| 38.3 | N06, p. 40 (nine vapor curves), p. 28 (ammonia) | same | usable |
| 38.2 or head | Nernst, Perscheid 1906 | already in `ch30/img` | cite Chapter 30; do not repeat |
| 38.4 | E07, pp. 186 (curve with the ringed points), 190 (table) | `sim_annalen-der-physik_1907_22_1`, leaf = p + 9 | usable |
| 38.5 | Haber 1908, p. 202 or 204 | `thermodynamicsof00haberich`, leaf = p + 22 | check the death year of the translator Lamb first |
| 38.6 | Eu09, p. 586, Fig. 1; II, p. 276 | leaf = p − 569; `sitzungsberichte1910deut`, leaf = p + 42 | usable (Eucken died 1950) |
| 38.6 | A11, p. 398, Figs. 1 to 3 (calorimeter) | `sim_annalen-der-physik_1911_36_12`, leaf = p − 205 | usable (Nernst alone) |
| 38.6 | Koref's thesis: title leaf, curriculum vitae | `IA41533914_0137` | author died 1969: treat as text, do not show before the rule is checked |
| 38.7 | E11a, p. 173; E11n, p. 590 | leaf = p + 11; `..._1911_34_3`, leaf 217 | usable |
| 38.8 | III, p. 308 (measured curves against Einstein's) | `sitzungsberichte1911deut`, leaf = p + 30 | usable (Nernst alone) |
| 38.8 | FV, p. 82, Fig. 2 | same item, leaf = p + 16 | usable |
| 38.9 | E11b, p. 686 or 694; A11, p. 435 | `..._1911_35_9`, leaf = p − 613; leaf = p − 205 | usable |
| 38.9 | Einstein, studio portrait, Langhans 1912 | IAS Princeton, Public Domain Mark | usable; date is one year after the chapter: say so |
| 38.9 | Nernst, painting by Liebermann, 1912 | Commons | the photograph of the painting must be checked |

**Not cleared:** I, p. 248 (co-authors Lindemann, died 1957, and Koref, died 1969); V and L10 (Lindemann); portraits of Weber (Zipfel, death year not known), Haber, Eucken, Debye.

**To look for (task `ch38-images`, section 13).** Berlin: the institute in the Bunsenstrasse, university, streets of about 1905 to 1910; Göttingen; Hohenheim castle; Karlsruhe; Hamburg 1907; Zurich and Prague about 1910; family pictures of the persons; portraits of Haber, Lindemann, Eucken, Weber; a diamond collection; an ice calorimeter of Bunsen.

**Figures by scripts (this book's).** 38.1: heat per gram and difference quotients, with the wrong label. 38.2: $A$ and $U$ for three values of $B$. 38.4: the curve, the twelve points and the corrected point. 38.5: four curves of the yield. 38.8: copper, one term and two terms, logarithmic scale. 38.9: a share of slow vibrations against one frequency.

## 9. What must not be claimed

1. That the memoir of 1906 says "= 0", or that heats vanish. By year: 1906, equality of two limits in (8), both zeros in words on pp. 6-7 by the series, and 1,5 cal; February 1910, both limits "= 0" (II, p. 276); 1911, (6) = 0 as a fact and (7) as an equality (A11, p. 435).
2. That vanishing heats prove the theorem, or that the theorem makes single heats vanish.
3. That $A=U$ at zero is the theorem.
4. That Nernst measured in order to test Einstein, or went to Zurich for this purpose.
5. "1300 K" as a print of 1907.
6. That Einstein's formula agreed with the measurements of 1911 at the lowest temperatures, or that lead shows the failure well.
7. That the two-term formula has no argument, or that it has a proof. That its first print is known.
8. Values of 1910 and 1911 in one series. Lead: 5,61 (1910) and 5,50 (1911) are one run.
9. Who reached equilibrium in ammonia. "Humiliation" as a fact.
10. That Sutherland's numbers agreed; a priority for Einstein over Madelung.
11. Lindemann as "doctoral student" without the words "later sources".
12. Text of a letter with the mark HOLD.
13. "Not opened" as "missing". For a source that nobody here read, write nothing about its content.
14. Brussels, $h\nu/2$, Debye, Planck's zero entropy as knowledge of the persons before October 1911.

## 10. Worked exercises (one for each section)

1. (38.1) Prove the error term $\gamma''(\xi)(\Delta T)^2/24$. Apply it to Weber's interval from 99,8 to 180,2 degrees.
2. (38.2) Two solutions of $A-U=T\,dA/dT$ agree at one temperature. Show that they agree at all. How many measurements of $A$ replace the postulate?
3. (38.3) Compute the temperature at which the printed equation for ammonia gives $x=1{,}2\cdot10^{-4}$. Compare 893.
4. (38.4) Show that $g$ falls with $u$. Find $\theta$ from Weber's point at 262,4 K, and compare it with 1325 K.
5. (38.5) Find the yield at 30 atmospheres and 1000 degrees from $K_p$ at 1 atmosphere, first with $x\ll1$, then without this premise.
6. (38.6) Compute the atomic heat of lead from the printed run with the rises 1,195° and 1,219°. Which part of the change comes from the thermometer?
7. (38.7) Derive $\kappa=\tfrac{18}{26}v/(ad^2N)$. Replace 26 neighbours by 6, and find the change of the factor 1,08.
8. (38.8) Show that $\int_0^\infty C\,dT/T$ is infinite for (38.181), and that the entropy difference of two solids with $\theta_1,\theta_2$ tends to $3R\ln(\theta_2/\theta_1)$ at high $T$.
9. (38.9) Let $\varphi(x)=3x^2$ for $0<x<1$. Show that $C/T^3$ has a finite limit. Then give free energies of two bodies with $C\to0$ that violate (38.62).

## 11. Comparison with the page images (S6c)

Text of the reports was compared with the scans at eight places. All agree.

| Page | Compared | Result |
|---|---|---|
| N06, p. 5 | (8), $\lim dA/dT=\lim dQ/dT$; no "= 0" | agrees |
| N06, p. 28 | 893, 1293, $x=1{,}2\cdot10^{-4}$, 0,325, 2625, 1,75, 1,3 | agrees |
| W75, p. 400 | nine values, divisors, label 247,0, rate 0,000716 | agrees |
| E07, p. 190 | twelve rows; "9,6638"; 11,0 µ; $4{,}86\cdot10^{-11}$; 9 November 1906 | agrees |
| II, p. 276 | "qualitativ im Einklang"; both limits "= 0" | agrees |
| V, p. 498 | diamond table; KCl at 26,9 K: 0,76 and 0,70 | agrees |
| A11, p. 395 | "Doch war dies nicht der spezielle Anlaß" | agrees |
| A11, p. 435 | (6), (7), "experimentelle Tatsache", "hohen Grad von Wahrscheinlichkeit", note 2 | agrees |

No page image exists for D07, HR07, HR08, J08 and the letter to Laub: these stay machine text.

## 12. Contradictions settled before the copy

| Report | Was | Now | Reason |
|---|---|---|---|
| Theorem, flag 2, 4, 5.3 | both zeros follow only with the power series | they follow without it if $A$ and $U$ also meet at zero | proof in 38.2 |
| Heats, G.7 | another wording of the postulate | same as the theorem report | N06, p. 5 |
| Lives, 7 | letter to Laub from an archive copy; "Voraussagungen" | open printing of 1984, "Voraussagen" | rule on letters |
| Lives, 7 | two letters to Marić, the note on Lausanne, 17 March 1910 | marked "HOLD: archive copy" | rule on letters |
| Lives against cold measurements | visit as the start of the test | the paper of 17 February 1910 came first | II, p. 276 |
| Lives, 5 and 6 | Weber's work of 1875 placed at Zurich | Berlin 1872 to 1873, Hohenheim, signed October 1874 | W75, pp. 376, 582 |
| Cold measurements | Lindemann as doctoral student: not confirmed | later sources only, in both reports | lives report |
| Cold measurements | figures of paper I as candidates | not cleared | death years 1957 and 1969 |
| Theorem, T16 | Jost's reply not read | read (L38-T21) | J08 |

Old rows of step 5 with errors are listed in the introduction of PART 43. With Chapters 30, 32 and 34 to 37 no contradiction in a number was found. The letters $U$, $W$, $\beta$ and $K$ have other meanings there; the frame settles this.

## 13. Gaps and decisions for the lead

**Gaps.**
- Not opened: Z. Elektrochem. 17, 265–275 (Nernst) and 817–827 (Nernst and Lindemann); Magnus and Lindemann 1910; Lindemann's and Eucken's theses; Rubens and Hollnagel; Haber and van Oordt's first note; Nernst, J. Chim. Phys. 8, 234 (1910), cited in A11; Nernst's Paris lecture of 1 April 1910; Jüttner 1911; Sackur, Ann. 34, 455; Planck's *Thermodynamik*, 3rd ed.
- Machine text only: the four papers of the ammonia dispute; the letter to Laub; parts of W75, FV and A11.
- Weber's formula for the heat with four constants (part 2) is not legible in the machine text; it needs one page image.
- No document of 1905 to 1911 found for Lindemann's doctorate. No private event of Nernst's life in these years found.

**Decisions.**
1. *Nine sections.* Recommendation: nine. If eight are wanted, join 38.7 to 38.9; the section then has two subjects.
2. *The ammonia quotations.* The words of Hamburg are known from machine text only. Recommendation: a small task `ch38-ammonia`: a person or an agent with a browser opens the pages of Z. Elektrochem. 13, 521–524, and 14, 181–196 and 373–380. Without it, 38.5 gives numbers and paraphrase, and quotes only Haber's book of 1908 (page image). The writing of 38.5 is in wave 3, so the task does not delay the others.
3. *First print of the two-term formula.* The same task can open Z. Elektrochem. 17, 265–275 and 817–827 (HathiTrust `njp.32101043122645`, full view; it refused a script). Without it, the sentence "first print not settled" stays.
4. *Images.* Recommendation: one task `ch38-images` (sonnet or haiku) for the list in section 8, beside wave 1.
5. *Letters on hold.* The plan needs none of them. If the user allows the archive copies, 38.4 gains one sentence on Weber as a teacher, and 38.6 gains the road to Lausanne.
6. *Question of the entry.* Recommendation: keep the line in CHAPTER-LIST.md as the short question, and use the question of section 1 in the chapter head. The line is not changed.
7. *Debye.* The entry has Debye as a brief person. Recommendation: one later sentence in 38.9 and no life here.
