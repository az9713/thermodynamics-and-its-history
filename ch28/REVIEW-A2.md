# Chapter 28 review A2: proofs, measurements and numbers, §§28.5 to 28.8

**Verdict.** Two blocking defects: one gap in a proof (A51) and one false label in the notation table (A52). No wrong number was found. Every claim of an error in an original that I compared with the page image holds.

## 1. Scope and method

I reviewed §§28.5 to 28.8 of `ch28/chapter28.md` (lines 739–1906), their notation rows, Problems and Solutions 28.4 to 28.8, and notes 285-* to 288-*. I wrote none of it. Line numbers refer to the assembled file with SHA-256 `819d7fd571c6c02ae59963201d9c188485fe07d932ce1df34d9eece0d5c9f5ee`. I used PIPELINE stage V-A and BOOK-SPEC §§6, 7 and 10.

I derived the displays again by hand. I recomputed the enumerated and statistical numbers in a separate script, `~/AppData/Local/Temp/claude/s/ch28/rev-a2/indep.py`. I reran `ep285_optimizer.py`, `ep286_measure.py`, `ep287_mercury.py`, `ep288_shell.py` and `solutions.py` with `python -B`. All five end in PASS. None of them writes a file.

## 2. Blocking defects, in order of consequence

### A51. Concentration is claimed for the Gaussian case and is not proved (P(b))

Chapter lines 847 and 1068; `ep285.md` lines 109 and 325.

**Defect.** The bound at lines 849–864 uses the row $w^\circ$. That row exists only for equally spaced levels $j\varepsilon$ with $g_j=1$, and the count $(n+1)^{K-2}$ needs the same case. For all other energies line 847 says "One can instead condition on a mean window", with no proof. The velocity grid, which gives the Gaussian law, is such a case. Line 1068 then says that for the geometric **or Gaussian** occupation "nearly all admissible words lie close to it". The second half of that sentence has no proof. This is also the one missing step between the finite optimum and the continuous law (special question 1).

**Calculation.** The missing proof is short. I ran it on $e=(0.5,0.5,4.5,12.5)$, $\mu=3$, $\delta=0.3$, by full enumeration. The probability of a distant type is $0.663$, $0.069$ and $0.0020$ at $n=20$, 60 and 120.

**Replacement 1**, line 847 (both sentences):

> For other energies, among them those of a velocity grid, an exact sum can obstruct integer approximation. The end of this subsection treats them with a window on the mean.

**Replacement 2**, a new paragraph after line 873 (`ep285.md` line 135):

> **Other energies, and the velocity grid.** Let the $K$ cells have energies $e_i$ that are not all equal, with every $g_i=1$, and let $\mu$ lie strictly between the smallest and the largest. Put $D=\max_ie_i-\min_ie_i$. Give equal weight to all words whose mean energy lies within $KD/n$ of $\mu$, and take $q^*$ and $\beta$ from (28.243). The window contains a row near $q^*$. Set $w_i=\lfloor nq_i^*\rfloor$ for $i\ge2$ and $w_1=n-\sum_{i\ge2}w_i$. Then $0\le w_1-nq_1^*<K-1$ and $|w_i-nq_i^*|<1$ for $i\ge2$. Since $\sum_i(w_i-nq_i^*)=0$, the mean of this row differs from $\mu$ by $n^{-1}\bigl|\sum_{i\ge2}(w_i-nq_i^*)(e_i-e_1)\bigr|\le(K-1)D/n$. Its squared error obeys $\sum_i(w_i/n-q_i^*)^2/q_i^*\le B_D/n^2$, with $B_D=(K-1)^2/q_1^*+\sum_{i\ge2}1/q_i^*$. Now let $q$ be any type with mean energy $\bar e$. Since $\ln q_i^*=-\beta e_i-\ln Z$,
> $$H(q)=H(q^*)+\beta(\bar e-\mu)-\sum_iq_i\ln\frac{q_i}{q_i^*}.$$
> The last sum is at least $\tfrac12\bigl(\sum_i|q_i-q_i^*|\bigr)^2$, as shown above, and at most $\sum_i(q_i-q_i^*)^2/q_i^*$. So a type in the window at distance $\delta$ or more has $H(q)\le H(q^*)+|\beta|KD/n-\delta^2/2$, and the row just built has $H\ge H(q^*)-|\beta|KD/n-B_D/n^2$. There are at most $(n+1)^{K-1}$ types. The bounds after (28.242) therefore give
> $$\Pr\Bigl(\sum_i|q_i-q_i^*|\ge\delta\Bigr)\le(n+1)^{K-1}\exp\Bigl[K\bigl(1+\tfrac12\ln n\bigr)+2|\beta|KD+\frac{B_D}{n}-\frac{n\delta^2}{2}\Bigr]\longrightarrow0 .$$
> So at a fixed velocity grid nearly all words in a shrinking energy window lie near the Gaussian occupation. The grid is refined only afterwards.

