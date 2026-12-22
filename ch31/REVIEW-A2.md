STATUS: COMPLETE
**Verdict: 2 blocking items, 9 non-blocking items.** The displayed equations (31.241)–(31.252), (31.301)–(31.311), (31.361)–(31.370) and (31.421)–(31.425) agree with my derivation, apart from the premises named below. (31.424) is quoted from the book of 1898; I checked its second coefficient 5/8 and did not derive it.

# Chapter 31 review A2, §§31.5 to 31.8 with Problems 31.5 to 31.8

## 1. Scope

Read: `ep315.md` to `ep318.md` (text and notes), `chapter31.md` head table, Problems and Solutions 31.5–31.8, `END-MATTER.md` rows for §§31.5–31.8. The text of the four sections in `chapter31.md` is the same as in the section files (compared with figures and links removed). Each item gives the line in the section file and the line in `chapter31.md`.

Recomputed with my own script (`s/ch31/rev-a2/n.py`): 576.3, 1728.9, 1384.5 J; 188.99 K; 2150.5, 3397.7 J; efficiencies 0.268 and 0.170; 1.419 s; 0.0833 J/K; 1.009·10^29 and 0.973; circle returns 5, 8, 13 and 55, 89, 144, the interval 0.0098–0.0557, 45.9 and 31.6 percent, means 10 and 100; nested returns 5, 144, 122 380; 9.230 digits per molecule, 27.3, 2.1·10^19, 4.7·10^44, 3.0·10^17; 208 digits; 5.6·10^-7; 12.6; 70.4, 53.3, 56.6; -556,229, -43, 10^9,999,443,773. All agree.

Not checked: page images, quotations, dates and attributions (reviewer B); the scripts in `code/ch31/`; §§31.1–31.4.

## 2. The points to decide

1. **Recurrence.** Finite volume, preservation and "almost every" are stated before use; countable additivity is named. The unproved preservation for hard spheres is said at (31.303) (`ep316.md`, subsection 2), in the Consequence of §31.6 and in the Situation of §31.7. These are the right places. See N5 for the lower bound of the potential.
2. **Urn and Kac.** (31.364)–(31.369) are correct; the proof of (31.369) is complete. Note 317-20 states what Kac needs (stationary sequence, certain visit), and the circle of §31.6 meets it.
3. **Boltzmann's estimate.** (31.361), (31.362) and the digit counts are correct. The three suppositions are stated, and the text says that the estimate is not proved by (31.363). That is right.
4. **The past in the steady chain.** (31.421) holds in both directions; the text says it is a mean and needs the steady chain. One sentence is wrong in wording (N2).
5. **Two limits, fire example, (31.421).** The order of the limits and the fire numbers are correct. "Needed" for the two further premises is not shown (N1).
6. **Energetics.** The Carnot integral, the test (31.242) and (31.244) are correct. The summary of the reversal theorem drops a premise (A1).

## 3. Blocking items

### A1. A theorem is restated without a premise, and is then false (§31.5)

`ep315.md:151`; `chapter31.md:1009`.

"The equations of a mechanical system without velocity-dependent forces admit every motion reversed". A force that depends on the time does not depend on the velocity. For $m\ddot x=F_0t$ the motion $x=F_0t^3/6m$ reversed gives $m\ddot y=-F_0t$, which is not $F_0t$. Subsection 5 has the correct premise ("forces that depend on the positions and on nothing else").

Replacement for that sentence:

> The equations of a mechanical system whose forces depend on the positions alone admit every motion reversed, so a differentiable quantity of positions and velocities that is even in the velocities and never decreases in any motion is constant in every motion.

### A2. Problem 31.6(b) lacks the rule that its solution uses

`chapter31.md:1813` and `:1873`; `END-MATTER.md:127` and `:187`.

The problem asks for closed intervals "each chosen inside the open set of the next step" and does not say how that open set is formed. Read with (a), the task is impossible: nested closed intervals $K_j\subset(0,1/j)$ would have a common point in every $(0,1/j)$. The solution supplies the missing rule ("must be formed from the inside of $K_j$").

Replacement for (b) of the problem:

> (b) Now let the open sets be chosen in turn. A rule gives, for each closed interval $K$ of positive length, a nonempty open set $W(K)$ inside $K$. Choose $K_1$, and then each $K_{j+1}$ as a closed interval of positive length inside $W(K_j)$. Show that one point lies in every $K_j$ and in every $W(K_j)$.

Replacement for (b) of the solution:

> (b) Each $W(K_j)$ is open and not empty, so it contains a closed interval of positive length, and $K_{j+1}$ exists. Since $W(K_j)$ lies in $K_j$, the intervals are nested. They are closed, bounded and not empty. Their left ends increase and are bounded by every right end, so the limit $x$ of the left ends lies in every $K_j$. For every $j$ the point $x$ lies in $K_{j+1}$ and hence in $W(K_j)$. In §31.6 the balls $K_j$ and the sets $W_j$ have these two parts. The sets of (a) are not of this kind: they are fixed in advance and are not formed inside the last closed interval.

## 4. Non-blocking items

### N1. "Needed" premises that are only shown to be sufficient (§31.8)

`ep318.md:71`; `chapter31.md:1523`. Replace "Two further premises are therefore needed, and either can fail." with:

> Two further premises are therefore added here. Together they are sufficient for the conclusion, and either can fail.

`ep318.md:200`; `chapter31.md:1677`. Replace "For that statement the two premises of section 3 are still needed." with:

> The two premises of section 3 would give that statement.

### N2. A being in a single world is not on a flank by (31.421) (§31.8)

`ep318.md:111`; `chapter31.md:1568`. "A being in a single world has, in the model, a flank of a fluctuation" reads as a statement about each such being. The next sentence and (31.367) say otherwise (at $k=75$ a top has the chance 9/16, a flank with the lower past 3/16). Replace the sentence with:

> A being that finds itself, in the model, on a flank of a fluctuation, with less probable states behind and more probable states ahead, can use this naming there.

### N3. Wrong "because" (§31.7)

`ep317.md:153`; `chapter31.md:1392`. The rarity of $k=75$ does not give either statement. Replace "Both hold because the chain is rarely at $k=75$, and it gets there by rising as often as it leaves by falling." with:

> The two agree because the chain is at $k=74$ about 2.9 times as often as at $k=75$. It rises from 74 with the chance $26/100$ and falls from 75 with the chance $75/100$, and the two passages are equally frequent.

($\pi_{74}/\pi_{75}=75/26$.)

### N4. The closing sentence drops "never decreases" (§31.6)

`ep316.md:137`; `chapter31.md:1179`. A function with a strict maximum can increase on part of a motion. Replace "An entropy with a strict maximum at an equilibrium cannot increase nearby under equations of this kind." with:

> Under equations of this kind a continuous entropy with a strict maximum at an equilibrium cannot both never decrease nearby and sometimes increase.

### N5. Bounded velocities need a potential with a lower bound (§§31.6, 31.7)

`ep316.md:155`, `chapter31.md:1202`; `ep317.md:5`, `chapter31.md:1224`. With attracting points, energy conservation does not bound the speeds. In §31.6 replace "and the conservation of energy bounds their velocities." with:

> and the conservation of energy bounds their velocities, if the potential energy has a lower bound.

In §31.7 replace "A gas enclosed in a vessel is a mechanical system with a bounded set of states," with:

> A gas enclosed in a vessel, with a potential energy that has a lower bound, is a mechanical system with a bounded set of states,

### N6. One half of the proof of 1889 is written for one sign only (§31.6)

`ep316.md:23`; `chapter31.md:1045`. The premise is "one of $B$ and $A$ is definite", and the first half treats a negative definite $B$ only. "Needed" is also not shown for the linear dynamics. Replace "Two premises are needed, and they are sufficient:" with "Two premises are sufficient:". After the sentence "A matrix that tends to zero cannot keep the determinant 1." add:

> If $B$ is positive definite, the same argument with $V=S$ and the time reversed gives the contradiction.

### N7. The free expansion needs an ideal gas (§31.5)

`ep315.md:125`; `chapter31.md:983`. The constant temperature and $R\,dv/v$ hold for an ideal gas. Replace "with a gas that is suddenly joined to a vacuum" with "with an ideal gas that is suddenly joined to a vacuum".

The same premise is missing for (31.425): `ep318.md:179`, `chapter31.md:1656`. Replace "Premise: the equal share of kinetic energy among the coordinates (§28.8)." with:

> Premises: an ideal gas, and the equal share of kinetic energy among the coordinates (§28.8).

### N8. Two sign conventions for the volume energy (§31.5)

`ep315.md:57` and `:81`; `chapter31.md:915`. Planck's account has the change $\int p\,dv$. Ostwald's formula has the change $-p\,dv$ at fixed temperature. The reader meets both without a remark. After (31.244) and its paragraph sentence "so its change is minus the work only where $dT=0$ (or along the single line $v=v_0$)." add:

> Ostwald's sign is the opposite of the one in Planck's account: the energy falls when the gas does work.

### N9. One symbol twice in the table of §31.5

`END-MATTER.md:57`; `chapter31.md:1743`. "$T_e$, $T_{\rm e}$" list the same quantity twice. Replace with "$T_{\rm e}$".
