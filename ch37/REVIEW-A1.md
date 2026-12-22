STATUS: COMPLETE

# Chapter 37, review A1 (proof and numbers): head, §§37.1 to 37.4, Problems 37.1 to 37.4: 6 blocking, 14 non-blocking

**Verdict: 6 blocking items, 14 non-blocking items.** The displayed equations of §§37.1 to 37.4 and of the four solutions agree with independent derivation. The blocking items are two proof gaps (A1, A6), one false sufficient condition (A3), and three false statements (A2, A4, A5).

## 1. Scope

Text reviewed: `ch37/chapter37.md` head, §§37.1 to 37.4, Problems and Solutions, symbol tables of these sections. The reader text of §§37.1 to 37.4 differs from `ep371.md` to `ep374.md` only in links and figures. §37.9 was read in `ep379.md` for the points that §37.3 defers to it: the factor 1, the corrected heat (37.490), the cancellation of the shape dependence (37.497). Scripts `ep371` to `ep374` and `solutions.py` print PASS. My scripts: `~/AppData/Local/Temp/claude/s/ch37/rev-a1/` (`n.py`, `n2.py`, `f.py`); they do not import `code/ch37/`. Page images opened: *Annalen* 17, pp. 552, 553, 554; *Annalen* 19, pp. 306, 373, 377, 378, 379, 380. My numbers for §§37.1, 37.2, 37.4 and Solution 37.4 are in `n2.py`; they agree with the text.

Each item gives the line in the section file and the line in `chapter37.md`.

## 2. The points to decide

1. **Osmotic pressure from the phase integral.** Correct. The description of the gap agrees with pp. 552 and 553: the print states that J does not depend on V* and argues only the independence of position.
2. **Balance, drag, uniqueness, sliding sphere.** (37.5), (37.6), (37.8), (37.9) and (37.11) are correct. The decay conditions of the lemma suffice. The drag of the sliding sphere needs uniqueness, which is missing (A6).
3. **§37.2.** The moment calculation, the fourth moment of the lattice, the 67 steps, the replacement proof with its bound and the rare-jump numbers 0.243 and 0.135 are correct. The D of the walk equals the D of Fick's law on the stated premise. One wording item (B2).
4. **§37.3.** (37.121) to (37.125), (37.131), (37.132), (37.134), (37.136), (37.137) and the numbers are correct. The mean strain is proved for a central sphere only (A1). The corrected heat 2ηδ²(V+Φ/2) and the print's 2ηδ²(V−Φ) are confirmed. X=N a³ and Y=N a are correct; 4.15 and 4.11 recompute.
5. **§37.4.** (37.183), (37.186) to (37.189), (37.190), (37.192), (37.193), (37.196), (37.197) and the rotation numbers are correct. The print gives P as a radius (p. 379), as the text says.

6. **Decay conditions.** (37.8) has u falling as 1/r, its derivatives and p as 1/r², which meets the lemma of §37.1. In §37.3 both surface terms fall as 1/L³.
7. **The factor 1.** The print's 10A in place of 5(A+B) gives the print's X_n and the heat V−Φ. The right lines give (37.488) to (37.490) and V+Φ/2. Of the 5/2, 1/2 comes from the heat and 2 from the mean strain.
8. **Which mean.** The volume mean over liquid and spheres, taken as the surface integral (37.130).
9. **Infinite sums and limits.** (37.134) and its values 1.33, 0.37 and 0.037 are correct; (37.497) cancels the dependence on the shape. The order of the limits is not stated in §37.3 (A1).
10. **The two premises on time in §37.4.** "Short against the change of the force" is used in part 5 (first order in t, Taylor expansion of F). "Long against the time in which a velocity is forgotten" is not used in the balance of part 5; it is what makes the step independent of the past, and parts 9 and 10 show this. No item.

## 3. Blocking items

### A1. The mean strain of the mixture is proved only for a sphere at the center (§37.3)

`ep373.md:131–143`; `chapter37.md:694–706`.

