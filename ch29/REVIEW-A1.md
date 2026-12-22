# Chapter 29 review A1, head and §§29.1 to 29.4 with Problems 29.1 to 29.4: 10 blocking, 13 non-blocking

**Verdict: 10 blocking items, 13 non-blocking items.** The displayed results agree with independent calculation except as named below. Two last-digit errors stand in printed numbers (B13). The blocking items are six statements around the equations that the calculation contradicts or does not support (A1 to A6), three proofs with a missing premise (A7, A9, A10), and one symbol with a wrong definition (A8).

## 1. Scope and method

I reviewed `ch29/chapter29.md` (SHA-256 `55be7054b8db38cbdc7299d348240f02f783b281a4ecc2c5f8c1ba6c93a46b2a`, 2,893 lines): the head, §§29.1 to 29.4, and Problems and Solutions 29.1 to 29.4. I wrote no part of the chapter. My numerical check is `~/AppData/Local/Temp/claude/s/ch29/rev-a1/check.py`. It does not import the scripts in `code/ch29/`. I did not open a page image, so printed quotations and printed table values are outside this review. I checked that the equation tags of Chapter 27 that the sections cite exist, and did not check their content beyond (27.423). I did not open §§26.3, 27.6, 27.7 or 28.2 for the claims that the sections make about them.

Each item gives the line in the section file and the line in `chapter29.md`.

## 2. Blocking items, ranked by consequence (A10 stands last; rank it with A7)

The replacements of A3 and A4 put new numbers into the text (0.0138 to 0.0129; 2.8 to 2.3). Each needs saved code: add them to `code/ch29/ep291_orders.py` and `code/ch29/ep294_shift.py` before the text is changed.

### A1. "Why it is needed" is false (§29.4)

`ep294.md:231`; `chapter29.md:1070`.

The text says that the condition $q\ge q_0>0$ is needed, and that "the conclusion therefore rests on a heat of reaction that does not vanish at zero". The condition is sufficient and not necessary. For $q=c\,\theta$, which vanishes at zero, the integral in (29.199) is $(c/2)\ln(T_1/T)$. It grows without bound, and $K(T)=K(T_1)(T/T_1)^{c/2}\to0$.

Replacement, from "**Why it is needed.**" to the end of the paragraph:

> **Why some condition is needed.** Suppose instead $q=c\,\theta^2$ with $c>0$. Then $q$ is positive at every temperature above zero, yet the integral equals $c(T_1-T)/2$, which stays finite, and $K$ tends to a positive limit. So a positive $q$ does not by itself give $K\to0$. The condition $q\ge q_0$ is sufficient and not necessary. For $q=c\,\theta$, which vanishes at zero, the integral is $(c/2)\ln(T_1/T)$, and $K$ falls to zero as $(T/T_1)^{c/2}$. What the conclusion needs is that the integral of $q/2\theta^2$ grow without bound.

### A2. The two-step example needs a condition that is not stated (§29.1)

`ep291.md:230`; `chapter29.md:303`.

"Once $k_2\int c_A\,ds$ is large, the bracket is as close to 2 as one likes." The integral does not grow without bound, because $c_A$ falls to zero. For $k_1=k_2=1$ and $c_A(0)=1$ in consistent units, $k_2\int_0^\infty c_A\,ds=0.768$ and the bracket never exceeds 1.536. For $k_2c_A(0)\ll k_1$ the bracket stays near 1. So the stated limit and the volume test hold only when $k_2c_A(0)\gg k_1$ in both vessels.

Replacement, from "Once $k_2\int c_A\,ds$ is large" through "the initial stretch is too short to be seen.":

> Suppose that $k_2c_A(0)$ is much larger than $k_1$. Then $k_2\int c_A\,ds$ becomes large while little of $A$ has changed, the bracket comes close to 2 and stays there, and the change follows $-dc_A/dt=2k_1c_A$. It is of first order, the volume test (29.11) gives $n=1$ if both vessels satisfy the same condition, and yet each product molecule is made from two molecules of $A$. The larger $k_2c_A(0)/k_1$ is, the smaller is the fraction changed before the first-order course sets in.

### A3. "A different rate law would not do this" (§29.1)

`ep291.md:84`; `chapter29.md:152`.

Only the order 2 was tested. An order $n=1.05$ with the best $k$ gives a quotient that falls from 0.01377 to 0.01289 between 2 and 90 minutes, inside the printed range 0.01237 to 0.01429. Its root-mean-square difference from the eighteen values is 0.00056, against 0.00050 for a constant. These readings cannot reject it.

