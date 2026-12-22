STATUS: COMPLETE

# Chapter 31 review A1, head and §§31.1 to 31.4 with Problems 31.1 to 31.4: 3 blocking, 12 non-blocking

**Verdict: 3 blocking items, 12 non-blocking items.** The displayed numbers of the four sections and of Solutions 31.1 to 31.4 agree with my own calculation. The blocking items are one false conclusion about a gas and its reverse (B1), one premise that the proof does not need and that the text calls necessary (B2), and one part of (31.2) that the derivation does not reach (B3).

Lines: `ep31k:line` is the section file, `ch:line` is `ch31/chapter31.md` (2,371 lines).

## Points to decide

1. **Planck's proof (31.1).** The premises of Step 1 and Step 2 are stated and the steps hold. For ideal gases the passage from "cannot be undone" to "the entropy sum rises" is closed by Steps 1 and 2. For general bodies Step 3 gives only "does not fall" (B3).
2. **Reversal (31.2, 31.3).** The argument of §31.3 refutes a theorem that H falls from every state. It does not refute a statement about most states, and the text says so. (31.121), (31.122) and the count of rising and falling states are correct. In §31.2 the proof holds with less than the text says (B2). The deduction (31.126) needs one more premise (B1).
3. **Die model (31.3).** The premises (independent throws of a fair die, 0 ≤ v ≤ n) are stated. The limit v/n → 0 in (31.130) and the two conditions for (31.132), n large and v/n small, are correct. The text says that the dice do not show the same for a gas.
4. **H-theorem (31.4).** The count assumption is stated at both places of use, (31.182) and (31.184), for all times, for pairs about to collide. The change of variables in (31.192) is complete: Jacobian 1 at fixed **e**, **e** replaced by −**e**, the hemisphere **g·e** > 0 mapped onto the matching hemisphere. On the two directions of time: §31.4 assumes the count only for pairs about to collide, from the start onward; the backward direction appears only in its subsection 8 and in §§31.2 and 31.3.
5. **Short time (31.4, Consequence).** The statement agrees with Lanford 1976, p. 131 (page image opened): bound by the non-interacting equilibrium state, convergence away from coinciding positions, 0 ≤ t ≤ one fifth of a mean free time. One condition is loosely worded (N10).

## Blocking items

### B1. (31.126): a gas and its reverse can both satisfy the two premises while H changes

`ep313:72`, `ep313:76`, `ep313:164`; `ch:483`, `ch:487`, `ch:580`.

**What is wrong.** The text concludes that premises 1 and 2 cannot describe a gas and its reverse "unless nothing is changing", and again "at the same instant". This is false.

**Evidence.** Give the molecules positions and velocities independently at one instant, with an even law that is not Maxwell's, for example proportional to exp(−αv⁴). Premises 1 and 2 hold for this gas and for its reverse, which has the same statistics. D in (31.125) is positive. Just after the instant both rates are −σ²D/16. Exact mechanics makes the rate of the reversed gas just after the instant the negative of the rate of the direct gas just **before** it. So the direct gas has the rate +σ²D/16 before and −σ²D/16 after: H has a corner at a summit. The step "both rates would equal −σ²D/16, a number that equals its own negative is zero" assumes that dH/dt has one value at the instant. §31.2 gives the same example itself (`ep312:113`, (31.74)), so the two sections contradict each other.

**Replacement** for `ep313:72`, from "Exact mechanics requires" to the display:

> Exact mechanics turns the motion just before the instant of reversal into the motion of the reversed gas just after it. So the rate of the reversed gas just after the instant is the negative of the rate of the direct gas just before it. Now add a premise: $H$ has a derivative at the instant, so that its rate just before equals its rate just after. Then $(dH/dt)_{\mathcal R}=-dH/dt$. If both premises of section 2 held for the gas and also for its reversed copy, both rates would equal $-\sigma^2D/16$. A number that equals its own negative is zero:

Keep the display (31.126).

