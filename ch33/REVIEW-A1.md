STATUS: COMPLETE

# Chapter 33 review A1, head and §§33.1 to 33.5 with Problems 33.1 to 33.5: 2 blocking, 13 non-blocking

**Verdict: 2 blocking items, 13 non-blocking items.** The displayed equations of §§33.1 to 33.5 agree with an independent derivation, with the premises the text states, except at the two blocking places. The modern proof of §33.1 does not show that the intensity is the same at all angles with the wall (A1). Wien's model in §33.5 uses a third assumption that the text does not state (A2).

## 1. Scope

Text reviewed: `ch33/chapter33.md` head, §§33.1 to 33.5, Problems and Solutions 33.1 to 33.5, and their rows in the symbol tables. Chapter file: 2,603 lines, SHA-256 `310183f5632a32d8f226d96aef3b54a511be73bb7da19e361e335d735554494a`. My script is `~/AppData/Local/Temp/claude/s/ch33/rev-a1/c.py`; it does not import `code/ch33/`. I read lines of `code/ch33/ep332_stefan.py` only to trace item N5 (the temperature of the calorimeter).

Numbers recomputed and confirmed: the sphere values (0.990, 0.917, 0.00112, 0.497); the Stefan table, its sums, 4.6 and 4.2 percent, 248 °C, the two lists of quotients of Dulong and Petit, the quotients by fourth powers of de la Provostaye and Desains, 177, 173, 4.01, 4.53, 3.62, 2.84, 0.981, 0.40, 0.87, 1.12, 0.45, 5586°, 10147°; Bartoli's 0.844 mg, 0.000025 and 0.000032 mg, 8.3·10³ and 5.9·10³; ā, the pressure at 300 K, 1.42·10⁵ K; the smooth-box spread 0.18, the one-dimensional counts 35, 347, 3466 and their ratios; 1/2, 1/16, 1/32; 8.7 percent, 2.17, 14586, 2891, 4818, 26.5 and 64.7 percent, T^4.56, the inflexions.

Not checked: page images, quotations, historical statements, the source data of the tables (Draper's slope 4.39, Paschen's Tables V and VI, the fits), the misprint claims on pages of 1879 and 1896, the 4000-ray numbers of §33.4 (a rough estimate gives spreads 0.059 and 0.019 against 0.052 and 0.016) and the 4, 0.5 and 0.05 percent of the balance equation.

Each item gives the line in `chapter33.md` and in the section file.

## 2. The five points to decide

1. **Kirchhoff, seven premises.** All seven are used. (i), (ii), (iv), (v) carry (33.14). (iii) carries the filter and the circular case. (vi) and (vii) carry (33.16). Premise (iii) needs one more device, plane mirrors (A1). The wording of (iv) needs a repair (N1). The empty mirror box is correct: it has steady states that the temperature does not fix.
2. **Hole in a sphere.** Keep the calculation in §33.1. It is needed there for premise (iv) and for §16 of the paper of 1860. §33.6 should cite it (N3).
3. **u/3 and the fourth power.** Correct. The pressure uses isotropy (premise 3), which rests on §33.1 (A1). The work term p dV is reversible by premise 5. The constant of integration goes to ā; the entropy constant S₀ is set to zero by a stated convention; the term CT appears when premise 4 is dropped. All three are handled correctly.
4. **Displacement law.** Proved: (33.192) exactly, at every speed and angle; (33.195) for an isotropic spectrum as v/c goes to 0; blackness after the slow change, from the premises on the speck (§33.4, subsection 9). Assumed: the momentum E/c, the walls that restore isotropy (independent directions are a sufficient model), and the speck. One premise of subsection 9 is used and not listed (N10).
5. **Wien 1896.** The dropped factor gives exponent 13/2 with T^(−3/2); I confirm (33.249), its maximum c₂/6.5 and its T⁴ total. The maxima c₂/5 and c₂/3 are correct. One assumption of the model is missing (A2).

## 3. Blocking items

### A1. The rotation argument does not give isotropy (§33.1, subsection 4)

`chapter33.md:206`; `ep331.md:144`.

The window is a hole in the walls of both cavities. When the reference cavity is turned and joined again, the new window must again lie in the common plane. The wall normal at the window is then the window normal. A rotation therefore changes the azimuth of a direction about the normal and the place on the reference cavity. It does not change the angle θ with the normal. An intensity that depends on θ, measured from the local wall normal, meets (33.14) for every pair of cavities and every rotation. So (33.15) does not follow, and with it (33.17) and the isotropy used in (33.121).

Replacement in premise (iii) (`chapter33.md:188`; `ep331.md:126`): after "a retarding plate that changes one polarization into another without loss" add

> , and plane mirrors that reflect everything

Replacement for the text from "Now choose a fixed reference cavity as cavity 2." to "and gives the equality of the two. Therefore":