Add $D,B_D,\bar e$ (energy spread, error constant of the rounded row, mean energy of a type) to the §28.5 notation table.

### A52. The notation table calls $A(q)$ the mass matrix

Chapter line 2008; `END-MATTER.md` line 101.

**Defect.** The text defines $K=\tfrac12p^{\mathsf T}A(q)p$, with $p$ the momenta. So $A$ is the **inverse** of the mass matrix $M$. A reader who takes $A=M$ gets the shell weight $(\det M)^{-1/2}(E-V)^{(n-2)/2}$. The correct weight has $(\det M)^{+1/2}$. Maxwell's (47) on p. 557 shows this: the weight carries $(m_1\cdots m_{n'})^{3/2}$.

**Replacement** for "mass matrix":

> matrix of the kinetic energy in the momenta (the inverse of the mass matrix)

## 3. The special questions

**1. Finite optimum to continuous law.** The order is fixed and correct: $n\to\infty$ at a fixed grid, then $s\to0$ and $a\to\infty$. The midpoint and tail bounds, the convergence of $\beta$, and (28.248)–(28.249) hold. The passage is complete except for A51.

**2. §28.6.** The two statements are kept apart. The first print of p. 427 has $T^{2/3}$ at the foot, and p. 428 has (65) with $2/3$ outside only. I compared both images. Boltzmann's $T$ is separated from kelvins in most places. It is not at line 1297 or (28.320): see N1.