**Replacement** for the first sentence of `ep313:76` ("So premises 1 and 2 cannot both ... changing."):

> So premises 1 and 2 cannot describe both a gas and its reverse at an instant at which $H$ has a derivative that is not zero. Without the derivative they can. Give the molecules positions and velocities independently at one instant, with a law of the velocities that is even and is not Maxwell's (§31.2, (31.74)). Both premises then hold for the gas and for its reverse, and by (31.125) $H$ falls after the instant in both. For the one gas this means that $H$ rises up to the instant and falls after it: its graph has a summit with a corner. A gas that has been colliding for some time is different.

The sentences that follow ("In the direct motion ...") then stay.

**Replacement** for the last sentence of `ep313:164`:

> By (31.126), a product form so established could not hold both for the gas and for its reverse at an instant at which $H$ has a derivative that is not zero.

### B2. §31.2: the reversal proof does not need even velocities

`ep312:97–111`, `125`, `127`, `135`, `165`; `ch:330–344`, `358`, `360`, `368`, `398`.

**What is wrong.** The text makes (b), f(v) = f(−v), a premise of the proof. It then says that "a route that needs it cannot reach a drifting gas" and that reversal gives its result "together with even velocities". The proof as written, with (c), needs only (a) and (c).

**Evidence.** From the definition, f_rev(v, s) = f(−v, −s). Hence f_rev(−v′, s) = f(v′, −s), which is f(v′) by (a) alone. (31.73) then reads f(v′) f(v₁′) = f(v) f(v₁), which is (31.62). The text uses (b) once to write f_rev = f and once more to turn f(−v′) into f(v′); the two uses cancel. Test: a Maxwell gas that drifts is steady, is not even, satisfies (c) before and after reversal, and satisfies (31.62).

**Replacement** for `ep312:97–111` (display numbers unchanged):

> The word “offenbar” (evidently) stands where a proof is needed. Here is one, with two premises stated by this book.
>
> - **(a)** The state is steady: the same function $f$ describes the gas at all times of an interval.
> - **(c)** The count (31.61) holds in the motion of the gas before the instant of reversal, and it holds also in the reversed motion after that instant.
>
> Reverse at $t=0$. The reversed gas at time $s>0$ has at the velocity $\mathbf v$ the density that the direct gas had at the velocity $-\mathbf v$ at time $-s$. By (a),
>
> $$f_{\rm rev}(\mathbf v,s)=f(-\mathbf v,-s)=f(-\mathbf v).\tag{31.72}$$
>
> [keep the paragraph "A collision that took ..." to "With it removed,"]
>
> $$f_{\rm rev}(-\mathbf v')\,f_{\rm rev}(-\mathbf v_1')=f(\mathbf v)\,f(\mathbf v_1).\tag{31.73}$$
>
> By (31.72) the left side is $f(\mathbf v')f(\mathbf v_1')$, and (31.73) is (31.62). Premise (a) puts the same function into both counts, one of which refers to the time before the reversal and one to the time after it. Premise (c) is used twice. Without its second half the number of collisions in the reversed gas is unknown, and (31.61) for the direct motion says nothing about it.
>
> Planck and Boltzmann ask in addition that opposite velocities be equally frequent, $f(\mathbf v)=f(-\mathbf v)$. Call this (b). With it the reversed gas has the same distribution as before, so that one state is compared with itself. The equality (31.62) does not need it: a gas that drifts as a whole is not even, and the argument above applies to it.

In `ep312:125` replace the first two sentences after the question by:

> Suppose (a), and (31.61) for the direct motion. If (31.62) holds, the reversed collisions, which are as many as the direct ones, also number $f(\mathbf v')f(\mathbf v_1')$ times the common factor, so the second half of (c) holds.

In `ep312:127` replace "and neither (b) nor a reversed gas" by "and says nothing about a reversed gas".

