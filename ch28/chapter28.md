## Chapter 28. Reversal and probability

Chapter 27 asked which variation increases the entropy of an isolated system, and derived how to find a stationary state subject to prescribed constraints. Its criterion does not assign chances to the microscopic states compatible with those constraints. The first step here is to reverse every velocity in a mechanical model. The last is to ask what the average of a set of systems has to do with the passage of one system through time.[^280-1]

> **Question.** If the equations permit a gas to return from an almost uniform distribution to a concentrated one, what makes one direction the ordinary course of events?

Maxwell's 1870 letter places the question in an exchange with John William Strutt. William Thomson set out the reversal in print in 1874. Loschmidt built it into the original conditions of a gravitational model. Boltzmann's answer in 1877 changes the question from what can occur to how many choices represent a given appearance of the gas. A later paper by Maxwell places that choice of statistical description beside the hypothesis about trajectories.[^280-2]


<figure id="fig28-1" class="fig drawn">
<a href="fig/timeline.svg"><img src="fig/timeline.svg" alt="Vertical timeline of the chapter from 1870 to 1879, from Maxwell’s letter to Strutt to the printing of his Cambridge paper." width="600" height="950"></a>
<figcaption><strong>Fig. 28.1.</strong> Modern reconstruction. The dated acts of this chapter. Entries known only to the year are drawn as bars across that year. Positions are to scale in time; the labels are spread to stay legible. </figcaption>
</figure>
### Starting quantities

Chapter 22 gives the molecular speed density and the ideal-gas relation between temperature and mean translational kinetic energy. Chapter 24 uses a chosen measure on colliding particles to prove an entropy inequality for an evolution of a density. This chapter keeps explicit which of those ingredients enters each statement. The mechanical map uses neither a density nor a thermodynamic temperature. The ensemble needs a measure, and an entropy comparison needs that measure and the class of permissible variations.

| Symbol | Quantity | Meaning or units |
|---|---|---|
| $q,p$ | Generalized positions and conjugate momenta | In the special case of straight Cartesian coordinates, $p_i=m_i v_i$. |
| $H,K,U$ | Hamiltonian, kinetic energy, bulk internal energy | J. Distinguish point values from ensemble averages and a total over the gas. |
| $\Phi_t,\mathcal R$ | Time evolution and momentum reversal | $\mathcal R(q,p)=(q,-p)$. |
| $m,M,N$ | Particle mass, total mass or count as declared, count of particles | Mass in kg, count dimensionless. |
| $T,\varepsilon,k_B,R$ | Absolute temperature, energy interval, Boltzmann and molar gas constants | K, J, J/K, J/(mol K). |
| $\beta$ | Reciprocal thermal energy | $1/(k_BT)$, in reciprocal joules. |
| $S,\Omega,W$ | Entropy, historical measure, number of ordered arrangements | J/K for $S$. The normalization and measure for $\Omega$ and $W$ are supplied at use. |
| $P,V,d,\rho$ | Pressure, volume, reference density, local density | Pa, m³, and relative or absolute density where specified. |
| $C_P,C_V,\gamma$ | Heat capacities with pressure or volume held fixed, and their ratio | Capacity basis specified where it changes. |

## 28.1 Glenlair and Edinburgh, 1870–1874. A simultaneous reversal

### Situation

<figure id="fig28-2" class="fig gallery">
<a href="img/strutt-1870-letter.jpg"><img src="img/strutt-1870-letter.jpg" alt="Maxwell to Strutt, Glenlair, 6 December 1870: the simultaneous reversal and the opening of the doorkeeper proposal. A page of the family edition of 1924, printed by the recipient’s son." width="1239" height="2100"></a>
<figcaption><strong>Fig. 28.2.</strong> Maxwell to Strutt, Glenlair, 6 December 1870: the simultaneous reversal and the opening of the doorkeeper proposal. A page of the family edition of 1924, printed by the recipient’s son. <a href="https://archive.org/details/lifeofjohnwillia0000thir/page/n66/mode/1up">R. J. Strutt, John William Strutt, Third Baron Rayleigh, p. 47</a></figcaption>
</figure>

<figure id="fig28-3" class="fig gallery">
<a href="img/strutt-reid-royal-society.jpg"><img src="img/strutt-reid-royal-society.jpg" alt="John William Strutt, Lord Rayleigh. Painting by George Reid (died 1913), undated; Royal Society." width="800" height="677"></a>
<figcaption><strong>Fig. 28.3.</strong> John William Strutt, Lord Rayleigh. Painting by George Reid (died 1913), undated; Royal Society. <a href="https://commons.wikimedia.org/wiki/File:George_Reid_(1841-1913)_-_John_William_Strutt_(1842%E2%80%931919),_3rd_Baron_Rayleigh_-_RS.9749_-_Royal_Society.jpg">Wikimedia Commons, George Reid (1841-1913) – John William Strutt (1842–1919), 3rd Baron Rayleigh – RS.9749</a></figcaption>
</figure>

On 6 December 1870 James Clerk Maxwell wrote from Glenlair to John William Strutt, the future Lord Rayleigh. The two were already exchanging letters: one from Glenlair is dated 18 May 1870, and another from Maxwell follows on 15 March 1871. “Many thanks for your two papers”, he wrote near the end. In a postscript he listed three changes made to his book on Strutt's advice, one of them a correction of sign. The letter opens by reversing every velocity in the world.[^281-1]

“If this world is a purely dynamical system, and if you accurately reverse the motion of every particle of it at the same instant, then all things will happen backwards to the beginning of things, the raindrops will collect themselves from the ground and fly up to the clouds”. Men would see their friends passing from the grave to the cradle. Maxwell then added: “The possibility of executing this experiment is doubtful, but I do not think it requires such a feat to upset the 2nd law of thermodynamics.”[^281-1]

His second way of getting heat to go the wrong way starts from a gas at uniform temperature, whose molecules nevertheless move with very different velocities. Put it into a vessel with two compartments and make a small hole in the wall between them. Appoint “a doorkeeper very intelligent and exceedingly quick, with microscopic eyes, but still an essentially finite being”. He lets fast molecules go from $A$ to $B$ and slow ones from $B$ to $A$. So $B$ may be warmed and $A$ cooled “without any expenditure of work”. Maxwell compared the doorkeeper to a pointsman on a railway, and drew his moral: “The 2nd law of thermodynamics has the same degree of truth as the statement that if you throw a tumblerful of water into the sea, you cannot get the same tumblerful of water out again.”[^281-1]

The two proposals in the letter differ in kind. The doorkeeper acts again at each molecule, although Maxwell adds that he does “not see why even intelligence might not be dispensed with and the thing made self-acting.”[^281-1] In the rain example there is a single intervention, and once made it is supposed to suffice for the rest of the history.

On Monday 16 February 1874 Sir William Thomson was in the chair at the Royal Society of Edinburgh. His own communication on the dissipation of energy was item 9. The account that he signed appeared in *Nature* on 9 April. It opens with a definition: “In abstract dynamics an instantaneous reversal of the motion of every moving particle of a system causes the system to move backwards, each particle of it along its old path, and at the same speed as before when again in the same position”. In the language of mathematics, he adds, a solution remains a solution when $t$ is changed into $-t$. In physical dynamics this perfect reversibility fails, and he lists why: friction of solids, imperfect fluidity of fluids, imperfect elasticity, conduction of heat, diffusion, chemical change, radiation and more. He had drawn the theory of the dissipation of energy from these failures twenty-three years earlier, and communicated it to the same Society in 1852.[^281-2]

His question is what becomes of the failures if every agency in the list is itself molecular motion. “If, then, the motion of every particle of matter in the universe were precisely reversed at any instant, the course of nature would be simply reversed for ever after.” The bubble of foam at the foot of a waterfall would reunite and climb the fall, and boulders would recover from the mud the material needed to rebuild them. He sets aside what this would mean for living things and turns to the case of matter uninfluenced by life. He takes a bar of metal, varnished so that no heat enters or leaves, with one half at one temperature and the other half at another. The temperatures draw together, “but never in any finite time attaining perfectly” to uniformity. For the reversal itself he passes from the bar to a gas. Suppose one waited until a difference of temperature in it could scarcely be detected. Which change, made just once, would suffice to restore the difference?[^281-3]


<figure id="fig28-4" class="fig gallery">
<a href="img/thomson-annan-c1900.jpg"><img src="img/thomson-annan-c1900.jpg" alt="William Thomson, Lord Kelvin, beside his marine compass binnacle. Photograph by T. &amp; R. Annan &amp; Sons, about 1900, restored by Adam Cuerden." width="1160" height="1500"></a>
<figcaption><strong>Fig. 28.4.</strong> William Thomson, Lord Kelvin, beside his marine compass binnacle. Photograph by T. &amp; R. Annan &amp; Sons, about 1900, restored by Adam Cuerden. <a href="https://commons.wikimedia.org/wiki/File:Sir_William_Thomson,_Baron_Kelvin_by_T._%26_R._Annan_%26_Sons.jpg">Wikimedia Commons, Sir William Thomson, Baron Kelvin by T. &amp; R. Annan &amp; Sons</a></figcaption>
</figure>
### Work

#### Which data have to change

<figure id="fig28-5" class="fig gallery">
<a href="img/thomson-1874-opening.jpg"><img src="img/thomson-1874-opening.jpg" alt="The first page of William Thomson’s signed article in Nature, 9 April 1874, with the abstract reversal argument in the lower half." width="1320" height="1903"></a>
<figcaption><strong>Fig. 28.5.</strong> The first page of William Thomson’s signed article in Nature, 9 April 1874, with the abstract reversal argument in the lower half. <a href="https://archive.org/details/paper-doi-10_1038_009441c0/page/n0/mode/1up">Nature 9, p. 441</a></figcaption>
</figure>

**Thomson’s mechanical argument.** In abstract dynamics, he says, each particle can retrace its path with its old speed at each position. In his gas example he waits for approximate equality of temperature, reverses every motion and waits again for an interval equal to the first. The unequal temperatures return. A thermometer reading at the instant of reversal would have given no warning of the change in prospect. The kinetic energies, even those of the individual particles, did not change when the velocities changed sign.[^281-3]

**Exact reversal under stated forces.** Let $q_i,p_i$ be Cartesian position and momentum for particle $i$ of mass $m_i>0$. Assume a unique evolution $\Phi_t$ on the intervals in question, with fixed forces $F_i$ depending on the entire configuration $q$. The equations and the operation $\mathcal R$ are

$$\dot q_i=p_i/m_i,\qquad \dot p_i=F_i(q),\qquad
\mathcal R(q,p)=(q,-p). \tag{28.1}$$

For an original history $0\le t\le\tau$, take as new initial data $q(\tau),-p(\tau)$. A candidate for the second history at elapsed time $s$ is

$$q_i^{\rm r}(s)=q_i(\tau-s),\qquad
p_i^{\rm r}(s)=-p_i(\tau-s). \tag{28.2}$$

Its starting data are the prescribed ones. Differentiation gives one minus sign in the first equation and two in the second,

$$\begin{aligned}
\frac{d q_i^{\rm r}}{ds}&=-\dot q_i(\tau-s)=p_i^{\rm r}/m_i,\\
\frac{d p_i^{\rm r}}{ds}&=\dot p_i(\tau-s)=F_i(q^{\rm r}).
\end{aligned}\tag{28.3}$$

Uniqueness therefore identifies (28.2) with the actual solution for those data. At $s=\tau$ the positions are $q(0)$ and the momenta are $-p(0)$. In operator form,

$$\Phi_\tau\mathcal R\Phi_\tau=\mathcal R,\qquad
\mathcal R\Phi_\tau=\Phi_{-\tau}\mathcal R. \tag{28.4}$$

The second equality follows by applying the inverse flow on the left. A second reversal would restore the entire phase point. It is unnecessary if the bodies all started at rest.

The proof extends to a differentiable autonomous Hamiltonian with unique solutions and $H(q,-p)=H(q,p)$. In Hamilton’s equations $\dot q=\partial_pH$ is odd and $\dot p=-\partial_qH$ even in $p$, precisely the two parities in (28.3). At a fixed smooth wall a specular impact sends velocity $v$ to $Jv=v-2(v\cdot n)n$ for unit normal $n$. Its normal component changes sign and the tangential part stays fixed, so $J(-Jv)=-v$. For a smooth elastic pair use the same reflection on the relative velocity and leave the centre-of-mass velocity fixed during impact. Reversing both velocities then undoes that impact as well. These rules extend the proof across a finite succession of isolated transverse impacts. Simultaneous contacts or lasting support at a wall require a specified contact law.[^281-4]

An imposed drag force $-b v$ with $b>0$ changes sign where the second equation of (28.3) requires the force to stay fixed. So does the magnetic force on a moving charge if the imposed field stays fixed. Reversal of the field as well as the velocity restores the magnetic force. The required preparation depends on what the description leaves outside the system.

#### What the bar records

**A conduction model.** For the bar itself Thomson invokes the approach to equality by conduction. To see how much of the mechanical information has gone, take a uniform bar of length $L$, with constant thermal diffusivity $\kappa>0$, insulated also at its ends. Let $u(x,t)$ be temperature minus the spatial mean. The heat equation and end conditions give

$$u_t=\kappa u_{xx},\qquad u_x(0,t)=u_x(L,t)=0. \tag{28.5}$$

Integration over the bar makes the mean constant. Start with temperatures $T_h>T_c$ on the left and right halves respectively. Take the solution smooth for $t>0$, approaching these initial data in mean square as $t$ tends to zero. Two integrations by parts, with the end derivatives of both $u$ and the cosine zero, give

$$\begin{aligned}
a(t)&=\frac1L\int_0^L u(x,t)\cos(\pi x/L)\,dx,\\
a'(t)&=-\kappa(\pi/L)^2a(t),\\
a(t)&=\frac{T_h-T_c}{\pi}\exp[-\kappa(\pi/L)^2t].
\end{aligned}\tag{28.6}$$

The initial coefficient follows by integrating the cosine separately over each half. This one component excludes exact uniformity at any finite time. For the approach to uniformity, integration by parts gives $d\int u^2\,dx/dt=-2\kappa\int u_x^2\,dx$, both integrals over the bar. Since $u$ has zero mean, it vanishes somewhere. Integrating $u_x$ from that point and applying Cauchy–Schwarz gives $|u(x,t)|^2\le L\int u_x^2\,dx$. Hence the mean square decreases at least as fast as its initial value times $\exp(-2\kappa t/L^2)$.

A reversal of velocities preserves a temperature profile inferred from kinetic energy. Restart (28.5) from that very profile and its coefficient $a$ goes on decaying. Restart the reversible particles with the prescribed momenta and the old profile comes back. The data of the conduction equation contain no variable specifying which of the two sets of momenta was used.[^281-5]

#### How often would a jar look separated?

<figure id="fig28-6" class="fig gallery">
<a href="img/thomson-1874-signature.jpg"><img src="img/thomson-1874-signature.jpg" alt="The end of Thomson’s article: the appendix with the probability calculation and the signature." width="1320" height="1903"></a>
<figcaption><strong>Fig. 28.6.</strong> The end of Thomson’s article: the appendix with the probability calculation and the signature. <a href="https://archive.org/details/paper-doi-10_1038_009441c0/page/n3/mode/1up">Nature 9, p. 444</a></figcaption>
</figure>

**Thomson’s placement model.** A sealed glass jar of air holds, in his round numbers, $2\times10^{12}$ molecules of oxygen and $8\times10^{12}$ of nitrogen. “If examined any time in the infinitely distant future”, he asks, what are the odds against finding all the oxygen and none of the nitrogen in one stated fifth of the volume? His appendix states the assumption first. The sphere within which a molecule acts on its neighbours is infinitely small compared with the distance between them, so that the chance that one molecule is in a part $A$ of the vessel is $a/(a+b)$, “however many or few other molecules there may be in $A$ at the same time”. Imagine taking one look at the jar. Ignore excluded volume, and suppose each molecule has a uniform position independent of all the others. Call the two volumes $a,b$ and put $r=a/(a+b)$. Of $n$ molecules of one species, the probability that $i$ specified molecules are in the first portion and the rest in the second is $r^i(1-r)^{n-i}$. Choosing the $i$ labels gives $n(n-1)\cdots(n-i+1)$ choices in order, with $i!$ orders for each set. The events for different sets are disjoint. Thus

$$P_i=\binom ni r^i(1-r)^{n-i},\qquad
\frac{P_{i+1}}{P_i}=\frac{n-i}{i+1}\frac r{1-r}. \tag{28.7}$$

Thomson prints this ratio of successive terms; on the right of his line stands $T_{i+1}$ where $T_i$ is meant. For $0<r<1$ the ratio exceeds one exactly when $i<(n+1)r-1$. If $nr$ is an integer, the unique maximum is at $i=nr$. Thomson’s two counts, $N_O=2\times10^{12}$ and $N_N=8\times10^{12}$, both have this property for $r=1/5$.[^281-6]

Complete separation in the specified direction requires two extreme terms. Their product and its common logarithm give

$$\begin{aligned}
P_{\rm sep}&=(1/5)^{N_O}(4/5)^{N_N}
 =\frac{2^{26\times10^{12}}}{10^{10^{13}}},\\
\log_{10}(1/P_{\rm sep})&=(10-26\log_{10}2)\,10^{12}\\
&=2\,173\,220\,112\,736.4889\ldots
\end{aligned}\tag{28.8}$$

The integer part of the reciprocal would need $2\,173\,220\,112\,737$ decimal digits. But even the **most probable exact count** for each species gives a small probability when the two are demanded together.

**Approximation at the maximum.** Thomson applies Stirling’s formula. We need its constant, since it survives in a point probability. Here is a derivation with a bound on the error. Write $d_n=\log(n!)-(n+\tfrac12)\log n+n$, using natural logarithms for $n\ge1$. For $x=1/(2n+1)$, integration of the geometric series for $1/(1-x^2)$ gives

$$\begin{aligned}
d_n-d_{n+1}
 &= (n+\tfrac12)\log(1+1/n)-1\\
 &=\sum_{j\ge1}\frac{x^{2j}}{2j+1}
 <\frac{x^2}{3(1-x^2)}=\frac1{12n(n+1)}.
\end{aligned}\tag{28.9}$$

The differences are positive with summable upper bounds. Thus $d_n$ has a finite limit $c$, with $0<d_n-c<1/(12n)$. To evaluate $c$, put $I_j=\int_0^{\pi/2}\sin^j x\,dx$. Integrating one sine factor by parts gives $I_j=(j-1)(I_{j-2}-I_j)$ for $j\ge2$. Starting with $I_0=\pi/2$ and $I_1=1$, multiplication of the successive ratios gives, for $B_n=\binom{2n}{n}/4^n$,

$$I_{2n}=\frac{\pi}{2}B_n,\qquad
I_{2n+1}=\frac{1}{(2n+1)B_n}. \tag{28.10}$$

Since $I_{2n+1}\le I_{2n}\le I_{2n-1}$ and $I_{2n-1}/I_{2n+1}=(2n+1)/(2n)$, the ratio $I_{2n}/I_{2n+1}$ tends to one. Equation (28.10) gives $B_n\sim1/\sqrt{\pi n}$. Substituting the definition of $d_n$ into $B_n$ gives instead $\sqrt{2/n}\exp(d_{2n}-2d_n)$. Comparing the limits yields $e^c=\sqrt{2\pi}$, hence

$$n!=\sqrt{2\pi n}\,(n/e)^n e^{\epsilon_n},
\qquad 0<\epsilon_n<\frac1{12n}. \tag{28.11}$$

Put $i=nr$ in (28.7). The powers $i^i(n-i)^{n-i}$ cancel $n^n r^i(1-r)^{n-i}$ and the factors exponential in $n$ cancel as well. The square roots and remainders give

$$P_{nr}=\frac{\exp(\epsilon_n-\epsilon_{nr}-\epsilon_{n(1-r)})}
{\sqrt{2\pi n r(1-r)}}. \tag{28.12}$$

Thus for both species together the reciprocal of the probability of exactly proportional occupancy is, to leading order,

$$\frac{1}{P_{\rm prop}}\simeq
2\pi r(1-r)\sqrt{N_O N_N}
\simeq 4.02124\times10^{12}. \tag{28.13}$$

Before rounding, the error in the natural logarithm is bounded by $(1+1/r+1/(1-r))(1/N_O+1/N_N)/12<4\times10^{-13}$. Thomson prints $4021\times10^9$ to one. A range of counts would require adding their probabilities. Neither of his numbers tells us how long a given jar has to be watched. That would require knowing how the configurations at different times are related.[^281-7]

#### What the article claims beyond the appendix

The appendix counts placements at one look. The body of the article goes further, and speaks of how likely an unequal state is and of how often it comes. The statements deserve to be separated, because they need different assumptions.

**The demons' orders.** Before the reversal Thomson stations on the surface between the hot and cold parts “an army of Maxwell’s ‘intelligent demons’”. In a jar of gas each demon guards a small area and turns molecules back or lets them through according to orders. One set of orders lets 100 chosen molecules cross from $A$ into $B$, while a greater number, “having among them less energy but equal momentum”, cross from $B$ to $A$. Let one such exchange carry $m>100$ molecules of total kinetic energy $E_2$ into $A$ and remove 100 molecules of total energy $E_1$. For a dilute gas of point molecules in two equal volumes $V$,

$$\Delta N_A=m-100,\qquad\Delta U_A=E_2-E_1,\qquad
P_A=\frac{2U_A}{3V},\qquad T_A=\frac{2U_A}{3N_Ak_B}. \tag{28.14}$$

Thomson requires the pressure to stay the same in $A$ and $B$. By the third relation in (28.14) that holds after every exchange, from an equal start, only if $E_1=E_2$. The words quoted say “less energy”. Read as a statement about the totals, they give $E_2<E_1$, and the pressures then differ. They are consistent with equal pressure if they mean less energy for each molecule, with equal totals. With that reading, after $\ell$ exchanges from $N_0$ molecules at temperature $T_0$ on each side,

$$\begin{aligned}
&N_A=N_0+\ell(m-100),\quad N_B=2N_0-N_A,\\
&T_A=T_0\frac{N_0}{N_A},\quad T_B=T_0\frac{N_0}{N_B},\quad P_A=P_B.
\end{aligned}\tag{28.15}$$

$A$ grows dense and cold, $B$ thin and hot, as the article says. The last clause of his sentence prints “equal temperature in A and B”, where the argument requires equal pressure.[^281-8]

**Without demons, a large difference is improbable.** Thomson states that after a sufficiently long time “the probability of the difference of energy exceeding any stated finite proportion of the whole energy in either is very small”. The article gives no proof. Here is one for his placement model. Let $N$ molecules have fixed kinetic energies $e_a$, with sum $U$, and let each be in one half of the vessel or the other independently with equal chances. Put $\sigma_a=\pm1$ according to the half and $D=\sum_a\sigma_ae_a$, the difference of the energies of the halves. For any real $x$,

$$\cosh x=\sum_{k\ge0}\frac{x^{2k}}{(2k)!}\le\sum_{k\ge0}\frac{(x^2/2)^k}{k!}=e^{x^2/2}, \tag{28.16}$$

since $(2k)!\ge2^kk!$. By independence the mean of $e^{tD}$ is $\prod_a\cosh(te_a)\le\exp(t^2\sum e_a^2/2)$. The probability that $D>\delta U$ cannot exceed the mean of $e^{t(D-\delta U)}$ for $t>0$, because that quantity is nonnegative everywhere and at least 1 where $D>\delta U$. Choosing $t=\delta U/\sum e_a^2$ to make the bound smallest, and adding the equal chance of the other sign,

$$\Pr\bigl(|D|>\delta U\bigr)\le2\exp\!\left(-\frac{\delta^2U^2}{2\sum_ae_a^2}\right). \tag{28.17}$$

For energies drawn from Maxwell's distribution, $e=k_BT\,\chi/2$ where $\chi$ is a sum of three squared standard normal variables. It has mean $\tfrac32k_BT$ and mean square $\tfrac{15}{4}(k_BT)^2$. For large $N$ the averages of $e_a$ and $e_a^2$ approach these values, so $U^2/(N\sum e_a^2)$ approaches $3/5$, and the exponent of the bound divided by $N$ approaches $-3\delta^2/10$. The bound is then about $2e^{-3N\delta^2/10}$. “Nine-tenths” of the energy in one half is $\delta=0.8$, for which the exponent is $-0.192N$. “Six-tenths” is $\delta=0.2$, with exponent $-0.012N$. At $N=10^4$ the two bounds are $2e^{-1920}$ and $2e^{-120}$. Two upper bounds do not compare two probabilities. The second also needs a lower bound. Let $\mathsf H$ be the $h=\lfloor0.2N\rfloor+1$ molecules of largest energy. Their mean energy is at least $U/N$, so their total exceeds $0.2U$. With chance $2^{-h}$ all of them are in the first half. By symmetry the signed sum of the other energies is then nonnegative with chance at least $\tfrac12$, so that $D>0.2U$. Counting both signs,

$$\Pr(|D|>0.2U)\ge2^{-h}\ge2^{-(0.2N+1)}.$$

Since $0.2\log2=0.1386$ is less than $0.192$, division of the upper bound for nine-tenths by this lower bound gives, for large $N$ and the Maxwell energies, a ratio of at most about $4e^{-(0.192-0.1386)N}=4e^{-0.0534N}$. At $N=10^4$ this is about $4e^{-534}$. Thomson's judgment that the first happens enormously less often than the second is therefore correct for the probabilities at one look.[^281-9]

**Coming back.** He also asserts that if any finite number of perfectly elastic molecules be left long enough in a rigid vessel, such an inequality “must happen over and over again”. A modern argument gives a related statement. Let $\mathsf X$ be the set of states with the given energy, of finite measure $\mu$, and let $\mathcal T$ be the motion over a fixed time, which preserves $\mu$ (§28.8 derives this property for smooth forces, and for flat walls with free motion near them, with a steep smooth repulsion in place of each contact between balls or with a curved wall). Take a set $\mathsf A$ of states and let $\mathsf B$ be those states of $\mathsf A$ that never return to $\mathsf A$ at any later multiple of that time. No two of the sets $\mathsf B,\mathcal T^{-1}\mathsf B,\mathcal T^{-2}\mathsf B,\ldots$ overlap: a common point of the $j$th and $k$th, $j<k$, would give a point of $\mathsf B$ that returns to $\mathsf B$ after $k-j$ steps. All have measure $\mu(\mathsf B)$, so for every $n$

$$n\,\mu(\mathsf B)\le\mu(\mathsf X)<\infty,\qquad\text{hence}\quad\mu(\mathsf B)=0. \tag{28.18}$$

Almost every start in $\mathsf A$ returns to $\mathsf A$. Apply (28.18) with $\mathcal T^k$ in place of $\mathcal T$, for each $k$. Almost every start in $\mathsf A$ then returns after arbitrarily long times, and so infinitely often. This is less than Thomson's sentence. It returns a state to a region that it has already occupied. It does not take a gas that starts uniform into the region where nine-tenths of the energy is in one half. That further step needs a premise about which regions one history visits.

**A thousand years and a million.** Of the iron bar he says that it is very improbable that in 1,000 years one half will of itself become warmer than the other by a degree, that the chance of its happening before a million years pass is 1,000 times as great, and “that it certainly will happen in the course of some very long time”. Suppose the history could be cut into independent periods of 1,000 years, each with the same small chance $p$. The chance of at least one occurrence in $k$ periods is $1-(1-p)^k$. Induction on $k$ and inclusion and exclusion give

$$kp-\binom k2p^2\le1-(1-p)^k\le kp. \tag{28.19}$$

With $k=1000$ the factor is 1,000 to within a relative error below $500p$. The independence of the periods is an assumption of this reconstruction. A deterministic gas does not supply it. Thomson adds that with the varnish removed and the number of molecules in the universe taken as infinite, one half of the bar will never become warmer than the other except through external sources of heat or cold.[^281-10]

**An imperfect reversal.** A finite gas reversed with small errors will still, he says, pass for a time to more unequal states, and “the greater the number of molecules, the shorter will be the time during which the disequalising will continue”. The article offers no calculation of that time, and none is supplied here. The identity (28.4) concerns an exact reversal only.

### Consequence

<figure id="fig28-7" class="fig gallery">
<a href="img/tait-reid-nationalgalleries.jpg"><img src="img/tait-reid-nationalgalleries.jpg" alt="Peter Guthrie Tait. Painting by George Reid (died 1913), undated; National Galleries of Scotland." width="554" height="800"></a>
<figcaption><strong>Fig. 28.7.</strong> Peter Guthrie Tait. Painting by George Reid (died 1913), undated; National Galleries of Scotland. <a href="https://commons.wikimedia.org/wiki/File:George_Reid_(1841-1913)_-_Professor_Peter_Guthrie_Tait_(1831%E2%80%931901),_Physicist_-_PG_600_-_National_Galleries_of_Scotland.jpg">Wikimedia Commons, George Reid (1841-1913) – Professor Peter Guthrie Tait (1831–1901) – PG 600</a></figcaption>
</figure>

Thomson went on record with the possibility of an unequal distribution returning after apparent equalization. On 27 January 1876 Josef Loschmidt presented a paper in Vienna with a particularly economical choice of initial data. All his atoms were at rest. In his example just one of them starts at the top of a vessel. If the operation (28.2) worked, even a second reversal would be superfluous. What could a column of gas under gravity tell an observer about the choice of initial data? Section 28.2 takes up Loschmidt’s diagram.[^281-11]

## 28.2 Vienna, 27 January 1876. A column under gravity

### Situation

The man who imagined one atom raised to the top of a vessel had worked with Boltzmann. On 10 March 1870 the Vienna Academy received Josef Loschmidt's experiments on the diffusion of gases. Below the table of its trial runs Loschmidt wrote: “Bei diesen Vorversuchen hatte ich mich der thätigen Unterstützung des Hern Dr. L. Boltzmann zu erfreuen” (in this book's translation, “In these preliminary trials I had the benefit of Dr L. Boltzmann's active assistance”).[^282-1] A published inventory of Boltzmann's correspondence lists a letter from him to Loschmidt, sent from Vienna on 25 November 1875, 63 days before the gravity paper was presented. The entry gives the writer, the recipient, the place and the date. The letter's text was not available for this book, and nothing is known here about its subject.[^282-2] Twenty years later, in a memorial address of 29 October 1895, Boltzmann spoke of Loschmidt as one of his dearest friends and told how the diffusion apparatus had once been sketched for him on a banknote (Chapter 23, §23.8). In the same address he recalled that Loschmidt had been much occupied with “die Idee des Umkehrens alles Geschehens” (“the idea of reversing everything that happens”, this book's translation). On another occasion, he said, Loschmidt had imagined tiny intelligent beings, like the doorkeeper of §28.1, that could separate the slow molecules of a gas from the fast ones. A lively quarrel between the two friends followed, and Stefan listened in silence.[^282-3] These are memories set down many years after the events. The passage gives no date for the quarrel and reports no exchange between the two men about the reversal of velocities.

The question of the column was older than the paper. Did a gas at rest under gravity settle at one temperature at every height, or did gravity leave the top colder than the bottom? On 23 October 1873 the journal *Nature* carried two signed pieces by Maxwell on it. One was a letter on the column, prompted by Principal Guthrie's correspondence in the same journal. The other was a short paper, “On the Final State of a System of Molecules in Motion Subject to Forces of Any Kind”. In the letter Maxwell wrote that “a far more direct and general method was suggested to me by the investigation of Dr. Ludwig Boltzmann”, gave the reference to Boltzmann's Vienna paper of 8 October 1868, and ended: “I am greatly indebted to Boltzmann for the method used in the latter part of the sketch of the general investigation”.[^282-4]

### Work

#### Maxwell's permanent state

<figure id="fig28-8" class="fig gallery">
<a href="img/maxwell-gravity-1873.jpg"><img src="img/maxwell-gravity-1873.jpg" alt="The first page of the printing of Maxwell’s paper on the final state in Nature, 23 October 1873, with its series of equations." width="1320" height="1840"></a>
<figcaption><strong>Fig. 28.8.</strong> The first page of the printing of Maxwell’s paper on the final state in Nature, 23 October 1873, with its series of equations. <a href="https://archive.org/details/paper-doi-10_1038_008537a0/page/n0/mode/1up">Nature 8, p. 537</a></figcaption>
</figure>

**The argument as printed.** Maxwell takes perfectly elastic molecules of several kinds in a vessel with elastic sides. Each kind is acted on by forces that have a potential, which may differ from kind to kind. “Forces of any kind” in the title must be read with that condition. For a permanent state he requires that as many pairs pass from the velocities $V_1,V_2$ to $V_1',V_2'$ as pass back. With $f_1,f_2$ the densities of velocities for two kinds, this is $f_1f_2=f_1'f_2'$. The only relation he uses between the velocities before and after is the conservation of kinetic energy. He concludes that the logarithm of each $f$ is linear in the square of the speed. In the symbols of his equation (12), the number of molecules of one kind, of mass $M$, in a cell of position and velocity is

$$dN=C(x,y,z)\,e^{AM|\mathbf v|^2}\,d\xi\,d\eta\,d\zeta\,dx\,dy\,dz,\qquad A<0,\tag{28.61}$$

where $\mathbf v=(\xi,\eta,\zeta)$. Maxwell's $M$ and $A$ are used with this meaning only here. $A$ is common to all kinds at one place, and it is not yet known to be the same at different places.[^282-5]

A named gap precedes (28.61). Momentum is conserved in a collision as well as energy. A common drift term, linear in $M\mathbf v$, also satisfies $f_1f_2=f_1'f_2'$, and the printed step from (8) to (9) does not discuss it. A vessel at rest removes the drift on physical grounds. The calculation below proves that the form (28.61) is stationary. It does not prove that no other stationary form exists.

**The step that fixes the temperature.** Take one vertical coordinate $z$, upward, and let the potential per unit mass be $\psi$. A molecule obeys $dz=v_z\,dt$ and $dv_z=-\psi'(z)\,dt$. In a permanent state the density is unchanged along this motion. Write $c=\log C$. Then

$$\frac{d}{dt}\bigl(c+AM|\mathbf v|^2\bigr)
=v_z\bigl[c'-2AM\psi'\bigr]+M|\mathbf v|^2v_z\,A'=0. \tag{28.62}$$

The first term inside the derivative is $v_zc'$, the change from moving to a new place. The second, $v_zMA'|\mathbf v|^2$, is the change of the coefficient over that move. The third, $2AMv_z\,dv_z/dt=-2AMv_z\psi'$, is the change of speed. The expression must vanish for every velocity. Fix a height and put $v_z\ne0$. If $|\mathbf v|^2$ is varied through horizontal components while $v_z$ stays fixed, the first term does not change and the second does. Hence $A'=0$, and then the remaining term gives

$$A=\text{constant},\qquad C(z)=C(0)\,e^{2AM[\psi(z)-\psi(0)]}. \tag{28.63}$$

The joint exponent is therefore $AM(|\mathbf v|^2+2\psi)$ plus a constant for each kind, which is Maxwell's (20). Each kind is distributed in height as if the others were absent. Maxwell remarks that this “agrees with Dalton's doctrine”. His conclusion about heat reads: “it follows that the temperature is everywhere the same, whatever forces act upon the molecules”.[^282-6]

**Two printed constants.** Equation (28.61) is a Gaussian in each velocity component with variance $1/(-2AM)$. Three components give

$$\left\langle \tfrac12M|\mathbf v|^2\right\rangle=\frac{3}{-4A},\qquad
\int e^{AM|\mathbf v|^2}\,d^3v=\left(\frac{\pi}{-AM}\right)^{3/2}. \tag{28.64}$$

The page prints $-3/(2A)$ for the mean kinetic energy, twice the value in (28.64). That printed number is the mean of $M|\mathbf v|^2$. Equation (21) of the paper prints $(-\pi/A)^{3/2}$, without the mass. Neither slip touches the argument about height. The missing factor $M^{-3/2}$ does not depend on $z$ and is absorbed into the constant for each kind, and the mean energy remains a fixed multiple of $1/(-A)$.[^282-7]


<figure id="fig28-9" class="fig gallery">
<a href="img/maxwell-katherine-1869.jpg"><img src="img/maxwell-katherine-1869.jpg" alt="Katherine Clerk Maxwell, 1869, cropped from a photograph of her and James Clerk Maxwell. Photographer unknown." width="149" height="172"></a>
<figcaption><strong>Fig. 28.9.</strong> Katherine Clerk Maxwell, 1869, cropped from a photograph of her and James Clerk Maxwell. Photographer unknown. <a href="https://commons.wikimedia.org/wiki/File:KatherineClerkMaxwell-1869.jpg">Wikimedia Commons, KatherineClerkMaxwell-1869</a></figcaption>
</figure>
#### Loschmidt's objection and his vessel

Loschmidt's paper, “Über den Zustand des Wärmegleichgewichtes eines Systems von Körpern mit Rücksicht auf die Schwerkraft”, was presented on Thursday 27 January 1876. Its target on these pages is an earlier work, Maxwell's “On the Dynamical Theory of Gases” of 1866–67, which Loschmidt cites in the *Philosophical Magazine* printing of 1868. A footnote on p. 137 names equations (22) and (23), the pair balance and the energy relation, on p. 187 of that printing. Loschmidt's complaint is that the distribution of velocities had been derived for molecules that move in straight lines between collisions, while gravity bends their paths into parabolas. “Man ist also nicht berechtigt”, he writes, to apply a law derived on the supposition that no external forces act to a problem whose whole point is to find the influence of gravity (“One is therefore not entitled”, this book's translation).[^282-8] Equations (28.62) and (28.63) include the force during the free flight. They are the kind of step the objection asks for, under the assumption that the density has the form (28.61) at each height.

