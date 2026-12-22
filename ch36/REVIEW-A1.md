STATUS: COMPLETE

# Chapter 36 review A1, head and §§36.1 to 36.4 with Problems 36.1 to 36.4: 3 blocking, 13 non-blocking

**Verdict: 3 blocking items, 13 non-blocking items.** The numbers that I recomputed agree with the text, and the results of (36.1), (36.61), (36.121) to (36.129) and (36.181) to (36.193) agree with my derivation. The blocking items are a premise in the model of §36.1 that the radiation force cannot satisfy (B1), a wrong step in the completeness proof of §36.2 (B2), and a caption that gives eight lattice points one vibration instead of two (B3).

## 1. Scope

Text reviewed: `ch36/chapter36.md` lines 1 to 1020 (head, §§36.1 to 36.4), Problems and Solutions 36.1 to 36.4, the §§36.1 to 36.4 rows of the end symbol tables, and the captions of Figs. 36.1 to 36.21 in this range. The body of §§36.1 to 36.4 is identical line for line to `ep361.md` to `ep364.md`; the chapter adds figures only. The head is identical to the head in the frame.

My script: `~/AppData/Local/Temp/claude/s/ch36/rev-a1/n1.py`. It imports nothing from `code/ch36/`. Cited displays opened: (28.423), (33.241), (33.421), (33.422), (33.430), (33.433), (34.2), (34.241), (34.242), (34.252), (34.301), (34.361), (34.429), (35.61), and (36.362), (36.363), (36.365). I also searched the chapter and the rows of the four symbol tables for UK spellings, for some working names (frame, agent, ledger, OCR, script, EVIDENCE, PLAN) and for symbols that do not occur.

Not checked: page images, quotations, dates, historians' claims, printed source values; the SVG figures themselves (I read only their captions and descriptions); the other rules on working names; the gas law footnote of p. 142; the statement on Weyl.

Each item gives the line in the section file and the line in `chapter36.md`.

## 2. The points to decide

1. **36.1, premises and the gas.** Premises (i) to (v) suffice for (36.1). The model of part 6 does not derive the mean kT from the gas: it fixes D_g from (36.2), which is premise (ii), and the text says so. Inside the model a stationary radiation forces U_f = kT and U = kT; (36.10) and (36.11) are correct. Premise (d) needs repair (B1).
2. **36.1, numbers.** The infinite total is correct. The exponent of α is a misprint: −56 gives N = 6.17·10^22, −57 gives 6.17·10^23, and 8πh/c^3 = 6.10·10^-57. Also confirmed: 5.1·10^16 per second, 2.71 erg, 5.72·10^-5 erg, ratio 47 320, hν/kT = 97, wavelength 0.24 cm at 1 percent.
3. **36.2.** Both bounds of (36.69) are correct for R ≥ √3. A triple with one zero carries one vibration, with two zeros none, with none two. The factor 8 is the count over all signs. The counts 26, 1027, 130 751 and the ratio 0.99989 are confirmed. Equal shares from the canonical law for a finite set of modes is correct.
4. **36.3, slow exchange.** Analyticity in a strip gives the bound (36.123) for each σ' < σ. By Fourier inversion an exponential bound at all high frequencies needs analyticity, so "without it the result fails" is correct. The absence of jumps and corners is not sufficient (N8). The result is for one prescribed force on an oscillator at rest; the text infers no rate from it. (36.127) to (36.129) and the two orders of limits are correct.
5. **36.4.** (36.181) follows in Wien's range. The proof of (36.187) with a monotone φ is correct. The converse for independent points is correct. Parts 8 and 9 agree: the exact count with Z = 10^6, n = Z and half the volume gives 0.62256, and part 9 gives 0.62256 from Planck's law. The table, 0.62, 0.55, 3/11, 0.99928, 1.65, 3kT and 2.70 kT are confirmed. Independent points and independent parts are kept apart correctly: part 5 takes independent positions as its own premise (and says that the absence of forces does not prove it); part 8 takes independent groups of vibrations, and its quanta are not independent points (3/11 against 1/4 for two quanta). Only the limit of small mean number joins the two.
6. **Problems.** Solutions 36.1 to 36.4 are complete, and each problem gives the data that its solution uses.

## 3. Blocking items

### B1. Premise (d) of the model cannot hold for the radiation force (§36.1)

`ep361.md:139`; `chapter36.md:200`.