The proof takes one sphere "at the center of a ball". "Adding the spheres as before" then gives (37.133) for spheres at all places in the ball. The flux of an off-center sphere is not shown. It is the same (checked by quadrature at three centers), so the result holds, but the step needs a proof. §37.9 part 5 uses (37.133) too. The order of the limits is also not stated.

Replacement. Insert after the sentence with (37.132) and ∎:

> *A sphere anywhere in the ball gives the same.* Let its center be at $\mathbf c$, with the whole sphere inside the ball, and measure $r$ from that center. With $E_{kl}=E_k\delta_{kl}$, the two parts of the disturbance can be written as derivatives:
> $$\frac{x_iM}{r^5}=\frac13\sum_{kl}E_{kl}\,\partial_i\partial_k\partial_l\,r-\frac23\,E_i\,\partial_i\frac1r,$$
> and the terms in $a^5$ together are $-\tfrac12a^5\,\partial_i(M/r^5)$, with $M/r^5=\tfrac13\sum E_{kl}\,\partial_k\partial_l(1/r)$. A derivative by $x$ is minus a derivative by $\mathbf c$. So the flux through the surface of the ball is a derivative, by $\mathbf c$, of the two integrals over the ball $\int|\mathbf x-\mathbf c|\,dV=\pi(R^4+\tfrac23R^2c^2-\tfrac1{15}c^4)$ and $\int dV/|\mathbf x-\mathbf c|=2\pi(R^2-c^2/3)$. The terms in $a^5$ need fourth derivatives of the second integral, which vanish. The term $x_iM/r^5$ gives fourth derivatives of the first and second derivatives of the second, both constant. Their sum is $\tfrac{8\pi}{15}E_i$ for every $\mathbf c$, so the flux is again $-\Phi E_i$. ∎

> The heat follows too: (37.497) of §37.9 holds for a surface of any shape around the sphere, at distances large against $a$, and with this mean strain gives $W=2\eta\,\delta^2(V+\tfrac12\Phi)$ for a sphere away from the center.

Then replace "Adding the spheres as before gives, to first order in $\varphi$," with: "Add the spheres of the ball as before. The ball is taken large against the distance between spheres, so that the spheres cut by its surface can be left out; then terms of order $\varphi^2$ are dropped. This gives"

### A2. The bound water does not rest on the factor 1 alone (§37.3)

`ep373.md:172`; `chapter37.md:735`.

"The picture of bound water rests on the factor 1." With c = 5/2 the volume is 0,98 cm³ (§37.9), still above the 0,61 cm³ of solid sugar. What rests on the factor 1 is the amount, about three times the volume of the sugar.

Replacement:

> The amount of this water rests on the factor 1. With the factor $\tfrac52$ the volume falls from 2,45 to 0,98 cm³, which is still more than the 0,61 cm³ of solid sugar; §37.9 returns to it.

### A3. The sufficient condition for a constant A is false as stated (§37.4)

`ep374.md:64`; `chapter37.md:868`.

"A sufficient condition is that the energy does not change when α is shifted and the other variables are carried along." The counterexample of the next sentence satisfies it: move the grain and all molecules by s along the line from the fixed point to the grain. The energy does not change, r rises by s, and A grows as r². The missing condition is that the map keeps the volume in the space of the variables (§37.1 uses "Jacobian 1").

Replacement:

> A sufficient condition is that a map of the state variables raises $\alpha$ by any chosen amount, keeps the volume element $d^np$ and leaves the energy unchanged. The shift of a grain together with all the molecules is such a map for the coordinate $x$ of the grain in a liquid without gravity and without walls; a rotation is one for the angle of a sphere turning about a fixed diameter. The condition can fail. If $\alpha$ is the distance $r$ of the grain from a fixed point, the radial shift leaves the energy unchanged but does not keep the volume, and $A(r)$ grows as $r^2$, the area of the sphere of radius $r$; then the factor must stay.

Replace the old text from "A sufficient condition" to "and the factor must stay." Keep the last sentence on (24.138).

### A4. The height law was not in print in December 1905 (§37.4)

`ep374.md:96`; `chapter37.md:905`.

