# Chapter 28 review A1: proofs and numbers, head and §§28.1 to 28.4

**Verdict: 7 blocking items.** The displayed equations (28.1) to (28.190), the urn table and the answers to Problems 28.1 to 28.3 agree with independent calculation. The defects are in sentences around the equations: two false statements about sources, one false counterexample, and four claims with no complete proof.

## 1. Scope and method

I reviewed `ch28/chapter28.md` (SHA-256 `819d7fd571c6c02ae59963201d9c188485fe07d932ce1df34d9eece0d5c9f5ee`, 2,376 lines): the head, §§28.1 to 28.4, and Problems and Solutions 28.1 to 28.3. §28.3 has no problem. Problem 28.4 belongs to §28.5 and is outside this review. I wrote no part of the chapter.

I did each derivation by hand. My numerical checks are in `~/AppData/Local/Temp/claude/s/ch28/rev-a1/check.py`. `ep281_reversal.py`, `ep282_gravity.py`, `ep283_paths.py`, `ep284_counts.py` and `solutions.py` all exited 0 and printed PASS. They write nothing.

## 2. Independent results

| Group | Check | Result |
|---|---|---|
| (28.1) to (28.4), walls, pairs, drag, magnetic force | Signs and parity | Pass |
| (28.5), (28.6), decay of the mean square | Initial coefficient $(T_h-T_c)/\pi$; rate at least $2\kappa/L^2$ | Pass |
| (28.7) to (28.13) | $\log_{10}(1/P)=2{,}173{,}220{,}112{,}736.489$; leading reciprocal $4.021238596595\times10^{12}$; error bound $3.78\times10^{-13}$ | Pass |
| (28.14) to (28.19) | Tail bound, exponents 0.192 and 0.012, recurrence argument, union bounds | Pass, except A3 |
| (28.61) to (28.71) | Constants $-3/(4A)$ and $M^{-3/2}$; N2 height 9,080 m; drop $1.10\times10^{-4}$ per metre | Pass |
| (28.72) to (28.83) | Sampled the four-atom shell (4,000,000 draws): $P(z>h/2)=0.00193$ against $1/512=0.00195$; mean $K$ 0.1649 and 0.1246 against 0.165 and 0.125 | Pass, except A6 |
| (28.85), (28.86), replay | State at $t=+1/2$, event times $4/75$ and $1/5$, energy $706/1125$ | Pass |
| (28.121) to (28.131), ring table, pair example | Each step; ring values $1/2, 2/5, 7/15, 1$; $\mu(\mathcal U)=0.964800$ | Pass, except A1, A2, A5, A7 |
| (28.181) to (28.189) | 15 rows, $J=1716$, pruned row 2 $=367213323/2202927104$, ratio 32,768, means | Pass |
| (28.190) | $F_0=0.6456, 0.9483, 0.9990$ | Numbers pass; limit claim A4 |
| Problems 28.1 to 28.3 | 3.75 m, +5 m/s, 3.1966 m; $1/256$, $1/512$, $1/6$, $1/8$, $4/19$, $3/19$; 84, $2/7$, $58/343$ | Pass |

## 3. Blocking items, ranked by consequence

### A1. The quotation from Boltzmann p. 71 is cut, and the next judgment does not fit the quoted part

Lines 506 to 508 and 547; `ep283.md` lines 72 to 74 and 113.

The sentence on the page image continues after "führen": "und dass auch im letzteren Falle nach Verlauf einer noch längeren Zeit die Zustandsvertheilung wieder gleichförmig wird". The chapter omits this. Line 547 then says that "Boltzmann's sentence about the longer time asserts for his balls what the count alone does not supply". The quoted half is exactly what the count does supply: (28.126) gives $\mu(\Phi_t^{-1}\mathcal N)=\mu(\mathcal N)$, so starts that end uniform outnumber starts that end nonuniform in the ratio $\mu(\mathcal U)/\mu(\mathcal N)$, at every $t$. The unsupplied claim is the omitted half. Boltzmann repeats it on p. 73.

Replacement for the German block (line 506):

> “dass unendlich vielmal mehr Anfangszustände nach Verlauf einer bestimmten längeren Zeit zu einer gleichförmigen, als zu einer ungleichförmigen Zustandsvertheilung führen und dass auch im letzteren Falle nach Verlauf einer noch längeren Zeit die Zustandsvertheilung wieder gleichförmig wird”

Replacement for the start of line 508, up to "(this book's translation)":