Premise (d) says that both forces have correlations confined to times short against 1/ω, with ∫C ds = 2D. The integral of a correlation over all times is the spectrum of the force at frequency zero. The spectrum of the radiation field vanishes there. For the very result of the section, u ∝ ν², it gives ∫C ds = 0, so D_r = 0, which contradicts D_r = mγ_r U_f > 0. The gas force also fails the premise as written if a collision is long against 1/ω (§36.3 gives ωτ = 377 for visible light). The conclusion stays correct under the premise that is needed: weak damping, and each spectrum nearly constant over the narrow band that the resonator answers to.

Replace premise (d), from "(d) The two forces" to "limit of zero correlation time.", by:

> (d) The two forces are stationary, have mean zero and are independent of each other. The damping is weak, $\gamma_g+\gamma_r\ll\omega$, so that the resonator answers only to a narrow band of frequencies around $\omega$, and over that band the spectrum of each force and its friction are taken as constant. In the model each force is therefore replaced by one with the correlation $\langle F(t)F(t-s)\rangle=C(s)$, even in $s$ and confined to times short against $1/\omega$ and $1/(\gamma_g+\gamma_r)$, with $\int_{-\infty}^\infty C\,ds=2D_g$ and $2D_r$. Here $D_g$ and $D_r$ give the strength of the true forces near $\omega$. The true radiation field is not such a force at all frequencies, since its spectrum vanishes at frequency zero. All results below hold to leading order in $(\gamma_g+\gamma_r)/\omega$.

With this premise the equal means of kinetic and potential energy hold in the model only. In part 3 (`ep361.md:59`; `chapter36.md:115`) replace "Part 6 proves the same equality for a vibration that is hit and damped." by:

> Part 6 proves the same equality in a model of a vibration that is hit and weakly damped.

### B2. The divergence equation is projected on the wrong products (§36.2)

`ep362.md:116`; `chapter36.md:422`.

The text projects the wave equation and ∇·E = 0 "on these products", which are the products cos sin sin of (36.65). The constraint k·a = 0 does not follow from that projection. It follows from the projection of ∇·E = 0 on sin k1x sin k2y sin k3z.

Replace the sentences from "Project the wave equation" to "The same holds for the other two components." by:

> Project each component of the wave equation $\ddot{\mathbf E}=c^2\nabla^2\mathbf E$ on its products, and the equation $\nabla\cdot\mathbf E=0$ on the products $\sin k_1x\,\sin k_2y\,\sin k_3z$. The boundary terms vanish. For $E_x$ in the wave equation: on the faces $y=0,\ell$ and $z=0,\ell$ both $E_x$ and the product are zero; on the faces $x=0,\ell$ the derivative of the product along $x$ is zero, and the fields $E_y$ and $E_z$ are zero everywhere, so that $\nabla\cdot\mathbf E=0$ gives $\partial E_x/\partial x=0$ there. The same holds for the other two components. In the divergence equation the product of sines is zero on all six faces.

### B3. The caption gives eight points one vibration (§36.2, Fig. 36.8)

`ch36/FIGURES.md:10`; `chapter36.md:380`.

"Changing the signs of the three numbers gives eight points and one standing vibration of the cube". A point with three nonzero numbers carries two vibrations (part 5), and a mode is one standing vibration (head). A reader would count a factor 16 where the factor is 8.

Replacement caption:

> Modern reconstruction. Changing the signs of the three numbers gives eight points and one standing-wave pattern of the cube, which has two directions of polarization; only one octant of the lattice counts.

The same loose wording stands in part 5 (`ep362.md:118`; `chapter36.md:424`), where "two polarizations" precedes it. Replace "A triple and its mirror images are one standing wave." by:

> A triple and its mirror images give the same standing waves.

## 4. Non-blocking items

### N1. A premise is missing in "one of the premises is therefore false" (§36.1)

`ep361.md:26`; `chapter36.md:82`. An infinite total is not by itself a contradiction of (i) to (v). Replace "One of the premises is therefore false, if the calculation is right." by:

> If a cavity at a temperature above zero holds a finite energy, one of the premises is therefore false, if the calculation is right.

### N2. A fixed number of resonators conflicts with premise (i) (§36.1)

`ep361.md:119`; `chapter36.md:175`. Resonators at every frequency up to a growing ν_m cannot be a fixed number. Replace "and it holds if the number of resonators is fixed" by:

> and it holds, for example, if the number of resonators grows more slowly than $\nu_m^3$

### N3. "Each mode may have two polarizations" (§36.2)

`ep362.md:28`; `chapter36.md:319`. A mode is defined as one vibration, and part 5 proves the count. Replace the sentence by:

> Two directions of polarization are counted as two modes; part 5 proves how many modes each triple of whole numbers carries.

### N4. "k·a = 0 holds by itself" (§36.2)

`ep362.md:118`; `chapter36.md:424`. The numbers a2 and a3 do not enter u; what holds by itself is the zero divergence. Replace "and $\mathbf k\cdot\mathbf a=0$ holds by itself: one vibration" by:

> and the divergence vanishes by itself, because $\sin k_1x=0$: one vibration

### N5. (36.69) has no stated range (§36.2)

`ep362.md:141`; `chapter36.md:447`. Replace "Together," before the display by:

> Together, for $R\ge\sqrt3$,

### N6. (36.363) is not Lorentz's formula (§36.2)

`ep362.md:171`; `chapter36.md:477`. §36.7 gives (36.363) as this book's computation and says that the passage to the limit is not proved. Replace "Lorentz took it in 1908 as a limit; this is (36.363) in §36.7." by:

> Lorentz stated in 1908 what the limit gives, without proving the passage to it; §36.7 computes it in (36.363).

### N7. M depends on σ' (§36.3)

`ep363.md:38`; `chapter36.md:562`. For the pulse F0/(1+t²/τ²), M grows without bound as σ' tends to τ. Replace "is a finite number $M$" by:

> is a finite number $M(\sigma')$, which may grow without bound as $\sigma'$ approaches $\sigma$

and write $M(\sigma')$ for $M$ in (36.123).

### N8. No jumps and no corners is not enough (§36.3)

`ep363.md:53`; `chapter36.md:577`. The force F0(1−t²/τ²)² for |t|<τ, zero outside, has no jump and no corner, and its energy falls only as 1/ω^6 (envelope of |F̂|: 16F0τ/(ωτ)^3). Replace the last sentence of the paragraph by:

> So the slowness argument needs a force between matter and ether that is analytic in a strip. The absence of jumps and corners is not enough: the force $F_0(1-t^2/\tau^2)^2$ for $|t|<\tau$, zero outside, has neither, and its energy falls only as $1/\omega^6$. This is a premise about the collision.

### N9. The premises of (36.181) omit two that the derivation uses (§36.4)

`ep364.md:42` and `:195`; `chapter36.md:760` and `:918`. (36.185) uses (36.183) and the condition φ = 0 at u = 0. Both are stated in part 2 but are not in the list, and part 7 says "under the premises (i) to (v)". Add after (v):

> (vi) Black radiation has the largest entropy for its energy, its entropy changes by $dE/T$ on reversible heating, and $\varphi$ is zero where $u_\nu$ is zero.

and replace "(i) to (v)" in part 7 by "(i) to (vi)".

### N10. The display of (36.187) claims k (§36.4)

`ep364.md:131`; `chapter36.md:849`. The functional equation gives C ln W; the value C = k is stated two sentences later as taken from the kinetic theory. In the last line of the display write:

> $$\Longrightarrow\quad S-S_0=C\ln W .$$

(inside the existing display, tag unchanged), and replace "with one constant $C$" by "with one constant $C$, which is $k$ (below)".

### N11. Historians are marked type R (§36.4, notes)

`ep364.md:315–316`; `chapter36.md:2545–2546`. Norton 2006 and Pérez and Gil 2026 are works of historians (type H; note 361-18 marks Norton H). Replace "Type R." by "Type H." in notes 364-21 and 364-22.

### N12. Symbols in the tables that do not occur

`ch36/END-MATTER.md`; `chapter36.md:2339` (§36.4), `:2293` and `:2295` (§36.1). $p_i$ does not occur in §36.4; replace "$n$, $p$, $p_i$, $q$, $x_i$" by "$n$, $p$, $q$, $x_i$". $\nu_i$, $F_\nu$ and $f_\nu$ do not occur in §36.1, which writes $F_1,F_2,\dots$ and $f_1,f_2,\dots$ with the index $\nu$ only on $A$ and $\alpha$. Replace "$\nu$, $\nu_m$, $\nu_i$" by "$\nu$, $\nu_m$", replace "in footnote 2 of the print, an index of the Fourier components" by "in footnote 2 of the print also the index of the Fourier components", and replace "$f$, $F_\nu$, $f_\nu$" by "$f$, $F_i$, $f_i$".

### N13. UK spelling in two table rows

`ch36/END-MATTER.md`, §§36.3 and 36.4 rows; `chapter36.md:2321` and `:2334`. Replace "micrometre" by "micrometer" in both.