Replacement, from "A different rate law would not do this." to the end of the paragraph:

> A second-order law does not do this. If the rate went as $C^2$, then $(1/u-1)/t$ would be the constant quantity; computed from the same titres it climbs from about 0.032 to 0.188. The data do not exclude an order a little above 1: with $n=1.05$ and a suitable $k$, the quotient would fall only from 0.0138 to 0.0129, inside the scatter.

### A4. The factor per 10 degrees is wrong for the third series (§29.4)

`ep294.md:132`; `chapter29.md:971`.

"A rate constant near these temperatures grows by a factor of about 2.5 to 2.6 for each 10 degrees." The first two fits give 2.58 and 2.54. The third fit is linear in $1/T$, and its factor is 2.82 from 80 to 90 °C, 2.53 from 100 to 110 °C and 2.31 from 120 to 130 °C.

Replacement for that sentence:

> In the first two fits a rate constant grows by a factor of 2.6 and 2.5 for each 10 degrees; in the third the factor falls from 2.8 near 80 °C to 2.3 near 120 °C.

### A5. The equilibrium data do say something about the choice (Solution 29.4)

`END-MATTER.md:186`; `chapter29.md:2529`.

Part (d) says "The equilibrium data say nothing about the choice", and two sentences later shows that with constant $q\ne0$ the two directions cannot both have the linear form. That second statement is correct and contradicts the first.

Replacement, from "The equilibrium data say nothing" to the end of the solution:

> $K_c(325)$ is the same in both predictions, so the equilibrium data do not fix $k_+(325)$. They do decide one point. With constant $q\ne0$, $\ln K_c$ is linear in $1/T$ and not in $T$. So both directions can have the form with $B=0$, and they cannot both have $\log_{10}k$ linear in $T$. For the one constant $k_+$, a third rate measurement decides.

### A6. A fall of $F$ does not show that a reaction begins (§29.4)

`ep294.md:217`; `chapter29.md:1056`.

"The reaction begins in the forward direction whether it gives out heat or takes it in." (29.197) is a statement about $F$ and $G$. It contains no rate. A mixture of hydrogen and oxygen at room temperature satisfies it and can stand without measurable change.

Replacement for that sentence:

> So thermodynamics favors the first step in the forward direction whether that step gives out heat or takes it in. Whether it takes place at a measurable speed is a question of rates, which (29.197) does not answer.

### A7. "Exactly one equilibrium composition, no amount zero" lacks a premise (§29.2)

`ep292.md:191`; `chapter29.md:501`.

The proof takes the interval of extents with all amounts positive to be non-empty. For $\mathrm A\rightleftarrows\mathrm B+\mathrm C$ with only B present at the start, the only possible extent is zero. The interval is empty, and the composition has two zero amounts.

Replacement for the sentence "Hence, at fixed $T$ and $V$ ... no amount in it is zero.":

> Hence, at fixed $T$ and $V$, if the initial amounts allow some extent at which every reacting substance is present, one reaction with both a reactant and a product among ideal gases has exactly one equilibrium composition. It is stable, and no reacting amount in it is zero. If no extent does so, as for $\mathrm A\rightleftarrows\mathrm B+\mathrm C$ with only B present, the reaction cannot run.

### A8. $R_{\rm h}$ is defined as the gas constant of "one unit of a system" (§29.3)

`ep293.md:35`; `chapter29.md:588`.