In `ep312:131` replace "Premise (b) says that $2\,\mathbf b\cdot\mathbf v=0$ for every $\mathbf v$, so $\mathbf b=0$." by "If (b) is added, it says that $2\,\mathbf b\cdot\mathbf v=0$ for every $\mathbf v$, so $\mathbf b=0$." The mentions of (b) in `ep312:123` and `ep312:143` can stay.

In `ep312:135` replace "So (b) is not necessary for (31.62), and a route that needs it cannot reach a drifting gas." by "So (b) is not necessary for (31.62). It serves to select the law without drift."

In `ep312:165` replace "through reversal, for both directions together with even velocities" by "through reversal, for both directions of time".

The writers' table of shared results in `CH31-FRAME.md` gives f(v) = f(−v) as a premise of (31.62); correct it there too.

### B3. (31.2): "equality only for a reversible process" is not reached

`ep311:121` (with `ep311:77`, `ep311:123`); `ch:175` (with `ch:131`).

**What is wrong.** §31.1 presents Planck's road as a road to (31.2) that "reaches any body". Step 3 gives only (31.9), "≤ 0". The sentence "the step to (31.1) and (31.2) is the return by a reversible path" gives the inequality. It does not give the second half of (31.2). The cited (18.542) does state the strict case, but Chapter 18 takes it from the print of 1865 without proof, and §31.1 says that its road derives the law.

**Evidence.** A reversible return added to a process gives ∮δQ/T ≤ 0 and so ΔS ≥ ∫δQ/T. Nothing in this excludes equality for a process that cannot be undone. The argument exists and is short; it uses Step 2.

**Replacement** for the last sentence of `ep311:121`:

> With (31.9) in hand, the step to (31.1), and to the inequality in (31.2), is the return by a reversible path, as in §18.10.[^311-32] In that step $T$ is the temperature of the reservoir that touches the boundary.
>
> The words of (31.2) about equality need one more argument, which is this book's. Let the bodies be of the kind of Step 3, let a reversible path join the two states of each, and let ideal-gas reservoirs be available at every temperature on these paths. Let a process take the bodies from their first states to their last, with nothing else changed but the height of the weight, and let the sum of their entropies be the same at the end. Lead each body back by a reversible path, with ideal gases as reservoirs at the temperature of the body. On such a path the reservoirs gain the entropy that the body loses, so after the return the sum of the entropies of the reservoirs is what it was at the start. By Step 2 the reservoirs can then be brought reversibly to their first states. Bodies and reservoirs are as they were, so by conservation of energy the weight is at its first height. The process has been completely undone. Hence a process that cannot be undone does not leave the sum unchanged, and since the sum cannot fall, it raises it.

## Non-blocking items

**N1. `ep312:117`; `ch:350`.** "The condition that closes the gap is that (31.61) has held for some time before the reversal." This reads as the first half of (c) only, and `ep312:111` says that the second half is also needed. (The conclusion itself is true by (31.193), but not by the reversal argument.) Replacement: "The condition that closes the gap is that both halves of (c) hold over a stretch of time: (31.61) in the direct motion before the instant of reversal, and (31.61) in the reversed motion after it."

**N2. `ep312:161`; `ch:394`.** The balance follows only in a steady state. Replacement: "So for a steady gas of spheres the count (31.61) yields the balance that ..."

**N3. `ep311:133`; `ch:187`.** The stirring step needs the states between U* and U_B at volume V_B, and U* < U_B uses ∂S/∂U > 0 on that whole segment. Replacement for "Suppose also that at fixed volume the body can be stirred": "Suppose also that the states of volume $V_B$ with energies from $U^*$ to $U_B$ are equilibrium states of the body, and that at fixed volume the body can be stirred".

**N4. Chapter head; `ch:11`.** "shows that everything returns" leaves out the finite volume and the exceptions. Replacement: "A third starts from mechanics alone and shows that a system whose states fill a finite volume comes back, from almost every start, close to where it started."

