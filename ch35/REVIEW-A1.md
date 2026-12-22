STATUS: COMPLETE
Verdict: 4 blocking items, 7 non-blocking items.

# Chapter 35, review A1 (proofs and numbers): head, sections 35.1 to 35.5, problems and solutions 35.1 to 35.5, their symbol tables

The displayed equations of the five sections agree with independent derivation, except where an item below says so. The recomputed numbers agree with the text, the captions and the solutions. The blocking items are one counterexample that does not meet the condition it tests (A1), one missing premise (A2), one force that is wrong by a factor of 2 (A3) and one unchecked premise of a proof (A4).

## Scope

Read: `CH35-FRAME.md`; `ep351.md` to `ep355.md` without their notes checked against sources; the same body text in `chapter35.md` (a line comparison shows no difference in the body text of 35.1 to 35.5); the chapter head; Problems and Solutions 35.1 to 35.5; the symbol tables §35.1 to §35.5. Scripts: `~/AppData/Local/Temp/claude/s/ch35/rev-a1/` (`n1.py`, `n2.py`). They import nothing from `code/ch35/`.

Recomputed and in agreement: 0.625 and 3.350; 0.607 and 0.368; 0.685; the periods 6.96 and 7.82, 0.32 of a turn, the table of areas and the lengths 3.18, 4.14, 7.11, 5.41; 5.7, 3.9e3, 9e14; 0.307; 0.093, 0.30, 0.78, 0.9999; 1.05e-12 and the bound 1.2e-12; 0.761, 1.3e-4, 2.3e-42; 0.797, 0.992, 0.9992; 1.000, 2.079, 3.222, 5.524, 1.07; 46/3, 10, 15/23; 0.167 and 0.143; 6.74, 7.42, 8.63; 1.386, 0.560, 0.0039, 0.000048, 1.174, 1.333, 1.373, 1.040.

Cited results opened in the chapter files: (28.10), (28.421), (28.422), (28.424), (28.425), (28.427), Stirling's formula in §28.1, the values in §§28.7 and 32.5, (31.303), (31.308), (24.130), (24.135), (24.137) to (24.139).

Not checked: quotations, translations, page numbers and historical statements (reviewer B), except pp. 159 and 160 of Gibbs, opened for A2; the drawings of the figures (only the numbers in the captions); (18.544), (27.361); the scripts of `code/ch35/`; sections 35.6 to 35.9, except display (35.441).

## The points to decide

1. **35.1.** Premises on forces and coordinates: correct. The forces may depend on coordinates and time; the condition is called sufficient; the volume statement is for coordinates with their momenta; the pendulum table is right.
2. **35.2.** The canonical density is stated as a choice. The converse theorem (35.64) and its proof are correct under its three premises. The differentiation premises are sufficient.
3. **35.3.** (35.121), (35.123) to (35.126), (35.130) to (35.133) are correct. The exception (critical modulus) is computed correctly. W in (35.126) is used as a probability, and both tables say so. The force in §8 is wrong by name (A3).
4. **35.4.** (35.181) and its limit are correct. The error estimate is correct. The example against Gibbs's step does not work (A1).
5. **35.5.** The inequalities, the equality cases, (35.243), the two orders, the rigid turn and (35.246) are correct. Mixing is called sufficient and not necessary, and the cylinder shows it. (35.249) needs a premise (A2); the pendulum needs one line (A4).

## Blocking items

### A1. The example of the oscillating bath does not have a small spread (§35.4)

`ep354.md:94`; `chapter35.md:757`.

The text says that the step "does not follow from the smallness of the spread" and gives $\omega_2(y)=e^{\beta y}(1+\tfrac12\sin(y/\ell))$. A canonical mixture of these shells exists only for $1/\Theta>\beta$. Its energy density is then $e^{-(1/\Theta-\beta)y}(1+\tfrac12\sin(y/\ell))$. For small $\ell$ the spread is equal to the mean, $1/(1/\Theta-\beta)$. So the spread is not small, $\Delta\Theta$ does not go to zero, and the example does not meet the condition of the argument. Also, the members near the mean have the slope $\beta$ and not $1/\Theta$, so they would differ from the mixture without any oscillation.

Replacement for the paragraph at line 94:

> The assumption in that step does not follow from the smallness of the spread. This book's example: let a bath have $\omega_2(y)=y^{m/2-1}\bigl(1+\tfrac12\sin(y/\ell)\bigr)$ for $y>0$, and zero for $y\le0$, with $m\ge3$ and a small fixed length $\ell$ on the energy scale. It is a choice made for the test, not a model of matter. Take the whole canonically with the modulus $\Theta$. The part then has the density proportional to $e^{-\varepsilon_1/\Theta}$ exactly. For large $m$ the oscillation averages out of the energy of the whole: its spread divided by its mean is about $\sqrt{2/m}$, and $\Delta\Theta$ is about $\Theta\sqrt{2/m}$. So the conditions of the argument are met. But the members of the mixture do not agree with each other. Take $x=\pi\ell$, and members with energies $E$ near $m\Theta/2$. For large $m$ the ratio $\omega_2(E-x)/\omega_2(E)$, divided by $e^{-x/\Theta}$, is close to $1$ where $\sin(E/\ell)=0$ and close to $1/3$ where $\sin(E/\ell)=1$. A mixture averages over the oscillation. A single shell does not. What a proof needs is a property of the single shell, the first assumption under (35.181). It holds for the bath of squares. For a bath of general constitution it has to be shown, and the pages read do not show it.

The check in the section script must follow the new $\omega_2$.

### A2. (35.249) needs the return of the external coordinates (§35.5)

`ep355.md:173`; `chapter35.md:1065`; also `ep355.md:201`, `chapter35.md:1093`.

Theorem III compares $\bar\eta''+\bar\varepsilon''/\Theta$ with its value at the start for one and the same energy function. The section says that the chapter "lets outside bodies move" and does not say that they come back. Counterexample: a canonical ensemble of one oscillator, with the frequency halved at one instant and the other part left alone. Then $\bar\eta_1''=\bar\eta_1'$ and $\bar\varepsilon_1''-\bar\varepsilon_1'=\Theta_1/8+\Theta_1/2-\Theta_1=-3\Theta_1/8$. The left side of (35.249) is $-3/8$. The bound on the work fails in the same case. Gibbs, p. 159 (page image opened), writes "perhaps a return to their original values", so the print does not state the premise either.

Replacement. Insert before "Gibbs's Theorem III, (35.67), says":

> One more premise is needed here: at the end the external coordinates of each part have the values that they had at the start, so that $\varepsilon_1$ and $\varepsilon_2$ are the same functions of the phase. Gibbs writes “perhaps a return to their original values” (p. 159). Without the return the step can fail: halve the frequency of one oscillator of a canonical ensemble at one instant and leave the other part alone; then $\bar\varepsilon_1''-\bar\varepsilon_1'=-3\Theta_1/8$.

In the Consequence, replace "For contact between bodies that start unconnected," with "For contact between bodies that start unconnected, and whose external coordinates return to their first values in the case of the heat,".

### A3. The force is not the force on one wall (§§35.2 and 35.3)

`ep352.md:189`, `chapter35.md:454`; `ep353.md:134`, `chapter35.md:625`.

The particle moves in $(q/a)^s$ with even $s$, between two walls at $\pm a$. The mean force on one wall of a box of length $2a$ is $\Theta/(2a)$. The quantity $\Theta/a=\overline{-\partial\varepsilon/\partial a}$ belongs to the half width $a$: and for hard walls it is the sum of the sizes of the forces on the two walls. The variance $s\Theta^2/a^2$ belongs to the same quantity.

Replacement in §35.2, for the last sentence of the paragraph:

> So in this limit the force that belongs to the half width $a$ keeps the mean $\Theta/a$ for a box with hard walls. It takes both walls together: each wall of the box takes $\Theta/2a$ (this book's computation).

Replacement in §35.3, for "Its mean force on the wall is $\Theta/a$ for every even $s$":

> The force $A$ that belongs to the half width $a$, which takes both walls together, has the mean $\Theta/a$ for every even $s$

In the next sentences of that paragraph, "the force" then means this $A$; no number changes.

### A4. The pendulum: the premise "first derivative nowhere zero" is not shown (§35.5)

`ep355.md:104` to `113`; `chapter35.md:996` to `1005`.

The text shows that $T(E)$ increases strictly. The proof then uses that $\omega$ has a first derivative that is nowhere zero. A strictly increasing function can have a zero derivative.

Replacement. After the three period values ("8.63 at $E=-0.5$, 0 and 0.5." or the end of that sentence) insert:

> The derivative is not zero: the derivative of the integrand in $k^2$ is $\tfrac12\sin^2\varphi\,(1-k^2\sin^2\varphi)^{-3/2}$, which is positive for $\varphi>0$, and $k^2=(1+E)/2$, so $dT/dE>0$. In the same way $T$ has derivatives of every order for $-1<E<1$.

## Non-blocking items

### B1. A forward reference where (35.247) is enough (§35.5)

`ep355.md:171`; `chapter35.md:1063`. (35.441) is the inequality (35.247) in the letters of §35.8, which the reader has not met. Replace "and the outer inequality follows with no limit, no cells and no mixing, as (35.441) shows." with "and the outer inequality of (35.248) follows from that equality and (35.247), with no limit, no cells and no mixing."

### B2. The coupled oscillators have no data (§35.5)

`ep355.md:171`; `chapter35.md:1063`. Frequencies and coupling are not given, so the reader cannot check the statement. A check with two oscillators of mass 1 and frequency 1, moduli 2 and 1, and the added energy $\tfrac14(q_1-q_2)^2$ confirms it (sum of indices from $-6.37$ down to $-6.59$ for $t\le60$, rising and falling; action unit 1). Replacement for the last sentence: "Take two oscillators of mass 1 and angular frequency 1 that start independent with the moduli 2 and 1, and add the energy $\tfrac14(q_1-q_2)^2$. The sum of their indices falls below its first value and then rises and falls again (this book's computation)." If the section script uses other data, give those.

### B3. The cells of (35.246) must fill the region (§35.5)

`ep355.md:130`; `chapter35.md:1022`. The first inequality of (35.246) is (35.241) for $F$, which needs cells that cover the space in use. Replace "take finitely many cells in a region of finite volume, carried into itself by the motion" with "take a region of finite volume that the motion carries into itself, cut into finitely many cells".

### B4. (35.188) uses a premise on part 1 that is not stated (§35.4)

`ep354.md:165`; `chapter35.md:829`. Premise 3 gives a derivative to $V_2$ only. Replace "Let $\varepsilon=\varepsilon_1+\varepsilon_2$ as before." with "Let $\varepsilon=\varepsilon_1+\varepsilon_2$ as before, and let $V_1$ also have a derivative $\omega_1$ that is positive for positive energies."

### B5. Symbol tables

`END-MATTER.md` lines 17, 32, 57, 69; `chapter35.md` lines 2005, 2020, 2045, 2057.

- §35.2 lists $L$ as Boltzmann's letter. $L$ does not occur in 35.2 (in 35.1 it is Gibbs's letter of 1884). $\chi$ is missing. Replace the row with: "| $\chi$, $h$, $K$, $S$, $T$, $k_{\rm B}$ | $\chi$ (potential energy) and $h$ are Boltzmann's letters; $K$ is Gibbs's factor, $T=K\Theta$; entropy; absolute temperature; $k_{\rm B}=1/K$ is a later letter. |"
- §35.2, missing: add "| $C$, $C_1$, $C_2$ | The system of two parts; constants of the theorem (35.64). |"
- §35.1, missing: add "| $T$ | Subsection 6: end of the time interval; not a temperature. |"
- §35.4, missing: add "| $A$, $g$ | In the proof of (35.181), $A$ is a set of phases of part 1; in $\langle g\rangle_x$, $g$ is a function of the phase. |"
- §35.5, missing: add "| $u$, $h(u)$ | In the pendulum proof, $u=\omega$ and $h=dJ/du$; not the $h$ of the head table. |"

### B6. "§" is used for subsections in §35.5

`ep355.md:83, 113, 119, 146`; `chapter35.md:970, 1005, 1011, 1038`. In this book "§" means a section. Replace "§4" with "subsection 4" (lines 83 and 113), "§6" with "subsection 6" (line 119), and "§§4 to 7" with "subsections 4 to 7" (line 146).

### B7. A missing article (§35.2)

`ep352.md:45`; `chapter35.md:300`. "the dimension of $n$th power of an action" must be "the dimension of the $n$th power of an action".