> “that infinitely many times more initial states lead, after a certain longer time, to a uniform than to a nonuniform distribution of states, and that in the latter case too, after a still longer time, the distribution of states becomes uniform again” (this book's translation).

Replacement in line 547 for "Boltzmann's sentence about the longer time asserts for his balls what the count alone does not supply.":

> The first half of Boltzmann's sentence on p. 71 is (28.126). Its second half, that a start which has led to a nonuniform state becomes uniform again after a still longer time, asserts for his balls what the count does not supply.

### A2. The counterexample is false for elastic balls

Line 547; `ep283.md` line 113.

"Let all balls move parallel to the partition between the halves" does not give an invariant set for elastic balls of finite size. Take centres separated along $\mathbf n=(0.6,0.8)$, with the first axis across the partition, and velocities $(0,1)$ and $(0,-1)$. The elastic rule gives $(-0.96,-0.28)$ and $(0.96,0.28)$. Both balls now move across the partition. So "The measure is preserved" is false for that motion.

Replacement, from "A counterexample is at hand." through "a gas that starts in the left half stays there.":

> A counterexample is at hand if the collisions are dropped. Let the balls be points that do not act on one another, in a rectangular box, let every velocity be parallel to the partition, and give equal weight to all positions and to all such velocities. The walls reflect as before. The motion and reversal preserve this measure, uniform arrangements predominate, and a gas that starts in the left half stays there. For elastic balls of finite size an off-center collision turns such a velocity across the partition. The example therefore shows that the premises used so far do not suffice. It does not decide the case of Boltzmann's balls.

### A3. Two upper bounds do not compare two probabilities

Line 191, last sentence; `ep281.md` line 147.

The text bounds $\Pr(|D|>0.8U)$ and $\Pr(|D|>0.2U)$ from above, by $2e^{-1920}$ and $2e^{-120}$, and concludes that the first is much smaller than the second. That needs a lower bound for the second. The script asserts only the two exponents. The conclusion is true, and the proof is short. I checked the lower bound below on 3,000 random energy sets with $N\le14$; it never failed.

Replacement for "Thomson's judgment that the first happens enormously less often than the second is correct for the probabilities at one look.":

> Two upper bounds do not compare two probabilities. The second also needs a lower bound. Let $H$ be the $k=\lfloor0.2N\rfloor+1$ molecules of largest energy. Their mean energy is at least $U/N$, so their total exceeds $0.2U$. With chance $2^{-k}$ all of them are in the first half. By symmetry the signed sum of the other energies is then nonnegative with chance at least $\tfrac12$, so that $D>0.2U$. Counting both signs,
> $$\Pr(|D|>0.2U)\ge2^{-k}\ge2^{-(0.2N+1)}.$$
> Since $0.2\log2=0.139$ is less than $0.192$, division of the upper bound for nine-tenths by this lower bound gives, for large $N$ and the Maxwell energies, a ratio of at most about $4e^{-(0.192-0.139)N}=4e^{-0.053N}$. At $N=10^4$ this is about $4e^{-534}$. Thomson's judgment that the first happens enormously less often than the second is therefore correct for the probabilities at one look.

### A4. The limit of the fine energy grid is inferred from three numbers

Line 733, from "As the grid of energies is extended"; `ep284.md` line 110.

Three values of $F_0$ do not prove the limit. The claim is true.

Replacement, from "As the grid of energies is extended" to the end of the paragraph:

> The share at zero tends to one as the grid is extended. Put $S=\sum_{i=0}^p(1+ti)^{-1}=1/F_0$. Since $\sum iF_i=\sum F_i$ and $\sum_i i/(1+ti)=(p+1-S)/t$, the constraint for $t>0$ is $g(t)\equiv(1+t)S=p+1$. Each term of $g$ is convex in $t$, $g(0)=p+1$, and $g'(0)=(p+1)(1-p/2)<0$ for $p>2$, so there is one positive root, and any $t_0>0$ with $g(t_0)\le p+1$ lies at or below it. Comparison of the sum with an integral gives $S\le1+(1+\log p)/t$. Take $p\ge8$ and $t_0=p-2(1+\log p)\ge1$. Then $g(t_0)\le t_0+1+(1+\log p)(1+t_0)/t_0\le t_0+1+2(1+\log p)=p+1$. Hence
> $$F_0=\frac{1+t}{p+1}\ge\frac{1+t_0}{p+1}\longrightarrow1.$$
> Every other share is at most $1-F_0$ and tends to zero. The limit at each fixed energy is $1,0,0,\ldots$, whose mean is zero and not the prescribed one. The answer depends on where the grid was cut.

### A5. Loschmidt did not question the product for neighbouring layers

Line 602, last sentence; `ep283.md` line 168.

The footnote on II 76, p. 225 (page image) says that the collision number proportional to $ff$ is very uncertain, "denn die lebendigen Kräfte benachbarter Molecüle sind von einander nicht unabhängig". The subject is neighbouring molecules, not neighbouring layers of the column. §28.2 does not report this footnote, so the pointer "(§28.2)" also leads the reader to nothing.

Replacement:

> Loschmidt himself questioned that product in a footnote to the fourth part of his series (p. 225), on the ground that the kinetic energies of neighbouring molecules are not independent of one another.

Note `[^283-10]`, marked at line 600, already cites p. 225. Add no second marker.

### A6. The velocity distribution at a fixed height is asserted

Line 394, last sentence; `ep282.md` line 179.

(28.79) proves the limit of the number density, and (28.77) gives the limit of the mean. Neither gives the limit of the distribution. One line closes the gap.

Replacement for "With many, the limit still varies, but its effect on the distribution at a fixed height vanishes.":

> With many, the limit still varies, but its effect on the distribution at a fixed height vanishes. By (28.75) the density of $\mathbf p$ at height $z$ is proportional to $(1-K/W)^{(5N-7)/2}$ for $K\le W$. With $E=\tfrac52Nk_BT$ one has $W=\tfrac52Nk_BT-mgz$ and $(5N-7)/(2W)\to1/(k_BT)$. The factor therefore tends to $e^{-K/(k_BT)}$, the Maxwell factor, at every height.

### A7. The theorem leaves three escapes, not two

Line 492; `ep283.md` line 58.

The theorem assumes that $S$ is even. A function that is not even can rise on every history of a reversible motion. For free particles in unbounded space, $G=\sum_i\mathbf q_i\cdot\mathbf p_i$ has $\dot G=\sum_i|\mathbf p_i|^2/m_i\ge0$.

Replacement from "It leaves two escapes." to the end of the paragraph:

> A function that is not even escapes it: for free particles in unbounded space $\sum_i\mathbf q_i\cdot\mathbf p_i$ never decreases. An entropy built from positions and speeds is even, and for such a function two escapes remain. A law of increase may hold for most states rather than all of them, or it may hold for a description that is not a function of the exact state. Boltzmann takes the first.

## 4. Non-blocking items

- Line 169 and 174. "Among them" reads most naturally as a total. Read so, Thomson's orders give $E_2<E_1$ and unequal pressure. Say this before the per-molecule reading.
- Line 174. $r$ is the volume fraction in (28.7) and the number of exchanges in (28.15). Use $\ell$ for the exchanges.
- Line 191. "The bound approaches $2e^{-3N\delta^2/10}$": the limit that holds is for the exponent divided by $N$.
- Line 197. (28.18) gives one return. Thomson says "over and over". Apply (28.18) to $\mathcal T^k$ for each $k$; almost every start then returns infinitely often.
- Line 420. "The errors would grow at each collision" has no calculation. Write "can be expected to grow".
- Line 482. A strictly irreversible open process also violates the bound when replayed: $\int\delta Q/T<\Delta S$ forward gives $\int\delta Q/T>\Delta S$ for the replay. The violation is not limited to cycles.
- Line 728. "The reciprocal fraction" is the printed fraction. Write "the printed fraction".
- Symbols, §28.1. The limit $c$ of $d_n$ is not listed; the table gives $c$ only as a subscript.
- Scripts. `ep281_reversal.check_paths` tests chain-rule identities of undefined functions and runs no reversed motion. The two-atom replay in `ep282` is the dynamical test. `ep284` prints the four Meyer probabilities without an assert; I computed them again and they agree.

## 5. Checked against page images and found correct

- Thomson, *Nature* 9, pp. 442 to 444: the demon orders; $T_{i+1}$ on the right of the ratio; "equal temperature in A and B"; the swapped powers and $a\times b$; $2{,}173{,}220\times10^6$ and $4021\times10^9$. The accusations in the text and note 281-6 about p. 443 and p. 444 are right.
- Maxwell, *Nature* 8, p. 537: (12), (20), the printed $-\tfrac32\,(1/A)$ and $(-\pi/A)^{3/2}$, and (8) with kinetic energy only. Both accusations are right.
- Loschmidt, II 73, p. 138 (the two averages of (28.66)) and p. 140 ($T_z=T_0+az$, $z$ downward).
- Boltzmann, II 76, p. 379 (15 rows and all 15 permutabilities), p. 381 footnote, pp. 382 to 384. The footnote does propose the pruned urn as a substitute for rejection, and it is wrong as printed. The p. 384 fraction is inverted as the text says, and $\sqrt{F_1F_2\cdots}$ belongs to the printed fraction.
- Boltzmann, II 75, pp. 71 to 73.

## 6. Not checked

The Edinburgh printing of Thomson's appendix; pp. 67 to 70 of Boltzmann's January paper; Loschmidt pp. 137 and 139 and parts II and III; the quotations and dates of the history thread, which another reviewer has; the built HTML.