**N5. `ep313:29`; `ch:440`.** (31.122) and the "probabilities" of section 6 need a finite measure. Replacement: "Let $\mu$ be a measure on the states that the motion and the reversal preserve, finite on the set of allowed states, as in §28.3,".

**N6. `ep313:37`; `ch:448`.** "A decrease of $dH/dt$ at an instant" names a change of the derivative. Replacement: "A negative average of $dH/dt$ at an instant needs a choice of states that tells a state from its reverse."

**N7. `ep314:148`; `ch:763`.** The floor H(M) is fixed only if momentum and energy are constant under (31.190). The text shows this for the number alone. Add after "... $\int M\ln M\,d^3v$.": "Equation (31.192), with $\varphi$ a component of $\mathbf v$ or with $\varphi=v^2$, gives zero, because collisions conserve momentum and kinetic energy. So $M$ is the same at all times."

**N8. Solution 31.4(d); `END-MATTER.md:175`; `ch:1861`.** "Here the steady state is reached." For D(0) ≠ 0 it is approached and not reached. Replacement: "As $t$ grows, the state approaches the steady state of (c)."

**N9. Symbol table §31.3; `END-MATTER.md:32`; `ch:1718`.** E is listed as the quantity of 1872. (31.129) to (31.132) and the solutions also use E[·] (printed E and 𝖤) for the expected value, and Var and Pr are not listed. Add: "$\mathsf E[\cdot]$, $\operatorname{Var}$, $\Pr$: expected value, variance and probability for the throws of the die." Print the expected value as $\mathsf E$ so that it differs from the quantity of 1872. In the same pass add $T_i$, the temperature of reservoir $i$, to the table of §31.1, and $H_1$, the chosen ordinate of the H-curve, to the table of §31.3.

**N10. `ep314:200`; `ch:820`.** "$nd^2$ stays finite" allows the limit zero, for which there is no collision term. Lanford requires a finite non-zero limit (p. 123, read in the text layer of the PDF). Replacement: "and $nd^2$ tends to a finite limit that is not zero".

**N11. `ep314:200`; `ch:820`.** "For one particular gas of $N$ spheres the theorem applies if the assumption holds for that gas at all times". The f of a finite gas is a count of molecules and not a smooth solution. Replacement: "For one particular gas of $N$ spheres the theorem applies only so far as a smooth $f$ describes its counts and the assumption holds for that gas at all times;".

**N12. `ep313:106`; `ch:522`.** "The second exponent is $6n[\tfrac13\ln2+\tfrac23\ln\tfrac45]$." That expression is +0.49n, and the exponent in (31.128) is −0.49n. Replacement: "The second exponent is $-6n\big[\tfrac13\ln 2+\tfrac23\ln\tfrac45\big]$."

## Checked and found correct

- §31.1: (31.3) to (31.11); 5.763 J/K and 1729 J; Q* = 6667 J, 333.3 K, 2.840 J/K; Q₀ = 12915 J, 270.8 K, 364.6 K.
- §31.2: (31.63), (31.64), (31.69), (31.71) (7.39), (31.75), (31.77), (31.76).
- §31.3: (31.121) to (31.125); (31.128) (−1.09n, −0.49n, −0.60n); (31.129) to (31.132); −0.3328 and −0.3313; 0.64, 0.15, 0.21, 0.012, 1.4·10⁻¹².
- §31.4: (31.183), (31.188), (31.189), (31.192), (31.193), the theorem (31.194), (31.196), (31.197); 0.638; −2.506.
- Solutions 31.1 to 31.4: all values. Each problem gives the data that its solution uses.

## Not checked

A symbol-by-symbol scan of the head table and the four section tables; I compared them by eye. The notes, quotations, page numbers and figure images (reviewer B). The plotted values of Fig. 31.9. The results cited from Chapters 22, 24 and 28, except (28.121); of Chapter 18 only (18.542), (18.550) and the text around them. The table of the 400 disks: I reran the chapter's own script, which gives the same values and PASS, and wrote no independent simulation.