One unit of the second system is $2\,\mathrm{NO_2}$, two molecular weights, and its gas constant is $2R_{\rm h}$. The gas law two paragraphs later, $PV=R_{\rm h}T\{n'(1-x)+n''x\}$, uses $R_{\rm h}$ per molecular weight, as the symbol table of the chapter head does.

Replacement for "The gas constant for one unit of a system is $R_{\rm h}=845.05$ kilogram-force metres per kelvin, his $R$.":

> The gas constant for one molecular weight in kilograms is $R_{\rm h}=845.05$ kilogram-force metres per kelvin, his $R$; a unit of a system that holds $n'$ molecules has $n'$ times this.

### A9. $F_1=F_2$ at coexistence needs equal volumes (§29.4)

`ep294.md:183`; `chapter29.md:1022`.

"At $T_{\rm tr}$ the forms coexist, so $F_1=F_2$." Coexistence at a given pressure is equality of the molar Gibbs energies, $F_1+pV_1=F_2+pV_2$. It gives $F_1=F_2$ only if the two forms have the same molar volume, or if $p\,(V_1-V_2)$ is neglected. The premise is not stated. $S_1-S_2=-q/T_{\rm tr}$ with $q=U_2-U_1$ rests on it.

Replacement for "At $T_{\rm tr}$ the forms coexist, so $F_1=F_2$":

> Let the two forms have the same molar volume, a premise of this book. At $T_{\rm tr}$ the forms coexist, so their Gibbs energies are equal, and with equal volumes $F_1=F_2$

### A10. The piston cycle uses a premise that is not stated (§29.3)

`ep293.md:128`; `chapter29.md:681`.

A cylinder that holds pure $\mathrm{N_2O_4}$, or pure $\mathrm{NO_2}$, stays pure only if the reaction does not run there. If it runs, states I and II are not states of those gases, and $C_{\rm I}$ and $C_{\rm II}$ in (29.141) and (29.142) include heat of reaction.

Add after "they are what makes the transfer reversible.":

> A second idealization is needed: the reaction runs only in the box. In the cylinders it is taken to be stopped, as for lack of a catalyst, so that each holds one pure gas at every temperature.

## 3. Non-blocking items

**B1. Symbol $\mu_j^\circ$ changes its standard state without notice.** `ep294.md:168`; `chapter29.md:1007`. In (29.80) $\mu_j^\circ$ refers to $c^\circ$. Here it refers to $p^\circ$, which (29.133) calls $g_j$. Replace $\mu^\circ_j(T)$ by $g_j(T)$ and $\mu_j^\circ$ by $g_j$ in that paragraph.

**B2. (29.13) assumes equal surface activity before it says so.** `ep291.md:182`; `chapter29.md:255`. "Equals $m$ only if the ratio ... and the activity ... are the same" is too strong, because two differences can cancel. Replacement: "The measured exponent equals $m$ if the product $k_sA/V$ is the same in both observations. Equation (29.13) is written for the same $k_s$ in both."

**B3. Problem 29.1(c) repeats (29.12).** `END-MATTER.md:134`; `chapter29.md:2477`. The section already proves that the difference quotient is $k$ times the square of the geometric mean. Replacement for (c): "(c) Repeat with the geometric mean, and explain the result with (29.12)."

**B4. Solution 29.2(c) and the section.** `END-MATTER.md:136`; `chapter29.md:2479`. Part (c) is (29.71) to (29.74) with new constants. It can stand as practice. Part (d) reads "the same numbers of $K_c$ hold"; write "the same value of $K_c$ holds".

**B5. Rounding of one error estimate.** `ep291.md:90`; `chapter29.md:158`. $0.00112/0.000134\times0.01=0.084$. Write "about 0.08", not "about 0.09".

**B6. The §29.2 and §29.3 numbers use unrounded fractions.** `chapter29.md:519` and `chapter29.md:758`. From the printed $x=0.9267$ a reader gets $K=0.1928$, $K_c=0.7713$ and $K_p=24.65$, where the table has 0.1927, 0.7709 and 24.63; and 114.3 where the text has 114.2. Add after the table of §29.2: "The table is computed from the unrounded fractions $3.179/D-1$."

**B7. The symbol table of the head gives one meaning to $K$.** `CH29-FRAME.md:23`; `chapter29.md:41`. In §§29.2 to 29.4, $K$ is also his ratio $C''^2/C'=K_c/4$ and the ratio $k'/k''$. Add to the row: "In §§29.2 to 29.4, $K$ without an index is his ratio in his units."

**B8. "Often repeated" has no evidence.** `ep294.md:193`; `chapter29.md:1032`. Replacement: "The principle can be misread to say that each reaction in a mixture moves in the direction of its own heat."

**B9. "Predominates" needs equal numbers of molecules.** `ep294.md:233`; `chapter29.md:1072`. For $\Delta\nu\ne0$ the side that predominates depends on concentration or pressure, not on $T^*=\Delta H/\Delta S$ alone. Replace "The side that evolves heat predominates below" by "For equal numbers of molecules on the two sides, the side that evolves heat predominates below".

**B10. Wording of the intercepts.** `ep294.md:128`; `chapter29.md:967`. $-6.02132$ and $-6.02242$ lie on the two sides of $-6.02219$. Delete "or close to". In the same paragraph, the second series is compared through its rows at 130 and 70 °C; name them.

**B11. Four phosphine numbers cannot be recomputed by a reader.** `ep291.md:128`; `chapter29.md:196`. The readings behind "0.00308 and 0.00330" and "0.024 to 0.037" are not printed, and the contract forbids such a number. From the readings in `code/ch29/ep291_orders.py` I get the same range. Print the six readings, or add that the initial pressure was 758.01 mm and the pressure at 46.3 hours 865.22 mm, and keep only what follows from them.

**B12. The heat capacity 16.86 is not named as one at constant pressure.** `ep293.md:232`; `chapter29.md:790`. (29.153) is a balance of enthalpy, so the step needs the heat capacity at constant pressure. The paragraph does not say which it is. Add to the derivation after (29.153): "The balance takes 16.86 as the heat capacity at constant pressure."

**B13. Two printed numbers are wrong in the last digit, and three do not follow from the rounded inputs.** Wrong: the formula value at 40 °C is $4.2249\times10^{-5}$, so the cell is 0.0000422, not 0.0000423 (`ep294.md:96`; `chapter29.md:935`); its difference of +12.7% is correct. In Solution 29.4(c), $K_c(325)=0.018695$, so write 0.01869, not 0.01870 (`END-MATTER.md:184`; `chapter29.md:2527`); the time 0.537 s does not change. Rounded inputs: the first share of the slow acid is 0.18499 with the constants 0.0001133 and 0.00081, against the printed 0.19 (`ep291.md:212`); check which constants the script used. The printed $K_p$ values give 56.44 kJ/mol, against 56.45 (`ep293.md:226`). $3134-523$ is 2611, against the printed 2612 (Solution 29.4(b)), which is the difference of the unrounded values.

## 4. Checked and found correct

| Part | Check | Result |
|---|---|---|
| Head | Question, outline, symbol table | Correct except B7 |
| (29.1) to (29.7) | Integration, converse, titre relation, error propagation | Correct |
| Dibromosuccinic table | 18 rows; mean 0.01349; range 0.01237 to 0.01429; end ratio 1.50277; 11.23 cm³ | Correct |
| (29.8) to (29.12) | Arsine and phosphine columns; Reicher 1.864, 1.862, 1.27; sensitivities 1.82 to 1.91 and 1.85 to 1.88; 12 per cent; 1.997 | Correct |
| Cyanic acid | 7 exponents, mean 3.01 | Correct |
| (29.14), (29.15), mixtures | Derivation; constants; shares 0.19 (see B13), 0.33, 0.43; 0.00067, 0.00065, 11.66 | Correct |
| (29.16) to (29.18) | Exact solution for $c_I$ | Correct; the limit is A2 |
| (29.61) to (29.77) | Factor 4, units, explicit solution, $y_{\rm e}=0.3904$, ring, detailed balance | Correct |
| (29.78) to (29.87) | Chemical potential, convexity, $K_p$, limestone estimate $1.4\times10^{-3}$ | Correct except A7 and B6 |
| (29.121) to (29.135) | 1885 proof step by step, the five named gaps, both Gibbs–Helmholtz forms, 4.7 per cent | Correct except A8 |
| (29.136) to (29.145) | Three strokes, cycle, integration by parts, second-order bound | Correct except A10 |
| (29.146) to (29.153) | $q=12{,}901$; 53.6 kJ/mol; all rounding intervals; $\bar T=338.5$ K; 56.45 and 53.63; 12,485; 361.3 K; 577.3; 12,607; 3.2, 3.3 and 2.3 per cent | Correct |
| (29.181) to (29.186) | Equivalence proof; 4.605; three recomputed tables; 12.7, 10.7, 3.9; 80, 35, 17; six rms values; 0.00525 against 0.0525 | Correct except A4, B13 |
| (29.187) to (29.197) | Both proofs, Cauchy–Schwarz, condensed forms, $-1.94$, 2.56, 2.36, $-61$ and $-27$ kJ | Correct except A6, A9, B1 |
| (29.198), (29.199) | Integrals and the $c\,\theta^2$ example | Correct except A1 |
| Problems and Solutions 29.1 to 29.4 | 1.869 and 2; 0.296535, 0.125, 0.16561, 12.47; 49,975 J/mol, 0.099774, 2.0370, 323.72 K, 5.4 per cent, 0.01868; 0.0100, 2.50, 0.3108, 4.434, 3134, 523, 0.537 s, 0.613 s | Correct except 0.01870 (B13); A5, B3, B4 |