> The two windows need not face each other directly. Let plane mirrors carry the channel from a window of area $\delta A_1$, at any place in the wall of cavity 1, to a window of area $\delta A_2$, at any place in the wall of cavity 2. Let $\theta_1$ and $\theta_2$ be the angles of the channel with the two wall normals, and choose the areas so that $\delta A_1\cos\theta_1=\delta A_2\cos\theta_2$. A plane mirror changes neither the cross-section of a pencil nor its solid angle. So (33.13) holds with $\delta A_1\cos\theta_1$ in place of $\delta A\cos\theta$, and the second law gives $I_1(\nu,\Omega_1,\varepsilon_1)=I_2(\nu,\Omega_2,\varepsilon_2)$, where $\Omega_1$ is the direction of the pencil that leaves cavity 1 and $\Omega_2$ is the direction of the pencil that enters cavity 2. The retarding plate turns any polarization $\varepsilon_1$, linear or circular, into any chosen $\varepsilon_2$. Take cavity 2 as a fixed reference cavity with one window, one direction and one polarization. The right side is then one number for each $\nu$ and $T$, while cavity 1, the place of its window, the direction and the polarization are free. Therefore

In the sentence after (33.15), "and it includes the circular case that the print left out" stays.

### A2. A third assumption of Wien's model is missing (§33.5)

`chapter33.md:999` (`ep335.md:89`); `chapter33.md:963` (`ep335.md:53`).

The text says that the form (33.244) "rests on H1, H2 and Maxwell's law". H1, H2 and Maxwell's law count what the molecules emit. By (33.1) the black intensity is not the emission E_ν but E_ν/A_ν. The count of emission gives the shape of the black spectrum only if the gas absorbs the same fraction at all wavelengths and temperatures. The sentence on gases that "absorb, to some degree, at all wavelengths" does not give this.

Replacement in subsection 5 for "It rests on H1, H2 and Maxwell's law without the factor that depends on the temperature.":

> It rests on H1, H2, Maxwell's law without the factor that depends on the temperature, and one more assumption: the spectrum of the cavity has the shape of the spectrum that the molecules emit. By (33.1) the black intensity is $E_\nu/A_\nu$, so the assumption holds if the gas absorbs the same fraction at all wavelengths and temperatures. This remark is this book's.

In the next sentence but one, replace "A doubt about H1 or H2 passes to the formula" by "A doubt about H1, H2 or this assumption passes to the formula".

## 4. Non-blocking items

### N1. "then" in premise (iv) does not follow (§33.1)

`chapter33.md:189`; `ep331.md:127`. An absorbing patch does not by itself fix the steady state. In a mirror sphere with a small absorbing patch, rays in planes that miss the patch are never absorbed. Replacement:

> (iv) At each frequency the walls absorb in such a way that the temperature of the walls fixes the steady state, and the intensity depends continuously on that temperature.

### N2. "A wall that absorbs a tenth" holds for one hole size (§33.1, subsection 5)

`chapter33.md:244`; `ep331.md:182`. Replace "A wall that absorbs a tenth of what strikes it gives a hole that absorbs more than nine tenths." by "With this hole, a wall that absorbs a tenth of what strikes it gives a hole that absorbs more than nine tenths."

### N3. The sphere is calculated twice and asked a third time (§33.1, §33.6, Problem 33.1)

`chapter33.md:1081–1095`; `ep336.md:19–33`. §33.6 derives (33.19) again with the letters a and f. Replacement for premises and derivation in §33.6 (renumber after it):

> Take the sphere of §33.1, with a flat opening in place of the cap, and let $a>0$ be the absorbed fraction of the diffusely reflecting wall and $f$ the area of the cap over the area of the whole sphere. By (33.19) the opening absorbs the fraction $\alpha_{\rm eff}=a/[a+f(1-a)]$ of the light that enters. By Kirchhoff's law (§33.1) it sends out, at each wavelength, the same fraction of black radiation. So it falls short of a black surface by

followed by the display (33.302) and the numbers 0.11 and 8.3 percent. Problem 33.1 (a) and (b) have their answers in §33.1. This does no harm in a worked exercise.

### N4. The two sun temperatures of the old law do not follow from H₀ = 0.87 (§33.2, subsection 7)

`chapter33.md:444`; `ep332.md:144`. With H₀ = 0.87, a = 1.0077 and 84888, the old law gives 1497° and 1797°, not 1461° and 1761°. The printed pair follows from a constant near 1.146. Replacement for "The old law had given 1461° and 1761° for the same two assumptions.":

> Computations with the old law had given 1461° and 1761° for the same two assumptions. They used another constant of the law than the 0·87 of subsection 6, which would give 1497° and 1797°.

(The source of 1461° was not opened by me.)

### N5. Ericsson: two data are missing (§33.2, subsection 5)

