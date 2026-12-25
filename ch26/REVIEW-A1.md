> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`fddae7f`](https://github.com/az9713/thermodynamics-and-its-history/blob/fddae7f/ch26/chapter26.md). See the [repaired rewrite at `244dee8`](https://github.com/az9713/thermodynamics-and-its-history/blob/244dee8/ch26/chapter26.md) before acting on these findings.

STATUS: COMPLETE

# Chapter 26 review A1, §§26.1 to 26.4 with Problems and Solutions 26.1 to 26.4: 2 blocking, 17 non-blocking

**Verdict: 2 blocking items, 17 non-blocking items.** I derived each displayed equation of the four sections, and no displayed equation is wrong. The blocking items are one false statement in the Consequence of §26.1 (A1) and one missing premise in Theorem 2 of §26.4 (A2). Each needs a change of one sentence or less. The four solutions are correct, and each problem gives the data that its solution uses.

## 1. Scope

Text: `ch26/ep261.md` to `ep264.md`, the same text in `ch26/chapter26.md` (SHA-256 `2b7d69bd112a49c1987e13302e22ee50e448ea985596ceee56ce754f33133aca`), Problems and Solutions 26.1 to 26.4, and the symbol tables of these sections. The chapter file adds only the figure blocks to these sections. I read the captions and text alternatives of Figs. 26.1 to 26.24.

Scratch: `~/AppData/Local/Temp/claude/s/ch26/rev-a1/c1.py` and `c2.py`. They do not import `code/ch26/`. I read `code/ch26/ep261_measurements.py` only to trace the filling table and the interpolation of 1875, and `code/ch26/figures.py` to see what the six drawings plot. I did not look at the rendered drawings.

**Not checked:** page images, quotations, translations, and printed source values against the prints. This includes the 83 rows as printed, Amagat's products, Regnault's and Natterer's figures, and the thesis's numbers. I did not check the seven pressures of 1875, and I did not repeat the interpolation from them. Dates, persons and rights in the captions are also not checked. The coefficient 5/8 of (26.189) is cited in the text and not proved; I did not prove it.

Each item gives the line in the section file, then the line in `chapter26.md`.

## 2. Blocking items

### A1. What the disappearance of a surface measures (§26.1, Consequence)

`ep261.md:439`; `chapter26.md:540`.

The text says: "The disappearance of a surface measures the temperature at which the difference between two coexisting densities has, in that tube and filling, ceased to be visible." This contradicts case (i) and case (ii) of the theorem in part 8. For a filling that is not critical, the surface leaves because one phase fills the tube. The two densities still differ. With 20 percent too much substance the surface leaves at 30.56 degrees. There the liquid has about 561 kg/m³ and the vapor about 375 kg/m³, a difference of about 186 kg/m³.

Replacement for the first two sentences of the paragraph:

> The disappearance of a surface in a closed tube marks the temperature at which the tube stops holding two phases. For a filling at the critical density this is the critical temperature, where the two densities become equal. For every other filling the surface reaches an end of the tube at a lower temperature, while the two densities still differ, and the reading errs low.

### A2. A premise is missing in Theorem 2 on capillarity (§26.4, part 5)

`ep264.md:123`; `chapter26.md:1412`.

The theorem asks only that $\int_0^\infty f^4\Pi\,df$ is finite. This controls large $f$ and not small $f$. Counterexample: $\Pi=e^{-f}/f^4$ in units of a length. Then $\int f^4\Pi\,df=1$, but $\int f^2\Pi\,df$ is infinite, and with it $K_{\rm L}$. The theorem then gives no finite force in (a), and the expansions in (b) and (c) have no meaning. If the integrals with $f^2$ and $f^4$ are both finite, the one with $f^3$ is finite too, by the Cauchy–Schwarz inequality. The rest of the proof is correct.

Replacement for "$\Pi\ge0$, with $\int_0^\infty f^4\Pi\,df$ finite;":

> $\Pi\ge0$, with $\int_0^\infty f^2\Pi\,df$ and $\int_0^\infty f^4\Pi\,df$ finite;

## 3. Non-blocking items

### §26.1

**B1. The cause of the slope is stated as a fact.** `ep261.md:439`; `chapter26.md:540`. "The curve at 13 degrees slopes because of 1/500 of air." Part 6 calls this Andrews's inference about an experiment not made. Andrews gives 1/500 to 1/1000. With 1/500 the model predicts a rise of 0.38 at $l=92.7$, where 0.26 was read, and 0.06 at $l=168.2$, where 0.11 was read. Replacement:

> Andrews ascribed the slope of the curve at 13 degrees to the air in the gas, 1/500 to 1/1000 of it; the calculation of part 6 gives a rise of the right order, and it does not reproduce the readings row by row.

**B2. A second row lies above both predictions.** `ep261.md:290`; `chapter26.md:371`. The text names only $l=168.2$. At $l=125.5$ the observed rise is 0.19, against 0.17 and 0.09. Replacement for the sentence on $l=168.2$:

> At $l=168.2$ the observed rise of 0.11 is larger than both, 0.06 and 0.03, and at $l=125.5$ the observed 0.19 is larger than 0.17 and 0.09.

**B3. An upper bound does not separate two series.** `ep261.md:321`; `chapter26.md:412`. The table gives upper bounds for the smallest slope. By (26.11) each secant is also a slope that occurs. That is the statement the numbers support. Replacement for "The bounds separate the series at 21.5 degrees, where neighboring rows leave room for slopes no larger than 0.57, from that at 31.1, where the flattest pair gives 2.71.":

> At 21.5 degrees the curve has, by (26.11), a slope of 0.57 somewhere between two neighboring rows. At 31.1 degrees there is a slope of at least 2.71 somewhere between each two neighboring rows.

**B4. The range of temperatures in case (iii).** `ep261.md:348` and `350`; `chapter26.md:444` and `446`. The premises hold on $[T_0,T_c)$. The text says "at every $T<T_c$" in (iii) and "For every $T<T_c$" and "for all $T<T_c$" in the proof. Replace each by "for every $T$ in $[T_0,T_c)$".

### §26.2

**B5. "The theorem of Clausius remains true of each window."** `ep262.md:141`; `chapter26.md:689`. The theorem as quoted in part 1 says that the two means are equal. In a finite window they differ by the endpoint term; the oscillator of (26.66) has $0.091\,C$ and $0.409\,C$. Replacement:

> The identity (26.64), with its endpoint term, remains true of each window.

**B6. The joining curves of the example.** `ep262.md:130`; `chapter26.md:678`. "Along a curve with continuous second derivative" lets the curve differ from block to block. Then $\dot x$ and the force need not be bounded, and the proof uses the bound. Replacement for "along a curve with continuous second derivative":

> along one fixed curve with continuous second derivative, the same in every block and mirrored where $A$ falls

With such a curve I computed the running means up to $s=4^8$: 0.74996 and 0.49998 of $m\omega^2$, in agreement with (26.66a).

**B7. No outer force in the pressure relation.** `ep262.md:289`; `chapter26.md:847`. The premises of (26.72) do not exclude a force such as weight, which would add its own moment. Add after "the wall force is as in Theorem E;":

> no other forces act, and weight is neglected;

**B8. What Andrews's apparatus measured.** `ep262.md:396`; `chapter26.md:954`. The wall term is $\frac32pV$, not a pressure. Part 5 of §26.1 shows that the apparatus gave the reading of an air manometer, high by 2.0 to 2.6 percent in the comparison made there. Replacement for "The wall term of (26.72) is the pressure that Andrews's apparatus measured, and it holds for a gas, a liquid and a mixture of the two.":

> The pressure $p$ in the wall term of (26.72) is the quantity that Andrews's air manometer indicated approximately. The relation holds for a gas, a liquid and a mixture of the two, if the pressure on the wall is uniform.

### §26.3

**B9. Temperature of the two halves in Theorem 2.** `ep263.md:173`; `chapter26.md:1153`. The theorem leaves out premise 6, which has the bath temperature. The proof uses $f(\cdot,T)$ for both halves. Replace "each half homogeneous;" by:

> each half homogeneous and at the bath temperature $T$;

**B10. When a mixture has the higher entropy.** `ep263.md:192`; `chapter26.md:1172`. "The state of higher entropy is usually a mixture of two phases at one pressure." This is true at a fixed total volume. Under the constant load of (26.123) it is not: $g_{\rm mix}$ is linear in $x$, so the least value lies at $x=0$ or $x=1$ unless $g(v_g)=g(v_l)$, as the next paragraph says. Superheated water under a constant load goes over to steam alone. Replacement:

> At a fixed total volume the state of higher entropy is often a mixture of two phases at one pressure. Under a constant load it is one of the two phases alone, except at the load at which both can be present.

### §26.4

**B11. One letter for speed and volume in one display.** `ep264.md:215` to `229`; `chapter26.md:1504` to `1518`. In Theorem 4 and (26.182n), $V$ in $\langle V^2\rangle$ is a speed and $V$ in $4b_1/V$ is the volume. Replace $\langle V^2\rangle$ by $\langle|\mathbf V|^2\rangle$ in the theorem, in its proof and in (26.182n), and add to the premises:

> $\mathbf V$ is the velocity of a molecule, $V$ the volume;

**B12. The starting value of the free energy.** `ep264.md:329`; `chapter26.md:1623`. "With $\varrho_1\to0$ it gives" uses $\mathsf f(\varrho_1)\to0$, which is not stated. It is true, because $F_0=0$ and the sum of (26.185c) can start at $N=0$. Replacement for "With $\varrho_1\to0$ it gives":

> An empty box has $F_0=0$, so $\mathsf f(\varrho_1)\to0$ as $\varrho_1\to0$, and the sum gives

**B13. The tail without a cutoff.** `ep264.md:357`; `chapter26.md:1651`. The example $w=-\varepsilon(d/r)^6$ has no finite $\rho_0$, so premise 2 of Theorem 5 does not cover it. The three numbers are correct. Add after "with the cutoff taken to infinity":

> in the formula (26.185), a limit that Theorem 5 does not cover

### Symbol tables and solutions

**B14. Two wrong rows.**
- `END-MATTER.md:66`; `chapter26.md:3369`. The text defines $f_j=e^{-\beta u}-1$. The table has the opposite sign, and it calls $P$ a product. Replacement for the meaning: "The function $e^{-\beta u}-1$ for molecule $j$ and the bound of its size; depth of the attraction, its range, greatest number of neighbors, number of neighbors, mean number of pairs closer than $2\rho_0$, error term and constant of Theorem 5."
- `END-MATTER.md:32`; `chapter26.md:3335`. The symbol $dF$ is not in §26.2. The letter $N$ is the pressure in the proofs of van der Waals, not a normal in a proof of Clausius. Replacement for the row: "| $\mathbf n,dA$; $N,ds,dk$ | Outward normal, element of the wall; in the proofs of van der Waals, pressure, element of area and element of volume. |"

**B15. One letter for a share and a coordinate.** `END-MATTER.md:186`; `chapter26.md:3489`. Solution 26.3 uses $x$ for the share, while $x$ is the volume coordinate of the problem. Replace "The shares $x$ and $1-x$ at $1$ and $-1$ must keep the mean: $2x-1=0.7$" by "The shares $\sigma$ and $1-\sigma$ at $1$ and $-1$ must keep the mean: $2\sigma-1=0.7$".

**B16. Letters that the table of §26.2 leaves out.** `END-MATTER.md:30` and after; `chapter26.md:3333` and after. In part 5, $a$ is the semimajor axis and $A,B$ are constants of a pair potential. The chapter head has $a$ as the constant of attraction, and the table has $A$ only as an amplitude. The letters $\ell$, $\Phi$, $\mathbf d_{ij}$, $s_a$ and $\mathbf J_{ia}$ are not listed. The text defines each at its place. Add the row:

> | $a$; $A,B$; $\ell$; $\Phi$; $\mathbf d_{ij}$; $s_a,\mathbf J_{ia}$ | In part 5, semimajor axis of an ellipse, and constants of a pair potential; length of a block of time; integral of $\varphi$; vector from molecule $i$ to molecule $j$; time and impulse of a collision. |

In the table of §26.4, $\bar f$ (mean range) and $\vartheta$ (angle about the normal) are not listed. Both are defined in the text.

### Captions

**B17. Which isotherm Fig. 26.15 shows.** `chapter26.md:1147`. The figure stands in the example with the invented isotherm $p=p^*-x(x^2-1)$. It shows the van der Waals isotherm at $T_r=0.9$ with the loads 0.60, 0.647 and 0.69. A reader would look for the loads of the table above it. Replacement for the start of the caption, "One isotherm, three loads.":

> The isotherm of the van der Waals equation at $T=0.9\,T_c$ (§26.5), not the invented one of the example, with three loads.

## 4. What agrees with my own calculation

**§26.1.** The worked reduction (26.4). The six derivatives (26.6) and all contributions in the table. 83 rows, 67 printed $l$, one difference above 0.1 (49.00, series I: 168.30 against 168.2). The trace-of-air table. The six secants. The interval (26.9). The two saturation pressures (47.94 and 58.51 atm) from the auxiliary equations of Span and Wagner. The filling table, six of its eight entries from the auxiliary equations of Span and Wagner. These equations gave 0.442 K for the entry 0.45 K; the chapter's own rows at 30.50 and 30.55 degrees give 0.445 K, and I did not request those rows again. They gave 0.057 K for the entry 0.050 K, so I requested the saturation densities from the NIST WebBook in steps of 0.002 K: the liquid has 514.315 kg/m³ at 304.078 K, where 1.1 times the critical density is 514.36. This confirms 0.050 K. Mendeleev's (26.15) to (26.17).

**§26.2.** (26.61) to (26.78), the oscillator, the two limits of (26.66a), the ellipse, the cube, the three routes to $\frac32pV$, the impulse argument, the scaled integral, the pressure integral and both routes for the rods.

**§26.3.** The turning tangent, (26.121) to (26.122c), the table at $\Delta=0.2$, the finite split (0.0324), Theorem 3 with both forms of the path, and (26.124) to (26.125a) with the factor 6.44.

**§26.4.** Theorem 1 with the factor 2 of the warning. Theorem 2(b) also by numerical integration for $\Pi=e^{-f^2}$: the slope in $1/\mathcal R$ is $H_{\rm L}$. Theorem 3 with my own count of two million collisions for each law: 3.999, 4.000 and 4.010 $b_1/V$; one collision in eight from behind (0.125). Theorems 4 and 5 with each bound of the remainder. The values 0.8983, 0.4538 and −0.207. The table of $x_1$, (26.191), (26.192) and the numbers of molecules.

**Captions.** Fig. 26.4 plots (26.10). Fig. 26.9 plots the running mean without the joining intervals, and the endpoint term $A^2/(4\omega\tau)$ in units of $m\omega^2$ is correct. In Fig. 26.15 the middle load is the pressure of coexistence, so the minima are level. The path of Fig. 26.16 is (26.123a). Fig. 26.23 plots four curves with the first slope 1. The caption of Fig. 26.5 agrees with the picture: the pressure runs vertically on the page.

**Solutions.** 26.1: 0.559, 561.1 kg/m³, 30.56 degrees. 26.2: both relations. 26.3: −0.47, shares 0.85 and 0.15, 0.065025. 26.4: 2.375, 0.351, 2.85, 17 percent.

## 5. Symbols, repetitions and citations

**Symbols.** I compared the letters of each section with the list of the chapter head and with its own table. The exceptions are B11, B14, B15 and B16.

**No theorem is proved twice.** (26.181) repeats (26.68) and (26.184) repeats (26.76); the text cites the first statement in both cases. Theorems 1, 4 and 5 of §26.4 reach one coefficient by three routes with different premises, and the text says so. §26.7 cites (26.121a), (26.121b) and Theorem 1 of §26.3 and does not prove them again. §§26.2 and 26.8 scale the configuration integral by different lengths, and §26.8 gives the reason.

**Citations of earlier chapters.** I opened (16.241), (18.544), (20.79), (20.483), (20.491), (20.492), §22 on the paths 1/447000 and 1/389000 inch, and §23.2 with the modern number. Each says what these sections claim. The relation $p=k_{\rm B}T\,\partial\ln Q/\partial V$ follows from (35.68) of §35.2. I found no citation of Chapters 14, 24 or 25 by equation number in §§26.1 to 26.4. The numbers (17.64), (17.155) and (18.130) occur in the chapter head and in later sections; I read them only to see that they exist with that content. The first paragraph of §26.1 repeats the question at the end of §25.8 (`ch25/chapter25.md:2735`) correctly.

**Working names.** A search of the four sections for the names of our files, scripts and stages found none. The only hit for "frame" is "inertial frame".