He then builds an example. Figure 9 is a vessel $ABCD$ holding $n$ equal atoms of mass $m$, with elastic-sphere forces between atoms and walls and gravity as the only external force. This book writes $N$ for his $n$. One atom $m_1$ is lifted to the upper wall $AB$, “während die übrigen n—1 auf den Boden des Gefässes zerstreut in absoluter Ruhe liegen bleiben” (“while the remaining $n-1$ stay scattered on the floor of the vessel in absolute rest”, this book's translation). The first atom is let fall with initial velocity zero from the height $h$. The point of release is chosen so that $m_1$ strikes a second atom $m_2$ off centre. The kinetic energy $mgh$ is divided between them, both rise in parabolas, they fall back and strike others, until all $N$ atoms cross the vessel in all directions.[^282-9]

The initial condition fixes the total energy once and for all. With height $z$ measured from the floor, and as long as walls and collisions are elastic,

$$E=\sum_{i=1}^{N}\left(\tfrac12m|\mathbf v_i|^2+mgz_i\right)=mgh. \tag{28.65}$$

After a long time, Loschmidt says, a dynamical equilibrium is established. He defines it by a time average that is the same for every atom. Then he asks for the mean kinetic energy of the atoms *in a given horizontal plane*, and defines that mean over a large number $\mathcal N$ of atoms that pass through the plane:

$$\frac{mc^2}{2}=\frac1\tau\int_0^\tau\frac{mv^2}{2}\,dt,\qquad
\frac{m\bar v^2}{2}=\frac1{\mathcal N}\sum_{k=1}^{\mathcal N}\frac{mv_k^2}{2}. \tag{28.66}$$

The calligraphic $\mathcal N$ is this book's letter for the second count, printed as $N$ on the page. The two averages are taken over different sets: the first follows one atom through time, the second collects crossings of a level.[^282-10]

He argues from the top downward. In the uppermost layer the mean of the second kind must be zero, because one atom reaches height $h$ only if all the others lie motionless on the floor at that moment and that atom moves exactly vertically. He judges it very probable that, once $N$ is much larger than one, “niemals ein Atom an jene Grenze hinauf gelangen werde” (“no atom will ever get up to that boundary”, this book's translation). A lower plane then serves as the upper limit of what atoms reach. There the mean is again to be set to zero, so that in a thin layer of thickness $\Delta z$ just below it the mean takes “einen Werth von der Grössenordnung Δz” (“a value of the order of $\Delta z$”).[^282-11] The argument uses the fact that the atoms in this vessel share a limited store of energy. A distribution of the form (28.61) has no largest speed and no highest height.

#### The column at a fixed temperature

**The canonical column.** First take the case that (28.61) describes, in the notation of this chapter. Let a cylinder of cross-section $A_c$ and height $L$ hold a dilute gas of $N$ molecules, let $\beta=1/(k_BT)$ with $T>0$ constant, and set $\beta=-2A$, $\psi=gz$. The density of one molecule in height and velocity is proportional to

$$F(z,\mathbf v)=e^{-\beta mgz}\,e^{-\beta m|\mathbf v|^2/2},\qquad 0\le z\le L. \tag{28.67}$$

**It is stationary.** Along free fall,

$$v_z\,\partial_zF-g\,\partial_{v_z}F=\bigl(-\beta mgv_z+\beta mgv_z\bigr)F=0. \tag{28.68}$$

A wall sends a velocity to its mirror image without changing $z$ or the speed, so $F$ is unchanged there. An elastic collision between two molecules at essentially one height leaves the sum of their squared speeds unchanged, so the product of two factors (28.67) is unchanged. These three statements prove that the candidate is preserved by flight, walls and collisions of the idealized kind. They say nothing about whether a given starting state approaches it.

**The velocities at one height.** To describe the molecules at height $z$, divide $F$ by its integral over all velocities. Each component needs $\int_{-\infty}^{\infty}e^{-\beta mw^2/2}dw=\sqrt{2\pi/(\beta m)}$. The factor $e^{-\beta mgz}$ appears above and below and cancels:

$$f(\mathbf v\mid z)=\frac{F(z,\mathbf v)}{\int F(z,\mathbf w)\,d^3w}
=\left(\frac{\beta m}{2\pi}\right)^{3/2}e^{-\beta m|\mathbf v|^2/2}. \tag{28.69}$$

No $z$ remains. Each component has $\langle v_j^2\rangle=1/(\beta m)$, so the mean translational kinetic energy at every height is $3/(2\beta)=\tfrac32k_BT$.

**The number at each height.** Integrating (28.67) over velocities instead leaves $e^{-\beta mgz}$. The requirement $A_c\int_0^Ln(z)\,dz=N$ fixes the constant:

$$n(z)=\frac{N\beta mg}{A_c\,(1-e^{-\beta mgL})}\,e^{-\beta mgz}. \tag{28.70}$$

As $g\to0$ the denominator behaves as $A_c\beta mgL$, and $n$ tends to $N/(A_cL)$. The gravity column thus has a density that falls with height and a temperature that does not. With the pressure of a dilute gas, $P=nk_BT=n/\beta$, differentiation gives

$$\frac{dP}{dz}=\frac1\beta\frac{dn}{dz}=-mg\,n(z). \tag{28.71}$$

This is the balance of a thin slab: the pressure below exceeds the pressure above by the slab's weight per unit area. The fall of density is small in a laboratory. For a nitrogen molecule at 300 K the length $k_BT/(mg)$ is about 9.08 km, and over one metre the density falls by $1.10\times10^{-4}$ of its value.

#### The same column with a fixed total energy

Loschmidt's vessel is not at a prescribed temperature. It has the energy (28.65). The following calculation is this book's, and it needs an assumption that neither author states on these pages: every state of the $N$ atoms with total energy $E$ counts in proportion to its volume in positions and momenta. Treat the atoms as points, ignore their excluded volume, and let the vessel be at least $E/(mg)$ high, so that the ceiling is never decisive. For Fig. 9 that height is exactly $h$.

**The weight of one atom.** Let $\omega_N(E)$ be the measure, per unit energy, of the states of $N$ atoms with total energy $E$, the constant horizontal area omitted. For one atom a shell of momenta with kinetic energy between $K$ and $K+dK$ has volume $4\pi p^2dp=4\pi m\sqrt{2mK}\,dK$, since $K=p^2/(2m)$. At height $z$ the kinetic energy is $K=E-mgz$. Integrating over the heights where this is positive gives

$$\omega_1(E)=\int_0^{E/mg}4\pi m\sqrt{2m(E-mgz)}\,dz=a\,E^{3/2},\qquad
a=\frac{8\sqrt2\,\pi\sqrt m}{3g}. \tag{28.72}$$

**An integral needed for many atoms.** Write $\Gamma(\alpha)=\int_0^\infty x^{\alpha-1}e^{-x}dx$ for $\alpha>0$. In the product $\Gamma(\alpha)\Gamma(\gamma)$, a double integral over $x,y>0$, substitute $x=su$, $y=s(1-u)$, whose area element is $s\,ds\,du$. The integrand separates into $s^{\alpha+\gamma-1}e^{-s}$ and $u^{\alpha-1}(1-u)^{\gamma-1}$. Therefore

$$B(\alpha,\gamma)\equiv\int_0^1u^{\alpha-1}(1-u)^{\gamma-1}du
=\frac{\Gamma(\alpha)\Gamma(\gamma)}{\Gamma(\alpha+\gamma)}. \tag{28.73}$$

Integration by parts in $\Gamma$ also gives $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$.

**Many atoms.** Give the last atom the energy $\epsilon$ and the others $E-\epsilon$. Then $\omega_N(E)=\int_0^E\omega_{N-1}(E-\epsilon)\,\omega_1(\epsilon)\,d\epsilon$. The claim is

$$\omega_N(E)=\frac{[a\,\Gamma(5/2)]^N}{\Gamma(5N/2)}\,E^{5N/2-1}. \tag{28.74}$$

It equals $aE^{3/2}$ for $N=1$. If it holds for $N-1$, put $\epsilon=Eu$ in the integral. The powers of $E$ collect to $E^{5(N-1)/2-1}\,E^{3/2}\,E=E^{5N/2-1}$, and the integral over $u$ is $B\bigl(5/2,\,5(N-1)/2\bigr)$. Equation (28.73) cancels $\Gamma(5(N-1)/2)$ and turns $a\,E^{3/2}$ into the extra factor $a\,\Gamma(5/2)$. This proves (28.74) by induction.

**The marginal of one atom.** For $N\ge2$, fix one atom's height and momentum. The other $N-1$ must hold what is left. So the joint density of that atom is

$$\rho(z,\mathbf p)=\frac{\omega_{N-1}(W-K)}{\omega_N(E)}\ \propto\ (W-K)^{(5N-7)/2},\qquad
W=E-mgz,\quad K=\frac{|\mathbf p|^2}{2m}\le W, \tag{28.75}$$

and it vanishes when $K>W$. Height now enters the velocity distribution through its upper limit $W$, here an energy and not the count of arrangements of the chapter head. To integrate over momenta put $K=Wu$. The momentum element is proportional to $\sqrt K\,dK=W^{3/2}u^{1/2}du$, so

$$\begin{aligned}
&n(z)\ \propto\ W^{(5N-4)/2}=(E-mgz)^{(5N-4)/2},\\
&u=\frac KW\ \text{has density}\ \propto u^{1/2}(1-u)^{(5N-7)/2}.
\end{aligned}\tag{28.76}$$

The mean of $u$ is a ratio of two integrals (28.73), $B(5/2,q)/B(3/2,q)$ with $q=(5N-5)/2$. The relation $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$ reduces it to $(3/2)/(3/2+q)$. Hence the mean kinetic energy of an atom found at height $z$ is

$$\bar K(z)=\frac{3\,(E-mgz)}{5N-2}. \tag{28.77}$$

It falls in a straight line with height and reaches zero at $z=E/(mg)$. Call the depth below that level $\zeta$, Loschmidt's direction. Then $\bar K=3mg\,\zeta/(5N-2)$, and if a temperature is assigned by $\bar K=\tfrac32k_BT(\zeta)$,

$$T(\zeta)=\frac{2mg}{k_B(5N-2)}\,\zeta. \tag{28.78}$$

The chance that the atom is higher than $z$ follows from one more integration of (28.76): it is $(1-mgz/E)^{(5N-2)/2}$. At $z=h/2$ in the Fig. 9 vessel this is $2^{-(5N-2)/2}$. Loschmidt's judgment that atoms rarely visit the top is correct under this measure, although no finite height below $h$ is forbidden.

| $N$ | $n(h/2)/n(0)$ | $\bar K(0)/(mgh)$ | $\bar K(h/2)/(mgh)$ |
|---:|---:|---:|---:|
| 2 | $2^{-3}$ | 0.375000 | 0.187500 |
| 7 | $2^{-15.5}$ | 0.090909 | 0.045455 |
| 100 | $2^{-248}$ | 0.006024 | 0.003012 |
| 1000 | $2^{-2498}$ | 0.000600 | 0.000300 |

**What happens with many atoms.** The slope in (28.78) decreases as $1/N$. For nitrogen and a difference in height of one metre, $N=10$ gives $1.38\times10^{-3}$ K and $N=10^{22}$ gives $1.32\times10^{-24}$ K. To compare with the canonical column, give each atom the same average energy it has there, $\tfrac32k_BT$ of kinetic and $k_BT$ of potential energy in a tall vessel, so $E=\tfrac52Nk_BT$. Put $x=mgz/(k_BT)$ and $y=2x/(5N)<1$. From (28.76),

$$\log\frac{n(z)}{n(0)}=\frac{5N-4}{2}\log(1-y),\qquad
y\le-\log(1-y)\le\frac{y}{1-y}. \tag{28.79}$$

The bounds follow by comparing the integrand of $-\log(1-y)=\int_0^ydt/(1-t)$ with 1 and with $1/(1-y)$. Both $(5N-4)y/2$ and $(5N-4)y/[2(1-y)]$ tend to $x$ as $N$ grows with $x$ fixed. So $n(z)/n(0)\to e^{-mgz/k_BT}$, and (28.77) tends to $\tfrac32k_BT$ at every fixed height. The linear law of the finite vessel becomes the constant temperature of (28.69) in this limit.

This locates the difference between the two pictures. For a few atoms a fixed total energy makes speed and height compete, and the mean kinetic energy falls with height. For many, the competition for any one atom becomes negligible at any fixed height. The calculation does not show that the collisions of a given vessel carry it through the states with these frequencies. It assumes that weighting.

#### Two ways to sample a plane

Equation (28.66) averages over atoms that *cross* a plane. That is a different sample from the atoms found near the plane at one instant. During a short time $dt$, the atoms with vertical velocity $v_z$ that cross a level are those within the distance $|v_z|\,dt$ of it. A fast atom is therefore collected more often than its share at any instant:

$$\rho_{\rm cross}(\mathbf v\mid z)\ \propto\ |v_z|\,f(\mathbf v\mid z). \tag{28.80}$$

In the canonical column the horizontal components are unaffected and keep $\langle v_x^2\rangle=\langle v_y^2\rangle=1/(\beta m)$. For the vertical one,

$$\langle v_z^2\rangle_{\rm cross}
=\frac{\int_0^\infty w^3e^{-\beta mw^2/2}dw}{\int_0^\infty w\,e^{-\beta mw^2/2}dw}
=\frac{2}{\beta m}. \tag{28.81}$$

With $s=w^2$ the two integrals are multiples of $\int se^{-cs}ds=1/c^2$ and $\int e^{-cs}ds=1/c$, with $c=\beta m/2$. Adding the three components,

$$\text{per instant: }\ \frac{3}{2}k_BT,\qquad\text{per crossing: }\ 2k_BT. \tag{28.82}$$

The two differ by a factor $4/3$, and neither changes with height. In the fixed-energy vessel, the weight $|v_z|$ is a speed times a direction cosine. The direction integrates to a constant, and the extra power of speed turns the density of $u$ in (28.76) into $u(1-u)^{(5N-7)/2}$. The mean becomes

$$\bar K_{\rm cross}(z)=\frac{4\,(E-mgz)}{5N-1}, \tag{28.83}$$

which is again linear in height and tends to $2k_BT$ for large $N$. For $N=1$ it equals $E-mgz$, as it must for a single atom whose kinetic energy at each height is fixed. A claimed temperature difference must therefore state which of the two samples it uses. A comparison of one kind of average at the bottom with the other at the top would report a difference in a column that has none.

#### The proposed law and what became of it

On p. 140 Loschmidt puts forward a general law for the dependence of temperature on height, “wenn auch zunächst nur als Hypothese” (“even if at first only as a hypothesis”, this book's translation). He adds that it must seem questionable whether any such general law exists in nature. If one is to be set up on trial, he sees little choice but the law that has held in his special cases,

$$T_z=T_0+az, \tag{28.84}$$

with $T_0$ the absolute temperature at the highest boundary of the body, $z$ counted downward from there, and $a$ a constant depending on the atomic weight. He sees little prospect of an experimental test, since the computed differences would be hidden by differences from other sources.[^282-12]

Equation (28.78) has this form, with $T_0=0$ and $a=2mg/[k_B(5N-2)]$. The resemblance has a definite limit. The coefficient in (28.78) depends on the number of atoms as well as on their mass and tends to zero for a body of ordinary size. The calculation therefore supports a gradient in a vessel of a few atoms under an assumed weighting. It does not establish (28.84) for a gas or a solid.

The series continued, and Loschmidt's position changed in stages. This looks past the date of the episode. On 9 March 1876, in the second part, he set out to show that for a gas under external forces not only Maxwell's proof but the theorem itself must be rejected, starting from a treatment that S. H. Burbury had printed in *Nature* during a dispute with R. C. Nichols.[^282-13] The fourth part, presented on 5 July 1877, is more reserved. He states that he had aimed to show an effect of gravity on thermal equilibrium, that the proof could be carried out for certain systems such as crystals, and that for gases “ist ein solcher Nachweis bis jetzt nicht gelungen” (“such a proof has not succeeded up to now”, this book's translation). He then examines two papers by Boltzmann. His second conclusion is that equal temperature in all layers is not guaranteed by Boltzmann's formula, because one must assume in addition that the limits of the molecular velocities are the same throughout the gas: “Diese Annahme aber ist für Systeme mit wenig Molecülen unzulässig, für solche mit vielen nicht erwiesen” (“This assumption is inadmissible for systems with few molecules and not proven for those with many”).[^282-14] Equations (28.75) to (28.79) separate the two halves of that sentence under the fixed-energy weighting. With few atoms the limit $\sqrt{2(E-mgz)/m}$ does vary with height and affects the mean. With many, the limit still varies, but its effect on the distribution at a fixed height vanishes. By (28.75) the density of $\mathbf p$ at height $z$ is proportional to $(1-K/W)^{(5N-7)/2}$ for $K\le W$. With $E=\tfrac52Nk_BT$ one has $W=\tfrac52Nk_BT-mgz$ and $(5N-7)/(2W)\to1/(k_BT)$. The factor therefore tends to $e^{-K/(k_BT)}$, the Maxwell factor, at every height.

#### Turning the velocities round

The passage that has lasted is on p. 139, between the argument about the top layer and the proposed law. Loschmidt raises it against the belief that a stationary state, once reached, will keep itself for ever. He thinks that one may predict this with full confidence only for a short time. Suppose that in the vessel of Fig. 9 a time $\tau$ has passed, wholly sufficient to produce the stationary state, and that all atoms then suddenly take their velocities in the opposite direction. The state would at first still appear stationary. Gradually it would deteriorate, and after a further time $\tau$ “wären wir unfehlbar wieder bei unserem Anfangszustande angekommen” (“we would infallibly have arrived again at our initial state”, this book's translation). One atom $m_1$ would have absorbed the whole kinetic energy of the system and turned it into potential energy by rising to the upper wall, while all the others lay motionless in their old places on the floor.[^282-15]

Equations (28.2) to (28.4) prove this for smooth motion and isolated impacts. In Fig. 9 the initial momenta are all zero, so $\mathcal R$ leaves the initial point unchanged and the second reversal is not needed. One point does need care. An atom lying on the floor is in lasting contact with it, and an off-centre blow drives it into the floor at the instant of the collision. Two contacts then act at once, the case that §28.1 set aside. A specified contact law can be had by a small change of the figure.

**A two-atom version that can be run exactly.** Take $g=1$, $m=1$, let the side walls and ceiling be too far off to be reached, and measure heights of atomic centres above their lowest position. Let the lower atom hop on the floor with a height $\delta=8/225$ and meet the falling atom at the top of its hop, where it is for an instant at rest, as $m_2$ is in the figure. Let the distance between centres at contact be $D=127/1800$ and let the line of centres at impact be $\mathbf n=(3/5,4/5)$, from the lower atom to the upper. The upper atom is released from rest half a unit of height above the point of contact, so it arrives with speed 1 after one unit of time. Its distance from the other atom is larger than $D$ before that moment: their horizontal separation is $3D/5$, and their vertical separation exceeds $4D/5$. Equal masses exchange the velocity component along $\mathbf n$:

$$\mathbf v_1'=\mathbf v_1-j\,\mathbf n,\quad\mathbf v_2'=\mathbf v_2+j\,\mathbf n,\quad
j=(\mathbf v_1-\mathbf v_2)\cdot\mathbf n=-\tfrac45. \tag{28.85}$$

With $\mathbf v_1=(0,-1)$ and $\mathbf v_2=(0,0)$ this gives

$$\mathbf v_1'=\left(\tfrac{12}{25},-\tfrac{9}{25}\right),\qquad
\mathbf v_2'=\left(-\tfrac{12}{25},-\tfrac{16}{25}\right),\qquad
|\mathbf v_1'|^2+|\mathbf v_2'|^2=\tfrac{9}{25}+\tfrac{16}{25}=1. \tag{28.86}$$

The struck atom takes $16/25$ of the fall's kinetic energy. It reaches the floor $4/75$ time units later, and the other atom reaches floor level at $1/5$. Each floor impact reverses the vertical velocity. No further pair contact occurs up to half a unit after the collision. The state then is, in exact fractions,

| Atom | Horizontal position | Height | Horizontal velocity | Vertical velocity |
|:---:|---:|---:|---:|---:|
| 1 | $847/3000$ | $123/1000$ | $12/25$ | $13/50$ |
| 2 | $-6/25$ | $3149/15000$ | $-12/25$ | $37/150$ |

The horizontal position is measured from the lower atom's starting line. Negate the four velocity entries and run the same rules for $3/2$ time units. The events occur in the opposite order: the two floor impacts, the pair collision, then the lower atom's earlier hops. The run ends with the upper atom at rest at its release point, at height $74/125$, and the lower atom in the reversed phase of its hopping. All coordinates agree exactly, because the computation uses fractions and square roots of perfect squares. The total energy is $706/1125$ throughout. A computation in rounded decimals would return only approximately, and in a many-atom gas the errors can be expected to grow at each collision. Exactness is a property of the stipulated mechanics.

The energy of the two atoms makes the earlier sampling results concrete. The struck atom left the collision with the larger share and the falling atom with the smaller. A reversal at that moment sends both shares back into one atom.


<figure id="fig28-10" class="fig drawn">
<a href="fig/two-atom-reversal.svg"><img src="fig/two-atom-reversal.svg" alt="Heights and vertical velocities of two atoms against time. At time 1.5 all velocities are reversed and each height curve retraces itself as a mirror image." width="600" height="700"></a>
<figcaption><strong>Fig. 28.10.</strong> Modern reconstruction of the two-atom run of §28.2: two point centers in a plane with g = 1, m = 1, a contact distance D = 127/1800 and an elastic floor, computed from free fall and one collision, (28.85)–(28.86). Momenta are reversed at t = 1.5. The upper atom is back at rest at height 74/125 at t = 3. </figcaption>
</figure>
### Consequence

Maxwell's distribution is preserved by the column's dynamics and gives one temperature at all heights. Loschmidt's vessel begins at a state that such a distribution would give very little weight, and the mechanics runs from it and back to it. Nothing in the first result conflicts with the second: one concerns a distribution over many states, the other a single history. Under a fixed total energy a few atoms do show a mean kinetic energy that falls with height, and the effect vanishes for many.

Loschmidt ends the page with a wider claim. In any system the whole course of events must run backward if all velocities are momentarily reversed. The famous problem of undoing what has happened, he writes, has thereby received no solution but a simple formulation, the instruction “die momentanen Geschwindigkeiten aller Atome des Universums plötzlich umzukehren” (“suddenly to reverse the momentary velocities of all atoms in the universe”, this book's translation). The claim is conditional on forces that reverse, as §28.1 showed, and no observation accompanies it. An argument that concluded from the laws of motion alone that a gas must approach equilibrium would apply to the reversed state too. Boltzmann read it, and the Academy entered at its session of 11 January 1877 a reply, sent from Graz, that names Loschmidt and calls the idea “äusserst scharfsinnig erdacht” (“exceptionally penetrating”). Section 28.3 takes up that argument.[^282-16]

## 28.3 Vienna, January 1877. The exceptional initial condition

### Situation

<figure id="fig28-11" class="fig gallery">
<a href="img/boltzmann-fenzl-lithograph-1898.jpg"><img src="img/boltzmann-fenzl-lithograph-1898.jpg" alt="Ludwig Boltzmann. Lithograph by Rudolf Fenzl, 1898." width="448" height="647"></a>
<figcaption><strong>Fig. 28.11.</strong> Ludwig Boltzmann. Lithograph by Rudolf Fenzl, 1898. <a href="https://commons.wikimedia.org/wiki/File:Ludwig_Boltzmann_1898.jpg">Wikimedia Commons, Ludwig Boltzmann 1898.jpg</a></figcaption>
</figure>

The minutes of the second session of the Vienna Academy in 1877, on 11 January, enter a paper sent in from Graz: “Das c. M. Herr Prof. Ludwig Boltzmann in Graz übersendet eine Abhandlung” (“Corresponding member Prof. Ludwig Boltzmann in Graz sends in a paper”, this book's translation).[^283-1] The author had moved. A catalogue of the University of Graz dates to 18 August 1876 Boltzmann's second appointment there, to a chair of general and experimental physics, 146 days before the meeting.[^283-2] The paper offers remarks on several problems in the mechanical theory of heat. Its first problem is the specific heat of a liquid in contact with its saturated vapor. The second, which begins on p. 67, is Loschmidt's theorem.

Loschmidt's first paper on the column under gravity had been presented 350 days earlier. A third part followed the reply by 28 days, on 8 February 1877. So Boltzmann was answering a series still in progress, and he was selective. He took up one passage of it, the reversal of all velocities. He introduces the author by name and says why the page needs to be written out again:

> “Da dasselbe äusserst scharfsinnig erdacht ist und mir für das richtige Verständniss des zweiten Hauptsatzes von hoher Bedeutung zu sein scheint, an der bezeichneten Stelle aber eine mehr philosophische Einkleidung gefunden hat, in der es vielleicht manchem Physiker nur schwer verständlich sein wird, so will ich zunächst versuchen, es mit anderen Worten wiederzugeben.”

In this book's translation: “Since it is exceptionally penetrating in conception and seems to me of great importance for the correct understanding of the second law, but has been given a rather philosophical dress in the passage cited, in which many a physicist will perhaps find it hard to understand, I shall first try to restate it in other words.” The word “it” stands for “ein Bedenken”, a doubt about whether a purely mechanical proof of the second law is possible at all.[^283-3]

The doubt touched Boltzmann's own work. His paper of 1872 had followed a velocity distribution under a law of collisions and found a quantity that could only decrease (§24.6). The law multiplied two one-particle densities for each pair about to collide. The reply of January 1877 does not return to that product. It asks what any proof from mechanics could show if the starting state is left open.

### Work

#### The theorem in Boltzmann's words

**What a mechanical proof would have to prove.** Boltzmann supposes that all bodies are aggregates of material points and that the forces between them are functions of their relative positions. The second law, in the form he uses, says that $\int dQ/T\le0$ for all natural processes. To compute the integral one needs the law of force and also the initial positions and velocities. A purely mechanical proof would therefore have to show that the sign holds “wie immer die Anfangsbedingungen sein mögen” (“whatever the initial conditions may be”, this book's translation). He then lists the bodies that have to be counted in. They include everything that interacts with the bodies of interest, directly or through a second, third or fourth body. Strictly this means “alle materiellen Punkte des Universums” (“all material points of the universe”, this book's translation), since a set of bodies wholly unrelated to the rest cannot be made, although it can be conceived.[^283-4]

**The reversed state.** Let the process run from time $0$ to $t_1$. Now choose as initial conditions the positions reached at $t_1$ and the velocities reached at $t_1$ with opposite directions. Boltzmann calls such a state “gerade entgegengesetzt” (“exactly opposite”, this book's translation) to the one reached. The system goes back through all its earlier states, and an integral that was negative is now positive. Hence

> “Über das Vorzeichen dieses Integrales kann also nicht aus dem Wirkungsgesetze der Kräfte, sondern blos aus den Anfangsbedingungen ein Schluss gezogen werden.”

“About the sign of this integral, then, no conclusion can be drawn from the law of action of the forces, but only from the initial conditions” (this book's translation). He adds that in the world in which we live the integral is, as experience teaches, never positive, and that the ground for this too lies only in the initial conditions. A footnote states the condition on the forces. For a view of them in which reversal fails, “wie es z. B. eine dynamische sein könnte” (“as, for instance, a dynamical one could be”, this book's translation), the rest of the argument loses its application.[^283-5]

**A sophism of a particular kind.** Any attempt to prove the inequality from the forces alone must then fail. Boltzmann grants that the conclusion is seductive and at once calls it “ein interessantes Sophisma” (“an interesting sophism”, this book's translation). The word needs care. He does not say that the reversal is wrong. He goes on to locate the error in what is inferred from it. Before following him, the reversal itself can be stated with its conditions.

#### Which sign changes

Let $\Gamma$ be an invariant energy set for a Hamiltonian whose dependence on momenta is even. On the part of $\Gamma$ with a unique evolution, write $\Phi_t$ for the flow and $\mathcal R$ for momentum reversal. For a smooth force law, or a billiard with transverse isolated specular impacts, §28.1 gives

$$\mathcal R\Phi_t=\Phi_{-t}\mathcal R,\qquad \mathcal R^2=\operatorname{id}. \tag{28.121}$$

Follow $z(t)=\Phi_tz_0$ for time $\tau$. Use $z_R(0)=\mathcal Rz(\tau)$ as new initial data. Equation (28.121) gives the entire second history,

$$z_R(s)=\Phi_s\mathcal R\Phi_\tau z_0=\mathcal R\Phi_{\tau-s}z_0,\qquad 0\le s\le\tau. \tag{28.122}$$

The middle step moves $\mathcal R$ to the left through $\Phi_s$, which turns $\Phi_s$ into $\Phi_{-s}$, and then uses $\Phi_{-s}\Phi_\tau=\Phi_{\tau-s}$.

At a regular time a kinetic-temperature statistic $T(z)$ formed from squared velocities is unchanged by reversal. Suppose a path quantity has heat increment $\dot Q(z(t),t)\,dt$, and the reversed experiment retraces all parts of the joint mechanical history, including its source of heat. If the heat balance is odd under that replay, then $\dot Q_R(s)=-\dot Q(\tau-s)$ and $T_R(s)=T(\tau-s)>0$. These are the conditions on the coarse variables needed for a statement about that integral. At corresponding times they give

$$\int_0^\tau\frac{\dot Q_R(s)}{T_R(s)}\,ds=-\int_0^\tau\frac{\dot Q(\tau-s)}{T(\tau-s)}\,ds
=-\int_0^\tau\frac{\dot Q(t)}{T(t)}\,dt . \tag{28.123}$$

The change of variable is $t=\tau-s$. If the heat came from other interacting bodies their states must be included in $z$. Turning one body's velocities while leaving the other bodies as they were does not in general implement (28.122). That is the purpose of Boltzmann's footnote on the material points of the universe.

One difference from Chapter 18 has to be kept in view. Boltzmann writes the integral for a process without saying that it is closed. The inequality of Chapter 18 bounds $\oint\delta Q/T$ above by zero for a cycle, with the heat entering through the boundary at the boundary temperature. For an open process the bound uses the entropy difference between the ends. An integral from one endpoint to another may have either sign without any violation of the second law. The sign change (28.123) does produce a violation when the forward process is an irreversible cycle, whose integral is strictly negative. It also produces one when the forward process is open and strictly irreversible. There $\int\delta Q/T<\Delta S$. The replay then has $\int\delta Q/T>-\Delta S$, although its entropy change is $-\Delta S$. Boltzmann does not say on these pages which convention for the heat and which temperature he intends for an open process.

#### What cannot follow from the forces

Boltzmann says that a proof “muss also vergeblich sein” (“must then be futile”, this book's translation) if it ignores the initial conditions. The assertion can be made into a short theorem. It concerns any function of the state and does not mention heat.

**Theorem (no function rises on every history).** Let $S$ be a real function on $\Gamma$ that is unchanged by reversal, $S(\mathcal Rz)=S(z)$. Suppose that $S(\Phi_tz)\ge S(z)$ for every $z$ in $\Gamma$ and every $t\ge0$. Then $S$ is constant along every history.

**Proof.** Fix $z$ and $t>0$, and apply the hypothesis to the starting point $\mathcal R\Phi_tz$. After time $t$ this point has moved to $\Phi_t\mathcal R\Phi_tz=\mathcal Rz$, by (28.121). So $S(\mathcal Rz)\ge S(\mathcal R\Phi_tz)$. Evenness removes both reversals and gives $S(z)\ge S(\Phi_tz)$. Together with the hypothesis this is equality.

The theorem uses (28.121) and evenness only. It covers any count of molecules in cells, any function of squared speeds, and any entropy built from such data. A function that is not even escapes it: for free particles in unbounded space $\sum_i\mathbf q_i\cdot\mathbf p_i$ never decreases. An entropy built from positions and speeds is even, and for such a function two escapes remain. A law of increase may hold for most states rather than all of them, or it may hold for a description that is not a function of the exact state. Boltzmann takes the first.

#### The balls and the lottery

To show where the inference fails he takes the simplest case, “eine überaus grosse aber nicht unendliche Zahl absolut elastischer Kugeln” (“an exceedingly large but not infinite number of absolutely elastic balls”, this book's translation), in a closed vessel with immovable elastic walls and no external force. At the start the balls may be denser on the right than on the left, or faster above than below. A proof that they must with absolute necessity be uniformly mixed after a time $t_1$, whatever the start, cannot be given. For this one does not even need Loschmidt:

> “Dies lehrt schon die Wahrscheinlichkeitsrechnung selbst; denn jede noch so ungleichförmige Zustandsvertheilung ist, wenn auch im höchsten Grade unwahrscheinlich, doch nicht absolut unmöglich.”

“The calculus of probabilities itself already teaches this; for every distribution of states, however nonuniform, is not absolutely impossible, although improbable in the highest degree” (this book's translation). Each single uniform arrangement is as improbable as each single nonuniform one, “wie im Lottospiele jede einzelne Quinterne ebenso unwahrscheinlich ist wie die Quinterne 1, 2, 3, 4, 5” (“just as in the lottery every single set of five is as improbable as the set 1, 2, 3, 4, 5”, this book's translation). The uniform state is the likelier outcome only because there are many more uniform arrangements than nonuniform ones.[^283-6]

The lottery separates the chance of one draw from the chance of a class of draws. Take a drum with ninety numbers, a figure chosen for this example and not given by Boltzmann. The number of sets of five is $\binom{90}5=43\,949\,268$, and each has the same chance. There are 86 sets of five consecutive numbers. A draw that is not such a run is $511\,037$ times as frequent as one that is. The set 1, 2, 3, 4, 5 is one of the 86, and it is exactly as likely as any set named in advance.

The rest of p. 71 applies this to histories. It cannot be proved, he says, that a mixture must become uniform from every start. What can be proved is

> “dass unendlich vielmal mehr Anfangszustände nach Verlauf einer bestimmten längeren Zeit zu einer gleichförmigen, als zu einer ungleichförmigen Zustandsvertheilung führen und dass auch im letzteren Falle nach Verlauf einer noch längeren Zeit die Zustandsvertheilung wieder gleichförmig wird”

“that infinitely many times more initial states lead, after a certain longer time, to a uniform than to a nonuniform distribution of states, and that in the latter case too, after a still longer time, the distribution of states becomes uniform again” (this book's translation). Then comes the step in which Loschmidt's theorem changes sides. There are far more uniform than nonuniform states. So the states that follow, after time $t_1$, upon uniform ones are far more numerous than those that follow upon nonuniform ones. And it is the latter that, according to Loschmidt, have to be chosen as starting conditions if a nonuniform state is to appear after $t_1$. The theorem that produces the exceptional starts also shows how few they are.[^283-7]

#### The same choices counted

**The missing premise.** Boltzmann's step compares numbers of states before and after a motion. He speaks of numbers although positions and velocities vary continuously, and he does not say on these pages how states are to be counted. The step needs a count that the motion preserves. In modern terms, let $\mu$ be a probability on $\Gamma$ with

$$\mu(\Phi_tA)=\mu(A),\qquad\mu(\mathcal RA)=\mu(A)$$

for every admissible set $A$ and every $t$. On a regular bounded energy surface, with $H$ even in the momenta, the measure constructed in §28.8 has both properties. The hypothesis that a prepared gas is to be weighted by $\mu$ is separate from this theorem. It is a hypothesis about starts.

**Pairs of histories.** Let $A$ be the set of microscopic states that meet one macroscopic test, $B$ the set that meets another, and assume both are invariant under $\mathcal R$. For instance, the tests can specify numbers of particles in regions, or even moments of the velocities. Let

$$E_{A\to B}=\{z\in A:\Phi_\tau z\in B\},\qquad
E_{B\to A}=\{z\in B:\Phi_\tau z\in A\}. \tag{28.124}$$

The map $J_\tau=\mathcal R\Phi_\tau$ takes the first set into the second. If $z$ starts in $A$ and ends in $B$, $J_\tau z$ starts in $B$, because $B$ is invariant under $\mathcal R$. Equation (28.122) with $s=\tau$ gives its end as $\mathcal Rz\in A$. The same argument with the letters exchanged shows that $J_\tau$ takes the second set into the first. Moreover $J_\tau^2=\mathcal R\Phi_\tau\mathcal R\Phi_\tau=\Phi_{-\tau}\mathcal R\mathcal R\Phi_\tau=\operatorname{id}$, so this correspondence is one-to-one and onto. Invariance of $\mu$ under the two maps gives $\mu(E_{A\to B})=\mu(E_{B\to A})$. Taking conditional probabilities of the two transitions, with $0<\mu(A),\mu(B)$, now yields

$$\mu(B)\,\Pr(A\mid B;\tau)
=\mu(E_{B\to A})=\mu(E_{A\to B})
=\mu(A)\,\Pr(B\mid A;\tau). \tag{28.125}$$

The two path sets have equal measure, while the probability of a path given a macroscopic start uses the measure of its own starting set in the denominator. If $A$ has measure $10^{-6}$ and $B$ measure $0.9$, and three quarters of the chosen $A$ histories reach $B$ in time $\tau$, the corresponding chance starting in $B$ is $(3/4)10^{-6}/0.9=8.33\ldots\times10^{-7}$. A trajectory deliberately prepared in $J_\tau E_{A\to B}$ still returns.

**Boltzmann's step as a theorem.** Let $\mathcal N$ be the set of nonuniform states, under any test that ignores the signs of velocities, and $\mathcal U$ its complement. The starts that lead to $\mathcal N$ after time $t$ form the set $\Phi_t^{-1}\mathcal N$. By (28.121) and $\mathcal R\mathcal N=\mathcal N$ this equals $\mathcal R\Phi_t\mathcal N$, which is exactly the set of opposites of the states that follow upon nonuniform ones. This is the set Boltzmann describes. Its measure is

$$\mu(\Phi_t^{-1}\mathcal N)=\mu(\mathcal R\Phi_t\mathcal N)=\mu(\Phi_t\mathcal N)=\mu(\mathcal N). \tag{28.126}$$

So the proportion of all starts found nonuniform at time $t$ is the proportion of nonuniform states. The result is exact, and it holds at every time. It also shows that a “certain longer time” plays no part in it. The mixture of all starts is no more uniform at $t_1$ than it was at $0$. For starts that are uniform, division by $\mu(\mathcal U)$ gives a bound that is likewise independent of time,

$$\Pr(z_t\in\mathcal N\mid z_0\in\mathcal U)
=\frac{\mu(\mathcal U\cap\Phi_t^{-1}\mathcal N)}{\mu(\mathcal U)}
\le\frac{\mu(\mathcal N)}{\mu(\mathcal U)}. \tag{28.127}$$

A long stay in $\mathcal N$ is rare as well. Let $f_\Theta(z)$ be the fraction of the interval from $0$ to $\Theta$ which the history of $z$ spends in $\mathcal N$. Its average over $\mu$ is the time average of (28.126), hence $\mu(\mathcal N)$. If $c$ is a number between 0 and 1 and $G$ is the set of starts with $f_\Theta\ge c$, then $\mu(\mathcal N)=\int f_\Theta\,d\mu\ge c\,\mu(G)$. So

$$\mu\{z:f_\Theta(z)\ge c\}\le\mu(\mathcal N)/c. \tag{28.128}$$

If $\mu(\mathcal N)=10^{-12}$, at most one start in $10^{9}$ spends as much as a thousandth of any given period in $\mathcal N$.

**What the count leaves open.** Equations (28.126)–(28.128) speak about all starts, or about uniform ones. The case in which a law of approach is wanted is the other one. A gas is prepared in $\mathcal N$ and one asks for $\Pr(z_t\in\mathcal U\mid z_0\in\mathcal N)$. No bound follows, because $\mathcal N$ is the small set. A counterexample is at hand if the collisions are dropped. Let the balls be points that do not act on one another, in a rectangular box, and let every velocity be parallel to the partition. Give equal weight to all positions, and to the velocities a weight that depends only on the speed. The walls reflect as before. The motion and reversal preserve this measure, uniform arrangements predominate, and a gas that starts in the left half stays there. The same holds if a motion conserves any quantity that keeps the state in $\mathcal N$. For elastic balls of finite size an off-center collision turns such a velocity across the partition. The example therefore shows that the premises used so far do not suffice. It does not decide the case of Boltzmann's balls. The first half of Boltzmann's sentence on p. 71 is (28.126). Its second half, that a start which has led to a nonuniform state becomes uniform again after a still longer time, asserts for his balls what the count does not supply. A proof would need a property of the motion. This is the first gap in the argument. The second is the unnamed measure.

#### A gas whose returns can be counted

A model shows the theorem, the bound and the gap in numbers. It is this book's illustration. Take a ring of 12 cells and call cells $0,\dots,5$ the left half. A ball in cell $x$ with velocity $v$ moves to $x+v$, reduced modulo 12, at each tick. The velocity is one of $\pm1,\dots,\pm5$ and never changes. The balls pass through one another. One ball has 120 states, reversal changes the sign of $v$, and equal weight on all states is preserved by the motion and by reversal. Put $n=100$ balls on the ring.

Give every joint state equal weight. The number of balls in the left half then has the binomial law with chance $\tfrac12$. Call an arrangement even if this number lies from 40 to 60. The measure of the even set is $\mu(\mathcal U)=0.964800$, and that of its complement is $0.035200$. The set $A$ with all balls on the left has $\mu(A)=2^{-100}=7.89\times10^{-31}$.

Start in $A$ with the equal weight conditioned on $A$. The balls remain independent. Let $\sigma_t$ be the chance that one of them is in the left half after $t$ ticks. Counting the 60 states of a ball in the left half gives $\sigma_t$, and then

$$\Pr(\mathcal U\mid A;t)=\sum_{k=40}^{60}\binom{100}k\sigma_t^k(1-\sigma_t)^{100-k},\qquad
\Pr(A\mid\mathcal U;t)=\frac{2^{-100}}{\mu(\mathcal U)}\Pr(\mathcal U\mid A;t). \tag{28.129}$$

The second equation is (28.125).

| $t$ | $\sigma_t$ | $\Pr(\mathcal U\mid A;t)$ | $\Pr(A\mid\mathcal U;t)$ |
|---:|---:|---:|---:|
| 1, 3, 5, 7, 9, 11 | $1/2$ | 0.964800 | $7.89\times10^{-31}$ |
| 2, 6, 10 | $2/5$ | 0.537907 | $4.40\times10^{-31}$ |
| 4, 8 | $7/15$ | 0.922325 | $7.54\times10^{-31}$ |
| 12 | $1$ | 0 | 0 |

One tick after a start with all balls on the left, the chance of an even distribution is the same as for a gas chosen at random. The opposite passage, from an even distribution to all balls on the left, has a chance below $10^{-30}$ at every tick. The two columns differ by the ratio of the two measures. The mechanics is reversible and is the same in both.

The last line shows the gap. After 12 ticks each ball has gone round the ring $v$ times, and every start returns exactly. The certain return from $A$ after 12 ticks does not contradict (28.125), since the even set returns to itself at the same moment. A count of states says that the return cannot be typical of even starts. It cannot say when, or whether, an uneven start ceases to be uneven.

#### The remote past

Boltzmann draws a consequence that uses the symmetry between the two directions of time. Suppose a gas is found nonuniform now, although it has been left alone for a very long time. One has to conclude, he says, that much earlier it was uniform, “und der seltene Fall eintrat, dass sie allmälig ungleichförmig wurde” (“and that the rare case occurred in which it gradually became nonuniform”, this book's translation).[^283-8] In the present notation, let $A$ and $B$ be invariant under $\mathcal R$ and let $\mu$ weight the states of $A$. A state has $\Phi_{-t}z\in B$ exactly when $\Phi_t\mathcal Rz=\mathcal R\Phi_{-t}z\in B$. Since $\mathcal R$ maps $A$ onto itself and preserves $\mu$,

$$\Pr(z_{-t}\in B\mid z_0\in A)=\Pr(z_t\in B\mid z_0\in A). \tag{28.130}$$

Conditioned only on its present macroscopic state, a gas was as likely to be even at time $-t$ as it is to be even at time $t$. In the ring example the figures of the table hold for $t$ ticks before the start as well as for $t$ ticks after it.

A gas found in one half of a vessel in a laboratory is not treated in this way. A partition was there, and someone took it out. The inference uses knowledge of the past which $\mu$ conditioned on the present state does not contain. Boltzmann applies his symmetrical reading to the universe. If one traces its states into the infinitely remote past, he writes, one is as entitled to regard it as very probable that all temperature differences vanish there as in the remotest future. He ends with a reservation. To refer the second law to the calculus of probabilities perhaps makes its application to the whole universe appear “überhaupt höchst bedenklich” (“altogether most questionable”, this book's translation), however surely the laws of probability are confirmed in every experiment in the laboratory.[^283-9]

The same symmetry gives a statement about rises and falls. Let $S$ be even under $\mathcal R$. The map $J_t$ carries a state whose $S$ grows by $a$ in time $t$ to a state whose $S$ falls by $a$. Therefore, for every $a$,

$$\mu\{S(\Phi_tz)-S(z)>a\}=\mu\{S(\Phi_tz)-S(z)<-a\}. \tag{28.131}$$

Over all states, increases and decreases are equally frequent. An experiment that shows increase has begun from a low value. The count over all states does not favor either direction.

#### What reversal does to the colliding pairs

Loschmidt's starts can also be described from the side of the 1872 calculation. That calculation takes the two velocities of a pair about to collide as independent. After the impact they need not be. A small example, again this book's, shows how much is hidden in a pair of one-particle densities.

Let two equal balls meet with the line of centres along the $x$ axis. In an ensemble of pairs just about to touch, the ball on the left has velocity $(1,0)$ or $(2,1)$ with equal chances. The ball on the right has $(-1,0)$ or $(-2,1)$ with equal chances, independently. The impact exchanges the $x$ components and leaves the $y$ components alone. The four equally probable outcomes are

$$\begin{aligned}
&\{(-1,0),(1,0)\},\quad\{(-2,0),(1,1)\},\\
&\{(-1,1),(2,0)\},\quad\{(-2,1),(2,1)\}.
\end{aligned}\tag{28.132}$$

Each ball now has four possible velocities with chance $\tfrac14$ each. If one took these two laws as independent, each of 16 combinations would have the chance $\tfrac1{16}$. The true joint law gives four combinations $\tfrac14$ each and the other twelve nothing. Reverse all velocities and let the balls meet again. The true pairs all return to the four original pairs, with every sign changed. The exchange is one-to-one, so of the 16 combinations drawn from the product law only the same four do so, and together they have the chance $\tfrac14$. A calculation that applies the product anew to the reversed gas has replaced its initial state by another one with the same one-particle densities.[^283-10]

This says which part of Loschmidt's start the densities omit. It does not prove that the product holds in a gas that has not been so prepared. Loschmidt himself questioned that product in a footnote to the fourth part of his series (p. 225), on the ground that the kinetic energies of neighbouring molecules are not independent of one another.

### Consequence

<figure id="fig28-12" class="fig gallery">
<a href="img/boltzmann-graz-group-1887.jpg"><img src="img/boltzmann-graz-group-1887.jpg" alt="A group in Graz, October 1887. The Wikimedia Commons description names Ludwig Boltzmann among the men, with Nernst, Streintz, Arrhenius and others; the image itself carries no names." width="1024" height="685"></a>
<figcaption><strong>Fig. 28.12.</strong> A group in Graz, October 1887. The Wikimedia Commons description names Ludwig Boltzmann among the men, with Nernst, Streintz, Arrhenius and others; the image itself carries no names. <a href="https://commons.wikimedia.org/wiki/File:Boltzmann-grp.jpg">Wikimedia Commons, Boltzmann-grp.jpg</a></figcaption>
</figure>

Boltzmann closes the discussion of the balls with a claim about heat. In some special cases, he reports, it has been shown that when a system passes from a nonuniform to a more uniform distribution $\int dQ/T$ is negative, and in the opposite case positive. In practice the second case may be regarded as impossible. If oxygen and nitrogen are shut in one vessel, it is “nur äusserst unwahrscheinlich aber nicht unmöglich” (“only exceedingly improbable but not impossible”, this book's translation) that after a month the oxygen should be found below and the nitrogen above. He keeps Loschmidt's theorem for what it reveals:

> “Es scheint mir trotzdem der Loschmidt'sche Satz von grosser Wichtigkeit zu sein, weil er zeigt, wie innig der zweite Hauptsatz mit der Wahrscheinlichkeitsrechnung in Verbindung steht, während der erste von ihr ganz unabhängig ist.”

“Loschmidt's theorem seems to me nevertheless to be of great importance, because it shows how intimately the second law is connected with the calculus of probabilities, whereas the first is entirely independent of it” (this book's translation).[^283-11]

The equations of this section support that sentence and mark its limits. The reversal is exact. A law of increase for every state is excluded. If states are weighted by a measure that the motion preserves, the starts which lead to an uneven gas are as rare as uneven states. The measure has not been derived from mechanics, and the approach of an uneven gas to evenness has not been proved. On p. 71 one sentence points to further work. From the ratio of the numbers of different distributions, Boltzmann writes, one could even calculate their probability, “was vielleicht zu einer interessanten Methode der Berechnung des Wärmegleichgewichtes führen würde” (“which would perhaps lead to an interesting method of calculating thermal equilibrium”, this book's translation).[^283-12] The meeting of 11 October 1877, 273 days later, received the method. Its first example has seven molecules that share seven units of kinetic energy.

## 28.4 Vienna, October 1877. Seven molecules and fifteen rows

### Situation

The Academy listed Boltzmann's new paper on heat equilibrium and the calculation of probabilities on 11 October 1877. Its title joins the second law to the calculus of probability. Near the start he quotes himself, the January reply with its Lotto numbers and its closing suggestion that one might compute the probabilities of states from the ratio of the numbers of different distributions, in the words that §28.3 quoted. He now draws the consequence. The initial state of a system will in most cases be very improbable; from it the system hastens to ever more probable states until it reaches the most probable, which is that of thermal equilibrium. And he proposes that the quantity usually called entropy be identified with the probability of the state.[^284-1]

He also reports that after his January paper the same idea had been taken up, “vollkommen unabhängig von mir” (“wholly independently of me”, this book's translation), by Oskar Emil Meyer, whose way of drawing conclusions was “keineswegs klar” (“by no means clear”, this book's translation) to him. His own plan is to treat a gas of hard elastic spheres in a vessel with elastic walls. Even here, he says, the calculation is not easy: the number of molecules is very large, and the number of velocities that each can have must be taken as infinite. So he first lets each molecule have only a finite set of velocities, and at a collision exchange them only among that set. “Es entspricht diese Fiction freilich keinem realisirbaren mechanischen Probleme”, he writes (“Admittedly this fiction corresponds to no mechanical problem that can be realized”, this book's translation), but it is much easier to handle and passes into the real one when the set is allowed to grow without limit. Everything infinite in nature, he adds, never means anything but a passage to a limit.[^284-2]

For still greater simplicity he replaces the velocities by kinetic energies $0,\varepsilon,2\varepsilon,\ldots,p\varepsilon$ in arithmetic progression. He then sets the collisions aside altogether. He will test the probability of a distribution of state “ganz unabhängig davon, ob und wie eine Zustandsvertheilung entstanden ist” (“quite independently of whether and how a distribution of state has arisen”, this book's translation). If the energy is fixed, many placements look the same to an observer who records only how many molecules are in each energy class. Boltzmann calls an individual assignment a *Complexion*: the first molecule has a definite energy, say $2\varepsilon$, the second another, say $6\varepsilon$, and so on to the last. A row of his table groups these assignments by their occupations.[^284-3]

### Work

#### What each row counts

Let there be $N$ molecules. Give molecule $a$ an integer level $j_a$ from zero to a cap $b$, the $p$ of Boltzmann’s energy ladder. Its kinetic energy in the model is $j_a\varepsilon$. The labelled word $(j_1,\ldots,j_N)$ has total index $\lambda=\sum_a j_a$. Let $w_j$ count the places at level $j$. Then an allowed histogram obeys

$$\sum_{j=0}^{b}w_j=N,\qquad \sum_{j=0}^{b}j w_j=\lambda,\qquad
L=\lambda\varepsilon. \tag{28.181}$$

At fixed counts, choose $w_0$ places for the zeros, then $w_1$ of the remaining places for the ones, and so on. If $N_j=N-\sum_{i<j}w_i$ is the number of places still free when level $j$ is reached, then $N_{j+1}=N_j-w_j$. The factorial quotients cancel successively:

$$W(\mathbf w)=\prod_{j=0}^b\binom{N_j}{w_j}
=\prod_{j=0}^b\frac{N_j!}{w_j!\,N_{j+1}!}
=\frac{N!}{\prod_{j=0}^{b}w_j!}. \tag{28.182}$$

A uniform choice here means equal weight for each allowed labelled word. Let $J$ be their number. Expanding a product with one polynomial for each position counts the choices by total index. When $b\ge\lambda$ the cap does not eliminate any possible word. Each word is then a weak composition of $\lambda$. Encode its counts as $\lambda$ identical marks in a line divided into $N$ compartments by $N-1$ bars. Choosing the bar positions gives

$$J=[z^\lambda](1+z+\cdots+z^b)^N
=\binom{\lambda+N-1}{N-1}\quad (b\ge\lambda),\qquad
\Pr(\mathbf w)=W(\mathbf w)/J. \tag{28.183}$$

Boltzmann sets $N=b=\lambda=7$. Thus $J=\binom{13}{6}=1716$. Every sorted septet below is in the first print. Its digits specify the nondecreasing list of energy indices, with zeros kept because these are places in the gas. An independent way to generate the list is to begin at one end of the septet, try all permitted digits up to the smaller of the previous digit and the remaining total, then keep the completed lists of sum seven. This visits each sorted septet once. Boltzmann numbers the rows so that each, read as a number, is smaller than the next. The counts recomputed from (28.182) agree with all 15 printed numbers in the column that he heads $\mathfrak P$, the permutability of the row.[^284-4]

| Row | Sorted septet | Assignments | Fraction of all admissible words | Equal words | Pruned urn |
|---:|:---:|---:|---:|---:|---:|
| 1 | 0000007 | 7 | 7/1716 | 0.00408 | 0.14286 |
| 2 | 0000016 | 42 | 7/286 | 0.02448 | 0.16669 |
| 3 | 0000025 | 42 | 7/286 | 0.02448 | 0.10045 |
| 4 | 0000034 | 42 | 7/286 | 0.02448 | 0.08357 |
| 5 | 0000115 | 105 | 35/572 | 0.06119 | 0.09968 |
| 6 | 0000124 | 210 | 35/286 | 0.12238 | 0.12633 |
| 7 | 0000133 | 105 | 35/572 | 0.06119 | 0.05608 |
| 8 | 0000223 | 105 | 35/572 | 0.06119 | 0.04282 |
| 9 | 0001114 | 140 | 35/429 | 0.08159 | 0.04061 |
| 10 | 0001123 | 420 | 35/143 | 0.24476 | 0.08415 |
| 11 | 0001222 | 140 | 35/429 | 0.08159 | 0.02189 |
| 12 | 0011113 | 105 | 35/572 | 0.06119 | 0.01234 |
| 13 | 0011122 | 210 | 35/286 | 0.12238 | 0.01974 |
| 14 | 0111112 | 42 | 7/286 | 0.02448 | 0.00273 |
| 15 | 1111111 | 1 | 1/1716 | 0.00058 | 0.00005 |

The last two columns give each row's probability under the two ways of drawing described below: equal weight for every admissible word, and the shortcut in which impossible slips are removed as the draw proceeds.

The row with all the energy at one place has seven possible locations. An equal share at each place gives only one word. Row 10 allows $7!/(3!2!1!1!)=420$ words, a probability $35/143$ below one quarter. So even in this model most admissible words lie outside the most probable row.


<figure id="fig28-13" class="fig drawn">
<a href="fig/seven-molecules.svg"><img src="fig/seven-molecules.svg" alt="Horizontal bars for the 15 sorted septets: probability under equal weight of words and under the pruned draw. The largest moves from 0001123 to 0000016." width="600" height="750"></a>
<figcaption><strong>Fig. 28.13.</strong> Modern reconstruction. Probabilities of the 15 rows for N = λ = 7. The first bar weights each of the 1716 words equally; the largest is 420/1716. The second follows the pruned draw of the footnote on p. 381 with equal weight for each surviving numeral. </figcaption>
</figure>

<figure id="fig28-14" class="fig gallery">
<a href="img/boltzmann-urn-reprint.jpg"><img src="img/boltzmann-urn-reprint.jpg" alt="Boltzmann’s 15 rows of ordered energies with their multiplicities, in the reprint of 1909. The same table is on p. 379 of the 1877 printing." width="575" height="897"></a>
<figcaption><strong>Fig. 28.14.</strong> Boltzmann’s 15 rows of ordered energies with their multiplicities, in the reprint of 1909. The same table is on p. 379 of the 1877 printing. <a href="https://books.google.com/books?id=YdFLAQAAMAAJ&amp;pg=PA170">Wissenschaftliche Abhandlungen II, p. 170</a></figcaption>
</figure>
#### How to draw the words

Boltzmann imagines equal supplies of eight numerals. Draw seven successive slips, then discard a whole draw unless the digits sum to seven. To make the idealization precise, start with $m$ slips of each digit and choose uniformly without replacement inside a draw. A particular labelled word of counts $w_j$ has probability $\prod_j(m)_{w_j}/(8m)_7$, where $(m)_w=m(m-1)\cdots(m-w+1)$ and $(m)_0=1$. Divide numerator and denominator by $m^7$. As $m\to\infty$ every numerator factor divided by its corresponding $m$ tends to one and the denominator tends to $8^7$. The limiting model is a draw of independent uniform digits. The chance of acceptance is then $1716/8^7$. Dividing the probability $8^{-7}$ of a particular accepted word by the acceptance probability gives $1/1716$.[^284-5]

His main text gives the rule that the rows are to follow. After very many septets have been drawn, those whose sum is not seven are discarded, and because each numeral has the same chance at each draw, “wird unter den gezogenen Septernen jede Complexion gleich oft vorkommen” (“every complexion will occur equally often among those drawn”, this book's translation). Two complexions count as different whether they contain different digits or the same digits in a different order. The most probable distribution is the one into which the most septets pass, here the tenth.

In the footnote on p. 381 Boltzmann proposes an apparent shortcut. Instead of discarding, one may after each draw remove from the urn all the slips that would make it impossible to finish with total seven, “während wir alle andern Zettel unverändert in der Urne belassen” (“while we leave all the other slips unchanged in the urn”, this book's translation). If a six comes first, only the zeros and ones stay; if the first six draws are zeros, only the sevens stay. If the remaining numerals have equal weights at each step this changes the probabilities. The first seven in the word 7000000 has probability $1/8$ and all later digits are then forced. In 0000007 the first six zeros each have probability $1/8$, because the full range zero through seven remains possible until the last place. The final seven is forced. These two words have probability ratio $8^5=32768$. Under equal weighting of accepted words they have equal probability by (28.183). Summing over the seven placements of the digit seven gives

$$\Pr_{\mathrm{pruned}}(\text{row 1})=\sum_{a=1}^{6}8^{-a}+8^{-6}
=\frac{18725}{131072},\qquad
\Pr_{\mathrm{accepted}}(\text{row 1})=\frac7{1716}. \tag{28.184}$$

For all the rows one can follow the available choices recursively. With $s$ places left and sum $r$ still required, the next digit lies between $\max(0,r-b(s-1))$ and $\min(b,r)$. Start with probability one at $(s,r)=(7,7)$ and divide the weight at each node by the number of its possible digits. Multiply those fractions to get the weight of a word and add the words by sorted septet. For this particular cap and total all nonterminal states have $r\le 7$, so the denominator at an ordinary step is $r+1$, and the final digit is forced. The computation changes the most probable grouping from row 10 to row 2. The new probability of row 2 is $367213323/2202927104$, about 0.16669; row 10 has probability about 0.08415.[^284-6]

The same shortcut can be used with different weights. Write $C(s,r)$ for the number of admissible completions, with $C(0,0)=1$ and $C(0,r)=0$ for $r\ne0$. Decomposing completions by their next digit gives $C(s,r)=\sum_{d=0}^b C(s-1,r-d)$, where negative remaining sums count as zero. Use the actual number of completions to choose the digit:

$$\Pr(d\mid s,r)=\frac{C(s-1,r-d)}{C(s,r)}. \tag{28.185}$$

The sum over $d$ is one by the recurrence. Multiplication along any complete path cancels each numerator with the following denominator, giving $C(0,0)/C(7,7)=1/1716$. Rejection after the whole draw and this weighted procedure describe the same distribution. The shortcut as printed uses no completion factors.[^284-7]

#### The average occupations

The same footnote makes a second remark. Form all possible complexions, and let $\bar w_0$ be the arithmetic mean of $w_0$ over them, with $\bar w_1,\bar w_2,\ldots$ formed alike. These means, he says, tend to limits that would also lead to the right distribution. The claim can be proved by counting. By symmetry $\bar w_j$ is $N$ times the fraction of admissible words whose first place holds $j$. If the first digit is $j$, the other $N-1$ places share $\lambda-j$, so with the cap not acting

$$\bar w_j=N\,\frac{\binom{\lambda-j+N-2}{N-2}}{\binom{\lambda+N-1}{N-1}}. \tag{28.186}$$

For the urn with $N=\lambda=7$ the means are $42/13$, $49/26$, $147/143$, $147/286$, $98/429$, $49/572$, $7/286$ and $7/1716$, or 3.2308, 1.8846, 1.0280, 0.5140, 0.2284, 0.0857, 0.0245 and 0.0041 molecules. They add to 7, and $\sum j\bar w_j=7$. None is a whole number, and they are not the occupations 3, 2, 1, 1 of the most probable row, though they lie near them.

Now let $N$ and $\lambda$ grow with $\lambda/N\to\rho>0$, holding $j$ fixed. Here $\rho$ is the mean number of steps $\varepsilon$ per molecule. Writing the two binomial coefficients as factorials and cancelling,

$$\frac{\bar w_j}{N}=\frac{N-1}{\lambda+N-1}\prod_{i=0}^{j-1}\frac{\lambda-i}{\lambda+N-2-i}
\;\longrightarrow\;\frac{1}{1+\rho}\left(\frac{\rho}{1+\rho}\right)^{j}. \tag{28.187}$$

The first factor tends to $1/(1+\rho)$, and each of the $j$ factors of the product tends to $\rho/(1+\rho)$. The limit is a geometric distribution with total one and mean $\rho$, the form that §28.5 obtains for the largest term. For $\rho=1$ it is $2^{-(j+1)}$. At $N=7$ the first four fractions are 0.46154, 0.26923, 0.14685 and 0.07343; at $N=700$ they are 0.49964, 0.25018, 0.12518 and 0.06259; at $N=7000$ they are 0.49996, 0.25002, 0.12502 and 0.06251. The statement concerns means over complexions. That a typical complexion is close to its mean is a further statement about fluctuations.[^284-8]

#### Why Meyer's urn is a different problem

Boltzmann interrupts the example to say where he differs from Meyer. He assumes that the energy of each molecule is settled as if by a lot drawn impartially from lots that carry all energies in equal numbers. Meyer, on his reading, puts the distribution that is to be found into the lots already. The problem that Meyer's equations would answer is this: among very many molecules there is some velocity distribution $F$; draw a smaller but still large sample at random; for which $F$ is it most probable that the sample shows the same distribution as the source? “Man sieht, dass das Problem ganz wesentlich verschieden von dem meinigen ist”, he writes (“One sees that the problem is essentially different from mine”, this book's translation).[^284-9]

His objection can be computed. Let the classes have source fractions $F_i$, and draw $k$ molecules with $kF_i$ whole. The chance that the sample holds exactly $kF_i$ in each class is the multinomial

$$\mathsf p(F)=\frac{k!}{\prod_i(kF_i)!}\prod_iF_i^{\,kF_i}. \tag{28.188}$$

For two classes and $k=100$ the chance is 0.0796 at $F=(0.5,0.5)$, 0.1319 at $(0.9,0.1)$, 0.3697 at $(0.99,0.01)$ and 1 at $(1,0)$. The search for the distribution that best reproduces itself runs to the distribution with everything in one class. With all $kF_i$ large, the factorial estimate (28.11), $n!\approx\sqrt{2\pi n}(n/e)^n$, gives

$$\mathsf p(F)\approx\sqrt{2\pi k}\prod_i\frac{1}{\sqrt{2\pi kF_i}}\ \propto\ \Bigl(\prod_iF_i\Bigr)^{-1/2}. \tag{28.189}$$

For the multinomial chance, then, a distribution is the more probable the *smaller* the product $F_1F_2\cdots$. The formula printed on p. 384 for the chance of the unordered sample is $(kF_1)!\,(kF_2)!\cdots/(F_1^{kF_1}F_2^{kF_2}\cdots)$, which is the reciprocal of (28.188) without its constant $k!$. The next words of the page, that it is proportional in first approximation to $\sqrt{F_1F_2\cdots}$, hold for the printed fraction. The probability itself goes as the inverse square root.[^284-9]

Boltzmann's own complaint on p. 383 concerns the other direction. Seeking the maximum of the product without powers, with the three momentum sums and the energy held constant, he finds results that tend to no definite limit. On p. 384 he adds that the printed fraction brings back this same problem of the maximum, and leaves it to his fourth section. A one-dimensional analogue can be checked, with the number of molecules and the energy fixed. Take energy indices $0,1,\ldots,p$ and require $\sum F_i=1$ and a mean energy index of one, $\sum iF_i=1$. Maximize $\sum_i\log F_i$, which is strictly concave. Lagrange's condition is $1/F_i=a+bi$. With $t=b/a$, the two constraints read

$$F_i=\frac{F_0}{1+ti},\qquad F_0^{-1}=\sum_{i=0}^p\frac1{1+ti},\qquad
\sum_{i=0}^p\frac{i-1}{1+ti}=0. \tag{28.190}$$

Solved numerically, $F_0$ is 0.6456 at $p=7$, 0.9483 at $p=100$ and 0.9990 at $p=10^4$. The share at zero tends to one as the grid is extended. Put $S=\sum_{i=0}^p(1+ti)^{-1}=1/F_0$. Since $\sum_iF_i=\sum_iiF_i$ and $\sum_ii/(1+ti)=(p+1-S)/t$, the constraint for $t>0$ is $g(t)\equiv(1+t)S=p+1$. Each term of $g$ is convex in $t$, $g(0)=p+1$, and $g'(0)=(p+1)(1-p/2)<0$ for $p>2$. So there is one positive root, and any $t_0>0$ with $g(t_0)\le p+1$ lies at or below it. Since $(1+ti)^{-1}\le(ti)^{-1}$ and $\sum_{i=1}^p1/i\le1+\log p$, we have $S\le1+(1+\log p)/t$. Take $p\ge8$ and $t_0=p-2(1+\log p)\ge1$. Then $g(t_0)\le t_0+1+(1+\log p)(1+t_0)/t_0\le t_0+1+2(1+\log p)=p+1$. Hence

$$F_0=\frac{1+t}{p+1}\ge\frac{1+t_0}{p+1}\longrightarrow1.$$

Every other share is at most $1-F_0$ and tends to zero. The limit at each fixed energy is $1,0,0,\ldots$, whose mean is zero and not the prescribed one. The answer depends on where the grid was cut.

### Consequence

The row counts depend both on what the observer chooses to record and on how the underlying words are weighted. Boltzmann kept the factorial count and then asked how to find its largest terms without listing every row. He had to treat occupations large enough to vary continuously even though the slips themselves kept their distinct energy indices. The next calculation starts with that approximation and keeps the order in which the limits are taken.[^284-10]

## 28.5 From the sum constraint to a density

### Situation

The seven-molecule table told Boltzmann which row wins and how much of the sample space it occupies. With thousands of places the rows are too many to write out. In the paper of October 1877 (§28.4) he turned from the rows to the factorials in their denominators. He kept the number of molecules and the energy sum fixed. A continuous approximation would let him ask first where the largest count lay, then what a cell in the count ought to represent.[^285-1]

He says plainly which problem he is not solving. The equations for the exact maximum are awkward, but “glücklicherweise interessirt uns hier nicht die allgemeine Lösung der Aufgabe für beliebige endliche Werthe von $p$ und $n$, sondern nur der Grenzfall” (“fortunately we are interested here not in the general solution of the problem for arbitrary finite values of $p$ and $n$, but only in the limiting case”, this book's translation) of an ever larger number of molecules. Two limits are taken in the pages that follow. The number of molecules grows, and the steps of energy or velocity shrink. This section works through both, first by his route and then with bounds on what each limit leaves out.[^285-2]

### Work

#### The largest product of factorials

Take the urn of §28.4 again, with $w_j$ occurrences of the digit $j$ and total digit sum $\lambda$. From here the number of molecules is $n$, Boltzmann’s letter, where §28.4 and the chapter head write $N$. The last allowed digit is $p$, also his letter, where §28.4 wrote $b$. The exact maximization is over the nonnegative integer vectors satisfying

$$
\sum_{j=0}^{p}w_j=n,\qquad \sum_{j=0}^{p}j\,w_j=\lambda,\qquad
W=\frac{n!}{\prod_{j=0}^{p}w_j!}.
\tag{28.241}
$$

**Boltzmann's derivation.** The numerator is fixed, so the task is to minimize $M=\sum_j\ln(w_j!)$. Only whole numbers of molecules have a meaning, he says on p. 385, but to apply the differential calculus he admits fractional values and writes $\Gamma(w_j+1)$ for $w_j!$. With two undetermined multipliers $a$ and $b$ a stationary point satisfies

$$\frac{d}{dw_j}\ln\Gamma(w_j+1)+a+bj=0\qquad(j=0,\dots,p).$$

Subtracting neighboring equations removes $a$, and subtracting again removes $b$. The derivatives of $\ln\Gamma(w_j+1)$ at successive $j$ thus have equal differences, which is his equation (5). Next he separates the main part of the logarithm. For $x>0$ put

$$\ln\Gamma(x+1)=x(\ln x-1)+\tfrac12\ln(2\pi)+\varphi(x),\qquad
\varphi(x)=\tfrac12\ln x+\frac1{12x}+O(x^{-3}).$$

The derivative of the main part is $\ln x$. That of $\varphi$ is $1/(2x)-1/(12x^2)+\dots$, which vanishes beside $\ln x$ when $x$ is large. Neglecting it, he finds $\ln w_1-\ln w_0=\ln w_2-\ln w_1=\dots$, so that

$$\frac{w_1}{w_0}=\frac{w_2}{w_1}=\frac{w_3}{w_2}=\cdots=x,\qquad w_j=w_0x^j .$$

The occupations form a geometric series. Finally he looks at the second variation. With the main part of the logarithm $\delta^2M=\sum_j(\delta w_j)^2/w_j$, which is positive, so $M$ has a minimum and $W$ a maximum.[^285-3]

**What the derivation leaves open.** Four points need attention.

1. The expansion supposes that every $w_j$ is large. In a decreasing geometric series with many terms the last ones are small. Boltzmann notices that a cell with $w=0$ causes no trouble in the main part, since $x\ln x\to0$. His reason, that $x!$ and $\sqrt{2\pi}(x/e)^x$ have exactly the same value at $x=0$, is a slip. The values are 1 and $\sqrt{2\pi}$. The difference is a constant for each cell, so it does not move the maximum.
2. A positive second variation shows a local minimum of $M$. It does not exclude a larger $W$ far away or on the boundary where some $w_j=0$.
3. The real solution must be compared with whole numbers. On p. 386 he proposes the nearest integers, and if an error of one or a few units matters, a trial of the neighboring complexions.
4. A maximum of $W$ says that one row beats every other row. It does not say that the rows close to it together outweigh the rest.

The next subsection supplies a proof that covers all four for a fixed number of cells.

#### The maximum at fixed resolution

Allow $K$ fixed cells with representative energies $e_i$ and dimensionless weights $g_i>0$. The weights name the reference used to count. An integer $g_i$ counts equally weighted subcells inside cell $i$, which gives $g_i^{w_i}$ choices for its $w_i$ labels. Positive real $g_i$ instead give relative weights. With $q_i=w_i/n$, the unnormalized weight and its large-$n$ rate are

$$\begin{aligned}
&W_g=\frac{n!}{\prod_i w_i!}\prod_i g_i^{w_i},\\
&\frac{\ln W_g}{n}=H_g(q)+O\!\left(\frac{K\ln(n+1)}{n}\right),\\
&H_g(q)=-\sum_i q_i\ln(q_i/g_i).
\end{aligned}\tag{28.242}$$

**The error with its constant.** Write $r_k=\ln k!-(k\ln k-k)$, with $0\ln0=0$. Then $r_0=0$ and $r_1=1$. For $k\ge1$, (28.11) gives $r_k=\tfrac12\ln(2\pi k)+\epsilon_k$ with $0<\epsilon_k<1/(12k)$. For $k\ge2$ this is at most $\tfrac12\ln k+0.919+0.042$. Hence

$$0\le r_k\le1+\tfrac12\ln k\qquad(k\ge1).$$

In $\ln W_g$ the terms linear in the occupations cancel because $\sum_iw_i=n$. Substituting $w_i=nq_i$ cancels $n\ln n$ against $\sum_iw_i\ln n$. What remains is

$$\ln W_g-nH_g(q)=r_n-\sum_ir_{w_i}\ \ge\ -K\bigl(1+\tfrac12\ln n\bigr).$$

An upper bound comes from the multinomial theorem. The sum $\sum\frac{n!}{\prod w_i!}\prod q_i^{w_i}$ over all types equals $(\sum q_i)^n=1$, and each term is nonnegative. So the single term with $w_i=nq_i$ is at most one. That term is $W_g\,e^{-nH_g(q)}$, since $\prod q_i^{w_i}=e^{n\sum q_i\ln q_i}$. The two bounds together are

$$-K\bigl(1+\tfrac12\ln n\bigr)\le\ln W_g-nH_g(q)\le0 .$$

They hold for every type, including types with empty cells. For the 471 rows of the thirteen-place example below, the largest deficit is $5.335$, against the bound $45.6$ for its 20 cells.

**The candidate.** Take a prescribed mean energy $\mu$ strictly between the smallest and largest $e_i$. (In this section and the next $\mu$ is an energy, not the measure of §28.3.) The candidate from varying $H_g$ with the two constraints is positive and has the form

$$
Z(\beta)=\sum_i g_i e^{-\beta e_i},\qquad
q_i^*=\frac{g_i e^{-\beta e_i}}{Z(\beta)},\qquad
\mu=-\frac{d\ln Z}{d\beta}.
\tag{28.243}
$$

Indeed the derivative of the summand of $H_g$ is $-\ln(q_i/g_i)-1$. Adding the multipliers makes this derivative affine in $e_i$, and exponentiating and normalizing give (28.243). The derivative of the mean is $-[\sum_i q_i^*e_i^2-(\sum_i q_i^*e_i)^2]$, the negative variance of the cell energy. For finite $\beta$ and distinct energies in at least two cells this is strictly negative. Factoring out the largest exponential shows that the mean tends to the minimum energy as $\beta\to+\infty$ and to the maximum as $\beta\to-\infty$. By continuity and strict monotonicity there is one finite multiplier for each interior mean.

**It is the only maximum.** Take any other feasible $q$, including one with zero entries. In $H_g(q^*)-H_g(q)$ the term involving $\ln(q_i^*/g_i)=-\beta e_i-\ln Z$ cancels by the two constraints. The remainder can be written as

$$
H_g(q^*)-H_g(q)
=\sum_i q_i\ln(q_i/q_i^*)
=\sum_i q_i^*\bigl[z_i\ln z_i-z_i+1\bigr]\geq 0,
\qquad z_i=q_i/q_i^* .
\tag{28.244}
$$

The added terms $-z_i+1$ contribute $\sum_i(-q_i+q_i^*)=0$. The bracket has derivative $\ln z$ for $z>0$, minimum zero at $z=1$, and limit one at $z=0$. Equality requires $q=q^*$. No second variation is needed, and a competitor on the boundary is treated like any other.

**The boundary cases.** The position of the mean decides which form applies.

- *The mean equals the smallest or the largest energy.* Every feasible allocation has support only on cells of that energy. Within those cells take $q_i^*=g_i/\sum g_i$, the sum over those cells. The function $H_g$ then exceeds that of any other allocation on them by the sum (28.244), with the same proof. In the urn, $\lambda=0$ leaves the single word $00\cdots0$ and $\lambda=np$ the single word $pp\cdots p$, each with $W=1$. No finite $\beta$ represents them.
- *All energies coincide.* The energy condition is either automatic or impossible. If it is automatic, the same rule applies to the entire grid.
- *The mean lies outside the range of the energies.* The constraint set is empty.
- *The mean equals* $\sum g_ie_i/\sum g_i$. This is an interior case with $\beta=0$, and larger means have $\beta<0$. Occupations then grow with energy. The restriction to positive $\beta$ needs an unbounded ladder of energies.

**Whole numbers.** For equally spaced levels $e_j=j\varepsilon$ with last level $p$, the continuous optimum is approached by integer occupations along feasible $n$ for which $\lambda=n\rho$ is an integer. Here $\rho=\lambda/n$ is the mean digit, a number per molecule as in §28.4, and not the density of the chapter head. Set $w_j=\lfloor nq_j^*\rfloor$ for $j\geq2$. The energy constraint fixes $w_1=\lambda-\sum_{j\geq2}j w_j$, and the total fixes $w_0=n-\sum_{j\geq1}w_j$. If $w_j=nq_j^*-\theta_j$ with $0\le\theta_j<1$, then

$$w_1-nq_1^*=\sum_{j\ge2}j\theta_j\in\Bigl[0,\tfrac{p(p+1)}2-1\Bigr),\qquad
w_0-nq_0^*=-\sum_{j\ge2}(j-1)\theta_j\in\Bigl(-\tfrac{p(p-1)}2,0\Bigr].$$

Both errors are bounded at fixed $p$ while $nq_0^*$ grows, so the occupations are admissible for large enough $n$. The loss of $H$ is small. Since $\ln z\le z-1$, the sum in (28.244) is at most $\sum_iq_i(z_i-1)=\sum_i(q_i-q_i^*)^2/q_i^*$. With all $g_j=1$ this approximating row $w^\circ$ therefore has

$$n\bigl[H_g(q^*)-H_g(w^\circ/n)\bigr]\le\frac Bn,\qquad
B=\frac{[p(p-1)/2]^2}{q_0^*}+\frac{[p(p+1)/2-1]^2}{q_1^*}+\sum_{j\ge2}\frac1{q_j^*}.$$

For other energies, among them those of the velocity grid introduced below, an exact sum can obstruct integer approximation. The end of this subsection treats them with a window on the mean.

**The neighborhood of the maximum takes nearly all the weight.** We first convert (28.244) into a distance. For $z\ge0$,

$$(2z+4)(z\ln z-z+1)\ge3(z-1)^2 .$$

To see this let $h$ be the left side minus the right. Then $h(1)=h'(1)=0$, and $h''(z)=4\ln z+4/z-4\ge0$ because $\ln z\ge1-1/z$. So $h\ge0$. By the Cauchy–Schwarz inequality,

$$\Bigl(\sum_i|q_i-q_i^*|\Bigr)^2\le
\sum_iq_i^*\,\frac{2z_i+4}3\ \sum_iq_i^*\,\frac{3(z_i-1)^2}{2z_i+4}
\le2\sum_iq_i\ln\frac{q_i}{q_i^*},$$

since the first factor is $(2+4)/3=2$. Now fix $\delta>0$ and add the weights of all feasible rows with $\sum_i|q_i-q_i^*|\ge\delta$. Each has $H_g(q)\le H_g(q^*)-\delta^2/2$. There are at most $(n+1)^{K-2}$ of them, because $w_2,\dots,w_p$ determine $w_1$ and $w_0$. Dividing by the weight of the single row $w^\circ$ gives, for equal weights on the words that meet the constraints,

$$\Pr\Bigl(\sum_i|q_i-q_i^*|\ge\delta\Bigr)\le
(n+1)^{K-2}\exp\Bigl[K\bigl(1+\tfrac12\ln n\bigr)+\frac Bn-\frac{n\delta^2}2\Bigr].$$

At fixed $K$ the last term wins. Take $p=7$, so $K=8$, with one unit of energy per molecule and $\delta=0.1$. Here $B=4256.7$. The bound is useless at $n=10^4$, where the exponent is $+50.5$. At $n=10^5$ it is below $10^{-163}$ and at $n=10^6$ below $10^{-2107}$. The actual concentration sets in earlier. Counting the words by their number of zeros gives the probability that $w_0/n$ differs from $q_0^*=0.4933$ by $0.05$ or more:

| $n=\lambda$ | $\Pr(\lvert w_0/n-q_0^*\rvert\ge0.05)$ | Most probable $w_0$ | Its probability |
|---:|---:|---:|---:|
| 20 | 0.515 | 10 | 0.2520 |
| 100 | 0.144 | 49 | 0.1165 |
| 500 | $1.02\times10^{-3}$ | 247 | 0.0522 |
| 1000 | $3.51\times10^{-6}$ | 493 | 0.0370 |

The last column falls while the third falls much faster. The most probable row becomes a smaller part of the whole, and the rows close to it become nearly the whole. This is a statement about equally weighted words. It has yet to tell us what an individual trajectory does.[^285-4]

**Other energies, and the velocity grid.** Let the $K$ cells have energies $e_i$ that are not all equal, with every $g_i=1$, and let $\mu$ lie strictly between the smallest and the largest. Put $D=\max_ie_i-\min_ie_i$. Give equal weight to all words whose mean energy lies within $KD/n$ of $\mu$, and take $q^*$ and $\beta$ from (28.243). The window contains a row near $q^*$. Set $w_i=\lfloor nq_i^*\rfloor$ for $i\ge2$ and $w_1=n-\sum_{i\ge2}w_i$. Then $0\le w_1-nq_1^*<K-1$ and $|w_i-nq_i^*|<1$ for $i\ge2$. Since $\sum_i(w_i-nq_i^*)=0$, the mean energy of this row differs from $\mu$ by $n^{-1}\bigl|\sum_{i\ge2}(w_i-nq_i^*)(e_i-e_1)\bigr|\le(K-1)D/n$, so the row lies in the window. Its squared error obeys $\sum_i(w_i/n-q_i^*)^2/q_i^*\le B_D/n^2$, where $B_D=(K-1)^2/q_1^*+\sum_{i\ge2}1/q_i^*$.

Now let $q$ be any type with mean energy $\bar e$. Since $\ln q_i^*=-\beta e_i-\ln Z$,

$$H_g(q)=H_g(q^*)+\beta(\bar e-\mu)-\sum_iq_i\ln\frac{q_i}{q_i^*}.$$

The last sum is at least $\tfrac12\bigl(\sum_i|q_i-q_i^*|\bigr)^2$, as shown above, and at most $\sum_i(q_i-q_i^*)^2/q_i^*$. So a type in the window at distance $\delta$ or more has $H_g(q)\le H_g(q^*)+|\beta|KD/n-\delta^2/2$, and the row just built has $H_g\ge H_g(q^*)-|\beta|KD/n-B_D/n^2$. There are at most $(n+1)^{K-1}$ types. The bounds after (28.242) therefore give

$$\Pr\Bigl(\sum_i|q_i-q_i^*|\ge\delta\Bigr)\le(n+1)^{K-1}\exp\Bigl[K\bigl(1+\tfrac12\ln n\bigr)+2|\beta|KD+\frac{B_D}{n}-\frac{n\delta^2}{2}\Bigr]\longrightarrow0 .$$

So at a fixed velocity grid, of the kind set up below, nearly all words in a shrinking energy window lie near the Gaussian occupation. The grid is refined only afterwards.

#### The seven places again

For $g_j=1$ and $e_j=j\varepsilon$, let $x=e^{-\beta\varepsilon}$. With $\rho=\lambda/n$ the finite geometric law satisfies

$$
q_j^*=\frac{x^j}{Z_p(x)},\qquad
Z_p(x)=\sum_{j=0}^{p}x^j,\qquad
\rho=\frac{xZ_p'(x)}{Z_p(x)},\qquad
w_0^*=\frac{n(1-x)}{1-x^{p+1}}.
\tag{28.245}
$$

The last fraction has limit $n/(p+1)$ at $x=1$. The first print on p. 390 has $(1-x)^{p+1}$ in the denominator of its (14). Summing the geometric series puts the exponent on $x$ alone.

**The equation for the ratio.** Boltzmann eliminates $w_0$ between the two sums. After multiplication by $(x-1)^2$ he has

$$(pn-\lambda)x^{p+2}-(pn+n-\lambda)x^{p+1}+(n+\lambda)x-\lambda=0 .$$

The signs of its coefficients change three times. By Descartes's rule it has at most three positive roots, and two of them are the double root $x=1$ brought in by the factor. One other can remain. To locate it he returns to the undivided form, his (13),

$$\sum_{j=0}^p(nj-\lambda)x^j=0 .$$

The left side is $-\lambda$ at $x=0$ and $n(p+1)(p/2-\lambda/n)$ at $x=1$. So if the mean digit is less than $p/2$, a root lies between 0 and 1. A direct argument gives uniqueness without the rule of signs. Divide by $nx^{\rho}$. Each term $(j-\rho)x^{j-\rho}$ has derivative $(j-\rho)^2x^{j-\rho-1}\ge0$. The sum is therefore strictly increasing for $x>0$, and it runs from $-\infty$ to $+\infty$ when $0<\rho<p$. It vanishes once.[^285-5]

**Seven molecules, seven units.** With $p=n=\lambda=7$ the equation is $6x^9-7x^8+2x-1=0$. Boltzmann writes it as $x=\tfrac12+\tfrac72x^8-3x^9$, inserts $\tfrac12$ on the right and gets $0.5078125$. Newton's method then gives him $0.5088742\ldots$. The root of the finite sum is $0.5088733677\ldots$. The real occupations are

$$3.4534,\ 1.7574,\ 0.8943,\ 0.4551,\ 0.2316,\ 0.1178,\ 0.0600,\ 0.0305 .$$

The print has $3{\cdot}4535$, $0{\cdot}0599$ and $0{\cdot}0304$ for the first and the last two.

Rounding all eight gives six places and four units. Setting $w_3$ to one restores both totals and produces the already counted winning row $0001123$. Boltzmann makes this one exception to the rounding. Its optimality in this sample rests on the exact counts. The real calculation helps locate it.

**Thirteen molecules, nineteen units.** His second example has no upper limit on the digits, so the series is infinite. Then $x=\lambda/(n+\lambda)=19/32$ and $w_0=n^2/(n+\lambda)=169/32=5.28125$. The next occupations are $3.13574$, $1.86185$, $1.10547$, $0.65637$, $0.38972$ and $0.23140$. The print has $1{\cdot}86815$ for the third, with two digits exchanged, and its later figures differ from these by less than $0.0006$. Rounding gives $5,3,2,1,1,0$, which is twelve molecules with fourteen units. Raising $w_5$ to one supplies the thirteenth molecule and the missing five units. The row is $0000011122345$, with

$$\frac{13!}{5!\,3!\,2!}=4\,324\,320$$

permutations. He compares three neighbors. An enumeration of all 471 rows confirms his choice and orders the competitors.

| Row | Permutations |
|:---:|---:|
| 0000011122345 | 4 324 320 |
| 0000111222334 | 3 603 600 |
| 0000111122344 | 2 702 700 |
| 0000111122335 | 2 702 700 |
| 0001111122334 | 2 162 160 |

All admissible words together number $\binom{31}{12}=141\,120\,525$. The winner has $3.06\%$ of them. For seven molecules it had $24.5\%$.[^285-6]

**The number of all words.** On pp. 391–392 Boltzmann also estimates $J=\binom{\lambda+n-1}{\lambda}$ for unlimited digits. Write it as $\lambda^{n-1}/(n-1)!$ times $\prod_{i=1}^{n-1}(1+i/\lambda)$. The logarithm of the product lies between 0 and $n(n-1)/(2\lambda)$. So his formula

$$J\simeq\frac1{\sqrt{2\pi}}\,\frac{\lambda^{n-1}e^{n-1}}{(n-1)^{n-1/2}}$$

needs $\lambda$ large compared with $n^2$, a condition he does not state there. He states there only that $\lambda/n$ is very large. Taking logarithms and using $(n-\tfrac12)\ln(1-1/n)\to-1$ gives

$$\ln J=n\ln\frac\lambda n+n-\ln\lambda+\tfrac12\ln n-\tfrac12\ln(2\pi)$$

up to vanishing terms. The print has a further $-1$, which does not vanish. For $n=100$ and $\lambda=10^6$ the exact logarithm is $1008.606$, the formula without the $-1$ gives $1008.602$, and with it $1007.602$. The constant plays no part in the later argument.


<figure id="fig28-15" class="fig drawn">
<a href="fig/finite-optimum.svg"><img src="fig/finite-optimum.svg" alt="Occupation numbers of levels 0 to 7: the winning integer row, the continuous optimum with a cap, and the geometric law without a cap." width="600" height="475"></a>
<figcaption><strong>Fig. 28.15.</strong> Modern reconstruction for n = λ = 7. Integer row 0001123, the continuous optimum (28.245) with cap p = 7 (x = 0.50887), and the law without a cap (x = 1/2). </figcaption>
</figure>
#### From energy steps to a density

With no upper level and fixed positive $\mu=\varepsilon\rho$, convergence of the geometric sum requires $0<x<1$. Its mean digit is $x/(1-x)$, obtained by differentiating the infinite series on this interval. With $E=j\varepsilon$, the probability per unit energy has the limit

$$
x=\frac{\mu}{\mu+\varepsilon},\qquad
\frac{q_j^*}{\varepsilon}
=\frac{x^j}{\mu+\varepsilon}
\longrightarrow \frac{1}{\mu}e^{-E/\mu}.
\tag{28.246}
$$

**The error.** Put $u=\varepsilon/\mu$. The logarithm of the ratio of the left side to the limit is $E/\mu-(j+1)\ln(1+u)$ with $ju=E/\mu$. From $u-u^2/2\le\ln(1+u)\le u$ it follows that

$$e^{-\varepsilon/\mu}\le\frac{q_j^*/\varepsilon}{\mu^{-1}e^{-E/\mu}}\le e^{E\varepsilon/(2\mu^2)} .$$

For $\mu=2$, $E=1$ and steps $\varepsilon=0.1,\,0.01,\,0.001$ the actual errors of the density are $1.09\times10^{-2}$, $1.13\times10^{-3}$ and $1.14\times10^{-4}$. The error is proportional to the step. It also grows with $E$, so the approximation is not uniform in a relative sense for very high energies. Integration of the exponential gives unit probability, and integration by parts gives mean energy $\mu$.

**Two dimensions, not three.** This is what the count gives when equal intervals of **energy** get equal weight. Boltzmann passes to speed $c$ with $E=mc^2/2$, which gives a factor $mc$ from $dE/dc$. A factor proportional to $c$ is the area of a ring in a plane of velocities. On p. 400 he says that the result is right for elastic circles moving in a plane, “nicht aber für elastische Kugeln, die sich im Raume bewegen” (“but not for elastic balls that move in space”, this book's translation). For them the exponential must be multiplied by $c^2dc$ in place of $c\,dc$. The difference is large at low speeds. With energy slips $9.5\%$ of the molecules have less than a tenth of the mean energy. With the weighting for space the share is $4.0\%$.

So on p. 401 he changes the inscriptions on his slips. Now each records three velocity components $u,v,w$, with equal numbers of slips for equal rectangular volumes in velocity space.[^285-7]

#### Slips with three components

Let $F(\mathbf v)$ integrate to one with respect to $d^3v$, and take a grid of equal velocity volume $\Delta$ in a bounded box. For a type on that grid set $F_i=q_i/\Delta$. With equal weights and a fixed reference velocity volume $\Delta_0>0$, deleting the common resolution term gives

$$
\frac{\ln W}{n}+\ln\frac{\Delta}{\Delta_0}
=-\sum_i\Delta F_i\ln(F_i\Delta_0)
+O\!\left(\frac{K\ln(n+1)}{n}\right).
\tag{28.247}
$$

In fact $q_i=\Delta F_i$ gives $\ln q_i=\ln(F_i\Delta_0)+\ln(\Delta/\Delta_0)$ for positive $q_i$. By the bounds after (28.242) the error lies between $-K(1+\tfrac12\ln n)/n$ and 0. Boltzmann's own version keeps the number density $f=nF$ and drops all constants. He defines

$$\Omega=-\iiint f\ln f\,du\,dv\,dw$$

and names it on p. 403 the “Permutabilitätsmass” (“measure of permutability”, this book's translation). It differs from the logarithm of the number of permutations by a constant. One advantage he states for dropping the constants is that the quantity for two bodies is then the sum of their separate quantities.[^285-8]

#### The order of the two limits

The subtracted term $\ln(\Delta/\Delta_0)$ in (28.247) goes to $-\infty$ as the cells shrink. It is the same for all distributions on the grid, so it does not affect which is the largest. But the grid must be held while $n$ grows. Boltzmann insists on this. In determining the number of permutations it must be assumed

> “immer zuerst …, die Zahl der Moleküle, also $n$ und damit auch $w_{abc}$ wachse immer mehr, dann erst darf man die Grössen $\varepsilon,\zeta,\eta$ abnehmen lassen”

“always first …, that the number of molecules, that is $n$ and with it also $w_{abc}$, keeps growing; only then may one let the quantities $\varepsilon,\zeta,\eta$ decrease” (this book's translation). Here $\varepsilon,\zeta,\eta$ are the sides of a velocity cell and $w_{abc}$ its occupation. He adds that the second kind of quantity is infinitely small “von anderer Qualität” (“of another quality”, this book's translation).[^285-9]

**The wrong order.** Fix $n$ molecules with different velocities and refine the grid until each sits alone in its cell. Then $\ln W=\ln n!$, and further refinement changes nothing. The formula $nH$ with $n$ cells of fraction $1/n$ gives $n\ln n$. The error per molecule is

$$\frac{n\ln n-\ln n!}{n}=1-\frac{\ln(2\pi n)}{2n}-\frac{\epsilon_n}n\ \longrightarrow\ 1 .$$

It does not become small with more molecules. It is $0.996$ at $n=1000$. Meanwhile the sum in (28.247) becomes $\ln(n\Delta/\Delta_0)$, which has no limit as $\Delta\to0$. In this order the count carries no information about a density.

**Errors in the right order.** Suppose the velocities are measured in units for which each component has mean square 1. Take a cubic box with half-side $a$ and cells of side $s$, so $K=(2a/s)^3$. The grid law that maximizes the count at the prescribed mean energy is the product of three identical grid laws $\propto e^{-bu^2/2}$. Its own functional $-\sum\Delta F_i\ln(F_i\Delta_0)$ can be compared with the limiting value $\tfrac32\ln(2\pi e)=4.256816$, for $\Delta_0=1$.

| $a$ | $s$ | $K$ | Grid minus limit | $K(1+\frac12\ln n)/n$ at $n=10^6$ | at $n=10^9$ | at $n=10^{12}$ |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 512 | $-9.7\times10^{-5}$ | $4.1\times10^{-3}$ | $5.8\times10^{-6}$ | $7.6\times10^{-9}$ |
| 4 | 0.5 | 4096 | $-1.6\times10^{-4}$ | $3.2\times10^{-2}$ | $4.7\times10^{-5}$ | $6.1\times10^{-8}$ |
| 6 | 1 | 1728 | $-1.8\times10^{-8}$ | $1.4\times10^{-2}$ | $2.0\times10^{-5}$ | $2.6\times10^{-8}$ |
| 6 | 0.5 | 13 824 | $-4.1\times10^{-9}$ | $1.1\times10^{-1}$ | $1.6\times10^{-4}$ | $2.0\times10^{-7}$ |
| 6 | 0.25 | 110 592 | $-5.4\times10^{-9}$ | $8.7\times10^{-1}$ | $1.3\times10^{-3}$ | $1.6\times10^{-6}$ |

For this smooth law the counting error, not the grid, sets the accuracy. At a million molecules a finer grid makes the total bound worse. One may let the cells shrink together with the growth of $n$, provided $K\ln n/n\to0$. The two-stage prescription on p. 407 always satisfies this.

Boltzmann meets the possible objection on p. 408. The most questionable assumption, he says, could seem to be that $w_{abc}$ is very large compared with $\tfrac12$. He answers that every application of the differential calculus to the theory of gases, to diffusion, internal friction or conduction of heat, rests on the same assumption. That is a defense by precedent. The bounds above give the size of the error.[^285-10]

#### The limit of a fine grid and a large box

For the maximizing laws, (28.243) gives Gaussian weights on the velocity grid. It has to be shown that the multiplier $\beta$ of the grid approaches the multiplier of the continuous problem. Each sum over the grid factorizes into sums over one component. So consider $e^{-cu^2}$ and $u^2e^{-cu^2}$ with $c=\beta m/2$, on midpoints of cells of side $s$ between $-a$ and $a$.

On one cell a function differs from its midpoint value by at most its variation there. Thus a midpoint sum differs from the integral by at most $s$ times the total variation. The first function rises from 0 to 1 and falls again, with variation at most 2. The second has two peaks of height $1/(ec)$, with variation at most $4/(ec)$. For the tails, $\int_a^\infty e^{-cu^2}du\le\int_a^\infty(u/a)e^{-cu^2}du=e^{-ca^2}/(2ca)$. An integration by parts gives $\int_a^\infty u^2e^{-cu^2}du\le[a/(2c)+1/(4c^2a)]e^{-ca^2}$. Counting both tails,

$$\begin{aligned}
\Bigl|\sum_us\,e^{-cu^2}-\sqrt{\pi/c}\Bigr|&\le2s+\frac{e^{-ca^2}}{ca},\\
\Bigl|\sum_us\,u^2e^{-cu^2}-\frac{\sqrt\pi}{2c^{3/2}}\Bigr|&\le\frac{4s}{ec}+\Bigl(\frac ac+\frac1{2c^2a}\Bigr)e^{-ca^2}.
\end{aligned}$$

The two integrals over the whole line are derived in §28.6. For $\beta$ in any interval bounded away from 0 and infinity, the right sides tend to zero uniformly as $s\to0$ and $a\to\infty$. The mean energy on the grid, $3\cdot\tfrac m2$ times the ratio of the sums, tends to $3/(2\beta)$.

Now fix $\mu$ and let $\beta_0=3/(2\mu)$. Choose $\beta_-<\beta_0<\beta_+$ as close as desired. In the limit the mean energy exceeds $\mu$ at $\beta_-$ and falls short of it at $\beta_+$. By convergence the same is true on every sufficiently fine grid in a sufficiently large box. The grid mean decreases strictly with $\beta$, so the grid multiplier lies between $\beta_-$ and $\beta_+$. Hence it converges to $\beta_0$. In the table's second and fourth rows it is $0.999059$ and $0.99999995$ in units where the limit is 1. The value of the functional on the grid law is $\beta\mu+\ln(\sum_i\Delta e^{-\beta e_i}/\Delta_0)$, which converges too.

#### The maximum among densities

The continuum functional is $-\int F\ln(F\Delta_0)\,d^3v$ with $\int F\,d^3v=1$ and $\int (mc^2/2)F\,d^3v=\mu$. The Gaussian candidate and its energy density are

$$
F_*(\mathbf v)=\left(\frac{\beta m}{2\pi}\right)^{3/2}e^{-\beta mc^2/2},
\qquad
\beta=\frac{3}{2\mu},
\qquad
p_E(E)=\frac{2}{\sqrt{\pi}}\beta^{3/2}\sqrt E\,e^{-\beta E}
\quad(E\geq0).
\tag{28.248}
$$

Boltzmann does not carry out the variation for three components here. On p. 403 he refers for it to his paper on the thermal equilibrium of gases on which external forces act. The following proof uses (28.244) again.

Let $F$ be any density that meets the two constraints, and let $z=F/F_*$, which is defined everywhere because $F_*>0$. At each point

$$-F\ln(F\Delta_0)=-F\ln(F_*\Delta_0)-F_*\,z\ln z .$$

Since $\ln(F_*\Delta_0)$ is a constant minus $\beta$ times the energy, the first term on the right has a finite integral, the same for all admissible $F$. For $F=F_*$ it is the whole functional. Adding $F_*(z-1)$, whose integral is zero, gives

$$-\int F\ln(F\Delta_0)\,d^3v=\ln\frac{(2\pi/\beta m)^{3/2}}{\Delta_0}+\frac32
-\int F_*\,(z\ln z-z+1)\,d^3v. \tag{28.249}$$

The last integrand is nonnegative. Its integral may be infinite, in which case the functional is $-\infty$. In every case the value at $F_*$ is not exceeded, and equality holds only if $z=1$ almost everywhere. The factor $\sqrt E$ in (28.248) comes from $4\pi c^2\,dc=(4\pi\sqrt2/m^{3/2})\sqrt E\,dE$. An energy bin now carries the whole velocity-shell volume, including the integral of $\sqrt E$ across the first bin. This is the explicit change of measure that the urn required.[^285-11]

**A gas with a mean velocity.** Boltzmann adds on p. 406 the condition that the center of mass moves with a given velocity. Let $\int\mathbf vF\,d^3v=\mathbf V$ be prescribed too, with $\mu>\tfrac m2|\mathbf V|^2$. The variable $\mathbf v'=\mathbf v-\mathbf V$ has mean zero and the same volume element. Its mean energy is $\int\tfrac m2|\mathbf v'|^2F\,d^3v=\mu-\tfrac m2|\mathbf V|^2$, since the cross term is $-m\mathbf V\cdot\mathbf V$. The previous theorem applies to it, and the maximum is

$$F_*(\mathbf v)=\left(\frac{\beta m}{2\pi}\right)^{3/2}e^{-\beta m|\mathbf v-\mathbf V|^2/2},
\qquad\frac3{2\beta}=\mu-\tfrac m2|\mathbf V|^2. \tag{28.250}$$

It has mean velocity $\mathbf V$, so it is admissible, and it beats a class of densities which contains the admissible ones. This is the form Boltzmann prints, $Ce^{-h[(u-\alpha)^2+(v-\beta)^2+(w-\gamma)^2]}$ in his letters.

**The constants in full.** For the record he writes out Stirling's formula with its factor $\sqrt{2\pi x}$ on pp. 406–407. If all $K$ cells are occupied, (28.11) gives

$$\ln W=nH(q)+\tfrac12\ln(2\pi n)-\tfrac12\sum_i\ln(2\pi w_i)+\epsilon_n-\sum_i\epsilon_{w_i}. \tag{28.251}$$

The coefficient of $\ln(2\pi)$ is $(1-K)/2$. With $K=(2p+1)(2q+1)(2r+1)$ cells the print has $-(p+q+r+1)$, which adds the three factors where they should be multiplied. At a fixed grid either constant disappears after division by $n$.

#### Which volume?

The change from slips with energies to slips with velocities altered the answer. A reader may ask what makes the second urn right. Boltzmann raises the question himself on p. 404. If one modified the definition only by filling the urn in the way first described, “so würde der Satz bereits falsch sein” (“the theorem would already be false”, this book's translation). The number of slips has to be equal for equal velocity volumes $du\,dv\,dw$. His reason is that the product $d\xi\,d\eta\,d\zeta\,du\,dv\,dw$ of the elements of position and velocity keeps its value during the motion. If the molecules in one such element occupy after some time the element $d\Xi\,dH\,dZ\,dU\,dV\,dW$, then

$$d\xi\,d\eta\,d\zeta\,du\,dv\,dw=d\Xi\,dH\,dZ\,dU\,dV\,dW. \tag{28.252}$$

For the general theorem, with coordinates and momenta of any system, he cites p. 12 of Henry William Watson's *Treatise on the Kinetic Theory of Gases*. The count thus rests on a fact of mechanics after all. If the motion does not preserve a weight, states counted as equally likely at one moment are not so at the next. Equal energy steps give such a weight as soon as a force acts and energy passes between height and motion. Section 28.8 proves (28.252) and returns to Watson.[^285-12]

### Consequence

Boltzmann's method has gained a proof and a condition. For a fixed set of cells and a prescribed mean energy, the geometric or Gaussian occupation is the only maximum, and as the number of molecules grows nearly all admissible words lie close to it. For equally spaced levels the admissible words are those that meet the energy exactly. For other energies they are those whose mean lies within a window that shrinks as $1/n$. The cells must be fixed before the molecules multiply, and their volumes must be those the motion preserves. Nothing in this selects the words that a given gas passes through.

What remains of the count is a logarithm. The factorials of (28.241) have become $\Omega=-\iiint f\ln f\,du\,dv\,dw$, the measure of permutability, which is fixed up to a constant and is largest for Maxwell's law. So far it is a number attached to a distribution of velocities. Boltzmann's title promises a relation to the second law, and that requires a comparison of $\Omega$ with a quantity obtained from heat and temperature.[^285-13]

## 28.6 The factor outside the logarithm

### Situation

Boltzmann made that comparison in the last section of the same paper. Section V, which opens on p. 426, takes up the “Beziehung der Entropie zu derjenigen Grösse, welche ich als die Vertheilungswahrscheinlichkeit bezeichnet habe” (the “relation of the entropy to the quantity which I have called the probability of distribution”, this book's translation). He begins with what he calls the simplest and clearest case, a monatomic gas on which no external forces act.[^286-1]

His measure had so far lived on velocities. It now has to include positions. In the velocity calculation, he writes, it had been assumed as self-evident that the gas fills its vessel uniformly. The maximum of the enlarged expression should deliver that distribution too: it “liefert dann auch die Vertheilung der ganzen Gasmasse in dem sie umschliessenden Gefässe” (it “then also gives the distribution of the whole mass of gas in the vessel that encloses it”, this book's translation).[^286-1]

Before he computes anything he states what the measure will do. “Wir wissen, dass, wenn das Gas früher nicht im Wärmegleichgewichte war, und dem Zustande des Wärmegleichgewichtes zueilt, diese Grösse nothwendig wachsen muss” (“We know that if the gas was formerly not in thermal equilibrium, and is hastening toward the state of thermal equilibrium, this quantity must necessarily grow”, this book's translation). He then sets out to calculate its value once equilibrium has been reached. The calculation is one thing and the statement about growth is another. This section keeps them apart.[^286-2]

### Work

#### The density in six variables

Let $N$ be the number of molecules, $m$ the mass of each, $V$ the volume of the vessel, and $\mu$ the mean translational kinetic energy per molecule. Boltzmann writes $T$ for this mean energy, “die mittlere lebendige Kraft eines Gasmoleküles” (“the mean kinetic energy of a gas molecule”, this book's translation). Here $T$ is reserved for absolute temperature in kelvins. Write $\mathbf r$ for position, $\mathbf v$ for velocity and $c=|\mathbf v|$. The density $f(\mathbf r,\mathbf v)$ is a number density: $f\,d^3r\,d^3v$ counts the molecules in that element of position and velocity, so that $f$ integrates to $N$.

The logarithm needs an argument without units. Take a fixed positive reference density $f_{\rm ref}$ in the units of $f$, and integrate positions over the vessel and each velocity component from $-\infty$ to $\infty$:

$$
\Omega[f]=-\int_V\int_{\mathbb R^3} f\ln\frac{f}{f_{\rm ref}}\,d^3v\,d^3r .
\tag{28.301}
$$

This is Boltzmann's Eq. (61) with a reference added. He prints $-\int\cdots\int f\,lf\,dx\,dy\,dz\,du\,dv\,dw$, where $l$ is the natural logarithm. His form is (28.301) with $f_{\rm ref}=1$ in whatever units are in use. The additive constant of $\Omega$ is therefore fixed by the choice of $f_{\rm ref}$. The line of prose below his equation gives the last argument of $f$ as $x$. The equation itself and the list of variables show that it is $w$.[^286-2]

The position weighting enters by substitution. Pages 426 and 427 take the expression written for generalized coordinates, his Eq. (51), put $x,y,z,u,v,w$ into it and drop the accented letters. Equal weights now go to equal volumes $d^3r\,d^3v$. This is a choice of measure: the counting alone does not fix it, and the reason for it is the one from mechanics that §28.5 gave, that the motion preserves these volumes, (28.252).[^286-3]

#### What the measure counts

The count can be read directly from six-dimensional cells. Divide a bounded region into $K$ cells of equal volume $\Delta_6$. Let cell $i$ hold $w_i$ molecules, with $\sum_i w_i=N$, and write $w_i=f_i\Delta_6$. The number of ways to label the molecules is $W=N!/\prod_i w_i!$. As for (28.242), each occupied cell has $\ln w_i!=w_i\ln w_i-w_i+O(\ln(N+1))$, and an empty cell contributes exactly zero. Hence

$$
\begin{aligned}
\ln W&=\ln N!-\sum_i\bigl(w_i\ln w_i-w_i\bigr)+O\bigl(K\ln(N+1)\bigr)\\
&=N\ln N-\sum_i\Delta_6 f_i\ln(f_i\Delta_6)+O\bigl(K\ln(N+1)\bigr).
\end{aligned}
\tag{28.302}
$$

The second line uses $\ln N!=N\ln N-N+O(\ln(N+1))$. The two terms of size $N$ cancel because $\sum_i w_i=N$. The sum in the second line is the Riemann sum for (28.301) with $f_{\rm ref}=1/\Delta_6$. So at a fixed grid $\Omega=\ln W-N\ln N$, up to the stated remainder. At fixed $N$, a difference of $\Omega$ is a difference of $\ln W$. This is the sense in which the integral still counts arrangements.[^286-4]

#### The maximum fixes positions and velocities together

The competitors are all densities $f\ge0$, zero outside the vessel, with finite $\int f\,|\ln(f/f_{\rm ref})|$ and two prescribed totals: the number $N$ and the energy $U=N\mu$. The candidate is $f_*=Ae^{-ac^2}$ inside the vessel, with $A>0$ and $a>0$. It has no dependence on position. To find $A$ and $a$ we need two integrals over a line. For every $a>0$,

$$
\int_{-\infty}^{\infty}e^{-au^2}\,du=\sqrt{\frac{\pi}{a}},
\qquad
\int_{-\infty}^{\infty}u^2e^{-au^2}\,du=\frac{\sqrt\pi}{2a^{3/2}} .
\tag{28.303}
$$

Both are the integrals that §28.5 used for its limit of a fine grid. For the first, let $I(a)$ be the left side. Then $I(a)^2$ is an integral over a plane. In polar coordinates, with radius $s$,

$$
I(a)^2=\int_0^{2\pi}\!\!\int_0^\infty e^{-as^2}s\,ds\,d\theta
=2\pi\Bigl[-\frac{e^{-as^2}}{2a}\Bigr]_0^\infty=\frac{\pi}{a}.
\tag{28.304}
$$

The integrand of $I$ is positive, so $I(a)=\sqrt{\pi/a}$. For the second, differentiate $I$ with respect to $a$. For $a$ near a value $a_0$, say $a>a_0/2$, the derivative of the integrand is bounded in size by $u^2e^{-a_0u^2/2}$, which is integrable. The derivative may therefore be taken under the integral sign. The left side becomes $-\int u^2e^{-au^2}du$. The right side becomes $-\tfrac12\sqrt\pi\,a^{-3/2}$. This is the second integral.

Over the three velocity components $e^{-ac^2}$ is a product of three such factors. The integral of $e^{-ac^2}$ is therefore $I^3$. The integral of $c^2e^{-ac^2}$ is a sum of three equal terms, each the second integral times $I^2$. Division gives the mean square speed:

$$
\int_{\mathbb R^3} e^{-ac^2}\,d^3v=\left(\frac{\pi}{a}\right)^{3/2},
\qquad
\frac{\int_{\mathbb R^3}c^2 e^{-ac^2}\,d^3v}
     {\int_{\mathbb R^3}e^{-ac^2}\,d^3v}=\frac{3}{2a}.
\tag{28.305}
$$

The number condition is $AV(\pi/a)^{3/2}=N$. The energy condition is $\mu=(m/2)\langle c^2\rangle=3m/(4a)$. Both constants are now fixed:

$$
 f_*=\frac{N}{V}\left(\frac{a}{\pi}\right)^{3/2}e^{-ac^2},
 \qquad a=\frac{3m}{4\mu},
 \qquad U=\int_V\int_{\mathbb R^3}\frac{mc^2}{2}f_*\,d^3v\,d^3r=N\mu.
\tag{28.306}
$$

This is $(N/V)F_*$ with $F_*$ the velocity density of (28.248), since $\beta m/2=3m/(4\mu)=a$. Since $a/\pi=3m/(4\pi\mu)$, it is also the density Boltzmann writes on p. 427, here with $\mu$ for his $T$:
$$
f_*=\frac{N}{V(4\pi\mu/3m)^{3/2}}\,e^{-3mc^2/(4\mu)} .
\tag{28.307}
$$
He states it as the form for thermal equilibrium. Section V, pp. 426 to 435, gives no proof that it is the maximum for these two totals. Here is one. It extends the argument of (28.249) to positions.[^286-5]

Take any competitor $f$ and put $z=f/f_*$. In $\Omega[f_*]-\Omega[f]$ add and subtract $\int f\ln(f_*/f_{\rm ref})$:

$$
\Omega[f_*]-\Omega[f]
=\int f\ln\frac{f}{f_*}
+\int (f-f_*)\ln\frac{f_*}{f_{\rm ref}} ,
\tag{28.308}
$$

with all integrals over $d^3v\,d^3r$. Now $\ln(f_*/f_{\rm ref})$ is a constant minus $ac^2$. The integral of the constant against $f-f_*$ vanishes because both densities hold $N$ molecules. The integral of $ac^2$ against $f-f_*$ vanishes because both have energy $N\mu$. The second term is therefore zero. In the first term add $\int(f_*-f)=0$. This gives

$$
\Omega[f_*]-\Omega[f]=\int_V\int_{\mathbb R^3} f_*\,\bigl(z\ln z-z+1\bigr)\,d^3v\,d^3r\ \ge 0 .
\tag{28.309}
$$

The bracket is the one in (28.244). Its derivative is $\ln z$, its only minimum for $z>0$ is zero at $z=1$, and it tends to one as $z\to0$. The integral vanishes only if $f=f_*$ except on a set of zero volume. So among all densities with these two totals the largest $\Omega$ belongs to the one that is uniform in position and Maxwellian in velocity. Neither property was assumed for $f$.

An example shows the size of the difference. Keep the Maxwellian velocities but put three quarters of the molecules into one half of the vessel and one quarter into the other. The density is $\tfrac32 f_*$ in the first half and $\tfrac12 f_*$ in the second. The first term of the split above gives $N[\tfrac34\ln\tfrac32+\tfrac14\ln\tfrac12]=0.13081\,N$, and this is the amount by which $\Omega$ falls short of its maximum. For seven molecules it is $0.9157$.

#### The value at equilibrium

Now put $f_*$ into (28.301). The logarithm is $\ln(A/f_{\rm ref})-ac^2$, with $A=(N/V)(a/\pi)^{3/2}$. The first term is constant and integrates against $f_*$ to $N\ln(A/f_{\rm ref})$. The second gives $-aN\langle c^2\rangle=-3N/2$ by (28.305). The minus sign in front reverses both:

$$
\begin{aligned}
\Omega_*(V,\mu)
 &=\frac{3N}{2}-N\ln\frac{A}{f_{\rm ref}}
 =\frac{3N}{2}+N\ln\!\left[
 \frac{V f_{\rm ref}}{N}\left(\frac{4\pi\mu}{3m}\right)^{3/2}\right].
\end{aligned}
\tag{28.310}
$$

At fixed $N$, $m$ and $f_{\rm ref}$ its differential is
$$
d\Omega_*=N\frac{dV}{V}+\frac{3N}{2}\frac{d\mu}{\mu}.
\tag{28.311}
$$
With $f_{\rm ref}=1$, (28.310) is Boltzmann's Eq. (62), in his letters $\Omega=\tfrac{3N}{2}+N\,l\bigl[V(4\pi T/3m)^{3/2}\bigr]-N\,lN$. On p. 434 Boltzmann himself sets his measure beside the expression 95) of his paper of 1872. That expression has the opposite sign to $\Omega$, he writes, and “Mit negativem Zeichen genommen aber ist er um $NlN$ grösser als $\Omega$” (“taken with the negative sign, however, it is greater than $\Omega$ by $NlN$”, this book's translation). His reasons are that in 1872 he sought a quantity that must decrease, and that he used $f^*$ in place of $f$. The one-atom quantity $E^*$ of (24.310) stands in just this relation: $-E^*=\Omega_*+N\ln N$.

Two consequences of (28.310) are used below. First, two boxes of the same gas in the same state, each with $N$ molecules in volume $V$, hold together $2N$ molecules in $2V$. The ratio $V/N$ is unchanged, so $\Omega_*(2V,\mu)$ for $2N$ molecules is $2\,\Omega_*(V,\mu)$ for $N$. The term $-N\ln N$ does this. Second, a worked case. Take the invented values $N=7$, $V=3$, $\mu=2$, $m=1$ in consistent units, with $f_{\rm ref}=1$. Then $a=0.375$, $U=14$ and $\Omega_*=26.8873$. Doubling the volume raises $\Omega_*$ by $7\ln2=4.8520$. Doubling the mean energy instead raises it by $\tfrac32\cdot7\ln2=7.2780$. The coefficient $3/2$ records three velocity components, each of whose Gaussian widths grows as $\sqrt\mu$.[^286-6]

#### Heat, calculated without the measure

Boltzmann now computes the entropy by a route that does not mention $\Omega$. He writes $dQ$ for the heat supplied to the gas and sets
$$
dQ=N\,dT+p\,dV\quad(63),\qquad pV=\frac{2N}{3}\,T\quad(64),
\tag{28.312}
$$
with $T$ his mean kinetic energy and $p$ the pressure per unit area. Equation (63) is the first law for a gas whose internal energy is $N$ times the mean kinetic energy, and whose only work is compression or expansion. That holds for point molecules without forces between them. Equation (64) he quotes. It is the kinetic pressure relation of Chapter 22, and it can be obtained from $f_*$.[^286-7]

Consider a flat wall normal to the $x$ axis. A molecule with $v_x>0$ that reflects elastically gives the wall the momentum $2mv_x$. In a time $dt$, the molecules of velocity element $d^3v$ that reach an area $dA$ fill a volume $v_x\,dt\,dA$, so they number $f_*v_x\,d^3v\,dt\,dA$. Momentum per unit time and area is the pressure. The integrand $v_x^2f_*$ is even in $v_x$, so twice its integral over $v_x>0$ is its integral over all $v_x$. The three mean squares $\langle v_x^2\rangle,\langle v_y^2\rangle,\langle v_z^2\rangle$ are equal by rotational symmetry and add to $\langle c^2\rangle=2\mu/m$. Therefore

$$
P=\int_{v_x>0}(2mv_x)\,v_x f_*\,d^3v=m\int_{\mathbb R^3}v_x^2f_*\,d^3v
=m\,\frac NV\,\frac{\langle c^2\rangle}{3}=\frac{2N\mu}{3V}.
\tag{28.313}
$$

A reversible change is a path through equilibrium states $(V,\mu)$. Along it, $\delta Q_{\rm rev}=dU+P\,dV=N\,d\mu+(2N\mu/3V)\,dV$. This is not the differential of any function of $V$ and $\mu$: the derivative of the first coefficient $N$ with respect to $V$ is zero, while the derivative of the second with respect to $\mu$ is $2N/(3V)$. Divide by $\mu$ and both cross derivatives vanish:

$$
\frac{\delta Q_{\rm rev}}{\mu}
=N\frac{d\mu}{\mu}+\frac{2N}{3}\frac{dV}{V}.
\tag{28.314}
$$

Now compare with the measure. Two thirds of (28.311) is (28.314), term by term:
$$
\frac{\delta Q_{\rm rev}}{\mu}=\frac23\,d\Omega_* .
\tag{28.315}
$$
Both right sides integrate to logarithms of ratios of the end values. From a reference state $(V_0,\mu_0)$ to a state $(V_1,\mu_1)$,

$$
\int_0^1\frac{\delta Q_{\rm rev}}{\mu}
=\frac{2N}{3}\ln\!\left[
\frac{V_1}{V_0}\left(\frac{\mu_1}{\mu_0}\right)^{3/2}
\right]
=\frac23\bigl(\Omega_{*,1}-\Omega_{*,0}\bigr).
\tag{28.316}
$$

Two paths between the same states show what the division by $\mu$ achieves. Go from $(V,\mu)$ to $(2V,2\mu)$. On path A, heat at fixed volume until the energy has doubled, then expand at that energy. On path B, expand first and heat afterwards. The heat supplied differs:

$$
\begin{aligned}
Q_{\rm A}&=N\mu+\tfrac{2N}{3}(2\mu)\ln2=1.92420\,N\mu,\\
Q_{\rm B}&=\tfrac{2N}{3}\mu\ln2+N\mu=1.46210\,N\mu,\\
\int_{\rm A}\frac{\delta Q}{\mu}&=N\ln2+\tfrac{2N}{3}\ln2=1.15525\,N,\\
\int_{\rm B}\frac{\delta Q}{\mu}&=\tfrac{2N}{3}\ln2+N\ln2=1.15525\,N.
\end{aligned}
\tag{28.317}
$$

The change of measure between these states is $\Delta\Omega_*=(1+\tfrac32)N\ln2=1.73287\,N$, and two thirds of it is $1.15525\,N$.

#### The line at the foot of p. 427

Boltzmann's last line on p. 427 gives the entropy of the gas as
$$
\int\frac{dQ}{T}=\frac23N\cdot l\bigl(V\cdot T^{2/3}\bigr)+C .
\tag{28.318}
$$
The factor $2/3$ stands twice: outside the logarithm, and as the exponent of $T$ inside it. Differentiate what is printed:

$$
d\Bigl[\frac{2N}{3}\ln\bigl(V\mu^{2/3}\bigr)\Bigr]
=\frac{2N}{3}\frac{dV}{V}+\frac{4N}{9}\frac{d\mu}{\mu}.
\tag{28.319}
$$

The volume term agrees with (28.314). The energy term has the coefficient $4N/9$ where (28.314) needs $N$. More generally, $\tfrac{2N}{3}\ln(V\mu^k)$ has the energy coefficient $2Nk/3$, which equals $N$ only for $k=3/2$. So the outer factor is right and the inner exponent must be $3/2$. The same page says so: Eqs. (62) and (64) just above carry $T^{3/2}$ and $2N/3$. At fixed volume, doubling $\mu$ gives $\int\delta Q/\mu=N\ln2=0.69315\,N$ from the first law, and the line as printed gives $\tfrac49N\ln2=0.30807\,N$.[^286-8]

#### Equation (65) and its constant

<figure id="fig28-16" class="fig gallery">
<a href="img/boltzmann-permutability-reprint.jpg"><img src="img/boltzmann-permutability-reprint.jpg" alt="Equation (65) with the factor outside the measure, in the reprint of 1909." width="575" height="909"></a>
<figcaption><strong>Fig. 28.16.</strong> Equation (65) with the factor outside the measure, in the reprint of 1909. <a href="https://books.google.com/books?id=YdFLAQAAMAAJ&amp;pg=PA216">Wissenschaftliche Abhandlungen II, p. 216</a></figcaption>
</figure>

The slip does not travel to the next page. P. 428 opens: “Da hier $N$ als eine rein Constante anzusehen ist, so ist bei passender Bestimmung dieser Constante” (“Since $N$ is here to be regarded as a pure constant, with a suitable determination of this constant”, this book's translation)
$$
\int\frac{dQ}{T}=\frac23\,\Omega .\qquad(65)
\tag{28.320}
$$
Here the factor $2/3$ stands alone. The words about the constant can be made explicit. With the exponent corrected, $\tfrac{2N}{3}\ln(V\mu^{3/2})+C$ equals $\tfrac23\Omega_*$ from (28.310) with $f_{\rm ref}=1$ exactly when

$$
C=\frac23\left[\frac{3N}{2}+\frac{3N}{2}\ln\frac{4\pi}{3m}-N\ln N\right]
=N+N\ln\frac{4\pi}{3m}-\frac{2N}{3}\ln N .
\tag{28.321}
$$

In the worked case, $C=7.9460$, $\tfrac{2N}{3}\ln(V\mu^{3/2})=9.9789$, and their sum is $\tfrac23\Omega_*=17.9249$. The constant depends on $N$ and on $m$. Equation (65) is a statement about one fixed quantity of one gas. It does not test how $\Omega$ depends on the number of molecules.[^286-9]

Boltzmann draws the consequence for “jede sogenannte umkehrbare Zustandsänderung” (“every so-called reversible change of state”, this book's translation). That is one during which the gas is in thermal equilibrium, or may be regarded as infinitely close to it. For such a change the increase of $\tfrac23\Omega$ equals $\int dQ/T$ over the whole change, and so equals the increase of the entropy. Here, as in (28.318) and (28.320), $T$ is his mean kinetic energy, this book's $\mu$. His $\int dQ/T$ is the $\int\delta Q_{\rm rev}/\mu$ of (28.316), a number without units, and the entropy in kelvin units is $\tfrac32k_B$ times it. He then checks it for a small quantity of heat: from (63) and (64), $dQ=N\,dT+\tfrac{2N}{3V}T\,dV$, and from (62), $d\Omega=N\,dV/V+\tfrac{3N}{2}\,dT/T$. These are (28.314) and (28.311) in his letters. They are correct.[^286-10]

#### The same result in kelvins

For this gas $PV=Nk_BT$, and (28.313) gives $PV=2N\mu/3$. Hence $\mu=\tfrac32k_BT$. Entropy is defined by $dS=\delta Q_{\rm rev}/T$, so for equilibrium changes at fixed $N$,

$$
dS=\frac{\delta Q_{\rm rev}}{T}
=\frac{3k_B}{2}\frac{\delta Q_{\rm rev}}{\mu}
=\frac{3k_B}{2}\cdot\frac23\,d\Omega_*
=k_B\,d\Omega_*.
\tag{28.322}
$$

The factor $2/3$ in Boltzmann's comparison is the price of measuring temperature by the mean kinetic energy. The equation fixes $S-k_B\Omega_*$ only as a constant at each $N$.

For one mole of a monatomic ideal gas, $N$ is Avogadro's number and $Nk_B=R=8.31446\ {\rm J/K}$. At $300\ {\rm K}$ the mean kinetic energy is $\mu=6.2129\times10^{-21}\ {\rm J}$. Then

$$
\begin{aligned}
\text{volume doubled:}&\quad \Delta S=R\ln2=5.7631\ {\rm J/K},\\
\text{temperature doubled, fixed volume:}&\quad \Delta S=\tfrac32R\ln2=8.6447\ {\rm J/K},\\
\text{as the foot of p. 427 would have it:}&\quad \Delta S=\tfrac23R\ln2=3.8421\ {\rm J/K}.
\end{aligned}
\tag{28.323}
$$

The reversible isothermal expansion behind the first line takes in $RT\ln2=1728.94\ {\rm J}$. The heating behind the second takes in $\tfrac32R\cdot300\ {\rm K}=3741.5\ {\rm J}$.

#### From one gas to all bodies

On the same page Boltzmann moves beyond the gas he has computed. It is known, he writes, that the total entropy of a system of bodies stays constant if all changes in it are reversible, and must grow if some are not. “Gemäss der Gleichung 65) muss also auch die Summe der Permutabilitätsmasse aller Körper $\Sigma\Omega$ oder das gesammte Permutabilitätsmass derselben zunehmen” (“According to Equation 65), then, the sum of the measures of permutability of all the bodies, $\Sigma\Omega$, or their total measure of permutability, must also increase”, this book's translation).[^286-10]

The inference has a definite content. Suppose every body $j$ is in equilibrium before and after, and each satisfies $S_j=k_B\Omega_j+{\rm const}$ with a constant that does not change. Then

$$
\Delta\sum_j S_j=k_B\,\Delta\sum_j\Omega_j ,
\tag{28.324}
$$

and the second law for the left side carries over to the right side. The premise is (65) for every body. What has been computed at this point is (65) for a monatomic ideal gas without external forces. For such gases the conclusion follows. On pp. 431 to 434 he carries the computation further, to a gas in motion, a heavy gas, mixtures, and molecules of many atoms under external forces, and compares the result with expressions of his earlier papers. For liquids and solids an $\Omega$ has still to be compared with their heat.

He claims more than this. The measure, he writes, is identical with the entropy for thermal equilibrium “bis auf einen constanten Factor und Addenden” (“up to a constant factor and addend”, this book's translation). But it also keeps a meaning during an irreversible process and increases all the while. In 1872 he had written that the corresponding integral agreed with the entropy of one-atom gases up to a constant factor and addends (§24.6). On pp. 429 and 430 he sorts the new claim into two propositions. The first is about bodies that are in equilibrium at both ends. The second is about a gas that need not be: its entropy cannot then be calculated, but its measure of permutability still can, and will necessarily be greater than before. He says that he will soon show how this extends to several gases, to molecules of many atoms and to external forces. The step to arbitrary bodies he assumes, in so many words: “Setzen wir die Ausdehnbarkeit des letzteren Satzes für beliebige Körper voraus” (“If we presuppose that the latter proposition can be extended to any bodies”, this book's translation).[^286-11]

On that assumption he prints the general proposition in spaced type. For any system of bodies going through any change, with end states that need not be equilibrium states, “dann wird immer das Permutabilitätsmass aller Körper im Verlaufe der Zustandsveränderungen fortwährend wachsen und kann höchstens constant bleiben” (“then the measure of permutability of all the bodies will always grow continually in the course of the changes of state and can at most remain constant”, this book's translation), the latter as long as all bodies stay infinitely close to equilibrium. The argument on p. 428 runs from (65) and the second law for heat. The comparison (28.316) relates equilibrium states only and supplies no growth along a path. Growth toward equilibrium is what he had said on p. 427 was known. Chapter 24 proved such growth for his equation of 1872 under an assumption about the pairs of molecules that enter collisions. The reversal that opened this chapter is the reason the assumption has to be stated.

He closes the section with his own estimate of how far the results reach. “Bis hieher können die Sätze an der Hand der Gastheorie vollkommen exact bewiesen werden” (“Up to this point the propositions can be proved completely exactly by means of the theory of gases”, this book's translation). For liquids and solids he gives up an exact treatment in advance. He judges it probable, all the same, that his propositions are not confined to gases but state a general law of nature, “wenngleich eine exacte mathematische Behandlung alle dieser Fälle dermalen noch auf ausserordentliche Schwierigkeiten zu stossen scheint” (“although an exact mathematical treatment of all these cases still seems at present to meet with extraordinary difficulties”, this book's translation).[^286-12][^286-11]

#### His vessel with a partition

Boltzmann gives an example. A vessel is divided into two halves by an infinitely thin partition. Its other walls are very thin, so that the heat they take up can be neglected, and the vessel is surrounded by other very large masses of gas. One half holds an ideal gas and the other is empty. The partition is pulled away suddenly, without noticeable work, and the gas spreads through the whole vessel. Then a heavy piston compresses it reversibly back to its old volume. To keep everything a gas, he lets the piston be a heavy gas enclosed in thin firm walls, which does nothing but sink.[^286-13]

Follow the measure with (28.310), writing $N$ for the molecules in the vessel. In the expansion the gas takes no heat and does no work, so $\mu$ keeps its value and $\Omega_*$ rises by $N\ln2$. Nothing else changes. In the compression the surroundings hold the gas at the same $\mu$, and the gas returns to its first state: $\Omega_*$ falls by $N\ln2$. The sinking piston gas is only displaced. The integral (28.301) does not depend on where the vessel sits, since a shift of $\mathbf r$ changes the region of integration and the argument of $f$ together. The work done on the gas in the vessel is $\int P\,dV=\tfrac23N\mu\ln2$. With $\mu$ constant it all leaves as heat into the surroundings.

Let those surroundings be a monatomic gas of $N'$ molecules at fixed volume, at first at the same $\mu$. The heat $\tfrac23N\mu\ln2$ raises its mean energy by that amount divided by $N'$, so between its first and last equilibrium states (28.310) changes by

$$
\Delta\Omega_{\rm sur}=\frac{3N'}{2}\ln\!\left(1+\frac{2N\ln2}{3N'}\right)
\ \xrightarrow[N'\to\infty]{}\ N\ln2 .
\tag{28.325}
$$

For $N'=10N$ this is $0.67761\,N$. For $N'=1000N$ it is $0.69299\,N$, against $\ln2=0.69315$. At finite $N'$ the surroundings warm above $\mu$, so their taking heat from the gas at $\mu$ is not reversible and the compression described here is not exactly the one Boltzmann asks for. It becomes so in the limit of very large surroundings. There they gain what the enclosed gas gained in the expansion. Boltzmann's words are “um ebensoviel” (“by just as much”, this book's translation). In that limit, over the whole process the enclosed gas and the piston are unchanged and the total has risen by $N\ln2$.

The heat account agrees. The gas in the vessel has gone through a cycle. Its only heat exchange is $-\tfrac23N\mu\ln2$ during the compression, so $\oint\delta Q/\mu=-\tfrac23N\ln2=-0.46210\,N$, while its entropy has not changed. The integral falls short of the change of entropy. Boltzmann says that it is smaller by the “uncompensirte Verwandlung” (“uncompensated transformation”, this book's translation) that took place in the expansion. This is Clausius's inequality $\oint\delta Q/T\le0$ with a strict sign.[^286-14]

The same expansion can be isolated from all heat. Make the outer walls insulating, so that only the removal of the partition happens. The internal energy and therefore the final temperature are unchanged, and the volume goes from $V$ to $2V$. Then

$$
\Delta\Omega_* = N\ln2,\qquad
\Delta S=Nk_B\ln2,\qquad Q_{\rm actual}=0.
\tag{28.326}
$$

The entropy difference is read from a different process joining the same end states, the reversible isothermal expansion, where $\int_V^{2V}P\,dV/T=Nk_B\ln2$. That heat belongs to the comparison path. The insulated expansion passes through states in which the gas as a whole has no equilibrium pressure or temperature, so (28.314) cannot be applied along it. This insulated version is an idealization made here. Boltzmann's vessel had thin walls and gas around it.

### Consequence

For a monatomic ideal gas at equilibrium, two independent calculations now agree. One integrates $-f\ln f$ for the Maxwellian density. The other integrates heat divided by mean kinetic energy along a reversible path. Their ratio is $3/2$, or $k_B$ once temperature is measured in kelvins, up to a constant that depends on $N$. The wrong exponent at the foot of p. 427 does not enter the correct Eq. (65) on p. 428. The agreement does not show that $\Omega$ grows along a path away from equilibrium.

The gas in this calculation has a definite capacity for heat. At fixed volume $C_V=(\partial U/\partial T)_{V,N}=\tfrac32Nk_B$, since $U=N\mu=\tfrac32Nk_BT$. It counts translational kinetic energy only. Maxwell had raised a separate difficulty in 1875. Measured heat increments test how much energy a real gas stores for each degree, and whether three translational motions are enough. A column of mercury vapor gave Kundt and Warburg a way to make the comparison with sound.[^286-15]

## 28.7 Strasbourg, 1875–1876. The sound of a gas

### Situation

On 18 February 1875 James Clerk Maxwell lectured to the Chemical Society. *Nature* printed the lecture in two parts, on 4 and 11 March. In the second part he compared the molecular theory with the measured heats of gases. For air and several other gases the ratio of the specific heat at constant pressure to that at constant volume was 1·408. Maxwell reduced this number to a count of the variables of a molecule and obtained $n+e=4{\cdot}9$. He wrote: “And here we are brought face to face with the greatest difficulty which the molecular theory has yet encountered, namely, the interpretation of the equation n + e = 4·9.”[^287-1]

The difficulty had two sides. A molecule that is a mere material point gives a ratio of 1·66, “which is too great for any real gas”. But the spectroscope shows that a molecule can vibrate with a constant period. It cannot then be a mere point, and Maxwell said that such a system “cannot have less than six variables”. The largest ratio then possible is 1·33, too small for hydrogen, oxygen, nitrogen, carbonic oxide, nitrous oxide and hydrochloric acid. Boltzmann had suggested that the explanation lay in the action between the molecules and the ether around them. Maxwell replied in print that this help would only increase the calculated specific heat, “which is already too great”.[^287-1]

By July 1875 August Kundt and Emil Warburg had reported a measurement on a gas that chemists counted as monatomic. Warburg, born at Altona in 1846, had gone to Strasbourg in 1872 and left for Freiburg in 1876. Kundt held a chair at Strasbourg. A short report by the two appeared in the *Berichte* of the German Chemical Society in July 1875. The full account, “Ueber die specifische Wärme des Quecksilbergases” (translation by this book: “On the specific heat of mercury gas”), filled pages 353 to 369 of the third issue of the *Annalen der Physik und Chemie* for 1876.[^287-2]

### Work

#### Maxwell's count of the heat

Maxwell did not assume that a molecule is made of atoms. He assumed only that its position and configuration are fixed by $n$ variables. Three of them locate the center of mass, and the other $n-3$ fix the configuration about it. Let $K_{\rm tr}$ be the kinetic energy of the motion of the centers of mass, for all the molecules in unit mass of gas. Boltzmann's result, which Maxwell used, gives each variable an equal share of kinetic energy. The internal kinetic energy is then $(n-3)K_{\rm tr}/3$. The potential energy inside the molecules also rises with temperature, by an amount that depends on the unknown law of force. Maxwell wrote the three increments in the proportion $3:(n-3):e$, with $e$ positive. Their sum is the increase of the energy $U$ of the gas,

$$dU=\left(1+\frac{n-3}{3}+\frac e3\right)dK_{\rm tr}=\frac{n+e}{3}\,dK_{\rm tr}.$$

At constant volume no work is done, and all the heat goes into $dU$. At constant pressure the gas also pushes back its surroundings. Chapter 22 shows that the pressure of a dilute gas is two thirds of its translational kinetic energy per unit volume, $PV=\tfrac23K_{\rm tr}$. With $P$ fixed, the work is $P\,dV=\tfrac23\,dK_{\rm tr}$, which is two more units on a scale where $dK_{\rm tr}$ counts as three. The heats at constant volume and at constant pressure are therefore in the proportion $(n+e):(n+e+2)$:

$$\frac{C_P}{C_V}=\frac{n+e+2}{n+e}=1+\frac2{n+e},
\qquad n+e=\frac{2}{1.408-1}=4.90196\ldots . \tag{28.361}$$

Maxwell printed the two heats themselves, and they follow in one line. For unit mass the gas law gives $PV=p_0V_0\,\theta/273$, where $\theta$ is the absolute temperature and $p_0$ and $V_0$ are the pressure and volume at 273. Then $dK_{\rm tr}/d\theta=\tfrac32p_0V_0/273$. Multiply by $(n+e)/3$ and divide by Joule's equivalent $J$, which converts units of work into units of heat. The result is $(n+e)\,p_0V_0/(2J\cdot273)$ at constant volume. At constant pressure $n+e$ becomes $n+e+2$. These are Maxwell's two expressions. He also compared them with the specific heats that Regnault had measured, and found that $n+e$ for air and several other gases could not be more than 4·9.[^287-1]

The bounds follow from (28.361). A point has $n=3$ and $e=0$, so the ratio is $5/3$. A system that can change its form has, on Maxwell's count, at least six variables. Two points, for example, need three coordinates each. With $n\ge6$ and $e\ge0$ the ratio is at most $1+2/6=4/3$. No value of $n$ and $e$ allowed by either case gives $n+e=4.9$. A spectrum with many lines requires many more than six variables, and each one lowers the ratio further.

#### The same count in Boltzmann's letters

Boltzmann wrote the count in a form that separates kinetic energy from work against internal forces. He laid it before the Vienna Academy on 14 December 1876, after the mercury measurement. It is brought forward here because the rest of the episode uses it. He credited Maxwell and Watson with the generalization of his own theorem and took over their term “degrees of freedom”. Let $m_{\rm c}$ be the number of independent variables that fix the position of all parts of a molecule (Boltzmann's letter is $m$; in this chapter $m$ is a mass). Let $w$ be the heat that raises the translational energy of the molecules by the amount belonging to one degree of temperature. The heat going into all molecular kinetic energy is to $w$ as $m_{\rm c}$ is to 3, so it is $m_{\rm c}w/3$. Let the heat spent on the work of the internal forces be $\kappa$ times that kinetic part (Boltzmann's letter is $k$). He neglected the work of the forces between one molecule and another, which he took from Joule's experiment to vanish almost completely in a gas that does not condense. At constant volume, then,

$$C_V=\frac{m_{\rm c}w}{3}+\kappa\,\frac{m_{\rm c}w}{3}=\frac{m_{\rm c}w}{3}(1+\kappa).$$

At constant pressure the outer work adds $2w/3$, by the same relation $PV=\tfrac23K_{\rm tr}$ as before. Dividing,

$$C_V=\frac{m_{\rm c} w}{3}(1+\kappa),\qquad
C_P=C_V+\frac{2w}{3},\qquad
\gamma=1+\frac2{m_{\rm c}(1+\kappa)} . \tag{28.362}$$

Here $\gamma=C_P/C_V$. Boltzmann himself wrote $\gamma'$ and $\gamma$ for the two heat capacities of unit weight, so his ratio is printed as $\gamma'/\gamma$. Maxwell's $n+e$ is $m_{\rm c}(1+\kappa)$ here.[^287-3]

#### What Kundt and Warburg set out to decide

<figure id="fig28-17" class="fig gallery">
<a href="img/kundt-album-1885.jpg"><img src="img/kundt-album-1885.jpg" alt="August Kundt, carte de visite, 1885. The photographer is not named." width="801" height="1269"></a>
<figcaption><strong>Fig. 28.17.</strong> August Kundt, carte de visite, 1885. The photographer is not named. <a href="https://commons.wikimedia.org/wiki/File:Das_Fotoalbum_f%C3%BCr_Weierstra%C3%9F_028_(August_Kundt).jpg">Wikimedia Commons, Das Fotoalbum für Weierstraß 028 (August Kundt)</a></figcaption>
</figure>

The paper opens with the theory, and it opens with Clausius. For an ideal gas whose specific heat does not depend on temperature, the total energy $H$ and the translational energy $K$ satisfy $H/K=\tfrac23\cdot1/(k-1)$, where $k$ is the ratio of the specific heats. A material point has $H=K$, so $k=1.666\ldots$. For elastic molecules that are not spheres, Maxwell had found $H=2K$, so $k=1.333\ldots$. For a molecule of $n$ atoms held together by forces, the authors took Boltzmann's theorem that each atom has on average the translational kinetic energy of the whole molecule. The kinetic part of $H$ is then $nK$. Note that their $n$ counts atoms, not variables.[^287-4]

Call the mean potential energy of all the molecules $\varphi$. Then $dH=n\,dK+d\varphi$. They took unit mass, so that $K=\tfrac32R\tau$, with $\tau$ the absolute temperature and $R$ the gas constant of that mass, and they set $\varepsilon=(1/R)\,\partial\varphi/\partial\tau$. Dividing by $dK/d\tau=\tfrac32R$ gives

$$\frac{\partial H/\partial\tau}{\partial K/\partial\tau}=n+\frac23\varepsilon .$$

The first equation, applied to the increments, says that the same quotient is $\tfrac23/(k-1)$. Solve for $k$:

$$k-1=\frac{2/3}{n+\tfrac23\varepsilon}=\frac{2}{3n+2\varepsilon},\qquad
k=\frac{2+3n+2\varepsilon}{3n+2\varepsilon}.$$

The page prints $k=(2+3n+\varepsilon)/(3n+\varepsilon)$, with $\varepsilon$ where their own definition requires $2\varepsilon$. They give the formula as Maxwell's and note that he wrote $n$ in place of $3n$ because he counted variables. The slip does not touch their argument. It uses only the sign of $\varepsilon$ and the case $\varepsilon=0$, and there the two forms agree.[^287-4]

The argument is short, and it rests on a premise that the authors stated: “Nimmt man an, daß dieselben Theilchen, welche Träger der mechanischen und thermischen Eigenschaften der Gase sind, bei den chemischen Reactionen in Wechselwirkung treten” (translation by this book: “If one assumes that the same particles that carry the mechanical and thermal properties of gases are those that interact in chemical reactions”). Then the reactions require that a molecule of oxygen, nitrogen or hydrogen consist, in Boltzmann's theory, of at least two material points. The paper does not test the premise. With $n=2$ the formula gives $k$ equal to 1.333 when $\varepsilon=0$ and smaller when $\varepsilon$ is positive. With more atoms $k$ is smaller still. But the experiments on these three gases gave values between 1.395 and 1.413. “Keine der oben angedeuteten Annahmen über die Constitution eines Gasmolecüls giebt also von dem experimentellen Werth des k Rechenschaft und es besteht hier zur Zeit ein ungelöster Widerspruch zwischen der Erfahrung und der Theorie.” (Translation by this book: “None of the assumptions indicated above about the constitution of a gas molecule accounts for the experimental value of $k$, and there is here at present an unresolved contradiction between experience and theory.”)[^287-5]

There are gases, they went on, that the chemical reactions make monatomic if hydrogen is taken as diatomic. Mercury vapor is one, “worauf Hr. Baeyer uns hinwies” (translation by this book: “to which Mr. Baeyer drew our attention”). Suppose its ratio came out at 1.667. That would not at once remove the difficulty for hydrogen, nitrogen and oxygen. There would then be reason, they wrote, to assume that the cause of the contradiction “nicht in den Grundprincipien dieser stecke, sondern in der Art ihrer Anwendung auf die vorliegende Frage” (translation by this book: “does not lie in the basic principles of the theory but in the way of applying them to the question at hand”). The measurement was thus a test of the principles on a case where the application is simplest. The authors also recorded that Naumann had asked in 1867 whether mercury, as a monatomic gas, might have $H/K=1$ and so the smallest possible specific heat.[^287-5]

#### A glass tube, two dusts and fifty burners

<figure id="fig28-18" class="fig gallery">
<a href="img/mercury-apparatus.jpg"><img src="img/mercury-apparatus.jpg" alt="Part of Plate VI of the Annalen, 1876. Figures 1 to 3 belong to Kundt and Warburg: one end of the sounding tube (Fig. 1), the heating boxes over the burners (Fig. 2) and their cross-section (Fig. 3); Figs. 1 and 2 continue on the facing leaf. The other drawings, among them those numbered 7 to 11, belong to other articles. The engraver is not named." width="1320" height="1457"></a>
<figcaption><strong>Fig. 28.18.</strong> Part of Plate VI of the Annalen, 1876. Figures 1 to 3 belong to Kundt and Warburg: one end of the sounding tube (Fig. 1), the heating boxes over the burners (Fig. 2) and their cross-section (Fig. 3); Figs. 1 and 2 continue on the facing leaf. The other drawings, among them those numbered 7 to 11, belong to other articles. The engraver is not named. <a href="https://archive.org/details/sim_annalen-der-physik_1876_157_4/page/n176/mode/1up">Annalen der Physik und Chemie 157, issue 4 binding</a></figcaption>
</figure>

The method was Kundt's, which the paper calls the method given earlier by one of its two authors. A glass tube rubbed so that it sounds drives the gas at its end into a standing wave. A light powder in the gas collects into a pattern, and the spacing of the pattern gives half a wavelength. If the same tone drives two gases, the two spacings compare their sound speeds. The authors named two main difficulties: to produce sharp enough standing waves in a space holding only mercury vapor at about 300 °C, and to determine the temperature of that space accurately enough.[^287-6]

The sounding tube was in two sections of unequal width, separated by a glass wall. It was held at nodes and rubbed to give its third longitudinal tone. One section held the mercury. Inside it lay a second, open tube, held by wires at two nodes, with a little ignited silica as the powder. The inner tube was needed. In the outer tube alone, the transverse vibrations that always accompany the longitudinal ones spoiled the figures. A weighed quantity of mercury went in through a side outlet. The apparatus was dried by admitting dry air many times, pumped out as far as the mercury pump allowed, and sealed. The other end of the sounding tube reached into a tube of room air about 1600 mm long, dusted with lycopodium spores.[^287-6]

The mercury section sat in three nested boxes heated by about 50 Bunsen burners. Beside it at the same height lay a cylindrical glass tube that took the place of the usual small bulb of an air thermometer, connected to its gauge outside. Two mercury thermometers reached into the inner box from outside. The burners were adjusted until both showed the same temperature steadily, and the air thermometer then stood still. Only then was the air tube put in place. One observer read the thermometers of the air tube, removed them, corked it and rubbed the sounding tube. The other meanwhile set and read the air thermometer.[^287-7]

The mercury figures needed one more device, because the hot tube could not be watched while it was rubbed. Rubbing several times to be sure that the powder had moved could make the ripples wander and the figures uneven. The authors first spread the powder evenly along the bottom by tapping, then turned the tube through nearly 90°, so that the powder clung to the side. During sounding the silica fell at the loops into the ripples, while at the nodes it stayed where it was. The distances between these undisturbed places could be measured sharply.[^287-8]

#### From node spacing to a ratio of heats

<figure id="fig28-19" class="fig gallery">
<a href="img/warburg-album-1885.jpg"><img src="img/warburg-album-1885.jpg" alt="Emil Warburg, carte de visite, 1885. The photographer is not named." width="812" height="1198"></a>
<figcaption><strong>Fig. 28.19.</strong> Emil Warburg, carte de visite, 1885. The photographer is not named. <a href="https://commons.wikimedia.org/wiki/File:Das_Fotoalbum_f%C3%BCr_Weierstra%C3%9F_035_(Emil_Warburg).jpg">Wikimedia Commons, Das Fotoalbum für Weierstraß 035 (Emil Warburg)</a></figcaption>
</figure>

The paper states the relation between the lengths and the specific heats without deriving it. The derivation below is the modern one. Let gas of density $\rho_0$ rest in a tube, and let a small disturbance have velocity $u_1$, density $\rho_1$ and pressure $p_1$. Conservation of mass is $\partial_t\rho+\partial_x(\rho u)=0$, and the momentum balance is $\rho(\partial_tu+u\,\partial_xu)=-\partial_xp$, as in Chapter 11. Put $\rho=\rho_0+\rho_1$ and drop every product of two small quantities:

$$\partial_t\rho_1=-\rho_0\,\partial_xu_1,\qquad
\rho_0\,\partial_tu_1=-\partial_xp_1. \tag{28.363}$$

Differentiate the first equation in time, exchange the order of the derivatives on the right, and use the second. The result is $\partial_t^2\rho_1=\partial_x^2p_1$. Now assume that the compressions are too fast for heat to flow and that they are reversible to this order, so that the entropy $s$ per unit mass stays fixed. Then $p_1=c^2\rho_1$ with $c^2=(\partial p/\partial\rho)_s$, and $\partial_t^2\rho_1=c^2\,\partial_x^2\rho_1$. (Differentiate the second equation of (28.363) in time and use the first: $\partial_t^2u_1=c^2\,\partial_x^2u_1$.)

For an ideal gas let $R_s$ be the gas constant per unit mass, $c_V$ the specific heat at constant volume, taken constant, and $U_{\rm s}$ the energy per unit mass. The identity $T\,ds=dU_{\rm s}+p\,d(1/\rho)$ becomes $T\,ds=c_V\,dT-R_sT\,d\rho/\rho$. With $ds=0$ and the gas law $p=\rho R_sT$, and with $c_P=c_V+R_s$,

$$0=c_V\frac{dT}{T}-R_s\frac{d\rho}{\rho},\qquad
\frac{dp}{p}=\frac{d\rho}{\rho}+\frac{dT}{T}
=\left(1+\frac{R_s}{c_V}\right)\frac{d\rho}{\rho},\qquad
c^2=\gamma R_sT . \tag{28.364}$$

A standing wave $u_1=B\sin(2\pi x/\lambda)\cos(2\pi\nu t)$ with $\lambda\nu=c$ solves the wave equation, as differentiating twice shows. Its nodes are where the sine vanishes, at $x=0,\lambda/2,\lambda,\ldots$. The spacing of the nodes is $\lambda/2$, so $c=2\nu\times(\text{spacing})$. Both columns are driven at the same frequency $\nu$. The speed ratio of mercury vapor to air therefore equals $l'/l$, where $l'$ and $l$ are the two measured half wavelengths.

It remains to express the two gas constants. Let $d$ and $d'$ be the densities of the two gases relative to dry air at the same reference pressure $p_0$ and temperature $T_0$. A gas of relative density $d$ has density $d\,\rho_{\rm ref}$ there, and so $R_s=p_0/(d\,\rho_{\rm ref}T_0)$. Hence $R'_s/R_s=d/d'$. Square the speed ratio,

$$\left(\frac{l'}{l}\right)^2=\frac{\gamma_{\rm Hg}}{\gamma_{\rm air}}\;\frac{d}{d'}\;\frac{T'}{T},$$

and solve for the ratio of the two values of $\gamma$:

$$\frac{\gamma_{\rm Hg}}{\gamma_{\rm air}}
=\left(\frac{l'}{l}\right)^2\frac{d'}{d}\frac{T}{T'}. \tag{28.365}$$

This is equation (5) of the paper, where the left side is written $k'/k$. Here $T$ and $T'$ are the absolute temperatures of the air and of the mercury vapor, taken as 273 plus the Celsius readings. The vapor density $d'=6.9783$ is the one that Dumas had measured. The authors remarked that it agrees so closely with the theoretical density that the difference can be neglected. The value of $d$ belongs to the damp air of the room and was computed from a psychrometer reading. It differs from 1 by between 0.59 and 0.79 percent in the sixteen trials.[^287-9]

The method assumes that mercury vapor at these temperatures behaves as an ideal gas. The authors justified this by experiment. Apparatus I held so much mercury that it saturated the space at 281 °C. Apparatus II held an amount that would saturate it at 320 °C. In apparatus III some mercury stayed liquid, so that the vapor was saturated. The three gave no noticeable difference in $k'/k$ although they stood at very different degrees of saturation.[^287-10]

Page 361 also gives pressures that can be checked. By the gas law a fixed mass in a fixed space has a pressure proportional to $T'$. For apparatus I, 159 mm at 281 °C becomes 164.5 mm at 300 °C and 178.8 mm at 350 °C, which the paper prints as 164 to 179 mm. For apparatus II, 369 mm at 320 °C becomes 377.1 mm at 333 °C and 385.2 mm at 346 °C. The paper prints “333 bis 346” mm (translation by this book: “333 to 346”), the same two numbers as its temperatures in degrees. The print thus repeats the two temperature figures as pressures; how this happened is not known. The conclusion that the vapor was unsaturated stands, since both versions lie below the saturation pressures of 478 to 612 mm that the page quotes.[^287-10]

#### The temperature of the mercury

The temperature $t'$ of the vapor came from the air thermometer. A fixed mass of air fills a vessel of volume $V$ inside the box and a small dead space of volume $v$ outside it. Before the burners are lit all of it is at temperature $t_1$ and pressure $p_1$. During sounding the pressure is $P$, the bulb is at $t'$ and the dead space at $t_2$. Let $\alpha$ be the expansion coefficient of air and $g$ that of the volume of the glass, $g=0.0000256$ (the paper writes $\gamma$ for it). The amount of gas in a volume is proportional to pressure times volume divided by $1+\alpha t$. The glass expansion is kept for the hot vessel and neglected at $t_1$ and $t_2$, as in the paper. Conservation of the air gives

$$\frac{PV(1+gt')}{1+\alpha t'}+\frac{Pv}{1+\alpha t_2}
=\frac{p_1(V+v)}{1+\alpha t_1}. \tag{28.366}$$

Divide by $V$ and collect the hot vessel on the left:

$$\frac{P(1+gt')}{1+\alpha t'}=A,\qquad
A=\frac{p_1}{1+\alpha t_1}-\frac vV\left\{\frac{P}{1+\alpha t_2}-\frac{p_1}{1+\alpha t_1}\right\}.$$

Multiply out, $P+Pgt'=A+A\alpha t'$, and solve for $t'$:

$$t'=\frac{P-A}{\alpha A-gP}. \tag{28.367}$$

Written out, this is the formula of page 364. The two instruments used had $V=346$ cm³ with $v=3.69$ cm³, and $V=340$ cm³ with $v=5.31$ cm³, so the dead space was 1.07 and 1.56 percent of the hot volume. The paper does not print the readings $p_1$, $t_1$, $P$ and $t_2$ of any trial. The sixteen values of $t'$ therefore cannot be computed again from the source.[^287-11]

#### The measurements

<figure id="fig28-20" class="fig gallery">
<a href="img/mercury-table.jpg"><img src="img/mercury-table.jpg" alt="The 16 observations of Kundt and Warburg (1876) and the reported ratio 1.186 of the two heat ratios. Stars mark trials from the earlier communication." width="1320" height="2068"></a>
<figcaption><strong>Fig. 28.20.</strong> The 16 observations of Kundt and Warburg (1876) and the reported ratio 1.186 of the two heat ratios. Stars mark trials from the earlier communication. <a href="https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n14/mode/1up">Annalen 157, p. 367</a></figcaption>
</figure>

For two of the experiments the authors printed every half wavelength in the mercury vapor, in millimeters. The first has 25: 21.0, 20.8, 20.9, 20.9, 21.6, 21.2, 21.4, 20.6, 21.6, 21.2, 20.9, 21.0, 20.9, 21.4, 21.2, 20.4, 21.9, 21.3, 21.4, 21.6, 20.8, 20.6, 21.1, 21.3, 21.0. Their mean is 21.12, as printed. The second has 16: 18.3, 20.8, 19.9, 19.5, 20.4, 19.9, 20.9, 19.7, 20.9, 20.0, 19.1, 19.9, 20.4, 19.6, 19.7, 18.8. These digits have the mean 19.86, while the page prints 19.84. The standard deviations are 0.36 mm and 0.73 mm. The corresponding standard errors of the means are 0.34 and 0.92 percent. The page does not say which of the sixteen trials the two lists belong to. For the air tube, where about 30 waves were measured each time, the authors put the mean error of $l$ below one third of a percent.[^287-12]

The complete table follows. Temperatures are in degrees Celsius and half waves in millimeters. “Log $d$” is printed with 10 added, so 9.99736 means $\log_{10}d=-0.00264$.

| Trial | Apparatus | Air $t$ | Air half wave $l$ | Mercury $t'$ | Mercury half wave $l'$ | Printed $\log d$ | $k'/k$ |
|---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | I | 22.7 | 35.14 | 275.4 | 19.78 | 9.99736 | 1.1995 |
| 2 | I | 23.3 | 35.10 | 293.1 | 19.95 | 9.99725 | 1.1874 |
| 3 | I | 24.6 | 35.13 | 300.3 | 19.96 | 9.99723 | 1.1768 |
| 4 | I | 25.3 | 35.33 | 330.4 | 20.63 | 9.99691 | 1.1846 |
| 5* | I | 26.2 | 35.47 | 337.8 | 20.83 | 9.99675 | 1.1877 |
| 6 | I | 24.5 | 35.34 | 340.4 | 20.76 | 9.99742 | 1.1749 |
| 7* | I | 25.9 | 35.46 | 341.0 | 20.90 | 9.99675 | 1.1890 |
| 8* | I | 24.1 | 35.34 | 342.9 | 20.94 | 9.99675 | 1.1907 |
| 9 | I | 24.1 | 35.34 | 343.4 | 20.89 | 9.99723 | 1.1828 |
| 10 | I | 22.9 | 35.23 | 356.3 | 21.16 | 9.99695 | 1.1920 |
| 11* | II | 26.5 | 40.81 | 333.0 | 23.92 | 9.99654 | 1.1943 |
| 12 | II | 25.2 | 40.75 | 334.4 | 23.72 | 9.99661 | 1.1698 |
| 13 | II | 26.8 | 40.87 | 335.9 | 23.92 | 9.99693 | 1.1843 |
| 14* | II | 23.2 | 40.70 | 337.6 | 24.00 | 9.99702 | 1.1852 |
| 15* | II | 27.1 | 40.93 | 344.3 | 24.21 | 9.99659 | 1.1963 |
| 16* | III | 30.8 | 37.32 | 340.3 | 21.78 | 9.99664 | 1.1865 |

The stars mark the seven trials on which the preliminary report of 1875 rested. The other nine were made afterwards. Take trial 1 as a worked case. Here $T=295.7$ and $T'=548.4$, and $d=10^{9.99736-10}=0.993940$. Then $(l'/l)^2=(19.78/35.14)^2=0.316847$, $d'/d=7.02085$ and $T/T'=0.539205$. The product in (28.365) is 1.199479, against the printed 1.1995.[^287-13]

The paper states at the head of apparatus I that the observations with it were made between 300 and 350 °C. Its table has trials 1 and 2 below that range, at 275.4 and 293.1 °C, and trial 10 above it, at 356.3 °C. In trial 1 the air thermometer's 275.4 °C lies below the saturation temperature of 281 °C, while the mercury thermometers read 286.0 °C, above it. The two readings disagree on whether some mercury was still liquid, and the paper does not discuss the point.[^287-10]

#### Three checks on the numbers

The first check is to recompute each row from its printed inputs. In fifteen rows the result differs from the printed ratio by at most 0.000094. In row 13 it gives 1.185273 against the printed 1.1843, a difference of 0.000973. The row reads $l'=23.92$ mm and $k'/k=1.1843$ on the page. The same page also prints $k'=1.6640$ for that row. Divided by 1.405, the figures that round to 1.6640 give ratios from 1.18431 to 1.18438, a range that does not contain 1.185273. The column $k'$ is not exact to its last digit, since it differs from 1.405 times the printed ratio by as much as 0.00014. It does show that the value carried forward was near 1.1843.

The second check asks how far the printed digits fix a result. Let each input vary by half a unit of its last digit, and take the extreme values of (28.365). Each of the sixteen printed ratios, itself rounded, is then admitted, row 13 included. Row 13 needs several inputs to sit near the ends of their ranges, since a change of $l'$ alone would have to reach 23.910 mm, outside the range 23.915 to 23.925. These are bounds from the printed digits, of about 0.0011 to 0.0013 on each side. The printed digits permit rounding as the cause, but they do not show it. The cause is not known.

The third check is the scatter between trials, a modern estimate from the reported values. All sixteen have a mean of 1.18636 and a sample standard deviation of 0.00780, or 0.66 percent. The ratios run from 1.1698 to 1.1995. Apparatus I averages 1.18654 and apparatus II 1.18598, which the paper prints as 1.1865 and 1.1860. If the trials were independent readings of one quantity, the standard error of the mean would be 0.00195, or 0.16 percent. They share the air calibration, the vapor density, the method of temperature measurement and three pieces of apparatus. An error common to all sixteen would not show in this number.[^287-13]

The authors noted that the nine later trials deviate somewhat more from the mean than the seven earlier ones. The standard deviations bear this out: 0.0090 for the unstarred trials against 0.0041 for the starred.[^287-13]

#### Where the authors placed the error

The logarithm of (28.365) is a sum, so at fixed $d'$ small errors combine as

$$\frac{\delta r}{r}=2\frac{\delta l'}{l'}-2\frac{\delta l}{l}-\frac{\delta d}{d}+\frac{\delta T}{T}-\frac{\delta T'}{T'},
\qquad r=\frac{\gamma_{\rm Hg}}{\gamma_{\rm air}}. \tag{28.368}$$

The paper takes the terms one at a time. It neglects the error of $d'$. Allowing for the dampness of the air changes the result by about half a percent. The error of $l$, below a third of a percent, is called vanishingly small, though by (28.368) it can move the result by up to two thirds of a percent. The two thermometers in the air tube differed on average by half a degree. The authors added that an error of 2° in $T$ changes the result by about a third of a percent. Equation (28.368) gives $2/T$, which is 0.66 to 0.68 percent at these temperatures. The printed third is what an error of 1° gives. For $T'$ they found that 5° makes nearly 1 percent, and they called the determination of $T'$ the main source of error of the experiment. Recomputing with $T'$ raised by 5° lowers the ratio by 0.79 to 0.90 percent.[^287-14]

They then tested that source with their second instrument. In the table below, $Q$ is the reading of the mercury thermometers, $L=t'$ the temperature from the air thermometer, and $k'$ the value for mercury that follows with 1.405 for air.[^287-15]

| Trial | $Q$ °C | $L$ °C | $L-Q$ | $k'$ |
|---:|---:|---:|---:|---:|
| 1 | 286.0 | 275.4 | −10.6 | 1.685 |
| 2 | 290.2 | 293.1 | +2.9 | 1.668 |
| 3 | 295.5 | 300.3 | +4.8 | 1.653 |
| 4 | 333.5 | 330.4 | −3.1 | 1.664 |
| 5 | 335.0 | 337.8 | +2.8 | 1.669 |
| 6 | 330.5 | 340.4 | +9.9 | 1.651 |
| 7 | 342.0 | 341.0 | −1.0 | 1.671 |
| 8 | 342.5 | 342.9 | +0.4 | 1.673 |
| 9 | 338.8 | 343.4 | +4.6 | 1.662 |
| 10 | 350.5 | 356.3 | +5.8 | 1.675 |
| 11 | 341.5 | 333.0 | −8.5 | 1.678 |
| 12 | 328.3 | 334.4 | +6.1 | 1.644 |
| 13 | 338.5 | 335.9 | −2.6 | 1.664 |
| 14 | 338.0 | 337.6 | −0.4 | 1.665 |
| 15 | 346.5 | 344.3 | −2.2 | 1.681 |
| 16 | 340.5 | 340.3 | −0.2 | 1.667 |

The two temperatures differ by 8.5° to 10.6° in three trials, numbers 1, 6 and 11, which the authors describe as 8° to 10°. The authors called the agreement fairly satisfactory, given the high temperatures and the size of the heated space. They pointed to a pattern: $k'$ tends to be small when $L-Q$ is large and positive, and large when $L-Q$ is large and negative. That is what an error in $L$ would do, since too high a temperature enters the denominator of (28.365).

The pattern can be given a size. A least-squares line through the sixteen points has slope $-0.00106$ in $k'/k$ per degree of $L-Q$, with correlation $-0.725$. If all of $L-Q$ were error in $L$, the slope would be about $-r/T'$, or $-0.00197$ per degree. The observed slope is near half of that. This is consistent with both thermometers contributing to the disagreement, but sixteen points with a shared setup cannot divide it between them. Using $Q$ in place of $L$ throughout gives a mean ratio of 1.18734 in place of 1.18636, with standard deviation 0.00737, and $k'=1.668$. The mercury thermometers served only as a control and had not been compared closely with the air thermometer. The choice between the two moves the result by about 0.1 percent.[^287-15]

A measured result can now be stated in four parts. The measurement equation is (28.365). The data are the sixteen rows. The inference is that $\gamma_{\rm Hg}/\gamma_{\rm air}=1.186$, which the paper calls the direct result of the investigation. The uncertainty given by the authors is a list of component errors with no total: nearly 1 percent from a 5° error in $T'$, under a third of a percent in $l$, and their figure for $T$. The scatter of 0.16 percent in the mean is a smaller, separate modern estimate.[^287-16]

#### From the ratio to mercury

The ratio of two heat ratios becomes the ratio for mercury only when the value for air is supplied. Page 368 offers three. The value 1.3945, computed from Regnault's speed of sound in air, gives $k'=1.655$. The value 1.4130, from the sound measurements of Moll and van Beek, gives 1.676. Röntgen's direct experiments gave 1.405, and with it $k'=1.666$.[^287-17]

The products of 1.186 with the three values are 1.653877, 1.675818 and 1.666330. The second and third round to the printed figures. The first does not: it rounds to 1.654. The difference cannot be removed by supposing one unrounded ratio behind all three. To print 1.655 from 1.3945, the ratio must lie between 1.18645 and 1.18716. To print 1.666 from 1.405, it must lie between 1.18541 and 1.18612. The two intervals do not overlap, if the air values are exact as printed. The working figures for this page are not known.

The authors chose Röntgen's value as the most reliable. With it, they wrote, $k'$ agrees to about one part in 1000 with the value that the kinetic theory demands “wenn die Molecüle des Quecksilbergases in thermischer wie in mechanischer Beziehung als materielle Punkte zu betrachten sind” (translation by this book: “if the molecules of mercury gas are to be regarded as material points in thermal as in mechanical respects”). Indeed $5/3$ exceeds 1.666 by 0.04 percent. That agreement is closer than the measurement can guarantee, as the errors above show. The distinction between the two candidate theories does not depend on it. A value of $7/5$ with 1.405 for air would need a ratio of 0.9964, against readings that all exceed 1.16.[^287-17]

The paper had announced the conclusion at its start, in italics: the molecule of mercury gas behaves, “in Bezug auf seine mechanischen und thermischen Eigenschaften”, noticeably like a material point (translation of the quoted words by this book: “with respect to its mechanical and thermal properties”). At its end it added a consequence for the specific heat. At equal pressure and temperature two ideal gases hold the same number of molecules in unit volume. For one mole $C_V=R/(\gamma-1)$, because $C_P-C_V=R$, with $R$ the molar gas constant. The heats per unit volume are therefore in the ratio

$$\frac{c_{\rm Hg}}{c_{\rm air}}=\frac{\gamma_{\rm air}-1}{\gamma_{\rm Hg}-1}. \tag{28.369}$$

With the authors' scale $c_{\rm air}=0.1690$ and the values 1.405 and 1.666 this gives 0.10277. The page prints 0.1027. That is what the product $1.186\times1.405=1.66633$, taken before rounding, would give (0.10272); 1.6663 is also the printed mean of $k'$ for apparatus II alone. The authors called it the smallest specific heat of this kind then known.[^287-18]


<figure id="fig28-21" class="fig drawn">
<a href="fig/mercury-ratios.svg"><img src="fig/mercury-ratios.svg" alt="Sixteen mercury heat ratios scattered about their mean near 1.667, with reference lines at 5/3, 7/5 and 4/3." width="600" height="525"></a>
<figcaption><strong>Fig. 28.21.</strong> Modern reconstruction. Kundt and Warburg’s 16 printed ratios γ(Hg)/γ(air), each multiplied by Röntgen’s value 1.405 for air, the calibration the authors favor. The mean is compared with the classical ratios 5/3, 7/5 and 4/3. The scatter is that of the trials only and is not a total uncertainty. </figcaption>
</figure>
#### A question left open in the hot tube

The paper ends with something that had not worked. The original plan was to do without the air thermometer and to use sound. A second apparatus like the first, but filled with air, went into the box beside the mercury. If $k$ for air does not depend on temperature, the squares of the two wavelengths in air are in the ratio of the absolute temperatures, by (28.364). Special experiments showed that the temperature found in this way was always lower than that of an air or mercury thermometer placed there at the same time.[^287-19]

The authors offered two explanations. The walls of a tube disturb the sound in it. They had convinced themselves that this was negligible in the cold tube, but it might be appreciable in the hot one, where the wavelength, the friction and the heat conduction of air are larger. Or $k$ for air might fall as the temperature rises. Regnault's evidence for a constant value reached only 200 °C. “Unsere Versuche genügen bisher nicht zur Entscheidung zwischen den beiden genannten Annahmen.” (Translation by this book: “Our experiments so far do not suffice to decide between the two assumptions named.”) A proven fall of $k$ would matter much for the theory of gases, they added, and they were at work on further experiments. The air in the sixteen determinations was at room temperature, so the second possibility does not enter them. The first bears on any hot tube. The paper gives no wall correction for the hot mercury column.[^287-19]

#### Boltzmann reads the result

Boltzmann’s paper of December 1876, “Über die Natur der Gasmolecüle” (translation by this book: “On the nature of gas molecules”), opens with the same contradiction. His own theorem had made the internal kinetic energy of even a two-atom molecule larger than oxygen, hydrogen and nitrogen allow. “Es schien dies ein ungelöster Widerspruch zwischen der Theorie und Erfahrung zu sein” (translation by this book: “This seemed to be an unresolved contradiction between theory and experience”). A single atom did not give the value for those gases either. Two pages later he took the mercury result, $\gamma'/\gamma=1\tfrac23$.[^287-20]

His inference takes one line from (28.362). Solving for the product,

$$m_{\rm c}(1+\kappa)=\frac{2}{\gamma-1}. \tag{28.370}$$

For $\gamma=5/3$ the right side is 3. A molecule has at least the three variables of its position, so $m_{\rm c}\ge3$, and $\kappa\ge0$. The product can equal 3 only with $m_{\rm c}=3$ and $\kappa=0$. In Boltzmann's words, “Ein Quecksilberdampfmolecül muss also ein materieller Punkt sein, welcher thatsächlich nur drei Beweglichkeitsarten, parallel den drei Coordinatenrichtungen besitzt.” (Translation by this book: “A molecule of mercury vapor must therefore be a material point that in fact possesses only three kinds of mobility, parallel to the three coordinate directions.”) The three values on page 368 give 3.053, 3.003 and 2.959 for the right side of (28.370). The next case that he went on to consider has $m_{\rm c}=5$.[^287-20]

He immediately limited the claim. It does not follow that the molecule is a mathematical point, he wrote, since the spectrum of mercury vapor already refutes that. It follows only “dass sich die Quecksilbermoleküle bei den Zusammenstössen nahezu wie materielle Punkte oder wenn man lieber will, wie elastische Kugeln verhalten” (translation by this book: “that the mercury molecules behave in collisions very nearly like material points or, if one prefers, like elastic spheres”). A sphere's position is fixed by the three coordinates of its center. The vibrations that show in the spectrum might be short tremors during and just after a collision, soon passed to the ether, like the sound of two billiard balls striking. A footnote faced the cost of this picture. If the ether drained such energy without return, the gas would gradually lose all its heat, so the surrounding walls and other bodies must supply it again by radiation. Boltzmann offered this as a proposal that would be hard to follow mathematically.[^287-21]

He then turned to other gases. A molecule of two rigidly joined points has five variables, three for its center of gravity and two for the direction of the line joining them. Any rigid body of revolution has the same five. The internal forces do no work, so $\kappa=0$, and the ratio is 1·4. That value, he wrote, does not lie too far from the one found for air and most other simple gases. A rigid body with no axis of symmetry has $m_{\rm c}=6$ and the ratio 1·33, which had been observed in some gases. He repeated the caution: gas molecules cannot be absolutely rigid bodies.[^287-22]

#### The three classical ratios

It is worth writing out the energies behind these numbers. For two atoms of masses $m_1$ and $m_2$, let $M=m_1+m_2$, let $\mathbf X$ be the center of mass and $\mathbf r$ the vector from the first atom to the second. The atoms are at $\mathbf X-(m_2/M)\mathbf r$ and $\mathbf X+(m_1/M)\mathbf r$. Square the two velocities and add with weights $m_1/2$ and $m_2/2$. The cross terms have the coefficient $-m_1m_2/M+m_2m_1/M=0$, and the terms in $\dot{\mathbf r}^2$ have $(m_1m_2^2+m_2m_1^2)/(2M^2)$. The kinetic energy is therefore $\tfrac12M\dot{\mathbf X}^2+\tfrac12\mu\,\dot{\mathbf r}^2$ with $\mu=m_1m_2/M$. In polar coordinates $r,\theta,\phi$ for $\mathbf r$, $\dot{\mathbf r}^2=\dot r^2+r^2\dot\theta^2+r^2\sin^2\theta\,\dot\phi^2$. The energy of the three models is

$$\begin{aligned}
E_{\rm point}&=\tfrac12M\dot{\mathbf X}^2,\\
E_{\rm rigid}&=E_{\rm point}+\tfrac12\mu a^2\left(\dot\theta^2+\sin^2\theta\,\dot\phi^2\right),\\
E_{\rm vib}&\simeq E_{\rm rigid}+\tfrac12\mu\,\dot r^2+\tfrac12k_{\rm s}(r-a)^2 .
\end{aligned}\tag{28.371}$$

Here $a$ is the separation at rest and $k_{\rm s}$ the stiffness of the bond. The last line holds for a small vibration, with three approximations. In the rotational terms $r^2$ is replaced by $a^2$. The weight $r^2$ that polar coordinates give to a volume element is replaced by $a^2$. The distance $r-a$ is allowed to run over the whole line, although $r$ cannot be negative. Count the squared terms, $f$. The point has 3. The rigid pair has $3+2=5$. The vibrating pair has $3+2+2=7$, one square for the motion along the bond and one for its potential energy.

Section 28.8 proves what each square receives. For a fixed total energy, each square in the kinetic energy has the same mean (28.423). In an ensemble at a fixed temperature, each squared term, kinetic or potential, has mean $k_BT/2$, under the boundary conditions stated with (28.424). Then $\gamma=1+2/f$ (28.425). The three ratios are $5/3$, $7/5$ and $9/7$. In the form (28.362) the third case has $m_{\rm c}=6$ coordinates and $\kappa=1/6$, one potential share to six kinetic ones, so that $m_{\rm c}(1+\kappa)=7$. Boltzmann printed the first two ratios and $4/3$ for the unsymmetrical rigid body. The vibrating pair is added here as an illustration. It moves the calculated ratio from 1.4 down to about 1.29, farther from the value for air.[^287-23]

### Consequence

The mercury measurement gave the classical theory one agreement: a gas that chemistry counted as monatomic had the ratio of a material point. It did not remove the contradiction for hydrogen, nitrogen and oxygen, as Kundt and Warburg had said beforehand that it would not. Rigid molecules of two atoms give a ratio near theirs, but only by leaving out the vibrations that spectra seemed to require. Nineteen years later, on 30 May 1895, Max Planck and seven colleagues proposed Warburg for membership of the Berlin Academy. The nomination recalled the experiments that Warburg had made “in Gemeinschaft mit seinem Lehrer u. Freunde Kundt” (translation by this book: “together with his teacher and friend Kundt”), among them the speed of sound in monatomic mercury vapor, important for the kinetic theory of gases. It judged that in them Warburg's thorough theoretical training and Kundt's brilliant experimental skill had been happily united. That is an appraisal made after the fact. The paper itself does not say who did what.[^287-24]

In the pages just read, Boltzmann also recommended a book that had just appeared, Watson's treatise on the kinetic theory of gases, as a clear and connected account of his own results with new theorems added. The argument now turns on whether molecules really do share energy equally among their variables. Watson's book and a paper of Maxwell's that drew on the same question are where it was taken up next.[^287-25]

## 28.8 Cambridge, 1878–1879. Many systems with one energy

### Situation

<figure id="fig28-22" class="fig gallery">
<a href="img/cambridge-1878-minutes.jpg"><img src="img/cambridge-1878-minutes.jpg" alt="The minutes of the Cambridge Philosophical Society for 6 May 1878 record Maxwell’s paper and the deferral of its publication." width="1252" height="2100"></a>
<figcaption><strong>Fig. 28.22.</strong> The minutes of the Cambridge Philosophical Society for 6 May 1878 record Maxwell’s paper and the deferral of its publication. <a href="https://archive.org/download/proceedingscamb10socigoog/proceedingscamb10socigoog.pdf#page=195">Proceedings of the Cambridge Philosophical Society III, p. 161</a></figcaption>
</figure>

Henry William Watson dated the preface to his kinetic theory of gases at Berkswell Rectory, near Coventry, on 17 September 1876. He wanted to make scattered memoirs better known by putting them into “a systematic and continuous form”. For the most part he followed Boltzmann. In place of a molecule made of attracting particles he put “a material system possessing a given number of degrees of freedom”. He had also had trouble. He had felt some difficulty in following Boltzmann's deduction of the second law, and he told “my friend Mr. S. H. Burbury”, who found another proof and let him print it. The preface ends with a debt:

> “To Professor Clerk Maxwell I am indebted for much kind assistance, and especially for access to some of his manuscript notes on this subject, from which I have taken many valuable suggestions.”

The index of the published edition of Maxwell's letters and papers lists a letter from Watson of 29 October 1875. Its text was not available for this book. The preface is the evidence for what passed between them.[^288-1]

Maxwell reviewed the finished book in *Nature* on 26 July 1877. “No part of mathematical science requires more careful handling than that which treats of probabilities and averages”, he wrote, and he found that Watson had “conferred a great benefit on the students of the kinetic theory” by setting out all the necessary steps in propositions none of which was too long to grasp. The review ends with the vibrations of molecules, for whose energy the measured specific heats seem to leave no room. Boltzmann had pointed to an exchange of energy with the ether. Maxwell answers, as in 1875 (§28.7), that the ether cannot give relief. “All it can do is to take up its own due proportion of energy according to the number of its degrees of freedom.”[^288-2]

On 6 May 1878, a Monday, the Cambridge Philosophical Society met with Arthur Cayley in the chair and heard Maxwell on Boltzmann's theorem. The minutes add: “The publication of this paper is deferred for the present.” It appeared in the Society's *Transactions* in 1879. It opens with Boltzmann's paper of 1868, whose method Maxwell calls “ingenious, and, as far as I can see, satisfactory”. A problem of such importance ought nevertheless to be examined on every side, so that as many persons as possible may follow the demonstration and may be able “to know on what assumptions it rests”.[^288-3]

One assumption he could remove. Watson's treatment supposes that molecules act on each other only during short and isolated encounters. Maxwell remarks that it is hard to see where the proofs use this. In a liquid or a solid the particles are never free of their neighbors, so a theorem meant for such bodies must do without it. His own calculation lets the points act on each other at all distances, by any law consistent with the conservation of energy. Another assumption he could only state.


<figure id="fig28-23" class="fig gallery">
<a href="img/watson-mactutor-1903.jpg"><img src="img/watson-mactutor-1903.jpg" alt="Henry William Watson. Artist unknown, undated, before 1903." width="268" height="326"></a>
<figcaption><strong>Fig. 28.23.</strong> Henry William Watson. Artist unknown, undated, before 1903. <a href="https://commons.wikimedia.org/wiki/File:Henry_William_Watson.jpg">Wikimedia Commons, Henry William Watson.jpg</a></figcaption>
</figure>
### Work

#### What one system would have to do

<figure id="fig28-24" class="fig gallery">
<a href="img/maxwell-cambridge-1879.jpg"><img src="img/maxwell-cambridge-1879.jpg" alt="The opening of Maxwell’s article, “Read May 6, 1878”, in the Cambridge Transactions, printed in 1879." width="575" height="766"></a>
<figcaption><strong>Fig. 28.24.</strong> The opening of Maxwell’s article, “Read May 6, 1878”, in the Cambridge Transactions, printed in 1879. <a href="https://books.google.com/books?id=Xf0IAAAAIAAJ&amp;pg=PA547">Transactions of the Cambridge Philosophical Society 12, p. 547</a></figcaption>
</figure>

> “The only assumption which is necessary for the direct proof is that the system, if left to itself in its actual state of motion, will, sooner or later, pass through every phase which is consistent with the equation of energy.”

A phase is a set of values of all coordinates and momenta. On the same page, 548, Maxwell gives the cases in which the assumption is false. A system on which no external forces act obeys six equations besides that of energy, so it cannot reach phases that violate them. If the force between particles is proportional to their distance, the whole motion repeats itself after a finite time. The way out he sees is a vessel. Except for special forms of the wall, he says, each encounter with it shifts the system from one undisturbed path to another. He grants that in such complexity it is difficult to reach “a thoroughly satisfactory conclusion”. One may still “with considerable confidence assert” that after enough encounters the system will pass through every phase that the energy allows.[^288-4]

**The assumption cannot hold to the letter.** Let the system have $n$ degrees of freedom. Its phases form a space of $2n$ dimensions, and those with a given energy form, at a regular energy, a smooth surface of dimension $d=2n-1$. A smooth path cannot fill this surface if $n\ge2$. Take the part of the path run through in one unit of time. Divide the unit into $k$ equal parts. If the speed in phase space is at most $c$ there, each part lies in a ball of radius $c/k$, and such a ball cuts from the surface an area of at most a constant times $(c/k)^d$. The whole piece is covered by $k$ balls, with total area at most a constant times $k^{1-d}$. Since $d\ge3$, this tends to zero as $k$ grows. The piece has area zero, and so has the union of the countably many pieces that make up an endless history.

Maxwell's definition on p. 553 is less exposed to this objection than his sentence on p. 548. There a system is “in the phase” when its coordinates and momenta lie between given narrow limits. A path may well enter every such small cell. That weaker property still says nothing about how long the path stays in each. For averages one needs the times.

#### Volume in phase space is preserved

Maxwell therefore changes the question. “I have found it convenient”, he writes at the foot of p. 548, “instead of considering one system of material particles, to consider a large number of systems similar to each other in all respects except in the initial circumstances of the motion”, with the same total energy in all. Boltzmann defined a probability by the fraction of a long time that one system spends in a phase. Maxwell prefers to count the systems that are in the phase at one instant. The systems do not act on each other.[^288-5]

Let $H(q,p)$ be a twice continuously differentiable Hamiltonian with flow $\Phi_t$ defined for the times under consideration. If the energy surface is closed and bounded, solutions cannot leave it or run off, so the flow exists for all times. Hamilton's equations are $\dot q_i=H_{p_i}$ and $\dot p_i=-H_{q_i}$, where a subscript denotes a partial derivative. The rate of change of energy and the divergence in phase space are

$$\begin{aligned}
\frac{dH}{dt}
&=\sum_i\bigl(H_{q_i}\dot q_i+H_{p_i}\dot p_i\bigr)
=\sum_i \bigl(H_{q_i}H_{p_i}-H_{p_i}H_{q_i}\bigr)=0,\\
\operatorname{div}(\dot q,\dot p)
&=\sum_i \bigl(H_{p_iq_i}-H_{q_ip_i}\bigr)=0.
\end{aligned}\tag{28.421}$$

**From the divergence to the determinant.** Write $z=(q,p)$, $\dot z=X(z)$, and let $M(t)$ be the matrix of derivatives of $\Phi_tz$ with respect to $z$. Differentiating the equation of motion with respect to the initial data gives $\dot M=B(t)M$ with $B(t)=DX(\Phi_tz)$ and $M(0)$ the identity. The determinant is linear in each row. Differentiate it one row at a time. The derivative of row $i$ of $M$ is $\sum_kB_{ik}$ times row $k$. For $k\ne i$ the result is a determinant with two equal rows, which is zero. For $k=i$ it is $B_{ii}\det M$. Summing over $i$,

$$\frac d{dt}\det M=\Bigl(\sum_iB_{ii}\Bigr)\det M=\operatorname{div}X\,\det M=0 .$$

So $\det M(t)=1$ at all times. The change of variables in the integral over a set $A$ then gives $\int_{\Phi_tA}dq\,dp=\int_A|\det M|\,dq\,dp=\int_Adq\,dp$. Volume in phase space is preserved. A numerical integration of a system with two degrees of freedom and coupled terms, over six units of time, gives a determinant that differs from 1 by $1.4\times10^{-13}$. In one molecule's coordinates and velocities this is the equality (28.252) that Boltzmann needed for his slips.

**Walls.** An elastic wall interrupts the smooth motion. For a flat wall at $x=0$ and free motion near it, a particle that starts at $x<0$ with velocity $u>0$ is, after its reflection, at $-(x+ut)$ with velocity $-u$. This is the free motion followed by a change of sign of both variables. Each step has determinant $+1$. The other coordinates are unaffected. For balls that strike each other, or for curved walls, the theorem is used here for a steep but smooth repulsion in place of the ideal contact. It then holds for every degree of steepness. Nothing is proved here about the limit of infinite steepness.

#### The measure on one energy surface

All of Maxwell's systems have one energy, and a surface has no volume. The band between two energies has. Let $E$ be a regular value, which means that the gradient $\nabla H$ does not vanish where $H=E$, and let the surfaces near it be closed and bounded.

**Volume as an integral over energies.** Near any point of the surface some partial derivative of $H$, say $H_{z_k}$, is not zero. There one may use $h=H$ as a coordinate in place of $z_k$. If $d\hat z$ is the product of the other $2n-1$ differentials, then $dq\,dp=dh\,d\hat z/|H_{z_k}|$. The area element of the surface over $d\hat z$ is $d\sigma=(|\nabla H|/|H_{z_k}|)\,d\hat z$, because the normal is $\nabla H/|\nabla H|$ and the area projects onto the plane of $\hat z$ with the cosine $|H_{z_k}|/|\nabla H|$. So

$$dq\,dp=dh\,\frac{d\hat z}{|H_{z_k}|}=dh\,\frac{d\sigma}{|\nabla H|} .$$

The last form does not refer to $k$. Choosing another coordinate gives the same measure. The surface is compact, so finitely many such patches cover it. Cut a continuous function $\varphi$ into parts, each supported in one patch, and add. The result is

$$\int_{E<H<E+\eta}\varphi\,dq\,dp=\int_E^{E+\eta}I_\varphi(h)\,dh,\qquad
I_\varphi(h)=\int_{H=h}\varphi\,\frac{d\sigma}{|\nabla H|},$$

with $I_\varphi$ continuous near $E$. Define the shell probability by

$$d\mu_E(z)=\frac{d\sigma(z)/|\nabla H(z)|}{\displaystyle\int_{H=E}d\sigma/|\nabla H|},
\qquad H(z)=E. \tag{28.422}$$

**Theorem.** The flow preserves $\mu_E$. If $H$ is even in the momenta, momentum reversal preserves it too.

**Proof.** The band $E<H<E+\eta$ is carried onto itself, because energy is conserved. Volume is preserved. Hence for every continuous $\varphi$ and every $t$

$$\int_{E<H<E+\eta}\varphi(\Phi_tz)\,dq\,dp=\int_{E<H<E+\eta}\varphi(z)\,dq\,dp .$$

Write both sides as integrals of $I_{\varphi\circ\Phi_t}(h)$ and $I_\varphi(h)$ over $h$, divide by $\eta$ and let $\eta\to0$. By continuity $I_{\varphi\circ\Phi_t}(E)=I_\varphi(E)$. The two probabilities $\mu_E$ and its image under the flow give the same average to every continuous function on a compact surface, so they agree on every set that can be measured. For reversal, use the same argument. The map $\mathcal R$ has determinant $\pm1$ and maps the band onto itself. This completes the proof.

The factor $1/|\nabla H|$ matters. Area alone is not preserved in general. Where the surfaces of neighboring energies lie far apart the gradient is small, and the measure is larger. The limit can be watched in one dimension. For $H=\tfrac12p^2+\tfrac14q^4$ at $E=1.3$ the shell mean of $q^2$ is $1.041999$. Bands of width $0.1$, $0.01$ and $0.001$ give means that exceed it by $2.0\times10^{-2}$, $2.0\times10^{-3}$ and $2.0\times10^{-4}$.[^288-6]

#### Maxwell's own road

Maxwell reaches the same measure by a different calculation, on pp. 550–554. It uses the action $A$ of the motion as a function of the initial coordinates $q'$, the final coordinates $q$ and the energy $E$. From treatises on dynamics he takes

$$\frac{\partial A}{\partial q_r'}=-p_r',\qquad\frac{\partial A}{\partial q_r}=p_r,\qquad\frac{\partial A}{\partial E}=t-t' .$$

Second derivatives do not depend on their order. Therefore $\partial p_r'/\partial q_s=-\partial p_s/\partial q_r'$, and similar equations connect the derivatives of $p$, $p'$, $t$ and $t'$ with respect to $E$ and the coordinates. He now compares two products of differentials with a third as middle term. The volume $dq'dp'dt'$ is expressed through $dq'dq\,dE$ by one determinant, and $dq\,dp\,dt$ through the same product by another. The rows of one determinant are the columns of the other, with all signs changed. So the determinants agree up to sign. At a given duration of the motion

$$dq_1'\cdots dq_n'\,dp_1'\cdots dp_n'=dq_1\cdots dq_n\,dp_1\cdots dp_n ,$$

his (17). Then he replaces one momentum by the energy. Since $\partial E/\partial p_1=\dot q_1$, division by the common $dE$ leaves his (21),

$$\frac{dq_1'\cdots dq_n'\,dp_2'\cdots dp_n'}{\dot q_1'}=\frac{dq_1\cdots dq_n\,dp_2\cdots dp_n}{\dot q_1} .$$

This is exactly the local form $d\hat z/|H_{z_k}|$ of (28.422), with $p_1$ as the coordinate that is eliminated. Two points are assumed on the way. The initial and final coordinates and the energy must determine the motion locally, or the determinants are zero or infinite. A focus of paths is such a place. Maxwell mentions only that there are in general finitely many motions for given data. The signs of the determinants and velocities are also dropped. The proof by (28.421) needs neither assumption.[^288-7]

**What “steady” requires.** Let the number of systems in a small range at time $t$ be proportional to a function $f$ times $dq_1\cdots dq_n\,dp_2\cdots dp_n$. The systems are carried along, so by (21) $f\,\dot q_1$ keeps its value $C$ along each path. In the present notation, let $\rho$ be the density of systems relative to $\mu_E$. After time $t$ the density is $\rho\circ\Phi_{-t}$. It is steady if and only if $\rho(\Phi_tz)=\rho(z)$ for almost every $z$ at each $t$, that is, if $\rho$ is constant along paths. A constant $\rho$ satisfies this. Maxwell separates the two statements with care:

> “We have therefore found one solution of the problem of finding a steady distribution. Whether there may be other solutions remains to be investigated.”

Just before, he says that it “will require further investigation to determine whether or not this path necessarily includes all phases consistent with the equation of energy”. If all phases lay on one path the constant would be the only solution. On p. 549 he offers a physical argument in place of the mathematical one. From the empirical laws of the diffusion of heat, the equilibrium of temperature in an isolated body has one solution only. If real bodies are such systems of points, the solution found must represent it. That is an inference from experience about bodies. It does not close the gap in the theorem.[^288-8]

#### Two oscillators

A concrete system shows that other steady distributions can exist. Consider two uncoupled one-dimensional harmonic oscillators with fixed frequencies $\omega_1,\omega_2$. Their energies $E_1,E_2$ stay fixed separately. Along one orbit the kinetic energy of oscillator $i$ is $K_i(t)=E_i\sin^2(\omega_it+\phi_i)$ with an initial phase $\phi_i$. Since $\sin^2x=\tfrac12(1-\cos2x)$,

$$\left|\frac1\Theta\int_0^\Theta K_i\,dt-\frac{E_i}2\right|
=\frac{E_i}{2\Theta}\left|\int_0^\Theta\cos(2\omega_it+2\phi_i)\,dt\right|\le\frac{E_i}{2\omega_i\Theta} .$$

The time averages are $E_1/2$ and $E_2/2$, and they differ whenever $E_1\ne E_2$. The ensemble at total energy $E=E_1+E_2$ is steady as well. In coordinates scaled so that $H=z_1^2+z_2^2+z_3^2+z_4^2$, it is uniform on a sphere, and each kinetic energy has the ensemble mean $E/4$.

Take $E_1=9$, $E_2=1$, $\omega_1=1$, $\omega_2=\sqrt2$. After $10^4$ units of time the averages from zero initial phases are $4.49987$ and $0.50001$. The ensemble mean at $E=10$ is $2.5$ for each. Even a path that came arbitrarily near every phase with these two energies would not help. The ensemble contains all divisions of the energy. In it $E_1$ is uniformly distributed from 0 to 10, by the block formula below, and the time average of $K_1$ is spread uniformly from 0 to 5. Any function of $E_1$ is constant along paths. Used as the density $\rho$, it gives another steady distribution, for instance one in which the first oscillator always has the larger share.[^288-9]

#### How the energy is shared on the shell

Let the kinetic energy at fixed $q$ be $K(q,p)=\tfrac12p^{\mathsf T}A(q)p$, where the symmetric matrix $A(q)$ is positive definite. Let $V(q)$ be the potential energy. (In this subsection $V$ is not a volume.) Transform the $n$ momenta to a vector $z$ by $p=\sqrt{2}A^{-1/2}z$, so that $K=|z|^2$. At this fixed $q$ the determinant of the linear change of variables does not depend on $z$.

**The available states.** Let $G_n(\epsilon)$ be the derivative with respect to $\epsilon$ of the volume of the ball $|z|^2<\epsilon$ in $n$ dimensions. By scaling, $G_n(\epsilon)=c_n\epsilon^{n/2-1}$. Integrating $e^{-|z|^2}$ over the space in two ways gives $\pi^{n/2}=\int_0^\infty e^{-\epsilon}G_n(\epsilon)\,d\epsilon=c_n\Gamma(n/2)$, so

$$G_n(\epsilon)=\frac{\pi^{n/2}}{\Gamma(n/2)}\,\epsilon^{n/2-1} .$$

At configuration $q$ the momenta must supply $\epsilon=E-V(q)$. The weight of that configuration on the shell is therefore proportional to $(\det A)^{-1/2}(E-V)^{(n-2)/2}$ where $V<E$, and zero elsewhere. This agrees with Maxwell's (45).

**Equal means.** At fixed $q$ the shell is a sphere in $z$ of radius $\sqrt{E-V(q)}$, and the measure on it is invariant under rotations. A rotation can exchange any two axes, so all second moments are equal. Their sum is fixed by the radius, and each is

$$\left\langle z_i^2\,\middle|\,q,H=E\right\rangle
=\frac1n\left\langle\sum_{j=1}^{n}z_j^2\,\middle|\,q,H=E\right\rangle
=\frac{E-V(q)}{n}. \tag{28.423}$$

Averaging over the configurations gives $\langle z_i^2\rangle=\langle K\rangle/n$. Every one of the $n$ squares has the same mean, whatever the masses and whatever the forces that enter $V$.

**The whole distribution.** Divide the squares into a block of $r$ and the remaining $n-r$, with $1\le r<n$. The weight of the event that the block holds energy between $x$ and $x+dx$ is $G_r(x)\,G_{n-r}(\epsilon-x)\,dx$. In the fraction $y=x/\epsilon$ this is proportional to $y^{r/2-1}(1-y)^{(n-r)/2-1}$. The integral (28.73) normalizes it. The same integral with $r$ replaced by $r+2$ and $r+4$, and $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$, give

$$\langle y\rangle=\frac rn,\qquad\langle y^2\rangle=\frac{r(r+2)}{n(n+2)},\qquad
\frac{\langle y^2\rangle-\langle y\rangle^2}{\langle y\rangle^2}=\frac{2(n-r)}{r(n+2)} .$$

For $r=1$, put $z=\sqrt{\mu_n/2}\,a$, where $a$ is the last momentum and $\tfrac12\mu_na^2$ its energy in Maxwell's notation; his coefficient $\mu_n$ is not the measure $\mu_E$. The proportion of systems with $a$ in $da$ becomes

$$\frac{\Gamma(n/2)}{\sqrt2\,\Gamma(\frac12)\,\Gamma\!\left(\frac{n-1}2\right)}\,
\frac{\bigl[E-V-\tfrac12\mu_na^2\bigr]^{(n-3)/2}}{[E-V]^{(n-2)/2}}\,\sqrt{\mu_n}\,da ,$$

which is his (49) on p. 557. For $n=2$ and $r=1$ the largest and smallest values of $a$ are the most frequent. For $n=3$ all values between the limits are equally frequent. For large $n$ let $E-V=n\theta/2$ with $\theta$ fixed. Then $(1-\mu_na^2/(n\theta))^{(n-3)/2}\to e^{-\mu_na^2/2\theta}$, and Maxwell's velocity law appears. At $a=0$ the density is $0.7236$, $0.9748$ and $0.9975$ of its Gaussian limit for $n=3$, 30 and 300.

The equal means are averages with a wide spread. For a single square the relative standard deviation is $\sqrt{2(n-1)/(n+2)}$, close to $\sqrt2$ for large $n$. For a block of $r=10^{20}$ squares out of $2\times10^{20}$ it is $10^{-10}$. Two large portions of a body share the kinetic energy in the ratio of their degrees of freedom with a precision that no single molecule shows. This is the content of Maxwell's statement on p. 549 that in the ultimate state the average kinetic energies of two portions “must be in the ratio of the number of degrees of freedom of those portions”. He identifies it with equality of temperature.[^288-10]


<figure id="fig28-25" class="fig drawn">
<a href="fig/shell-density.svg"><img src="fig/shell-density.svg" alt="Densities of one quadratic coordinate on an energy shell for 3, 5, 10 and 50 coordinates, approaching a Gaussian curve." width="600" height="487"></a>
<figcaption><strong>Fig. 28.25.</strong> Modern reconstruction. Density of one coordinate x, in units of its root mean square, when n quadratic coordinates share a fixed energy (uniform measure on a sphere of radius √n). It is flat for n = 3 and approaches the Gaussian of the canonical ensemble as n grows. The variance is 1 for every n, as (28.423) requires. </figcaption>
</figure>
#### A bath in place of a fixed energy

Heat capacities are measured at a given temperature. For comparison, place a classical system in a bath for which the equilibrium model is the canonical probability $Z^{-1}e^{-\beta H}dq\,dp$, $\beta=(k_BT)^{-1}>0$. The equal shares can be found here by one integration by parts. Its boundary terms decide where the result holds.

**Theorem.** Let $x$ be one of the coordinates or momenta, with range from $x_-$ to $x_+$ (finite or infinite) for given values of all the others. Suppose that $Z$ is finite, that $e^{-\beta H}$ and $xH_xe^{-\beta H}$ are integrable, and that $xe^{-\beta H}$ tends to zero at both ends of the range for almost all values of the others. Then $\langle xH_x\rangle=1/\beta$.

**Proof.** For almost all values of the other variables both integrands are integrable in $x$. For $x_-<a<b<x_+$,

$$\Bigl[x\,e^{-\beta H}\Bigr]_a^b=\int_a^be^{-\beta H}\,dx-\beta\int_a^bx\,H_x\,e^{-\beta H}\,dx .$$

Let $a$ and $b$ tend to the ends. The left side tends to zero by hypothesis, and the right side converges. Now integrate over the other variables. Fubini's theorem allows this because both terms are integrable over all variables together. With $x=p_i$, whose range is the whole real line,

$$0=Z-\beta\int p_i\,H_{p_i}e^{-\beta H}\,dq\,dp,\qquad
\langle p_iH_{p_i}\rangle=\frac1\beta=k_BT . \tag{28.424}$$

For a separated quadratic kinetic term $p_i^2/(2I_i)$ the product $p_iH_{p_i}=p_i^2/I_i$ is twice its energy. The mean energy is $k_BT/2$. A harmonic potential in an unbounded coordinate gives $k_BT/2$ in the same way. For a term proportional to $x^4$ the product is four times the energy, and the share is $k_BT/4$. The half belongs to the square.

**Where the boundary terms do not vanish.** Three cases show the condition at work.

*A cyclic angle.* Let $x$ run from 0 to $2\pi$ without occurring in $H$. The product $xH_x$ is zero, and so is its mean. The boundary term is $2\pi e^{-\beta H}$, which equals the integral of $e^{-\beta H}$ and accounts for all of it. The angle stores no energy.

*A spring with stops.* Let the energy be $\tfrac12\kappa x^2$ for $|x|\le a$, with rigid stops at the ends. Keeping the boundary term gives

$$\langle xH_x\rangle=k_BT\left[1-\frac{2a\,e^{-\beta\kappa a^2/2}}{\int_{-a}^ae^{-\beta\kappa x^2/2}dx}\right].$$

In units with $\kappa=k_BT=1$ the bracket is $0.0806$ for $a=0.5$, $0.2911$ for $a=1$, $0.7737$ for $a=2$ and $0.9989$ for $a=4$.

*A pendulum.* Let the energy be $h(1-\cos x)$ for $-\pi\le x\le\pi$. The mean of $xH_x/(k_BT)$ is $0.0974$ for $h=0.1\,k_BT$, $0.7094$ for $h=k_BT$, and equals 1 to six decimals for $h=10\,k_BT$. A hindered rotation passes into a vibration as the temperature falls. The count of squares changes with it.

**A linear rotor.** With polar angle $\vartheta$ and azimuth $\chi$ the kinetic energy is $p_\vartheta^2/(2I)+p_\chi^2/(2I\sin^2\vartheta)$. The two momenta range over the whole line wherever $\sin\vartheta\ne0$. The poles $\vartheta=0,\pi$ have measure zero. Conditionally on the angles, (28.424) gives $k_BT/2$ for each term, and averaging over the angles leaves this unchanged. The rotor has two such contributions and none from its angles.

#### Heat capacities

From here $P$ and $V$ are pressure and volume. If each of $N$ molecules has $f$ quadratic terms and the dilute ideal-gas law $PV=Nk_BT$ holds, the total energy is $U=Nk_BTf/2$ up to a constant. With a fixed set of terms and fixed amount, differentiating $U$ at fixed volume and $U+PV$ at fixed pressure gives

$$C_V=\frac{f}{2}Nk_B,\qquad
C_P=C_V+Nk_B,\qquad
\gamma=1+\frac2f. \tag{28.425}$$

For the three models of §28.7, $f=3$, 5 and 7 give $\gamma=5/3$, $7/5$ and $9/7$. This recovers them without assuming that one path explores every phase. Mercury's measured ratio is consistent with the first case.

Maxwell draws the general consequence on pp. 549–550. The observed specific heat “cannot therefore be less than the product of the number of degrees of freedom into the absolute constant, unless the potential energy diminishes as the temperature rises”. The theorem gives only a lower bound, and the measured values of many gases lie below what their spectra seemed to require. Extending the theorem to forces at all distances made the difficulty harder to escape. It could no longer be blamed on the assumption of short encounters.[^288-11]

#### What an ergodic theorem would add

Later mathematics studied what a long time average does under a motion that preserves a measure. It supplies a precise replacement for the assumption on p. 548. The proof is short enough to give.

Let $\varphi$ be a function on the shell with $\int\varphi^2d\mu_E<\infty$ and define its average over the time $\Theta$,

$$A_\Theta\varphi(z)=\frac1\Theta\int_0^\Theta\varphi(\Phi_tz)\,dt . \tag{28.426}$$

Measure distances by $\|\varphi\|^2=\int\varphi^2d\mu_E$, with inner product $\langle\varphi,\psi\rangle=\int\varphi\psi\,d\mu_E$. The operation $U_t\varphi=\varphi\circ\Phi_t$ preserves both, because $\mu_E$ is preserved. Averages therefore do not increase the norm. The flow is smooth and the surface compact, so $\varphi\circ\Phi_t$ depends continuously on $t$ in this norm, and the time integrals below exist.

**Theorem (convergence in the mean).** As $\Theta\to\infty$, $A_\Theta\varphi$ converges in this norm to $\bar\varphi$, the projection of $\varphi$ onto the functions that are constant along paths.

**Proof.** Let $\mathcal I$ be the set of $\chi$ with $U_t\chi=\chi$ for all $t$, and let $\mathcal D$ be the set of finite sums of functions $U_s\psi-\psi$. If $\chi$ is orthogonal to $\mathcal D$, then for all $s$ and $\psi$

$$0=\langle\chi,U_s\psi-\psi\rangle=\langle U_{-s}\chi-\chi,\psi\rangle ,$$

so $U_{-s}\chi=\chi$ and $\chi$ is in $\mathcal I$. The same line read backward shows that every $\chi$ in $\mathcal I$ is orthogonal to $\mathcal D$. Hence each $\varphi$ is the sum of its projection $\bar\varphi$ on $\mathcal I$ and an element $\varphi_1$ of the closure of $\mathcal D$. On $\bar\varphi$ the average acts as the identity. For $U_s\psi-\psi$ the two integrals cancel except at the ends, and

$$\|A_\Theta(U_s\psi-\psi)\|=\frac1\Theta\Bigl\|\int_\Theta^{\Theta+s}U_t\psi\,dt-\int_0^sU_t\psi\,dt\Bigr\|\le\frac{2|s|\,\|\psi\|}\Theta\to0 .$$

This extends to finite sums. Given $\delta>0$, choose an element of $\mathcal D$ within $\delta$ of $\varphi_1$. Averages do not increase the norm, so $\|A_\Theta\varphi_1\|\le2\delta$ for large $\Theta$. This proves the theorem.

**When the limit is the ensemble mean.** Call the motion ergodic on the shell if every set that is carried onto itself, apart from sets of measure zero, has $\mu_E$ equal to 0 or 1. Then

$$\begin{aligned}
\text{ergodic}&\iff\bar\varphi=\int\varphi\,d\mu_E\ \text{ for every }\varphi\\
&\iff\text{the constant is the only steady density}.
\end{aligned}\tag{28.427}$$

To see this let the motion be ergodic and $\chi$ constant along paths. Each set $\{\chi>c\}$ is carried onto itself and has measure 0 or 1. So $\chi$ equals one constant almost everywhere, and projection onto constants is the ensemble mean. In particular a steady density is constant. Conversely, if an invariant set $A$ has $0<\mu_E(A)<1$, the function that is 1 on $A$ and 0 elsewhere is constant along paths without being constant. Its time average is itself, and divided by $\mu_E(A)$ it is a second steady density. This makes both of Maxwell's open statements the same statement. Whether other steady distributions exist, and whether one system represents the ensemble, are one question about invariant sets. The two oscillators answer it in the negative for their shell.

**What it would not add.** Three limits remain even for an ergodic motion.

First, there is no rate. Let $C(s)=\int(\varphi-\bar\varphi)\,(U_s\varphi-\bar\varphi)\,d\mu_E$ be the correlation of a quantity with itself after a time $s$, with $\bar\varphi$ the ensemble mean. Writing the square of the time average as a double integral over $t$ and $t'$, and using the fact that the integrand depends on $s=t-t'$ alone,

$$\|A_\Theta\varphi-\bar\varphi\|^2=\frac2\Theta\int_0^\Theta\Bigl(1-\frac s\Theta\Bigr)C(s)\,ds . \tag{28.428}$$

How long one has to wait depends on how fast $C$ falls. The invariance of $\mu_E$ does not determine that. A single oscillator is ergodic on its energy curve, since the path runs round the whole curve. Its average kinetic energy approaches $E/2$ with an error up to $E/(2\omega\Theta)$, which can be made as slow as one likes by a small $\omega$.

Second, time averages may converge although an ensemble never settles. Start many copies of that oscillator with nearly equal phases. They go round together forever. The density does not approach the steady one, although each copy has the correct time average.

Third, the exceptional starts are not excluded. The theorem speaks of the shell apart from sets of measure zero, and at any finite time apart from a set of small measure. A reversed gas of §28.3 may belong to it.

So ergodicity is what the measure would need in order to stand for the history of one system. For Boltzmann's balls in a vessel it was not proved in these papers, and Maxwell said so in his own terms.[^288-12]

#### Two hours or 675 years

The last pages of the paper show Maxwell supplying the missing time from another source. He considers a tube of gas on a whirling table, or upright under gravity. The theorem gives the final distribution of a mixture, denser gas toward the end or the bottom. It gives no hint how long to wait. For that he turns to a measurement:

> “Thus in Loschmidt's experiments on the diffusion of gases he used a tube about a metre long, and continued his experiments from half an hour to an hour”.

In those experiments the inequalities of hydrogen and carbonic acid fell to less than a third in half an hour. Two hours, Maxwell reckons, would reduce them to a hundredth. The time grows as the square of the length. A tube of 20 centimeters therefore needs $120\times0.2^2=4.8$ minutes, and he prints 4 minutes 48 seconds. To get by gravity the separation that the whirling tube would give, the tube would have to be 1720 meters high. The same approach to the final state would take $2\times1720^2$ hours, or 675 years. All that time the tube would have to be guarded from inequalities of temperature.[^288-13]

The figures bring Loschmidt back into the argument. He had thanked Boltzmann for active help in the preliminary trials of his diffusion experiments (§28.2). The paper on Boltzmann's theorem ends with a calculation of times that rests on Loschmidt's diffusion experiments. The theorem does not give the rate of diffusion, and the measurement does not prove the theorem.

### Consequence

Maxwell's paper replaces one system followed forever by many systems counted at once. For these the uniform distribution on a surface of constant energy is steady, and it gives each square in the kinetic energy the same mean. Both results are theorems. That a single gas samples its shell in this way is an assumption, and he printed it as one. The measured specific heats then become a sharper test, because the theorem no longer depends on how molecules collide.

Maxwell died in Cambridge on 5 November 1879.[^288-14] No letter between Maxwell and Boltzmann, and no dated visit, was found for this chapter. The printed works document use in both directions. Maxwell's paper takes as its subject Boltzmann's theorem of 1868 on the sharing of energy. Boltzmann in December 1876 credited Maxwell and Watson with a generalization of his own theorems and took over their term “degrees of freedom” (§28.7). In October 1877 he cited Watson for the theorem on volumes, which Watson had called “due originally to Dr. Ludwig Boltzmann and subsequently modified by Professor Maxwell”.

The question at the head of this chapter has received a divided answer. The equations of motion permit the return. A count of states under a preserved measure makes returns rare, and for an ideal gas the logarithm of the count changes in equilibrium as the entropy does. The law of approach needs something more about the motion or about the start. The thermodynamic relations for reversible changes do not depend on that law, and their results can be compared with measurement. Chapter 29 goes to a laboratory where the composition of a reacting mixture is followed in time and then at rest.

## Symbols used in individual sections

The symbols $d$, $\delta$ and $\Delta$ mark differentials, small variations and finite changes unless a table gives another meaning. A letter can change its meaning from one section to another.

### §28.1

| Symbols | Meaning |
|---|---|
| $q_i,p_i,m_i,F_i,\Phi_t,\mathcal R,\tau,s$ | Positions, momenta, masses and forces of the particles, time evolution, momentum reversal, length of the run and time elapsed in the reversed run. |
| $v,J,n,b$ | Velocity, specular reflection, unit normal of a wall or contact, and drag coefficient. |
| $u,x,t,L,\kappa,a(t),T_h,T_c$ | Temperature deviation in the bar, position, time, length, thermal diffusivity, first cosine coefficient and the two initial temperatures. |
| $n,i,r,a,b,P_i,N_O,N_N$ | In the jar: number of molecules of one kind, number in the first portion, its volume fraction, the two volumes, binomial probability, and the oxygen and nitrogen counts. |
| $d_n,c,x,I_j,B_n,\epsilon_n$ | Auxiliary quantities of the factorial estimate and the limit $c$ of $d_n$, with $x=1/(2n+1)$ there. |
| $N_A,U_A,E_1,E_2,m,N_0,T_0$ | Molecules and energy in part $A$, energies exchanged, number of molecules entering in one exchange, and initial values. |
| $e_a,\sigma_a,D,\delta,t,\chi$ | Energy of molecule $a$, sign of its half, energy difference of the halves, fraction of the total energy, a free parameter and a sum of three squared normal variables. |
| $\mathsf H,h,\ell$ | Molecules of largest energy and their number in the lower bound, and number of exchanges with the demons. |
| $\mathsf X,\mathsf A,\mathsf B,\mathcal T,\mu,p,k$ | States at the given energy, two subsets, the motion over a fixed time, its invariant measure, chance in one period and number of periods. |
| $c,T_c,j$ | Subscript of the colder temperature; summation index in the factorial estimate. |

### §28.2

| Symbols | Meaning |
|---|---|
| $f_1,f_2,C,A,M,\xi,\eta,\zeta,\mathbf v$ | Maxwell's velocity densities, height factor and coefficient, molecular mass and velocity components. |
| $z,g,\psi,c$ | Height, gravitational acceleration, potential per unit mass and $\log C$. |
| $A_c,L,\beta,F,n(z),P$ | Area and height of the column, $1/(k_BT)$, unnormalized one-molecule density, number density and pressure. |
| $E,h,N,\mathcal N,c,\bar v,\tau$ | Total energy, height of release, number of atoms, number of plane crossings, the two averaged speeds and averaging time. |
| $\omega_N,a,\Gamma,B,\alpha,\gamma$ | Shell weight of $N$ atoms, its one-atom constant, gamma and beta integrals and their arguments. |
| $K,W,u,\rho,\zeta,T_0,a$ | Kinetic energy, $E-mgz$, the ratio $K/W$, one-atom density, depth below the level $E/(mg)$, and, in the proposed temperature law, the top temperature and gradient. The last two letters have these meanings from that point on. |
| $\delta,D,\mathbf n,j$ | In the two-atom run: hop height, distance of centres at contact, line of centres and exchanged velocity component. |
| $\epsilon,s,t,w,x,y$ | Energy of the last atom; substitution variables; velocity integration variable; horizontal coordinates, later $x=mgz/(k_BT)$ and $y=2x/(5N)$. |

### §28.3

| Symbols | Meaning |
|---|---|
| $\Gamma,z,\Phi_t,\mathcal R,z_R,\tau,s$ | Invariant energy set, a state, evolution, reversal, the reversed history and its times. |
| $T,\dot Q,S$ | Kinetic-temperature statistic, rate of heat intake, and in the theorem an arbitrary function of the state. |
| $\mu,A,B,E_{A\to B},J_\tau$ | Invariant probability, two macroscopic sets of states, the starts that pass between them and the map $\mathcal R\Phi_\tau$. |
| $\mathcal N,\mathcal U,f_\Theta,\Theta,c,G$ | Nonuniform and uniform states, fraction of the time $\Theta$ spent in $\mathcal N$, a threshold and the starts that reach it. |
| $x,v,t,\sigma_t,k$ | In the ring model: cell, velocity, number of ticks, chance of being in the left half and number of balls there. |
| $\delta,a,n,y$ | Heat increment in $\delta Q$; threshold for the change of $S$; number of balls in the ring model; vertical velocity component in the two-ball example. |

### §28.4

| Symbols | Meaning |
|---|---|
| $N,j_a,b,\lambda,\varepsilon,L,p$ | Number of molecules, level of molecule $a$, cap, total index, energy step, total energy and last level. |
| $w_j,N_j,W,J,z$ | Occupation of level $j$, places still free, assignments in a row, all admissible words and a counting variable. |
| $m,(m)_w,s,r,d,C(s,r)$ | Slips of each numeral, falling product, places left, sum still required, next digit and number of completions. |
| $\bar w_j,\rho$ | Mean occupation over all words and the limit of $\lambda/N$, the mean number of steps per molecule. |
| $F_i,k,\mathsf p,a,t,F_0$ | Source fractions, sample size, chance of the sample, a multiplier, the ratio of two multipliers and the zero-energy fraction. |
| $S,g,t_0$ | In the limit of the fine grid: the sum $1/F_0$, the function $(1+t)S$ and a lower bound for the root. |
| $i,n$ | Summation and class index; argument of the factorial estimate. |

### §28.5

| Symbols | Meaning |
|---|---|
| $n,p,w_j,\lambda,\rho,W,M$ | Number of molecules, last digit, occupations, digit sum, mean digit, number of permutations and $\sum\ln w_j!$. |
| $a,b,\Gamma,\varphi,r_k,\epsilon_k,x$ | Multipliers, gamma function, Stirling remainders and common ratio. |
| $K,e_i,g_i,q_i,W_g,H_g,\mu,\beta,Z,q_i^*,z_i$ | Number of cells, their energies and weights, fractions, weighted count, its rate, mean energy, multiplier, partition sum, maximizing fractions and $q_i/q_i^*$. |
| $w^\circ,B,\delta,J,E,\varepsilon,u$ | Approximating row and its error constant, a distance, number of all words, energy, energy step and $\varepsilon/\mu$. |
| $D,B_D,\bar e$ | For unequal energies: their spread, the error constant of the rounded row and the mean energy of a type. |
| $\mathbf v,c,u,v,w,F,f,\Delta,\Delta_0,\Omega$ | Velocity, speed, components, normalized density, number density, cell volume, reference volume and measure of permutability. |
| $a,s,F_*,p_E,\mathbf V,\zeta,\eta,w_{abc}$ | From the passage on the two limits onward: half-side and cell side of the velocity box, maximizing density, energy density, mean velocity, two further cell sides and the occupation of a cell. |
| $\alpha,\beta,\gamma,\theta_j,h,i,j$ | Components of the mean velocity in Boltzmann's letters; rounding remainders; $h(z)$, the auxiliary function of the inequality (also his exponent coefficient); indices. |

### §28.6

| Symbols | Meaning |
|---|---|
| $N,m,V,\mu,T,\mathbf r,\mathbf v,c$ | Molecules, mass, volume, mean kinetic energy, absolute temperature, position, velocity and speed. |
| $f,f_{\rm ref},f_*,A,a,z$ | Number density, reference density, equilibrium density, its constants and $f/f_*$. |
| $\Omega,\Omega_*,K,\Delta_6,w_i,W$ | Measure and its equilibrium value, number of six-dimensional cells, their volume, occupations and number of labelings. |
| $U,P,p,dQ,\delta Q_{\rm rev},C,S,k_B,R$ | Internal energy, pressure (printed $p$), heat, reversible heat, additive constant, entropy and gas constants. |
| $N',\Delta\Omega_{\rm sur}$ | Molecules of the surrounding gas and the change of its measure. |
| $E^*,F_*,I(a),\theta,i,j,l,\mathbf r,r,s,t,u,v,w,x,y,z$ | One-atom quantity of Chapter 24; equilibrium velocity density; Gaussian integral; polar angle; indices; natural logarithm in Boltzmann's letters; position; polar radius; time in $dt$; integration variable on a line and, with $v,w$, velocity components; coordinates, and $z=f/f_*$. |

### §28.7

| Symbols | Meaning |
|---|---|
| $n,e,K_{\rm tr},U,J,\theta,p_0,V_0$ | Maxwell's number of variables and potential share, translational kinetic energy, energy, Joule's equivalent, absolute temperature and reference pressure and volume. |
| $m_{\rm c},w,\kappa,\gamma,C_P,C_V$ | Boltzmann's number of variables, heat for the translational energy per degree, internal-work ratio, heat ratio and heat capacities. |
| $H,K,k,\varphi,\tau,R,\varepsilon,n$ | In Kundt and Warburg's argument: total and translational energy, heat ratio, potential energy, absolute temperature, gas constant, potential term and number of atoms. |
| $u_1,\rho_1,p_1,\rho_0,x,t,s,U_{\rm s},R_s,c_V,c_P,c,B,\lambda,\nu$ | Small disturbances, still density, coordinates, entropy and energy per unit mass, gas and heat constants per unit mass, sound speed, amplitude, wavelength and frequency. |
| $l,l',d,d',k,k',T,T',r$ | Half wavelengths, densities relative to air, printed heat ratios of air and mercury vapor, absolute temperatures and the ratio $k'/k$. |
| $V,v,P,p_1,t_1,t_2,t',A,\alpha,g$ | In the air thermometer: bulb and dead-space volumes, pressures, temperatures, an auxiliary quantity and the expansion coefficients of air and glass. |
| $Q,L$ | Mercury-thermometer and air-thermometer temperatures in the comparison table. |
| $c_{\rm Hg},c_{\rm air},R$ | Heats per unit volume and the molar gas constant. |
| $m_1,m_2,M,\mu,\mathbf X,\mathbf r,r,\theta,\phi,a,k_{\rm s},f$ | Two-atom molecule: masses, total and reduced mass, center of mass, relative position and its polar coordinates, rest separation, bond stiffness and number of squared terms. |
| $E,\delta$ | Energies of the two-atom molecule; small relative change. |

### §28.8

| Symbols | Meaning |
|---|---|
| $H,q,p,z,X,\Phi_t,n,d,c,k$ | Hamiltonian, coordinates and momenta, phase point, its velocity field, flow, degrees of freedom, dimension of the energy surface, a speed bound and a number of pieces. |
| $M(t),B(t),\mathcal R$ | Derivative matrix of the flow, coefficient matrix and momentum reversal. |
| $E,\eta,d\sigma,I_\varphi,\mu_E,\varphi$ | Energy, band width, surface element, surface integral, shell probability and a test function. |
| $A,q',p',t,t',\rho,f,C$ | In Maxwell's calculation: the action, initial coordinates and momenta, times, density of systems, weight and its constant. |
| $E_i,\omega_i,\phi_i,K_i,\Theta$ | Energy, frequency, phase and kinetic energy of oscillator $i$, and the averaging time. |
| $K,A(q),V(q),z,G_n,\epsilon,r,x,y,a,\mu_n,\theta$ | Kinetic energy, matrix of the kinetic energy in the momenta (the inverse of the mass matrix), potential, rescaled momenta, shell weight of a ball, available kinetic energy, block size, block energy and fraction, last momentum, its mass coefficient and a fixed energy per two degrees of freedom. |
| $\beta,Z,T,k_B,x,x_\pm,I_i,\kappa,h,\vartheta,\chi,I$ | Canonical parameter, partition integral, temperature, a coordinate and its limits, moments of inertia, spring constant, pendulum energy scale, rotor angles and rotor inertia. |
| $N,f,U,P,V,C_V,C_P,\gamma$ | Molecules, quadratic terms, energy, pressure, volume, heat capacities and their ratio. |
| $A_\Theta,U_t,\bar\varphi,\mathcal I,\mathcal D,\chi,\psi,C(s),\delta$ | Time average, evolution of functions, projection onto invariant functions, the two sets of functions, functions, correlation and a tolerance. |
| $\alpha,b,i,u$ | Gamma-function argument; upper limit of integration; coordinate index; velocity before the wall impact. |

## Not found

- No correspondence between William Thomson and Josef Loschmidt was seen, and no evidence was found that Thomson's 1874 argument reached Loschmidt. A pencilled comment on reversal that is attributed to Thomson (printed by Knott, *Life and Scientific Work of Peter Guthrie Tait*, p. 214; Chapter 24, §24.1, quotes it) carries no date, and the original was not seen.
- A published inventory lists Boltzmann's letter to Loschmidt of 25 November 1875. Neither the letter nor its text was available. Its subject is unknown. Boltzmann's memorial address of 1895 says that Loschmidt was much occupied with the idea of reversal and tells of a quarrel between the two over sorting beings. No dated record of an exchange between them about reversal before Loschmidt's paper of January 1876 was found.
- How and when Watson received the manuscript notes of Maxwell, for which his preface gives thanks, is not established. No meeting of the two men about them was found.
- The days on which the separate Vienna issues and offprints first circulated were not established. The dates of the Academy's meetings are the dates of presentation or record. No precise day of issue is established for Maxwell's 1879 paper.
- The *Philosophical Magazine* printing of 1868 of Maxwell's paper of 1866–67 was not compared at the pages that Loschmidt cites. S. H. Burbury's article in *Nature*, from which the second part of Loschmidt's series starts, was not opened.
- The preliminary mercury report of 1875 is known here from its bibliographical record and from the full paper's reference to it. Its text was not read.
- No unrounded work sheets of Kundt and Warburg were found. The difference in trial 13 and the printed product 1.655 therefore cannot be traced to one input. The paper gives no information on how the errors of the trials are correlated, so no total uncertainty follows. It says that one observer read the thermometers of the sound tube and excited the tube while a second read the air thermometer, without naming them.
- The paper prints none of the air-thermometer readings from which the mercury temperatures were computed. The sixteen temperatures cannot be computed again.
- No letter between Maxwell and Boltzmann and no dated visit were found.

## Problems

Each problem states its data and assumptions. The numerical data are cases for computation and are not claims about the past, except where a printed reading is named.

**Problem 28.1. Reversal (§28.1).** A point particle moves on a vertical line above a floor with $g=10\,\mathrm{m/s^2}$. An impact on the floor is instantaneous and reverses the velocity. It is released from rest at height 5 m. (a) Find its height and velocity after 1.5 s. (b) Reverse the velocity at that instant and follow it for another 1.5 s. Find the final state. (c) Now take a different model, without gravity or floor: $\dot x=v$, $\dot v=-bv$ with $b=0.5\,\mathrm{s^{-1}}$, $x(0)=0$, $v(0)=4\,\mathrm{m/s}$. Run it for 2 s, reverse $v$, and run it for 2 s under the same law. Find the final state. (d) Which property of the law in (c) makes the result differ from (b)?

**Problem 28.2. A few atoms under gravity (§28.2).** Four point atoms of mass $m$ move in a vessel of horizontal area $A_c$ and height at least $h$. Their total energy, kinetic plus $mg$ times height, is $E=mgh$. Assume that states with total energy $E$ are weighted by their volume in positions and momenta. Ignore the sizes of the atoms. (a) Find the density of one atom at height $h/2$ divided by its density at height zero, and the chance that the atom is above $h/2$. (b) Find the mean kinetic energy of an atom found at height zero and at height $h/4$. (c) Find the same two means for atoms that cross the level, weighted by $|v_z|$. (d) A student compares the crossing mean at height zero with the instantaneous mean at height $h/4$. What would a comparison of like with like give?

**Problem 28.3. Counting at equal energy (§28.4).** Each of four labelled molecules has an integer number of energy units from 0 to 6. The four numbers are independent and uniform before the condition that their sum is 6. (a) Find the number of words that meet the condition and the chance that an unconditioned word meets it. (b) Group the words by the sorted list of their numbers. Find every group's size and the most probable group. (c) Find the distribution of molecule 1 and its mean. (d) A sampler draws the numbers in order. Before each of the first three draws it keeps in the urn only the numerals that do not exceed the sum still required, one slip each; the fourth number is then forced. Find the probabilities of 6000 and 0006, and the probability that one molecule receives all six units. Compare with (b).

**Problem 28.4. The maximum (§28.5).** Twelve molecules occupy levels with energies $0$, $\varepsilon$, $2\varepsilon$, and their total energy is $6\varepsilon$. Every labelled assignment that meets the total has equal weight. (a) List the allowed occupation numbers $(w_0,w_1,w_2)$, their numbers of assignments, and the largest. (b) For the continuous problem, maximize $H(q)=-\sum_jq_j\ln q_j$ over $q_j\ge0$, $\sum q_j=1$, $\sum jq_j=1/2$. (c) Prove that your answer is the only global maximum, including against points with a zero component. (d) Compare $12q_j$ and $H$ at the maximum with the winning occupations of (a).

**Problem 28.5. Entropy of a monatomic ideal gas (§28.6).** A vessel contains 0.5 mol of a force-free monatomic ideal gas, $R=8.314462618\,\mathrm{J/(mol\,K)}$. The initial state has $T=300$ K and $V=10$ L, the final state 450 K and 30 L. Assume a uniform position density and a Maxwellian velocity density at each end. (a) Derive $\Omega=-\int f\ln(f/f_{\rm ref})\,d^3r\,d^3v$ and find the entropy change from $k_B\Delta\Omega$. (b) Find the heat along two reversible paths, first heating at 10 L and then expanding at 450 K, or first expanding at 300 K and then heating at 30 L. Show that $\int\delta Q/T$ agrees with (a). (c) With $\mu$ the mean kinetic energy per molecule, compare $\frac23\ln[V_1\mu_1^{3/2}/(V_0\mu_0^{3/2})]$ with the same expression with the inner exponent $2/3$. (d) Find the entropy change and the heat when the gas, insulated and doing no work, doubles its volume into a vacuum.

**Problem 28.6. A sound measurement (§28.7).** Trial 14 of Kundt and Warburg gives air at 23.2 °C with half wavelength 40.70 mm, mercury vapor at 337.6 °C with half wavelength 24.00 mm, and $\log_{10}d+10=9.99702$ for the density $d$ of the room air relative to dry air. The density of mercury vapor on the same scale is $d'=6.9783$. Take absolute temperature as Celsius plus 273. Assume linear adiabatic sound in ideal gases at one common frequency. (a) Derive the formula for $\gamma_{\rm Hg}/\gamma_{\rm air}$ and evaluate it. (b) With $\gamma_{\rm air}=1.405$, compare the result with $5/3$ and $7/5$. (c) Find the change if the mercury temperature is 5 K higher. (d) Each half wavelength is rounded to 0.01 mm. Find the largest relative change that this rounding permits.

**Problem 28.7. Classical vibration (§28.8).** A dilute ideal gas is in the canonical state at temperature $T$. Each molecule's energy is a sum of independent classical quadratic terms, each variable ranging over the whole real line. (a) Prove that each term has mean $k_BT/2$. (b) Count the terms and find $\gamma$ for a linear molecule with one vibration, and for a molecule of three atoms with all vibrations harmonic, both linear and bent. (c) Find the heat needed to raise 2 mol of diatomic molecules by 10 K at fixed volume, with the vibration absent and present. Take $R$ as in Problem 28.5. (d) Maxwell's formula $\gamma=1+2/(n+e)$ with $\gamma=1.408$ gives what value of $n+e$? Can the count of (b) with a whole number of terms produce it?

**Problem 28.8. Time averages and shell averages (§28.8).** Two uncoupled harmonic oscillators have energies $E_1=3$ J and $E_2=1$ J, with the kinetic energy of oscillator $i$ equal to $E_i\sin^2(\omega_it+\phi_i)$ and $\omega_i>0$. (a) Find the two infinite-time means of kinetic energy, with an error bound at finite time $\tau$. (b) Now take the uniform measure on a thin shell of total energy $E=4$ J, with $H_i=(p_i^2+q_i^2)/2$ in suitable variables. Find the distribution of $H_1$ and the mean kinetic energy of each oscillator. (c) Under that measure, find the chance that $H_1\ge3$ J, and that $2.9\le H_1\le3.1$ J. (d) Can the one motion of (a) reproduce the shell averages if $\omega_1/\omega_2$ is irrational?

## Solutions

**Solution 28.1.** (a) The fall takes $\sqrt{2\cdot5/10}=1$ s and ends with speed 10 m/s. After the impact the particle moves up. At 0.5 s later its height is $10(0.5)-5(0.5)^2=3.75$ m and its velocity is $10-10(0.5)=+5$ m/s. (b) The new velocity is $-5$ m/s. The height is $3.75-5t-5t^2$, which is zero when $t^2+t-0.75=0$, so $t=0.5$ s. The speed there is 10 m/s. After the impact the particle rises for 1 s to $10-5=5$ m, with velocity zero. The total is 1.5 s, and the initial state has returned.

(c) The solution of $\dot v=-bv$ is $v=v_0e^{-bt}$, and $x=x_0+(v_0/b)(1-e^{-bt})$. With $bt=1$ the first run ends at $x_1=8(1-e^{-1})=5.0570$ m with $v_1=4e^{-1}=1.4715$ m/s. The second run starts with $-v_1$. It ends at $x_2=x_1-(v_1/b)(1-e^{-1})=8(1-e^{-1})^2=3.1966$ m with $v_2=-v_1e^{-1}=-4e^{-2}$, of magnitude 0.5413 m/s. It returns neither to $x=0$ nor to speed 4 m/s.

(d) Reversal works if the force is unchanged when $v$ changes sign. The force $-bv$ changes sign. Put $x_r(s)=x(2-s)$: then $\ddot x_r=\ddot x(2-s)=-b\dot x(2-s)=+b\dot x_r$, which is not the law $\ddot x_r=-b\dot x_r$.

**Solution 28.2.** In the volume of states with energy at most $E$, rescale every height by $E$ and every momentum by $\sqrt E$. Each atom gives a factor $E\cdot E^{3/2}=E^{5/2}$. The volume for $N$ atoms is thus proportional to $E^{5N/2}$, and the shell weight is its derivative, proportional to $E^{5N/2-1}$. For the other three atoms it is $E^{13/2}$.

Fix one atom at height $z$ with kinetic energy $K$. Let $W=mg(h-z)$. The other three hold $W-K$. The momentum volume of the chosen atom between $K$ and $K+dK$ is proportional to $\sqrt K\,dK$. So its density in $(z,K)$ is proportional to $\sqrt K\,(W-K)^{13/2}$ on $0\le K\le W$. With $K=Wu$ this becomes $W^8\,u^{1/2}(1-u)^{13/2}\,du$.

(a) The density in height is proportional to $(1-z/h)^8$. The ratio at $h/2$ is $2^{-8}=1/256$. The chance to be above $h/2$ is $\int_{1/2}^1(1-y)^8dy/\int_0^1(1-y)^8dy=2^{-9}=1/512$.

(b) For a density on $(0,1)$ proportional to $u^{a-1}(1-u)^{b-1}$, integration by parts in $\int_0^1u^a(1-u)^bdu$ gives $b\int u^a(1-u)^{b-1}du=a\int u^{a-1}(1-u)^bdu$. Writing $1-u$ on the right as the remaining factor gives $b\langle u\rangle=a(1-\langle u\rangle)$, so $\langle u\rangle=a/(a+b)$. Here $a=3/2$ and $b=15/2$, so $\langle u\rangle=1/6$. The mean is $(E-mgz)/6$: $mgh/6$ at the floor and $mgh/8$ at $h/4$.

(c) The weight $|v_z|$ is $\sqrt{2K/m}$ times $|\cos\theta|$, where $\theta$ is the angle to the vertical. The angle integrates to the same constant at all $K$. The extra $\sqrt K$ makes $a=2$, so $\langle u\rangle=2/(19/2)=4/19$. The crossing means are $4mgh/19$ at the floor and $3mgh/19$ at $h/4$.

(d) The mixed comparison is $4/19$ against $1/8$. Like with like gives $1/6$ against $1/8$, or $4/19$ against $3/19$; both ratios are $4/3$. The crossing mean exceeds the instantaneous mean at one height by the factor $24/19$.

**Solution 28.3.** (a) Write the six units as six marks and separate the four molecules with three bars. There are $\binom93=84$ arrangements, and none exceeds 6. There are $7^4=2401$ unconditioned words, so the chance is $84/2401=12/343$. Given the condition, each of the 84 words has probability $1/84$.

(b) The number of words in a group is $4!$ divided by the factorials of the repeat counts.

| Group | 6000 | 5100 | 4200 | 3300 | 4110 | 3210 | 2220 | 3111 | 2211 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Words | 4 | 12 | 12 | 6 | 12 | 24 | 4 | 4 | 6 |

The sum is 84. The most probable group is 3210, with probability $24/84=2/7$.

(c) If molecule 1 has $j$ units, the other three share $6-j$ in $\binom{8-j}{2}$ ways. For $j=0,\ldots,6$ the probabilities are $28,21,15,10,6,3,1$, each over 84. The mean is $6/4=3/2$, because the four molecules are alike and their sum is 6.

(d) The word 6000 needs one choice among seven numerals, then all later numbers are zero and forced: probability $1/7$. The word 0006 needs zero three times from seven numerals each time: $1/343$. The ratio is 49, while the two words had equal weight in (a). For the other two placements, 0600 has probability $1/49$ and 0060 has $1/343$. The total is $(49+7+1+1)/343=58/343$. The correct value from (b) is $4/84=1/21$.

**Solution 28.4.** (a) The constraints are $w_1+2w_2=6$ and $w_0=12-w_1-w_2$. The count is $12!/(w_0!\,w_1!\,w_2!)$.

| $(w_0,w_1,w_2)$ | $(6,6,0)$ | $(7,4,1)$ | $(8,2,2)$ | $(9,0,3)$ |
|---|---:|---:|---:|---:|
| Assignments | 924 | 3960 | 2970 | 220 |

The total is 8074. The largest is $(7,4,1)$, with probability $3960/8074=0.4905$.

(b) At an interior stationary point, $-\ln q_j-1$ is linear in $j$, so $q_j=x^j/(1+x+x^2)$. The mean condition $(x+2x^2)/(1+x+x^2)=1/2$ gives $3x^2+x-1=0$. The positive root is $x=(\sqrt{13}-1)/6=0.434259$. Then $(q_0,q_1,q_2)=(0.616204,\,0.267592,\,0.116204)$.

(c) Call this point $q^*$ and take any allowed $q$. Since $-\ln q^*_j=\ln Z-j\ln x$ with $Z=1+x+x^2$, and $q$ and $q^*$ have the same total and mean, $-\sum_jq_j\ln q^*_j=H(q^*)$. Therefore

$$H(q^*)-H(q)=\sum_jq_j\ln\frac{q_j}{q^*_j}=\sum_jq^*_j\,(z_j\ln z_j-z_j+1),\qquad z_j=q_j/q^*_j,$$

with $0\ln0=0$. The last form uses $\sum q_j=\sum q^*_j$. The function $z\ln z-z+1$ has derivative $\ln z$. It falls on $(0,1)$ from the value 1, reaches zero only at $z=1$, and rises after it. So each term is nonnegative, and all vanish only if $q=q^*$. A zero component gives the positive term $q^*_j$.

(d) $12q^*=(7.394,\,3.211,\,1.394)$. The winner $(7,4,1)$ is the nearest allowed vector in the list, although rounding each entry separately gives $(7,3,1)$, whose total is 11. Its entropy is $H(7/12,1/3,1/12)=0.887694$, below $H(q^*)=0.901235$.

**Solution 28.5.** (a) Let $N$ be the number of molecules, $m$ their mass, and $\mu=m\langle c^2\rangle/2$ with $c$ the speed. The Gaussian integral $\int e^{-ac^2}d^3v=(\pi/a)^{3/2}$ and the moment $\langle c^2\rangle=3/(2a)$ (§28.6) give $a=3m/(4\mu)$ and $f=(N/V)(a/\pi)^{3/2}e^{-ac^2}$. Then $\ln(f/f_{\rm ref})$ is a constant minus $ac^2$, and the integral of $f$ is $N$, so

$$\Omega=N\ln\!\left[\frac{Vf_{\rm ref}}{N}\left(\frac{4\pi\mu}{3m}\right)^{3/2}\right]+\frac{3N}{2}.$$

The pressure of point molecules is $P=2N\mu/(3V)$ (§28.6), so $PV=Nk_BT$ gives $\mu=3k_BT/2$. Thus $\mu_1/\mu_0=T_1/T_0$, and $k_B\Delta\Omega=nR[\ln(V_1/V_0)+\frac32\ln(T_1/T_0)]=0.5R(\ln3+\frac32\ln1.5)=7.0956$ J/K.

(b) At fixed volume $\delta Q=dU=\frac32nR\,dT$, which gives $\frac32(0.5R)(150)=935.38$ J. On an isotherm $U$ is constant and $Q=nRT\ln3$. It is 2055.23 J at 450 K and 1370.16 J at 300 K. The first path takes in 2990.61 J, the second 2305.53 J (sums of the unrounded terms). On each path the integral of $\delta Q/T$ is $\frac32nR\ln1.5$ from the heating plus $nR\ln3$ from the expansion. This is the result of (a). Heat depends on the path; the entropy change does not.

(c) The first expression is $\frac23(\ln3+\frac32\ln1.5)=1.1379$. This equals $\int\delta Q/\mu$ divided by $N$ for both paths. With inner exponent $2/3$ the value is $\frac23(\ln3+\frac23\ln1.5)=0.9126$.

(d) $Q=0$ and $W=0$, so $U$ and the final equilibrium $T$ are unchanged. The end states differ only in volume: $\Delta S=nR\ln2=2.8816$ J/K. This exceeds $\int\delta Q/T=0$ along the actual process, which passes through states without one pressure.

**Solution 28.6.** (a) Small disturbances of a gas at rest obey $\partial_t\rho_1=-\rho_0\partial_xu_1$ and $\rho_0\partial_tu_1=-\partial_xp_1$, so $\partial_t^2\rho_1=\partial_x^2p_1$. For a reversible adiabatic ideal gas, $p\propto\rho^\gamma$ (§28.7), hence $p_1=(\gamma p_0/\rho_0)\rho_1$ and $c_s^2=\gamma p/\rho=\gamma R_sT$, with $R_s$ the gas constant per unit mass. At one frequency the half wavelength $l$ is proportional to $c_s$. At equal reference pressure and temperature, density is proportional to $1/R_s$, so $R_s'/R_s=d/d'$, with primes for mercury. Then $(l'/l)^2=(\gamma'/\gamma)(d/d')(T'/T)$, or

$$\frac{\gamma'}{\gamma}=\left(\frac{l'}{l}\right)^2\frac{d'}{d}\frac{T}{T'}.$$

Here $(24.00/40.70)^2=0.347723$, $d=10^{-0.00298}=0.993162$, $d'/d=7.02635$, and $T/T'=296.2/610.6=0.485097$. The product is 1.1852.

(b) Multiplication by 1.405 gives $\gamma_{\rm Hg}=1.6652$. It lies 0.0015 below $5/3$ and 0.265 above $7/5$. This difference is not an uncertainty.

(c) The ratio scales by $T'/(T'+5)$, a decrease of $5/615.6=0.812$ percent.

(d) The ratio rises with $l'$ and falls with $l$. The extremes are $l'=24.00\pm0.005$ and $l=40.70\mp0.005$ mm, which change the ratio by 0.066 percent in either direction.

**Solution 28.7.** (a) Let a term be $\alpha y^2/2$ with $\alpha>0$. In the canonical state its probability factors out as $e^{-\beta\alpha y^2/2}$, with $\beta=1/(k_BT)$. The derivative of $y\,e^{-\beta\alpha y^2/2}$ is $(1-\beta\alpha y^2)e^{-\beta\alpha y^2/2}$. Its integral over the line is zero, since the function vanishes at both ends. Hence $\langle\alpha y^2\rangle=1/\beta$ and $\langle\alpha y^2/2\rangle=k_BT/2$.

(b) With $f$ terms, $U=fNk_BT/2$, $C_V=fNk_B/2$ and $C_P=C_V+Nk_B$, so $\gamma=1+2/f$. A vibration gives one kinetic and one potential term. A linear diatomic molecule with its vibration has $3+2+2=7$ terms, $\gamma=9/7$. Three atoms have nine coordinates. If the molecule is linear, there are 3 translations, 2 rotations and 4 vibrations: $3+2+8=13$ terms, $\gamma=15/13$. If it is bent there are 3, 3 and 3: $3+3+6=12$ terms, $\gamma=7/6$. A linear molecule's angles contribute through their two conjugate momenta.

(c) The heat is $n(f/2)R\,\Delta T$. With $f=5$ it is $2(2.5)R(10)=415.72$ J. With $f=7$ it is 582.01 J.

(d) $n+e=2/0.408=4.902$. A count of quadratic terms $f$ is a whole number, so none gives 4.902. The value $f=5$ gives $1.400$, close to but not equal to 1.408. The count 5 omits the vibration, and the model gives no reason from mechanics for its absence.

**Solution 28.8.** (a) Since $\sin^2a=(1-\cos2a)/2$,

$$\frac1\tau\int_0^\tau E_i\sin^2(\omega_it+\phi_i)\,dt=\frac{E_i}{2}-\frac{E_i}{4\omega_i\tau}\bigl[\sin(2\omega_i\tau+2\phi_i)-\sin2\phi_i\bigr].$$

The error is at most $E_i/(2\omega_i\tau)$. The limits are $1.5$ J and $0.5$ J.

(b) In the $(q_i,p_i)$ plane, $H_i=r_i^2/2$, and the area element is $2\pi\,dH_i$. The volume with $H_1$ in $dh$ and $H_1+H_2$ in $(E,E+dE)$ is therefore $4\pi^2\,dh\,dE$ for $0\le h\le E$. So $H_1$ is uniform on $[0,4]$ J. Its mean is 2 J. Within one plane the angle is uniform, so the kinetic part $p_i^2/2$ is half of $H_i$ on average. Each oscillator has mean kinetic energy 1 J.

(c) The chances are $(4-3)/4=1/4$ and $0.2/4=0.05$.

(d) No. $H_1$ stays equal to 3 J for all times, whatever the frequencies. Even if the path filled the surface with $H_1=3$ and $H_2=1$ densely, that surface is only one part of the energy shell. The motion gives kinetic means 1.5 and 0.5 J, the shell 1 and 1 J.

[^280-1]: Not a claim about the past. Chapter 27 §§27.2 and 27.4 give the energy and entropy comparisons at fixed bulk constraints. Chapter 24 gives the collision balance and its assumption on the incident-pair distribution.

[^280-2]: Type D for Maxwell to Strutt, William Thomson’s printed argument, Loschmidt’s fig. 9 and Boltzmann’s two 1877 papers. Each textual witness is identified in the section where the act or argument occurs.

[^281-1]: Type D. Maxwell to John William Strutt, Glenlair, 6 December 1870, in R. J. Strutt, *John William Strutt, Third Baron Rayleigh, O.M., F.R.S.* (London, Edward Arnold & Co., 1924), [p. 47](https://archive.org/details/lifeofjohnwillia0000thir/page/n66/mode/1up) and [p. 48](https://archive.org/details/lifeofjohnwillia0000thir/page/n67/mode/1up). All the quotations from the letter are on p. 47. The letters of 18 May 1870 and 15 March 1871 are on pp. 46–49. The postscript on p. 48 lists the changes. Type R for the son's account of how Strutt succeeded to the title on his father's death in June 1873, [p. 64](https://archive.org/details/lifeofjohnwillia0000thir/page/n83/mode/1up). The family edition supplies the letter text.

[^281-2]: Type D. William Thomson, “The Kinetic Theory of the Dissipation of Energy”, *Proceedings of the Royal Society of Edinburgh* 8, no. 88, pp. 325–334, [meeting p. 289](https://archive.org/download/proceedingso818721875roya/proceedingso818721875roya.pdf#page=315), [item 9 p. 325](https://archive.org/download/proceedingso818721875roya/proceedingso818721875roya.pdf#page=351). The collected volume bears 1875. “Kinetic Theory of the Dissipation of Energy”, *Nature* 9 (9 April 1874), [pp. 441–444](https://archive.org/details/paper-doi-10_1038_009441c0/page/n0/mode/1up), signed on p. 444.

[^281-3]: Type D. Thomson, *Nature* 9, [p. 442](https://archive.org/details/paper-doi-10_1038_009441c0/page/n1/mode/1up) on the bar and Maxwell’s selective beings, [p. 443](https://archive.org/details/paper-doi-10_1038_009441c0/page/n2/mode/1up) on the mechanical return. On p. 442, right column, the phrase “equal temperature in A and B” conflicts with the unequal temperatures and equal pressure specified in that paragraph. On p. 443 Thomson expressly reverses directions, so the equality of velocities he mentions means equality in magnitude.

[^281-4]: Not a claim about the past. Equations (28.1)–(28.4) give the hypothesis and proof in modern notation. No method of accomplishing a perfect reversal or maintaining a partially reversed motion is assumed.

[^281-5]: Not a claim about the past. Equations (28.5)–(28.6) apply the constant-coefficient heat equation to the two halves, with no loss of heat at the ends. The first cosine measures a temperature contrast along the bar.

[^281-6]: Type D. Thomson, *Nature* 9, [pp. 443–444](https://archive.org/details/paper-doi-10_1038_009441c0/page/n3/mode/1up). The separate oxygen and nitrogen powers print $8\times10^{12}$ and $2\times10^{12}$ in that order. The product restores the stated counts but has $a\times b$ under $b$ where the volume fraction below has $a+b$. The [Edinburgh printing pp. 332–333](https://archive.org/download/proceedingso818721875roya/proceedingso818721875roya.pdf#page=358) repeats the swapped powers and prints $a+b$ in the product. Commensurable volumes alone do not make $nr$ integral. The counts used here do.

[^281-7]: Type D. Thomson, *Nature* 9, pp. 443–444, appendix and numerical estimates. He gives about $2\,173\,220\,000\,000$ places in the first comparison. Equation (28.8) recomputes the number of places, and (28.9)–(28.13) justify and bound the factorial approximation in the second. The reciprocal probability and the odds against an event differ by one.

[^281-8]: Type D. Thomson, *Nature* 9, [p. 442](https://archive.org/details/paper-doi-10_1038_009441c0/page/n1/mode/1up). Equations (28.14) and (28.15) are this book's bookkeeping. Momentum balance, which Thomson also requires, keeps the demons and the interface from being pushed along and does not enter these two relations.

[^281-9]: Type D for the quoted statement ([p. 442, right column, to p. 443](https://archive.org/details/paper-doi-10_1038_009441c0/page/n1/mode/1up)) and for the nine-tenths and six-tenths comparison ([p. 443](https://archive.org/details/paper-doi-10_1038_009441c0/page/n2/mode/1up)). The bound (28.16)–(28.17) is modern. It fixes the energies and randomizes only the halves.

[^281-10]: Type D. Thomson, *Nature* 9, [p. 443](https://archive.org/details/paper-doi-10_1038_009441c0/page/n2/mode/1up). Equations (28.18) and (28.19) are modern and are not attributed to him.

[^281-11]: Type D. J. Loschmidt, “Über den Zustand des Wärmegleichgewichtes eines Systems von Körpern mit Rücksicht auf die Schwerkraft”, *Sitzungsberichte der kaiserlichen Akademie der Wissenschaften*, Vienna, mathematical and natural sciences class, II, 73 (1876), pp. 128–142, [meeting p. 85](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/94/) and [Fig. 9, p. 137](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/154/). No evidence of a transmission from Thomson to Loschmidt was found.

[^282-1]: Type D. J. Loschmidt, “Experimental-Untersuchungen über die Diffusion von Gasen ohne poröse Scheidewände”, *Sitzungsberichte* of the Vienna Academy, II, 61 (1870), [p. 373](https://archive.org/details/sbaww_61_2_0367-0380/page/n6/mode/1up). The print reads “Hern”.

[^282-2]: Type D through an edited inventory. W. Höflechner (ed.), *Ludwig Boltzmann. Leben und Briefe* (Graz, 1994), letter no. 67, as recorded in [correspSearch](https://correspsearch.net/api/v2.0/tei-xml.xql?e=a55bb150-d056-4d74-ac9a-4159047d78cc&s=http://d-nb.info/gnd/119550407). Neither the letter's text nor the autograph was seen.

[^282-3]: Type R. Boltzmann, *Populäre Schriften* (Leipzig, Barth, 1905), no. 15, “Zur Erinnerung an Josef Loschmidt”, [p. 228](https://archive.org/download/populreschrifte00boltgoog/populreschrifte00boltgoog.pdf#page=238), [p. 231](https://archive.org/download/populreschrifte00boltgoog/populreschrifte00boltgoog.pdf#page=241) and [p. 232](https://archive.org/download/populreschrifte00boltgoog/populreschrifte00boltgoog.pdf#page=242). The address is dated 29 October 1895. The reversal and the quarrel are on p. 231, the sketch of the diffusion apparatus on p. 232.

[^282-4]: Type D. Maxwell, “On the Equilibrium of Temperature of a Gaseous Column subjected to Gravity”, *Nature* 8 (23 October 1873), [pp. 527–528](https://archive.org/details/paper-doi-10_1038_008527b0). The two quoted sentences are on p. 527 and p. 528. The letter reports that the general investigation was communicated in condensed form to the British Association on 20 September 1873.

[^282-5]: Type D. Maxwell, “On the Final State of a System of Molecules in Motion Subject to Forces of Any Kind”, *Nature* 8 (23 October 1873), [p. 537](https://archive.org/details/paper-doi-10_1038_008537a0/page/n0/mode/1up), equations (1) to (12). The requirement of a potential is stated in the first paragraph.

[^282-6]: Type D for equations (13) to (20) on [p. 537](https://archive.org/details/paper-doi-10_1038_008537a0/page/n0/mode/1up) and the remark on Dalton on [p. 538](https://archive.org/details/paper-doi-10_1038_008537a0/page/n1/mode/1up). The one-coordinate notation and the separation of the terms are this book's.

[^282-7]: Type D for the printed expressions on [p. 537](https://archive.org/details/paper-doi-10_1038_008537a0/page/n0/mode/1up). Equation (28.64) is computed here.

[^282-8]: Type D. J. Loschmidt, “Über den Zustand des Wärmegleichgewichtes eines Systems von Körpern mit Rücksicht auf die Schwerkraft”, *Sitzungsberichte*, II, 73 (1876), pp. 128–142; presentation in the [session record, p. 85](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/94/); the quoted objection and footnote, [p. 137](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/154/). P. 136 cites Maxwell, *Philosophical Magazine* 35 (1868).

[^282-9]: Type D. [Loschmidt pp. 137–138](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/154/), Fig. 9 and its initial condition.

[^282-10]: Type D. [Loschmidt p. 138](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/155/), the two displayed averages.

[^282-11]: Type D. [Loschmidt p. 138](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/155/) and [p. 139](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/156/). Both quotations are on p. 139; the sentence that carries the first begins on p. 138.

[^282-12]: Type D. [Loschmidt p. 140](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/157/). The fixed-energy and canonical calculations in this episode are not his.

[^282-13]: Type D. Loschmidt, second part, *Sitzungsberichte*, II, 73, [p. 367](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/384/), presented 9 March 1876. He cites *Nature* 12, p. 107. Burbury's article was not opened for this book.

[^282-14]: Type D. Loschmidt, fourth part, *Sitzungsberichte*, II, 76, [p. 209](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/214/) and [p. 225](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/230/). The bound volume is dated 1878. The third part was presented on 8 February 1877.

[^282-15]: Type D. [Loschmidt p. 139](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/156/). The two-atom calculation that follows is this book's model and is not in the paper.

[^282-16]: Type D. [Loschmidt p. 139](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_73_1876/156/), last two paragraphs. Boltzmann, “Bemerkungen über einige Probleme der mechanischen Wärmetheorie”, *Sitzungsberichte*, II, 75 (1877), [p. 67](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/71/).

[^283-1]: Type D. Boltzmann, “Bemerkungen über einige Probleme der mechanischen Wärmetheorie”, *Sitzungsberichte* of the Vienna Academy, II, 75 (1877), [minutes p. 59](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/63/) and [paper pp. 62–100](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/66/), original page images; this episode uses section II, pp. 67–73. “C. M.” abbreviates *correspondirendes Mitglied*.

[^283-2]: Type H. W. Höflechner (ed.), University of Graz [exhibition catalogue, 2006, pp. 17, 22 and 25](https://static.uni-graz.at/fileadmin/Wissenschaftsgeschichte/katalog.pdf#page=17). The decree of appointment was not inspected. Loschmidt's third part is dated by the Academy's record of the session of 8 February 1877.

[^283-3]: Type D. [Boltzmann, p. 67](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/71/). The title of the section is “Über die Beziehung eines allgemeinen mechanischen Satzes zum zweiten Hauptsatze der Wärmetheorie” (“On the relation of a general mechanical theorem to the second law of the theory of heat”, this book's translation).

[^283-4]: Type D. [Boltzmann, p. 68](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/72/), text and first footnote, continued on p. 69.

[^283-5]: Type D. [Boltzmann, p. 69](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/73/), text and footnote. Equations (28.121)–(28.123) express the argument and its required thermodynamic parities in modern notation. Boltzmann writes the integral without specifying a closed path. On p. 72 he adds that for closed paths of the atoms the integral seems always to be zero.

[^283-6]: Type D. [Boltzmann, p. 70](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/74/) and [p. 71](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/75/).

[^283-7]: Type D for the passage on [p. 71](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/75/). The reading of the step as preservation of a measure, (28.126), is a modern reconstruction. Boltzmann speaks of the “Zahl der Zustände” (“number of states”, this book's translation) and names no measure there.

[^283-8]: Type D. [Boltzmann, p. 73](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/77/).

[^283-9]: Type D. [Boltzmann, p. 72](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/76/) for the past of the universe and [p. 73](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/77/) for the reservation.

[^283-10]: Not a claim about the past. The example uses a stipulated law for pairs just before contact and the smooth elastic impact of §28.1. The incoming product of 1872 is discussed in §24.5. Type D for Loschmidt's doubt, [Part IV, p. 225](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/230/), II 76 (1877).

[^283-11]: Type D. [Boltzmann, p. 72](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/76/). He gives no reference there for the special cases.

[^283-12]: Type D. [Boltzmann, p. 71](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_75_1877/75/). In October he quoted this passage and began from it, II 76, [p. 374](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/378/).

[^284-1]: Type D. Academy meeting [pp. 359–360](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/363/), the paper entered on p. 360; Boltzmann, “Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung respective den Sätzen über das Wärmegleichgewicht”, II 76, [pp. 373–378](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/377/); the January words that he quotes and the identification of entropy with probability are on pp. 373–374. The bound volume title is dated 1878. The Academy's meeting in October 1877 and the issue notice of [4 April 1878, p. 81](https://archive.org/details/anzeigerderkaise151878kais) give distinct dates.

[^284-2]: Type D. Boltzmann, II 76, [pp. 375–376](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/379/). He cites Meyer, *Die kinetische Theorie der Gase* (Breslau, 1877), p. 262. Meyer's book was not opened for this book, so the account of Meyer here is Boltzmann's.

[^284-3]: Type D. Boltzmann, II 76, [p. 377](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/381/) and [p. 378](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/382/).

[^284-4]: Type D. [First-print tabulation p. 379](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/383/), [examples pp. 380–381](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/384/), and [formula pp. 384–385](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/388/). A first-row worked description on p. 380 omits $w_1$ from its list of zero counts. The sorted row itself gives the zero at that index.

[^284-5]: Type D for the urn and rejection procedure in [pp. 380–382](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/384/). The finite supply calculation models the limiting supply explicitly.

[^284-6]: Type D for the shortcut in [p. 381 n. 1](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/385/). Pruned probabilities assume equal weight on each surviving numeral and are recomputed from that rule. The table printed before the footnote uses the main rejection experiment.

[^284-7]: Not a claim about the past. Weighting the surviving choices by their numbers of completions is a modern reconstruction of how to sample uniformly on the accepted set.

[^284-8]: Type D for the remark on the means, [p. 381, footnote](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/385/). Equations (28.186) and (28.187) are this book's proof.

[^284-9]: Type D. Boltzmann, II 76, [pp. 381–384](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/385/); the quoted sentence is on p. 382, the printed fraction on p. 384. Equations (28.188)–(28.189) and the numerical example are computed here.

[^284-10]: Type D. [Boltzmann pp. 385–391](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/389/) for the logarithm of the factorial product and the route to geometrically decreasing weights.

[^285-1]: Type D. Ludwig Boltzmann, “Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung, respective den Sätzen über das Wärmegleichgewicht”, *Sitzungsberichte*, II 76, pp. 373–435, recorded 11 October 1877. [Meeting record](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/363/) and [first print pp. 385–386](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/389/).

[^285-2]: Type D. [First print p. 387](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/391/) for the quotation.

[^285-3]: Type D. [First print pp. 385–391](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/389/), (4)–(9) and the second variation on [p. 391](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/395/). His multipliers are $h$ and $k$. On [p. 387](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/391/) the term $\tfrac12\ln x$ in $\varphi$, his (6a), and its derivative in (6b) are printed with a minus sign. The text above has the correct sign. The value of $\varphi$ at zero is $-\tfrac12\ln(2\pi)$. Page 386 speaks of the largest value of $M$ and p. 388 of the minimum of the ratio (3), where the argument requires the smallest and the maximum.

[^285-4]: Not a claim about the past. The weighted entropy proof, integer approximation and bound on atypical types are modern statements for a fixed reference and constraints. They do not require a dynamical mixing hypothesis.

[^285-5]: Type D for the equations, [first print pp. 389–390](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/393/), (12)–(14). The argument by monotonicity is this book's.

[^285-6]: Type D. [First print pp. 392–395](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/396/), (16)–(18), and the hand adjustments on pp. 394 and 395. Page 394 prints $w_9/2$ in the unbounded seven-place example where the geometric ratio requires $w_0/2$. The enumeration of all rows is this book's.

[^285-7]: Type D. [First print pp. 396–401](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/400/), especially (19)–(29) and the change of slips on [p. 401](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/405/). He writes $\omega$ for the speed. The one-molecule distribution $F$ is his number density divided by the molecule count.

[^285-8]: Type D. [First print pp. 401–403](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/405/), (30)–(36), with the name on [p. 403](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/407/).

[^285-9]: Type D. [First print p. 407](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/411/). The omitted words are “angenommen werden muss” (“must be assumed”, this book's translation), which the sentence before the quotation renders.

[^285-10]: Type D. [First print p. 408](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/412/). The error table is this book's, from the bounds derived in this section.

[^285-11]: Type D for the reference to the earlier paper, [first print p. 403](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/407/). The prose at the end of p. 405 is ambiguous if read as assigning equal weights to energy intervals whose width is proportional to $\sqrt E$. The velocity Jacobian gives the direct weighting in (28.248). The proof of (28.249) is modern.

[^285-12]: Type D. [First print pp. 404–406](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/408/), (41). The citation of Watson is on [p. 405](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/409/) and documents a use of the book. It does not document an exchange of letters. The remark on a weight that the motion does not preserve is a modern explanation.

[^285-13]: Type D. [First print pp. 426–427](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/430/) take up the comparison with entropy. The constant depends on the number of molecules and on the unit of velocity volume.

[^286-1]: Type D. Ludwig Boltzmann, “Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung, respective den Sätzen über das Wärmegleichgewicht”, *Sitzungsberichte*, II 76, [first print p. 426](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/430/), section V. Meeting record of 11 October 1877, [p. 359](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/363/). The appearance of the issue is reported in the Academy's *Anzeiger* for 1878, No. X, session of 4 April.

[^286-2]: Type D. [First print p. 427](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/431/), Eq. (61), the prose below it and the sentences that follow.

[^286-3]: Type D. [First print pp. 426–427](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/430/), the substitution into Eq. (51). The remark that this is a choice of measure is this book's.

[^286-4]: Not a claim about the past. Equation (28.302) applies the factorial estimate used for (28.247) to cells in position and velocity together, at a fixed finite grid.

[^286-5]: Type D for the density, [first print p. 427](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/431/). The Gaussian integrals and the proof of (28.309) are modern and are not a claim about the past.

[^286-6]: Type D for Eq. (62), [first print p. 427](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/431/). The comparison with 1872 is on [p. 434](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/438/). The reference density, the two-box remark and the worked values are not a claim about the past.

[^286-7]: Type D. [First print p. 427](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/431/), Eqs. (63) and (64). The derivation of (28.313) from the elastic impulse and the two paths of (28.317) are not a claim about the past.

[^286-8]: Type D. [First print p. 427, last line](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/431/). The correction of the inner exponent is made here from Boltzmann's own Eqs. (62) to (64) and the differentials on p. 428.

[^286-9]: Type D for Eq. (65) and the sentence about the constant, [first print p. 428](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/432/). The explicit value of $C$ is not a claim about the past.

[^286-10]: Type D. [First print p. 428](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/432/).

[^286-11]: Type D. [First print pp. 428–429](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/432/) and [p. 430](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/434/). The analysis of what the inference needs is this book's. The statement of 1872 is on p. 368 of that paper, quoted in (24.321).

[^286-12]: Type D. [First print pp. 431–435](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/435/), with the two sentences quoted on [p. 434](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/438/) and [p. 435](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/439/).

[^286-13]: Type D. [First print p. 430](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/434/).

[^286-14]: Type D. [First print p. 431](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_76_1877/435/). The finite surroundings of (28.325) are a model made here and are not a claim about the past.

[^286-15]: Type D. Maxwell, “On the Dynamical Evidence of the Molecular Constitution of Bodies”, *Nature* 11, March 1875, and Kundt and Warburg, *Annalen der Physik und Chemie* 157 (1876), both treated in the next section.

[^287-1]: Type D. J. C. Maxwell, “On the Dynamical Evidence of the Molecular Constitution of Bodies”, [*Nature* 11, 357–359](https://archive.org/details/paper-doi-10_1038_011357a0), 4 March 1875, and [374–377](https://archive.org/details/paper-doi-10_1038_011374a0), 11 March 1875. The date of the lecture is in the footnote on p. 357. The count, the two heats, Regnault and the quotations are on pp. 375–376.

[^287-2]: Type D for the [full article](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n0/mode/1up), *Annalen der Physik und Chemie* 157 (1876), no. 3, pp. 353–369, and its reference on p. 356 to *Berichte der deutschen chemischen Gesellschaft* 1875, p. 945. Type R for the July date of the [report](https://doi.org/10.1002/cber.18750080214), taken from its bibliographic record; the report itself was not read. Type R for Warburg's birth and moves, from Planck's [nomination of 1895](https://planck.bbaw.de/planckiana/downloads/II-III-31_83-84.pdf#page=1). Type H for Kundt's chair, [*Deutsche Biographie*, Warburg](https://www.deutsche-biographie.de/gnd117141550.html?language=de).

[^287-3]: Type D. L. Boltzmann, “Über die Natur der Gasmolecüle”, *Sitzungsberichte* of the Vienna Academy, mathematical and natural-science class, part II, volume 74, [pp. 553–554](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_74_1876/556/), presented 14 December 1876. The bound volume is dated 1877.

[^287-4]: Type D. Kundt and Warburg, [pp. 353–355](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n0/mode/1up), equations (1), (1a), (2) and (3). The footnote that runs from p. 354 to p. 355 cites Maxwell's formula from the *Journal of the Chemical Society*, series 2, volume 13, p. 504, which was not read for this section. The factor 2 is this book's algebra from their definitions.

[^287-5]: Type D. [Pages 355–356](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n2/mode/1up). Naumann's question is cited there to *Annalen der Chemie und Pharmacie* 142 (1867), p. 282, which was not read.

[^287-6]: Type D. [Pages 356–358](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n3/mode/1up). The drawing of the apparatus is on [Plate VI](https://archive.org/details/sim_annalen-der-physik_1876_157_4/page/n176/mode/1up), bound in the available copy with issue 4.

[^287-7]: Type D. [Pages 358–360](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n5/mode/1up).

[^287-8]: Type D. [Pages 362–363](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n9/mode/1up). A footnote on p. 362 reports a newer arrangement that lets the tube be watched during an experiment.

[^287-9]: Type D. Equation (4) on [p. 357](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n4/mode/1up), equation (5) and Dumas's density on [pp. 360–361](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n7/mode/1up), the humid air on p. 362. The derivation is modern and is not attributed to the authors.

[^287-10]: Type D. [Page 361](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n8/mode/1up) for the three fillings, the pressures and the temperature range, and [p. 367](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n14/mode/1up) for the table. The table heads apparatus III “übersättigt” (translation by this book: “supersaturated”); p. 361 says that liquid remained. The gas-law pressures are this book's calculation.

[^287-11]: Type D. [Page 364](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n11/mode/1up). The derivation from the conservation of the air is modern. The expansion coefficient of air is not printed there.

[^287-12]: Type D. The two lists are on [p. 363](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n10/mode/1up), the error of $l$ on p. 362. Standard deviations and standard errors are modern estimates.

[^287-13]: Type D. The explanation of the symbols and of the stars is on [p. 366](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n13/mode/1up), the table and the means on [p. 367](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n14/mode/1up). The recalculation and the statistics are modern.

[^287-14]: Type D. Humidity and $l$ on [p. 362](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n9/mode/1up), the error of $T$ on [p. 364](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n11/mode/1up), the error of $T'$ on [p. 366](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n13/mode/1up).

[^287-15]: Type D. The table of $Q$, $L$ and $k'$ and the authors' remarks are on [pp. 365–366](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n12/mode/1up). The column $L-Q$ is printed there. The line, the correlation and the recomputation with $Q$ are modern.

[^287-16]: Type D. [Page 367](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n14/mode/1up), “directes Resultat” (translation by this book: “direct result”).

[^287-17]: Type D. [Page 368](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n15/mode/1up), and p. 356 for the italic statement. The paper cites Röntgen as *Poggendorff's Annalen* volume 143, p. 603, on p. 356 and as volume 148, p. 603, on p. 368; his paper was not read for this section. The interval arithmetic is modern.

[^287-18]: Type D. [Page 368](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n15/mode/1up). Equation (28.369) and the two evaluations are this book's.

[^287-19]: Type D. [Pages 368–369](https://archive.org/details/sim_annalen-der-physik_1876_157_3/page/n15/mode/1up).

[^287-20]: Type D. Boltzmann, [p. 553](https://viewer.acdh.oeaw.ac.at/viewer/image/MN_2Abt_74_1876/556/), and [p. 555](https://archive.org/details/sitzungsbericht138klasgoog/page/n570/mode/1up). The inequality is written out here; the numbers for the three air values are this book's.

[^287-21]: Type D. Boltzmann, [p. 555](https://archive.org/details/sitzungsbericht138klasgoog/page/n570/mode/1up), with the footnote running onto [p. 556](https://archive.org/details/sitzungsbericht138klasgoog/page/n571/mode/1up).

[^287-22]: Type D. Boltzmann, [p. 556](https://archive.org/details/sitzungsbericht138klasgoog/page/n571/mode/1up).

[^287-23]: Not a claim about the past, except the statement of what Boltzmann printed, which is Type D, p. 556. Equation (28.371) is in modern notation.

[^287-24]: Type R. [Nomination of Emil Warburg](https://planck.bbaw.de/planckiana/downloads/II-III-31_83-84.pdf#page=1), Berlin, 30 May 1895, signed by Planck and others. The original reads “in Gemeinschaft mit seinem Lehrer u. Freunde Kundt” (translation by this book: “together with his teacher and friend Kundt”) and “in welchen sich seine gründliche theoretische Bildung mit Kundts glänzendem experimentellen Geschick glücklich vereinigte” (translation by this book: “in which his thorough theoretical training was happily united with Kundt's brilliant experimental skill”). Type D for the authors' own statement about the other gases, pp. 355–356.

[^287-25]: Type D. Boltzmann, [p. 555](https://archive.org/details/sitzungsbericht138klasgoog/page/n570/mode/1up), on H. W. Watson, *A Treatise on the Kinetic Theory of Gases* (Oxford, 1876).

[^288-1]: Type D. H. W. Watson, *A Treatise on the Kinetic Theory of Gases* (Oxford, Clarendon Press, 1876), [preface pp. iii–iv](https://archive.org/details/treatiseonkineti00watsrich/page/n9/mode/1up). Watson says that Burbury published the proof “last January” in the *Philosophical Magazine*. Type H for the letter, [index to Harman (ed.), *The Scientific Letters and Papers of James Clerk Maxwell*, III, p. 931](https://assets.cambridge.org/97805212/56278/index/9780521256278_index.pdf#page=19), which refers to p. 478.

[^288-2]: Type D. Maxwell, [*Nature* 16, p. 242](https://archive.org/details/paper-doi-10_1038_016242a0/page/n0/mode/1up) and [p. 246](https://archive.org/details/paper-doi-10_1038_016242a0/page/n4/mode/1up), 26 July 1877.

[^288-3]: Type D. *Proceedings of the Cambridge Philosophical Society* III, [p. 161](https://archive.org/download/proceedingscamb10socigoog/proceedingscamb10socigoog.pdf#page=195). Maxwell, “On Boltzmann's Theorem on the average distribution of energy in a system of material points”, *Transactions of the Cambridge Philosophical Society* 12, part III, [pp. 547–570](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA547). Page numbers in the text are those of this first print. Type H for the year 1879, [Maxwell Foundation bibliography](https://www.clerkmaxwellfoundation.org/Bibliography.pdf#page=12). The minutes do not explain the delay. The paper Maxwell discusses is Boltzmann's “Studien über das Gleichgewicht der lebendigen Kraft zwischen bewegten materiellen Punkten” (“Studies on the equilibrium of kinetic energy between moving material points”, this book's translation), presented 8 October 1868.

[^288-4]: Type D. [Maxwell, p. 548](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA548). The six equations are those of momentum and angular momentum for a free system. The argument on dimension that follows is modern.

[^288-5]: Type D. [Maxwell, p. 548](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA548) for the many systems and [p. 553](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA553) for the comparison with Boltzmann's definition by times.

[^288-6]: Not a claim about the past. The derivation of (28.422) by bands is a modern proof for a smooth Hamiltonian and a regular, closed and bounded energy surface.

[^288-7]: Type D. [Maxwell, pp. 550–553](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA550), (1)–(21). The equations for the action, his (5)–(8), were read in the reprint, *Scientific Papers*, II (Cambridge, 1890), [p. 718](https://archive.org/details/scientificpapers02maxwuoft/page/n750/mode/1up). He refers there to Thomson and Tait's *Natural Philosophy*, § 330. His accents mark initial values. Watson's version on [p. 12](https://archive.org/details/treatiseonkineti00watsrich/page/n25/mode/1up) uses $p$ for coordinates and $q$ for momenta.

[^288-8]: Type D. [Maxwell, p. 554](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA554), (22)–(28), for the quotations and [p. 549](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA549) for the argument from the diffusion of heat.

[^288-9]: Not a claim about the past. Maxwell mentions forces proportional to distance and the repetition of the whole motion. The calculation with two energies is this book's.

[^288-10]: Type D for the printed formulas and the statement on temperature, [Maxwell, pp. 555–557](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA555), (30)–(49), and [p. 549](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA549). He integrates over the momenta one at a time. His $\mu_1,\dots,\mu_n$ are coefficients of the squares, “moments of mobility”, and are not the measure (28.422). His count takes one of the two values of the eliminated momentum, which halves a constant and does not affect (49).

[^288-11]: Type D for [Maxwell, pp. 549–550](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA549). The canonical calculation is a modern proof with stated boundary hypotheses. The difficulty with spectra is stated in Maxwell's lecture of 1875 (§28.7) and in the review of 1877.

[^288-12]: Not a claim about the past, except for the last clause, which rests on the passages quoted above from Maxwell's pp. 548 and 554. The theorem and the equivalences in (28.427) are later mathematics. A stronger theorem gives convergence of $A_\Theta\varphi(z)$ for almost every $z$. It is not used here.

[^288-13]: Type D. [Maxwell, p. 570](https://books.google.com/books?id=Xf0IAAAAIAAJ&pg=PA570). The two products are recomputed here from his scaling by the square of the length.

[^288-14]: Type H. Date of death in the [*Deutsche Biographie*](https://www.deutsche-biographie.de/gnd11873220X.html) and in the notice of [*Nature* 21 (13 November 1879), p. 43](https://archive.org/details/paper-doi-10_1038_021043a0). Watson's credit to Boltzmann and Maxwell is on [p. 12](https://archive.org/details/treatiseonkineti00watsrich/page/n25/mode/1up) of his treatise. Boltzmann's citation is in his paper of October 1877, p. 405.
