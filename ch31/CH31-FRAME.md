# Chapter 31 writing frame

## Chapter 31. The second law: a principle or a probability

The equations of motion for the gas in Chapter 28 work equally well when time runs backward. Chapter 28 drew two conclusions. For each motion in which a gas becomes uniform there is another in which it separates again. And if states are counted by a measure that the motion preserves, the states that look uniform outnumber the others so far that a separation is not to be expected. What the count did not give is a law of approach. That needs “something more about the motion or about the start”.

The laws of heat had been stated without that reserve. In 1865 Clausius wrote that the entropy of the world strives toward a maximum (§18.10). Chapters 27, 29 and 30 used the entropy principle to find equilibria between phases, in reactions and in solutions. The principle itself names no molecule. In September 1891 Max Planck, professor in Berlin, told a joint session of physicists and chemists at Halle that the results of the kinetic theory did not stand in a desirable proportion to the skill spent on it. He also said that it was not unthinkable that the method of ideal processes, by which the second law is applied, would some day lead to a statement that experience contradicts. Such a result would open the prospect of finding how far the method of ideal processes holds, “und vielleicht auch” (“and perhaps also”, this book's translation) the second law itself.[^310-1]

> **Question.** Must the entropy of an isolated system increase or stay constant, or is a decrease merely very unlikely?

The words are this book's. In the seven years that follow the lecture, the question is put in many forms: to an editor who must defend a proof about colliding molecules, in letters to an English weekly, in a gymnasium at Lübeck, and through a theorem of mechanics that was made for the motion of three heavenly bodies. In 1896 Ludwig Boltzmann prints the sentence that the second law “erweist sich sonach als ein Wahrscheinlichkeitssatz” (“thus proves to be a theorem of probability”, this book's translation).[^310-2] In 1897 Planck prints that the law, stated in full generality, “ist entweder richtig oder falsch” (“is either right or wrong”, this book's translation).[^310-3]

The chapter asks of each argument what it assumes. One proof starts from an axiom of experience and, as far as it is carried out, reaches any body whose state two variables fix. Another starts from a rule for counting collisions and reaches a gas of hard spheres, of one kind or a mixture of two. A third starts from mechanics and shows that if the states of a system fill a finite volume, which the motion preserves, then from almost every starting state the system comes back close to that state. The three results can all be correct, because they are not about the same premises.

### Starting quantities

Chapter 22 gives Maxwell's two proofs of the law of the velocities. Chapter 18 gives entropy, the inequality of Clausius for a cycle (18.542), and the increase for a passage with a reversible return (18.550). Chapter 24 gives the equation for the distribution of velocities, the assumption on the number of collisions, and the decrease of Boltzmann's quantity of 1872 (§§24.5–24.6). Chapter 28 gives the reversal of velocities and what a count of states can say (§28.3), the count itself (§§28.4–28.6), and the conservation of volume in the space of states (§28.8).

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $T$, $V$, $p$, $U$ | Absolute temperature; volume; pressure; energy | K; m³; Pa; J. Planck prints $\vartheta$ for $T$. |
| $S$ | Entropy | J/K. |
| $\delta Q$ | Heat taken in by the body | J. Positive when the body receives it. |
| $\mathbf v$, $\mathbf v_1$; $\mathbf v'$, $\mathbf v_1'$ | Velocities of two molecules before a collision; after it | m/s. |
| $\mathbf g=\mathbf v-\mathbf v_1$, $g$ | Relative velocity; its magnitude | m/s. |
| $f(\mathbf v,t)$, $F(\mathbf v,t)$ | Molecules of the first and of the second kind for each unit of volume and of velocity space | s³/m⁶. $f_1$ means $f(\mathbf v_1,t)$, and $f'$, $f_1'$ in the same way. |
| $\sigma$ | Distance of the centers of two spheres in contact | m. |
| $n$ | Molecules for each unit of volume | 1/m³. Some sections give the letter other meanings; the tables at the end of the chapter list them. |
| $N$ | Number of molecules, or of balls in a model | A pure number. In Boltzmann's estimate of §31.7 the number of molecules is $n$, as printed in 1896. |
| $H$ | $\int f\ln f\,d^3v$, summed over the kinds of molecule | For each unit of volume. The logarithm takes the number that $f$ has in stated units; a change of units adds a constant for fixed $n$. Chapter 28 writes $H$ for the Hamiltonian; the $H$ of this chapter is not that function. |
| $\Gamma$, $\mu$ | Set of allowed states of a mechanical system; its volume measure | Finite where stated. |
| $\Phi_t$ | Motion of the states during the time $t$ | As in Chapter 28. $\mathcal R$ reverses all velocities. |
| $r_0$, $v_0$, $\tau$ | Region of starting states; its volume; a step of time | Poincaré prints $v$ for the volume; Boltzmann prints $g_0$ and $\gamma$. |
| $N_{\rm cell}$, $a$, $b$ | Number of velocity cells; largest speed of one molecule; collisions in the gas for each second | Pure number; m/s; 1/s. Only in §31.7. Boltzmann prints $N$ for the first. |
| $k$, $\pi_k$ | Balls in the first urn; steady chance of $k$ | Pure numbers. Only in §§31.7 and 31.8. |
| $k_{\rm B}$, $R$ | Boltzmann's constant; gas constant | J/K; J/(mol K). In §31.1, $R$ is $pV/T$ of a fixed quantity of gas, in J/K. |

Three names need care. **Condition A** is Burbury's of 1894: after a collision all directions of the relative velocity are equally probable. **Assumption A** is Boltzmann's of December 1896: the world, or a large part of it, began in a very improbable state. **Molecular disorder** is the statement that the number of collisions of each kind is given by the product of the two densities, as in (31.61).

A German *Trillion* is $10^{18}$.

### Notes of the chapter head

[^310-1]: Type D. M. Planck, “Allgemeines zur neueren Entwicklung der Wärmetheorie”, [*Zeitschrift für physikalische Chemie* 8](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1891_8) (1891), 647–656, lecture at Halle, 24 September 1891; pp. 648 and 656.

[^310-2]: Type D. L. Boltzmann, [*Vorlesungen über Gastheorie*, I. Theil](https://archive.org/details/vorlesungenber01bolt/page/60) (Leipzig: Barth, 1896; preface dated September 1895), p. 60. The same page says that this is shown there in a very special case only.

[^310-3]: Type D. M. Planck, [*Vorlesungen über Thermodynamik*](https://archive.org/details/vorlesungenbert00plangoog) (Leipzig: Veit, 1897; preface dated April 1897), § 136, p. 96.

# Part 2. Writing and assembly instructions

The reader does not see this part.

| Section | Title | Equation range | Constraint and join |
|---|---|---|---|
| 31.1 | Halle, 24 September 1891. A limit sought in vain | (31.1)–(31.60) | Picks up the lecture named in §30.8. Cites Chapter 18 for the inequality. Ends with a law of experience. |
| 31.2 | Munich and Berlin, May 1894 to 1895. A proof that uses its result | (31.61)–(31.120) | Product form and detailed balance. Ends with the assumption named. |
| 31.3 | Oxford, Dublin and Vienna, August 1894 to July 1895. “What the H-theorem proves” | (31.121)–(31.180) | The letters, the curve, the dice. Ends with the weakest point. |
| 31.4 | Vienna, September 1895. The minimum theorem and its assumption | (31.181)–(31.240) | The proof. Ends with a theorem of probability in one case. |
| 31.5 | Lübeck, September 1895. Energy without atoms | (31.241)–(31.300) | The cycle argument. Ends in Berlin, December 1895. |
| 31.6 | Paris, 1889–1890, and Berlin, December 1895. Almost every motion returns | (31.301)–(31.360) | Recurrence. Ends with no time. |
| 31.7 | Vienna and Berlin, 1896. How long is a return? | (31.361)–(31.420) | Estimate, bound, finite models. Ends with no direction. |
| 31.8 | Vienna and Berlin, 1896–1898. The improbable beginning | (31.421)–(31.480) | The start; the two sentences; the question of Chapter 33. |

The heading of 31.3 changes Culverwell's word order. His sentence is “Will some one say exactly what the H-theorem proves?” Give it whole in the text.

## Shared results with fixed tags

The section named first proves the result and prints it in this form. The other sections cite the tag.

| Tag | Result | Premises |
|---|---|---|
| (31.1) | $S_B-S_A\ge\int_A^B\delta Q/T$ | (18.542); $A$ and $B$ equilibrium states joined by a reversible path; $T$ is the temperature of the boundary where $\delta Q$ enters |
| (31.2) | $\sum_iS_i$ does not decrease; it is constant only for a reversible process | (31.1) with no heat from outside; entropy additive over all bodies that take part; for the words on equality also bodies fixed by two variables with reversible paths, and Step 2 of §31.1 |
| (31.61) | number of collisions of one kind in $dt$ and unit volume: $f(\mathbf v)\,f(\mathbf v_1)\,\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1\,dt$ | molecular disorder; uniform in space; hard spheres; $\vartheta$ is the angle of $\mathbf g$ with the line of centers, $d\lambda$ the element of solid angle. For unlike molecules $f(\mathbf v)F(\mathbf v_1)$. For like molecules an integral over all pairs counts each collision twice |
| (31.62) | $ff_1=f'f_1'$ | $f$ steady; (31.61) for the motion before an instant of reversal and for the reversed motion after it. Reversal turns each collision into its inverse. $f(\mathbf v)=f(-\mathbf v)$ is not needed |
| (31.127) | $y=(A/n-1)^2$, window of $6n$ throws with $A$ ones | definition (the dice of 1895) |
| (31.129) | $\mathsf E[A\text{ after a shift of }6v\text{ throws}\mid A=2n]=2n-v$, forward and backward | independent throws; $0\le v\le n$ |
| (31.130) | slope of $y$ at the expected $A$: $-\tfrac13$ for small $v/n$, in both directions | (31.129); $x=$ (number of the throw)$/n$ |
| (31.190) | $\partial f/\partial t=\int(f'f_1'-ff_1)\,\sigma^2g\cos\vartheta\,d\lambda\,d^3v_1$ | (31.61) at all times; no force; uniform; one kind of molecule |
| (31.191) | $H=\int f\ln f\,d^3v$ | definition; $f>0$; finite integral |
| (31.193) | $\dfrac{dH}{dt}=-\dfrac14\int(f'f_1'-ff_1)\ln\dfrac{f'f_1'}{ff_1}\,\sigma^2g\cos\vartheta\,d\lambda\,d^3v\,d^3v_1\le0$ | (31.190); convergence; derivative under the integral |
| (31.188) | the same for two kinds of molecule, with ½ for the unlike pairs and ¼ for each like pair | as (31.193) |
| (31.196) | $H(f)-H(M)=\int f\ln(f/M)\,d^3v\ge0$ | $M$ is the Maxwell law with the number, momentum and energy of $f$ |
| (31.194) | $\varphi+\varphi_1=\varphi'+\varphi_1'$ for all collisions $\Rightarrow\varphi=a+\mathbf b\cdot\mathbf v+c\,v^2$ | $\varphi$ with a continuous gradient; every direction of $\mathbf g'$ occurs; two or three dimensions |
| (31.197) | $S=-k_{\rm B}VH+\text{const}$ | ideal monatomic gas in equilibrium; fixed $N$ |
| (31.241) | $\oint p\,dV=nR(T_2-T_1)\ln r\ne0$ | ideal gas, Carnot cycle, isothermal volume ratio $r$, $n$ in mol |
| (31.303) | $\mu(\Phi_tA)=\mu(A)$ | (28.421): autonomous equations with zero divergence. Hard spheres need a separate proof |
| (31.304) | of the regions $r_0,\Phi_\tau r_0,\dots,\Phi_{m\tau}r_0$ two overlap in positive volume if $(m+1)v_0>\mu(\Gamma)$ | (31.303); all regions stay in $\Gamma$; $0<v_0$, $\mu(\Gamma)<\infty$ |
| (31.308) | almost every point of a measurable set $A$ returns to $A$ infinitely often | $\mu(\Gamma)<\infty$; (31.303) for the step $\tau$ |
| (31.310) | a continuous $S$ on the states with $S(\Phi_tx)\ge S(x)$ for all $x$ and all $t\ge0$ is constant along almost every history | (31.308) and return near the start |
| (31.361) | $N_{\rm cell}=\dfrac{\pi^{d/2}a^d}{\Gamma_{\rm E}(d/2+1)}$ in units of the cell, $d=3(N-1)$ | cells of side 1 m/s; energy fixed, so $a^2$ is the sum of the squared speeds; the last molecule takes the rest |
| (31.363) | some states of $r_0$ return to $r_0$ within a time $\le\tau\mu(\Gamma)/v_0$ | (31.304); $\Phi_\tau r_0$ does not overlap $r_0$. Not a bound for one given state |
| (31.364) | urn: $P(k\to k-1)=k/N$, $P(k\to k+1)=(N-k)/N$, $\pi_k=2^{-N}\binom Nk$ | later model; steady chain |
| (31.367) | chance that a visit to $k$ is a peak, both neighbors lower: $(k/N)^2$ | (31.364), $k>N/2$, steady chain |
| (31.369) | mean number of steps from $k$ back to $k$: $1/\pi_k$ | (31.364) |
| (31.421) | $\mathsf E[k_{t\pm m}\mid k_t=k]-\tfrac N2=\bigl(1-\tfrac2N\bigr)^m\bigl(k-\tfrac N2\bigr)$ | (31.364), steady chain; both signs |
| (31.422) | $\mu(\Phi_t^{-1}\mathcal N)=\mu(\mathcal N)$: a rare set is as rare at each time | (28.126); a weight of the starts that the motion preserves |

$\Gamma_{\rm E}$ is Euler's gamma function; $\Gamma$ alone is the set of states. The symbol $\mathcal N$ is the set of nonuniform states of §28.3.

Rules for the assembly. Every episode has its own numbered notes and begins with its opening evidence. Declare a local use of a symbol in the paragraph and in the final symbol table. A section can use a letter of a source when it reads that source; it then says which letter of this table it stands for. The eight worked exercises are in `CH31-PLAN.md`, section 8. The last paragraph of 31.8 waits for decision 3 of the plan.