"A law of this form for grains in a liquid thus stands in print in December 1905." The paper is signed December 1905 and received 19 December; the volume is of 1906 (note 374-1). The same issue of volume 19 (the scan of notes 373-2 and 374-1) holds the supplement signed "Bern, Januar 1906" on p. 306 (page image opened), so the issue was printed in 1906 at the earliest. `ch37/BRIEF.md` line 51 has the words "In print in December 1905 (p. 376)" among the traps; that is the source of the error.

Replacement:

> A law of this form for grains in a liquid thus stands in a paper signed in December 1905 and printed in 1906.

### A5. The order of the terms left out is wrong (§37.4)

`ep374.md:139`; `chapter37.md:948`.

"The terms left out are of order ⟨|Δ|³⟩." In n₂ − n₃ the terms with F″ cancel. The first term left out is −F‴(α₀)⟨Δ⁴⟩/24. The drift count n₁ is also cut, at the first order in t.

Replacement for "The terms left out are of order $\langle|\Delta|^3\rangle$.":

> In $n_2-n_3$ the terms with $F''$ cancel, so the first term left out is $-F'''(\alpha_0)\,\langle\Delta^4\rangle/24$, if that mean is finite. The count $n_1$ is also cut, at the first order in $t$.

### A6. Problem 37.1 does not show that the drag is 4πηaU (§37.1, Solution 37.1)

`END-MATTER.md:182`; `chapter37.md:2793`. §37.1 says "Problem 37.1, at the end of the chapter, proves the limit" (`ep371.md:235`; `chapter37.md:316`).

§37.1 states that a solution gives the drag only if it is the only one. The lemma needs the same velocity on the sphere. The sliding conditions are different, and the solution does not prove uniqueness.

Replacement. Insert in part (a) after "which has no part along the surface.":

> It is the only solution. Let $\mathbf w$ and $q$ be the difference of two solutions that falls off as in the lemma of §37.1. On $r=a$, $\mathbf w\cdot\mathbf n=0$, and the force per area of the difference is along $\mathbf n$, so $w_is_{ij}n_j=0$. The identity of the lemma then gives $e_{ij}=0$, so $\mathbf w=\mathbf c+\boldsymbol\Omega\times\mathbf x$. Since $\mathbf w$ goes to zero far away, $\mathbf c=0$ and $\boldsymbol\Omega=0$, and then $q=0$.

## 4. Non-blocking items

**B1.** `ep374.md:33` and `:100`; `chapter37.md:837` and `:909`. The premises (i) to (iv) of (37.181) omit that A is constant. Part 5 uses it in "proportional to e^(−Φ/kT)", and part 6 too. Add to premise (i): "and every value of $\alpha$ has the same weight $A$ (part 2)".

**B2.** `ep372.md:159`; `chapter37.md:498`. The replacement proof does not justify the two expansions; it proves their result. Replace "and the two expansions of the original are justified under the condition on the third moment" with "and the result of the two expansions of the original holds under the condition on the third moment".

**B3.** `ep373.md:160`; `chapter37.md:723`. (a) "the correction along the axis almost vanishes" stands beside 0.37 for λ = 10. Replace the sentence with "As $\lambda$ grows or falls further, the correction along the axis goes to zero." (b) "the heat (37.127) to (37.128) is a surface integral" cites the wrong equation as if right. Replace with "the heat is a surface integral".

**B4.** `ep371.md:135`; `chapter37.md:191`. "Where K is not zero, dn/dx is not zero" needs n > 0, which is not stated. Replace with "The number $n$ is positive, so by (37.5) $dn/dx$ is not zero where $K$ is not zero, and $D=kT/\Gamma$."

**B5.** `END-MATTER.md:184`; `chapter37.md:2795`. Solution 37.2(d) shows that −1/2 ≤ q ≤ 1/2 is necessary, not that every value occurs. Add: "Every value between occurs: $\Delta_i=\epsilon_i+\theta\epsilon_{i-1}$, with independent $\epsilon_i$ of mean zero, gives $q=\theta/(1+\theta^2)$, which runs from $-\tfrac12$ to $\tfrac12$ as $\theta$ runs from $-1$ to 1."

**B6.** `END-MATTER.md:186`; `chapter37.md:2797`. With the data of the problem (T = 282.5 K) the results are N = 2.11·10²³ (c = 1) and 3.34·10²³ (c = 5/2). The printed 2.12 and 3.35 come from X and Y rounded before the last step. Replace "2.12" with "2.11" and "3.35" with "3.34"; change `code/ch37/ep373_sugar.py` in the same way (its line shows "3.3433e+23 (text 3.35e+23)").

**B7.** `CH37-FRAME.md:25`; `chapter37.md:19`. "van 't Hoff's law ΠV=RT for one mole of dissolved substance (29.361)". The display (29.361) is written for one kilogram-molecule; §29.7 says there that Π later stands for the osmotic pressure too. Replace "for one mole of dissolved substance (29.361)" with "for a dissolved substance, (29.361), written there for one kilogram-molecule".

**B8.** `CH37-FRAME.md:15`; `chapter37.md:9`. "a grain has the same mean kinetic energy as a molecule": only the energy of translation. Replace with "the same mean kinetic energy of translation as a molecule".

**B9.** `ep374.md:257`; `chapter37.md:1076`. "The two together need the canonical law and a friction coefficient." The second also needs premises (ii) to (iv). Replace with "They need the canonical law, a friction coefficient, and, for the distance moved, a drift and a thermal step that add, over times that are neither too short nor too long."

**B10.** `ep372.md:185`; `chapter37.md:539`. The value 0.88 µm needs the temperature. Replace "with $N_A=6\cdot10^{23}$ and $\eta=0.011$" with "with $N_A=6\cdot10^{23}$, $T=290$ K and $\eta=0.011$".

**B11.** `END-MATTER.md:5–20` and the §37.3 table; `chapter37.md:2616–2632`. Sutherland's speed V (§37.1 part 9) shares a letter with the total volume and is not listed. Add "$V$ (speed of the molecule)" to the row of Sutherland's letters. In §37.3 the disturbance $\mathbf u'$ is not listed.

**B12.** `CH37-FRAME.md:15`; `chapter37.md:9`. "the same volume of the *Annalen*" has no antecedent. Replace with "to the same author, to the volume of the *Annalen* that holds the paper on light quanta".

**B13.** `ep374.md:96`; `chapter37.md:905`. "a grain of 5 µm lies on the bottom": say "a grain of 5 µm radius".

**B14.** The rise of Y (§37.3). `ep373.md:222`; `chapter37.md:790`.

Y = RT/6πηD. From April to January the factors are: temperature 1.032 (282.65 to 291.65 K), viscosity of water 1.286 (0.0135 to 0.0105), diffusion coefficient 1.164 (0.384 to 0.33). The viscosity factor is the largest of the three. Y itself does not depend on the temperature (Y = N_A a), so the whole rise of 1.54 is the disagreement of the two diffusion data at one temperature; the sentence is imprecise, not false, because it does not say this: Graham's 0,384, carried to 18.5° with D proportional to T/η, would be 0.51, against Thovert's 0,33.

Replacement for the sentence "$Y$ rose from 2.08 to 3.20 ... by a factor 1.9.":

> $Y$ rose from 2.08 to 3.20 (in units of $10^{16}$), and by (37.137) that raises $N_A$ by a factor 1.9. Three changes enter $Y=RT/6\pi\eta D$: the temperature (a factor 1.032), the viscosity of water (1.286) and the diffusion coefficient (1.164). The first two belong to the higher temperature of the new measurement. Graham's 0,384, carried from 9,5° to 18,5° with $D$ proportional to $T/\eta$, would be 0.51, against Thovert's 0,33.

## 5. Not checked

Sutherland's two papers and formula (37.11) against the page. The Landolt-Börnstein tables and the three interpolations. The Bern printing of the thesis. *Annalen* 19, pp. 289 to 305, 371, 372, 374 to 376, 381, and *Annalen* 17, pp. 549 to 551, 555 to 560: quotations and printed numbers on these pages (reviewer B's part). The statements on later hydrodynamics (Oseen size of the correction). §37.9 beyond the lines that §37.3 defers to it.