**3. The third of a percent.** The chapter is right. P. 364 reads "Ein Fehler von 2° in der Bestimmung von $\tau$ bringt einen Fehler von etwa $\frac13$ Proc. im Resultat hervor". The result is $(l'/l)^2(d'/d)(\tau/\tau')$, so its relative change is $2/\tau$. For $\tau$ from 295.7 to 303.8 K this is 0.676 to 0.658 percent. The printed third equals the change of the sound speed, $\tfrac12\cdot2/\tau$.

**4. §28.8.** The wall proof is stated for a flat wall with free motion near it. Ball collisions and curved walls are assigned to a smooth repulsion, and the text says so. The equipartition theorem has complete hypotheses: finite $Z$, both integrals, the boundary limit and Fubini. The smooth dependence on $x$ comes from the $C^2$ Hamiltonian stated earlier. The equivalences (28.427) are complete. The convergence theorem omits one technical hypothesis: see N5.

**5. Maxwell, p. 569.** The factor is lost. He gives the kinetic energy of $n$ molecules as $\tfrac32m_0n(1.844)^2 10^{10}(1+\alpha T)$. With the mean square speed the value is $\tfrac12m_0nc^2$. So (107) has $\mu/2$ where $3\mu/2$ belongs. At $\omega r=c/10$ the ratio is $e^{3\mu/200}$, not $1+\mu/200$. His 201 and 222 parts on p. 570 would be 203 and 278. **No sentence is needed.** The height of the equivalent gravity column is $(\omega r)^2/2g$, which does not contain the lost factor. With $g=9.81$ it is 1733 m, against his printed 1720 m. The chapter prints 1720 m, 675 years and 4 minutes 48 seconds, and none of 201 or 222.

## 4. Non-blocking items

- **N1**, line 1297 (`ep286.md` 221) and (28.320). The head of §28.6 reserves $T$ for kelvins, but here $T$ is the mean kinetic energy. In kelvins $\Delta S=k_B\Delta\Omega$, not $\tfrac23\Delta\Omega$. After "and so equals the increase of the entropy" add: "Here, as in (28.318) and (28.320), $T$ is his mean kinetic energy, this book's $\mu$. His $\int dQ/T$ is the $\int\delta Q_{\rm rev}/\mu$ of (28.316), a number without units, and the entropy in kelvin units is $\tfrac32k_B$ times it."
- **N2**, line 1045 (`ep285.md` 302). A hypothesis is missing. After "be prescribed too" add ", with $\mu>\tfrac m2|\mathbf V|^2$". Otherwise no density meets the constraints.
- **N3**, line 1470 (`ep287.md` 87). The wave equation was derived for $\rho_1$, not $u_1$. Add: "(Differentiate the second equation of (28.363) in time and use the first: $\partial_t^2u_1=c^2\partial_x^2u_1$.)"
- **N4**, line 1763 (`ep288.md` 110) and line 2140. The density of the irrational path is asserted without proof. No conclusion uses it. Replace the two sentences from "The frequencies" to "It does not matter." by "Even a path that came arbitrarily near every phase with these two energies would not help." In Solution 28.8(d) replace "An irrational ratio lets ... densely, but that surface" by "Even if the path filled the surface with $H_1=3$ and $H_2=1$ densely, that surface".
- **N5**, after line 1849 (`ep288.md` 191). Add: "The flow is smooth and the surface compact, so $\varphi\circ\Phi_t$ depends continuously on $t$ in this norm, and the time integrals below exist."
- **N6**, line 1678 (`ep288.md` 25). The area estimate needs a smooth surface. Write "form, at a regular energy, a smooth surface of dimension $d=2n-1$".
- **N7**, line 1702 (`ep288.md` 49). Add: "Nothing is proved here about the limit of infinite steepness."
- **N8**, line 925 (`ep285.md` 187). The accusation holds. P. 391 does state a condition, a weaker one. Add: "He states there only that $\lambda/n$ is very large."
- Outside my scope, for reviewer A1: line 193 says §28.8 derives preservation "for smooth forces and flat walls". The flat-wall step is proved only with free motion near the wall.

## 5. Scripts: what a PASS does not test

- `ep285_optimizer.py`: the concentration checks cover the seven-level ladder only, so PASS says nothing about A51.
- `solutions.py`, Solution 28.7: the test of $\gamma$ reduces to $1+2/f=1+2/f$. It does not test the counts 13 and 12. I counted them by hand; they are right.
- `ep288_shell.py`: the 1720 m line is arithmetic on the printed height. It does not test the height.

The other checks compare two independent routes.

## 6. Checked and found correct

| Part | Checked |
|---|---|
| §28.5 | (28.241)–(28.252); the Stirling bounds and largest deficit 5.335 against 45.6; existence, uniqueness and boundary cases of the maximum; the integer row and $B=4256.7$; the distance inequality; the exponents and the concentration table; the polynomial, its root and the roundings; 471 rows; $\ln J$ and 1008.606, 1008.602, 1007.602; the energy-step bounds; the grid table and multipliers; 9.5 and 4.0 percent |
| §28.5 against images | p. 386 and p. 388 (smallest and largest exchanged); p. 387 (sign in (6a), (6b); the value at $x=0$); p. 390, (14) with $(1-x)^{p+1}$; p. 392, the extra $-1$; p. 394, $w_9/2$ and 1.86815; p. 403, $\Omega$ and its name; p. 404, the quotation and (41); p. 406, the Gaussian with drift; p. 407, $-(p+q+r+1)\ln2\pi$ and the order of limits |
| §28.6 | (28.301)–(28.326); the Gaussian integrals; the maximum proof; 0.13081 and 0.9157; the two heat paths; $C=7.9460$; the kelvin values; the partition cycle and finite surroundings; pp. 427, 428 and 429, with "x" for "w" under (61) |
| §28.7 | the counts and the sound formula; (28.367) against p. 364; all 16 table rows against p. 367; means, standard deviations, slope $-0.00106$, correlation $-0.725$, digit intervals 0.0011 to 0.0013; pp. 354–355 ($\varepsilon$ for $2\varepsilon$ is an error in the print); p. 361 ("333 bis 346"); p. 362; p. 363 (19.84); p. 368 (1.655, 0.1027) |
| §28.8 | the dimension argument; volume preservation; the band construction and the shell theorem; Maxwell's (17), (21) and (49) and the quotations on pp. 548, 549 and 554; the oscillators; the beta moments; the boundary examples; (28.425); (28.426)–(28.428); pp. 569–570 |
| Solutions 28.4–28.8 | every number and each argument |

I did not check: the quotations and page claims on pp. 385, 393, 395–401, 405, 408 and 430–435 of the 1877 paper; Kundt and Warburg pp. 356–360, 365, 366 and 369; Maxwell pp. 550–553 and 555–556 against the images (I derived the mathematics itself); Boltzmann 1876; history, sources and style, which another reviewer has.