`chapter33.md:415`; `ep332.md:120`. The numbers 805 and 3.16 hold for surroundings near 15 °C: with 0 °C one gets 891 and 3.22. The script of the section uses 15 °C. The reading 6.5 at 200° appears only inside (33.69). Replacements: "The fourth power gives 805 and the old law 177000" by "With the surroundings at 15 °C, the fourth power gives 805 and the old law 177000"; and "To find its size $x$ at 100°," by "The reading at 200° is 6·5. To find the size $x$ of this part at 100°,". Check p. 422 for the 15 °C before the repair; if the page does not state it, write "this book takes 15 °C".

### N6. The second table of quotients has no units and no definition of its first column (§33.2)

`chapter33.md:376–390`; `ep332.md:86–100`. In the table of de la Provostaye and Desains, t is the temperature of the thermometer, while the first column of the table before it is the excess. After "The speeds are per second." add:

> Here $t$ is the temperature of the thermometer and the excess is $\delta=t-14{\cdot}7$. The quotients by fourth powers are in units of $10^{-15}$, those by $a^{\delta}-1$ in units of $10^{-5}$.

For the list "1329, 1363, …" add "in units of $10^{-13}$".

### N7. Three small points in §33.3, subsection 3

(a) `chapter33.md:498`; `ep333.md:41`. The order of the four surfaces is not said. "B shrinks until the space between B and C is very small" needs B outside C. Replace "one inside the other: A, then B, then C, then D" by "one inside the other, from the outside inward: A, then B, then C, then D".

(b) `chapter33.md:516`; `ep333.md:59`. "With ψ = 4φ/(cJ) … the relation above becomes f = t∫ψ dt/t²". The relation above, (33.124), has π. Replace "the relation above becomes" by "and with 4 in place of π in (33.124), that relation becomes".

(c) `chapter33.md:522`; `ep333.md:65`. "f=4φ/(3c), or f=ψ/3 in units of work": with f in units of work it is f = 4φ/(3cJ) = ψ/3. Replace by "it is $f=4\varphi/(3cJ)=\psi/3$".

### N8. A letter in the symbol table of §33.3 is not used

`chapter33.md:2171`. Delete "$W$," from the row of U, V, S, S₀. §33.3 has no W.

### N9. The account of Wien's cycle omits one step (§33.4, subsection 3)

`chapter33.md:752`; `ep334.md:83`. The return stroke of B gives back the work only if space 2 has again the density of D when B starts back. This needs the order: C goes back with its shutter open, and D keeps space 3 at its density. If C goes back closed, or if space 3 has no source, the density is different. After "The pressure $u/3$ does not depend on the spectrum." add:

> Let $C$ go back with its shutter open. This costs no work, because the pressures on its two sides are equal, and $D$ keeps both spaces at its density.

### N10. Subsection 9 of §33.4 uses a premise that it does not list

`chapter33.md:856–858`; `ep334.md:182–184`. "The radiation stays in equilibrium with the speck" is assumed, and black radiation of one energy and volume is one state only because u = āT⁴ rises with T. Add to the premises, before the last one:

> a mirror that moves slowly with the speck inside leaves the radiation black at each moment;

and after "one definite state (33.1)" write "(33.1), (33.121)".

### N11. Whose guess (§33.4, Situation)

`chapter33.md:668`; `ep334.md:9`. §33.3 gives the conjecture to Lecher among others, as Boltzmann reports it, and refutes it by (33.139), not by spectra. Replace "Boltzmann's own guess that each kind of ray keeps a fixed share of the total does not hold (§33.3):" by "The conjecture that Boltzmann took up in 1884, that each kind of ray keeps a fixed share of the total, does not hold (§33.3); and".

### N12. Two sentences of §33.5 say more or less than the proof

(a) `chapter33.md:1044`; `ep335.md:129`. Paschen asks for a proof that Wien's hypothesis is the one that yields the formula. Subsection 4 goes from the exponential form to the formula. It does not go back to the hypothesis. Replace "That last demand is met in part by the proof of subsection 4 and missed by the observation of subsection 5." by "The proofs of this section do not meet that last demand."

(b) `chapter33.md:1036`; `ep335.md:121`. "that the fall toward long waves be slower than a constant times λ⁻⁵" is not a clear condition, and the limit C/λ⁵ does not show it. From (33.181) and the rule that curves do not cross, the condition is that λ⁵ times the density does not fall when λ grows. Replace the two clauses by: "that the product $\lambda^5\varphi_\lambda$ does not fall as $\lambda$ grows, and finds it met: the product is $C\,e^{-c/\lambda\vartheta}$, which rises." Check p. 159 of the paper of 1894 for its wording (not opened by me).

### N13. Unit of the displacement constant in the chapter head

`chapter33.md:31–32`. A = λ_mT uses the absolute temperature. "μ·°C" leads a reader to use degrees Celsius. Replace "μ·°C" by "μ·degree (absolute)" for A, and "μ·°C or cm·°C" by "μ·degree or cm·degree (absolute)" for c₂.

## 5. Problems 33.1 to 33.5

Each problem gives the data that its solution uses, and each solution is complete. The numbers agree with my calculation.
