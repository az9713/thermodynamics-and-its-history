## Chapter 27. Gibbs and the equilibrium of heterogeneous substances

**Years.** 1869, 1871, 1873–1878, 1882 and 1887–1892.

**Places.** New Haven, Cambridge, Belfast, Paris, Berlin and Leipzig.

**Persons.** Josiah Willard Gibbs (1839–1903), James Clerk Maxwell, François Massieu, Lord Rayleigh, Hermann von Helmholtz and Wilhelm Ostwald.[^270-1]

### The question

When two phases can exchange heat, volume and matter, what keeps either phase from growing at the expense of the other?

For one substance the previous chapter obtained a coexistence pressure by comparing two free energies. Gibbs drew the same kind of problem as a plane touching an energy surface. A plane that touches twice carries equal slopes and also a common height at the origin, so that matter can pass from one phase to the other without changing the total energy to first order. When a mixture contains several independent substances, each substance that the phases can exchange adds a test of its own. The same question later reaches a reaction, a mixture of gases and an electric cell.[^270-2]

### Results used from earlier chapters

| Result | Where | Used in |
|---|---|---|
| The relation between the slope of a coexistence line, the latent heat and the change of volume. | (17.62) and (17.64), §17.4 | §§27.2, 27.3 and 27.6 |
| The first and second laws for a homogeneous body, and entropy. | §§18.7 and 18.10 | §§27.1 and 27.4 |
| Local stability as distinct from coexistence of phases. | (26.122), §26.3 | §§27.2 and 27.4 |
| The van der Waals fluid. | §26.5 | §27.2 |
| The common tangent of a free-energy curve and the equal-area rule. | §26.7 | §§27.2, 27.3 and 27.6 |
| The conditions at a critical point. | (26.243), §26.5 | §27.2 |

The assumptions on equilibrium states, smooth branches and neglected surfaces are stated again where they are used.

### Results

| Result | Status | Section |
|---|---|---|
| $dU=T\,dS-p\,dV$ at fixed composition and amount; the four reciprocal relations; equal work and heat areas in a diagram. | Exact on smooth homogeneous states in independent state coordinates. | 27.1 |
| The least energy of all mixtures; a plane that lies nowhere above the surface gives the equilibrium mixtures; the critical point. | Exact for bulk phases with additive mass, volume, entropy and energy. A least value is reached if the set of states is closed and bounded. | 27.2 |
| Lines of equal pressure and of equal temperature appear on a solid model as the edge of light and shade. Two contacts of one plane need in addition equal intercepts. | A geometrical theorem for a smooth surface without thrown shadows. | 27.3 |
| Equal temperature, pressure and potentials for free exchange; the conditions for walls, absent components, reactions and new phases; second-order stability. | Necessary or sufficient as each theorem states, without surface energy. | 27.4 |
| $U=TS-pV+\sum_i\mu_im_i$, the potentials $F$, $H$, $G$, the Gibbs–Duhem and Gibbs–Helmholtz relations. | Exact for homogeneous bulk phases where the derivatives exist. | 27.5 |
| $n+2-r$ free variables for $n$ independent components and $r$ phases. | A local count under independence of the phase relations. | 27.6 |
| $\Delta S=-R\sum_in_i\log x_i$ for different ideal gases that mix at a common temperature and pressure. | Exact in the ideal model. The pair of selective walls is this book’s arrangement. | 27.7 |
| $E\,dq=-dF$ at fixed temperature and volume, $-dG$ at fixed temperature and pressure; the heat of a reversible cell from the slope of $E$ with temperature. | For a reversible cell. | 27.8 |

### Notation and units

| Symbol | Meaning | Use |
|---|---|---|
| $U,S,V$ | Energy, entropy and volume of a system | J, J/K and m³. Gibbs writes $\epsilon,\eta,v$. |
| $u,s,v,e$ | Energy, entropy and volume per unit mass or per unit volume; energy of a homogeneous state | J/kg, J/(kg K) and m³/kg per unit mass. §27.4 states where the quantities are per unit volume. A constructed example is dimensionless. |
| $T,p,t$ | Absolute temperature and pressure | K and Pa. Gibbs writes $t$ for the absolute temperature; Massieu’s centigrade $t$ is marked in §27.5. |
| $X,Y$ | A state given by its extensive or per-mass variables | Each section names the variables. |
| $f$ | Least energy of all mixtures with a given mean, from §27.2 | J/kg. It is not a free energy. |
| $F,G,H$ | Free energy $U-TS$, Gibbs energy $U-TS+pV$, enthalpy $U+pV$ | J. The names of 1869, 1876 and 1882 are given in §§27.5 and 27.8. In §27.1 the equation that Gibbs prints has $H$ for heat. |
| $Q,W$ | Heat and work | J. The direction is stated with each balance. |
| $m_i,n_i$ | Mass and amount of component $i$ | kg and mol. |
| $\mu_i$ | Chemical potential | J/kg with mass as the amount, as Gibbs has it; J/mol with moles. |
| $\mu_i^{\rm mol}$ | Potential per mole, $M_i\mu_i$ | J/mol. |
| $\nu_j$, $\xi$ | Coefficients of a reaction, positive for products; its extent | Pure numbers; mol, or a mass where §27.6 says so. |
| $N_{\rm s}$, $R_{\rm r}$ | Number of chemical species; number of independent reactions | $R$ alone is the gas constant. Gibbs’s $r$ on pp. 123–124 is a number of relations, on p. 152 the number of phases. |
| $M_i,M_j$ | Molar mass | kg/mol. Gibbs’s constants $M_i$ appear in quotations, with a note. |
| $n,r$ | Number of independent components; number of phases | Counts. In §27.7, $n$ is a total amount in moles. |
| $x,x_i$ | A fraction, a coordinate | Each section states which. In §27.7, $x_i$ is a mole fraction. |
| $R$ | Molar gas constant | J/(mol K). Gibbs’s determinants $R_k$ in §27.4 are another thing. |
| $\lambda,\alpha,\beta,\gamma$ | Fractions, factors and labels | Each section states which. |
| $d,\delta,\Delta$ | Differential, variation, finite change | |

## 27.1 New Haven, 1873. What an area of a diagram measures


<figure id="fig27-1" class="fig gallery">
<a href="img/gibbs-portrait.jpg"><img src="img/gibbs-portrait.jpg" alt="Josiah Willard Gibbs. Undated portrait with a facsimile signature. The photographer is unidentified. The imprint names Meisenbach Riffarth &amp; Co. and Wilhelm Engelmann. Courtesy of Science History Institute." width="2880" height="4201"></a>
<figcaption><strong>Fig. 27.1.</strong> Josiah Willard Gibbs. Undated portrait with a facsimile signature. The photographer is unidentified. The imprint names Meisenbach Riffarth &amp; Co. and Wilhelm Engelmann. Courtesy of Science History Institute. <a href="https://digital.sciencehistory.org/works/ywkj3wc">Science History Institute</a></figcaption>
</figure>
### Situation

On 13 July 1871 the Yale Corporation appointed “Mr. Josiah Willard Gibbs of New Haven” professor of mathematical physics. The historian Martin Klein reports that the official record of the appointment has the words “without salary”. The new chair had no endowment, and its duties lay in the small graduate department. Gibbs was 32 years old. As Klein notes, his first published research followed two years later.[^271-1]

He was born in New Haven on 11 February 1839, the fourth child and only son of Mary Anna Van Cleve Gibbs, daughter of Dr. John Van Cleve of Princeton, and of Josiah Willard Gibbs, professor of sacred literature at Yale from 1824 to 1861. The biographical sketch by Henry Bumstead prints words of George P. Fisher on the father:[^271-2]

> “One who should look simply at the writings of Mr. Gibbs, where we meet only with naked, laboriously classified, skeleton-like statements of scientific truth, might judge him to be devoid of zeal even in his favorite pursuit. But there was a deep fountain of feeling that did not appear in these curiously elaborated essays.”


<figure id="fig27-2" class="fig gallery">
<a href="img/yale-old-brick-row-1879.jpg"><img src="img/yale-old-brick-row-1879.jpg" alt="Yale College about 1879. The plain brick dormitory at the right is North College; behind it stand the Second Chapel and the rest of the Old Brick Row. A photograph from a history of the college printed in 1879." width="1900" height="1258"></a>
<figcaption><strong>Fig. 27.2.</strong> Yale College about 1879. The plain brick dormitory at the right is North College; behind it stand the Second Chapel and the rest of the Old Brick Row. A photograph from a history of the college printed in 1879. <a href="https://commons.wikimedia.org/wiki/File:North_College_at_Yale_College_c1879.jpg">Wikimedia Commons</a></figcaption>
</figure>
The son entered Yale College in 1854, won prizes in Latin and mathematics, and graduated in 1858. He received the doctorate in 1863. Klein reports that the subject was engineering, with the title of the dissertation as “On the Forms of the Teeth of Wheels in Spur Gearing”, while the Yale list of Gibbs's papers, which holds the bound manuscript, writes “Form”. For three years he was a tutor, two years in Latin and one in natural philosophy, the older name for physics. The same list has a United States patent for railroad car brakes, no. 53,971, and notes on a steam engine governor.[^271-3]

In 1866 he went to Europe with his sisters. Bumstead places them in Paris in the winter of 1866–67, in Berlin the following year, where Gibbs heard Magnus and other teachers, and in Heidelberg in 1868, where Kirchhoff and Helmholtz then worked. Klein, from the notebooks and Lynde Wheeler's biography, lists Helmholtz among the lecturers whom Gibbs heard, with Liouville, Kronecker, Magnus and Kirchhoff. Gibbs returned to New Haven in June 1869. For two years he had no regular position, and according to Klein he “taught French to engineering students for a term”. He lived on money inherited from his father, shared the family house with his sisters Anna and Julia and Julia's family according to Klein, and worked on an improved governor for Watt's steam engine. The Yale list calls the house the home of his sister Julia and her husband, Addison Van Name.[^271-4]

An offer from Bowdoin College in 1873, at $1800 a year with a chair of mathematics or of physics, did not move him. Yale offered a salary in 1880, when Gibbs was close to accepting a post at Johns Hopkins University; §27.8 gives the terms of that choice.[^271-5]


<figure id="fig27-3" class="fig gallery">
<a href="img/new-haven-view-1879.jpg"><img src="img/new-haven-view-1879.jpg" alt="New Haven in 1879, seen from above the harbor in a printed bird’s-eye view. The view is not drawn to scale. Enlarge it to find the Green and the college buildings beside it." width="1920" height="1482"></a>
<figcaption><strong>Fig. 27.3.</strong> New Haven in 1879, seen from above the harbor in a printed bird’s-eye view. The view is not drawn to scale. Enlarge it to find the Green and the college buildings beside it. <a href="https://www.loc.gov/item/75693153/">Library of Congress</a> <a href="https://commons.wikimedia.org/wiki/File:The_city_of_New_Haven,_Conn._1879._LOC_75693153.jpg">Wikimedia Commons</a></figcaption>
</figure>
Gibbs had been a member of the Connecticut Academy of Arts and Sciences since 1858. The Academy was a New Haven society that sent its *Transactions* in exchange to about 170 learned societies, and Gibbs also mailed copies of his papers to about 75 scientists. The Academy had about 100 members, as A. E. Verrill of its publication committee recalled in 1925; §27.4 tells how the cost of printing Gibbs's papers was met.[^271-6]

No document that was found says why Gibbs took up thermodynamics. Wheeler conjectured an interest that grew from engineering. Klein adds that Maxwell's *Theory of Heat* of 1871 and Andrews's discovery of the critical point may have drawn him. These are conjectures.[^271-7]

The paper that resulted is “Graphical Methods in the Thermodynamics of Fluids”. It appeared in the Academy's volume II. The printer dated a sheet at page 315 April 1873 and one at page 339 May 1873. Gibbs wrote to Ostwald in 1891 that his private copies had gone out six months before the part of the volume was published in December 1873. The paper opens so:[^271-8]

> “Although geometrical representations of propositions in the thermodynamics of fluids are in general use, and have done good service in disseminating clear notions in this science, yet they have by no means received the extension in respect to variety and generality of which they are capable.”

The diagram in general use had the volume on one axis and the pressure on the other. In it the area inside a closed path is the work of one cycle of an engine. Which other diagrams measure work and heat by areas, and what does an area mean in a diagram that does not?

### Work

<figure id="fig27-4" class="fig gallery">
<a href="img/gibbs-graphical-1873.jpg"><img src="img/gibbs-graphical-1873.jpg" alt="The first page of Gibbs’s first paper (1873, p. 309). Look at the list of quantities of state and at the separate letters for the work and heat of a change." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.4.</strong> The first page of Gibbs’s first paper (1873, p. 309). Look at the list of quantities of state and at the separate letters for the work and heat of a change. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=335">Internet Archive</a></figcaption>
</figure>

#### 1. Gibbs's elimination

Gibbs lists the volume $v$, pressure $p$, absolute temperature $t$, energy $\epsilon$ and entropy $\eta$ of a body in a given state, and then the work $W$ done by the body and the heat $H$ received by it in passing from one state to another. A footnote states what he assumes:[^271-9]

> “It is taken for granted that the body has a uniform temperature throughout, and that the pressure (or expansive force) has a uniform value both for all points in the body and for all directions. This, it will be observed, will exclude irreversible processes, but will not entirely exclude solids, although the condition of equal pressure in all directions renders the case very limited, in which they come within the scope of the discussion.”

He writes three relations with unit factors, sets the factors to one by the choice of units, and eliminates $dW$ and $dH$. In his letters (here $H$ is his heat received, not the enthalpy of later sections) the chain is[^271-10]

$$
\begin{aligned}
d\epsilon&=dH-dW,\\ dW&=p\,dv,\\ dH&=t\,d\eta,\\
d\epsilon&=t\,d\eta-p\,dv .
\end{aligned}\tag{27.1}
$$

The quantities $v,p,t,\epsilon,\eta$ are fixed by the state. Gibbs adds that the state of a fluid body “is capable of two independent variations”, so that three equations connect the five quantities, different for different substances. If $\epsilon$ is written as a function of $v$ and $\eta$, its two partial derivatives are $-p$ and $t$.[^271-10]

A footnote says that (b) and (c), the relations for $d\epsilon$ and $d\eta$, may be taken as definitions of these differentials, and that the existence of functions of the state with such differentials “may easily be deduced from the first and second laws of thermodynamics”.[^271-10]

**The gap.** The paper does not carry out that deduction, and it does not state what makes $\epsilon$ a differentiable function of the pair $(v,\eta)$, which the reading of $-p$ and $t$ as partial derivatives needs.

**Modern statement (this book's step).** In the letters of this book write $U,S,V,T$. Assume four things for a fixed amount of a substance of fixed composition.

1. The homogeneous equilibrium states form a set in which one pair $(S,V)$ gives one state, and $(S,V)$ ranges over an open region of the plane.
2. On that region $U(S,V)$ has continuous second derivatives.
3. Along a reversible path the work done by the body is $\delta W=p\,dV$ and the heat received is $\delta Q=T\,dS$, with $T>0$ (chapter 18).
4. Energy is conserved, $dU=\delta Q-\delta W$.

Then along each path in the region $dU=T\,dS-p\,dV$. Since $U$ is differentiable, also $dU=U_S\,dS+U_V\,dV$, where a subscript denotes a partial derivative. Paths can be chosen with $dV=0$, and others with $dS=0$. Comparison of the two forms on each family gives

$$
\begin{gathered}
dU=T\,dS-p\,dV,\\
T=\left(\frac{\partial U}{\partial S}\right)_V,\\
p=-\left(\frac{\partial U}{\partial V}\right)_S .
\end{gathered}\tag{27.2}
$$

The independence of the two variations is what turns the coefficients into partial derivatives. These are slopes of the surface $U(S,V)$: the temperature is its slope along the entropy, and the pressure is the negative of its slope along the volume.

#### 2. States have differentials, changes have heat and work

Equation (27.2) compares neighboring equilibrium states. The heat and the work belong to a change, and an irreversible change between the same two states has other values of them. Gibbs notes on p. 311 that $W$ and $H$ are not functions of the state but depend on the whole series of states passed through.[^271-11]

A counterexample of this book fixes the point. Let an ideal gas in a rigid, insulated vessel expand into an equal empty volume. No heat enters and no work is done on the outside, so $\Delta U=0$, and for an ideal gas the final temperature equals the initial one. The entropy still rises. In Gibbs's notation for a perfect gas, $pv=at$ and $\epsilon=ct$ with constants $a$ and $c$, the change in the letters of this book is

$$
\begin{gathered}
Q=0,\quad W=0,\quad \Delta U=0,\\
\Delta S=a\log 2=0.693\,a>0 .
\end{gathered}\tag{27.3}
$$

A reversible isothermal expansion joins the same two end states. Along it $\int T\,dS=\int p\,dV=aT\log 2$. The integrals of $T\,dS$ and $p\,dV$ belong to that reversible path. The free expansion has $Q=0$, not $aT\log2$, while the difference $\Delta S$, a function of the two states, is the same.

#### 3. The Carnot cell

Take two isotherms at $T$ and $T+\Delta T$ and two isentropes (lines of constant $S$) at $S$ and $S+\Delta S$, all inside the region. A reversible engine goes around the four-sided loop. On the hot isotherm it receives $(T+\Delta T)\Delta S$, on the cold one it receives $-T\Delta S$, and on the isentropes no heat. The energy returns to its initial value, so the work of the cycle equals the net heat,

$$W_{\rm cycle}=Q_{\rm cycle}=\Delta T\,\Delta S .\tag{27.4}$$


<figure id="fig27-5" class="fig drawn">
<a href="fig/cell-two-diagrams.svg"><img src="fig/cell-two-diagrams.svg" alt="Above, a curved four-sided loop ABCD in the volume and pressure plane. Below, the same loop as a rectangle in the entropy and temperature plane. Isotherms are solid and isentropes dashed. Both areas are 0.5." width="600" height="925"></a>
<figcaption><strong>Fig. 27.5.</strong> Modern reconstruction. One cycle of an ideal gas in scaled units (gas constant 1, heat capacity at constant volume 3/2), between T = 1 and 1.5 and between S = 0 and 1, drawn twice. The curved cell and the rectangle have the same area, 0.5. </figcaption>
</figure>
In the entropy–temperature diagram the cycle is a rectangle whose area is the work, for a finite $\Delta T$ and $\Delta S$ and for any substance that has the four legs. In the volume–pressure diagram the same cycle is a curved quadrilateral whose shape depends on the substance. Its area is again $W_{\rm cycle}$. Both diagrams measure work by area. Gibbs draws the rectangle on p. 319 and calls it a figure of extreme simplicity.[^271-12]


<figure id="fig27-6" class="fig gallery">
<a href="img/gibbs-ts-diagram.jpg"><img src="img/gibbs-ts-diagram.jpg" alt="Gibbs’s Figs. 3 and 4 (1873, p. 319). Entropy increases to the right and absolute temperature upward, on unnumbered scales. In Fig. 3 the circuit ABCD encloses the work of the cycle, and the larger area ABFE measures the heat received." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.6.</strong> Gibbs’s Figs. 3 and 4 (1873, p. 319). Entropy increases to the right and absolute temperature upward, on unnumbered scales. In Fig. 3 the circuit ABCD encloses the work of the cycle, and the larger area ABFE measures the heat received. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=345">Internet Archive</a></figcaption>
</figure>
#### 4. The factor between two areas

**Gibbs's argument.** Let each state be a point of a plane by any continuous rule, with rectangular coordinates $x,y$. A closed path (a circuit) then has an area. Gibbs shows that the work of a circuit is the sum of the works of the circuits into which it can be cut, since each inner edge is run twice in opposite senses. The same holds for the heat, and by (27.1) the two are equal for every circuit. He then cuts a small circuit by many lines of equal volume and equal pressure:[^271-13]

> “Now from the principle of continuity, as the whole figure is infinitely small, the ratio of the area of one of the small quadrilaterals into which the figure is divided to the work done in passing around it is approximately the same for all the different quadrilaterals.”


<figure id="fig27-7" class="fig gallery">
<a href="img/gibbs-fig1-circuit-1873.jpg"><img src="img/gibbs-fig1-circuit-1873.jpg" alt="Gibbs’s Fig. 1 (1873, p. 313). Lines of equal volume and lines of equal pressure cut the area of a circuit into small four-sided cells. Gibbs compares each cell with the work it stands for." width="934" height="1660"></a>
<figcaption><strong>Fig. 27.7.</strong> Gibbs’s Fig. 1 (1873, p. 313). Lines of equal volume and lines of equal pressure cut the area of a circuit into small four-sided cells. Gibbs compares each cell with the work it stands for. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=339">Internet Archive</a></figcaption>
</figure>
So the ratio of area to work has one value, $\gamma$, for a small circuit of any shape at a given place. He calls $\gamma$ “the scale on which work and heat are represented by areas”. A small circuit of area $\delta A$ does the work $\delta W=\delta H=\delta A/\gamma$, and for a finite circuit he sums these over the enclosed area. In a footnote he writes $1/\gamma$ through the coordinates, with the sign of an area fixed by $A=\int y\,dx$:[^271-14]

$$
\begin{aligned}
\frac1\gamma&=\frac{dv}{dx}\cdot\frac{dp}{dy}-\frac{dp}{dx}\cdot\frac{dv}{dy}\\
&=\frac{d\eta}{dx}\cdot\frac{dt}{dy}-\frac{dt}{dx}\cdot\frac{d\eta}{dy} .
\end{aligned}\tag{27.5}
$$

**The gap.** The argument covers the circuit by small quadrilaterals “approximately” and gives no bound on the error at the boundary or inside them.

**Modern proof (this book's step).** Let $\Gamma$ be an open region of the $(x,y)$ plane. Let $V,S$ have continuous second derivatives on $\Gamma$ and $p,T$ continuous first derivatives. Let $C$ be a simple closed curve, made of finitely many smooth pieces, whose interior $\Omega$ lies in $\Gamma$. Gibbs's sign convention $A=\oint y\,dx$ makes the area positive when $C$ is run clockwise, with $x$ to the right and $y$ upward. In that sense Green's theorem reads $\oint_C(M\,dx+N\,dy)=\iint_\Omega(\partial_yM-\partial_xN)\,dx\,dy$, the reverse of the usual counterclockwise form. The work is

$$
\begin{gathered}
W(C)=\oint_C p\,dV\\
=\oint_C\bigl(pV_x\,dx+pV_y\,dy\bigr).
\end{gathered}\tag{27.6}
$$

Apply the theorem with $M=pV_x$ and $N=pV_y$. The terms $p\,V_{xy}$ and $p\,V_{yx}$ cancel. The heat $\oint T\,dS$ is treated in the same way. Write $\partial(a,b)/\partial(x,y)=a_xb_y-a_yb_x$ for the Jacobian determinant of two functions. Then

$$
\begin{gathered}
W(C)=\iint_\Omega\frac{\partial(V,p)}{\partial(x,y)}\,dx\,dy,\\
Q(C)=\iint_\Omega\frac{\partial(S,T)}{\partial(x,y)}\,dx\,dy .
\end{gathered}\tag{27.7}
$$

Energy is a function of the state, so $W(C)=Q(C)$ for every circuit, in particular for every small circle in $\Gamma$. If the two continuous integrands differed at a point, their difference would keep one sign on a disk around it, and the integrals over that disk would differ. Hence, at every point,

$$
\begin{gathered}
\mathcal J(x,y)\equiv\frac{\partial(V,p)}{\partial(x,y)}\\
=\frac{\partial(S,T)}{\partial(x,y)},\\
W(C)=Q(C)=\iint_\Omega\mathcal J\,dx\,dy .
\end{gathered}\tag{27.8}
$$

This is (27.5): $\mathcal J=1/\gamma$. The proof replaces the covering by quadrilaterals with a theorem that has no remainder term.

Where $\mathcal J=0$, the scale $\gamma$ has no finite value: a region of the page on which $\mathcal J$ vanishes carries circuits of positive area and zero work. Where $\mathcal J<0$, a clockwise circuit does negative work. Where $\mathcal J$ changes sign, a large circuit can enclose area and do zero work because the two parts cancel.

**An example of this book.** Take $X=V$ and $Y=p^2$ with $p>0$, a nonlinear axis, in units in which the numbers are pure. Then $p=\sqrt Y$ and $\mathcal J=1/(2\sqrt Y)$. The rectangle $3\le X\le5$, $4\le Y\le9$ has page area $10$, while its work is

$$
\begin{gathered}
W=\int_3^5 dX\int_4^9\frac{dY}{2\sqrt Y}\\
=(5-3)(3-2)=2 .
\end{gathered}\tag{27.9}
$$

A rectangle of the same page area between $Y=16$ and $Y=21$ carries $2(\sqrt{21}-4)=1.17$. With $X=-V$ instead, the determinant changes sign, and a clockwise circuit on the page does the work $-2$ on the rectangle $-5\le X\le-3$.

#### 5. When is the scale constant?

**Theorem (this book's step).** Under the premises of the proof under heading 4, let $\kappa\ne0$ be a constant. Every circuit in $\Gamma$ does the work $\kappa$ times its oriented area if and only if $\mathcal J=\kappa$ on $\Gamma$.

**Proof.** If $\mathcal J=\kappa$, (27.8) gives $W=\kappa A$. Conversely, suppose $\mathcal J\ne\kappa$ at some point. By continuity $\mathcal J-\kappa$ keeps one sign on a disk about that point, and the circle that bounds the disk has $W-\kappa A\ne0$.

The volume–pressure diagram has $\mathcal J=1$. So does the entropy–temperature diagram, $x=S$, $y=T$, by (27.8). Gibbs states that there are many more:[^271-15]

> “There is an obvious advantage in the use of diagrams of constant scale, in which the work and heat are represented simply by areas. Such diagrams may of course be produced by an infinity of different methods, as there is no limit to the ways of deforming a plane figure without altering the magnitude of its elements.”

He names two as especially important, the ordinary one and the entropy–temperature one. This book writes a third: take any function $f$ with a continuous derivative and shear the ordinary diagram,

$$
\begin{gathered}
x=V,\quad y=p+f(V):\\
V_x=1,\ V_y=0,\ p_y=1,\\
\mathcal J=1 .
\end{gathered}\tag{27.10}
$$

**This book's step: a triple state.** Take a substance that has a triple state. In a diagram of constant scale the triple states cannot fill a region of the page with positive area. In the triple state, solid, liquid and gas are present at one temperature and one pressure, and the volume and the entropy vary with the amounts of the three. Suppose that in some diagram the points of a region of positive area all stand for triple states. On any circuit in that region $p$ is constant, so $\oint p\,dV=0$. Hence $\mathcal J=0$ there, against $\mathcal J=\kappa\ne0$. In the volume–pressure diagram the states of the triple region with one volume fall on one point. Bumstead makes the same remark about diagrams of constant scale, and about water with its maximum of density.[^271-16]

**The volume–entropy diagram.** Put $x=V$, $y=S$. The determinant $\partial(V,p)/\partial(V,S)$ is $p_S$ at fixed $V$, so by (27.2)

$$\mathcal J=\left(\frac{\partial p}{\partial S}\right)_V=-\frac{\partial^2U}{\partial V\,\partial S}.\tag{27.11}$$

This is the case of Gibbs's footnote with $d^2\epsilon/dv\,d\eta$. For his perfect gas the fundamental equation is $\log\epsilon=\eta/c-(a/c)\log v$. Differentiation gives

$$
\begin{gathered}
U=V^{-a/c}e^{S/c},\qquad p=\frac{a\,U}{c\,V},\\
\mathcal J=\frac pc .
\end{gathered}\tag{27.12}
$$

The scale varies with the pressure. With $a=1$ and $c=3/2$ (a monatomic gas in units with $R=1$ and one mole), the unit square $1\le V\le2$, $0\le S\le1$ carries the work $0.351$, and the unit square $2\le V\le3$, $0\le S\le1$ carries $0.141$. Both have page area $1$.

Gibbs gives this diagram most of his attention all the same. It “presents certain characteristics which entitle it to a somewhat detailed consideration, and for some purposes give it substantial advantages over any other method”. In Bumstead's account the chief reason is that volume and entropy are proportional to the quantity of substance, and pressure and temperature are not, so that coexisting states are shown with clarity.[^271-17]

#### 6. Four ways to keep a variable fixed

Four functions of the state, the energy and three sums built from it, have each a natural pair of variables:

$$
\begin{gathered}
U,\qquad H=U+pV,\\
F=U-TS,\\
G=U-TS+pV .
\end{gathered}\tag{27.13}
$$

The letters and names $H$ (enthalpy), $F$ (Helmholtz energy) and $G$ (Gibbs energy) are later than the paper of 1873. The product rule with (27.2) gives

$$
\begin{aligned}
dU&=T\,dS-p\,dV,\\ dH&=T\,dS+V\,dp,\\
dF&=-S\,dT-p\,dV,\\ dG&=-S\,dT+V\,dp .
\end{aligned}\tag{27.14}
$$

**Premise.** Each pair must be a set of coordinates for the states. Sufficient for this near a state is, for $(S,V)$, the premise already made; for $(T,V)$, $U_{SS}\ne0$; for $(S,p)$, $U_{VV}\ne0$; for $(T,p)$, $U_{SS}U_{VV}-U_{SV}^2\ne0$. The inverse function theorem then makes the new variables and the old ones differentiable functions of each other, and each of the four functions has continuous second derivatives in its pair, because its first derivatives are the coefficients in (27.14).

The mixed second derivatives of each function are equal. Taken one by one,

$$
\begin{aligned}
&U:\quad\frac{\partial}{\partial V}U_S=\frac{\partial}{\partial S}U_V\\
&\quad\Rightarrow\left(\frac{\partial T}{\partial V}\right)_S=-\left(\frac{\partial p}{\partial S}\right)_V,\\
&H:\quad\frac{\partial}{\partial p}H_S=\frac{\partial}{\partial S}H_p\\
&\quad\Rightarrow\left(\frac{\partial T}{\partial p}\right)_S=\left(\frac{\partial V}{\partial S}\right)_p,\\
&F:\quad\frac{\partial}{\partial V}F_T=\frac{\partial}{\partial T}F_V\\
&\quad\Rightarrow\left(\frac{\partial S}{\partial V}\right)_T=\left(\frac{\partial p}{\partial T}\right)_V,\\
&G:\quad\frac{\partial}{\partial p}G_T=\frac{\partial}{\partial T}G_p\\
&\quad\Rightarrow\left(\frac{\partial S}{\partial p}\right)_T=-\left(\frac{\partial V}{\partial T}\right)_p .
\end{aligned}\tag{27.15}
$$

In the second line $H_S=T$ and $H_p=V$. In the third $F_T=-S$ and $F_V=-p$, and in the fourth $G_T=-S$ and $G_p=V$. The pair $(T,p)$ fails on a range of states in which two phases coexist, since there $p$ is fixed by $T$ while the volume varies.

#### 7. One statement in four forms

Choose in (27.8) the coordinates $x,y$ to be any of the four pairs of heading 6. Where $\partial(V,p)/\partial(x,y)\ne0$, the chain rule for determinants turns (27.8) into a statement with no reference to the page:

$$\frac{\partial(T,S)}{\partial(p,V)}=1 .\tag{27.16}$$

The order matters: $\partial(S,T)/\partial(V,p)$ and $\partial(T,S)/\partial(p,V)$ are equal, since each is obtained from the other by exchanging both rows and both columns. Each of the four relations of (27.15) is (27.8) read in one pair of coordinates:

$$
\begin{aligned}
&(x,y)=(S,V):\\
&\quad\frac{\partial(S,T)}{\partial(S,V)}=T_V,\\
&\quad\frac{\partial(V,p)}{\partial(S,V)}=-p_S,\\
&(x,y)=(S,p):\\
&\quad\frac{\partial(S,T)}{\partial(S,p)}=T_p,\\
&\quad\frac{\partial(V,p)}{\partial(S,p)}=V_S,\\
&(x,y)=(T,V):\\
&\quad\frac{\partial(S,T)}{\partial(T,V)}=-S_V,\\
&\quad\frac{\partial(V,p)}{\partial(T,V)}=-p_T,\\
&(x,y)=(T,p):\\
&\quad\frac{\partial(S,T)}{\partial(T,p)}=-S_p,\\
&\quad\frac{\partial(V,p)}{\partial(T,p)}=V_T .
\end{aligned}\tag{27.17}
$$

Setting the two sides equal in each line gives the four relations.


<figure id="fig27-8" class="fig gallery">
<a href="img/maxwell-fig24-1871.jpg"><img src="img/maxwell-fig24-1871.jpg" alt="Maxwell’s Fig. 24 (Theory of Heat, 1871, p. 164). Look at the small slanted cell ABCD between two isothermal and two adiabatic lines, and at the rectangles through A that have the same area." width="1100" height="1691"></a>
<figcaption><strong>Fig. 27.8.</strong> Maxwell’s Fig. 24 (Theory of Heat, 1871, p. 164). Look at the small slanted cell ABCD between two isothermal and two adiabatic lines, and at the rectangles through A that have the same area. <a href="https://commons.wikimedia.org/wiki/File:J._Clerk_Maxwell._Theory_of_Heat_(1871).pdf">Wikimedia Commons</a></figcaption>
</figure>
**Maxwell's figure.** In 1871 Maxwell had reached the same four relations by plane geometry. In the pressure–volume diagram, volume to the right and pressure upward, he draws isothermals $T_1$ and $T_2$ one degree apart and adiabatics (lines with no heat exchange) $\phi_1$ and $\phi_2$, chosen so that the heat taken in on an isothermal between them has the numerical value $T$. In the letters of this book both steps, $\Delta T$ and $\Delta S$, equal $1$. The small cell $ABCD$ has $A,D$ on $T_1$, $B,C$ on $T_2$, $A,B$ on $\phi_1$ and $C,D$ on $\phi_2$. Maxwell treats it as a parallelogram and, as he had shown before, its area is $1$.[^271-18]

He then draws a horizontal and a vertical line through $A$. The horizontal meets $T_2$ at $K$ and $\phi_2$ at $L$; the vertical meets $T_2$ at $M$ and $\phi_2$ at $N$. Four further points complete four rectangles: $k$ and $l$ on the vertical through $A$, level with $D$ and with $B$, and $m$ and $n$ on the horizontal through $A$, above or below $D$ and $B$. Parallelograms on one base and between the same parallels have equal areas. Two such moves turn $ABCD$ into each rectangle:

1. Keep the side $AD$ and slide $BC$ along $T_2$ until it starts at $K$. Then keep $AK$ and slide the opposite side to the level of $D$. The result is the rectangle $AK\cdot Ak$.
2. Keep $AB$ and slide $CD$ along $\phi_2$ until it starts at $L$. Then keep $AL$ and slide the opposite side to the level of $B$: $AL\cdot Al$.
3. Keep $AD$ and slide $BC$ along $T_2$ until it starts at $M$. Then keep $AM$ and slide the opposite side to the vertical through $D$: $AM\cdot Am$.
4. Keep $AB$ and slide $CD$ along $\phi_2$ until it starts at $N$. Then keep $AN$ and slide the opposite side to the vertical through $B$: $AN\cdot An$.

Hence

$$
\begin{gathered}
AK\cdot Ak=AL\cdot Al=AM\cdot Am\\
=AN\cdot An=1 .
\end{gathered}\tag{27.18}
$$

Maxwell reads each length as a measured change. Because the heat step is $T$, a change “when heat $T$ is added” is a change per unit of $S$. The words rise and fall in the two middle columns follow the directions of his figure.

| Product | First length | Second length | Relation in (27.15) |
|---|---|---|---|
| $AK\cdot Ak$ | volume per degree at fixed $p$: $(\partial V/\partial T)_p$ | fall of $p$ per unit $S$ at fixed $T$: $-(\partial p/\partial S)_T$ | line $G$ |
| $AL\cdot Al$ | volume per unit $S$ at fixed $p$: $(\partial V/\partial S)_p$ | rise of $p$ per degree without heat: $(\partial p/\partial T)_S$ | line $H$ |
| $AM\cdot Am$ | $p$ per degree at fixed $V$: $(\partial p/\partial T)_V$ | volume per unit $S$ at fixed $T$: $(\partial V/\partial S)_T$ | line $F$ |
| $AN\cdot An$ | $p$ per unit $S$ at fixed $V$: $(\partial p/\partial S)_V$ | fall of $V$ per degree without heat: $-(\partial V/\partial T)_S$ | line $U$ |

The limit that the construction uses is this: as the two intervals shrink, the four curved sides become their tangents, and the relative errors of the area and of the eight lengths go to zero. Maxwell's words “If the lines are drawn close enough to each other” stand for that limit, and he does not estimate the error. The modern proof of (27.15) needs no cell. Maxwell adds:[^271-19]

> “These four relations are not independent of each other, so as to rank as separate truths. Any one might be deduced from any other.”

Lines (27.16) and (27.17) are a proof of that remark wherever the two pairs are coordinates: each relation is the single identity written in another pair.

### Consequence

The axes of Gibbs's second paper depend on what the word entropy denotes. Maxwell's book of 1871 took up Tait's proposal and gave “the name of Entropy to the part which can be converted into mechanical work”. Gibbs's first paper uses entropy “in accordance with the original suggestion of Clausius”. In his second paper of 1873 he writes that Maxwell “uses the word entropy as synonymous with available energy, with the erroneous statement that Clausius uses the word to denote the part of the energy which is not available”. Clausius's entropy is energy divided by temperature, so the slope of the energy against it is a temperature. An available energy is an energy, and a surface drawn with it would have had other slopes.[^271-20]

The limit of the results of this section is that of a homogeneous body of fixed amount and composition, in equilibrium states joined by reversible changes. The volume, the entropy and the energy of bodies put side by side add, when surfaces between them are neglected. Pressure and temperature do not add: two equal bodies at one temperature make a body at that temperature, not at twice it. Gibbs's letter of 1891 puts the publication of the Academy's part with both papers in December 1873.[^271-8] The second paper puts the three additive quantities on three axes. Temperature and pressure are there the slopes of a surface. Under what condition can one plane touch that surface at two distant points?

## 27.2 New Haven, December 1873. The plane that touches twice

### Situation

The printed sheets that carry Gibbs's second paper of 1873 are signed “Dec., 1873”. He wrote in 1891 that the half-volume of the Connecticut Academy's *Transactions* that holds both papers was published in that month. By the dates on the sheets, the second paper follows the first by about seven months. The first paper had drawn thermodynamic states on plane diagrams. The second takes three quantities that add when the parts of a body are put together, volume, entropy and energy, and makes them the three axes of a space:[^272-1]

> “Now the relation between the volume, entropy, and energy may be represented by a surface, most simply if the rectangular co-ordinates of the various points of the surface are made equal to the volume, entropy, and energy of the body in its various states. It may be interesting to examine the properties of such a surface, which we will call the thermodynamic surface of the body for which it is formed.”[^272-1]

A footnote to this passage names another surface. James Thomson had proposed one with volume, pressure and temperature as coordinates, the surface whose isotherms appear in §26.3. Gibbs states what separates the two choices: “For, while the former relation is entirely determined by the latter, and can be derived from it by differentiation, the latter relation is by no means determined by the former.” Here the former relation is the one among volume, pressure and temperature. On Gibbs's surface pressure and temperature are not coordinates. With $v$ drawn to the right, the entropy $\eta$ forward and the energy $\epsilon$ upward, they are the two slopes of the tangent plane.[^272-2]

That raises the question of this section. A liquid and its vapor can stay in contact at one temperature and one pressure, while they differ in volume, entropy and energy per unit mass. They are two points of the surface with parallel tangent planes. Which pairs of points can exist together, and which state of a body with given total volume and entropy has the least energy?

### Work

Throughout, one substance has unit mass. Its homogeneous states are points $(X,e)$, where $X=(s,v)$ holds entropy and volume per unit mass and $e$ is the energy per unit mass. Let $\mathsf A$ be the set of these points. It may consist of several sheets, for example one for a solid and one for fluids. For a smooth sheet write $e=u(s,v)$, with $u_s=T>0$ and $u_v=-p$, as in §27.1. The letters $u,s,v$ stand for Gibbs's $\epsilon,\eta,v$.

#### 1. A mixture is a center of gravity

**Premises of the model.** Suppose that the parts of a body are at rest, that their volumes, entropies and energies add, and that the surfaces between them contribute nothing to these three sums. Gibbs states the last premise: “the magnitude and form of the bounding and dividing surfaces are left out of account”, so that the results are in general strictly valid only where their influence may be neglected.[^272-3]

A *mixture* is then a finite list of homogeneous states $(X_k,e_k)$ with mass fractions $\lambda_k\ge0$ and $\sum_k\lambda_k=1$. Its mean coordinates and energy are

$$X=\sum_k\lambda_kX_k,\qquad e=\sum_k\lambda_ke_k .\tag{27.61}$$

Gibbs reads this as mechanics. For two states, the point that represents the body “will be at the center of gravity of masses proportioned to the masses of the parts of the body in the two different states and placed at the points of the primitive surface which represent these two states”. He calls the sheet of homogeneous states the *primitive surface*. The center of gravity of two points lies on the chord that joins them. For three states it lies in the triangle that has them as corners.[^272-4]

#### 2. Two states in contact

**Gibbs's argument.** Two states that can stay in contact have one pressure and one temperature. Along the chord that joins them these two quantities are constant, so “a single plane can be tangent to the derived surface throughout this line and at each end of the line tangent to the primitive surface”. The *derived surface* is the set of points that stand for mixtures. In a footnote he turns the common plane into equations. The two tangent planes must be parallel, and they must “cut the axis of ε at the same point”:[^272-5]

$$
\begin{gathered}
p'=p'',\qquad t'=t'',\\
\epsilon'-t'\eta'+p'v'\\
{}=\epsilon''-t''\eta''+p''v'' .
\end{gathered}\tag{27.62}
$$

The accents mark the two states, and Gibbs's $t$ is the absolute temperature. For three states in contact he writes the same three quantities equal across all three. Equal temperature and pressure make the two tangent planes parallel. They are two of the three conditions; planes that are “parallel but not identical”, as Gibbs puts it on a later page, fail the third.

**The gap** is that the argument starts from two states known to coexist and reads off a plane. It does not derive the three conditions from a principle of least energy. Gibbs announces the converse for a later page.

**Modern derivation (this book's step).** Premises: the two states are interior points of smooth sheets $u_1,u_2$, both fractions $1-x$ and $x$ are positive, and the body's energy is stationary at fixed totals $(s,v)$. Introduce multipliers $T_0$ for the entropy and $-p_0$ for the volume. The expression whose variations vanish is

$$
\begin{aligned}
L={}&(1-x)u_1(s_1,v_1)\\ &+xu_2(s_2,v_2)\\
&-T_0\,[(1-x)s_1+xs_2-s]\\
&+p_0\,[(1-x)v_1+xv_2-v].
\end{aligned}\tag{27.63}
$$

The derivative in $s_1$ is $(1-x)(u_{1,s}-T_0)$ and that in $s_2$ is $x(u_{2,s}-T_0)$. Both weights are positive, so $u_{1,s}=u_{2,s}=T_0$. The derivatives in $v_1$ and $v_2$ give in the same way $u_{1,v}=u_{2,v}=-p_0$. The derivative in $x$ gives the third condition,

$$
\begin{gathered}
u_1-T_0s_1+p_0v_1\\
=u_2-T_0s_2+p_0v_2 .
\end{gathered}\tag{27.64}
$$

The left side is the height at which the tangent plane at the first state meets the energy axis. So (27.64) is Gibbs's third equation. If one fraction is zero, the division by it is not allowed, and an inequality for the appearance of the absent state takes the place of the equation. Section 27.4 treats that case.

**The slope of the coexistence line.** Gibbs lets the temperature vary and conceives the plane as “rolling upon the primitive surface, while tangent to it in two points”. From a turn of the plane through a small angle about the line joining the contacts he reads, with $r$ the heat of vaporization,[^272-6]

$$\frac{dp}{dt}=\frac{\eta''-\eta'}{v''-v'}=\frac{r}{t\,(v''-v')} .\tag{27.65}$$

This is the relation of Clapeyron and Clausius, which chapter 17 gave in Clausius's form (17.64), with his factor $A$ that converts work into units of heat. Gibbs obtains it as geometry. The premise that his drawing leaves unspoken is that the two contacts move differentiably along the family and that $v''\ne v'$. With that premise the proof takes two lines. Call the common intercept $c=u_i-Ts_i+pv_i$. Since $du_i=T\,ds_i-p\,dv_i$ on each sheet, $dc=-s_i\,dT+v_i\,dp$. Write this for $i=1$ and $i=2$ and subtract: $(s_2-s_1)\,dT=(v_2-v_1)\,dp$.

#### 3. The least energy of all mixtures

A plane that touches twice can still pass above other states. The question of what a body does at given totals needs a comparison with every mixture.

**Gibbs's version.** For one substance he builds the set of mixtures by geometry: the plane triangle of three states in contact, the ruled surfaces swept by the rolling plane, and the parts of the primitive surface where no mixture lies lower. Together they make one sheet, which he describes on p. 398. **The gap:** he asserts the form of this sheet. He does not prove that no mixture of any number of states lies below it, or that a least value is reached. The modern treatment, this book's step here and in part 4, starts from the mixtures.[^272-8]

**Definition (modern).** Let $C$ be the set of mean coordinates $X$ that mixtures can have. It is the convex hull of the coordinates of the homogeneous states. For $X$ in $C$ put

$$
\begin{gathered}
f(X)=\inf\Big\{\sum_k\lambda_ke_k:\ \\
\sum_k\lambda_kX_k=X\Big\},
\end{gathered}\tag{27.66}
$$

the infimum over all mixtures with that mean. It is an *infimum*, the greatest lower bound: whether some mixture has exactly this energy is a separate question. Here $f$ is not the free energy that §26.7 wrote with the same letter.

**Theorem (modern; lower convex envelope).** Premises: $X$ lies in a space of any finite number $d$ of dimensions, $\mathsf A$ is any set of homogeneous states, and some affine function $\ell_0(X)=a+b\cdot X$ lies nowhere above them, $e\ge\ell_0(X)$. Then $f$ is finite on $C$, lies nowhere above a homogeneous state, is convex, and is the greatest convex function on $C$ with that property.

1. A mixture's energy is at least $\sum_k\lambda_k\ell_0(X_k)=\ell_0(X)$. So $f\ge\ell_0$. Each $X$ in $C$ has at least one mixture, so $f(X)$ is finite.
2. A single state is a mixture, so $f(X)\le e$ for each $(X,e)$ in $\mathsf A$.
3. Take $X_0,X_1$ in $C$, a number $\theta$ between 0 and 1, and $\varepsilon>0$. Choose at each $X_j$ a mixture with energy at most $f(X_j)+\varepsilon$. Take the states of the first with their fractions multiplied by $1-\theta$, together with those of the second multiplied by $\theta$. This is a mixture with mean $(1-\theta)X_0+\theta X_1$. Hence $f$ at that mean is at most $(1-\theta)f(X_0)+\theta f(X_1)+\varepsilon$. Let $\varepsilon\to0$. So $f$ is convex.
4. Let $g$ be convex on $C$ with $g(X)\le e$ on $\mathsf A$. For each mixture with mean $X$, convexity gives $g(X)\le\sum_k\lambda_kg(X_k)\le\sum_k\lambda_ke_k$. Take the infimum on the right. So $g\le f$. ∎

**The entropy form.** One may instead fix the energy and volume and ask for the greatest entropy. Take the states as points $(u,v,s)$ and suppose that an affine function of $(u,v)$ lies nowhere below $s$. Then the supremum $\sigma(U,V)$ of the mixtures' entropy at mean energy $U$ and volume $V$ is the least concave function lying nowhere below the states. The proof is the theorem applied to $-s$.

**When do the two tests agree?** Gibbs writes that, “as $t$ is necessarily positive”, the lower sheet in energy has one value of $\eta$ for given $v$ and $\epsilon$. The gap: a positive temperature on each sheet of homogeneous states does not make $f$ increase with $s$. Take, at one volume, a sheet with $u=10+s$ for $0\le s\le1$ and another with $u=s-2$ for $2\le s\le3$. Both have $T=1$, yet the least energy is at most 0 at $s=2$ and equals 10 at $s=0$. A premise on the envelope is needed.[^272-7]

**Theorem (this book's step).** Premise: $f$ is strictly increasing in $s$ along each line of constant $v$ in $C$, which is how $T>0$ reads for the envelope. Define

$$
\begin{gathered}
\sigma_f(U,V)=\sup\{S:\ (S,V)\in C,\ \\
f(S,V)\le U\}.
\end{gathered}\tag{27.67}
$$

Where it is finite, $\sigma_f$ is concave, and $\sigma_f(f(S,V),V)=S$. For concavity take two points $(U_0,V_0)$ and $(U_1,V_1)$ and any $S_0,S_1$ admitted by (27.67) at them. The weighted mean $(S_\theta,V_\theta)$ lies in $C$, and convexity gives $f(S_\theta,V_\theta)\le U_\theta$. So $\sigma_f(U_\theta,V_\theta)\ge S_\theta$. Taking the suprema over $S_0$ and $S_1$ gives concavity. For the second claim, $S$ is admitted at $U=f(S,V)$, and a larger $S$ would have a larger $f$. ∎

So the graph of $f$, read with entropy as the height, is the graph of a concave function. A mixture of least energy at given $(S,V)$ is also one of greatest entropy at given $(U,V)$, with $U=f(S,V)$: a mixture with more entropy at that $U$ and $V$ would contradict the strict increase. Section 27.4 compares the energy and entropy criteria for systems with several substances.

#### 4. How many states, and is the least value reached?

**Lemma (modern).** In two variables $(s,v)$, each mixture of more than three states can be replaced by a mixture of at most three of them with the same mean and no larger energy.

*Proof.* Let $m\ge4$ states carry positive fractions. The $m$ vectors $(X_k,1)$ lie in three dimensions, so they are linearly dependent: there are numbers $c_k$, not all zero, with

$$\sum_kc_kX_k=0,\qquad\sum_kc_k=0 .\tag{27.68}$$

Change the sign of all $c_k$ if necessary so that $\sum_kc_ke_k\ge0$. Replace $\lambda_k$ by $\lambda_k-\tau c_k$. By (27.68) the mean and the sum of the fractions stay, and the energy falls by $\tau\sum_kc_ke_k\ge0$. Since the $c_k$ sum to zero and are not all zero, some are positive. Raise $\tau$ from zero to the smallest ratio $\lambda_k/c_k$ among those with $c_k>0$. All fractions stay nonnegative and one becomes zero. Repeat until three states remain. ∎

In $d$ variables the same argument leaves at most $d+1$ states. The lemma has two consequences. First, if a mixture has the least energy, then a mixture of at most three states has it. This gives a number that *suffices*. It does not say that four states can never coexist: four states whose points $(s,v,u)$ lie in one supporting plane can all be present, and three of the states in that plane already give the same mean and energy.

Second, it yields a condition for attainment.

**Theorem (modern).** Premise: the set $\mathsf A$ is closed and bounded. A sufficient case is a finite number of sheets, each a continuous $u$ on a closed and bounded set of $(s,v)$. Then at each $X$ in $C$ some mixture of at most three states has the energy $f(X)$.

*Proof.* By the lemma, $f(X)$ is the infimum over mixtures of three states, counting repeated states and zero fractions. The data $(\lambda_1,\lambda_2,\lambda_3)$ and the three states with $\sum\lambda_kX_k=X$ form a set that is closed, bounded and not empty. The energy $\sum\lambda_ke_k$ is a continuous function on it, and therefore takes its least value. ∎

**An example without attainment.** The premise cannot simply be dropped. Let $s$ and $v$ be scaled, dimensionless numbers, take the plane $\ell=20s-10v+7$, and define on $1<v<13/4$, so that $v=1$ is left out,

$$
\begin{gathered}
u=\ell+\Big[s-2-\frac v2\Big]^2\\
{}+(v-1)(v-2)^2(v-3)^2 .
\end{gathered}\tag{27.69}
$$

Both terms added to $\ell$ are zero or positive, so $u\ge\ell$, with equality at $v=2$ and $v=3$ on the line $s=2+v/2$. Seek the least energy at $v=3/2$, $s=11/4$. Mix a state at $v=1+\varepsilon$, with fraction $1/[2(1-\varepsilon)]$, and the state at $v=2$, both on that line. The mean is right, and the energy exceeds $\ell$ by

$$\frac{\varepsilon(1-\varepsilon)(2-\varepsilon)^2}{2}\ \longrightarrow\ 0\quad(\varepsilon\to0).$$

So $f=\ell$ there. But an energy equal to $\ell$ requires every state in the mixture to sit at $v=2$ or $v=3$, and no such mixture has the mean volume $3/2$. The infimum is approached and not attained. A gas may occupy an unbounded range of volumes, so the theorem does not cover it without a separate argument.

#### 5. A supporting plane, in both directions

**Sufficient.** Suppose that an affine function $\ell(X)=c+T_0s-p_0v$ lies nowhere above the homogeneous states. Weighting the inequality $e_k\ge\ell(X_k)$ by mass fractions gives, for each mixture with mean $X$,

$$\sum_k\lambda_ke_k\ \ge\ \ell(X) .\tag{27.70}$$

Hence a mixture whose states all lie *in* the plane has the least energy for its mean. This is a comparison with the whole surface. Two tangent planes that merely coincide give (27.64); they give (27.70) only if the rest of the surface lies above.

**Converse (this book's step).** Premises: the lower bound of the envelope theorem; the mean $X$ lies in the interior of $C$; and some mixture with fractions $\lambda_k>0$ has the energy $f(X)$. Then there is an affine $\ell$ such that

$$
\begin{gathered}
\ell\le f\ \text{on }C,\qquad \ell(X_k)=e_k\ \\
\text{ for each state of the mixture}.
\end{gathered}\tag{27.71}
$$

The proof is written for the two variables $(s,v)$; in $d$ variables it holds with a cube and its $2^d$ corners in place of the square.

*Proof.* (i) $f$ is continuous at $X$. Take a square with center $X$ inside $C$, and let $M$ be the largest value of $f$ at its four corners. By convexity $f\le M$ on the square. Let $Y=X+th$ with $X+h$ on the boundary of the square and $0\le t\le1$. Convexity gives $f(Y)\le f(X)+t\,[M-f(X)]$. Since $X=[Y+t(X-h)]/(1+t)$, it also gives $(1+t)f(X)\le f(Y)+tM$, that is $f(Y)\ge f(X)-t\,[M-f(X)]$.

(ii) Let $E$ be the set of points $(Y,g)$ with $Y$ in $C$ and $g\ge f(Y)$. It is convex. Put $P=(X,f(X))$ and $P_n=(X,f(X)-1/n)$. By (i), $P_n$ is not in the closure of $E$. Let $Q_n$ be the point of the closure nearest to $P_n$, and $N_n$ the unit vector from $Q_n$ toward $P_n$. For each $W$ in $E$ the segment from $Q_n$ to $W$ stays in the closure. Its points are no nearer to $P_n$ than $Q_n$ is, so $N_n\cdot(W-Q_n)\le0$. Also $|Q_n-P|\le2/n$. A subsequence of the unit vectors $N_n$ has a limit $N=(\alpha,\gamma)$, and $N\cdot(W-P)\le0$ on $E$.

(iii) Taking $W=(X,f(X)+1)$ gives $\gamma\le0$. If $\gamma=0$, then $\alpha\cdot(Y-X)\le0$ for all $Y$ near the interior point $X$, so $\alpha=0$, which is impossible for a unit vector. So $\gamma<0$: the plane is not vertical. With $\beta=-\alpha/\gamma$ we get $f(Y)\ge f(X)+\beta\cdot(Y-X)$. Call the right side $\ell(Y)$.

(iv) Now $\sum_k\lambda_k[e_k-\ell(X_k)]=f(X)-\ell(X)=0$. Each bracket is zero or positive, because $e_k\ge f(X_k)\ge\ell(X_k)$. Hence each is zero. ∎

**Gibbs's three equations follow.** If a state $X_k$ is an interior point of a differentiable sheet, then $u-\ell$ has a minimum there, so $\nabla u(X_k)=\beta$. All such states of the mixture share $T=\beta_s$, $p=-\beta_v$ and the intercept of $\ell$. The interior premise on $X$ is used in (iii). At an edge of $C$ the supporting plane can be vertical, as at the rim of the lower half of a sphere.

For two states of a minimal mixture, (27.70) and (27.71) show that $f$ equals $\ell$ along the whole chord. For three it equals $\ell$ on the whole triangle. Gibbs's derived surface, plane triangles and ruled pieces joined to parts of the primitive surface, is the graph of $f$. He describes the finished sheet as one “which is everywhere concave upward except where it is plane”, and names it the *surface of dissipated energy*.[^272-8]

#### 6. Stability, and the test near a point

**Gibbs's argument.** He puts the body in a very large medium of constant pressure $P$ and temperature $T$, separated from it by a yielding envelope that conducts heat poorly. He writes down four relations between the initial state, with one accent, and the final one, with two: the medium's energy change, integrated at constant $P$ and $T$; the summed energy of body and medium, which “may become less, but cannot become greater”; their summed entropy, which may increase but cannot diminish; and their summed volume, which stays the same. Added together they give[^272-9]

$$\epsilon''-T\eta''+Pv''\ \le\ \epsilon'-T\eta'+Pv' .\tag{27.72}$$

Each side is the vertical distance of a point from the fixed plane of slopes $T$ and $-P$ through the origin. That distance does not increase. So, taking the plane tangent at the body's state: “if the form of the surface be such that it falls above the tangent plane except at the single point of contact, the equilibrium is necessarily stable”; if part of the surface falls below, it is unstable; if the surface meets the plane at more points without crossing it, the equilibrium is neutral.[^272-9] **The gap:** the inequality limits the changes that can occur. It does not show that a change does occur, or that the body reaches the lowest distance. Section 27.5 states the inequality at fixed $T$ and $p$ in modern form. In this section, a state $X$ of a sheet is *stable* if $u(X)=f(X)$, a statement about energies of mixtures and not about rates.

Gibbs then separates two ranges of the test. A surface can curve upward in both principal directions at a point and still fall below the tangent plane somewhere else. Then the equilibrium, “although unstable in regard to *discontinuous* changes of state is stable in regard to *continuous* changes”. His example is liquid water heated above its boiling point at the given pressure.[^272-10]

**The test near a point.** Premise: $u$ has continuous second derivatives near an interior state $X$ of a sheet. Let $\Lambda_u$ be the matrix of these derivatives. Since $u_s=T$ and $u_v=-p$,

$$
\begin{aligned}
\Lambda_u&=\begin{pmatrix}u_{ss}&u_{sv}\\u_{sv}&u_{vv}\end{pmatrix}\\
&=\begin{pmatrix}(\partial T/\partial s)_v&(\partial T/\partial v)_s\\
-(\partial p/\partial s)_v&-(\partial p/\partial v)_s\end{pmatrix}.
\end{aligned}\tag{27.73}
$$

The two off-diagonal entries are equal by the first reciprocal relation of §27.1. By Taylor's theorem the height of the surface above its tangent plane at $X+h$ is $\tfrac12h^{\mathsf T}\Lambda_uh$ plus a remainder that is small compared with $|h|^2$.

**Theorem.** The form $h^{\mathsf T}\Lambda_uh$ is positive for every $h\ne0$ if and only if

$$
\begin{gathered}
u_{ss}>0\quad\text{and}\quad \\
\det\Lambda_u=u_{ss}u_{vv}-u_{sv}^2>0 .
\end{gathered}\tag{27.74}
$$

*Proof.* For $u_{ss}\ne0$ and $h=(x,y)$, completing the square gives $h^{\mathsf T}\Lambda_uh=u_{ss}(x+u_{sv}y/u_{ss})^2+(\det\Lambda_u/u_{ss})\,y^2$. So (27.74) is sufficient. Conversely, a positive form takes the positive value $u_{ss}$ at $h=(1,0)$, and at $h=(-u_{sv}/u_{ss},1)$ the value $\det\Lambda_u/u_{ss}$. ∎

If (27.74) holds, the surface lies above its tangent plane at every other point of some neighborhood. If $h^{\mathsf T}\Lambda_uh<0$ for one direction, then the mean of $u(X+th)$ and $u(X-th)$ is below $u(X)$ for small $t>0$: two neighboring states in equal masses beat the single state, and $f(X)<u(X)$. If $\det\Lambda_u=0$ and no direction is negative, the second derivatives do not decide. With $x,y$ the two offsets, the heights $x^2+y^4$, $x^2-y^4$ and $x^2+y^3$ above a tangent plane have the same $\Lambda_u$ and give a minimum in the first case and not in the other two.

**Heat capacities.** Under (27.74) and $T>0$, let $c_v$ and $c_p$ be the heat capacities per unit mass at fixed volume and pressure. Since $(\partial T/\partial s)_v=u_{ss}$, we have $c_v=T(\partial s/\partial T)_v=T/u_{ss}$. At fixed pressure $u_{sv}\,ds+u_{vv}\,dv=0$, where $u_{vv}>0$ follows from (27.74). Then $dT=u_{ss}\,ds+u_{sv}\,dv=(\det\Lambda_u/u_{vv})\,ds$. Hence

$$
\begin{gathered}
c_v=\frac{T}{u_{ss}}>0,\qquad c_p=\frac{Tu_{vv}}{\det\Lambda_u},\\
c_p-c_v=\frac{T\,u_{sv}^2}{u_{ss}\det\Lambda_u}\ge0 .
\end{gathered}\tag{27.75}
$$

Equality holds when $u_{sv}=0$.

**Fixed temperature.** Suppose only $u_{ss}>0$. Then $u_s(s,v)=T$ can be solved near the state for $s=s(T,v)$. Put $a(T,v)=u(s(T,v),v)-Ts(T,v)$. Differentiation at fixed $T$ cancels the terms in $(\partial s/\partial v)_T$ and gives $a_v=u_v=-p$. A second differentiation gives

$$
\begin{gathered}
a_{vv}=-\Big(\frac{\partial p}{\partial v}\Big)_T\\
=u_{vv}-\frac{u_{sv}^2}{u_{ss}}=\frac{\det\Lambda_u}{u_{ss}} .
\end{gathered}\tag{27.76}
$$

So (27.74) says that $c_v>0$ and that pressure falls when volume grows at fixed temperature. The second is the test (26.122) of §26.3.

#### 7. A surface with two contacts, computed

**A constructed example.** In scaled, dimensionless numbers let $q(v)=(v-1)^2(v-3)^2$, $y=s-2-v/2$, and

$$
\begin{gathered}
u=20s-10v+7+y^2+q(v),\\
\tfrac12\le v\le\tfrac72,\quad |y|\le1 .
\end{gathered}\tag{27.77}
$$

No material was fitted. The temperature $u_s=20+2y$ lies between 18 and 22, and the set is closed and bounded, so the least energy is attained. It can be written down. Let $q^{**}(v)$ be zero for $1\le v\le3$ and equal to $q(v)$ outside. Then

$$f=20s-10v+7+y^2+q^{**}(v).\tag{27.78}$$

To check this, note that the change from $(s,v)$ to $(y,v)$ is affine and keeps convexity; $y^2$ is convex; and $q^{**}$ has a continuous derivative that does not decrease, since $q'(1)=q'(3)=0$ and $q''=12(v-2)^2-4>0$ for $|v-2|\ge1$. So the right side of (27.78) is convex and nowhere above $u$. It is also reached: for $1\le v\le3$, the states at volumes 1 and 3 with the same $y$, in fractions $(3-v)/2$ and $(v-1)/2$, have the right means. By the envelope theorem it is $f$.

**The rolling plane.** For each $y$ the states at $v=1$ and $v=3$ are a pair of contacts, with $(s,v)=(5/2+y,1)$ and $(7/2+y,3)$. Both have

$$
\begin{gathered}
T=20+2y,\qquad p=10+y,\\
\Delta s=1,\qquad \Delta v=2 .
\end{gathered}
$$

As $y$ runs from $-1$ to 1 the plane rolls on two curves, and the flat part of the graph of $f$ is swept by the tie lines. The coexistence line is $p=T/2$. Its slope $1/2$ equals $\Delta s/\Delta v$, as (27.65) demands. The heat taken up in passing from the first contact to the second is $T\,\Delta s=20+2y$.


<figure id="fig27-9" class="fig drawn">
<a href="fig/supporting-plane.svg"><img src="fig/supporting-plane.svg" alt="Energy against volume along the line s = 2 + v/2. The curve of homogeneous states rises from 47 at v = 1 to 48 at v = 2 and falls back to 47 at v = 3. A dashed level line at 47 joins the two contacts. A point at v = 5/4 lies above this line." width="600" height="700"></a>
<figcaption><strong>Fig. 27.9.</strong> Modern reconstruction. The surface (27.77) cut along s = 2 + v/2, where the supporting plane has the constant value 47. The homogeneous state at (s, v) = (21/8, 5/4) has the energy 47 + 49/256. A mixture with weight 7/8 on (5/2, 1) and 1/8 on (7/2, 3) has the same entropy and volume and the energy 47. </figcaption>
</figure>
**A midpoint.** At $(s,v)=(3,2)$, where $y=0$, the homogeneous state has $u=48$. Equal masses of the two contacts have the same total entropy and volume and the energy $f=47$.

**Two tests, two answers.** The second derivatives are $u_{ss}=2$, $u_{sv}=-1$, $u_{vv}=1/2+q''(v)$, so $\det\Lambda_u=2q''(v)$. At $v=1,2,3$ it equals $16,-8,16$. The local test fails for $|v-2|<1/\sqrt3$. Between each contact volume and that range lies a band where the local test passes and the state is still not stable. Take $(s,v)=(21/8,5/4)$, where $y=0$. Here $q''=11/4$ and $\det\Lambda_u=11/2>0$. Yet a mixture of the contacts at $y=0$ with fraction $1/8$ in the state at $v=3$ has the same totals and lower energy by $q(5/4)=49/256$. Its pressure is 10, against $139/16$ for the single state.

**The isotherm.** At $T=20$, the least value of $u-20s$ at fixed $v$ is at $y=0$, so

$$
\begin{gathered}
a(20,v)=-10v+7+q(v),\\
p(20,v)=10-q'(v).
\end{gathered}\tag{27.79}
$$

The integral of $p-10$ from $v=1$ to $v=3$ is $-[q(3)-q(1)]=0$. These are the equal areas of §26.7, here with contacts that are known from the supporting plane, with no path imagined through unstable states.[^272-11]


<figure id="fig27-10" class="fig gallery">
<a href="img/gibbs-triple-projection.jpg"><img src="img/gibbs-triple-projection.jpg" alt="Gibbs’s Fig. 2 (1873, p. 394). S, L and V are the solid, liquid and vapor contacts of one tangent plane, projected on the plane of volume and entropy. The triangle between them holds the mixtures of the three." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.10.</strong> Gibbs’s Fig. 2 (1873, p. 394). S, L and V are the solid, liquid and vapor contacts of one tangent plane, projected on the plane of volume and entropy. The triangle between them holds the mixtures of the three. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=420">Internet Archive</a></figcaption>
</figure>
#### 8. Where the two contacts meet

Gibbs rolls the double tangent plane further. In the figure of his paper “the two points of contact approach one another and finally fall together”, which he connects with the experiments of Andrews. “The point where the two points of contact fall together is the *critical point*.” Two curves meet there. The *limit of absolute stability* is the line of contacts: beyond it, within, a mixture has less energy. The *limit of essential instability* separates the states that pass the local test from those that fail it. In the example above they are the lines $v=1,3$ and $v=2\mp1/\sqrt3$. Between two contacts, Gibbs argues, a surface without a gap must have a region of states unstable even to continuous changes, and he notes that James Thomson had obtained the same result with his own surface.[^272-12]

**Gibbs's argument** uses the lines of curvature of the surface. Where one of them touches the limit of essential instability without crossing it, the surface does not cut its tangent plane, and it has “a contact of the third order with it in the section of least curvature”. From this he writes, for the critical point, $(dp/dv)_t=0$ and $(d^2p/dv^2)_t=0$, and the like equations with $\eta$ for $v$ and with $t$ along constant pressure. He concludes that the elasticity vanishes, that the reciprocal of the specific heat at constant pressure vanishes, and that “the critical point is stable”.[^272-13]

**The gap:** he takes the surface to be smooth at the critical point and draws the lines of curvature through it.

**Modern proof (this book's step).** Premises: $u$ has continuous third derivatives on an open set $W$. There are pairs of distinct states $X_n',X_n''$, each pair with one plane $\ell_n$ tangent at both, meaning equal values and equal gradients; the chords lie in $W$; and both ends tend to one point $X^*$ of $W$.

**Theorem.** There is a unit direction $\omega$ with

$$\Lambda_u\omega=0,\qquad \partial_\omega^3u=0\qquad\text{at }X^* .\tag{27.80}$$

*Proof.* Let $h_n=|X_n''-X_n'|$ and $\omega_n=(X_n''-X_n')/h_n$. A subsequence of the $\omega_n$ tends to a unit vector $\omega$. The gradient is the same at both ends, so $0=\int_0^{h_n}\Lambda_u(X_n'+t\omega_n)\,\omega_n\,dt$. Divide by $h_n$ and let $n\to\infty$: $\Lambda_u\omega=0$ at $X^*$. Next put $\varphi_n(t)=u(X_n'+t\omega_n)-\ell_n(X_n'+t\omega_n)$. It has a double zero at $t=0$ and at $t=h_n$. Rolle's theorem gives a point $c$ between them with $\varphi_n'(c)=0$. So $\varphi_n'$ has three zeros, $0,c,h_n$; hence $\varphi_n''$ has two and $\varphi_n'''$ at least one. The plane does not contribute to third derivatives. So $\partial_{\omega_n}^3u$ vanishes at some point of the chord, and by continuity $\partial_\omega^3u=0$ at $X^*$. ∎

**Gibbs's conditions.** Add the premise $u_{ss}>0$ at $X^*$. From $\Lambda_u\omega=0$, $\omega$ is proportional to $(-u_{sv}/u_{ss},1)$, and $\det\Lambda_u=0$. The first component is $(\partial s/\partial v)_T$, so $\omega$ points along the isotherm $s=\varsigma(v)$. Differentiate $u_s(\varsigma,v)=T$ twice:

$$
\begin{gathered}
u_{ss}\varsigma'+u_{sv}=0,\\
u_{sss}\varsigma'^2+2u_{ssv}\varsigma'+u_{svv}\\
{}+u_{ss}\varsigma''=0 .
\end{gathered}
$$

Now differentiate $a_{vv}=u_{vv}+u_{sv}\varsigma'$ along the isotherm and add $\varsigma'$ times the second equation. The terms in $\varsigma''$ carry the factor $u_{ss}\varsigma'+u_{sv}=0$, and what remains is

$$
\begin{gathered}
a_{vvv}=u_{vvv}+3u_{svv}\varsigma'\\
{}+3u_{ssv}\varsigma'^2+u_{sss}\varsigma'^3 .
\end{gathered}\tag{27.81}
$$

This is the third derivative of $u$ in the direction $(\varsigma',1)$. With (27.76), (27.80) therefore says that at the critical point

$$\Big(\frac{\partial p}{\partial v}\Big)_T=0,\qquad
\Big(\frac{\partial^2p}{\partial v^2}\Big)_T=0 .\tag{27.82}$$

If $u_{sv}\ne0$, Gibbs's equations with $\eta$ in place of $v$ follow from (27.82) by the chain rule. Then also $u_{vv}=u_{sv}^2/u_{ss}>0$, so the argument of (27.81) can be run with $s$ and $v$ exchanged, along constant pressure in place of constant temperature; this gives his equations for $t$. Moreover, by (27.75) $c_p=Tu_{vv}/\det\Lambda_u$ grows without bound as states with $\det\Lambda_u>0$ approach $X^*$, if $T>0$ there, while $c_v=T/u_{ss}$ stays finite. That is Gibbs's vanishing reciprocal. The theorem gives necessary conditions. It does not show that the critical state is stable, which depends on higher derivatives.

**A check.** For the van der Waals fluid of §26.5, in units of the critical values and with $c_v=3/2$ in the unit $p_cv_c/T_c$ (the direction and the table do not depend on this value), the surface is $u=c_v\exp\{[s-\tfrac83\log(3v-1)]/c_v\}-3/v$. At $v=1$, $T=1$ it has $u_{ss}=2/3$ and $u_{sv}=-8/3$, so $\omega$ is proportional to $(4,1)$, and the third derivative in that direction is zero. The contacts approach this direction:

| $T/T_c$ | $v_l/v_c$ | $v_g/v_c$ | $\Delta s/\Delta v$ |
|---|---|---|---|
| 0.99 | 0.83091 | 1.24295 | 3.9043 |
| 0.999 | 0.94018 | 1.06704 | 3.9904 |
| 0.9999 | 0.98035 | 1.02037 | 3.9990 |

The numbers are this book's, computed for the model. The limit 4 is the direction $(4,1)$ and, by (27.65), the slope of the coexistence line at its end. The conditions (27.82) are those that gave (26.243).


<figure id="fig27-11" class="fig gallery">
<a href="img/gibbs-surface-fig3.jpg"><img src="img/gibbs-surface-fig3.jpg" alt="Gibbs’s Fig. 3 in his second paper of 1873 (p. 402). Energy increases upward and entropy to the right, with no numbers on the scales. AB measures the available energy and AC the capacity for entropy. The footnote discusses the meaning that Maxwell gave to the word entropy." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.11.</strong> Gibbs’s Fig. 3 in his second paper of 1873 (p. 402). Energy increases upward and entropy to the right, with no numbers on the scales. AB measures the available energy and AC the capacity for entropy. The footnote discusses the meaning that Maxwell gave to the word entropy. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=428">Internet Archive</a></figcaption>
</figure>
#### 9. What the distance to the surface measures

Gibbs asks what the greatest mechanical work is that a body in a given state can give “without increasing its total volume or allowing heat to pass to or from external bodies, except such as at the close of the processes are left in their initial condition. This has been called the *available energy* of the body.” The initial state need not be one of equilibrium. Its parts may differ in temperature or be in motion. Its total volume, entropy and energy, kinetic energy included, fix one point $A=(S_A,V_A,U_A)$. He then asks a second question: with no work done, how much can the entropy of the body be increased? “This might be called the *capacity for entropy* of the body in the given state.” In his figure the first is the length $AB$ from the point down to the surface of dissipated energy, parallel to the energy axis, and the second the length $AC$ to that surface, parallel to the entropy axis.[^272-14]

Gibbs's condition, no increase of the total volume, admits a decrease. The proof below takes the narrower case of a fixed volume; admitting smaller volumes would need the further premise that $f$ does not increase with $v$, which is $p\ge0$.

**Modern proof (this book's step).** Premises for the work bound: the body is in a rigid case; no heat passes in from outside or out; the final state is a mixture of homogeneous states at rest; $f$ increases with $s$; and the second law gives $S_{\rm final}\ge S_A$. The work delivered is $W=U_A-U_{\rm final}$, and $U_{\rm final}\ge f(S_{\rm final},V_A)\ge f(S_A,V_A)$. Hence

$$W\ \le\ U_A-f(S_A,V_A)=AB .\tag{27.83}$$

The bound is reached if a reversible process leads to a mixture of least energy at $(S_A,V_A)$. Gibbs states this as an assumption about the initial state. For the second question, no work and no heat give $U_{\rm final}=U_A$, so $f(S_{\rm final},V_A)\le U_A$, and by (27.67)

$$
\begin{gathered}
S_{\rm final}-S_A\\
{}\ \le\ \sigma_f(U_A,V_A)-S_A=AC .
\end{gathered}\tag{27.84}
$$

If the states of this volume reach entropies larger than $S_A$, both lengths vanish together. Where $f$ is differentiable in $s$ and takes the value $U_A$ at $S_A+AC$, they are tied by the temperatures of the surface at $B$ and $C$. Indeed $AB=f(S_A+AC,V_A)-f(S_A,V_A)$, and convexity places this difference between the two tangent estimates:

$$T_B\ \le\ \frac{AB}{AC}\ \le\ T_C .\tag{27.85}$$

On (27.77), the homogeneous state at $(3,2)$ with $U_A=48$ has available energy $48-47=1$. Its capacity for entropy solves $47+20z+z^2=48$, so $z=\sqrt{101}-10\approx0.04988$. The ratio 20.05 lies between $T_B=20$ and $T_C=20+2z\approx20.10$.

If the body is instead surrounded by a medium at $T_0$ and $p_0$, and body and medium together keep their volume and receive no heat, the same accounting applies to both. The medium gains the energy $T_0\,\Delta S_{\rm m}-p_0\,\Delta V_{\rm m}$, with $\Delta V_{\rm m}=-\Delta V$ and $\Delta S_{\rm m}\ge-\Delta S$. Therefore $W=-\Delta U-\Delta U_{\rm m}\le-\Delta U+T_0\,\Delta S-p_0\,\Delta V$. If $c$ is the greatest lower bound of $u-T_0s+p_0v$ over the homogeneous states,

$$W\ \le\ U_A-T_0S_A+p_0V_A-c .\tag{27.86}$$

This is the distance from $A$, parallel to the energy axis, to the plane of the medium that supports the surface, which is Gibbs's statement.

### Consequence

The surface turns three questions into measurements of one figure. Coexistence is a plane that touches at two or three points. Stability is the position of the whole surface relative to that plane. The work still to be had from a body is a vertical distance. The limits are those of the premises: interfaces neglected, one substance, a pressure equal in all directions, and, for the existence of a minimizing mixture, a closed and bounded set of states.[^272-15]

The footnote with the three equations draws a conclusion for the laboratory. The values of $\epsilon$ and $\eta$ cannot be read like those of $v$, $p$ and $t$; their differences come from measurements along a process, and that process need not be the evaporation itself:[^272-16]

> “For we know by the experiments of Dr. Andrews (Phil. Trans., vol. 159, p. 575), that carbonic acid may be carried from any of the states which we usually call liquid to any of those which we usually call gas, without losing its homogeneity.”[^272-16]

Measurements along such a path, Gibbs says, would foretell whether a liquid and a gas of equal pressure and temperature, brought together, would evaporate, condense or stay as they are, although we had not seen them coexist. Andrews's work stands in the first paper of 1873 as well, in a footnote on the critical point. Martin Klein has proposed that the discovery of the critical point drew Gibbs to the subject. He puts it as his own judgment, “It seems to me”, and cites no letter for it.[^272-17]

A last terminological footnote compares the capacity for entropy with the uses of the word *entropy*. If Clausius had chosen the opposite sign, Gibbs writes, that capacity “would naturally be called *available entropy*”, on the analogy of available energy. §27.1 tells how Tait and Maxwell had used the word.[^272-18]

A surface for one substance, with three contacts at the corners of a triangle and two curves that close at a critical point, can be drawn. It can also be built. In a letter of November 1874 James Clerk Maxwell told Andrews that he had just finished a clay model of such a surface.[^272-19] How does one find on a solid model the states of equal temperature and of equal pressure, and what can the model not show?

## 27.3 Cambridge, 1874–1876. A surface in grazing light

### Situation

In November 1874, by the dating of the editors of Andrews’s papers, Maxwell told Thomas Andrews in a letter that he had made a solid model. The extract ends:

> I have just finished a clay model of a fancy surface, showing the solid, liquid, and gaseous states, and the continuity of liquid and gaseous states.
>
> I am afraid that even CO₂ would not make a very compact model if worked truly to scale. But the data as to specific heat in the liquid and solid states are wanting as yet, and also the latent heat of fusion and evaporation.[^273-1]

The paragraph about the clay does not name Gibbs. A letter of the year before does. On 1 December 1873 Maxwell told Peter Guthrie Tait that Gibbs had led him to give up an error about entropy that he had taken from Tait’s own book:

> It is only lately under the conduct of Professor Willard Gibbs that I have been led to recant an error which I had imbibed from your θΔcs, namely that the entropy of Clausius is *unavailable energy*, while that of T′ is *available energy*. The entropy of Clausius is neither one nor the other. It is only Rankine’s Thermodynamic Function….[^273-2]

The sign θΔcs is Maxwell’s contraction for Tait’s *Thermodynamics*, whose first edition had proposed the word entropy for the available energy. §27.1 meets that use in Maxwell’s own book of 1871. The letter’s other sign, T′, is kept as printed. The letter names no paper of Gibbs.

Maxwell was then Professor of Experimental Physics at Cambridge. Gibbs’s second paper of 1873 had described a surface whose three coordinates are the volume, entropy and energy of a given quantity of one substance, and had drawn its features in plane figures. What can a solid on a table show that a plane figure cannot, and which numbers does one need in order to shape it?[^273-3]


<figure id="fig27-12" class="fig gallery">
<a href="img/maxwell-andrews-clay-1874.jpg"><img src="img/maxwell-andrews-clay-1874.jpg" alt="Maxwell tells Andrews about the clay model and the heat data for carbon dioxide that were missing (memoir in Andrews’s papers, 1889, p. lv). The editors place the letter in November 1874 on the page before. A separate extract of 1876 follows." width="1411" height="2402"></a>
<figcaption><strong>Fig. 27.12.</strong> Maxwell tells Andrews about the clay model and the heat data for carbon dioxide that were missing (memoir in Andrews’s papers, 1889, p. lv). The editors place the letter in November 1874 on the page before. A separate extract of 1876 follows. <a href="https://archive.org/download/cu31924012212019/page/n64/mode/1up">Internet Archive</a></figcaption>
</figure>
### Work

#### 1. Turning the energy axis over

In the fourth edition of his *Theory of Heat*, of 1875, Maxwell introduced the surface with Gibbs’s name and cited the Connecticut volume. He measured the volume toward the east, the entropy toward the north, and the energy *downward*.[^273-3]

Let $u,s,v$ be the energy, entropy and volume per unit mass. Let $z$ point upward, with equal unit factors on the three axes for the moment, so that $z=-u$. A plane $u=Ts-pv+g$ with the slopes of temperature $T$ and pressure $p$ has the intercept $g=u-Ts+pv$. In the drawing it is the plane $z=z_{\rm tan}$, and

$$
\begin{gathered}
z_{\rm tan}=-Ts+pv-g,\\
u\ge Ts-pv+g\ \Longleftrightarrow\ z\le z_{\rm tan}.
\end{gathered}\tag{27.121}
$$

The test of support of §27.2 therefore turns over with the axis. A plane that lies below the energy surface in the usual plot lies above Maxwell’s model. A mixture that has less energy than the homogeneous state of the same $s$ and $v$ sits *higher* on the table.

Maxwell also gave a construction for reading both slopes at once. Draw the normal to the tangent plane through the origin, and let it cut the horizontal plane at unit height. The point of intersection has the pressure as its westward coordinate and the temperature as its northward coordinate. In the present letters, with the coordinates in the order $(v,s,z)$, the tangent plane of (27.121) has the upward normal

$$\mathbf n=(-p,\;T,\;1).\tag{27.122}$$

Two points of the model whose normals are parallel have the same pressure and the same temperature. Their tangent planes may still be two different planes.[^273-4]

#### 2. Which numbers does the surface need?

A surface is a set of points $(v,s,u)$. Pressure, volume and temperature are what a compression tube gives, as in Andrews’s isotherms of chapter 26. Two of the three coordinates, $s$ and $u$, are not read on any instrument.

**Exact on a smooth homogeneous branch; this book’s step.** Take $T$ and $v$ as variables, and write $c_v$ for the specific heat at constant volume. The reciprocal relation $(\partial s/\partial v)_T=(\partial p/\partial T)_v$ of §27.1 and the differential $du=T\,ds-p\,dv$ give

$$
\begin{gathered}
ds=\frac{c_v}{T}\,dT+\left(\frac{\partial p}{\partial T}\right)_{v}dv,\\
du=c_v\,dT\\
{}+\left[T\left(\frac{\partial p}{\partial T}\right)_{v}-p\right]dv.
\end{gathered}\tag{27.123}
$$

So one needs $p(v,T)$ over the whole region, and $c_v$ along one line of changing temperature in it. The constants of integration shift the surface and do not change its shape; Maxwell remarked that the position of the plane of zero energy is arbitrary. Where two states cannot be joined through homogeneous states, as in the passage from solid to fluid in this model, a further number is needed: the jump $\Delta s=L/T$ with the latent heat $L$. The jump of energy then follows from $\Delta u=T\Delta s-p\Delta v$. For a coexistence line that has been measured, together with both volumes, Clapeyron’s relation of chapter 17 gives $L=T\,\Delta v\,dp/dT$.

Maxwell’s list of what was missing for carbon dioxide in November 1874 has the specific heats of liquid and solid and the latent heats of fusion and of evaporation. In his book of the next year he said of the three sheets that join two states that the liquid–gas sheet had been thoroughly explored, and that the two sheets which reach the solid had been investigated experimentally only a short distance from the place where all three states meet.[^273-1][^273-5]

A letter to Andrews of 15 July 1875 states the consequence. It is known here through a quotation in a modern book, taken from an edition of Maxwell’s letters:

> [Regarding] Prof. J. Willard Gibbs’s […] graphical methods in thermodynamics[:] […] I made several attempts to model the surface, which he suggests, in which the three coordinates are volume, entropy and energy. The numerical data about entropy can only be obtained by integration from data which are for most bodies very insufficient, and besides it would require a very unwieldy model to get all the features, say of CO₂, well represented, so I made no attempt at accuracy, but modelled a fictitious substance […].[^273-6]

The surface is therefore a model of a chosen substance, shaped by hand, and not a plot of measurements. No measured quantity can be read from it, and it has no experimental uncertainty. What it can show is the arrangement of the states: which sheets exist, where one plane touches twice or three times, and how the lines of equal temperature and pressure run.

#### 3. Light that only touches

Maxwell’s rule for the lines of equal pressure takes two sentences:

> If we wish to trace out on a model of the surface a series of lines of equal pressure, we have only to place it in the sunshine and to turn it so that the sun’s rays are parallel to the plane of volume and energy, and make an angle with the line of volume whose tangent is proportional to the pressure. Then, if we trace on the surface the boundary of light and shadow, the pressure at all points of this line will be the same.[^273-7]

For the temperature the rays are to be parallel to the plane of entropy and energy, and the angle with the line of entropy gives the temperature. The book gives the rule without a condition on the surface and without speaking of shadows thrown by one part of the model onto another.

**Exact for a smooth patch with no thrown shadow; this book’s step.** Let $\mathbf d$ be the direction from the model toward the sun, the same for all points. Suppose the model has a continuously varying normal $\mathbf n$ near a point $P$, and no other part of the model stands between that neighborhood and the sun. A patch is lit where $\mathbf d\cdot\mathbf n>0$ and dark where $\mathbf d\cdot\mathbf n<0$. If $P$ lies on the boundary of light and shadow, points of both kinds come arbitrarily close to it. By continuity $\mathbf d\cdot\mathbf n=0$ at $P$: the ray grazes the surface. With $\mathbf d=(d_v,d_s,d_z)$ and the normal (27.122),

$$d_z=p\,d_v-T\,d_s.\tag{27.124}$$

The converse needs more. Where $\mathbf d\cdot\mathbf n$ reaches zero and does not change sign, no boundary appears. For the two special directions (27.124) gives the two families:

$$\begin{aligned}
d_s=0,\ d_v\ne0:&\qquad p=\frac{d_z}{d_v};\\
d_v=0,\ d_s\ne0:&\qquad T=-\frac{d_z}{d_s}.
\end{aligned}\tag{27.125}$$

One position of the sun and model thus selects one value of one slope. All points where the boundary runs have that value, on whatever sheet of the surface they lie.

A pressure of so many pascals has no angle until the scales of the model are fixed. Let one unit of $v$, $s$ and $u$ occupy the lengths $\kappa_v$, $\kappa_s$ and $\kappa_u$ on the model, so that the three model coordinates are $\kappa_v v$, $\kappa_s s$ and $-\kappa_u u$. The slopes of the tangent plane in lengths are $\kappa_up/\kappa_v$ toward the east and $-\kappa_uT/\kappa_s$ toward the north. The angles that the rays must make with the two lines are $\alpha_p$ and $\alpha_T$, with

$$
\begin{gathered}
\tan\alpha_p=\frac{\kappa_u}{\kappa_v}\,p,\\
\tan\alpha_T=\frac{\kappa_u}{\kappa_s}\,T.
\end{gathered}\tag{27.126}
$$

Both right sides are pure numbers. The angle depends on the sun and on how the model is held. If the sun stands at the elevation $\beta$ above the horizon on the large-volume side, a positive pressure is traced by lowering the large-volume end of the model through $\alpha_p-\beta$. With the sun on the horizon the tilt is $\alpha_p$ itself. For temperature, with the sun on the small-entropy side at the same elevation, the large-entropy end is *raised* through $\alpha_T-\beta$. The two signs differ because $u$ falls with volume and rises with entropy. A negative result means a tilt the other way.

**Constructed example.** Take the constructed surface (27.77) of §27.2, in scaled units,

$$
\begin{gathered}
u(s,v)=20s-10v+7\\
{}+\left(s-2-\frac v2\right)^2\\
{}+(v-1)^2(v-3)^2,
\end{gathered}\tag{27.127}
$$

and let $\kappa_v=\kappa_s=1\ {\rm cm}$ and $\kappa_u=0.05\ {\rm cm}$ per unit. Its two contacts have $p=10$ and $T=20$. The rays must make $\alpha_p=26.57^\circ$ with the volume line and $\alpha_T=45^\circ$ with the entropy line.

Differentiation gives $T=20+2(s-2-v/2)$ and $p=10+(s-2-v/2)-4(v-1)(v-2)(v-3)$. The line $T=20$ is therefore $s=2+v/2$, and the line $p=10$ is $s=2+v/2+4(v-1)(v-2)(v-3)$. The two lines cross three times, at $v=1,2,3$. All three states have the same temperature and pressure. Their intercepts $g=u-Ts+pv$ are $7,8,7$. The first and third lie on one tangent plane; the middle one lies on a parallel plane, one unit of energy away. Light finds equal slopes. It does not find a common plane.


<figure id="fig27-13" class="fig drawn">
<a href="fig/grazing-ray.svg"><img src="fig/grazing-ray.svg" alt="Two views of a curved profile of the model. Above, the model is level and two parallel rays fall at 26.57 degrees; the lower ray touches the profile at one point, with shadow on one side and light on the other. Below, the model is tilted and the rays are level." width="600" height="825"></a>
<figcaption><strong>Fig. 27.13.</strong> Modern reconstruction. The profile s = 5/2 of the model (27.127), with 1 cm for one unit of v and 0.05 cm for one unit of u. A ray at 26.57° grazes it where the pressure is 10 (above). Lowering the large-volume end by the same angle does this with the sun on the horizon (below). </figcaption>
</figure>
#### 4. From slope lines to contacts

Gibbs had described the construction that finds the pairs: a plane rolls on the surface, touching it in two points without cutting it. Maxwell turned that into an instruction for the workshop:

> To construct it, spread a film of grease on a sheet of glass and cause the sheet of glass to roll without slipping on the model, always touching it in two points at least.[^273-8]

The grease marks the model at the points of contact. In the drawing’s orientation the glass lies on top. A rigid flat sheet that rests on two points and crosses the model nowhere is a common tangent plane at smooth points, and it has passed the test of support for every part of the model that it extends over. The method needs the solid and the sheet. It uses no lines of light.[^273-9]

The lines of light lead to the same pairs by a second route, which is **this book’s step**. A plane touches a smooth surface at two points $a$ and $b$ exactly when

$$
\begin{gathered}
T_a=T_b,\qquad p_a=p_b,\\
g_a=g_b.
\end{gathered}\tag{27.128}
$$

The first two conditions make the planes parallel, and the third makes them one. Suppose $a$ and $b$ are joined on the surface by a line of constant temperature $T$, along which $v$ can serve as the variable. This premise holds for liquid and gas around the critical point. It does not hold for two phases with no continuous passage between them. Fix a trial pressure $p_*$ and follow $g=u-Ts+p_*v$ along the line. There $du=T\,ds-p\,dv$, so $dg=(p_*-p)\,dv$ and

$$
\begin{gathered}
g_b-g_a=\int_{v_a}^{v_b}\bigl(p_*-p(v)\bigr)\,dv,\\
p(v_a)=p(v_b)=p_* .
\end{gathered}\tag{27.129}
$$

The intercepts agree when the area between the pressure curve and the horizontal line $p_*$ cancels. This is the equal-area rule of §26.7, reached now from the model: the light traces the line of constant temperature, the crossing lines of the other family give $p(v)$ along it, and the rule picks the pair.

**Existence and uniqueness for one loop.** Let $p(v)$ fall to a minimum, rise to a maximum and fall again, and let both falling branches extend far enough to reach every pressure between the two extremes. For $p_*$ between them call the outer roots $v_1<v_3$ and set $J(p_*)=\int_{v_1}^{v_3}(p-p_*)\,dv$. The integrand vanishes at both limits, so the motion of the limits contributes nothing, and

$$\frac{dJ}{dp_*}=-(v_3-v_1)<0.\tag{27.130}$$

At the minimum pressure the integrand is nowhere negative between the limits, and $J>0$. At the maximum it is nowhere positive, and $J<0$. There is therefore exactly one $p_*$ with $J=0$. In (27.127) the line $T=20$ has $p(v)=10-4(v-1)(v-2)(v-3)$, with extremes $8.4604$ and $11.5396$. The pressure integral from $v=1$ to $v=3$ at $p_*=10$ is zero, so the rule returns the two contacts and discards the crossing at $v=2$.

The equal area makes the two intercepts equal. It does not show that the plane supports the rest of the surface. That is a separate test, which the glass sheet performs by resting and which a calculation performs by comparing all states.

#### 5. Three contacts

In one position the rolling plane touches three times. Maxwell wrote of the triangle with these corners:

> For instance, if there are S grammes in the solid state, L grammes in the liquid state, and V grammes in the state of vapour, this condition of the substance will be represented by a point in the triangle which is the centre of gravity of masses S, L, and V placed at the corresponding angular points.[^273-10]

The statement gives the point for given masses. For given $s$ and $v$, can the masses be found, and are they unique?

Let $(s_i,v_i,u_i)$, $i=1,2,3$, be contacts of one plane $u=Ts-pv+g$, and let $x_i$ be the mass fractions. Energy, entropy and volume of the parts add, and surface energy between the parts is left out. Then

$$
\begin{gathered}
x_i\ge0,\\
(\bar s,\bar v,\bar u)=\sum_{i=1}^{3}x_i\,(s_i,v_i,u_i),\\
\bar u=T\bar s-p\bar v+g.
\end{gathered}\tag{27.131}
$$

The second line follows because each contact satisfies the plane and $\sum_ix_i=1$. If the plane supports all homogeneous states, no other mixture with the same $\bar s,\bar v$ has less energy. The first line is, together with $\sum_ix_i=1$, a linear system:

$$\begin{pmatrix}1&1&1\\s_1&s_2&s_3\\v_1&v_2&v_3\end{pmatrix}
\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}
=\begin{pmatrix}1\\\bar s\\\bar v\end{pmatrix}.\tag{27.132}$$

**Exact.** Call the determinant $A_{123}$. It equals $(s_2-s_1)(v_3-v_1)-(s_3-s_1)(v_2-v_1)$, which is twice the signed area of the triangle of the three contacts in the $(s,v)$ plane. Let $P=(\bar s,\bar v)$, and let $A_{P23}$ be the same determinant with $P$ in the place of the first contact, and similarly for the others. If $A_{123}\ne0$, Cramer’s rule gives

$$
\begin{gathered}
x_1=\frac{A_{P23}}{A_{123}},\qquad x_2=\frac{A_{1P3}}{A_{123}},\\
x_3=\frac{A_{12P}}{A_{123}}.
\end{gathered}\tag{27.133}
$$

Each fraction is a ratio of areas. All three are positive inside the triangle. One is zero on the opposite edge, where only two states are present. One is negative outside, and then no mixture of these three states has the given $s$ and $v$.

**Three contacts on a line.** If $A_{123}=0$ and the three points are distinct, one lies on the segment between two others, say $(s_3,v_3)=(1-\lambda)(s_1,v_1)+\lambda(s_2,v_2)$ with $0<\lambda<1$. A solution exists only for $P$ on the line. When $(x_1,x_2,x_3)$ is one solution, so is

$$\bigl(x_1+(1-\lambda)t,\;x_2+\lambda t,\;x_3-t\bigr)\tag{27.134}$$

for every $t$ that leaves the three numbers nonnegative. The energies of all these mixtures agree, because all lie on one plane. The coordinates of the model then do not decide how much of each state is present.

**Constructed example.** Keep the plane $20s-10v+7$ and the contacts $(s,v)=(5/2,1)$ and $(7/2,3)$, and add $(9/2,1)$ as a third. A surface with exactly these three contacts is the plane plus the product of the squared distances from the three points. Here $A_{123}=-4$. The inside point $(23/6,5/3)$ has the fractions $1/6,1/3,1/2$ and the energy $67$. The point $(3,2)$ lies on an edge, with $1/2,1/2,0$. The point $(5/2,2)$ lies outside, with $3/4,1/2,-1/4$.[^273-11]

All over the triangle $T$ and $p$ are constant. The two slopes therefore cannot say which point of the triangle a sample occupies. The two coordinates $s$ and $v$ can.

On p. 204 Maxwell letters the corners S, L, V; in the drawing and on p. 208 the triangle is SLG. Gibbs’s Fig. 2 shows the same kind of triangle SLV, projected onto the plane of volume and entropy.[^273-10][^273-12]

#### 6. What the drawing shows at the critical point

<figure id="fig27-14" class="fig gallery">
<a href="img/maxwell-surface-legend.jpg"><img src="img/maxwell-surface-legend.jpg" alt="The key to Maxwell’s Fig. 26d (Theory of Heat, fourth edition, 1875, p. 206). It names the lines of equal pressure and of equal temperature, the two branches of the node-couple curve and the spinode curve." width="762" height="1222"></a>
<figcaption><strong>Fig. 27.14.</strong> The key to Maxwell’s Fig. 26d (Theory of Heat, fourth edition, 1875, p. 206). It names the lines of equal pressure and of equal temperature, the two branches of the node-couple curve and the spinode curve. <a href="https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=223">Internet Archive</a></figcaption>
</figure>

<figure id="fig27-15" class="fig gallery">
<a href="img/maxwell-surface-26d.jpg"><img src="img/maxwell-surface-26d.jpg" alt="Maxwell’s Fig. 26d (1875, p. 207), an imagined substance. From O, volume runs up and to the right, entropy down and to the right, and energy down the page. C marks the critical point of liquid and gas." width="762" height="1213"></a>
<figcaption><strong>Fig. 27.15.</strong> Maxwell’s Fig. 26d (1875, p. 207), an imagined substance. From O, volume runs up and to the right, entropy down and to the right, and energy down the page. C marks the critical point of liquid and gas. <a href="https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=224">Internet Archive</a></figcaption>
</figure>

Maxwell’s Fig. 26d carries lines of equal pressure, lines of equal temperature and two further kinds of curve. The first kind is traced by the two feet of the rolling plane; its branches, which the legend letters FG, GHCKL, LMN, QRS and SE, are those of the *node-couple curve*. Gibbs’s name for these lines taken together is the “limit of absolute stability”: outside them the tangent plane does not cut the surface, and the homogeneous state cannot lower its energy by splitting at fixed entropy and volume.[^273-13]

The second kind, which Maxwell calls the *spinode* curve, with the branches XCX and YY, separates the part of the surface that curves the same stabilizing way in both principal directions from the part that curves the wrong way in at least one. Gibbs calls it the “limit of essential instability”. Beyond it an arbitrarily small change within the substance lowers the energy. Between the two curves a homogeneous state withstands every small change and still has more energy than some mixture. §27.2 derives the conditions; in the drawing they appear as two sets of lines.[^273-13][^273-14]

Gibbs states how they meet: the second line “touches the limit of absolute stability at the critical point C.” Maxwell puts it that the spinode curve and the two branches of the node-couple curve coalesce and have a common tangent, and calls the point, with a term that he says he owes to Cayley, a *tacnodal* point. In the legend C is the critical point of the liquid and gaseous states, below which in the drawing there is no discontinuity of states.[^273-14]

The same point can be read from the segments. Along coexisting liquid and gas the two contacts differ by $(s_{\rm g}-s_{\rm l},\,v_{\rm g}-v_{\rm l})$. As both differences go to zero at finite $T$ and $p$, $u_{\rm g}-u_{\rm l}=T(s_{\rm g}-s_{\rm l})-p(v_{\rm g}-v_{\rm l})$ goes to zero as well. The chord that carried the two-phase mixtures shrinks to a point.

#### 7. Clay, drawing, plaster

On 18 February 1875 Maxwell lectured to the Chemical Society; the equal-area argument of that lecture is in §26.7. The print of 4 March has him say that he must not omit

> a most important American contribution to this part of thermodynamics by Prof. Willard Gibbs, of Yale College, U.S., who has given us a remarkably simple and thoroughly satisfactory method of representing the relations of the different states of matter by means of a model. By means of this model, problems which had long resisted the efforts of myself and others may be solved at once.[^273-15]

Drawings followed in July. A dated sketch of the lines on the surface went to James Thomson with a letter of 8 July 1875, and another to Andrews with the letter of 15 July quoted above. The record of the Cambridge photograph of the second says that Maxwell found the lines by holding the model up to the sun. The National Museums Scotland account says that Maxwell sculpted the model in clay, which took several attempts, copied it in plaster, and drew some of the lines by setting the model at an angle in the sun and tracing where the rays grazed it.[^273-16]

At the South Kensington science conferences of 1876 Maxwell spoke on Gibbs again. A bibliography of Maxwell gives 24 May 1876 for his address on the equilibrium of heterogeneous substances. Gibbs had given out a few advance sheets of his long memoir before its first part was issued, and he recalled that Maxwell noticed it at those conferences (§27.4). In 1887 he told Oliver Lodge that his term, the potential, had “received the unqualified commendation of Professor Maxwell”, though not with reference to the application that Gibbs was then discussing, and referred to this lecture.[^273-17]

At Christmas 1876 Maxwell wrote from Glenlair to Lewis Campbell:

> I have also been making a clay model of Prof. W. Gibb’s thermodynamic surface, representing the relations of the solid liquid and gaseous states, and the different paths by which a body may get from the one to the other.[^273-18]

The two letters do not say how this clay stands to the clay of November 1874. Campbell and Garnett, in their biography of 1882, wrote that the surface “was modelled in clay by Maxwell’s own hands in the Cavendish Laboratory”, that a number of plaster casts were taken from the clay, and that Maxwell placed them in the sunshine and drew the boundaries of light and shadow on them in water colors.[^273-19]

The casts went to several people. National Museums Scotland holds one that Maxwell sent to Tait in 1878 and one that was given to George Chrystal; its account also places casts at Cambridge and with Andrews in Belfast. W. B. Boynton wrote in 1900 that he had been told that Maxwell had two models made, one kept at Cambridge and one sent to Gibbs, and that the only one he had seen was a copy at Clark University. A review of 1907 in *Nature*, as the museum quotes it, says that each recipient thought he held one of at most three, and that the writer knew of six at least.[^273-20]

For the cast that reached New Haven there is H. A. Bumstead’s statement of 1906 that Maxwell made the model “with his own hands” and sent Gibbs a cast of it “very shortly before his death.” Maxwell died in November 1879 (§28.8). The statement fixes neither the day of sending nor the day of receipt. The Yale Physics Department holds the cast; the three-dimensional scan published by the Yale Peabody Museum shows a copy made by Frederick E. Beach in 1909.[^273-21]

What substance does the cast show? Maxwell’s words are “fancy” in 1874 and “fictitious” in the quotation of 1875. The Edinburgh museum describes a substance like water, one that expands on freezing, and says that the model does not use accurate data for water, because such data would not fit conveniently into a compact solid. Martin Klein wrote in 1990 that the surface showed the thermodynamic properties of water. The pages read here support a surface that behaves like water in kind; they do not support reading lengths on it as measured values for water.[^273-6][^273-20][^273-22]


<figure id="fig27-16" class="fig gallery">
<a href="img/bumstead-cast-account.jpg"><img src="img/bumstead-cast-account.jpg" alt="Bumstead’s life of Gibbs (1906, p. xvi). Look for the sentence that places the sending of a cast to Gibbs very shortly before Maxwell’s death. It gives no date of dispatch or of receipt." width="1560" height="2574"></a>
<figcaption><strong>Fig. 27.16.</strong> Bumstead’s life of Gibbs (1906, p. xvi). Look for the sentence that places the sending of a cast to Gibbs very shortly before Maxwell’s death. It gives no date of dispatch or of receipt. <a href="https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=18">Internet Archive</a></figcaption>
</figure>
### Consequence

By 1876 Gibbs’s surface existed in plane figures in the Connecticut Academy’s *Transactions*, as a drawing in a textbook by the Cambridge professor, and as clay and plaster with lines traced in sunlight. The model made three things visible that the equations of §27.2 state: two or three states on one plane, the sheets of mixtures that span them, and the point where a pair of states merges. It could not give a number for any real substance, for want of the heat data.

It has a further limit, and this one belongs to the construction. The surface has two horizontal coordinates because it describes a given mass of one substance. All three contacts consist of the same matter, so one set of fractions adding to one accounts for every transfer between them. In a solution, a vapor and a crystal the phases can differ in composition, and the amount of each component is a coordinate of its own. At a meeting that the Cambridge Philosophical Society’s *Proceedings* date 8 March 1876, a date that the order of the volume puts in doubt, Maxwell told the Society of the step that Gibbs had taken there: he differentiated the energy with respect to the entropy, the volume and each of the masses. “The idea of the potential of a substance is, I believe, due to Prof. Gibbs.” The first part of Gibbs’s memoir, published by his later account in June 1876, asks what must be equal between the phases when the components can pass from one to another.[^273-23]

## 27.4 New Haven, 1876. What can cross between phases

### Situation

At its regular meeting in June 1874 the Connecticut Academy of Arts and Sciences heard a short talk by Gibbs. In Martin J. Klein's account of 1990, “the 20 or so members who were present heard a brief talk by Gibbs on the application of the principles of thermodynamics to the determination of chemical equilibrium.” Klein takes the occasion from a later history of the Academy by R. G. Osterweis; the minutes of the meeting were not read.[^274-1]

The long memoir that followed, *On the Equilibrium of Heterogeneous Substances*, was printed in sheets that carry their own dates: October 1875 on p. 113, and May 1876 on p. 241. Gibbs told Wilhelm Ostwald in 1891 that the first part was issued in June 1876. He also recalled that he had distributed a few advance sheets and that Maxwell had noticed the work at South Kensington in May 1876, before the issue. The day on which Maxwell received a sheet is not established. Maxwell had the content before June: he spoke on the memoir to the Cambridge Philosophical Society at a meeting that its *Proceedings* date 8 March 1876, a date that the order of the volume puts in doubt (§27.3).[^274-2][^274-3][^274-35] A member of the Academy's publication committee, A. E. Verrill, recalled in 1925 that when Gibbs presented his papers the Academy had no regular publication funds except the members' annual dues, and that on nearly every occasion subscriptions had to be collected, partly from college men and partly from business and professional men of New Haven, to meet the cost of printing.[^274-33]

Above the text stand two lines of Clausius: “Die Energie der Welt ist constant. Die Entropie der Welt strebt einem Maximum zu.” (“The energy of the world is constant. The entropy of the world tends toward a maximum.”, this book's translation.) The memoir then opens:

> “The comprehension of the laws which govern any material system is greatly facilitated by considering the energy and entropy of the system in the various states of which it is capable. As the difference of the values of the energy for any two states represents the combined amount of work and heat received or yielded by the system when it is brought from one state to the other, and the difference of entropy is the limit of all the possible values of the integral $\int dQ/t$, ($dQ$ denoting the element of the heat received from external sources, and $t$ the temperature of the part of the system receiving it,) the varying values of the energy and entropy characterize in all that is essential the effects producible by the system in passing from one state to another.”

At the foot of the same page Gibbs announces that “the two functions which express the twofold capabilities of the system afford an almost equally simple criterion of equilibrium.”[^274-4] The surface of §27.2 was built for one substance, where a gain of mass by one phase is a loss of the same substance by another. A salt solution in contact with its vapor and with solid salt has more than one quantity that can move. The question of this section is what a criterion built from $U$ and $S$ requires to be equal, and between which parts.


<figure id="fig27-17" class="fig gallery">
<a href="img/gibbs-equilibrium-opening.jpg"><img src="img/gibbs-equilibrium-opening.jpg" alt="The first page of On the Equilibrium of Heterogeneous Substances (p. 108), with the two sentences of Clausius at its head. Gibbs later gave June 1876 as the date of this first part." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.17.</strong> The first page of On the Equilibrium of Heterogeneous Substances (p. 108), with the two sentences of Clausius at its head. Gibbs later gave June 1876 as the date of this first part. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128">Internet Archive</a></figcaption>
</figure>
### Work

#### 1. Two tests on one page

On p. 109 Gibbs states the criterion twice, for a system isolated from all external influences.

> “For the equilibrium of any isolated system it is necessary and sufficient that in all possible variations of the state of the system which do not alter its energy, the variation of its entropy shall either vanish or be negative.”

> “For the equilibrium of any isolated system it is necessary and sufficient that in all possible variations in the state of the system which do not alter its entropy, the variation of its energy shall either vanish or be positive.”


<figure id="fig27-18" class="fig gallery">
<a href="img/gibbs-two-tests-1876.jpg"><img src="img/gibbs-two-tests-1876.jpg" alt="Page 109 of the memoir (1876). The two tests of equilibrium stand in italics, numbered (1) and (2): one holds the energy fixed, the other the entropy." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.18.</strong> Page 109 of the memoir (1876). The two tests of equilibrium stand in italics, numbered (1) and (2): one holds the energy fixed, the other the entropy. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=129">Internet Archive</a></figcaption>
</figure>
With $U$ for his $\epsilon$ and $S$ for his $\eta$, and a subscript for the quantity held fixed, the two are[^274-5]

$$
(\delta S)_U\le0,\qquad(\delta U)_S\ge0 .
\tag{27.181}
$$

Here $\delta$ is a first-order variation: terms of higher order in the size of the change are dropped. To sort equilibria by stability Gibbs keeps those terms and writes $\Delta$. In modern wording his three kinds are[^274-6]

$$
\begin{aligned}
\text{stable:}\quad&(\Delta S)_U<0\ \\&\text{for each change};\\
\text{neutral:}\quad&(\Delta S)_U\le0\ \\&\text{for each},\\
&\text{with }=0\ \text{for some};\\
\text{unstable:}\quad&(\delta S)_U\le0,\\
&\text{but }(\Delta S)_U>0\ \\&\text{for some}.
\end{aligned}\tag{27.182}
$$

In Gibbs's usage an unstable state is therefore still a state of equilibrium: it passes the first-order test and fails the complete one.

The word “possible” carries part of the content. A change that moves matter through a finite distance is excluded, even if infinitesimal changes of some variables describe it: two separate lumps of one substance, with no path between them, cannot trade mass. Excluded too are changes that passive forces prevent. Friction between pressed solids is Gibbs's first example, and the resistance that keeps one form of a substance from turning into another is a further one. Forces that merely slow a change, such as viscosity, do not count. He separates the two kinds of rest:[^274-7]

> “The equilibrium which is due to such passive properties is thus widely distinguished from that caused by the balance of the active tendencies of the system, where an external influence, or a change in the initial state, infinitesimal in amount, is sufficient to produce change either in the positive or negative direction.”

If some parts cannot exchange heat, the entropy of such a part cannot decrease, since that would take a passage of heat. Gibbs builds this into the energy form, with the entropies $S',S'',\ldots$ of the thermally separated parts each held fixed:[^274-7]

$$
(\delta U)_{S',\,S'',\ldots}\ge0 .
\tag{27.183}
$$

#### 2. When do the two tests agree?

**Gibbs's argument.** The two forms are equivalent, he says, because “it is always possible to increase both the energy and the entropy of the system, or to decrease both together, viz., by imparting heat to any part of the system or by taking it away.” Suppose a variation raises the entropy at fixed energy. Take heat from the varied state until the entropy has its old value; the result has the old entropy and less energy. The converse runs the same way with heat added.[^274-5]

**The gap.** The argument assumes that the heat can be moved and that moving it can bring the entropy, or the energy, all the way back to the starting value.

**The modern statement** (this book's step). Let $Z$ be the set of states that the constraints allow, with $U(z)$ and $S(z)$ defined on it, and let $z_0$ have the values $U_0,S_0$. For each state $z$ used below assume:

- (E1) a path $z(q)$ of states in $Z$, with $z(0)=z$, along which heat is added or removed at fixed volumes and masses;
- (E2) along it $U$ and $S$ are continuous, and $S$ increases strictly when $U$ increases;
- (E3) the path reaches the value $S_0$, when $z$ has the energy $U_0$, or the value $U_0$, when $z$ has the entropy $S_0$.

**Theorem (complete changes).** Under (E1)–(E3), $z_0$ has the greatest entropy among states of energy $U_0$ if and only if it has the least energy among states of entropy $S_0$.

**Proof.** Both directions are proved by contradiction:

$$
\begin{aligned}
&U(z)=U_0,\ S(z)>S_0\ \\
&\Longrightarrow\ \exists q:\ S(z(q))=S_0,\ \\
&\qquad U(z(q))<U_0;\\[2pt]
&S(z)=S_0,\ U(z)<U_0\ \\
&\Longrightarrow\ \exists q:\ U(z(q))=U_0,\ \\
&\qquad S(z(q))>S_0.
\end{aligned}\tag{27.184}
$$

In the first line (E3) supplies a $q$ with $S=S_0$. That entropy is lower than $S(z)$, so by (E2) the energy there is lower than $U_0$. The second line is the same with the two quantities exchanged. So a state that breaks one test yields a state that breaks the other. $\square$

The same two lines show that another state with $U=U_0$ and $S=S_0$ is a tie in both tests, which carries Gibbs's distinction between stable and neutral across.

**The first-order form** needs derivatives. Let $z(\lambda,q)$, with $\lambda\ge0$ the size of a variation and $q$ the heat then added, have continuously differentiable $U$ and $S$, with $\partial U/\partial q=1$ and $\partial S/\partial q=1/T$, $T>0$. Suppose the variation itself keeps the energy, $U(\lambda,0)=U_0$. Because $\partial S/\partial q$ is not zero, the implicit function theorem gives a $q(\lambda)$ with $S(\lambda,q(\lambda))=S_0$. Differentiate both functions at $\lambda=0$:

$$
\begin{aligned}
0&=\frac{\partial S}{\partial\lambda}+\frac{q'}{T},\\
\left.\frac{dU}{d\lambda}\right|_S&=\frac{\partial U}{\partial\lambda}+q'
=-T\,\frac{\partial S}{\partial\lambda}.
\end{aligned}
$$

The term $\partial U/\partial\lambda$ vanishes because $U(\lambda,0)$ is constant. Starting instead from a variation that keeps the entropy and solving for $U=U_0$ gives the same relation read backward. Hence

$$
(\delta U)_S=-T\,(\delta S)_U,\qquad T>0,
\tag{27.185}
$$

and each inequality in (27.181) implies the other. With $T<0$ the sign would turn, so the positive temperature is a premise. The heat transfer is a device for comparing states; the isolated system itself receives no heat.

**A case where (E3) fails** (a model of this book, in chosen units of energy and entropy). Let a system have two families of states with no path between them,

$$
\begin{gathered}
\text{A:}\ S=\sqrt U,\qquad\text{B:}\ S=2+\sqrt U,\\
U\ge0 .
\end{gathered}\tag{27.186}
$$


<figure id="fig27-19" class="fig drawn">
<a href="fig/two-criteria.svg"><img src="fig/two-criteria.svg" alt="Entropy against energy: a solid curve A from the origin and a dashed curve B two units higher. No point of B lies at entropy 1. At energy 1 an arrow goes up from A at entropy 1 to B at entropy 3." width="600" height="650"></a>
<figcaption><strong>Fig. 27.19.</strong> Modern reconstruction of the two families of states (27.186). The state (1, 1) on A passes the energy test, since B never has the entropy 1. It fails the entropy test, since B has the entropy 3 at the same energy. </figcaption>
</figure>
Take the state on A with $U=1$, $S=1$. No state on B has entropy 1, since B starts at 2. The only state with $S=1$ is the chosen one, so it passes the energy test for complete changes. It fails the entropy test: the state on B with $U=1$ has $S=3$. Removing heat from that state lowers its entropy to 2 at $U=0$ and no further. The first-order tests still agree, because no small variation leads from A to B. The disagreement is in the complete form, and it is (E3) that fails.

#### 3. Does the test decide equilibrium?

Gibbs next argues that the criterion is sufficient and necessary (pp. 112–115). His argument separates three cases for sufficiency.[^274-8]

**A strict maximum.** “[I]f the system is in a state in which its entropy is greater than in any other state of the same energy, it is evidently in equilibrium, as any change of state must involve either a decrease of entropy or an increase of energy, which are alike impossible for an isolated system.” He adds that the equilibrium is stable: no infinitely small cause can produce a finite change.

**A maximum shared with other states.** Visible motion of masses is excluded, since the same state without the motion would have less energy and not less entropy. Conduction and radiation of heat are excluded, since they raise the entropy. The argument about motion does not reach diffusion, where the momenta of the components balance, or chemical change. For these Gibbs offers something weaker: “The following considerations seem to justify the belief that the condition is sufficient for equilibrium in every respect.” Suppose such a change did occur. It would keep energy and entropy, and a slight alteration of the circumstances, or even of the properties of the substances, would make it cost entropy and so make it impossible. A tendency that an infinitesimal alteration can stop is one he will not admit: “As this supposition cannot be allowed, we must believe that a system is always in equilibrium when it has the greatest entropy consistent with its energy, or, in other words, when it has the least energy consistent with its entropy.”

**First order without the complete inequality.** If $(\delta S)_U\le0$ but some complete change raises $S$, a motion could begin infinitely slowly. Here Gibbs argues that the time derivatives of every order of the state variables vanish in the initial state, since otherwise an infinitely small modification would change them by a finite amount, “which is contrary to that continuity which we have reason to expect.” He calls the state one of theoretical equilibrium that is unstable and cannot be realized.

For **necessity** he takes a variation that would lower the energy at fixed entropy:[^274-9]

> “[I]t must be regarded as theoretically possible to produce that variation by some process, perhaps a very indirect one, so as to gain a certain amount of work (above all expended on the system). Hence we may conclude that the active forces or tendencies of the system favor the variation in question, and that equilibrium cannot subsist unless the variation is prevented by passive forces.”

He closes: “The preceding considerations will suffice, it is believed, to establish the validity of the criterion of equilibrium which has been given.”

**The gap.** The second law forbids a decrease of the entropy of an isolated system. It does not say that each permitted increase happens. The passage from “work could be gained” to “the system tends that way” is a statement about the substance.

**The modern statement** (this book's step). Call a function $\tau\mapsto z(\tau)$ in $Z$ with $U$ constant a motion; it starts at $z(0)$. The premise drawn from the second law (chapter 18; §26.3) is

- (P1) $S(z(\tau))$ does not decrease along any motion.

**Theorem (sufficiency).** If $S(z_0)>S(z)$ for every other state $z$ of the same energy, then under (P1) each motion that starts at $z_0$ stays at $z_0$.

**Proof.**

$$
\begin{gathered}
S(z(\tau))\ge S(z_0)\\
\quad\Longrightarrow\quad z(\tau)=z_0 .
\end{gathered}\tag{27.187}
$$

The inequality is (P1), and the implication is the strictness of the maximum. $\square$

With ties the theorem gives less: a motion that starts at a state of greatest entropy stays in the set of states of greatest entropy, and no more follows from (P1). Let that set be a circle of states of equal $U$ and $S$, and let a state travel round it at constant speed. (P1) holds and nothing rests. To exclude this one needs a further premise about the substance, which is the place of Gibbs's second argument.

**Theorem (stability).** Let the states of energy $U_0$ form a closed and bounded set, let $S$ be continuous on it, and let $z_0$ be the strict maximum. Then for each neighborhood $N$ of $z_0$ there is an $\varepsilon>0$ with

$$
S(z)>S(z_0)-\varepsilon\quad\Longrightarrow\quad z\in N .
\tag{27.188}
$$

**Proof.** The states outside an open $N$ form a closed and bounded set. If it is not empty, $S$ attains a greatest value on it, which is smaller than $S(z_0)$; take for $\varepsilon$ the difference. $\square$

Under (P1) a disturbance at fixed energy that costs less than $\varepsilon$ of entropy therefore leaves the state in $N$ at all later times. This is Gibbs's “no infinitely small cause” for disturbances that keep the energy, with compactness as a premise that he does not state.

**Necessity** needs a second premise:

- (P2) a state from which a permitted change to larger entropy, at the same energy, can begin does not stay at rest.

Under (P2) the necessity of $(\delta S)_U\le0$ is immediate: a variation with $(\delta S)_U>0$ leads to permitted states of larger entropy. (P2) does not follow from (P1). The law “every state stays as it is” satisfies (P1) for every function $S$ whatever. Gibbs's definition of “possible” does part of the work, by removing in advance the changes that passive forces stop. Hydrogen and oxygen at room temperature are his kind of case: the combination is not counted as a possible variation (heading 6 below).

**A model of the third case.** Let one variable $x$ describe the state, with $S=x^3$ at fixed energy, and let it move by

$$
\begin{gathered}
\frac{dx}{d\tau}=3x^2,\qquad\frac{dS}{d\tau}=9x^4\ge0,\\
x(\tau)=\frac{x_0}{1-3x_0\tau}.
\end{gathered}
\tag{27.189}
$$

At $x=0$ the system rests, $\delta S=0$, and $(\Delta S)_U>0$ for every $x>0$. A start at any $x_0>0$, however small, leaves the neighborhood of zero. The point is an equilibrium that no experiment could hold.

#### 4. A quantity for each component

<figure id="fig27-20" class="fig gallery">
<a href="img/gibbs-transfer-1876.jpg"><img src="img/gibbs-transfer-1876.jpg" alt="Page 116 of the memoir (1876). The change from equation (11) to equation (12) lets the quantity of each component vary. The paragraph above states that the surfaces between the parts are neglected." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.20.</strong> Page 116 of the memoir (1876). The change from equation (11) to equation (12) lets the quantity of each component vary. The paragraph above states that the surfaces between the parts are neglected. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=136">Internet Archive</a></figcaption>
</figure>

**Gibbs's equations.** Take a homogeneous part, uniform in composition and in physical state. With fixed matter, $dU=T\,dS-p\,dV$, the work of expansion counted as positive. With variable matter, $U$ is a function of $S$, $V$ and the quantities $m_1,\ldots,m_n$ of the substances of which the part is composed, and his equation (12) reads[^274-10]

$$
\begin{gathered}
dU=T\,dS-p\,dV+\sum_{i=1}^n\mu_i\,dm_i,\\
\mu_i=\left(\frac{\partial U}{\partial m_i}\right)_{S,V,m_{j\ne i}} .
\end{gathered}\tag{27.190}
$$

The premises are a smooth function $U(S,V,m_1,\ldots,m_n)$ for each part, additive over parts, with the energy and entropy of the dividing surfaces neglected. Gibbs states the last one and thereby sets capillarity aside. He calls $\mu_i$ the *potential* for the substance. His later definition puts it in words:[^274-11]

> “If to any homogeneous mass we suppose an infinitesimal quantity of any substance to be added, the mass remaining homogeneous and its entropy and volume remaining unchanged, the increase of the energy of the mass divided by the quantity of the substance added is the potential for that substance in the mass considered.”

It is now called the chemical potential. With $m_i$ in kilograms it is in joules per kilogram. If $n_i$ is the amount in moles and $M_i$ the molar mass, then $m_i=M_in_i$, and the coefficient of $dn_i$ is the molar potential

$$
\mu_i^{\rm mol}=M_i\,\mu_i .
\tag{27.191}
$$

**Components.** The substances in (27.190) are chosen so that the $dm_i$ are independent and express every possible change of composition. The choice is a matter of convenience and needs no theory of molecules. “For example, in considering the equilibrium in a vessel containing water and free hydrogen and oxygen, we should be obliged to recognize three components in the gaseous part.” A part may also be able to take up a substance that it does not contain. Gibbs names the two situations:[^274-12]

> “[W]e may call a substance $S_a$ an *actual component* of any homogeneous mass, to denote that the quantity $m_a$ of that substance in the given mass may be either increased or diminished (although we may have so chosen the other component substances that $m_a=0$); and we may call a substance $S_b$ a *possible component* to denote that it may be combined with, but cannot be substracted from the homogeneous mass in question.”

For a possible component, $\mu_b$ in (27.190) is a one-sided derivative, at $m_b=0$ toward positive values. That it exists and is finite is a premise.


<figure id="fig27-21" class="fig gallery">
<a href="img/gibbs-conditions-p119.jpg"><img src="img/gibbs-conditions-p119.jpg" alt="Page 119 of the memoir (1876). Equations (19), (20) and (21): temperature, pressure and each potential must have one value throughout." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.21.</strong> Page 119 of the memoir (1876). Equations (19), (20) and (21): temperature, pressure and each potential must have one value throughout. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=139">Internet Archive</a></figcaption>
</figure>
#### 5. Everything may cross

Let $k$ homogeneous parts fill a rigid envelope that lets neither matter nor heat through. Gibbs uses the energy form. Equilibrium requires[^274-13]

$$
\begin{gathered}
\sum_{a=1}^{k}\Big(T_a\,\delta S_a-p_a\,\delta V_a\\
{}+\sum_{i}\mu_{ia}\,\delta m_{ia}\Big)\ge0
\end{gathered}\tag{27.192}
$$

for all variations that respect

$$
\begin{gathered}
\sum_a\delta S_a=0,\qquad\sum_a\delta V_a=0,\\
\sum_a\delta m_{ia}=0\quad(i=1,\ldots,n).
\end{gathered}\tag{27.193}
$$

At first every substance is an actual component of every part, and there is no other condition. “For this it is evidently necessary and sufficient that”

$$
\begin{aligned}
T_1&=T_2=\cdots=T_k,\\
p_1&=p_2=\cdots=p_k,\\
\mu_{i1}&=\mu_{i2}=\cdots=\mu_{ik}\\ &\qquad(i=1,\ldots,n).
\end{aligned}\tag{27.194}
$$

In words, on the same page: “*The potential for each component substance must be constant throughout the whole mass.*”

**The gap** is the word “evidently”, which covers two premises: which pairs of parts can exchange which quantity, and that the exchanges can be made one at a time.

**Theorem.** For each quantity (entropy, volume, each $m_i$) let certain pairs of parts exchange it in either direction, independently of everything else; let each two parts be joined by a chain of such pairs; and let every possible variation be a sum of pair exchanges. Then (27.192) holds for all possible variations if and only if (27.194) holds.

**Proof of necessity.** Move $h$ of the entropy from part $b$ to part $a$ and change nothing else. Then

$$
\begin{gathered}
(T_a-T_b)\,h\ge0\\
\quad\text{for both signs of }h,
\end{gathered}\tag{27.195}
$$

so $T_a=T_b$. The chain of pairs carries the equality to all parts. Volume gives $(p_b-p_a)\,h\ge0$ and mass $i$ gives $(\mu_{ia}-\mu_{ib})\,h\ge0$. $\square$

**Proof of sufficiency.** With common values $T$, $p$, $\mu_i^*$, the left side of (27.192) is $T\sum_a\delta S_a-p\sum_a\delta V_a+\sum_i\mu_i^*\sum_a\delta m_{ia}$, and each sum vanishes by (27.193). $\square$

The entropy form gives the same conditions. Solve (27.190) for $dS$ in each part and add:

$$
\begin{gathered}
(\delta S)_{U,V,m}\\
{}=\sum_a\Big(\frac{\delta U_a}{T_a}+\frac{p_a}{T_a}\,\delta V_a\\
{}-\sum_i\frac{\mu_{ia}}{T_a}\,\delta m_{ia}\Big).
\end{gathered}\tag{27.196}
$$

With the totals of $U$, $V$ and $m_i$ fixed, exchanges in pairs require equal $1/T_a$, then equal $p_a/T_a$ and $\mu_{ia}/T_a$, hence (27.194). For instance, energy moved from a part at $310\ {\rm K}$ to one at $300\ {\rm K}$ changes the entropy by $1/300-1/310>0$ per joule.

**One direction only.** Now let substance $i$ be only a possible component of some parts, so that $\delta m_{ia}\ge0$ there. Gibbs's conclusion is[^274-14]

> “*The potential for each of the component substances must have a constant value in all parts of the given mass of which that substance is an actual component, and have a value not less than this in all parts of which it is a possible component.*”

**Theorem.** Let $\mathcal A$ be the set of parts, not empty, that hold substance $i$ as an actual component, and $\mathcal P$ the set where it is possible only. Then $\sum_a\mu_{ia}\,\delta m_{ia}\ge0$ for all admissible transfers if and only if there is a number $\mu_i^*$ with

$$
\begin{gathered}
\mu_{ia}=\mu_i^*\ \ (a\in\mathcal A),\\
\mu_{ia}\ge\mu_i^*\ \ (a\in\mathcal P).
\end{gathered}\tag{27.197}
$$

**Proof.** Necessity: transfers between two parts of $\mathcal A$ go both ways, so their potentials are a common $\mu_i^*$. A transfer $h\ge0$ from a part of $\mathcal A$ to a part $b$ of $\mathcal P$ requires $(\mu_{ib}-\mu_i^*)h\ge0$. Sufficiency: because $\sum_a\delta m_{ia}=0$,

$$
\begin{aligned}
&\sum_a\mu_{ia}\,\delta m_{ia}\\ &=\sum_a(\mu_{ia}-\mu_i^*)\,\delta m_{ia}\\
&=\sum_{a\in\mathcal P}(\mu_{ia}-\mu_i^*)\,\delta m_{ia}\ge0 .\qquad\square
\end{aligned}
$$

In a numerical case, let the potential be $7\ {\rm kJ/kg}$ in a part that lacks the substance and $5\ {\rm kJ/kg}$ in a part that holds it, both at $300\ {\rm K}$. Adding $5\ {\rm g}$ to the first costs $10\ {\rm J}$ to first order at fixed entropy, and changes the entropy by $-1/30\ {\rm J/K}$ at fixed energy.[^274-15] The inequality depends on the finite one-sided derivative. The ideal gas potential of §27.7 falls without limit as the amount goes to zero; such a gas is not absent from any part it can enter.

**No crossing.** A partition that passes no matter removes the terms $\delta m$ for transfer across it, and with them the equality of potentials. If it can move but conducts no heat, the entropies of the two sides are held separately as in (27.183), and what remains is equality of pressure. If two changes are tied, so that one cannot occur without the other, the condition is on the sum of their coefficients and not on each.

**A wall that passes some substances.** Gibbs treats two fluid masses divided by a diaphragm that can bear a difference of pressure and lets through some components, his indices $h$, and not others. His equations of condition fix the sum of the two entropies and not each one, so that heat can pass through the diaphragm. With the volumes fixed, (27.192) gives[^274-16]

$$
\begin{gathered}
T'=T'',\qquad\mu_h'=\mu_h''\\
\quad\text{for each substance that passes},
\end{gathered}\tag{27.198}
$$

where each passing substance is an actual component on both sides. Neither $p'=p''$ nor equality of the other potentials follows. If substances pass only together, in the proportions $a_1:a_2:\cdots$, the condition is one equation, $\sum_ia_i\mu_i'=\sum_ia_i\mu_i''$. §29.6 meets this wall as the source of osmotic pressure.

Gibbs also gives the direction of passage. Let each mass stay uniform while finite or small changes $\Delta$ take place. The heat received cannot exceed $T'\Delta S'+T''\Delta S''$. Subtracting (27.190), integrated along the change, from that energy balance, with $\Delta m_i'=-\Delta m_i''$, leaves[^274-16]

$$
\sum_i(\mu_i''-\mu_i')\,\Delta m_i''\le0
\tag{27.199}
$$

for infinitesimal changes. A single substance passes toward the side where its potential is lower.

#### 6. A substance that can be made from others

Water vapor at a high temperature can turn into hydrogen and oxygen and back. Then the totals of the three masses are no longer separately fixed.

**Gibbs's simple case.** Let substance 3 be composed of substances 1 and 2 in the ratio $a$ to $b$ by mass. The three conditions $\sum\delta m_i=0$ are replaced by two, $\sum\delta m_1+\frac{a}{a+b}\sum\delta m_3=0$ and $\sum\delta m_2+\frac{b}{a+b}\sum\delta m_3=0$. The equalities found above remain necessary, and what is left of the criterion is $\mu_1^*\sum\delta m_1+\mu_2^*\sum\delta m_2+\mu_3^*\sum\delta m_3\ge0$. Eliminating the first two sums, with $\sum\delta m_3$ of either sign, gives[^274-17]

$$
a\,\mu_1^*+b\,\mu_2^*=(a+b)\,\mu_3^* .
\tag{27.200}
$$

For water, $a:b=1:8$: the potentials per unit mass satisfy $\mu_{\rm H}^*+8\mu_{\rm O}^*=9\mu_{\rm w}^*$. In general Gibbs writes relations $\alpha\mathfrak S_a+\beta\mathfrak S_b+\cdots=\kappa\mathfrak S_k+\lambda\mathfrak S_l+\cdots$ between units of the substances and concludes that the same relation holds among the constants, one equation for each independent relation.[^274-18]

**Theorem (the reaction condition).** Let species $j=1,\ldots,N_{\rm s}$ take part in reactions $\rho=1,\ldots,R_{\rm r}$ with coefficients $\nu_{j\rho}$, positive for products, and molar masses $M_j$ with $\sum_j\nu_{j\rho}M_j=0$. Assume that (i) each reaction can go in both directions; (ii) each species is an actual component of at least one part; (iii) there is no other restriction on the totals, so that the possible variations are those with

$$
\begin{gathered}
\sum_a\delta S_a=0,\qquad\sum_a\delta V_a=0,\\
\sum_a\delta m_{ja}=M_j\sum_\rho\nu_{j\rho}\,\delta\xi_\rho,
\end{gathered}
\tag{27.201}
$$

where $\delta\xi_\rho$ is the extent of reaction $\rho$ in moles; and (iv) the parts exchange entropy, volume and species as in the theorem of heading 5. Then the first-order criterion holds if and only if $T$ and $p$ are uniform, the potential of each species satisfies (27.197) with a constant $\mu_j^*$, and for each reaction

$$
\sum_j\nu_{j\rho}\,M_j\,\mu_j^*=0 .
\tag{27.202}
$$

**Proof of necessity.** The exchanges at $\delta\xi=0$ give the uniformity and (27.197). Then hold the entropy and volume of each part, and let reaction $\rho$ advance by $\delta\xi$, each species being added to or taken from a part where it is actual. The energy changes by $\delta\xi\sum_j\nu_{j\rho}M_j\mu_j^*$. Since $\delta\xi$ has either sign, the sum vanishes.

**Proof of sufficiency.** For any variation allowed by (27.201), the left side of (27.192) equals

$$
\begin{aligned}
&T\sum_a\delta S_a-p\sum_a\delta V_a\\
&\quad+\sum_{j,a}(\mu_{ja}-\mu_j^*)\,\delta m_{ja}
+\sum_j\mu_j^*\sum_a\delta m_{ja}\\
&=\sum_{j,a}(\mu_{ja}-\mu_j^*)\,\delta m_{ja}\\
&\quad+\sum_\rho\delta\xi_\rho\sum_j\nu_{j\rho}M_j\mu_j^*\ \ge0 .\qquad\square
\end{aligned}
$$

The first remaining sum is nonnegative by (27.197) and the second is zero by (27.202). In molar potentials (27.191), with $\mu_j$ now the common molar value of species $j$, the condition for one reaction is

$$
\sum_j\nu_j\,\mu_j=0 .
\tag{27.203}
$$

Chapters 29 and 30 use this form.

**A participant that is absent.** Suppose a product is nowhere an actual component, though some parts could take it up. Then $\delta\xi\ge0$ is the sole direction, and the conclusion is an inequality,

$$
\sum_j\nu_j\,\mu_j\ge0,
\tag{27.204}
$$

with the least potential over the parts for the absent product. The reaction does not start. It again rests on a finite one-sided derivative.

**A reaction that is blocked.** Condition (i) is about the system in its actual circumstances and not about chemical formulas. For water vapor with free hydrogen and oxygen at ordinary temperatures Gibbs writes that “water is to be treated as an independent substance, and no necessary relation will subsist between the potential for water and the potentials for hydrogen and oxygen.”[^274-19] A catalyst that removes the resistance adds an equation and removes a component.

**The same condition read through the elements** (modern). Let $A_{je}$ be the number of atoms of element $e$ in species $j$, and let the reactions span all rearrangements, that is, all vectors $\nu$ with $\sum_j\nu_jA_{je}=0$. A vector of molar potentials is orthogonal to all such $\nu$ exactly when it is a combination of the columns of $A$:

$$
\begin{gathered}
\sum_j\nu_j\mu_j\\
=0\ \text{for all rearrangements}\\
\Longleftrightarrow\quad\mu_j=\sum_eA_{je}\lambda_e .
\end{gathered}\tag{27.205}
$$

This is the statement of linear algebra that the orthogonal complement of the kernel of a matrix's transpose is its range. Each element gets a potential $\lambda_e$, and the potential of a species is the sum over its atoms. Among C, O₂, CO and CO₂ there are four species, two elements and $4-2=2$ independent reactions.

#### 7. A phase that is not there yet

The variations so far change the parts that exist. A vapor at equilibrium with a solution might still lower its energy by forming a drop of something new. Gibbs calls such additions *new parts*. They begin infinitely small, and each must satisfy his (52). With the assumption that a small new mass behaves like a portion of a large one, (52) becomes his (53), a test on any large homogeneous body $b$ that could be formed from the substances. With the constants $\mu_i^*$ of heading 5 and heading 8, define[^274-20]

$$
\begin{gathered}
\Phi(b)=U_b-T\,S_b+p\,V_b\\
{}-\sum_i\mu_i^*\,m_{ib},\\
\text{the test: }\Phi(b)\ge0 .
\end{gathered}\tag{27.206}
$$

**The existing parts give zero.** Each satisfies Gibbs's equation (55), $U=TS-pV+\sum_i\mu_im_i$, which §27.5 derives as (27.241b). So $\Phi=0$ on each existing part whose potentials are the $\mu_i^*$.[^274-21]

**Theorem (sufficiency).** Assume that energy, entropy, volume and masses of any assemblage are the sums over homogeneous bodies, with no surface terms; that there are constants $T,p,\mu_i^*$ with $\Phi=0$ on each existing part; and that $\Phi(b)\ge0$ for every homogeneous body. Then no assemblage with the same total $S$, $V$ and $m_i$ has less energy than the existing one.

**Proof** (this book's step). Add $\Phi\ge0$ over the bodies $b$ of the trial assemblage, and write $U,S,V,m_i$ for the totals of the existing one, which the trial shares:

$$
\begin{gathered}
\sum_bU_b\ \ge\ T\,S-p\,V\\
{}+\sum_i\mu_i^*m_i\ =\ U .
\end{gathered}\tag{27.207}
$$

The equality on the right is $\Phi=0$ added over the existing parts. $\square$

This is the supporting plane of §27.2 with one slope for each independent substance. The changes compared are complete changes of any size, so the energy test is passed in its strongest form, and Theorem (complete changes) of heading 2 turns it into the entropy test under (E1)–(E3).

**Gibbs's route and its gap.** He proves sufficiency by showing that if (52) fails for some new part, then (53) fails for some homogeneous body. He fills a fixed volume with more and more of the small masses, argues from a reversible process that $\Phi$ per unit volume cannot fall without limit, and concludes:[^274-22] “it is certain that the least possible value of (57) per unit of volume, and that a negative value, will be realized by a mass having a certain homogeneity.” His (57) is $\Phi$. That a least value is attained is asserted. §27.2 gave an energy function whose infimum over mixtures is not attained. The inequality (27.207) needs no minimizing body.

**Is (53) necessary?** Gibbs says no:[^274-23]

> “For we may easily conceive that the condition (52) shall hold true (for any very small formations within or between any of the given masses), while the condition (53) is not satisfied (for all large masses formed of the given matter), and experience shows that this is very often the case.”

His examples are supersaturated solutions and superheated water. He calls such a state *practically unstable*: a small change in the initial state, perhaps below our powers of perception, can destroy it. The difference between (52) and (53) lies in the surfaces, and he says why. For masses that must be infinitely small when they form, neglecting the surfaces “is evidently entirely inadmissible, as the surfaces must be regarded as infinitely large in proportion to the masses.”[^274-24]

**Theorem (necessity in the bulk model).** Keep the assumption of no surface terms. Let an existing part $O$, with twice differentiable energy, hold as actual components all the substances of $b$. If $\Phi(b)<0$, the energy can be lowered at fixed total $S$, $V$ and $m_i$.

**Proof.** Form the amount $\lambda b$ and take its entropy, volume and substance from $O$. By Taylor's theorem the energy of $O$ falls by $\lambda(TS_b-pV_b+\sum_i\mu_i^*m_{ib})+O(\lambda^2)$, while the new body has $\lambda U_b$. The total change is

$$
\delta U=\lambda\,\Phi(b)+O(\lambda^2),
\tag{27.208}
$$

negative for small $\lambda$. $\square$

So in a world without surfaces (53) is necessary as well. With a surface the sum is no longer linear in $\lambda$. As a model, let a compact new body of relative size $\lambda$ carry a surface energy $\sigma\lambda^{2/3}$ with $\sigma>0$, proportional to its area:

$$
\begin{gathered}
\delta U=\lambda\,\Phi+\sigma\lambda^{2/3}>0\\
\quad\text{for}\quad0<\lambda<\left(\frac{\sigma}{-\Phi}\right)^{3},\\
\Phi<0 .
\end{gathered}\tag{27.209}
$$

With $\Phi=-2$ and $\sigma=1$ in chosen units, every body with $\lambda<1/8$ raises the energy and every larger one lowers it. That is the shape of Gibbs's “practically unstable”. The model sets aside the other terms that he names for small masses.

#### 8. Constants for the whole mass

Heading 5 found $T$, $p$ and the potentials from the existing parts. A substance may be an actual component of none of them. Gibbs therefore treats the whole problem again with multipliers, and states the result:[^274-25]

> “Therefore it is necessary, and it is evidently sufficient for equilibrium, that it shall be possible to assign to $T$, $P$, $M_1$, $M_2$, . . . $M_n$ such values, consistent with eqs. (43), that the condition (45) shall hold true for any change in the system irrespective of the equations of condition (39), (40), (41).”

Here (39)–(41) fix the totals, (43) is the set of relations such as (27.200) among the constants, and (45) is the criterion with the multiplier terms subtracted. His argument: if no constants satisfied all the inequalities that (45) yields, a combination of some of these inequalities with positive coefficients would contradict (43), and that combination would be (45) for one change that does respect the totals. For finitely many linear inequalities this is a theorem, now called a theorem of the alternative. **The gap** is that the possible new parts are infinitely many.

**The modern form** (this book's step). Describe each elementary change by the pair $(x,y)$: $x$ lists the changes of total entropy, total volume and total masses of the ultimate components, and $y$ the change of energy. Let $K$ be the set of all sums of such pairs with nonnegative coefficients; to first order these are again changes of the system, and $K$ is a convex cone. Equilibrium says that $K$ contains no pair $(0,y)$ with $y<0$.

**Theorem.** Constants $\ell=(T,-p,\mu_1^*,\ldots)$ with

$$
y\ge\ell\cdot x\qquad\text{for every }(x,y)\in K
\tag{27.210}
$$

exist if and only if

$$
(0,-1)\notin\overline K,
\tag{27.211}
$$

where $\overline K$ is $K$ with all its limit points.

**Proof.** If (27.210) holds, it holds for limits, and at $(0,-1)$ it would say $-1\ge0$. Conversely, suppose that the point $P=(0,-1)$ lies outside $\overline K$, which is again a convex cone. Let $P^*$ be the point of $\overline K$ nearest to $P$. It exists because $\overline K$ is closed and contains the origin, so only points no farther from $P$ than the origin compete. Put $N=P^*-P$, which is not zero. For each $g$ in $\overline K$ and $t\ge0$ the point $P^*+tg$ lies in $\overline K$, so $|N+tg|^2\ge|N|^2$; hence $N\cdot g\ge0$. The points $(1+t)P^*$ with $t\ge-1$ also lie in $\overline K$, so $N\cdot P^*=0$. Therefore $N\cdot P=N\cdot(P^*-N)=-|N|^2<0$. Write $N=(-d,c)$. Then $cy-d\cdot x\ge0$ on $\overline K$, and its value at $(0,-1)$ is $-c<0$. So $c>0$, and $\ell=d/c$ serves. $\square$

Closedness is where finite and infinite part ways.

**Lemma** (this book's step). If $K$ consists of all sums $\sum_k\lambda_kg_k$ with $\lambda_k\ge0$ of finitely many vectors $g_k$, then $K$ is closed.

**Proof.** Suppose the vectors that carry positive coefficients in a sum are linearly dependent: $\sum_ka_kg_k=0$ with at least one $a_k>0$. Let $t$ be the smallest of the ratios $\lambda_k/a_k$ with $a_k>0$. Replacing each $\lambda_k$ by $\lambda_k-ta_k$ keeps the sum, keeps every coefficient nonnegative and makes at least one of them zero. After finitely many such steps only independent vectors are left. So $K$ is the union of the cones of the independent subfamilies, and there are finitely many of these. In the cone of one independent subfamily the coefficients are linear functions of the point, hence continuous on the span of the subfamily. A limit of points of this cone lies in the span, which is closed, and its coefficients are limits of nonnegative numbers. So each of these cones is closed, and so is their finite union. $\square$

For finitely many pairs, then, (27.211) is the statement of equilibrium itself: Gibbs's conclusion follows. With infinitely many it can fail. As a model, take one total $x$ and the changes $(1/k,\,-1)$ for $k=1,2,3,\ldots$. Every sum of them with nonnegative coefficients, not all zero, has $x>0$, so no permitted change lowers the energy at $x=0$. Yet (27.210) would need $-1\ge\ell/k$, that is $\ell\le-k$, for every $k$. No constant exists. The point $(0,-1)$ is the limit of the changes. The question is of the same kind as the attainment of a minimum in §27.2.

The difficulty arises for constants that no existing part fixes. When every substance is an actual component somewhere, $T$, $p$ and $\mu_i^*$ are given by (27.194) and (27.197), and (27.208) checks each new body directly, within the bulk model. Once the constants exist, (27.210) applied to the changes of an existing part returns $T_a=T$, $p_a=p$ and (27.197), Gibbs's (50) and (51).[^274-26]

#### 9. Second order: the stability of a phase

The equalities above leave open whether a uniform phase survives small changes. Gibbs takes up this question of *continuous changes of phase* after his chapter on the fundamental functions. His result, in italics on p. 163:[^274-27]

> “[*T*]*he stability of any phase in regard to continuous changes depends upon the same conditions in regard to the second and higher differential coefficients of the density of energy regarded as a function of the density of entropy and the densities of the several components, which would make the density of energy a minimum, if the necessary conditions in regard to the first differential coefficients were fulfilled.*”

**Why densities.** Let $y=(s,\rho_1,\ldots,\rho_n)$ be entropy and masses per unit volume, and $e(y)$ the energy per unit volume, twice continuously differentiable. Let $\Lambda$ be its matrix of second derivatives, of size $n+1$. The energy $U(S,V,m)$ has a matrix of size $n+2$, and that one is singular in every phase: the first derivatives do not change when the sample is enlarged, so

$$
\begin{gathered}
\left(\frac{\partial^2U}{\partial X_A\,\partial X_B}\right)X_B=0,\\
X=(S,V,m_1,\ldots,m_n),
\end{gathered}\tag{27.212}
$$

summed over $B$. Holding the volume fixed removes this direction.

**Theorem (second-order test).** (a) If $\Lambda$ is positive definite on a convex region $\Gamma$ of densities, then a volume with densities $y\in \Gamma$ has less energy than any division of it into finitely many parts with densities in $\Gamma$ and the same totals, unless all parts have the density $y$. (b) Let $y$ be an interior point of the region where $e$ is defined, so that every density can be varied with both signs. If some direction $w$ has $w^{\sf T}\Lambda w<0$, a division lowers the energy.

**Proof.** (a) A positive definite matrix of second derivatives makes $e$ strictly convex on $\Gamma$. With volume fractions $f_a$ and $\sum_af_ay_a=y$,

$$
\sum_af_a\,e(y_a)\ \ge\ e(y),
\tag{27.213}
$$

with equality only if all $y_a=y$. (b) Cut the volume $V$ in halves with densities $y\pm\varepsilon w$. The totals are unchanged and

$$
\begin{gathered}
\Delta U=\tfrac{V}{2}\big[e(y+\varepsilon w)\\
{}+e(y-\varepsilon w)-2e(y)\big]\\
=\tfrac{V\varepsilon^2}{2}\,w^{\sf T}\Lambda w+o(\varepsilon^2)<0.\qquad\square
\end{gathered}\tag{27.214}
$$

So $\Lambda\ge0$ (no negative direction) is necessary and $\Lambda>0$ near the phase is sufficient, within the bulk model. When $\Lambda$ has a zero direction and no negative one, second derivatives decide nothing: $e=y^4$ and $e=-y^4$ agree to second order at zero.

**Gibbs's differences.** Strict convexity implies that the gradient and the displacement of any two phases have a positive scalar product. That is his (171), at fixed volume:[^274-28]

$$
\Delta T\,\Delta s+\sum_i\Delta\mu_i\,\Delta\rho_i>0 .
\tag{27.215}
$$

Proof: add $e(y'')>e(y')+\nabla e(y')\cdot(y''-y')$ to the same inequality with the two states exchanged.

**Gibbs's determinants.** He writes $R_{n+1}$ for the determinant of $\Lambda$, $R_n$ for what remains after erasing the last row and column, and so on down to $R_1=\partial^2e/\partial s^2$. His entries are derivatives of the energy in entropy and masses at fixed volume $v$, so that his matrix is $\Lambda/v$ and his rate is $d\mu_n/dm_n$, with the same signs. These $R_k$ are determinants, and no relation to the gas constant is meant. From the linear equations for $dT,d\mu_1,\ldots$ he obtains that, with the temperature and the earlier potentials held, the next potential grows with its density at the rate $R_{k+1}/R_k$.[^274-29]

**Theorem (leading minors).** A symmetric matrix $\Lambda$ of size $n+1$ is positive definite if and only if $R_1,\ldots,R_{n+1}$ are positive. Then $R_{k+1}/R_k$ is the derivative just described.

**Proof.** Write the matrix of size $k+1$ as $\Lambda_k$ bordered by a column $b$ and a corner $c$, and assume $\Lambda_k$ positive definite. For a vector $(u,w)$,

$$
\begin{gathered}
u'=u+\Lambda_k^{-1}bw,\\
(u,w)\,\Lambda_{k+1}\,(u,w)^{\sf T}\\
{}=u'^{\sf T}\Lambda_k\,u'+\Delta_{k+1}w^2,\\
\Delta_{k+1}=c-b^{\sf T}\Lambda_k^{-1}b\\
{}=R_{k+1}/R_k .
\end{gathered}\tag{27.216}
$$

The determinant identity $R_{k+1}=R_k\Delta_{k+1}$ follows from the same change of variables, which has determinant 1. So $\Lambda_{k+1}$ is positive definite if and only if $\Lambda_k$ is and $R_{k+1}/R_k>0$; induction from $R_1$ proves the equivalence. Holding the first $k$ conjugates fixed means $\Lambda_k\,du+b\,dw=0$, whence

$$
\begin{gathered}
d\left(\frac{\partial e}{\partial y_{k+1}}\right)=b^{\sf T}du+c\,dw\\
=\Delta_{k+1}\,dw .\qquad\square
\end{gathered}\tag{27.217}
$$

The first condition is the heat capacity. Since $\partial e/\partial s=T$ and $C_V=TV\,(\partial s/\partial T)_\rho$,

$$
\begin{gathered}
R_1=\frac{\partial^2e}{\partial s^2}=\frac{TV}{C_V}>0\\
\quad\Longleftrightarrow\quad C_V>0\qquad(T>0).
\end{gathered}\tag{27.218}
$$

**A misprint that matters.** The first print gives (168) and (169) with densities held fixed where potentials are meant, and the errata on p. 248 correct them: in (168) “for $m_1$ read $\mu_1$”, and in (169) likewise for $m_1,\ldots,m_{n-1}$.[^274-30] As first printed, each condition after (166) holds the temperature and the other quantities of substance fixed. That tests each substance together with the entropy and no two substances against each other. The matrix

$$
\Lambda=\begin{pmatrix}1&0&0\\0&1&2\\0&2&1\end{pmatrix},\qquad R_1=1,\ R_2=1,\ R_3=-3,
$$

passes the test as first printed, since all its diagonal entries are positive and the entropy couples to nothing. It is indefinite: $(0,1,-1)$ gives $-2$. The corrected conditions catch it at $R_3$.

**The necessary form.** For stability Gibbs requires that no minor formed by erasing corresponding rows and columns be negative, nor any diagonal element. All principal minors are needed, not the leading ones alone: the matrix with diagonal $0,-1$ has leading minors $0$ and $0$ and a negative direction.

**Theorem.** A symmetric $\Lambda$ has no negative direction if and only if all its principal minors are nonnegative.

**Proof.** A principal submatrix of such an $\Lambda$ has no negative eigenvalue, so its determinant is nonnegative. Conversely, for $\varepsilon>0$ the determinant of any principal submatrix of $\Lambda+\varepsilon I$, of size $N$, is $\varepsilon^N$ plus powers of $\varepsilon$ times sums of principal minors of $\Lambda$. It is positive. By the leading-minor theorem $\Lambda+\varepsilon I$ is positive definite; let $\varepsilon\to0$. $\square$

**The limit of stability.** It separates stable from unstable phases. Gibbs gives its equation as $R_{n+1}=0$, and says that if one of the derivatives of the kind $R_{n+1}/R_n$ vanishes there, “all such will in general have the same value”.[^274-31] The words “in general” can be made exact.

**Theorem.** Let $\Lambda$ have no negative direction and exactly one zero direction $w$. Let $({\rm adj}\,\Lambda)_{ii}$ be the minor obtained by erasing row and column $i$. Then there is a number $c>0$ with

$$
\begin{gathered}
{\rm adj}\,\Lambda=c\,w\,w^{\sf T},\\
({\rm adj}\,\Lambda)_{ii}=c\,w_i^2,
\end{gathered}\tag{27.219}
$$

so that for every $i$ with $w_i\ne0$ the derivative of $\partial e/\partial y_i$ with the other conjugates fixed, $\det \Lambda/({\rm adj}\,\Lambda)_{ii}$, is zero.

**Proof.** Here ${\rm adj}\,\Lambda$ is the matrix of cofactors, with $\Lambda\,{\rm adj}\,\Lambda=(\det \Lambda)I=0$. Its columns lie along $w$, and it is symmetric, so it equals $c\,ww^{\sf T}$. It is not zero because $\Lambda$ has rank $n$, and its diagonal entries are principal minors, so $c>0$. If $w_i\ne0$, the block without $i$ is positive definite and (27.216), with $i$ placed last, gives $\det \Lambda/({\rm adj}\,\Lambda)_{ii}=0$. $\square$

“In general” means $w_i\ne0$. If a component of $w$ vanishes, the corresponding quantity need not level off: for $e=\tfrac12y_1^2$ in two variables, with matrix diagonal $1,0$, $\partial e/\partial y_1=y_1$ still grows at the rate 1. A vanishing determinant does not by itself say whether the phase is stable; that takes higher terms, as at the critical point of §27.2.

**Heat alone, in numbers.** Two portions at a common temperature $T$, with fixed volumes and masses, exchange the energy $q$. With constant heat capacities $C_A,C_B$,

$$
\begin{gathered}
\Delta S_{\rm total}\\
=-\frac{q^2}{2T^2}\left(\frac1{C_A}+\frac1{C_B}\right)+o(q^2).
\end{gathered}\tag{27.220}
$$

The first-order term vanishes by the equality of temperatures, and the second is negative because both capacities are positive. For $C_A=200\ {\rm J/K}$, $C_B=300\ {\rm J/K}$, $T=300\ {\rm K}$ and $q=10\ {\rm J}$ it is $-1/216000\ {\rm J/K}$.[^274-15]

### Consequence

The criterion of p. 109 now reads as a list. Parts that can exchange heat, volume and a substance in both directions have equal $T$, $p$ and potential. One-way exchange gives an inequality. A wall that passes some substances equalizes their potentials and leaves the pressures free. A permitted reaction adds $\sum_j\nu_j\mu_j=0$; a blocked one adds nothing. A new body is excluded when $\Phi\ge0$, and a phase resists small changes when the matrix of $e$ is positive definite.

The limits are those of the premises. Surfaces are neglected. Gravity, electric charge and unequal stresses in solids are set aside on p. 115 and treated later in the memoir; a surface term would change the identity of heading 7.[^274-34] Sufficiency rests on the second law and, where states tie, on a premise about the substance; necessity rests on the premise that a permitted gain of entropy takes place. The potentials themselves are fixed only up to the choice of the zeros of energy and entropy, since, in Gibbs's words, “it is only differences of energy and of entropy that can be measured”.[^274-32]

One obstacle remains for use. A potential in (27.190) is a derivative at fixed entropy and volume, and a laboratory holds temperature and pressure. The sheet that carries the determinant (173), on p. 169, is dated January 1876, a sheet date and not a date of issue.[^274-34] The question for the next section is which function of temperature, pressure and masses gives the same potentials.

## 27.5 Paris, 1869, and New Haven, 1876. What one function can tell us

### Situation

On Monday 18 October 1869 the Paris Academy of Sciences received the author's extract of a memoir on fluids by F. Massieu. The extract defines a function of the volume and the temperature of one kilogram of a body, and says what the function is good for:[^275-1]

> J’appelle cette fonction *fonction caractéristique du corps* : en effet, lorsqu’elle est connue, on peut en tirer toutes les propriétés du corps que l’on considère dans la thermodynamique ; d’abord, on en déduit immédiatement les expressions de U et de p en fonction des variables indépendantes ; ces expressions peuvent être portées dans la relation (2), qui devient alors

In this book's translation: “I call this function the *characteristic function of the body*: indeed, when it is known, one can draw from it all the properties of the body that are considered in thermodynamics; first, one deduces from it immediately the expressions of U and of p as functions of the independent variables; these expressions can be carried into relation (2), which then becomes”. Here U is the internal energy and p the pressure.

A kilogram of water at the boil shows why the choice of variables matters. Give its temperature and its pressure. How much of the kilogram is steam? Heat supplied at constant pressure turns water into steam while both readings stay where they were. The two readings do not fix the state. The volume does. If a fraction $x$ by mass has evaporated, the volume per kilogram is $(1-x)v_l+xv_g$, with $v_l$ and $v_g$ the specific volumes of the saturated liquid and vapor, and this determines $x$ wherever $v_l\ne v_g$. A function of the volume and the temperature can therefore describe the boiling kettle, and a function of the pressure and the temperature has something left to say.

Massieu gave one function of each kind. Which functions of which variables contain the whole behavior of a body, and what happens to the information when one variable is exchanged for another? For a body whose composition can change there is a further question. A salt solution in contact with water vapor and salt crystals can take up water from the vapor or salt from the crystals. The two additions can raise the weight of the solution by the same amount and have different effects. What derivatives of one function tell them apart?


<figure id="fig27-22" class="fig gallery">
<a href="img/massieu-functions-1869.jpg"><img src="img/massieu-functions-1869.jpg" alt="Massieu’s note of 18 October 1869 (Comptes rendus 69, p. 859). Equation (5) is the differential of the characteristic function of volume and temperature. His factor A turns work into units of heat." width="1205" height="1714"></a>
<figcaption><strong>Fig. 27.22.</strong> Massieu’s note of 18 October 1869 (Comptes rendus 69, p. 859). Equation (5) is the differential of the characteristic function of volume and temperature. His factor A turns work into units of heat. <a href="https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=865">Internet Archive</a></figcaption>
</figure>
#### The author of the two functions

François-Jacques-Dominique Massieu was born at Vatteville, in the department then called Seine-Inférieure, on 4 August 1832, according to the notice that E. Nivoit printed in the *Annales des mines* in 1897. He entered the École Polytechnique in 1851 and went on to the School of Mines. On 19 August 1861 he defended two theses at the Sorbonne, one on the integrals of problems of mechanics and one on double refraction, before Lamé, Delaunay and Puiseux. From October 1861 he served at Rennes as the mining engineer of the district and taught geology and mineralogy at the Faculty of Sciences, where a decree of 13 August 1864 made him professor. When the two notes on thermodynamics appeared in 1869, their author was thus a professor of mineralogy and geology and a state mining engineer. Nivoit thinks it probable that a colleague at Rennes, Athanase Dupré, who had published a series of papers on the mechanical theory of heat, encouraged him to take up the subject. Massieu left Rennes for a post in Paris in 1886, became inspector general of mines in December 1887, and died on 5 February 1896.[^275-2]

The extract of October 1869 names three members of the Academy to judge the memoir: Combes, Regnault and Bertrand. Five weeks later, on Monday 22 November, a second note, “présentée par M. Combes” (presented by Combes), showed how to build both functions directly from the energy and the entropy.[^275-3] Bertrand's report for the three was printed in the issue of 25 July 1870, under the title of the memoir, *Mémoire sur les fonctions caractéristiques des divers fluides et sur la théorie des vapeurs* (memoir on the characteristic functions of various fluids and on the theory of vapors). It recommended approval and printing in the Academy's collection of memoirs by outside authors, and the Academy adopted the conclusion. The report says of the first part:[^275-4]

> Quoique cette première partie du Mémoire de M. Massieu ne contienne aucun principe théorique nouveau, et qu’elle se résume dans l’expression plus simple et plus élégante de deux théorèmes très-connus, nous n’hésitons pas à la déclarer très-digne de l’approbation de l’Académie ; l’introduction de la fonction caractéristique dans les formules qui résument toutes les conséquences possibles des deux théorèmes fondamentaux, semble, pour la théorie, un service analogue et presque équivalent à celui qu’a rendu M. Clausius, lorsqu’il a donné au théorème de Carnot l’expression si élégante et si lumineuse qui le rattache à la fonction nommée par lui entropie.

In this book's translation: “Although this first part of Mr Massieu's memoir contains no new theoretical principle, and although it comes down to a simpler and more elegant expression of two very well-known theorems, we do not hesitate to declare it very worthy of the Academy's approval; the introduction of the characteristic function into the formulas that sum up all the possible consequences of the two fundamental theorems seems to be, for the theory, a service analogous and almost equivalent to the one that Mr Clausius rendered when he gave Carnot's theorem the expression, so elegant and so illuminating, that attaches it to the function he named entropy.”

The report also shows that the functions changed between the extract and the judgment. The formulas that it prints as the simplest ones, “définitivement adoptées par M. Massieu” (definitively adopted by Mr Massieu), use $H=TS-U$, with $dH=S\,dt+Ap\,dv$. Here $S$ is the entropy, $T$ the absolute temperature, $t$ the centigrade temperature and $A$ the factor that converts work into heat units. In the letters of this chapter that $H$ is the negative of the Helmholtz energy. It has nothing to do with the enthalpy, which this section also writes $H$. A historical account of 2017 says that Massieu made the replacement on Bertrand's advice. The same account gives the printed memoir as 92 pages, published in 1876.[^275-5]

#### The credit that Gibbs printed

In the first part of *On the Equilibrium of Heterogeneous Substances*, in 1876, Gibbs attached a footnote to the sentence that other equations besides the one for the energy can contain everything about a substance:[^275-6]

> M. Massieu (Comptes Rendus, T. lxix, 1869, p. 858 and p. 1057) has shown how all the properties of a fluid “which are considered in thermodynamics” may be deduced from a single function, which he calls a characteristic function of the fluid considered. In the papers cited, he introduces two different functions of this kind; viz., a function of the temperature and volume, which he denotes by $\psi$, the value of which in our notation would be $(-\varepsilon+t\eta)/t$ or $-\psi/t$; and a function of the temperature and pressure, which he denotes by $\psi'$, the value of which in our notation would be $(-\varepsilon+t\eta-pv)/t$ or $-\zeta/t$. In both cases he considers a constant quantity (one kilogram) of the fluid, which is regarded as invariable in composition.

Gibbs's $\varepsilon,\eta,v$ are the energy, entropy and volume, and his $t$ is the absolute temperature. The last sentence of the note marks the difference between the two authors: Massieu's kilogram keeps its composition. In the abstract of his paper that Gibbs wrote for the *American Journal of Science* in December 1878, he added a judgment of priority, with a stated limit: “M. Massieu appears to have been the first to solve the problem of representing all the properties of a body of invariable composition which are concerned in reversible processes by means of a single function.”[^275-7] The extension to a body whose composition varies is the subject of the pages that follow. The equivalence of Massieu's functions with two of Gibbs's is a matter of algebra, shown in part 6 below. It does not show that Gibbs used Massieu's notes to find his own functions.


<figure id="fig27-23" class="fig gallery">
<a href="img/gibbs-massieu-note-p142.jpg"><img src="img/gibbs-massieu-note-p142.jpg" alt="Page 142 of the memoir (1876). Read the footnote at the foot of the page: Gibbs names Massieu as the author of functions of this kind." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.23.</strong> Page 142 of the memoir (1876). Read the footnote at the foot of the page: Gibbs names Massieu as the author of functions of this kind. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162">Internet Archive</a></figcaption>
</figure>
### Work

#### 1. Enlarging a sample without changing its state

**Status: exact for a homogeneous bulk phase with a differentiable energy.** Let $X=(S,V,m_1,\ldots,m_n)$ list the entropy, the volume and the masses of the independently variable components. Ignore surface energy and external fields, and let the pressure be the same in all directions. Gibbs begins the discussion with a statement about size:[^275-8]

> We know, however, *a priori*, that if the quantity of any homogeneous mass containing $n$ independently variable components varies and not its nature or state, the quantities $\varepsilon,\eta,v,m_1,m_2,\ldots m_n$ will all vary in the same proportion

For an energy $U(X)$ and an arbitrary factor $\lambda>0$ this reads

$$U(\lambda X)=\lambda\,U(X).\tag{27.241}$$

**Gibbs's argument.** Take his differential of the energy, his equation (86), which in our letters is $dU=T\,dS-p\,dV+\sum_i\mu_i\,dm_i$, with $\mu_i$ the potential of component $i$ in (27.190). “If we integrate (86), supposing the quantity of the compound substance considered to vary from zero to any finite value, its nature and state remaining unchanged”, he writes, the coefficients stay fixed and the integral is $U=TS-pV+\sum_i\mu_im_i$, his equation (93).[^275-9]

**The gap.** The path of integration starts at a sample of zero mass, where a temperature and a potential have no meaning, and the constancy of the coefficients along the path is used without proof.

**The modern proof, this book's step.** Suppose that $U$ is differentiable on a set of states that contains $\lambda X$ together with $X$. Differentiate (27.241) with respect to any entry $X_k$. The left side gives $\lambda\,(\partial U/\partial X_k)(\lambda X)$ and the right side gives $\lambda\,(\partial U/\partial X_k)(X)$. Cancel $\lambda$:

$$
\begin{gathered}
T(\lambda X)=T(X),\\
p(\lambda X)=p(X),\\
\mu_i(\lambda X)=\mu_i(X).
\end{gathered}\tag{27.241a}
$$

The intensive quantities are constant along the ray of enlargement. Now differentiate (27.241) with respect to $\lambda$ and set $\lambda=1$. The chain rule gives $\sum_kX_k\,\partial U/\partial X_k=U$, which is Euler's identity for a function of this kind:

$$U=TS-pV+\sum_i\mu_i m_i .\tag{27.241b}$$

No state of zero mass appears. The premise (27.241) is where the physics sits. A drop of liquid has a surface whose area grows as $\lambda^{2/3}$ and not as $\lambda$. A surface energy therefore spoils (27.241), and a term for it must be added to (27.241b). Gibbs treats surfaces later in his paper, and this section does not.

#### 2. Three subtractions

**Status: exact identities.** In his equations (87) to (92) Gibbs introduces three new quantities, $\psi=\varepsilon-t\eta$, $\chi=\varepsilon+pv$ and $\zeta=\varepsilon-t\eta+pv$. We call them by modern names, the Helmholtz energy $F$, the enthalpy $H$ and the Gibbs energy $G$. The name “free energy” is Helmholtz's, of 1882, and §27.8 takes it up. For $\chi$ Gibbs himself proposed a name. After showing that at constant pressure the increase of $\chi$ is the heat received, he wrote that it “may therefore be called the *heat function for constant pressure* (just as the energy might be called the heat function for constant volume)”. The words “enthalpy” and “Gibbs energy” are later.[^275-10]

Write $B$ for the material term $\sum_i\mu_i\,dm_i$. In $dU=T\,dS-p\,dV+B$, subtracting $d(TS)=T\,dS+S\,dT$ removes the entropy differential and leaves $-S\,dT$. Adding $d(pV)=p\,dV+V\,dp$ removes the volume differential and leaves $V\,dp$. Apply each operation separately and then both together:

$$
\begin{aligned}
F&=U-TS,\\ dF&=-S\,dT-p\,dV+B,\\
H&=U+pV,\\ dH&=T\,dS+V\,dp+B,\\
G&=U-TS+pV,\\ dG&=-S\,dT+V\,dp+B .
\end{aligned}\tag{27.242}
$$

There is a check here on the first printing. In the differential of $\psi$, his equation (88) on p. 142, the second material term is printed as $m_2\,dm_2$. Subtracting $d(TS)$ changes the thermal term alone, so the material term must still be $\mu_2\,dm_2$. The units confirm it: $\mu_2\,dm_2$ is an energy and $m_2\,dm_2$ is a mass squared. The reprint of 1906 has $\mu_2\,dm_2$.[^275-11]

#### 3. Is anything lost?

A subtraction such as $F=U-TS$ is easy to write. It is a different matter to say that the new function of the new variables contains the same information as the old function of the old ones. Gibbs states it for $\psi$: “If, then, $\psi$ is known as a function of $t,v,m_1,m_2,\ldots m_n$, we can find $\eta,p,\mu_1,\mu_2,\ldots\mu_n$ in terms of the same variables.” On the next page he lists five sets of variables, his (99) to (103), and concludes that an equation among the quantities of any one of the sets “is a fundamental equation, and any such is entirely equivalent to any other.” A *fundamental equation*, in his sense, is an equation from which the thermal, mechanical and chemical relations of the substance all follow.[^275-12]

**The gap.** Going back from $F(T,V,\mathbf m)$ to $U(S,V,\mathbf m)$ requires that $T$ can stand in place of $S$ as a variable, one value of the entropy for each temperature. The page does not examine when this is so.

**The modern proof, this book's step: the Legendre transform and its inverse.** The masses are fixed and not written. Instead of solving $U_S=T$ for $S$, define

$$F(T,V)=\inf_S\,\bigl[U(S,V)-TS\bigr].\tag{27.242a}$$

The symbol inf means the greatest lower bound, the value that the bracket comes as close to as one likes without going below it. This definition needs no derivative. The operation is now called a Legendre transformation, up to sign conventions. The claim is that, if $U$ is a convex function of $S$ on an open interval, then for every $S$ in the interval

$$
\begin{gathered}
U(S,V)\\
=\sup_T\,\bigl[F(T,V)+TS\bigr],
\end{gathered}\tag{27.242b}
$$

where sup is the least upper bound. Proof. By (27.242a), $F(T,V)\le U(S,V)-TS$ for every $T$ and every $S$, so the right side of (27.242b) cannot exceed $U$. For the other direction fix a state $S_0$. Convexity means that the slope $[U(S,V)-U(S_0,V)]/(S-S_0)$ does not decrease as $S$ grows. Every slope taken from the left of $S_0$ is therefore no larger than every slope taken from the right, and a number $T_0$ lies between them. It gives a supporting line, $U(S,V)\ge U(S_0,V)+T_0(S-S_0)$ for all $S$ in the interval. So the infimum in (27.242a) at $T=T_0$ is reached at $S_0$, $F(T_0,V)=U(S_0,V)-T_0S_0$, and the supremum in (27.242b) reaches $U(S_0,V)$. ∎

So nothing is lost: from $F$ one gets $U$ back, at every entropy of the interval, with a corner in $U$ allowed.

Two further facts follow. First, $F$ is the infimum of functions $U(S,V)-TS$ that are each linear in $T$. An infimum of linear functions is concave, so $F$ is a concave function of $T$. Second, suppose that $U$ is twice continuously differentiable in $S$ with $U_{SS}>0$, and that $T=U_S$ has the solution $S^*(T)$. The inverse function theorem makes $S^*$ differentiable with $dS^*/dT=1/U_{SS}$. In $F=U(S^*,V)-TS^*$ the terms with $dS^*/dT$ cancel, so $F_T=-S^*$, and one more derivative gives

$$F_{TT}=-\frac1{U_{SS}} .\tag{27.242c}$$

Since $U_{SS}=(\partial T/\partial S)_V=T/C_V$, with $C_V$ the heat capacity at fixed volume, (27.242c) says $F_{TT}=-C_V/T$. A positive heat capacity is the same statement as convexity of $U$ in $S$ and concavity of $F$ in $T$.

**When a change of variables is possible.** At fixed masses let $U$ be twice continuously differentiable. To replace $S$ by $T=U_S$ with $V$ fixed, $U_{SS}\ne0$ suffices for a smooth local inverse. To replace $V$ by $p=-U_V$ at fixed $S$, $U_{VV}\ne0$ suffices. For both replacements together the test is

$$
\begin{aligned}
&\frac{\partial(T,p)}{\partial(S,V)}\\
&=\det\begin{pmatrix}
U_{SS}&U_{SV}\\
-U_{VS}&-U_{VV}
\end{pmatrix}\\
&=U_{SV}^2-U_{SS}U_{VV}\ne0 .
\end{aligned}\tag{27.243}
$$

Within such a branch each coefficient in (27.242) is a partial derivative with the other variables of that function held fixed:

$$\begin{aligned}
S&=-F_T,&p&=-F_V,\\
T&=H_S,&V&=H_p,\\
S&=-G_T,&V&=G_p,
\end{aligned}\tag{27.243a}$$

where $F=F(T,V,\mathbf m)$, $H=H(S,p,\mathbf m)$ and $G=G(T,p,\mathbf m)$. In particular $U=G-TG_T-pG_p$. This is a local statement. Two distant branches can have the same $T$ and $p$.

**What is lost without convexity.** The right side of (27.242b) is built from straight lines that lie below the function: for each slope $T$, $F(T,V)$ is the highest intercept such a line can have. The supremum is therefore the upper boundary of all those lines. For a function of one variable on an open interval, with at least one straight line below it, this boundary is the envelope $f$ of §27.2, the least energy of mixtures with a given mean. The reason is short. The envelope is convex and does not exceed the function; each line below the function also lies below the envelope, because a mixture of points above a line stays above it; and at each interior point the envelope, being convex, has a supporting line. A convex function is returned unchanged. A function with a hump comes back with the hump replaced by a straight segment.

The constructed surface (27.77) of §27.2 shows it. In scaled units it is $u(s,v)=20s-10v+7+[s-(2+v/2)]^2+q(v)$, with $q(v)=(v-1)^2(v-3)^2$. It is convex in $s$, so the transform in $s$ loses nothing:

$$
\begin{gathered}
F(T,v)=(20-T)\Bigl(2+\frac v2\Bigr)\\
{}-\frac{(T-20)^2}4-10v+7+q(v)
\end{gathered}
$$

for $18\le T\le22$, the temperatures of the surface. At $T=20$ this is $F=7-10v+q(v)$, which is not convex in $v$: at $v=2$ it is $-12$, and the straight line between its values $-3$ at $v=1$ and $-23$ at $v=3$ passes through $-13$. Now transform the volume too, $G(T,p)=\min_v\,[F(T,v)+pv]$. At $T=20$ and $p=10$ the minimum is $7$ and is reached at both $v=1$ and $v=3$. Going back, $\sup_p[G(20,p)-pv]$ for $1\le v\le3$ cannot be less than $7-10v$, the value from $p=10$. It cannot be more, since $G(20,p)$ is at most the matching mixture of $F+pv$ at $v=1$ and at $v=3$, which is $7-10v+pv$. So the double transform returns $7-10v$ on the whole interval. The whole hump, its unstable middle with $-12$ at $v=2$ and its two metastable sides, is gone. What remains is the straight segment along which two phases mix.

**Coexistence seen from $T$ and $p$.** For $m$ kilograms of water and steam at a point of the boiling curve, $g_l=g_v$, where $g$ is the Gibbs energy per kilogram of each branch. Then $G=m_lg_l+m_vg_v=m\,g$ does not depend on how the mass is divided, while the volume $m_lv_l+m_vv_g$ and the entropy do. This is the opening question in the language of $G$. The information is in the corners. Suppose that the two branches are smooth near the curve, and that the stable state has $G=m\min(g_l,g_v)$. Below the boiling pressure the vapor branch is lower, above it the liquid branch, so that

$$
\begin{aligned}
&\left(\frac{\partial (G/m)}{\partial p}\right)_{T}\\
&{}=\begin{cases}v_g&\\\quad\text{just below the boiling pressure,}\\ v_l&\\\quad\text{just above it,}\end{cases}\\[4pt]
&\left(\frac{\partial (G/m)}{\partial T}\right)_{p}\\
&{}=\begin{cases}-s_l&\\\quad\text{just below the boiling temperature,}\\ -s_g&\\\quad\text{just above it,}\end{cases}
\end{aligned}
$$

with $s_l,s_g$ the specific entropies. The two slopes give the two ends of the coexistence segment, and every volume between them belongs to one mixture. The function $G(T,p)$ keeps the end points and the latent heat $T(s_g-s_l)$ per kilogram. The fraction $x$ is not a function of $T$ and $p$, and needs the volume or the entropy. On the constructed surface the corners are slopes $3$ and $1$ in $p$, and $-5/2$ and $-7/2$ in $T$.

**What is not a fundamental equation?** Gibbs adds a footnote. Compare an equation among $\varepsilon,\eta,v$ and the masses with one among $\varepsilon,t,v$ and the masses. Since $t$ is a derivative of the energy, “the second equation may evidently be derived from the first. But the first equation cannot be derived from the second”.[^275-13]

**This book's step** supplies the freedom that is left. Let $U(T,V)$ be known. Any admissible $F$ obeys $U=F+TS=F-TF_T=-T^2\,\partial(F/T)/\partial T$. If $F_1$ and $F_2$ give the same $U$, then $\partial[(F_1-F_2)/T]/\partial T=0$, so $F_1-F_2=-T\,g(V)$ with $g$ an arbitrary function of the volume alone. The two bodies have entropies that differ by $g(V)$ and pressures that differ by $T\,g'(V)$. The ideal gas is the example. Take $n$ moles with a constant heat capacity $C_V$ at fixed volume, so $U=C_V(T-T_0)$ for a chosen zero at $T_0$. With $g=nR\log(V/V_0)$ one gets $p=nRT/V$, where $R$ is the gas constant. With $g=nR\log[(V-b)/V_0]$ one gets $p=nRT/(V-b)$, a gas whose molecules exclude a volume $b$, with the same $U(T,V)$. With $g=0$ one gets a body with zero pressure. The energy as a function of $T$ and $V$ does not decide among them.

#### 4. Holding temperature and pressure while transferring salt

**Status: exact, where the derivatives exist.** Keep all masses except $m_i$ fixed. Reading the coefficient of $dm_i$ in $dU$ and in each line of (27.242) gives the same potential under four different constraints:

$$\begin{aligned}
\mu_i&=\left(\frac{\partial U}{\partial m_i}\right)_{S,V}
=\left(\frac{\partial F}{\partial m_i}\right)_{T,V}\\
&=\left(\frac{\partial H}{\partial m_i}\right)_{S,p}
=\left(\frac{\partial G}{\partial m_i}\right)_{T,p} .
\end{aligned}\tag{27.244}$$

These are Gibbs's equations (104), where, as he says, “the subscript letters denote the quantities which remain constant in the differentiation”.[^275-14] For the solution in the Situation the last form is the useful one, because a solution on a bench is held at the temperature and pressure of the room. Transfer a small mass $dm_i>0$ of component $i$ from a donor to a recipient at the same $T$ and $p$. To first order the total Gibbs energy changes by $(\mu_{i,\rm recipient}-\mu_{i,\rm donor})\,dm_i$. Water passing between solution and vapor tests one equality of potentials, and salt passing between solution and crystal tests another. These are the two derivatives that tell the two additions apart.

**Moles.** With $m_i$ in kilograms, $\mu_i$ is in joules per kilogram. If amounts are read in moles $n_i$, with molar masses $M_i$, then $dm_i=M_i\,dn_i$ and

$$\mu_i^{\rm mol}=\left(\frac{\partial G}{\partial n_i}\right)_{T,p}=M_i\,\mu_i ,\tag{27.244a}$$

in joules per mole. Chapters that count in moles write $\mu_i$ for this quantity.

**Volume and entropy per added unit.** The potential is one of several *partial quantities*. At fixed $T$ and $p$ define the partial volume and the partial entropy per kilogram of component $i$. Suppose that $G$ is twice continuously differentiable, so that the order of differentiation does not matter. Then $\partial^2G/\partial m_i\,\partial p$ and $\partial^2G/\partial p\,\partial m_i$ agree, and likewise for $T$:

$$
\begin{gathered}
\bar V_i=\left(\frac{\partial V}{\partial m_i}\right)_{T,p}\\
=\left(\frac{\partial\mu_i}{\partial p}\right)_{T},\\
\bar S_i=\left(\frac{\partial S}{\partial m_i}\right)_{T,p}\\
=-\left(\frac{\partial\mu_i}{\partial T}\right)_{p},\\
V=\sum_im_i\bar V_i,\\
S=\sum_im_i\bar S_i,
\end{gathered}\tag{27.244b}
$$

with the masses held fixed in the derivatives of $\mu_i$. The two sums are Euler's identity again: at fixed $T$ and $p$, doubling every mass doubles $V$ and $S$. Dissolving a little salt in much water adds $\bar V_{\rm salt}$ per kilogram of salt to the volume. This is not in general the volume of a kilogram of crystals, and nothing above requires it to be positive.

#### 5. One relation too many for free potentials

**Status: exact for a homogeneous bulk phase.** Write $C=\sum_i\mu_im_i$. Putting (27.241b) into the three definitions gives Gibbs's equations (94) to (96) in our letters:

$$
\begin{gathered}
F=-pV+C,\qquad\\
H=TS+C,\qquad\\
G=C .
\end{gathered}\tag{27.245}
$$

For one substance of mass $m$, $G/m=\mu=u-Ts+pv$, with lower-case letters per unit mass. This is the intercept of the tangent plane of §27.2. For a solution it is the whole sum that gives $G$.

Now differentiate $G=C$ completely. It gives $dG=B+\sum_im_i\,d\mu_i$. But (27.242) says $dG=-S\,dT+V\,dp+B$. Subtract:

$$S\,dT-V\,dp+\sum_i m_i\,d\mu_i=0 .\tag{27.246}$$

This is Gibbs's equation (97), obtained by him in the same way, from “the most general” differentiation of (93). It is now called the Gibbs–Duhem relation, a later name. The $n+2$ intensive quantities $T,p,\mu_1,\ldots,\mu_n$ cannot be chosen independently.[^275-15]

**A second proof, for fixed $T$ and $p$.** It shows where the term in the masses comes from. By (27.241a), at fixed $T$ and $p$ each $\mu_i$ is unchanged when all masses are multiplied by $\lambda$: it is a function of degree zero. Differentiating $\mu_i(T,p,\lambda\mathbf m)=\mu_i(T,p,\mathbf m)$ at $\lambda=1$ gives $\sum_jm_j\,\partial\mu_i/\partial m_j=0$. The second derivatives of $G$ are symmetric, $\partial\mu_i/\partial m_j=\partial\mu_j/\partial m_i$. Hence $\sum_jm_j\,\partial\mu_j/\partial m_i=0$ for every $i$, which is $\sum_jm_j\,d\mu_j=0$ for any change of composition at fixed $T$ and $p$. This proof needs $G$ twice continuously differentiable, which Gibbs's does not.

**One potential from the other.** Take a solution of water, component 1, and salt, component 2, with $z=m_2/(m_1+m_2)$ the mass fraction of salt. At fixed $T,p$ the relation reads $(1-z)\,d\mu_1+z\,d\mu_2=0$. Suppose that $\mu_2$ has a continuous derivative in $z$ on an interval of one homogeneous phase that contains $z_0$ and $z<1$. Then

$$
\begin{gathered}
\mu_1(z)=\mu_1(z_0)\\
{}-\int_{z_0}^{z}\frac{z'}{1-z'}\,\frac{d\mu_2}{dz'}\,dz' .
\end{gathered}\tag{27.246a}
$$

A measurement of the salt's potential over a range of concentrations gives the water's potential over the same range, up to the constant $\mu_1(z_0)$. An increase in the potential of one component goes with a decrease in that of the other. The two changes are in the inverse ratio of the masses, $d\mu_1/d\mu_2=-m_2/m_1$. The same integral is taken for dilute solutions in §30.2.

**The relation solved for the pressure.** Divide (27.246) by $V$:

$$dp=\frac SV\,dT+\sum_i\frac{m_i}V\,d\mu_i .\tag{27.247}$$

The first printing ends this formula, Gibbs's (98), with a second equality, “$=0$”. That would make every variation isobaric. A counterexample is a pure phase compressed at constant temperature: (27.246) gives $d\mu=(V/m)\,dp$, and a small positive rise of pressure is allowed. The reprint of 1906 drops the final equality. Its editors say that they made some corrections “without comment”, and the page does not show who made these two.[^275-16]

**Why a pressure can be a fundamental equation.** Gibbs concludes that there is a relation among $t,p,\mu_1,\ldots,\mu_n$ which, “if known, will enable us to find in terms of these quantities all the ratios of the $n+2$ quantities $\eta,v,m_1,m_2\ldots m_n$.” Wherever $(T,\mu_1,\ldots,\mu_n)$ can serve as independent coordinates, (27.247) gives $p_T=S/V$ and $p_{\mu_i}=m_i/V$. Divide (27.241b) by $V$ to recover the last density:

$$
\begin{gathered}
\frac SV=p_T,\qquad\frac{m_i}V=p_{\mu_i},\\
\frac UV=T\,p_T-p+\sum_i\mu_i\,p_{\mu_i} .
\end{gathered}\tag{27.248}
$$

The function $p(T,\mu_1,\ldots,\mu_n)$ gives all the extensive quantities per unit volume. One further datum, the volume of the sample, restores their scale.

#### 6. Massieu's two functions for one kilogram

We can now check the translation that Gibbs supplied in his footnote. The notation has a trap: Massieu's $\psi$ is not Gibbs's $\psi$. Massieu's has the dimensions of an entropy, and the subscript M marks it here. His kilogram has a fixed composition. He measured $U$ in heat units, so that work $p\,dv$ enters as $Ap\,dv$ with $A=1/424$. Here $v$ is the volume of the kilogram, $t$ the centigrade temperature and $T=273+t$ his absolute temperature, so that $dT=dt$.[^275-17]

**Massieu's argument, in his units.** Along reversible changes $T\,dS=dU+Ap\,dv$. In the variables $t,v$ write $U_t$ for the derivative at fixed $v$ and $U_v$ for that at fixed $t$. Then $S_t=U_t/T$ and $S_v=(U_v+Ap)/T$. The mixed derivatives of $S$ agree, therefore

$$\frac{U_{tv}}T=\frac{U_{vt}}T-\frac{U_v}{T^2}
+\partial_t\!\left(\frac{Ap}{T}\right) .\tag{27.249}$$

Cancel the mixed derivatives of $U$. What remains says $\partial_t(Ap/T)=\partial_v(U/T^2)$. This is the condition for the following expression to be an exact differential, locally:

$$
\begin{gathered}
d\psi_{\rm M}=\frac{U}{T^2}\,dt+\frac{Ap}{T}\,dv,\\
\psi_{\rm M}=S-\frac UT .
\end{gathered}\tag{27.250}
$$

The second equality is the form of the November note, and it follows from $d(S-U/T)=dS-dU/T+U\,dt/T^2$. From $\psi_{\rm M}$ one gets back $U=T^2(\psi_{\rm M})_t$, $Ap=T(\psi_{\rm M})_v$ and $S=\psi_{\rm M}+T(\psi_{\rm M})_t$, with the zeros chosen consistently. The gap that remains is the one of part 3: the equality of mixed derivatives gives a potential on a region without holes on which $t,v$ determine the state.

For his second pair of variables, $t,p$, Massieu put $U'=U+Apv$. Then $T\,dS=dU'-Av\,dp$, and

$$
\begin{gathered}
d\psi'_{\rm M}=\frac{U'}{T^2}\,dt-\frac{Av}{T}\,dp,\\
\psi'_{\rm M}=S-\frac{U'}T .
\end{gathered}\tag{27.251}
$$

Thus $U'=T^2(\psi'_{\rm M})_t$ at fixed pressure and $Av=-T(\psi'_{\rm M})_p$ at fixed temperature. In common units for heat and work, $A=1$, and (27.250) and (27.251) say

$$\psi_{\rm M}=-\frac FT,\qquad
\psi'_{\rm M}=-\frac GT .\tag{27.252}$$

This confirms Gibbs's footnote: his $-\psi/t$ and $-\zeta/t$, with $t$ absolute.

**The Gibbs–Helmholtz relation.** Differentiate $F/T$ at fixed volume and composition. The result is $F_T/T-F/T^2=-(TS+F)/T^2$, which is

$$\left(\frac{\partial(F/T)}{\partial T}\right)_{V,\mathbf m}=-\frac U{T^2}.\tag{27.252a}$$

The same step with $G$, at fixed pressure and composition, gives $-(TS+G)/T^2$ and therefore

$$\left(\frac{\partial(G/T)}{\partial T}\right)_{p,\mathbf m}=-\frac H{T^2}.\tag{27.252b}$$

These two relations are now called the Gibbs–Helmholtz relations, a later name. Their content was in print in 1869: the October extract gives $U=T^2\,\partial\psi_{\rm M}/\partial t$ and, for the second function, a differential whose coefficient of $dt$ is $U'/T^2$. In chemistry the relation is used for differences: applied to products and to reactants and subtracted, (27.252b) gives $\partial(\Delta G/T)/\partial T=-\Delta H/T^2$, so heats of reaction tell how $\Delta G/T$ changes with temperature.

**A check with Massieu's gas.** Let $k$ and $k'$ be the constant heat capacities of the kilogram at fixed pressure and at fixed volume. Massieu uses these letters in this order. Choose $U=S=0$ at $T_0,v_0$. In the November note he takes the gas to the volume $v$ at constant pressure, reaching the temperature $\Theta=T_0v/v_0$ by the law of ideal expansion, and then brings it to $T$ at fixed $v$. Integrating the reversible heat divided by the temperature along the two legs gives[^275-18]

$$
\begin{aligned}
S&=k\log(\Theta/T_0)\\ &\quad{}+k'\log(T/\Theta)\\
&=k'\log(T/T_0)\\ &\quad{}+(k-k')\log(v/v_0).
\end{aligned}\tag{27.253}
$$

The gas has $U=k'(T-T_0)$. Subtracting $U/T$ adds $-k'+k'T_0/T$ to (27.253). Differentiating the result at fixed volume and multiplying by $T^2$ returns $k'(T-T_0)$, as required. The volume derivative multiplied by $T$ gives $Ap=(k-k')T/v$. Consequently $\psi_{\rm M}-\psi'_{\rm M}=Apv/T=k-k'$ at the same state. Massieu remarks that, constants apart, the two functions are equal only if $Apv/T$ is a constant, “ce qui n’a lieu que pour les gaz” (which happens only for gases).[^275-19]

**Steam, and a word in the print.** On p. 860 two successive paragraphs begin “Pour les vapeurs surchauffées” (for superheated vapors). The first says that $p$ and $t$ are tied to each other, so that there is no reason to take them as independent variables or to look for a function $\psi'$. The second takes $p$ and $t$ as independent and gives a $\psi'$. Both cannot hold for one kind of vapor. Reading the first paragraph as *saturated* fits: it follows the formula for saturated vapors, at saturation the pressure is fixed once the temperature is given, and a change of the vapor fraction changes the volume while $p$ and $t$ stay, which is the opening question of this section. After the liquid is gone, the vapor can be heated further at the same pressure. The change of word is this book's inference. The October print reads “surchauffées” both times.[^275-20]


<figure id="fig27-24" class="fig drawn">
<a href="fig/tangent-intercept.svg"><img src="fig/tangent-intercept.svg" alt="Above, a rising curve U of S with a dashed tangent of slope 22 that meets the vertical axis at minus 19. Below, a falling curve F of T with the point (22, minus 19) and its dashed tangent of slope minus 4." width="600" height="925"></a>
<figcaption><strong>Fig. 27.24.</strong> Modern reconstruction. The constructed surface (27.77) at fixed volume v = 2. Above: the tangent to U at S = 4 has the slope T = 22 and meets the axis at F = −19. Below: that intercept, for each temperature, is F(T); its slope is minus the entropy. The polynomial is drawn beyond the range |y| ≤ 1 of (27.77). </figcaption>
</figure>
#### 7. Which test holds when the temperature is held?

The criteria of §27.4 compare states at the same entropy or at the same energy. A sample on a bench has neither fixed. What it has is the temperature of its surroundings.

**Isothermal work. Status: exact for reversible changes between states at one temperature.** Take a system that changes reversibly from state 1 to state 2 at constant temperature, delivering the work $W$ and receiving the heat $Q$. Then $U_2-U_1=Q-W$ and $Q=T(S_2-S_1)$, and subtraction gives

$$W=F_1-F_2 .\tag{27.253a}$$

This is Gibbs's (106) to (109). He notes that the temperature need not stay constant in between, provided that the heat or cold used comes from a source at the temperature of the end states. For a small change $-dF=\delta W$, and he concludes that “$-\psi$ is the force function of the system for constant temperature, just as $-\varepsilon$ is the force function for constant entropy.” A force function is what mechanics now calls minus a potential energy.[^275-21]

**Gibbs's test.** From this he concludes that “when a system has a uniform temperature throughout, the additional conditions which are necessary and sufficient for equilibrium may be expressed by”

$$(\delta F)_T\ge0 .\tag{27.253b}$$

This is his (111), with $F$ for $\psi$. Here $\delta$ is a virtual variation, a change that the constraints allow in thought. He then proves directly that (27.253b) says the same as his criterion (2), $(\delta U)_S\ge0$, on a state of uniform temperature.[^275-22] The proof has three moves. If some variation lowers $U$ at fixed $S$ and leaves the temperature uneven, letting heat pass from warm to cool parts raises the entropy, and cooling then brings it back to its old value with the energy still lower; so one may keep the temperature uniform. Among uniform states, differentiating $F=U-TS$ gives $\delta U-T\delta S=\delta F+S\,\delta T$, his (112). Finally, heating or cooling changes $S$ and $T$ while $\delta U-T\delta S=0$, so the restriction to fixed $S$ in one test and to fixed $T$ in the other can be dropped, and the two inequalities $\delta U-T\delta S\ge0$ and $\delta F+S\,\delta T\ge0$ are the same inequality.

**The gap.** The argument supposes that among the states of a given energy there is one of greatest entropy, and that heating or cooling at a fixed arrangement of matter changes both the entropy and the temperature.

**The modern proof, this book's step.** Let $U(S,X)$ be twice continuously differentiable, with $X$ the variables of arrangement, and $U_{SS}>0$. Then $T=U_S$ can be solved, locally, for a differentiable $S(T,X)$, and $F(T,X)=U-TS$ at $T=U_S$, and $dF=dU-T\,dS-S\,dT$. Since $dU=U_S\,dS+U_X\,dX=T\,dS+U_X\,dX$, this leaves $dF=-S\,dT+U_X\,dX$. So $F_X$ at fixed $T$ equals $U_X$ at fixed $S$: the first variations $(\delta F)_T$ and $(\delta U)_S$ along the same $\delta X$ are the same number. ∎

At the end of p. 147 Gibbs does the same for the temperature and the pressure together. For a mass of uniform temperature and pressure he writes $\zeta=\varepsilon-t\eta+pv$ and the condition $(\delta\zeta)_{t,p}\ge0$, his (117), that is $(\delta G)_{T,p}\ge0$, and says that its equivalence with (2) follows by considerations like those used for (111).[^275-23]

**A real change in contact with a bath. Status: a consequence of the second law under five stated conditions.** Gibbs's proof compares conditions of equilibrium. One can also ask what an actual, irreversible change can do. Take a closed sample. It exchanges heat with an ideal bath at $T_0>0$, a body so large that its temperature stays put and its own changes are reversible. It is under a constant external pressure $p_0$. Its beginning and end states are both at $T_0$ and $p_0$, with something inside that has changed, such as a phase or a composition. Expansion is the only work. The first law gives the heat that the sample receives, $Q=\Delta U+p_0\Delta V$. The bath loses it, so the entropy of sample and bath together changes by

$$
\begin{gathered}
\Delta S_{\rm total}\\
=\Delta S-\frac{\Delta U+p_0\Delta V}{T_0}\ge0 .
\end{gathered}\tag{27.253c}
$$

The inequality is the second law. Multiply by $-T_0$:

$$
\begin{gathered}
-T_0\Delta S_{\rm total}\\
=\Delta U+p_0\Delta V-T_0\Delta S\\
=\Delta G\le0 .
\end{gathered}\tag{27.254}
$$

The middle member equals $\Delta G$ because the end states are at $T_0$ and $p_0$. In between, the sample may be far from any uniform temperature or pressure. So under these conditions $G$ cannot rise.

A chosen set of numbers, not a measurement, shows the size. One kilogram of a supercooled liquid freezes at $T_0=263.15$ K and ordinary pressure. Suppose its latent heat is $334$ kJ, its melting point $T_m=273.15$ K, and the two phases have equal heat capacities, so that $\Delta H=-334$ kJ and $\Delta S=\Delta H/T_m$. Then $\Delta S=-1222.8$ J/K. The bath receives $334$ kJ and gains $1269.2$ J/K. The total is $+46.5$ J/K, and $\Delta G=-12.2$ kJ, which is $-T_0$ times it. The entropy of the sample falls, and $G$ falls too.

The same argument with a rigid vessel, $\Delta V=0$, and no other work needs no external pressure. The end states are at $T_0$ and the same volume, and

$$
\begin{gathered}
\Delta F=-T_0\Delta S_{\rm total}\le0\\
(T=T_0,\ V\ \text{fixed}).
\end{gathered}\tag{27.255}
$$

**Is a minimum enough? Status: sufficient under the same conditions.** Let $X$ be a state at $T_0,p_0$ whose $G$ is not larger than that of any state $Y$ that the constraints allow at $T_0,p_0$. Then for a change from $X$ to any such $Y$, (27.254) read as an identity gives

$$
\begin{gathered}
G(Y)\ge G(X)\ \text{ for all allowed }Y\\
\quad\Longrightarrow\quad
\Delta S_{\rm total}(X\to Y)\\
{}=-\frac{G(Y)-G(X)}{T_0}\le0 .
\end{gathered}\tag{27.256}
$$

An irreversible change raises the total entropy. So no irreversible change leads from $X$ to another allowed state: a minimum of $G$ is sufficient for equilibrium. The reverse needs one more premise, the one already named in §27.4. If some allowed $Y$ has $G(Y)<G(X)$, the second law permits the change and does not by itself make it happen. A mixture of hydrogen and oxygen can stay unchanged for a long time. Necessity holds if a permitted change that raises the total entropy does occur.

Three statements should be kept apart. Gibbs's variation proof says that two tests of equilibrium pick the same states. The bath argument (27.254) says what a real change may do. The minimum (27.256) is a test that is sufficient as it stands. Gibbs has a bath construction of his own, in a footnote on stability at p. 159: to study a fluid held at constant temperature, at constant pressure, or both, “we have only to suppose that there is enclosed in the same envelop with the given fluid another body (which cannot combine with the fluid)” whose fundamental equation is $\varepsilon=T\eta$, $\varepsilon=-Pv$ or $\varepsilon=T\eta-Pv$, and to apply the criteria for an isolated system to the whole. That extra body is a bath that keeps $T$ or $P$ fixed.[^275-24]

#### 8. A reaction at fixed temperature and pressure

**Status: exact where the species potentials exist.** Let a reaction change the amounts of species $j$ by $dn_j=\nu_j\,d\xi$, where the coefficient $\nu_j$ is positive for a product and negative for a reactant, and $\xi$ is the extent of the reaction. Suppose that $G(T,p,n_1,n_2,\ldots)$ is defined also for amounts that are not in chemical equilibrium, as it is when the reaction can be imagined frozen. With potentials per mole, (27.242) gives at fixed $T$ and $p$

$$dG=\Bigl(\sum_j\nu_j\mu_j\Bigr)d\xi .\tag{27.257}$$

If the reaction can run both ways from a state, a minimum of $G$ requires the bracket to vanish, $\sum_j\nu_j\mu_j=0$. This is the reaction condition (27.203), proved in §27.4 from the criterion for an isolated system. Here it is read off the Gibbs energy. If the reaction can run one way, say toward larger $\xi$, the condition at the end point is only $\sum_j\nu_j\mu_j\ge0$. Chapters 29 and 30 use both the condition and (27.252b).

### Consequence

Return to the solution. Gibbs's own example is “a solution composed of $a$ parts of water and $b$ parts of a salt which is in contact with vapor of water and crystals of the salt”. For its equilibrium, he says, the value of $\zeta$ for the quantity $a+b$ of the solution must equal the sum of the values of $\zeta$ for the quantities $a$ of the vapor and $b$ of the salt.[^275-25] With (27.245) the reason is visible. If water can pass both ways between solution and vapor, and salt both ways between solution and crystal, the potentials are equal, $\mu_{\rm water}$ in solution and vapor and $\mu_{\rm salt}$ in solution and crystal. The vapor is pure water and the crystal pure salt. Then

$$G_{\rm solution}=a\,\mu_{\rm water}+b\,\mu_{\rm salt}=G_{\rm vapor}(a)+G_{\rm crystal}(b).$$

A single function for each phase, of $T$, $p$ and the masses, now holds everything about that phase, and the Legendre transform carries the information from one choice of variables to another, provided that the function has the convexity for it. Where it does not, the transform returns the envelope, and two phases appear. The limits of what was shown are these: bulk phases without surfaces, fields or uneven stress, and derivatives where they exist.

The three phases of the example share $T$, $p$, $\mu_{\rm water}$ and $\mu_{\rm salt}$, four quantities in all, and each phase ties them by its own relation of the kind (27.246). How many of those relations are independent, and how many of the four can still be chosen?

## 27.6 New Haven, 1876. How many things can still vary?

### Situation

Two sheets of the *Transactions of the Connecticut Academy of Arts and Sciences*, volume III, carry at their foot the line “JANUARY, 1876”, below page 145 and below page 153. The sheet that begins at page 145 holds page 152. Gibbs explained later that the printer put on each sheet the date at which it was closed for printing, and that the part holding these pages was issued in June 1876. On page 152, under the heading “On Coexistent Phases of Matter”, he introduces a word:[^276-1]

> “In considering the different homogeneous bodies which can be formed out of any set of component substances, it will be convenient to have a term which shall refer solely to the composition and thermodynamic state of any such body without regard to its quantity or form. We may call such bodies as differ in composition or state different *phases* of the matter considered, regarding all bodies which differ only in quantity and form as different examples of the same phase. Phases which can exist together, the dividing surfaces being plane, in an equilibrium which does not depend upon passive resistances to change, we shall call *coexistent*.”


<figure id="fig27-25" class="fig gallery">
<a href="img/gibbs-phase-rule.jpg"><img src="img/gibbs-phase-rule.jpg" alt="Page 152 of the memoir (1876), headed On Coexistent Phases of Matter. Look for the count of the independent variations that several phases allow." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.25.</strong> Page 152 of the memoir (1876), headed On Coexistent Phases of Matter. Look for the count of the independent variations that several phases allow. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172">Internet Archive</a></figcaption>
</figure>
Two lumps of ice at the same temperature and pressure are two examples of one phase. Ice and liquid water are two phases of one substance. A *passive resistance* is anything that holds a change back although the change would satisfy the laws of energy and entropy, such as a partition or a reaction too slow to proceed.


<figure id="fig27-26" class="fig gallery">
<a href="img/gibbs-triad-p153.jpg"><img src="img/gibbs-triad-p153.jpg" alt="Page 153 of the memoir. In the second paragraph Gibbs writes that with n + 2 phases nothing can vary, and names a salt solution with vapor and two crystals. The sheet line at the foot reads January 1876." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.26.</strong> Page 153 of the memoir. In the second paragraph Gibbs writes that with n + 2 phases nothing can vary, and names a salt solution with vapor and two crystals. The sheet line at the foot reads January 1876. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173">Internet Archive</a></figcaption>
</figure>
The next page gives an example with four phases: “a solution of a salt in water in contact with vapor of water and two different kinds of crystals of the salt.”[^276-1] Suppose a vessel holds the solution, one kind of crystal and the vapor, and a second kind of crystal appears. Does the experimenter now lose a choice of temperature or of pressure? What if the new crystal is one more piece of the first kind?

### Work

#### 1. A count of what the phases share

Let $r$ phases be in equilibrium, and let $n$ be the number of independently variable components. Begin with the simplest case: each phase contains all $n$ components, and each component can pass between the phases in both directions. The premises of §27.4 then give one temperature $T$, one pressure $p$ and one potential $\mu_i$ for each component, as in (27.194). Collect them in a list of $n+2$ quantities,

$$y=(T,p,\mu_1,\ldots,\mu_n).\tag{27.301}$$

These are *intensive* quantities: they do not grow with the size of a phase. The number of them that can be varied independently while all $r$ phases remain is here called $D$. For phase $\alpha$ let $s_\alpha$ and $v_\alpha$ be its entropy and volume per unit mass, and $z_{i\alpha}$ the mass fraction of component $i$. The Gibbs–Duhem relation (27.246) of §27.5, divided by the mass of the phase, gives one linear condition on the changes of the shared quantities. (The name is later than the memoir; Gibbs calls the relation (97).) Write it as a row times a column:

$$\begin{aligned}
W_\alpha\,dy&=0,\\
W_\alpha&=(s_\alpha,-v_\alpha,z_{1\alpha},\ldots,z_{n\alpha}).
\end{aligned}\tag{27.302}$$

Gibbs's argument is one paragraph long:[^276-2]

> “For the temperature, the pressure, and the potentials for the actual components have the same values in the different phases, and the variations of these quantities are by (97) subject to as many conditions as there are different phases. Therefore, the number of independent variations in the values of these quantities, i. e., the number of independent variations of phase of the system, will be $n+2-r$.”

**The gap.** Counting conditions gives the number of free variables only if the conditions are independent. Two equations can say the same thing, as $x+y=0$ and $2x+2y=0$ do, and then they remove one freedom and not two. A second point is that (27.302) holds for infinitesimal changes. It must still be shown that finite coexisting states exist along the directions that it allows.

**Theorem (this book's step).** Assume that each phase has a smooth Gibbs energy per unit mass $g_\alpha(T,p,z_1,\ldots,z_{n-1})$, with $z_n$ equal to one minus the other fractions. Assume that the matrix of second derivatives of $g_\alpha$ in the composition variables is invertible at the state considered. Assume that a common state exists and that the $r$ rows $W_\alpha$ there are linearly independent. Then the common states near it form a smooth set of dimension $n+2-r$.

*Proof.* From $G=mg$, with $m$ the mass of the phase, the potentials satisfy $\mu_i-\mu_n=\partial g/\partial z_i$ for $i<n$, and $\mu_n=g-\sum_{i<n}z_i\,\partial g/\partial z_i$. Call the differences $\Delta_i=\mu_i-\mu_n$. Because the matrix of second derivatives is invertible, the equations $\partial g/\partial z_i=\Delta_i$ can be solved for the fractions as smooth functions of $(T,p,\Delta)$. Insert them into $\chi=g-\sum_{i<n}z_i\Delta_i$. Differentiating, the terms in $dz_i$ cancel, and $d\chi=-s\,dT+v\,dp-\sum_{i<n}z_i\,d\Delta_i$. The phase can therefore have the shared values $y$ exactly when

$$
\begin{aligned}
\Theta_\alpha(y)&=\mu_n-\chi_\alpha(T,p,\mu_1-\mu_n,\\ &\qquad\ldots,\mu_{n-1}-\mu_n)=0,\\
\nabla\Theta_\alpha&=W_\alpha .
\end{aligned}\tag{27.303}
$$

For the gradient: the derivative of $\Theta_\alpha$ in $T$ is $s_\alpha$, in $p$ it is $-v_\alpha$, in $\mu_i$ with $i<n$ it is $z_{i\alpha}$, and in $\mu_n$ it is $1-\sum_{i<n}z_{i\alpha}=z_{n\alpha}$. So each phase occupies a hypersurface in the space of the shared quantities, and the row of (27.302) is its normal. Coexistence is the intersection of $r$ hypersurfaces. If their normals are independent, the implicit function theorem solves the $r$ equations for $r$ of the $n+2$ quantities in terms of the rest. Hence

$$
\begin{gathered}
D=n+2-\operatorname{rank}W\\
=n+2-r.\qquad\blacksquare
\end{gathered}\tag{27.304}
$$

Here $W$ is the matrix of the $r$ rows, and its *rank* is the number of independent rows. The theorem is local. It does not say that a common state exists, and it does not say that the $r$ phases are stable against the formation of another. §27.4 gives the test for that, $\Phi(b)\ge0$ in (27.206).

#### 2. A count with every composition in view

The same number follows without using potentials as variables. Take as unknowns $T$, $p$ and the $n-1$ independent fractions of each phase, a column $\mathbf z_\alpha$. That makes $2+r(n-1)$ unknowns. Every component has the same potential in every phase, so match each phase after phase 1 with phase 1:

$$\begin{aligned}
\mu_i^{\alpha}(T,p,\mathbf z_\alpha)&-\mu_i^{1}(T,p,\mathbf z_1)=0,\\
i=1,\ldots,n,&\qquad\alpha=2,\ldots,r.
\end{aligned}\tag{27.305}$$

These are $n(r-1)$ equations. Let $J$ be the matrix of their derivatives in the unknowns. The implicit function theorem needs the rows of $J$ to be independent. Is that the same condition as before, or a second one?

**The two conditions are one (this book's step).** A change $(dT,dp,d\mathbf z_1,\ldots,d\mathbf z_r)$ satisfies $J\,d=0$ exactly when every phase shows the same $d\mu_i$. Then $dy=(dT,dp,d\mu_1,\ldots,d\mu_n)$ is one common column, and (27.302) for each phase gives $W\,dy=0$. Conversely, take any $dy$ with $W\,dy=0$. Its entries $dT$, $dp$ and $d\mu_i-d\mu_n$ fix each $d\mathbf z_\alpha$, because the matrix of second derivatives is invertible, and the row $W_\alpha$ then fixes $d\mu_n$ at the given value. So the solutions of $J\,d=0$ and of $W\,dy=0$ correspond one to one. Their dimension is $n+2-\operatorname{rank}W$. Subtracting it from the number of unknowns,

$$\operatorname{rank}J=n(r-1)-r+\operatorname{rank}W.\tag{27.306}$$

Therefore $J$ has independent rows exactly when the rows of $W$ are independent. In that case

$$
\begin{gathered}
D=2+r(n-1)-n(r-1)\\
=n+2-r.
\end{gathered}\tag{27.307}
$$

The amounts of the phases appear nowhere in either count. At a given boiling temperature and its pressure, liquid can be turned into vapor without changing the state of either. The fraction of the mass that is vapor is fixed by something else, such as the total volume.

#### 3. A crystal has no water in it

A salt solution contains water and salt. A crystal of the pure salt contains no water, and the theorem as stated does not cover it. Gibbs returns to this on page 153: when the bodies do not have the same components, $n$ is the number for the bodies “taken as a whole”, and the number of free variations is still $n+2-r$.[^276-3]

**Theorem (this book's step).** Let phase $\alpha$ contain $n_\alpha\le n$ of the components, let each component be present in at least one phase, and let the premises of heading 1 hold for each phase among its own components. If the $r$ rows, with a zero for each absent component, are independent, then $D=n+2-r$.

*First proof.* The hypersurface of a phase now involves only the potentials of the components that it holds. Its gradient has zeros in the other places. The proof of (27.303) and (27.304) uses nothing but these gradients and their rank. The condition that each component is present somewhere keeps every entry of $y$ a property of the system.

For the vessel of the situation, with water written before salt, let the vapor be pure water and both kinds of crystal pure salt. The rows are

$$W=\begin{pmatrix}s_{\rm v}&-v_{\rm v}&1&0\\ s_{\rm a}&-v_{\rm a}&0&1\\ s_{\rm l}&-v_{\rm l}&z&1-z\\ s_{\rm b}&-v_{\rm b}&0&1\end{pmatrix}\tag{27.308}$$

The rows are those of the vapor, crystal A, the solution and crystal B. There are four columns, for $T$, $p$ and the two potentials. With three rows, $D=1$: the temperature fixes the pressure. Crystal B adds a fourth row, different from that of A because the two kinds differ in entropy and volume per unit mass. If the four rows are independent, $dy=0$ and $D=0$. A second piece of crystal A adds a copy of the second row. A copy adds nothing to the rank, and $D$ stays 1. This answers both questions of the situation. It also shows why the definition of a phase ignores quantity and form.

*Second proof.* Count unknowns and equalities as in heading 2, now with different components in different phases. In each phase choose one component that it holds as its reference. The composition variables of phase $\alpha$ are the fractions of its other $n_\alpha-1$ components, so the unknowns number $2+\sum_\alpha(n_\alpha-1)=2+\sum_\alpha n_\alpha-r$. A phase with one component has no composition variable. A component present in $k_i$ phases gives $k_i-1$ equalities, and $\sum_i(k_i-1)=\sum_\alpha n_\alpha-n$. The second number may be subtracted from the first only if the linearized equalities are independent. The next paragraph shows that they are.

A change of the unknowns solves the linearized equalities exactly when all phases that hold component $i$ show the same $d\mu_i$. Each component is held somewhere, so each solution gives one column $dy=(dT,dp,d\mu_1,\ldots,d\mu_n)$, and (27.302) for each phase gives $W\,dy=0$. The column determines the solution. In phase $\alpha$, with the potential of its reference component marked $\rm ref$, the entries $dT$, $dp$ and $d\mu_i-d\mu_{\rm ref}$ fix the composition changes, because the matrix of second derivatives of $g_\alpha$ is invertible. Conversely, take any $dy$ with $W\,dy=0$ and choose the composition changes of each phase in this way. The changes $d\mu_i^\alpha$ of that phase's potentials then have $d\mu_i^\alpha-d\mu_{\rm ref}^\alpha=d\mu_i-d\mu_{\rm ref}$. Both $d\mu^\alpha$ and $d\mu$ satisfy the row $W_\alpha$ with the same $dT$ and $dp$, and the fractions add to one, so subtraction gives $d\mu_{\rm ref}^\alpha=d\mu_{\rm ref}$. The solutions therefore correspond one to one to the columns with $W\,dy=0$. There are $n+2-r$ independent ones, because the $r$ rows of $W$ are independent. The number of independent equalities is the number of unknowns less this, $(2+\sum_\alpha n_\alpha-r)-(n+2-r)=\sum_\alpha n_\alpha-n$. That is the number of equalities, so they are independent. Hence

$$
\begin{aligned}
D&=\Big(2+\sum_\alpha n_\alpha-r\Big)\\ &\quad{}-\Big(\sum_\alpha n_\alpha-n\Big)\\
&=n+2-r.
\end{aligned}\tag{27.309}
$$

Each absent component removes one variable and one equality together. In place of the equality there is an inequality, proved in §27.4 as (27.197): the potential of the component in a phase that lacks it is not lower than its common value. A strict inequality holds on a whole neighborhood, so it removes no freedom.

#### 4. Can hydrogen and oxygen make water here?

What counts as a component? Gibbs chooses them by what can vary, and theories of molecules play no part. His vessel of water, free hydrogen and oxygen in §27.4 has three components in the gas. Water could be made from the other two on paper, and at ordinary temperature the mixture stays as it is.[^276-4]

The general rule follows (this book's step). Take the potentials per unit mass, so that the coefficients of a reaction are masses and $z_{j\alpha}$ is the mass fraction of species $j$. Let there be $N_{\rm s}$ chemical species and $R_{\rm r}$ independent reactions that actually proceed in both directions. Write the coefficients of the reactions as the rows of a matrix $\nu$ with $R_{\rm r}$ rows and $N_{\rm s}$ columns, of rank $R_{\rm r}$. By (27.202) of §27.4, $\sum_j\nu_j\mu_j=0$ for each reaction. Hence the changes of the species potentials satisfy $\nu\,d\mu=0$, and

$$d\mu=K\,d\lambda,\qquad \nu K=0,\tag{27.310}$$

where the columns of $K$ are $n=N_{\rm s}-R_{\rm r}$ independent solutions and $d\lambda$ has $n$ free entries. Insert this in the rows (27.302), now written with the species fractions $z_{j\alpha}$: each row becomes $(s_\alpha,-v_\alpha,\sum_jz_{j\alpha}K_{j1},\ldots,\sum_jz_{j\alpha}K_{jn})$. It is a row for $n$ components. Therefore

$$D=n+2-r,\qquad n=N_{\rm s}-R_{\rm r},\tag{27.311}$$

when these reduced rows are independent and the premises of heading 1 hold for the phases described by these $n$ components. The premise is that nothing else ties the compositions. A further tie, for example a gas made only by the splitting of water, so that hydrogen and oxygen keep the proportion of water, is one more condition and lowers $D$ by one.

One such reaction can be seen directly. Let a compound form from water and salt in the fixed mass fractions $q$ and $1-q$. Forming a mass $d\xi$ of it at fixed $T$ and $p$ changes $G$ by

$$
\begin{gathered}
\big[\mu_{\rm compound}-q\,\mu_{\rm water}\\
{}-(1-q)\,\mu_{\rm salt}\big]\,d\xi.
\end{gathered}\tag{27.312}
$$

Equilibrium in both directions makes the bracket zero. A third potential has entered, and it has brought its own equation. Gibbs states this in general: if $n+h$ potentials are needed to describe the phases, there are also $h$ relations between them, of the same form as the relations between the units of the substances. With $r$ phase conditions,

$$
\begin{gathered}
D=(n+h+2)-h-r\\
=n+2-r.
\end{gathered}\tag{27.313}
$$

For water vapor, hydrogen and oxygen the relation in Gibbs's mass units is

$$9\,\mu_{\rm water}=\mu_{\rm H}+8\,\mu_{\rm O},\tag{27.314}$$

where the potentials are per unit mass and 9 parts of water by mass hold 1 part of hydrogen and 8 of oxygen. It may be written only if the reaction can proceed. At ordinary temperatures it does not, and §27.4 gives the words of Gibbs that water is then an independent substance. Take liquid water and a gas of the three species. With the reaction blocked, $n=3$, $r=2$ and $D=3$: temperature, pressure and the amount of hydrogen relative to oxygen can all be chosen. With the reaction running, $n=2$ and $D=2$. A catalyst, by removing the resistance, changes the count although it adds no component to the list of species.[^276-5]

#### 5. Water alone

For one substance, $n=1$ and $D=3-r$. A single phase fills an area of the $(T,p)$ plane. Two phases coexist on a line. Three meet in a point. Gibbs writes:[^276-6]

> “Hence, if $r=n+2$, no variation in the phases (remaining coexistent) is possible. It does not seem probable that $r$ can ever exceed $n+2$.”

He adds that sulfur and some other simple substances may well have “more than one triad of coexistent phases”, but that four coexistent phases of a simple substance are “entirely improbable”.[^276-6]

**A model that can be computed.** Measure temperature, pressure and potential in chosen units, and write $\tau=T-T_*$ and $\pi=p-p_*$ about a reference state. Take three branches, linear in $\tau$ and $\pi$:

$$
\begin{aligned}
\mu^\alpha&=\mu_*-s_\alpha\tau+v_\alpha\pi,\\
(s_a,v_a)&=(1,1),\\ (s_b,v_b)&=(2,3),\\
(s_c,v_c)&=(4,4).
\end{aligned}\tag{27.315}
$$

Setting $\mu^a=\mu^b$ gives $\tau-2\pi=0$, a line of slope

$$\frac{dp}{dT}=\frac{s_b-s_a}{v_b-v_a}=\frac12.\tag{27.316}$$

Requiring also $\mu^a=\mu^c$, that is $3\tau-3\pi=0$, leaves only the origin, because

$$\det\begin{pmatrix}1&-2\\3&-3\end{pmatrix}=3\ne0.\tag{27.317}$$

Which half of the line $a$–$b$ survives when $c$ is admitted? On $\pi=\tau/2$ one finds $\mu^c-\mu^a=-3\tau/2$. For $\tau>0$ the third branch has the lower potential and the pair $a,b$ is unstable by the test (27.206) of §27.4. For $\tau<0$ the pair survives.

**The slope of a line, from the rows.** Gibbs next takes $n+1$ phases, for which $D=1$, and asks for the relation between $dp$ and $dT$. Eliminating the $n$ changes $d\mu_i$ from the $n+1$ rows (27.302) by Cramer's rule gives his equation (129),[^276-7]

$$
\begin{gathered}
\det\left(\begin{smallmatrix}v'&m'_1&\cdots&m'_n\\ \vdots&\vdots&&\vdots\\ v^{(n+1)}&m_1^{(n+1)}&\cdots&m_n^{(n+1)}\end{smallmatrix}\right)dp\\
{}=\det\left(\begin{smallmatrix}\eta'&m'_1&\cdots&m'_n\\ \vdots&\vdots&&\vdots\\ \eta^{(n+1)}&m_1^{(n+1)}&\cdots&m_n^{(n+1)}\end{smallmatrix}\right)dt.
\end{gathered}\tag{27.318}
$$

Here the accents number the phases, $\eta$, $v$ and $m_i$ are the entropy, volume and component masses of a sample of each, and $t$ is Gibbs's letter for absolute temperature. The relation fixes a slope if the determinant on the left is not zero. For $n=1$ and unit masses it reads, with $L$ the heat absorbed in passing from the phase with one accent to the phase with two,

$$\frac{dp}{dT}=\frac{s''-s'}{v''-v'}=\frac{L}{T\,(v''-v')}.\tag{27.319}$$

This is Gibbs's (131), where the heat is called $Q$. It is the vapor relation (17.62) of chapter 17, where Clapeyron's unknown function of temperature stands in the place that $T$ takes here. Two rows give it.

**The numbers for water.** On 11 December 1873, more than two years before the sheet with the count was closed, a paper by James Thomson of Belfast was read at the Royal Society. He drew the boiling line, the line of ice with vapor and the line of ice with water, and said that they should meet in one point, “which may be called the triple point”. He added a long footnote of caution: it was not certain that ice formed from vapor and ice formed from water behave alike, or that a vessel of pure water substance could rest with all three present. The count of 1876 says that, if the three states coexist, with one kind of ice and three independent rows, they do so at an isolated point. It does not show that such a state exists.[^276-8]

Thomson also tested a consequence. At the triple point the heat of passing from ice to vapor is the heat of melting plus the heat of evaporation, and the volume changes add in the same way. Neglect the volumes of ice and water beside that of vapor. Then (27.319), applied to the two vapor lines, gives the ratio of their slopes:

$$\begin{aligned}
&\frac{(dp/dT)_{\rm ice\text{–}vapor}}{(dp/dT)_{\rm water\text{–}vapor}}\\
&\qquad=\frac{L_{\rm evap}+L_{\rm melt}}{L_{\rm evap}}.
\end{aligned}\tag{27.320}$$

The measurement equation is this ratio. The data are Regnault's: 606.5 units of heat for the evaporation of unit mass of water at the freezing point, as Thomson quotes him, and “about 78 or 79” for the melting of ice. Thomson prints $606/(79+606)=1/1.13$. With 606.5 the ratio lies between 1.129 and 1.130, so it rounds to the same 1.13. The second set of data is two formulas that Regnault had fitted to his vapor pressures, one for water and one for ice. Thomson tabulates them (Table 27.6a, pressures in millimeters of mercury).[^276-9]

*Table 27.6a. Vapor pressure near the freezing point from Regnault's two formulas, as given by J. Thomson in the paper read on 11 December 1873.*

| Temperature, °C | Water, mm | Ice, mm |
|---|---|---|
| −2 | 3.983 | 3.941 |
| −1 | 4.281 | 4.263 |
| 0 | 4.600 | 4.610 |
| +1 | 4.940 | 4.985 |
| +2 | 5.302 | 5.390 |


<figure id="fig27-27" class="fig drawn">
<a href="fig/water-lines.svg"><img src="fig/water-lines.svg" alt="Above, vapor pressure minus a straight line, against temperature, for ice (squares) and water (circles); the two curves cross near minus 0.36 degrees, where a dashed line for ice and water rises steeply. Below, the ice pressure minus the water pressure, which passes through zero at the same point." width="600" height="1000"></a>
<figcaption><strong>Fig. 27.27.</strong> Modern reconstruction. The values of Table 27.6a joined by straight lines. Above, the line 4.600 + 0.34 t millimeters (t in degrees Celsius) is taken from both pressures, so that the two curves can be told apart; the stable part of each vapor line is solid and the other part dotted. The values cross at −0.36 °C, the difference of 0.010 mm at 0 °C being left in them. The third line, of ice with water, shows its direction only. </figcaption>
</figure>
The inference: from successive differences Thomson finds ratios of the slopes that run from 1.06 at $-2\tfrac12$ °C to 1.13 at $+2\tfrac12$ °C, and “about 1·09 or 1·10” at the freezing point. His last quotient, 437/385, is 1.135, which rounds to 1.14 and is printed 1·13; the page does not decide whether he cut off the digits or slipped. Theory gives 1.13. Interpolating the two neighboring differences gives this book's value 1.096, which is 3.0 percent below. The values for ice above 0 °C and for water below it carry each formula past the range of the state it describes. The uncertainty: the print states none. The two formulas give 4.600 and 4.610 mm at 0 °C, a difference of 0.010 mm where the two pressures should agree at the triple point, which lies close to that temperature. Thomson reports that Regnault himself had found his drawn curve too low between 0 °C and $-16$ °C, and had raised the tabulated numbers. A kink that theory requires at the triple point is easy to smooth away when one continuous curve is drawn through the points.[^276-9]

The line of ice with water is the third one. Thomson draws it with the freezing temperature falling as the pressure rises, a negative slope, and he says that he exaggerates the fall so that it can be seen.[^276-8] Table 27.6a gives no point of this line, so a drawing of the three lines from these numbers can show its direction and not its scale.

#### 6. Water and salt

For two components, $D=4-r$. One phase leaves three free variables, two phases leave two. In the words used for later reference: two components and three phases leave one free variable. Four phases leave none:

$$
\begin{gathered}
D=3,\,2,\,1,\,0\quad\text{for}\quad r=1,2,3,4\\
(n=2).
\end{gathered}\tag{27.321}
$$

Gibbs's vessel with two kinds of crystal is the case $r=4$. Frederick Guthrie described one such system in a paper on salt solutions to the Physical Society of London, which the *Philosophical Magazine* printed in May 1876. He cooled solutions of common salt in a test tube and noted the temperature at which a solid began to separate. Table 27.6b is a selection from his Table XVI.[^276-10]

*Table 27.6b. Solutions of sodium chloride in water: temperature at which a solid forms (Guthrie, Table XVI).*

| NaCl, percent by weight | Temperature, °C | Solid named by Guthrie |
|---|---|---|
| 1 | −0.3 | ice |
| 4 | −2.2 | ice |
| 10 | −6.6 | ice |
| 16 | −11.9 | ice |
| 22 | −20.0 | ice |
| 23.6 | −22.0 | “cryohydrate” |
| 25 | −12.0 | subcryohydrate or NaCl |
| 26.27 | 0.0 | subcryohydrate or NaCl |


<figure id="fig27-28" class="fig gallery">
<a href="img/guthrie-1875-p59.jpg"><img src="img/guthrie-1875-p59.jpg" alt="Guthrie’s Table XVI (Proceedings of the Physical Society of London 2, p. 59). Temperatures at which a solid forms in solutions of common salt. Follow the third column down to −22.0 at 23.6 percent." width="1720" height="2932"></a>
<figcaption><strong>Fig. 27.28.</strong> Guthrie’s Table XVI (Proceedings of the Physical Society of London 2, p. 59). Temperatures at which a solid forms in solutions of common salt. Follow the third column down to −22.0 at 23.6 percent. <a href="https://archive.org/download/proceedings-of-the-physical-society_1875-06-12_2/proceedings-of-the-physical-society_1875-06-12_2.pdf#page=59">Internet Archive</a></figcaption>
</figure>
Which count applies? The tube stood open to the air, so the pressure was that of the atmosphere, and no separate vapor of water was held in equilibrium with the solution. Treat the air as a fixed outside pressure and neglect what dissolves in the liquid. That is this book's reading of the arrangement.

*The ice line.* Solution and ice are two phases: $D=2$. Fixing the pressure leaves one free variable. So the temperature of ice formation is a function of the salt content, as the table shows. The temperature falls by 0.6 to 1.5 degrees for each percent of salt between successive rows of the full table up to 23.6 percent.

*The lowest point.* At $-22$ °C Guthrie found that the liquid of 23.6 percent solidified as a whole, at a constant temperature, and he called the product a *cryohydrate*, a compound of the salt with water. Ice, a solid containing salt and the solution are three phases: $D=1$, and the fixed pressure uses that freedom. One temperature and one composition remain, $-22.0$ °C and 23.6 percent. The count explains the constancy without any compound: two different solids separating side by side from one liquid have it too. A constant temperature of solidification therefore does not show that one compound has formed.[^276-10]

*Two solids of the salt.* Guthrie also writes of a “subcryohydrate”, NaCl with 2H₂O and a question mark, a second solid that carries the salt. With it, anhydrous NaCl and solution at atmospheric pressure, $r=3$ and the pressure is fixed, so again one temperature remains. He could not locate it: the composition range was so small for a wide temperature difference that he could not then say “within two or three degrees the temperature-range peculiar to each body”.[^276-10]

The four items: the measurement equation is the reading of a thermometer at the first growth of a minute quantity of solid, against the weighed salt content; the data are Table 27.6b; the inference is the form of the ice line and the point where it ends; for the uncertainty the print gives no number for the temperatures. Guthrie says that he took the mean of four or five readings, and that his solubilities seldom differ from those of Kremers by more than 0.3 percent. In a closed vessel free of air, a solution, its vapor and two solids would be Gibbs's $r=4$ and $D=0$: once with ice and the hydrate, once with the hydrate and NaCl. Each is one state, at a pressure that nature chooses. Table XVI gives no such pressure.[^276-10]

#### 7. When two phases have the same composition

With two components and two phases, $D=2$: at a chosen temperature the pressure can still vary as the compositions vary. Gibbs sees what happens when the two compositions meet:[^276-11]

> “it follows that for constant temperature the pressure is in general a maximum or a minimum when the composition of the two phases is identical. In like manner, the temperature of the two coexistent phases is in general a maximum or a minimum, for constant pressure, when the composition of the two phases is identical.”

**The proof for the stationary value.** Let the phases carry one and two accents, let $z$ be the mass fraction of component 1, and put $\delta=\mu_1-\mu_2$. Subtract the two rows (27.302). The terms in $d\mu_2$ cancel, since each row's fractions sum to one, and

$$
\begin{gathered}
(s''-s')\,dT-(v''-v')\,dp\\
{}+(z''-z')\,d\delta=0.
\end{gathered}\tag{27.322}
$$

At a state where $z'=z''$ the last term vanishes. So, at fixed $T$,

$$(v''-v')\,dp=0.\tag{27.323}$$

If $v''\ne v'$ then $dp=0$: the pressure is stationary along the line of coexisting pairs. The premise $v''\ne v'$ also makes the two rows independent. At fixed $p$ the same equation gives $dT=0$ if $s''\ne s'$.

**The gap in “in general”.** A stationary value need not be a maximum or a minimum. The second derivative decides (this book's step). Differentiate $dp/dz'=\big[(z''-z')/(v''-v')\big]\,d\delta/dz'$ once more at the common point. There $d\delta=g'_{zz}\,dz'=g''_{zz}\,dz''$, where $g_{zz}$ is the second derivative of the Gibbs energy of a phase in $z$, and both are taken positive. The result is

$$\frac{d^2p}{dz'^2}=\frac{g'_{zz}\,\big(g'_{zz}-g''_{zz}\big)}{(v''-v')\,g''_{zz}}.\tag{27.324}$$

The pressure is a strict extreme if the two curvatures differ. If they are equal, higher derivatives decide. In scaled units take $g'=-\tau+\pi+2x^2$ and $g''=-2\tau+3\pi+x^2$, with $x=z-\tfrac12$. With $x$ now the value in the first phase, the coexisting pairs satisfy $\pi=\tau/2+x^2$. At fixed $\tau$ the pressure has a minimum, with no pair below $\pi=\tau/2$ and two above it. Replace $g''$ by $-2\tau+3\pi+2x^2+x^3$, which has the same curvature as $g'$ at $x=0$. Then, to leading order, $\pi-\tau/2=-\delta^3/128$. The pressure is stationary at the common composition and passes through it without an extreme.

Gibbs adds that the line of states with identical compositions separates the values of $t$ and $p$ that admit no coexisting pair from those that admit two. That sentence belongs to the case of a true extreme. In an essay of 1908 on the collected papers Pierre Duhem wrote that Konovalov had found the basic laws of such states by experiment and some reasoning in 1881, and that Gibbs had stated them in 1876 “en trois lignes” (in three lines).[^276-12]

#### 8. A solution that separates

The line pair $a$, $b$ of (27.316) left one free variable. Two components give the same two phases one more. Let $z$ be the mass fraction of water and take, for a model,

$$
\begin{aligned}
g_\alpha(T,p,z)&=\mu_*-s_\alpha\tau+v_\alpha\pi\\ &\quad{}+2\,(z-b_\alpha)^2,\\
b_a&=\tfrac14,\qquad b_b=\tfrac34,
\end{aligned}\tag{27.325}
$$

with $(s_\alpha,v_\alpha)$ as in (27.315). The potentials follow from $G=(m_1+m_2)\,g$:

$$
\begin{gathered}
\mu_1=g+(1-z)\,g_z,\\
\mu_2=g-z\,g_z.
\end{gathered}\tag{27.326}
$$

At $\tau=\pi=0$ both curves have their minimum at height $\mu_*$, at $z_a=\tfrac14$ and $z_b=\tfrac34$, so one horizontal line touches both and all four potentials equal $\mu_*$. The last two columns of $W$ are

$$\det\begin{pmatrix}1/4&3/4\\3/4&1/4\end{pmatrix}=-\frac12,\tag{27.327}$$

so the rows are independent and $D=2$. By the second count, the two differences of potentials have, in the order $(T,p,z_a,z_b)$, the derivative matrix

$$J=\begin{pmatrix}1&-2&3&-1\\1&-2&-1&3\end{pmatrix}.\tag{27.328}$$

Its last two columns have determinant 8. So $T$ and $p$ can both be chosen, and the compositions follow: $dz_a=dz_b=-(dT-2\,dp)/2$. Raising the temperature at fixed pressure lowers both water fractions.

**Where the two phases become one.** The model above assumes two separate functions. A single function can also give two phases, and then they can merge. Take a model later than the memoir, a binary liquid with, per mole,

$$
\begin{gathered}
\frac{g}{RT}=x\ln x+(1-x)\ln(1-x)\\
{}+w\,x(1-x),
\end{gathered}\tag{27.329}
$$

where $x$ is a mole fraction, $R$ the gas constant and $w$ a number of the model; the larger it is, the more the energy favors separating the two substances. The linear terms in $x$ are omitted, since they do not change which states share a tangent. A phase is stable against small changes of composition where $g$ curves upward. The boundary, now called the *spinodal*, is where the second derivative vanishes:

$$\frac{1}{x(1-x)}=2w.\tag{27.330}$$

For $w<2$ there is no solution, since $1/[x(1-x)]\ge4$. For $w=5/2$ the spinodal fractions are $x=0.276393$ and $0.723607$. Coexisting fractions come from the common tangent of §26.7. Here $g(x)=g(1-x)$, so the tangent is horizontal, and it touches at $x=0.144794$ and $0.855206$. These lie outside the spinodal: between a coexisting fraction and the nearer spinodal fraction a uniform liquid is stable against small changes and unstable against separating. As $w$ falls toward 2 the four fractions close on $x=\tfrac12$.


<figure id="fig27-29" class="fig drawn">
<a href="fig/common-tangent.svg"><img src="fig/common-tangent.svg" alt="Above, a curve with two minima and a dashed horizontal line touching both; two squares mark the spinodal points. Below, in the plane of x and w, a solid coexistence curve and a dashed spinodal curve meet at the lowest point, x = 1/2 and w = 2." width="600" height="950"></a>
<figcaption><strong>Fig. 27.29.</strong> Modern reconstruction of the model (27.329). Above: g/RT for w = 5/2, with the common tangent (circles) and the spinodal points (squares). Below: the coexisting fractions and the spinodal fractions for each w; the two curves meet at the critical point. </figcaption>
</figure>
Gibbs has a section “Critical Phases”. He cites Andrews for the critical state of one substance, defines a critical phase in general as “one at which the distinction between coexistent phases vanishes”, and concludes that “a critical phase is capable of $n-1$ independent variations.” His argument: two coexisting phases have $n$ independent variations; holding $n-1$ quantities constant gives a series of pairs that ends in a critical phase; changing those $n-1$ values slightly gives a neighboring series with its own end.[^276-13] The gap is that the argument assumes that the neighboring series exists and that its end moves smoothly.

**Proof for two components (this book's step).** Let $g(T,p,x)$ be smooth. At a critical phase the second and third derivatives in $x$ vanish,

$$
\begin{gathered}
g_{xx}=0,\qquad g_{xxx}=0,\\
\text{with }g_{xxxx}>0.
\end{gathered}\tag{27.331}
$$

These correspond to Gibbs's conditions (200) to (202), which he writes in other variables; the correspondence is not proved here. He warns that the form he chose may fail in special cases. They are two equations for three unknowns $T,p,x$. The derivative of the pair has, in its $x$ column, the entries $g_{xxx}=0$ and $g_{xxxx}>0$. If $g_{xx}$ also changes to first order with $T$ or with $p$, the two rows are independent, and by the implicit function theorem the critical phases form a curve: $3-2=1=n-1$ free variable. ∎

In the model, $g_{xxx}=0$ gives $x=\tfrac12$ and $g_{xx}=0$ then gives $w=2$, with $g_{xxxx}/RT=32$. If $w$ is a smooth function of $T$ and $p$ whose first derivatives do not both vanish, the states with $w(T,p)=2$ form a curve in the $(T,p)$ plane. The symmetry of the model holds the critical composition at $\tfrac12$; in a general mixture it moves along the curve.

#### 9. What a zero determinant leaves open

Every result above has a rank condition. What happens when it fails? Suppose two trial potentials differ by $\tau^2+\pi^2$. At the origin the linear part of the equality is $0=0$, so both variables look free. The sum of two squares vanishes only at the origin. The opposite can also happen: two copies of one phase give equal rows, and the equality holds everywhere on the branch. First derivatives alone cannot separate these outcomes.

The sharpest case is $r>n+2$. Add to (27.315) a fourth branch with $(s_d,v_d)=(3,5)$ through the same reference point. All four potentials agree at $\tau=\pi=0$: four phases of one substance in this model. The four rows $(s,-v,1)$ have rank 3, so the theorem does not apply and is not contradicted. Raise the fourth potential by 0.01 and no common state remains. A coincidence of four is possible on paper and is destroyed by a small change in one phase, which agrees with Gibbs's word “probable”. Even at $D=0$ the isolation is local: other triples of phases may have triple points of their own.

### Consequence

The count turns a list of phases into a number of dials. It needs no equation of state and no theory of molecules. It does need independent rows, one temperature and pressure throughout, plane dividing surfaces and no passive resistance. It does not say which phases occur, or which of two possible sets is stable.

In the pages read, Gibbs gives the result no name, and the paragraphs that state it stand among determinants. Duhem's essay of 1908 also tells how it reached a laboratory. When the Dutch chemist H.-W. Bakhuis Roozeboom was studying water with hydrobromic acid, J.-D. van der Waals pointed out Gibbs's work to him. Roozeboom's paper appeared in 1886, and by Duhem's account he then showed in many memoirs what order the rule brought into the equilibria of chemistry. Duhem judged:[^276-14]

> “M. van der Waals avait fait preuve d'une remarquable perspicacité en discernant la règle des phases parmi les formules algébriques où Gibbs l'avait en quelque sorte cachée.”

In this book's translation: Mr. van der Waals had shown a remarkable insight in discerning the phase rule among the algebraic formulas where Gibbs had, in a way, hidden it. It is a judgment made 32 years after the count. The same passage says that the chapter on coexistent phases gives no example to light up its definition of a phase, while page 153 gives the examples of one substance and of the salt solution.

One premise can be removed by hand. A partition is a passive resistance: it keeps a substance where the rest of the conditions would let it spread. The part that Gibbs dates to June 1876 goes on to gas mixtures. Two gases stand at one temperature and pressure on the two sides of a partition. Pull it out. The thermometer and the gauge need not move, while each gas now has a larger volume. How much does that change add to the entropy?

## 27.7 New Haven, 1876. The partition comes out

### Situation

The phase rule of §27.6 counted the variables that stay free while phases remain in equilibrium. A second question is what changes when a constraint is removed. Take a vessel divided by a partition, with one gas on each side at the same temperature and the same pressure, and pull the partition out. The sheet of the *Transactions of the Connecticut Academy*, volume III, that begins at page 225 carries the date May 1876; the printer, Gibbs wrote later, put on each sheet the date at which it was closed for printing. The part that contains the sheet was published in June 1876. On its third page, under the heading “Considerations relating to the Increase of Entropy due to the Mixture of Gases by Diffusion”, Gibbs takes up this case:[^277-1]

> “From equation (278) we may easily calculate the increase of entropy which takes place when two different gases are mixed by diffusion, at a constant temperature and pressure. Let us suppose that the quantities of the gases are such that each occupies initially one half of the total volume.”

After the partition is gone the temperature and the pressure are what they were. What number has changed, on what premises, and why should it matter whether the two gases are of different kinds?

### Work

#### 1. The formula as Gibbs prints it

**Printed.** Gibbs writes $\eta$ for entropy, $t$ for absolute temperature and $v$ for volume. A subscript marks the component: $m_i$ is its mass, $a_i$ its gas constant per unit mass, $c_i$ its specific heat at fixed volume per unit mass, taken as constant, and $H_i$ a constant of integration. In SI units $a_i$ and $c_i$ are in J/(kg K). His equation (278), in the sum sign of today, is[^277-2]

$$
\begin{aligned}
\eta=\sum_i m_i\big[&H_i+c_i\log t\\
&{}+a_i\log(v/m_i)\big].
\end{aligned}\tag{27.361}
$$

Each component enters with the whole volume $v$. The logarithms of quantities with dimensions are taken in fixed reference units, and $H_i$ depends on the choice. A difference of entropy between two states of the same masses does not depend on it. The next three headings show where the formula comes from, and which premise makes it a sum.

#### 2. One gas

**Gibbs's argument.** For a unit mass of an ideal gas of one kind, Gibbs assumes two laws with constants $a$ and $c$: $pv=at$ and $d\epsilon=c\,dt$, where $\epsilon$ is the energy. The second integrates to $\epsilon=ct+E$. He inserts $t$ and $p$ into $d\epsilon=t\,d\eta-p\,dv$, integrates once more, and obtains a relation between $\epsilon$, $\eta$, $v$ and $m$ (his (255)). From it follow the other forms of the same fundamental equation (§27.5).[^277-3]

In the notation of this chapter, for a mass $m_i$ in a volume $v$: $U_i=m_i(c_it+E_i)$ and $p_i=m_ia_it/v$. At fixed mass $t\,dS_i=dU_i+p_i\,dv$, so

$$dS_i=m_i\left(c_i\frac{dt}{t}+a_i\frac{dv}{v}\right).\tag{27.361a}$$

Integration gives the term of (27.361) with index $i$. Then $F_i=U_i-tS_i$, and the derivative of $F_i$ with respect to $m_i$ at fixed $t$ and $v$ is the chemical potential, per unit mass:

$$
\begin{aligned}
\mu_i=E_i+t\Big(&c_i+a_i-H_i\\
&-c_i\log t\\&+a_i\log\frac{m_i}{v}\Big).
\end{aligned}\tag{27.361b}
$$

Solve (27.361b) for the density $m_i/v$ and multiply by $a_it$. The pressure of the gas is then a function of $t$ and $\mu_i$ alone:

$$
\begin{aligned}
p_i(t,\mu_i)={}&a_i\,t^{(c_i+a_i)/a_i}\\
&\times\exp\!\Big(\frac{H_i-c_i-a_i}{a_i}\\
&\qquad{}+\frac{\mu_i-E_i}{a_it}\Big).
\end{aligned}\tag{27.361c}
$$

This is Gibbs's (270). By §27.5 a pressure known as a function of temperature and potentials is a fundamental equation: its derivatives give $S/v=\partial p/\partial t$ and $m_i/v=\partial p/\partial\mu_i$. The mixture can therefore be settled by one statement about its pressure.

#### 3. Each gas as if it were alone

**The premise.** Gibbs starts from vapors. He calls it “a rule which admits of a very general and in many cases very exact experimental verification” that the pressure of a gas mixture in equilibrium with several liquids or solids, each yielding its gas, is the sum of the pressures that they yield separately at the same temperature, chemical action excluded. Neglecting small effects on the potentials, he restates the rule:[^277-4]

> “The pressure in a mixture of different gases is equal to the sum of the pressures of the different gases as existing each by itself at the same temperature and with the same value of its potential.”

With $p_i(t,\mu_i)$ for the pressure of gas $i$ by itself, the rule reads

$$p(t,\mu_1,\mu_2,\ldots)=\sum_i p_i(t,\mu_i).\tag{27.361d}$$

For ideal gases, insert (27.361c). That is Gibbs's (273), and he is explicit about its standing: “It will be legitimate to assume this equation provisionally as the fundamental equation defining an ideal gas-mixture, and afterwards to justify the suitableness of such a definition by the properties which may be deduced from it.”[^277-5]

**The consequences.** Differentiate (27.361d). The derivative with respect to $\mu_i$ touches one term, so $m_i/v=\partial p_i/\partial\mu_i$. The mass of gas $i$ per volume is the same in the mixture as in the separate gas with that $t$ and $\mu_i$. For ideal gases $m_i/v=p_i/(a_it)$, which gives back (27.361b) (his (275) and (276)) and Dalton's sum $p=\sum_im_ia_it/v$ (his (277)). The derivative with respect to $t$ gives $S=\sum_iv\,\partial p_i/\partial t=\sum_iS_i$, which for ideal gases is (27.361), his (278). Finally $F=-pv+\sum_im_i\mu_i$, so

$$
\begin{gathered}
F(t,v,m_1,m_2,\ldots)\\
=\sum_iF_i(t,v,m_i).
\end{gathered}\tag{27.361e}
$$

Here each $F_i$ belongs to the mass $m_i$ alone in the whole volume $v$. For ideal gases this is Gibbs's (279). The energy, the enthalpy and the Gibbs energy are then sums too (his (282) and (283)). Gibbs reads the result so: between the quantity, potential, temperature, volume and the parts of $p$, $S$, $F$, $U$, $H$, $G$ assigned to a component, “the same relations shall subsist as if that component existed separately. It is in this sense that we should understand the law of Dalton, that every gas is as a vacuum to every other gas.” These relations, he adds, need no ideal gases.[^277-6]

**The gap.** The rule with equal potentials is a premise drawn from experience. It does not follow from the laws of thermodynamics, and additivity of the entropy is as well founded as that premise and no better.

**The converse.** Gibbs also runs the argument backward. Suppose (27.361e) holds, with each $F_i$ taken at the temperature and volume of the mixture. The derivative with respect to $m_i$ shows that $\mu_i$ in the mixture equals the potential of the separate gas. The derivatives with respect to $t$ and $v$ then give $S=\sum_iS_i$ and $p=\sum_ip_i$.[^277-7] So (27.361d) and (27.361e) are two forms of one premise.

#### 4. Two walls

**This book's step.** The same premise can be read off a mechanical arrangement, which shows additivity of the entropy and of the energy without the formulas for ideal gases. Take two vessels of equal volume $V$ that slide one into the other without friction. Gas 1 is shut in the fixed vessel $A$, and gas 2 in the movable vessel $B$. One end wall of $A$, the one inside $B$, lets gas 2 through and stops gas 1. One end wall of $B$, the one inside $A$, lets gas 1 through and stops gas 2. The other walls stop both gases, and outside the vessels is vacuum. When the two vessels coincide, the volume $V$ holds the mixture. When $B$ is drawn out to the end, the gases are in two separate volumes, each of size $V$.


<figure id="fig27-30" class="fig drawn">
<a href="fig/two-walls.svg"><img src="fig/two-walls.svg" alt="Three positions of a fixed vessel A and a sliding vessel B. When they coincide, both gases share one volume. Half drawn out, there is gas 1 alone, the mixture, and gas 2 alone. Fully drawn out, the two gases are apart." width="600" height="875"></a>
<figcaption><strong>Fig. 27.30.</strong> Modern reconstruction of the arrangement of this heading. The pressures under each part are those on the walls there. On vessel B they add to p₂ − (p₁ + p₂) + p₁ = 0, so drawing it out takes no work. </figcaption>
</figure>
The premises are these. Such walls exist, work at each temperature considered, and take up no gas. A wall that lets a gas pass exerts no force on that gas. The net pressure on a wall that stops one gas and passes the other is the pressure of the stopped gas existing alone at the same temperature and potential (for an ideal gas, at the same density). Separate bodies have free energies that add.

By (27.198) a wall that passes gas 1 and is in equilibrium has the same temperature and the same $\mu_1$ on its two sides, while the pressures may differ. So the pure gas beyond such a wall is Gibbs's gas “by itself”, and the premise on the wall states his rule in terms of a force. The wall of $B$ that passes gas 1 has the mixture, of pressure $p_{\rm mix}$, on one face and gas 1 alone, of pressure $p_1$, on the other. The premise says $p_{\rm mix}-p_1=p_2$. Along the direction of motion, the far end wall of $B$ is pushed outward by gas 2 alone with $p_2$, and the two faces of the other wall give

$$p_2-(p_1+p_2)+p_1=0 .\tag{27.361f}$$

The total force on $B$ is zero at each position, and $A$ does not move. Drawn slowly in contact with a heat reservoir at temperature $T$, the vessel therefore takes no work. In a reversible isothermal change the work done on a system is its change of free energy. Hence, at each $T$,

$$
\begin{gathered}
W=0,\\
F_{\rm mix}(T,V)\\
=F_1(T,V)+F_2(T,V).
\end{gathered}\tag{27.361g}
$$

Because (27.361g) holds at each temperature in an interval, it may be differentiated. With $S=-(\partial F/\partial T)_V$ and $U=F+TS$,

$$
\begin{gathered}
S_{\rm mix}=S_1+S_2,\\
U_{\rm mix}=U_1+U_2.
\end{gathered}\tag{27.361h}
$$

No separate premise on the energy was needed. The walls are a strong premise, and the argument does not supply them. Later, in 1891, Planck used walls that pass one gas to prove the additive entropy. He noted that for a few pairs of gases such walls exist nearly enough, as glowing platinum passes hydrogen and not oxygen, and gave a reason for carrying the result to other pairs (§31.1).

#### 5. The partition comes out

**Exact within the ideal model.** Before the removal, gas $i$ fills its own portion $v_i$ at the common temperature $T$ and pressure $p$. Apply (27.361) to each portion. After the removal each gas has the volume $V=\sum_iv_i$, and (27.361) applies once, to the mixture. Suppose first that the temperature is unchanged. The terms with $H_i$, $\log T$ and $\log m_i$ cancel in the difference, and

$$
\begin{aligned}
\Delta S&=\sum_i m_i a_i\log\frac{V/m_i}{v_i/m_i}\\
&=\sum_i m_i a_i\log\frac{V}{v_i}.
\end{aligned}\tag{27.362}
$$

**The end temperature.** A rigid, thermally isolated vessel receives no heat and delivers no work, so $U$ is the same at the end as at the start. By (27.361h), or by Gibbs's (283), the final energy is the sum of $m_i(c_iT_f+E_i)$. Therefore

$$
\begin{gathered}
(T_f-T)\sum_im_ic_i=0,\\
T_f=T\quad\text{if}\quad\sum_im_ic_i>0 .
\end{gathered}\tag{27.362a}
$$

Gibbs argues the same way: when bodies are combined without exchange of work or heat with others, the energy of the result is the sum of their energies, and for ideal gas mixtures with a common initial temperature this can hold when “the temperature of the resultant gas-mixture is also the same”.[^277-8]

**The end pressure.** Each portion obeyed $pv_i=m_ia_iT$. Sum over $i$ and use (27.361d):

$$p_f=\frac{T}{V}\sum_im_ia_i=p .\tag{27.362b}$$

Equations (27.362) to (27.362b) compare two equilibrium states. They say nothing about the pressure while the gas is streaming.


<figure id="fig27-31" class="fig gallery">
<a href="img/gibbs-mixing.jpg"><img src="img/gibbs-mixing.jpg" alt="Page 227 of the memoir (1876): two different gases that at first fill equal volumes. The result at the foot of the page is proportional to the logarithm of two." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.31.</strong> Page 227 of the memoir (1876): two different gases that at first fill equal volumes. The result at the foot of the page is proportional to the logarithm of two. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247">Internet Archive</a></figcaption>
</figure>
#### 6. Which fraction belongs inside the logarithm?

Write $n_i$ for the amount of gas $i$ in moles, so that $m_ia_i=n_iR$, with $R$ the molar gas constant. At equal $T$ and $p$ the portions are in proportion to the amounts: $v_i/V=n_i/\sum_jn_j=x_i$, the mole fraction. Gibbs counts molecules instead. He writes $r_i$ for the number of molecules of gas $i$ and sets $r_i=Cm_ia_i$ with one constant $C$ for all gases, so that $v_i/V=r_i/\sum_jr_j$. Put $M=\sum_ir_i$ (this book's shorthand; it is not a molar mass). Then (27.362) becomes his equation (298):[^277-9]

$$
\begin{gathered}
\Delta S\\
=\frac1C\left(M\log M-\sum_i r_i\log r_i\right)\\
=-R\sum_i n_i\log x_i .
\end{gathered}\tag{27.363}
$$

The premises are: ideal gases of constant specific heats, the additivity of heading 3, different gases in the different portions, and equal initial $T$ and $p$.

The specific properties of the gases have dropped out. Gibbs rests this on molecular theory: “There is perhaps no fact in the molecular theory of gases so well established as that the number of molecules in a given volume at a given temperature and pressure is the same for every kind of gas when in a state to which the laws of ideal gases apply.”[^277-9]

**How large can it be?** For $k$ different gases and $n=\sum_in_i$ moles in all,

$$0\le\Delta S\le Rn\log k .\tag{27.363a}$$

*Proof (this book's step).* Put $s(x)=-\sum_ix_i\log x_i$, with a term of value zero for $x_i=0$, so that $\Delta S=Rn\,s(x)$. No term is negative, since $0\le x_i\le1$. For the upper bound, the function $-x\log x$ is continuous on $0\le x\le1$ and has the second derivative $-1/x<0$ inside. So $s$ is concave: for two compositions $x$ and $y$ and $0\le\lambda\le1$,

$$
\begin{gathered}
s\big(\lambda x+(1-\lambda)y\big)\\
\ge\lambda\,s(x)+(1-\lambda)\,s(y).
\end{gathered}\tag{27.363b}
$$

Permute the $k$ fractions of a composition cyclically. This gives $k$ compositions with the same value of $s$, and their average has every fraction equal to $1/k$. Concavity applied to the average gives $s(1/k,\ldots,1/k)\ge s(x)$. The left side is $\log k$. The concavity is strict, so equality needs the $k$ permuted compositions to coincide, that is, equal amounts.


<figure id="fig27-32" class="fig drawn">
<a href="fig/mixing-entropy.svg"><img src="fig/mixing-entropy.svg" alt="A symmetric arch that rises from zero at x = 0 to its greatest value at x = 1/2 and falls to zero at x = 1. A point at x = 1/3 is marked with the value 0.6365." width="600" height="600"></a>
<figcaption><strong>Fig. 27.32.</strong> Modern reconstruction. The entropy of mixing of two ideal gases per mole of mixture, −x log x − (1 − x) log(1 − x). One mole with two moles gives 0.6365; equal amounts give log 2, the greatest value. </figcaption>
</figure>
**A small admixture.** As the amount of one gas goes to zero at fixed total amount, its own term goes to zero. Put $x=e^{-y}$. Then $-x\log x=ye^{-y}$, and $e^y\ge y^2/2$ for $y>0$ gives $ye^{-y}\le2/y$, which goes to zero as $y$ grows.

**Numbers.** Two gases, one mole each, in equal volumes give $\Delta S=2R\log2=11.526$ J/K. One mole of one gas and two moles of another, in volumes in the ratio 1 : 2, end with partial pressures $p/3$ and $2p/3$, and

$$
\begin{aligned}
\frac{\Delta S}{R(1\,\mathrm{mol})}&=\log 3+2\log(3/2)\\
&=\log(27/4)\simeq1.90954 .
\end{aligned}\tag{27.364}
$$

That is 15.877 J/K, or 0.6365 $R$ per mole of mixture, against the maximum $\log2=0.6931$ for two gases.

**The other functions.** At fixed $T$ and $p$ the same model gives $\Delta U=0$ and $\Delta V=0$, hence $\Delta H=0$, and therefore $\Delta G=-T\,\Delta S$. These three statements need the ideal model. A real pair of gases or liquids may change its volume and exchange heat on mixing.


<figure id="fig27-33" class="fig gallery">
<a href="img/rayleigh-1875-p311.jpg"><img src="img/rayleigh-1875-p311.jpg" alt="The opening of Rayleigh’s paper on the work that may be gained during the mixing of gases (Philosophical Magazine, April 1875, p. 311). It begins in the lower half of the page." width="1221" height="2034"></a>
<figcaption><strong>Fig. 27.33.</strong> The opening of Rayleigh’s paper on the work that may be gained during the mixing of gases (Philosophical Magazine, April 1875, p. 311). It begins in the lower half of the page. <a href="https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=325">Internet Archive</a></figcaption>
</figure>
#### 7. Work that could be gained

In April 1875, a year before April 1876, the date on the sheet that carries (278), the *Philosophical Magazine* printed Lord Rayleigh's paper “On the Work that may be gained during the Mixing of Gases”. It starts from hydrogen escaping through a plug of plaster faster than air enters, so that water rises in the tube:[^277-10]

> “Whenever then two gases are allowed to mix without the performance of work, there is dissipation of energy, and an opportunity of doing work at the expense of low temperature heat has been for ever lost. The present paper is an attempt to calculate this amount of work.”

He states the answer at once. The work for volumes $v_1$ and $v_2$ of two different gases “is the same as that which would be gained during the expansion of the first gas from volume $v_1$ to volume $v_1+v_2$, together with the work gained during the expansion of the second gas from $v_2$ to $v_1+v_2$, the expansions being supposed to be made into vacuum.” Each gas expands as if the other were absent, and pushes a piston with vacuum behind it. He assumes independent pressures: the total is the sum of those that each gas would exert alone.[^277-10]

**Three devices.** The pages of Rayleigh's paper use no wall that passes one gas. His first device condenses one gas. A piston slowly compresses hydrogen and steam at constant temperature until the steam has condensed, in the limit completely. A second piston is put in over the water, and the two are brought back to the original total volume at equal pressures. Since the gases press independently, the work spent is that of compressing each alone. His second device absorbs carbonic anhydride (carbon dioxide) from hydrogen with quicklime, at a tension that the quicklime holds constant. He then draws the general conclusion:[^277-11]

> “From the preceding considerations we may, I think, infer that the law above stated is general whenever the gases really press independently; for it is difficult to see how its truth could depend on what would seem to be the accident of the existence or non-existence of a chemical capable of absorbing one or other of the gases.”

His third device is a tall column under gravity, in which each gas settles as if alone. By lifting a small sample, compressing it and letting it fall, he finds the work for mixtures of any composition. For two pure gases, at total pressure $P_1+P_2$, his equation (6) is[^277-12]

$$W=(P_1+P_2)\log\frac{(v_1+v_2)^{v_1+v_2}}{v_1^{v_1}\,v_2^{v_2}} .$$

The paper has no symbol for entropy or for temperature. With $(P_1+P_2)v_i=n_iRT$, however, his $W$ is $T$ times (27.363). He also shows that the work for two mixtures of different composition is positive, by the inequality between arithmetic and geometric means. On equal compositions at equal total pressures he writes that “there is, of course, no possibility of doing work.”[^277-13]

**Gibbs's citation.** Gibbs cites this paper in the part of 1876, at page 220, seven pages before the passage on diffusion. He states that the work in a reversible isothermal combination or separation of ideal gas mixtures equals the sum of the works for each component undergoing its own change of density alone, and adds in a footnote:[^277-14]

> “This result has been given by Lord Rayleigh, (Phil. Mag., vol. xlix, 1875, p. 311). It will be observed that equation (279) might be deduced immediately from this principle in connection with equation (260) which expresses the properties ordinarily assumed for perfect gases.”


<figure id="fig27-34" class="fig gallery">
<a href="img/gibbs-rayleigh-note-p220.jpg"><img src="img/gibbs-rayleigh-note-p220.jpg" alt="Page 220 of Gibbs’s memoir (1876). The footnote at the foot of the page credits Lord Rayleigh with the result on the work of mixing." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.34.</strong> Page 220 of Gibbs’s memoir (1876). The footnote at the foot of the page credits Lord Rayleigh with the result on the work of mixing. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=240">Internet Archive</a></figcaption>
</figure>
So the printed memoir names Rayleigh before it reaches the increase of entropy, and says that the work rule would serve as a starting point for the free energy of a mixture. That is the route of heading 4, with a principle on work in the place of the walls. The citation does not date Gibbs's reading of the paper.

**The reversible comparison.** The two walls of heading 4 give a second path between the end states of the diffusion. Separate the mixture by drawing out vessel $B$: no work, and each gas now has the volume $V$. Then compress each gas alone, at temperature $T$, from $V$ to its old volume $v_i$. The two portions are as they were before the partition came out. Run backward, this path delivers the work

$$\begin{aligned}W_{\rm gained}&=\sum_i\int_{v_i}^{V}\frac{n_iRT}{v}\,dv\\&=T\,\Delta S .\end{aligned}\tag{27.365}$$

The energy of the gases does not change, so the work is drawn as heat $T\Delta S$ from the reservoir. The actual diffusion delivers no work and takes no heat. The equality of $W_{\rm gained}$ with the separate expansions is Rayleigh's and Gibbs's. The path through a pair of walls is this book's arrangement.

**The least work of separation (modern, this book's step).** Let the mixture be separated into pure gases at the same $T$ and $p$ by any process in which the system exchanges heat with one reservoir at $T$. The end state has the temperature of the start. The premise is that the entropy of system and reservoir together does not decrease: $\Delta S_{\rm sys}-Q/T\ge0$. With $\Delta U_{\rm sys}=Q+W_{\rm on}$ this gives $W_{\rm on}\ge\Delta U_{\rm sys}-T\Delta S_{\rm sys}=\Delta F_{\rm sys}$. For separation $\Delta F_{\rm sys}=T\,\Delta S$, where $\Delta S$ is the entropy of mixing (27.363):

$$W_{\rm on}\ge -RT\sum_in_i\log x_i .\tag{27.366}$$

Equality holds for a reversible process. For the one mole and two moles of (27.364) at 298.15 K the bound is 4734 J.

Rayleigh closes on this quantity. It is “in general small”, he writes, but when one ingredient is a small fraction, as carbonic anhydride in the air, more work is required relative to the amount obtained.[^277-15] As an example (this book's numbers), separate a binary mixture completely at 298.15 K and divide the bound (27.366) by the moles of the scarcer gas. At a mole fraction of 0.2 this is 6.20 kJ per mole, and at 0.001 it is 19.60 kJ per mole.

#### 8. One gas on both sides

<figure id="fig27-35" class="fig gallery">
<a href="img/gibbs-mixing-p228.jpg"><img src="img/gibbs-mixing-p228.jpg" alt="Page 228 of the memoir (1876). Gibbs compares two masses of the same gas with two of different gases, and says what it means to bring a system back to its first state." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.35.</strong> Page 228 of the memoir (1876). Gibbs compares two masses of the same gas with two of different gases, and says what it means to bring a system back to its first state. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=248">Internet Archive</a></figcaption>
</figure>

Now let the two portions hold the same gas. At equal $T$ and $p$ they have the same volume per unit mass, $v_1/m_1=v_2/m_2=V/(m_1+m_2)$. There is now one component, so (27.361) has one term, with one $H$, $c$ and $a$. Use it for the final mass $m_1+m_2$ in $V$, and for each initial portion:

$$
\begin{aligned}
\Delta S={}&(m_1+m_2)\Big[H+c\log T\\ &\quad{}+a\log\frac{V}{m_1+m_2}\Big]\\
&-\sum_{j=1,2}m_j\Big[H+c\log T\\ &\quad{}+a\log\frac{v_j}{m_j}\Big]\\
={}&0.
\end{aligned}\tag{27.367}
$$

It would be a mistake to use (27.362) here. That formula gives each portion its own component, which is free to have its own mass in the whole volume. Set side by side for equal initial volumes, the two cases are

$$
\Delta S=\begin{cases}(pV/T)\log2&\\\quad\text{two different gases},\\0&\\\quad\text{one gas}.\end{cases}\tag{27.368}
$$

The upper line is Gibbs's (297). He remarks on it that the value “does not depend upon the kinds of gas which are concerned”, provided that they are different, and then turns to the lower line:[^277-16]

> “When we say that when two different gases mix by diffusion, as we have supposed, the energy of the whole remains constant, and the entropy receives a certain increase, we mean that the gases could be separated and brought to the same volume and temperature which they had at first by means of certain changes in external bodies, for example, by the passage of a certain amount of heat from a warmer to a colder body. But when we say that when two gas-masses of the same kind are mixed under similar circumstances there is no change of energy or entropy, we do not mean that the gases which have been mixed can be separated without change to external bodies. On the contrary, the separation of the gases is entirely impossible. We call the energy and entropy of the gas-masses when mixed the same as when they were unmixed, because we do not recognize any difference in the substance of the two masses. So when gases of different kinds are mixed, if we ask what changes in external bodies are necessary to bring the system to its original state, we do not mean a state in which each particle shall occupy more or less exactly the same position as at some previous epoch, but only a state which shall be undistinguishable from the previous one in its sensible properties. It is to states of systems thus incompletely defined that the problems of thermodynamics relate.”


<figure id="fig27-36" class="fig gallery">
<a href="img/gibbs-mixing-p229.jpg"><img src="img/gibbs-mixing-p229.jpg" alt="Page 229 of the memoir (1876). Equation (298) gives the increase of entropy by the numbers of molecules of the two different gases that are mixed, whichever two different gases they are." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.36.</strong> Page 229 of the memoir (1876). Equation (298) gives the increase of entropy by the numbers of molecules of the two different gases that are mixed, whichever two different gases they are. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=249">Internet Archive</a></figcaption>
</figure>
The increase does not shrink as two different gases are made more alike. Gibbs presses the point with gases identical in all properties that act while they are gases, pure or mixed, but differing in their attraction for some other substance. Their mixing would raise the entropy, although the motion of each atom might be the same as in a mixing that does not:[^277-17]

> “In such respects, entropy stands strongly contrasted with energy. Again, when such gases have been mixed, there is no more impossibility of the separation of the two kinds of molecules in virtue of their ordinary motions in the gaseous mass without any especial external influence, than there is of the separation of a homogeneous gas into the same two parts into which it has once been divided, after these have once been mixed. In other words, the impossibility of an uncompensated decrease of entropy seems to be reduced to improbability.”

§31.8 shows the changed wording in which Boltzmann set the last sentence at the head of a volume of 1898. What “improbability” measures is not computed on these pages.

#### 9. What must be brought back?

**This book's reading, on the definition of state.** The two lines of (27.368) belong to two lists of state variables. If a wall or a reagent can act on one portion and not the other, the states are listed by $(T,V,m_1,m_2)$. Then “mixed” and “separated” are different states, and the way back costs the work $T\,\Delta S>0$ of (27.366). If no permitted device acts differently on the two, the states are listed by $(T,V,m)$ with $m=m_1+m_2$. The gas after the partition is replaced is then the same state as before, and nothing has to be restored. One value of $\Delta S$ belongs to each list, so the two values do not contradict each other.

This settles which states thermodynamics counts as the same, given the devices that are admitted. It proves nothing about molecules. Why the count of the statistical theory must also give zero for one gas is the subject of §35.6.

### Consequence

<figure id="fig27-37" class="fig gallery">
<a href="img/gibbs-cells-p510.jpg"><img src="img/gibbs-cells-p510.jpg" alt="Page 510 of the memoir (1878). Gibbs describes cells that give electrical work without a change of energy: hydrogen and nitrogen, and a U-shaped tube with hydrogen at two pressures. The footnote cites Rayleigh." width="920" height="1586"></a>
<figcaption><strong>Fig. 27.37.</strong> Page 510 of the memoir (1878). Gibbs describes cells that give electrical work without a change of energy: hydrogen and nitrogen, and a U-shaped tube with hydrogen at two pressures. The footnote cites Rayleigh. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=530">Internet Archive</a></figcaption>
</figure>

On the premise of Dalton's rule with equal potentials, the entropy of an ideal mixture is the sum (27.361), and removing a partition between different gases raises it by (27.363) at fixed energy. A reversible path between the same two states would have delivered the work $T\Delta S$. The diffusion delivers none. The premise itself, and the existence of the walls, are taken from experience or supposed.

In the second part of the memoir, issued in July 1878 by Gibbs's later account, the number appears again. A gas cell charged with hydrogen and nitrogen gives a current at constant energy, and its work is the work of mixing, or a part of it (§27.8).[^277-18] An electric current can be measured. What can the measurement of a reversible cell tell about the energy, the heat and the entropy of the change inside it?

## 27.8 Berlin, 2 February 1882, and Leipzig, 1892. Work from a cell and a book through the post

### Situation

On Thursday 2 February 1882 Hermann von Helmholtz read a paper on the thermodynamics of chemical processes to the Berlin Academy. Its printed introduction says that he had himself held the older view, by which the heat set free in a reaction measures the work value of the chemical forces, and that in the main the view was justified. It then says that the two do not coincide in all cases, and that a galvanic battery can deliver work without a change of temperature of corresponding size in its parts. Helmholtz therefore divided the energy of a chemical process into two parts: “die freie und die gebundene Energie” (“free and bound energy”, this book's translation). What he expected from the division stands on p. 23:[^278-1]

> “Unter Voraussetzung unbeschränkter Gültigkeit des Clausius'schen Gesetzes würden es also die Werthe der freien Energie, nicht die der durch Wärmeentwicklung sich kundgebenden gesammten Energie sein, die darüber entscheiden, in welchem Sinne die chemische Verwandtschaft thätig werden kann.”

In this book's translation: “Assuming the unrestricted validity of Clausius's law, it would thus be the values of the free energy, and not those of the total energy that shows itself in the evolution of heat, which decide in what sense chemical affinity can become active.”

Three and a half years earlier, in July 1878, the Connecticut Academy had issued the last part of Gibbs's *Equilibrium of Heterogeneous Substances*. Its closing pages are about the electromotive force of cells, and they ask the same question: is the electrical work of a cell equal to the decrease of the energy of the substances in it? If it is not, what else has to be measured?

### Work

#### 1. What the source of work must supply

Gibbs begins with a definition that selects the cells for which equations can hold. A current through a galvanic or electrolytic cell changes its state. “If no changes take place in the cell except during the passage of the current, and all changes which accompany the current can be reversed by reversing the current, the cell may be called a perfect electro-chemical apparatus.” There are two conditions. Nothing happens in the cell while no charge passes, and what a charge does is undone when the same charge passes back.[^278-2]

Gibbs then counts four external actions on a cell: the supply of electricity at one electrode and its withdrawal at the other, the supply or withdrawal of heat, gravity, and the motion of the surfaces that enclose the apparatus, as when gas is set free. His equation (691) states that the increase of the energy is the sum of these four supplies. Let $V'$ and $V''$ be the electric potentials in pieces of the same metal joined to the anode and the cathode, as Gibbs defines them, and put $E=V''-V'$, the electromotive force. Let $dq$ be the positive charge delivered in the direction in which the cell does the positive electrical work $E\,dq$. Gibbs writes $de$ for this charge. Let $\delta W_G$ and $\delta W_P$ be the work done **on** the cell by gravity and by the external pressure.

**Exact for reversible changes of a perfect apparatus.** The premises are that all parts of the cell have one temperature $T$ and that the entropy of the cell changes only by the heat that it receives, so that the heat is $T\,dS$. This is Gibbs's (692). Then, in modern notation, his (693) reads[^278-2]

$$dU=T\,dS-E\,dq+\delta W_G+\delta W_P .\tag{27.421}$$

In a cell of ordinary size the work of gravity and the pressure differences between parts can be neglected, as Gibbs notes on p. 520. Let the external pressure $p$ be uniform and constant, so that $\delta W_P=-p\,dV$, and hold $T$ constant. The differential of $G=U-TS+pV$ is then $dU-T\,dS+p\,dV$, and (27.421) leaves $-E\,dq$. In a rigid enclosure $\delta W_P=0$, and the same argument applies to $F=U-TS$. Therefore

$$\begin{aligned}
E\,dq&=-dG &&(T,p\text{ fixed}),\\
E\,dq&=-dF &&(T,V\text{ fixed}).
\end{aligned}\tag{27.422}$$

These are Gibbs's (699) and, with the gravity term of (697) dropped and the enclosure rigid, (697). He writes $\zeta$ for $G$ and $\psi$ for $F$. The electrical work is the decrease of a different function according to what is held fixed, and in neither case is the function the energy $U$. The difference is $T\,dS$ and, at constant pressure, $-p\,dV$.[^278-3]

On p. 503 Gibbs had already connected the same electromotive force with the potentials of §27.4: when the conditions of equilibrium hold in a cell, $E$ is equal to the difference of the potentials of an ion at the two electrodes, multiplied by the mass of that ion that goes with a unit of charge. A voltmeter therefore reads a difference of chemical potentials.[^278-4]


<figure id="fig27-38" class="fig gallery">
<a href="img/gibbs-electrical.jpg"><img src="img/gibbs-electrical.jpg" alt="Page 520 of the memoir (1878). In equation (697) the work of the outside pressure stands separately; in (699) it is included in the function ζ, at constant temperature and pressure." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.38.</strong> Page 520 of the memoir (1878). In equation (697) the work of the outside pressure stands separately; in (699) it is included in the function ζ, at constant temperature and pressure. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=540">Internet Archive</a></figcaption>
</figure>
#### 2. A cell that is not perfect

Real cells have resistance, their liquids diffuse, and some changes go on with no current. Gibbs keeps the energy balance for such cells, since the first law does not ask for reversibility. He keeps one more premise, that all parts of the cell have the same temperature, and replaces the equality for the entropy by the inequality (695), $d\eta\ge dQ/t$, where $\eta$ is his entropy and $t$ his temperature.[^278-5]

**Exact for any cell between end states at the bath temperature.** The premises are: the cell exchanges heat with one bath at temperature $T$; it starts and ends in equilibrium at $T$; the external pressure $p$ is constant; gravity is neglected; and the electrical work and the work of expansion are the work terms. Let $Q$ be the heat received and $W_{\rm el}=E_{\rm a}q$ the electrical work actually delivered while the charge $q$ passes, with $E_{\rm a}$ the actual mean voltage between the terminals. Then $\Delta U=Q-W_{\rm el}-p\,\Delta V$. The entropy of cell and bath together cannot decrease (§27.4), so

$$Q\le T\,\Delta S .\tag{27.422a}$$

Substituting $Q$ from the energy balance gives $W_{\rm el}\le-(\Delta U-T\,\Delta S+p\,\Delta V)$. That is,

$$
\begin{gathered}
E_{\rm a}\,q\le-\Delta G\quad(T,p),\\
E_{\rm a}\,q\le-\Delta F\quad(T,V).
\end{gathered}\tag{27.422b}
$$

The second statement follows in the same way for a rigid enclosure. These are Gibbs's (696), (698) and (700) for finite passages of charge. To turn them into statements about voltages one more premise is needed: the passage is so small that the reversible voltage $E=-\Delta G/q$ is the same at its start and its end. An inequality cannot be divided by a charge without regard to its sign. If the cell delivers current, $q>0$; if an outside source charges it, $q<0$. Hence

$$
\begin{gathered}
E_{\rm a}\le E\\
(q>0,\ \\
\text{the cell delivers current}),\\[4pt]
E_{\rm a}\ge E\\
(q<0,\ \\
\text{the cell is charged}).
\end{gathered}\tag{27.422c}
$$

A working cell gives less than its reversible voltage, and charging it costs more. Gibbs put the same two sides in words in 1887, for the decomposition of water: the reversible value “would be a limit below which the electromotive force required in an actual cell used electrolytically could not fall, and above which the electromotive force of any such cell used to produce a current (as in a Grove's gas battery) could not reach.” The inequalities fix a side. They give no value for the gap, which depends on the resistance and on the other irreversible processes of the particular cell.[^278-6]

#### 3. Four arguments against the simple rule

The simple rule sets the electrical work equal to the decrease of energy, with a correction for the work of the atmosphere at most. In (27.421) this amounts to $T\,dS=0$. Gibbs begins p. 510 by saying that the heat terms are often neglected in cells held at constant temperature, and continues: “It does not appear that this assumption is justified by any sufficient reason. In fact, it is easy to find a case in which the electromotive force is determined entirely by the term $t\,d\eta/de$ in (694), all the other terms in the second member of the equation vanishing.” Equation (694) is (693) solved for $E$. What follows is a series of cases. Four of them are taken here, each with what it assumes.[^278-7]

**Work with no change of energy.** A Grove gas battery is charged with hydrogen on one side and nitrogen on the other. As current flows, hydrogen passes over into the nitrogen. For ideal gases at one temperature this process leaves the energy unchanged. The work of the external pressure is nothing and that of gravity is, or may be, nothing. Yet there is a current. The work that the current can do is the work, or part of the work, that could be gained by letting the gases mix in other ways. “This is equal,” Gibbs writes, “as has been shown by Lord Rayleigh, to the work which may be gained by allowing each gas separately to expand at constant temperature from its initial volume to the volume occupied by the two gases together.” He adds that it equals the increase of entropy multiplied by the temperature, by his (278) and (279) on page 217, and he refers also to page 220. The entropy of mixing of §27.7 has become an electrical quantity.[^278-7]

**Hydrogen at two pressures.** Gibbs then removes the nitrogen. A U-shaped tube of acidulated water has an electrode in each arm, with pure hydrogen over each, under weighted pistons that keep two unequal pressures $p_1>p_2$, “as of one and two atmospheres”. The difference of pressure is balanced by a difference of height of the two water columns. He argues that such an apparatus has an electromotive force that carries hydrogen from the denser to the rarer mass, since carrying it back by an external source cannot cost less than pumping the gas. If the resistances could be made to vanish, the electromotive force would be $t\,d\eta/de$ “as a very close approximation”. He adds that gravity keeps the two pressures apart but cannot be the source of the work, since the work of gravity on this passage is negative.[^278-8]

Gibbs gives no number. The following computation is this book's step. Its premises are: hydrogen is an ideal gas; both sides and the water are at one temperature $T$; the pistons keep $p_1$ and $p_2$ constant; the passage is reversible; the water with its acid is the same after the passage as before; and gravity is neglected. Let one mole of hydrogen molecules pass. Its energy does not change. The piston at $p_1$ does the work $p_1V_1=RT$ on the cell as the volume there shrinks, and the cell does the work $p_2V_2=RT$ on the other piston, so the net pressure work is zero. The entropy of the mole of gas rises by $R\log(p_1/p_2)$. The charge that passes is $2F_{\rm c}$, with $F_{\rm c}$ the charge of one mole of unit charges, because each hydrogen molecule travels as two ions. This count and $F_{\rm c}$ are modern. Then (27.421) gives $E\cdot 2F_{\rm c}=T\,\Delta S$, or

$$E=\frac{RT}{2F_{\rm c}}\log\frac{p_1}{p_2}.\tag{27.422d}$$

For $p_1/p_2=2$ at 298.15 K, with $R=8.314462618$ J/(mol K) and $F_{\rm c}=96485.33$ C/mol,

$$E=8.90\ \text{mV}.\tag{27.422e}$$

The electrical work per mole is 1718 J. The neglected work against gravity, for about 2 g of hydrogen carried through the 10.3 m of water that balance one atmosphere, is 0.20 J, a little more than one ten-thousandth part.

**The heat of a reaction and the temperature at which it can be had.** A kilogram of hydrogen burning with eight kilograms of oxygen to liquid water gives about 34,000 calories. This book reads Gibbs's calorie as the heat for a kilogram of water. “*But this heat cannot be obtained at any temperature desired.*” At high temperatures the water does not fully form. Gibbs quotes Sainte-Claire Deville that the flame of hydrogen and oxygen can hardly exceed 2500 °C, where less than half of the gases are combined. Now 10 calories at 2500 °C are reversibly convertible into one calorie at 4 °C together with the mechanical work of 9 calories. Suppose, against the facts just quoted, that all the 34,000 calories could be had at 2500 °C and no higher. Then a perfect cell working at ordinary temperature should give as electrical work[^278-9]

$$\frac{W}{Q_\theta}=1-\frac{277}{2773}=0.900,\tag{27.422f}$$

where $Q_\theta=34{,}000$ calories is the heat of combustion. The remainder, about 3,400 calories, appears as heat in the cell or its surroundings. The computation is Carnot's: heat $Q_\theta$ taken at $T_2=2773$ K can deliver at most $Q_\theta(1-T_1/T_2)$ when the rest goes to $T_1=277$ K. Gibbs adds that 2500 °C is, according to all indications, far too high an estimate, so that the reversible voltage of water is considerably less than nine tenths of the value that the simple rule gives. He had stated the general point before the example: “the phenomena of chemical combination do not in general seem to indicate any possibility of obtaining from the combination of substances by any process whatever an amount of mechanical work which is equivalent to the heat produced by the direct union of the substances.”[^278-9]

**No jump at a melting point.** The fourth argument is the sharpest test of the rule, because it uses a single metal as ion and electrode. Let the temperature be at the melting point of the metal. A small change of temperature decides whether the metal is deposited as solid or as liquid. The energy change of the cell then differs by the heat of melting. A rule that reads the voltage from the energy alone predicts a jump. Gibbs says that experiment shows none, and that with the entropy term there ought to be none, since the energy and $t$ times the entropy differ by the same amount.[^278-10]

This book's step, in the potentials of §27.6: at the melting temperature $T_{\rm m}$ and the given pressure, solid and liquid metal have equal chemical potentials. The two reactions of the cell, ending in solid or in liquid metal, therefore have the same $\Delta G$, and the same $E$. Their slopes differ. Let $L$ be the heat of melting of the amount of metal that goes with the charge $q$, let $E_{\rm s}$ and $E_{\rm l}$ be the voltages for deposition as solid and as liquid, and use $\partial G/\partial T=-S$:

$$
\begin{gathered}
E_{\rm s}(T_{\rm m})=E_{\rm l}(T_{\rm m}),\\
\left|\frac{dE_{\rm s}}{dT}-\frac{dE_{\rm l}}{dT}\right|_{T_{\rm m}}=\frac{L}{q\,T_{\rm m}} .
\end{gathered}\tag{27.422g}
$$

So the curve of voltage against temperature is predicted to have a corner at $T_{\rm m}$ and no step. Gibbs's footnote supplies the measurement, by Raoult, on a bismuth electrode in a solution of bismuth phosphate in phosphoric acid. The measurement equation is the comparison of the voltage above and below melting. The data as printed: bismuth absorbs 885 calories per equivalent of 70 kg in melting, and a Daniell cell yields about 24,000 calories of electrical work per equivalent, so that the simple rule predicts a step of 0.037 of a Daniell cell. Raoult saw no sudden change, and a change of temperature from about fifteen degrees above to about fifteen degrees below the melting point altered the voltage by 0.002 of a Daniell cell, about one eighteenth of the predicted step. The inference is that the step is absent. Gibbs prints no uncertainty. Experiments on lead and tin, he says, gave similar results.[^278-10]

Two further cases on pp. 511 and 512 lead to the same conclusion. One concerns cells whose two electrodes dip into a salt solution of unequal strength; it comes back below. In the other, one electrode is zinc and the other zinc dissolved in mercury. Heat is absorbed when zinc dissolves in mercury, so the energy rises when zinc goes over. Yet, Gibbs argues, the electromotive force cannot act in the direction that would carry zinc from the amalgam back to the pure zinc: that zinc could then be dissolved again directly, and the round would give work without limit from the heat of a bath at one temperature.[^278-11]

#### 4. What Favre's calorimeter said

Gibbs also had numbers. Favre had measured in a calorimeter the heat that various cells give off or take up while they drive a current through a large outside resistance. Gibbs printed the results on pp. 515 to 517 in calories per equivalent. This book writes $W$ for his electrical work $(V''-V')\,\Delta e$, $\Delta\epsilon$ for his change of energy, $W_P$ for his $\Delta W_P$, the work of the atmosphere on the cell, and $Q$ for his $\Delta Q$, the heat received. The last column is this book's.[^278-12]

| Cell | $W$ | $\Delta\epsilon$ | $W_P$ | $Q$ | $Q/W$ |
|---|---|---|---|---|---|
| Daniell | 24327 | −25394 | none printed | −1067 | −0.0439 |
| Grove, HNO₆+7HO | 46781 | −41824 | none printed | +4957 | +0.1060 |
| Grove, HNO₆+HO | 49847 | −52714 | none printed | −2867 | −0.0575 |
| Cd, Pt in HCl | 9256 | −8258 | −290 | +1288 | +0.1392 |
| Zn, Pt in HCl, one series | 16950 | −16189 | −290 | +1051 | +0.0620 |
| Zn, Pt in HCl, later series | 16738 | −17702 | −290 | −674 | −0.0403 |

The formulas for the Grove cell are printed in the older notation for nitric acid with seven equivalents of water and with one. For the Daniell cell the equivalent is 32.6 kg of zinc, and 24,327 of these calories per 1000 moles of unit charge correspond to 1.055 V, a conversion that is this book's.


<figure id="fig27-39" class="fig drawn">
<a href="fig/favre-cells.svg"><img src="fig/favre-cells.svg" alt="Three bars for each of six cells: decrease of energy, electrical work and heat received. The heat bar is positive for the Grove cell with seven equivalents of water, the cadmium cell and one zinc series, and negative for the other three." width="600" height="1000"></a>
<figcaption><strong>Fig. 27.39.</strong> Modern reconstruction as a chart of Favre's numbers as Gibbs prints them. The three cells with a printed work of the atmosphere (290 calories) are the last three; that term is not drawn. </figcaption>
</figure>
**The measurement equation** is the energy balance for the whole passage,

$$W=-\Delta\epsilon+W_P+Q .\tag{27.422h}$$

It holds in each row to the last digit. This is not a test of the first law, because some columns are obtained from the others. For the Daniell cell $Q$ was measured directly, and $W$ was found by subtracting $-Q$ from $-\Delta\epsilon$. For the cadmium cell Gibbs says in a footnote that the total heat of the whole circuit, 7968 calories, was measured; $W$ is that total plus $Q$, and $-\Delta\epsilon$ is that total less $W_P$, which is computed from the hydrogen set free.[^278-13]

**The inference.** $Q$ is not zero in any of the six rows, and it is positive in three. A cell with $Q>0$ takes heat from its surroundings and turns it into electrical work, so its electromotive force is larger than the decrease of energy can account for. In the cell with the weaker nitric acid the excess is nearly one eighth, and in the cadmium cell, after the work of the atmosphere is counted, nearly one sixth. Gibbs calls the Daniell cell “a notable example” of the correspondence between voltage and energy that some cells show, and of the cells in common use the one that most nearly approaches reversibility; its electrical work is 4.2 percent less than the decrease of energy.[^278-12]

**The uncertainty.** Gibbs prints no error bars. He states what he can. The heat $Q$ came from direct measurement in the calorimeter, with a rheostat outside so large that the resistance of the cell was neglected; this neglect would make the absorbed heat too small. Apart from it, he says, the error of $Q$ must be very small compared with that of $W$ or of $\Delta\epsilon$, which in general rest on the comparison of several calorimetric measurements involving much greater quantities of heat. For the Daniell cell the correction for resistance would reduce $-Q$ and raise $W$. The two series with zinc differ by $1051-(-674)=1725$ calories and in sign. Gibbs supposes a difference of the conditions, and he reports that Favre's larger memoir of 1877 does not mention the absorption of heat in this cell or in the cadmium cell. That may show a preference of Favre for the later series; Gibbs holds that the absorption was nevertheless directly observed in repeated experiments. For the electrolysis of hydrochloric acid through a porous wall he prints a seventh case, with electrical work of 34,825 calories spent on the cell and 2113 calories of heat absorbed, so that $\Delta\epsilon-W_P=36{,}938$.[^278-14]

One limit is decisive for what follows. “In considering the numbers which have been cited,” Gibbs writes, “we should remember that when hydrogen is evolved as gas the process is in general very far from reversible.” In a perfect apparatus the same changes in the cell would give much more electrical work or take much less, and the difference in $Q$ might be thousands of calories. The table therefore shows that heat is absorbed in some cells, which the simple rule does not allow. It does not test the value of the reversible heat.[^278-15]

#### 5. Helmholtz's function

Helmholtz did not start from cells with gas. He started from the two laws in the form that Clausius had given them for a body whose state is set by the temperature and one other quantity, and allowed any finite number of such quantities. On p. 28 he writes $\vartheta$ for the absolute temperature and $p_{\mathfrak a}$ for the independent parameters, which are not pressures. The parameters are written $x_a$ here, and the work that the system delivers when they change is $\sum_aP_a\,dx_a$. His chain has five links.[^278-16]

1. The first law: the heat $dQ$, times the mechanical equivalent $J$ of the heat unit, is $\partial U/\partial\vartheta\,d\vartheta+\sum_a(\partial U/\partial x_a+P_a)\,dx_a$.
2. The second law: for a completely reversible cycle $\int dQ/\vartheta=0$, so $dQ/\vartheta$ is the differential of a function $S$ of temperature and parameters.
3. Comparing the two, he gets $J\,\partial S/\partial\vartheta=(1/\vartheta)\,\partial U/\partial\vartheta$ and $J\,\partial S/\partial x_a=(1/\vartheta)(\partial U/\partial x_a+P_a)$.
4. From these, $P_a$ is the derivative with respect to $x_a$ of $J\vartheta S-U$. He sets $\mathfrak F=U-J\vartheta S$, so that $P_a=-\partial\mathfrak F/\partial x_a$: at constant temperature $\mathfrak F$ plays the part of a potential energy.
5. Differentiating $\mathfrak F$ in temperature and using link 3 gives $\partial\mathfrak F/\partial\vartheta=-JS$, and from it $U=\mathfrak F-\vartheta\,\partial\mathfrak F/\partial\vartheta$.

Then on p. 33 he names the function: “Ich schlage deshalb vor, diese Grösse die freie Energie des Körpersystems zu nennen” (“I therefore propose to call this quantity the free energy of the system of bodies”, this book's translation). The rest, $U-\mathfrak F=J\vartheta S$, is the bound energy, the work equivalent of the heat that would have to be put in at temperature $\vartheta$ to produce the entropy $S$. One function of temperature and parameters now gives the work, the entropy and the energy.[^278-17]

**The gap** is in link 1. Writing the work as $\sum_aP_a\,dx_a$, with no term in $d\vartheta$, assumes that a change of temperature with fixed parameters does no work. The print of 1882 does not say so. Take a gas and choose its pressure as the parameter: heating it at fixed pressure does the work $p\,dV$, and then $(\partial F/\partial T)_p=-S-p\,(\partial V/\partial T)_p$, not $-S$. With the volume as parameter the premise holds. A later addition to the text, as printed in Planck's edition of 1902, states the restriction: the theorems hold only if the parameters are chosen so that at constant parameters “Aenderung der Temperatur mit keiner Arbeitsleistung verbunden ist” (“no work is done in a change of temperature”, this book's translation).[^278-18]

**Exact for a smooth reversible family of states, with that restriction.** This book's step, in modern units: let $U$ and $S$ be smooth functions of $T>0$ and the $x_a$, let the reversible heat be $T\,dS$ and the delivered work $\sum_aP_a\,dx_a$. Then $dU=T\,dS-\sum_aP_a\,dx_a$, and differentiating $F=U-TS$ gives

$$
\begin{gathered}
dF=-S\,dT-\sum_a P_a\,dx_a,\qquad\\
U=F-T\left(\frac{\partial F}{\partial T}\right)_{\{x_a\}}.
\end{gathered}\tag{27.423}
$$

The second formula is $U=F+TS$ with $-S$ replaced by the temperature derivative. For a gas with $x=V$ and $P=p$ the first is the relation for $F$ in (27.242).

The heat capacity at fixed parameters is $C_x=(\partial U/\partial T)_x$. Differentiating the second formula of (27.423) gives

$$C_x=-T\left(\frac{\partial^2F}{\partial T^2}\right)_{x} .\tag{27.423a}$$

**Sign theorem.** If $C_x>0$ and $T>0$, then $F$ is concave in $T$ at fixed parameters, and $S=-F_T$ and $U$ rise with temperature. The premise $C_x>0$ is a property of stable equilibrium states, (27.218); it does not follow from (27.423). It says nothing about the curvature of $F$ in the $x_a$. Helmholtz saw that the premise was one: that the capacity is necessarily positive, he writes on p. 39, “wird in allen thermodynamischen Untersuchungen stillschweigend vorausgesetzt” (“is tacitly assumed in all thermodynamic investigations”, this book's translation), but is an essential condition for heat to give work only in passing from higher to lower temperature.[^278-19]

His answer to the question of the section is on p. 37. If a process runs irreversibly and delivers no work, the heat given off is $U_1-U_2$; this, he says, is the quantity that had been determined in studies of the heat of chemical processes. But “Die freie Arbeit beim isothermen Uebergang ist davon wesentlich verschieden” (“The free work in an isothermal transition is essentially different from it”, this book's translation), namely $\mathfrak F_1-\mathfrak F_2$. It cannot be found by determining the total heat. He also states the test for equilibrium at a given temperature: no change of the parameters that can occur may lower $\mathfrak F$.[^278-20]

The print of 1882 has faults that a reader who follows the chain will meet. On p. 29 the cycle integral carries an extra factor $d\vartheta$; Planck says that he suppressed it as a misprint. The labels (1k) and (1l) are used on p. 32 and used again on p. 34, where Planck's text has other letters. On p. 35, for a family of changes with $S=\partial\sigma/\partial\vartheta$, the print has $dW=d\mathfrak F-J\,d\sigma$, where the general formula above it requires $dW=-d\mathfrak F-J\,d\sigma$. The fourth is in the cell estimate that follows.[^278-21]

#### 6. What the temperature slope tells the experimenter

For a cell with the other parameters fixed, take the charge as the one parameter. Then $dF=-S\,dT-E\,dq$, so that $F_T=-S$ and $F_q=-E$. On a smooth branch the two mixed derivatives of $F$ are equal:

$$\left(\frac{\partial S}{\partial q}\right)_T=\left(\frac{\partial E}{\partial T}\right)_q .\tag{27.423b}$$

Helmholtz derived the same equality on pp. 24 and 25 from the two laws written out for $U(\vartheta,\varepsilon)$, where $\varepsilon$ is his charge and $p$ his electromotive force. The heat received at constant temperature is $T\,dS$. Divided by the electrical work, for $E>0$ and $dq>0$,

$$\frac{\delta Q_{\rm rev}}{E\,dq}=\frac{T}{E}\left(\frac{\partial E}{\partial T}\right)_q .\tag{27.424}$$

**Exact for a reversible cell.** A cell whose voltage rises with temperature takes heat from its bath while it delivers current. A cell whose voltage falls gives heat off. No calorimeter appears on the right side: two readings of a voltage at two temperatures give an estimate of the reversible heat for each unit of charge. Helmholtz states the experimental reason on p. 25. The reversible heat is mostly small, and in a strongly working cell it would be hard to find among the much larger heat of the resistance, which grows with the square of the current. “Dagegen lässt sich viel leichter und mit grosser Schärfe ermitteln, ob die elektromotorische Kraft eines constanten galvanischen Elements mit steigender Temperatur ab- oder zunimmt” (“It can on the other hand be determined much more easily, and sharply, whether the electromotive force of a constant galvanic element falls or rises with rising temperature”, this book's translation).[^278-22]

At constant pressure the same relation holds with $G$ in place of $F$. Gibbs derived it in a letter to Oliver Lodge, the secretary of the Electrolysis Committee of the British Association, dated New Haven, 21 November 1887. It is a derivation from after Helmholtz's paper, and Gibbs says that its method differs from his. Gibbs writes $E$ for $V'-V''$, the negative of the electromotive force of this book. His equation (8) is $E=\epsilon''-\epsilon'-t(\eta''-\eta')+p(v''-v')$, with one accent for the values before the unit of charge passes and two for those after it. He lets the temperature vary at constant pressure. Each of the two states obeys $d\epsilon=t\,d\eta-p\,dv$, and all terms cancel except (10), $dE=(\eta'-\eta'')\,dt$. The reversible heat $Q$ received while the charge passes is $t(\eta''-\eta')$. Hence his (11), $dE/dt=-Q/t$, “which is Helmholtz's equation.”[^278-23]

With the sign of this book, $E\to-E$, (11) reads $dE/dT=Q/T$. In the notation used here,

$$
\begin{gathered}
\frac{\delta Q_{\rm rev}}{E\,dq}=\frac{T}{E}\left(\frac{\partial E}{\partial T}\right)_{p},\\
E=-\left(\frac{\partial G}{\partial q}\right)_{T,p}.
\end{gathered}\tag{27.424a}
$$

This is (27.424) at constant pressure instead of constant volume. Gibbs states the limit of the result in the same letter. The equations are not to be applied to real cells except so far as they approach reversible action. The equations for the voltage itself give limits for real cells when the equality signs are replaced by inequalities, but “we cannot get anything by differentiating an inequality”: the letter shows that the side of (11) that is greater in an irreversible cell is not determined. Helmholtz's proof, he says, indicates nothing either unless the condition of reversibility is fulfilled.[^278-23]

For the energy, $U=F+TS$ gives at constant temperature $\partial U/\partial q=-E+T\,\partial S/\partial q$, so by (27.423b)

$$\left(\frac{\partial U}{\partial q}\right)_T=-E+T\left(\frac{\partial E}{\partial T}\right)_q .\tag{27.424b}$$

#### 7. Six hundredths, eight hundredths, three hundredths of a percent

The numbers of Helmholtz stand on p. 26. He first says what he had found on Daniell cells with zinc in zinc sulfate solution, which are reversible: the voltage falls with rising temperature when the zinc solution is moderately or very concentrated, and rises when it is very dilute. Between the two lies a case without a noticeable dependence on temperature, which with concentrated copper solution occurs for a zinc solution of specific gravity about 1.04. He then turns to the cells of Latimer Clark, with mercury, mercurous sulfate, a concentrated zinc solution and amalgamated zinc, which can be sealed in glass and have no diffusion between two liquids.[^278-24]

> “Hr. L. Clark selbst hat angegeben, dass die Kraft bei Steigerung um 1° C. um 0.06 Procent abnimmt.” … “Ich fand jene Grösse dann 0.08 Procent; sie nahm bei starker Verdünnung der Zinklösung bis auf 0.03 ab, wobei andererseits die elektromotorische Kraft erheblich anwuchs.”

In this book's translation: “Mr. L. Clark himself has stated that the force decreases by 0.06 percent for a rise of 1 °C.” … “I then found that quantity to be 0.08 percent; on strong dilution of the zinc solution it decreased to 0.03, while the electromotive force on the other hand rose considerably.” The word “then” refers to the preparation with the largest variation, in which powdered zinc salt lies both on the mercury and on the liquid amalgam. A further cell of the same kind with mercurous chloride and zinc chloride showed, on strong dilution, a small increase of the force with temperature.[^278-24]

**The measurement equation** is (27.424) with a finite difference in place of the derivative: $(1/E)\,dE/dT\approx\Delta E/(E\,\Delta T)$, for one cell in one chemical state, at currents so small that the heat of the resistance can be neglected.

**The data** are the three fractional slopes $-0.0006$, $-0.0008$ and $-0.0003$ per degree, and the two statements in words, no noticeable change and a small rise. No voltage, temperature or number of readings is printed with them.


<figure id="fig27-40" class="fig gallery">
<a href="img/helmholtz-cell-data-1882.jpg"><img src="img/helmholtz-cell-data-1882.jpg" alt="Helmholtz’s paper of 2 February 1882 (Sitzungsberichte of the Berlin Academy, p. 26). The lower paragraph sets Clark’s 0.06 percent beside Helmholtz’s own 0.08 percent with powdered zinc salt and 0.03 percent in strongly diluted solution. The ratio 1 to 4.2 is the heat released against the electrical work in the concentrated case." width="1400" height="2143"></a>
<figcaption><strong>Fig. 27.40.</strong> Helmholtz’s paper of 2 February 1882 (Sitzungsberichte of the Berlin Academy, p. 26). The lower paragraph sets Clark’s 0.06 percent beside Helmholtz’s own 0.08 percent with powdered zinc salt and 0.03 percent in strongly diluted solution. The ratio 1 to 4.2 is the heat released against the electrical work in the concentrated case. <a href="https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&amp;pn=41">BBAW digital library</a></figcaption>
</figure>
**The inference.** For the most concentrated case Helmholtz states that the work given off as heat is to the work that reappears as electromotive force “wie” $\vartheta\,\partial p/\partial\vartheta:p=1:4.2$. The left side is negative, since the voltage falls, while $1:4.2$ is positive: the formula as printed lacks a minus sign for the heat that is given off. The temperature is not stated on the page. Planck's note of 1902 supplies $\vartheta=273+25=298$, and then[^278-25]

$$
\begin{gathered}
298\times\frac{0.08}{100}=0.2384\\
=\frac{1}{4.194630\ldots}\simeq\frac{1}{4.2}.
\end{gathered}\tag{27.425}
$$

So the concentrated cell gives off as heat about 24 parts for each 100 parts of electrical work. The same temperature gives, by this book's computation, ratios of 0.1788 for Clark's 0.06 percent and 0.0894 for the dilute preparation. Helmholtz offers a reason for the large value: in the concentrated case the zinc sulfate newly formed by the current cannot dissolve, its latent heat of solution is not used up, and more heat appears in the cell although the electromotive force is weaker.[^278-24]

By (27.424b) the energy of this cell falls, per unit charge, by $1.2384\,E$. Reading the decrease of energy from the voltage alone would make it too small by 19.25 percent.

**The uncertainty.** The print gives none. A bound follows from the digits under one assumption, that 0.08 was rounded to the nearest 0.01 percent. With 298 held fixed the magnitude of the ratio then lies between

$$0.2235\quad\text{and}\quad0.2533.\tag{27.426}$$

If the two printed figures are taken as exact, the temperature can be read back from them, which gives

$$T=\frac{1}{4.2\times0.0008}=297.6\ \text{K}.\tag{27.427}$$

This agrees with Planck's 25 °C, but it does not fix it. If 4.2 is a rounding of a value between 4.15 and 4.25, $T$ lies between 294.1 and 301.2 K; if 0.08 is rounded as well, between 276.8 and 321.3 K, that is from 4 °C to 48 °C. The interval (27.426) measures one rounding. It does not measure the errors of the cells, the voltmeter or the thermometer, for which the paper gives no data.

The three preparations are different cells. A mean of 0.06, 0.08 and 0.03 would mix different chemistry and have no meaning. What they show together is that the ratio of reversible heat to electrical work, in a cell of one type, changes with the strength of its solution by more than a factor of two.

#### 8. Who had read whom?

Gibbs's pages of 1878 cite Helmholtz. On p. 511, a sheet dated June 1878, Gibbs considers the currents between a salt solution of unequal strength at two electrodes, “which have recently been investigated theoretically and experimentally by MM. Helmholtz and Moser”, with a footnote to the *Annalen der Physik und Chemie* of February 1878. His point is that the simple rule would forbid such a current whenever mixing the two solutions gives no heat, and would permit it, when mixing produces cold, only in the direction that increases the difference of strength. Such conclusions, he writes, would be “quite irreconcilable with the theory of the phenomena given by Professor Helmholtz.” So the American paper used a recent Berlin result as a fixed point against the energy rule. Helmholtz's concentration cells are treated in §30.7.[^278-26]

The paper of 1882 refers on p. 24 to Helmholtz's own communication of 26 November 1877 on currents caused by differences of concentration, and says that the question how the electromotive force of cells with unpolarized electrodes is connected with the chemical changes in them had led him to the concept of free chemical energy. No citation of Gibbs was found in its pages, 22 to 39. A printed citation is missing; that does not show whether Helmholtz had seen the memoir. No document read for this book shows that Helmholtz knew it in February 1882, and nothing here establishes that he did not.[^278-27]

In his letter to Lodge of 21 November 1887 Gibbs cited the paper of 1882, pp. 24 and 25. He had written to Lodge already on 8 January 1887, after receiving a proof of Lodge's report on electrolysis with an invitation to comment. That letter asks whether two radicals that give a quantity of heat when they unite directly will give the same amount of electrical work in a cell, and answers: “Certainly not, unless the radicles can produce the heat at an infinitely high temperature, which is not, so far as we know, the usual case.” If $t''$ is the highest temperature at which the heat can be produced, and $t'$ that of the cell, a perfect cell gives the fraction $(t''-t')/t''$ as work and the rest as reversible heat. This is (27.422f) in general form.[^278-28]

The same letter separates two problems. The equation of Joule, Helmholtz and Thomson relates the electromotive force to the reversible heat, so that with a cell set up one of the two can be found from the other. “But the considerations just adduced enable us to predict both the electromotive force and the reversible heat without setting up the cell at all.” For that, the heat of union is not enough; the data must relate to entropy as well as to energy, which Gibbs calls “a field of inquiry which has been far too much neglected.” He points Lodge to pp. 510 to 519 of his own paper, sends the second part, and says that his separate copies of the first part had long been exhausted.[^278-28]

The second letter turns the argument into a cycle. After a unit of charge has passed, the cell is brought back to its first state by reversible chemical processes, which take work and heat from outside. The first law sets the sum of all work and heat to zero, and the second sets to zero the sum of each portion of heat divided by the temperature at which it is received. The result gives the electromotive force from quantities that can be measured “*without setting up the cell*.” If all the heat of the return passes at one temperature $t''$, then in Gibbs's symbols $V''-V'=[Q](t''-t')/t''+[W]+W_P$, with brackets for the return processes and $W_P$ the work of the atmosphere during the passage of current. For processes spread over several temperatures he defines $t''$ by $[Q]/t''=\int d[Q]/t$. When the current separates radicals whose reunion gives out heat, this $t''$ is the highest temperature at which the whole of that heat could be obtained. He notes that the equation which gives the voltage from the energy and the entropy, his (5), is his (694) of 1878 with gravity left out.[^278-23]

A reviewer in *Nature*, who did not sign the notice, drew the comparison in 1892. With the theory of the cell at the end of Gibbs's paper, the reviewer wrote, “distinctly for the first time is it pointed out that the electromotive force of the cell depends on other factors than the variations of its energy. Von Helmholtz's theory, which differs from that given by Prof. Gibbs only in the greater fulness of detail, was not published till 1882.” The words “first” and “only” are the reviewer's judgment. What the documents show is narrower. Gibbs's equations of 1878 and Helmholtz's equations of 1882 agree for the cell; Gibbs's citation runs to Helmholtz in both 1878 and 1887; and the pages of 1882 do not cite Gibbs.[^278-29]

#### 9. Six dollars for a volume

On 26 April 1887 Wilhelm Ostwald wrote from Riga to ask Gibbs to contribute to the journal of physical chemistry that he had begun that year with J. H. van 't Hoff. He added a second request: “Your comprehensive treatise in Vol. III of the ‘Connecticut Transactions,’ which is fundamental for the application of thermodynamics to chemical problems, is not readily accessible; couldn't you decide to reprint it in a revised form that is expanded and illustrated with examples of which there is now no lack?” He offered to find a publisher and a translator for a German edition. Gibbs replied on 3 August that he was not able to make any engagements.[^278-30]

The copies were the practical difficulty. “My extra copies have been long since exhausted,” Gibbs wrote on 26 October 1888, “it can only be obtained by purchasing Vol. III of the ‘Transactions of the Connecticut Academy,’ of which it constitutes a large part (325 pp).” The price was six dollars, payable to the secretary of the Academy, Addison Van Name, whom §27.1 names as the husband of Gibbs's sister Julia. On 14 November Ostwald answered from Leipzig that he had sent the money order, and asked whether Gibbs would object to a German translation. On 7 December Gibbs wrote: “I should be very glad to have my essays in Thermodynamics made accessible to a larger circle of readers.” He doubted that the demand would justify the labor and expense.[^278-31] A. E. Verrill, of the Academy's publication committee, recalled in 1925 that Gibbs had asked him to request a vote of the Academy permitting a reprint of his papers in Germany, and that the vote was unanimous.[^278-32]

On 31 March 1889 Ostwald reported that he had taken the liberty “to translate your letter mailed to Prof. Lodge, about the relationship between chemical and electrical energy, and to publish it in the journal”, without asking first. The editors of the correspondence identify it as the letter of 21 November 1887. Meanwhile the Leipzig firm of Veit had offered Gibbs a new edition in English or German. By April 1891 Ostwald had agreed with the firm that the rights for a translation pass to him, and he had about half of the text in German.[^278-33]

On 16 August 1891 Gibbs wrote from Goshen, Massachusetts, about the proofs. “I have corrected such typographical errors as I have noticed, although I have not been able to compare with the original.” He asked whether a verb had dropped out of the second sentence, and he asked for italic type in the formulas. Ostwald replied that he had received sheets 2 to 4 with the corrections, “which, I am sorry to say, convince me how necessary it is for you to look it over”, and that italics would be used. He asked for the dates of publication, and for a picture. Gibbs sent the dates on 11 December 1891 and declined the portrait. A postscript suggested that Ostwald might refer to his two letters on the electromotive force of galvanic cells, “one of which you translated in your Journal. They relate to the last subject treated in the Equil. Het. Subs.” Ostwald's sentences are quoted here in the English of the editors of the correspondence.[^278-34]

The translation, *Thermodynamische Studien*, appeared at Leipzig with Wilhelm Engelmann in 1892, with the author's participation named in its bibliographic record. On 14 July 1892 the notice in *Nature* gave as one reason for it the inaccessibility of the originals to the general scientific public, and it added that part of the ground covered by Gibbs had been gone over again by later writers who believed themselves to be pioneers. It called the third paper, at 344 pages, five sixths of the book.[^278-29]

The difficulty of reading did not end with access. According to the historian Martin Klein, Lord Rayleigh wrote to Gibbs in 1892, urging him to expand on his ideas, that the memoir was “too condensed and too difficult for most, I might say all, readers”, and Gibbs replied that it now seemed to him “too long”, and that he had lacked a sense of the value of time, his own or others', when he wrote it.[^278-35]

In 1880 Gibbs had been offered a professorship at Johns Hopkins University. Klein reports that he was close to accepting, that Yale then offered him a salary for the first time, at two thirds of the sum that Hopkins would have paid, and that J. D. Dana wrote to him that Hopkins could do better without him than Yale could. He stayed. The later honors, the book of 1902 and his death in 1903 belong to Chapter 35. Helmholtz's life is told in Chapter 15, and Ostwald's part in the chemistry of solutions in Chapters 30 and 31.[^278-36]

### Consequence

The cell turns the difference between energy and free energy into a reading on an instrument. The argument of this chapter gives the electrical work of a reversible cell as $-\Delta G$ or $-\Delta F$, the reversible heat from the temperature slope of the voltage, and bounds with a definite side for a cell that is not reversible. It does not give the voltage of a real cell carrying a current. The data of 1878 and 1882 do not test (27.424) to a stated precision: Gibbs's table comes largely from cells that are far from reversible, and Helmholtz prints slopes without an uncertainty.

Every statement of the direction of a change in this chapter rests on one premise, that the entropy of an isolated system does not decrease. Gibbs took it from Clausius as the starting point of his memoir, and Helmholtz used the same law to say in which sense chemical affinity can act. Neither derived it from the motion of the particles. When the notice of the translation was printed on 14 July 1892, a difficulty with such a derivation had been in print for eighteen years: William Thomson had described in 1874, before the first part of Gibbs's *Equilibrium* was issued, what happens when all velocities are reversed. The equilibrium criterion orders the changes that are allowed. Can reversible mechanical motion account for that direction?

## Symbols used in individual sections

The units are those of the list at the head of the chapter unless a row or the text says otherwise. A subscript on a derivative names what is held fixed. A letter in a table below has the stated meaning in that section only.

### §27.1

| Symbols | Meaning in this section |
|---|---|
| $\epsilon$; $a,c$ | Gibbs’s letter for energy; constants of his perfect gas, $pv=at$ and $\epsilon=ct$. |
| $x,y$; $\Gamma,C,\Omega$ | Coordinates of a diagram; an open region, a closed curve in it and the interior of the curve. |
| $M,N$; $a,b$ | The two functions in Green’s theorem; two functions in the definition of a Jacobian. |
| $A$; $\mathcal J$; $\gamma,\kappa$ | Oriented area, positive clockwise; the ratio of work to area at a place (not the unit joule); Gibbs’s scale $1/\mathcal J$ and a constant scale. |
| $A,B,C,D,K,L,M,N$; $k,l,m,n$; $\phi_1,\phi_2$ | Points of Maxwell’s figure and its two adiabatics. |

### §27.2

| Symbols | Meaning in this section |
|---|---|
| $\mathsf A$; $\epsilon$; $C$ | The set of homogeneous states; Gibbs’s letter for energy; the set of possible mean states. |
| $\ell,\ell_0,a,b,c$; $L$ | Affine functions and their constants; the expression with multipliers whose variations vanish. |
| $\sigma,\sigma_f$; $\theta,\varepsilon$; $g$ | Greatest entropy at given energy and volume; auxiliary numbers; a convex function, later an energy coordinate. |
| $h,y$; $E,P,P_n,Q_n,N,N_n$; $i$ | Offsets from a point; sets, points and normal vectors of the proof of the supporting plane; an index. |
| $\Lambda_u$; $\omega,\omega_n$; $\varphi_n$; $\varsigma$ | Matrix of second derivatives of $u$; unit directions; a difference along a chord; the entropy along an isotherm. |
| $M$ | In the proof of the supporting plane, the largest value of $f$ at the corners of a square. |
| $q,q^{**}$; $y$; $z$ | The quartic of the constructed surface and its convex envelope; $y=s-2-v/2$; an unknown entropy increase. |
| $A,B,C$ | The points of Gibbs’s lengths $AB$ and $AC$. |

### §27.3

| Symbols | Meaning in this section |
|---|---|
| $z,z_{\rm tan}$; $g$; $\mathbf n,\mathbf d$ | Upward coordinate of the model and of a tangent plane; intercept $u-Ts+pv$; upward normal and direction to the sun. |
| $\kappa_v,\kappa_s,\kappa_u$; $\alpha_p,\alpha_T$; $\beta$ | Lengths on the model per unit; angles between the rays and the volume and entropy lines; elevation of the sun. |
| $c_v$; $L$; $p_*$; $J$ | Specific heat at constant volume; latent heat; a trial pressure; net area between the pressure curve and $p_*$. |
| $P$; $A_{123},A_{P23},A_{1P3},A_{12P}$; $i$ | A point; determinants of three points of the $(s,v)$ plane; an index. |
| $a,b$; $x_i$; $\lambda,t$ | Two contact points; phase mass fractions; parameters of the case of three contacts on a line. |

### §27.4

| Symbols | Meaning in this section |
|---|---|
| $\epsilon$; $Z,z,z_0$; $q,\tau$ | Gibbs’s letter for energy; the set of allowed states and states in it; heat added along a path and the parameter of a motion. |
| $\lambda,\varepsilon$; $N$ | Size of a variation; a small number; a neighborhood of $z_0$, and in the separation proof a normal vector. |
| $k$; $a,b,h,i,j$; $\mathcal A,\mathcal P$ | Number of parts; indices and, for $b$, a trial body; the sets of parts where a substance is actual and where it is only possible. |
| $\nu,\nu_{j\rho}$; $\xi_\rho$; $\rho$ | The coefficients as a whole and for reaction $\rho$; its extent; its label (in $\rho_i$, a mass per unit volume). |
| $A_{je},e,\lambda_e$ | Atoms of element $e$ in species $j$; an element; its potential. |
| $\Phi$; $\sigma$; $O$ | Test function of a new body; surface-energy coefficient of the model; an existing part. |
| $K,\overline K$; $x,y$; $g,g_k$; $P,P^*$; $a_k,t,c,d,\ell$ | Cone of elementary changes and its closure; total changes and change of energy; generators and points of the cone; the point $(0,-1)$ and the point of the cone nearest to it; numbers and the multiplier vector of the two proofs. |
| $y,\Gamma,w$; $f_a$ | Densities of entropy and mass, a convex region and a direction; volume fractions. |
| $\Lambda,\Lambda_k$; $I$; $R_k$; $\Delta_{k+1}$ | Matrix of second derivatives of $e$ and its leading blocks; the unit matrix; Gibbs’s determinants; a pivot. |
| $b,c,u,w$; $B$ | Column, corner and vector of the block proof; a summation label. |
| $C_V,C_A,C_B$ | Heat capacities, J/K. |

### §27.5

| Symbols | Meaning in this section |
|---|---|
| $B$; $C$ | $B=\sum_i\mu_i\,dm_i$; $C=\sum_i\mu_im_i$. |
| $i,j$; $\bar V_i,\bar S_i$; $z$ | Indices; volume and entropy per kilogram of added component; mass fraction of salt. |
| $H$ | In the quotation from the report of 1870 only, $H=TS-U$, which is not the enthalpy. |
| $k,k'$; $A$; $\Theta,T_0,v_0$ | Massieu’s heat capacities of one kilogram; $A=1/424$, his factor from work to heat; an auxiliary temperature and reference values. |
| $\psi_{\rm M},\psi'_{\rm M}$; $U^\prime$; $t,\eta,\varepsilon,P$ | Massieu’s two functions and energy; Gibbs’s and Massieu’s printed letters. |
| $q$; $g_l,g_v$; $a,b,g$ | The quartic of §27.2; Gibbs energy per kilogram of liquid and vapor; constants of gas models and an added function of volume. |
| $n$; $C_V$; $Q,W$ | Amount of gas; heat capacity; heat and work. |

### §27.6

| Symbols | Meaning in this section |
|---|---|
| $y$; $D$ | The list of shared intensive quantities; the number of them that can vary. |
| $\alpha$; $n_\alpha,k_i$; $z_{i\alpha},z_i,z$ | Label of a phase; number of components in a phase and of phases that hold component $i$; mass fractions. |
| $W,W_\alpha$; $J$; $\Theta_\alpha,\chi_\alpha$ | Matrix of the rows of the phases and one row; a matrix of derivatives; the equation of a phase’s hypersurface and its transform. |
| $g,g_\alpha$; $\Delta_i$; $\delta$ | Gibbs energy per unit mass or per mole; $\mu_i-\mu_n$; $\mu_1-\mu_2$. |
| $\nu$; $K,\lambda$ | Matrix of reaction coefficients; a basis of solutions of $\nu K=0$ and its coordinates. |
| $q,\xi$; $h$; $i,j$ | Mass fraction of a compound and mass formed; number of further relations; indices. |
| $\tau,\pi$; $a,b,c$; $\mu^a,\mu^b,\mu^c$ | Scaled temperature and pressure; three phases and their potentials. |
| $L$; $w$; $x$ | Latent heat per unit mass; the number of a solution model; a mole fraction, or $z-\frac12$ where stated. |
| $\Phi$ | Test function of §27.4. |

### §27.7

| Symbols | Meaning in this section |
|---|---|
| $\eta,t,v$; $\epsilon$ | Gibbs’s letters for entropy, temperature and volume, and for energy. |
| $a_i,c_i,H_i,E_i$; $a,c,H,E$ | Gas constant and specific heat per kilogram, constants of entropy and energy, for gas $i$ or for one gas. |
| $p_i,v_i,V$; $P_1,P_2$ | Pressure of gas $i$ alone, initial volumes and total volume; Rayleigh’s partial pressures. |
| $A,B$; $i,j$; $k$ | The two sliding vessels; indices; number of gases. |
| $r_i,C,M$ | Gibbs’s numbers of molecules, his constant and $M=\sum_ir_i$, which is not a molar mass. |
| $s(x)$; $y$; $\lambda$ | $-\sum_ix_i\log x_i$; auxiliary variables; a weight between 0 and 1. |

### §27.8

| Symbols | Meaning in this section |
|---|---|
| $E,E_{\rm a}$; $q$; $F_{\rm c}$ | Electromotive force of the reversible cell, positive when the cell delivers charge, and the actual terminal voltage; charge; charge per mole of unit charges. |
| $V',V''$; $\epsilon,\eta,t$ | Electric potentials of the two terminals; Gibbs’s letters. |
| $Q_\theta$; $L$; $T_{\rm m}$ | Heat of combustion; heat of melting; melting temperature. |
| $\vartheta,\mathfrak F,J,\sigma$; $\varepsilon,P$ | Helmholtz’s temperature, free energy, mechanical equivalent of heat and an auxiliary function; his charge and forces. |
| $p$ | In Helmholtz’s formulas as he prints them, an electromotive force. Elsewhere a pressure. |
| $x_a,P_a$; $C_x$ | Work parameters and forces; heat capacity at fixed parameters. |
| $W,W_{\rm el},W_P$ | Work; electrical work delivered; work done by pressure. |

## Not found

- **Appointment and salary (§27.1).** The record of the Yale Corporation was not seen; its words are reported by Klein. Lynde Wheeler’s biography and Osterweis’s history were not opened. Why Gibbs chose thermodynamics is a conjecture. No measurement made by use of one of the four relations is given, for want of data with a print.
- **December 1873 (§27.2).** The month of issue rests on Gibbs’s letter of 1891 as transcribed. James Thomson’s paper on the surface of 1871 was not opened.
- **The models (§27.3).** The days on which Maxwell sent the cast and Gibbs received it are not known. Letters 564 and 567 of the edition of Maxwell’s letters were not opened, so the words of July 1875 are second hand. The words of the South Kensington address of 1876 were not read.
- **The memoir (§27.4).** The minutes of the Connecticut Academy of June 1874 were not opened, and no total cost of the printing was found. The day on which Maxwell received an advance sheet is not established. Some signs in equations (44) and (45) are unclear in the scan.
- **Massieu (§27.5).** His memoir of 1876 was not opened, so what it says of the choice of variables is open. Nivoit was read in a web transcription. No early print with the names Gibbs–Duhem or Gibbs–Helmholtz was found.
- **The phase rule (§27.6).** The memoir of Regnault, the paper of Konovalov and Roozeboom’s work of 1886 were not opened. No reading date was found for the part of Guthrie’s paper that holds Table XVI, and he prints no uncertainty for his temperatures. The solid that he called a subcryohydrate is not identified here by later data.
- **Mixing (§27.7).** The date on which Gibbs read Rayleigh’s paper is not known.
- **The cell (§27.8).** The papers of Favre, Raoult, Moser and Sainte-Claire Deville, Clark’s paper in the *Proceedings of the Royal Society*, the two British Association volumes, the printing of the Lodge letter in the *Zeitschrift für physikalische Chemie* and the title leaf of 1892 were not opened. The German words of Ostwald’s letters were not seen. Rayleigh’s letters of 1892 are known through Klein. Helmholtz’s original voltage series and temperature calibration were not available.
- **Print history.** The changes of single symbols between the print of 1876 and the edition of 1906 were not collated.

## Problems

Each problem states its data and assumptions. Where a problem takes a relation from a section, it says so.

**Problem 27.1. Two other diagrams (§27.1).** Draw the states of a fluid with the coordinates $x=\log V$ and $y=pV$. (a) Is the ratio of work to area, $\mathcal J$, the same everywhere? (b) Answer the same question for $x=\log p$ and $y=\log V$.

**Problem 27.2. A state above the envelope (§27.2).** On the surface (27.77), take the homogeneous state at $(s,v)=(3,\tfrac32)$. Find the least energy $f$ of mixtures with these means, the two states that give it and their mass fractions, their temperature and pressure, and the excess of the single state.

**Problem 27.3. Two tilts (§27.3).** A model of the surface (27.127) has $\kappa_v=\kappa_s=1$ cm and $\kappa_u=0.1$ cm per unit. The sun stands 30 degrees above the horizon, on the large-volume side for the lines of pressure and on the small-entropy side for the lines of temperature. Which tilts trace the lines $p=10$ and $T=20$?

**Problem 27.4. Two portions that exchange energy (§27.4).** Two portions of a substance, at fixed volumes, have the entropies $S_A=C_A\log U_A+{\rm constant}$ and $S_B=C_B\log U_B+{\rm constant}$, with $C_A=2$ J/K and $C_B=3$ J/K. The total energy is 500 J. Find the equilibrium division of the energy and the second derivative of the total entropy there.

**Problem 27.5. One potential from the other (§27.5).** A solution of water, component 1, and salt, component 2, at fixed $T$ and $p$ has $\mu_2=\mu_2^0+a\log z+b(1-z)^2$ per kilogram, where $z$ is the mass fraction of salt, $0<z<1$, and $\mu_2^0,a,b$ are constants. Find $\mu_1$, and say what the data on $\mu_2$ leave open.

**Problem 27.6. A solid that splits into two gases (§27.6).** A closed vessel holds solid ammonium chloride and a gas of NH₄Cl, NH₃ and HCl. The reaction $\mathrm{NH_4Cl\rightleftharpoons NH_3+HCl}$ runs in both directions. (a) All the gas comes from the solid. How many intensive quantities can vary? (b) Extra ammonia is added. How many now?

**Problem 27.7. Mixing and separating (§27.7).** One mole of one ideal gas and three moles of a different one, at 300 K and the same pressure $p$, mix in an isolated rigid vessel through the removal of a partition. Find the increase of entropy, the final partial pressures and the least work of separation with one reservoir at 300 K. What changes if the two sides hold the same gas?

**Problem 27.8. Heat of a reversible cell (§27.8).** A reversible cell at 298 K and constant pressure has $E=1.000$ V and $(\partial E/\partial T)_p=-0.5$ mV/K. One mole of unit charges passes, with $F_{\rm c}=96\,485$ C/mol. Neglect the work $p\,\Delta V$. Find the electrical work, the heat received and the change of energy of the cell.

## Solutions

**Solution 27.1.** The work round a circuit is the integral of $\mathcal J=V_xp_y-V_yp_x$ over its interior, where subscripts are partial derivatives. (a) The coordinates give $V=e^x$ and $p=ye^{-x}$. Hence $V_x=e^x$, $V_y=0$ and $p_y=e^{-x}$, so that $\mathcal J=1$. The scale is constant, equal to 1, for every fluid: area in this diagram is work. (b) Now $p=e^x$ and $V=e^y$. Hence $V_x=0$, $V_y=e^y$, $p_x=e^x$ and $p_y=0$, so that $\mathcal J=-e^ye^x=-pV$. The scale differs from place to place, and a clockwise circuit does negative work.

**Solution 27.2.** Here $y=s-2-v/2=3-2-\tfrac34=\tfrac14$. The volume $\tfrac32$ lies between 1 and 3, so $q^{**}=0$. By (27.78),

$$
f=20\cdot3-10\cdot\tfrac32+7+\tfrac1{16}=\tfrac{833}{16}.
$$

The two states have the same $y$ and the volumes 1 and 3. From $s=2+v/2+y$ they are $(s,v)=(\tfrac{11}4,1)$ and $(\tfrac{15}4,3)$. Fractions $\lambda$ and $1-\lambda$ give the mean volume $\lambda+3(1-\lambda)=\tfrac32$, so $\lambda=\tfrac34$. The mean entropy is then $\tfrac34\cdot\tfrac{11}4+\tfrac14\cdot\tfrac{15}4=3$, as required. At $v=1$ and $v=3$ one has $q'=0$. Hence $T=u_s=20+2y=\tfrac{41}2$ and $p=-u_v=10+y=\tfrac{41}4$ in both states. The single state has $u=f+q(\tfrac32)$, and $q(\tfrac32)=(\tfrac12)^2(-\tfrac32)^2=\tfrac9{16}$. Its excess is $\tfrac9{16}$.

**Solution 27.3.** By (27.126), $\tan\alpha_p=(\kappa_u/\kappa_v)\,p=0.1\times10=1$, so $\alpha_p=45^\circ$. With the sun at $30^\circ$ on the large-volume side, lower the large-volume end by $45^\circ-30^\circ=15^\circ$. Also $\tan\alpha_T=(\kappa_u/\kappa_s)\,T=0.1\times20=2$, so $\alpha_T=63.43^\circ$. With the sun at $30^\circ$ on the small-entropy side, raise the large-entropy end by $63.43^\circ-30^\circ=33.43^\circ$.

**Solution 27.4.** Put $U_B=500\ {\rm J}-U_A$. The total entropy has

$$
\frac{d(S_A+S_B)}{dU_A}=\frac{C_A}{U_A}-\frac{C_B}{500-U_A}.
$$

It vanishes when $2(500-U_A)=3U_A$, that is $U_A=200$ J and $U_B=300$ J. The temperature of each portion follows from $1/T=dS/dU=C/U$: both have $T=100$ K. The second derivative is

$$
-\frac{2}{200^2}-\frac{3}{300^2}=-\frac1{12000}\ {\rm J^{-1}\,K^{-1}}.
$$

It is negative, and it is negative at every division of the energy, so the point is the one greatest value. It agrees with $-(1/T^2)(1/C_A+1/C_B)$.

**Solution 27.5.** At fixed $T$ and $p$ the Gibbs–Duhem relation (27.246) reads $(1-z)\,d\mu_1+z\,d\mu_2=0$. The data give $d\mu_2/dz=a/z-2b(1-z)$. Hence

$$
\frac{d\mu_1}{dz}=-\frac z{1-z}\,\frac{d\mu_2}{dz}=-\frac a{1-z}+2bz.
$$

Integration gives $\mu_1=\mu_1^{0}+a\log(1-z)+bz^2$. The constant $\mu_1^0$ is the value that this formula approaches as $z\to0$, the potential of pure water. The data on $\mu_2$ do not give it.

**Solution 27.6.** The species are NH₄Cl, NH₃ and HCl, so $N_{\rm s}=3$. There is one reaction, $R_{\rm r}=1$, and $n=N_{\rm s}-R_{\rm r}=2$. The phases are the solid and the gas, $r=2$. (a) By (27.311) the count without further restriction is $D=n+2-r=2$. All the gas comes from the solid, so the mole fractions of NH₃ and HCl are equal. This is one further equation among the variables, and one variable remains: $D=1$. At each temperature the pressure is fixed. (b) With extra ammonia the two fractions are independent again, and $D=2$. The argument assumes that the reaction condition and the equality of the two mole fractions are independent of the conditions already counted.

**Solution 27.7.** The mole fractions are $\tfrac14$ and $\tfrac34$. By (27.363),

$$
\Delta S=R\left(1\,{\rm mol}\cdot\log4+3\,{\rm mol}\cdot\log\tfrac43\right)=18.702\ {\rm J/K},
$$

with $R=8.314462618$ J/(mol K). The temperature and the total volume are unchanged, so the total pressure stays $p$, and the partial pressures are $p/4$ and $3p/4$. By (27.366) the least work of separation is $T\,\Delta S=300\ {\rm K}\times18.702\ {\rm J/K}=5611$ J. If both sides hold one gas, removing the partition changes no state variable: $\Delta S=0$ and the least work is zero.

**Solution 27.8.** The electrical work delivered is $E\,q=1.000\ {\rm V}\times96\,485\ {\rm C}=96.485$ kJ. By (27.424a), at constant pressure the reversible heat received is $Q=T\,(\partial E/\partial T)_p\,q$, so that

$$
\frac{Q}{E\,q}=\frac{298\times(-0.0005)}{1.000}=-0.149 .
$$

Hence $Q=-14.376265$ kJ: the cell gives heat off. With the work $p\,\Delta V$ neglected, $\Delta U=Q-E\,q=-14.376265-96.485\approx -110.86$ kJ. The energy of the cell falls by 1.149 times the electrical work.

[^270-1]: Type R/H. H. A. Bumstead, biographical sketch in Gibbs, *The Scientific Papers*, vol. I (1906), [p. xiv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=16), and the [Yale finding aid for Gibbs’s papers](https://ead-pdfs.library.yale.edu/584.pdf#page=4). The life and correspondence evidence is given with the particular sections.

[^270-2]: Type D. Gibbs, *Transactions of the Connecticut Academy* II (1873), [pp. 382–386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408), and III, [p. 108](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128), [pp. 141–143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=161), [pp. 152–153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172). Original page images. The results in the table use this book’s notation and are proved in the sections indicated.

[^271-1]: Type H, secondary for the record. Martin J. Klein, “The Physics of J. Willard Gibbs in His Time”, *Physics Today*, September 1990, [pp. 40–41](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=2). The quoted name and the words “without salary” are Klein's quotations of Yale's record, which was not opened.

[^271-2]: Type R/H. H. A. Bumstead, “Josiah Willard Gibbs”, in Gibbs, *The Scientific Papers*, vol. I (1906), [p. xiii](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=15), page image. The extract from Fisher is read in Bumstead, not in Fisher's discourse.

[^271-3]: Type R/H and record. Bumstead, [p. xiv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=16); Klein, [p. 40](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=2); Yale, finding aid to the Gibbs papers, GEN MSS 1175, [biographical note](https://ead-pdfs.library.yale.edu/584.pdf#page=4) and [box 4, folder 131, and box 5, folders 147–148](https://ead-pdfs.library.yale.edu/584.pdf#page=14). The manuscripts were not seen.

[^271-4]: Type R/H. Bumstead, [p. xiv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=16); Klein, [pp. 40–41](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=2); Yale finding aid, [p. 4](https://ead-pdfs.library.yale.edu/584.pdf#page=4). The two accounts of the lectures and of the house are given as each states them.

[^271-5]: Type H, secondary. Klein, [p. 41](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=3), who names Wheeler's biography as his general source. The Yale finding aid lists letters to Gibbs about his salary dated [28 April and 29 June 1880](https://ead-pdfs.library.yale.edu/584.pdf#page=9); they were not read.

[^271-6]: Type H, and Type R for Verrill. Klein, [p. 44](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=6), for the membership, the exchange and the copies. A. E. Verrill, “How the works of Professor Willard Gibbs were published”, *Science* 61 (9 January 1925), [p. 42](https://archive.org/download/sim_science_1925-01-09_61_1567/sim_science_1925-01-09_61_1567.pdf#page=22), page image, a recollection about fifty years after the events.

[^271-7]: Type H. Klein, [pp. 42–43](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=4), who quotes Wheeler's conjecture.

[^271-8]: Type D. Gibbs, *Transactions of the Connecticut Academy* II (1873), [p. 309](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=335), page image; folios at [p. 315](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=341) and [p. 339](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=365). Gibbs to Ostwald, 11 December 1891, letter 105, *Bulletin for the History of Chemistry* 27, no. 2 (2002), [p. 124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46), modern printed transcription.

[^271-9]: Type D. Gibbs, [p. 309](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=335), list of quantities and second paragraph of the footnote, page image.

[^271-10]: Type D. Gibbs, [p. 310](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=336), equations (a)–(c) and (1)–(4), page image. The factors that he sets to one are his $\alpha$ and $\beta$.

[^271-11]: Type D. Gibbs, [p. 311](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=337), paraphrased.

[^271-12]: Type D. Gibbs, [p. 319](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=345), Fig. 3, “a figure of extreme simplicity”.

[^271-13]: Type D. Gibbs, [pp. 312–313](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=338), page images.

[^271-14]: Type D. Gibbs, [pp. 314–315](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=340), the definition of the scale, the footnote on p. 314 and equations (7) and (8), page images. The footnote's derivatives are partial derivatives with respect to $x$ and $y$.

[^271-15]: Type D. Gibbs, [p. 317](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=343), page image.

[^271-16]: Type R/H. Bumstead, [p. xv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=17). The proof given here is this book's.

[^271-17]: Type D. Gibbs, [p. 330](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=356), page image; for the perfect gas [p. 321](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=347), equations (A), (B) and (D). Type R/H. Bumstead, [p. xv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=17). The numbers for the two squares are this book's.

[^271-18]: Type D. J. Clerk Maxwell, *Theory of Heat* (London, 1871), [pp. 163–167](https://commons.wikimedia.org/wiki/File:J._Clerk_Maxwell._Theory_of_Heat_(1871).pdf), PDF pages 176–180, Fig. 24, page images. The four measured meanings of the lengths are on pp. 165–167.

[^271-19]: Type D. Maxwell, 1871, pp. 163 and 167, [same scan](https://commons.wikimedia.org/wiki/File:J._Clerk_Maxwell._Theory_of_Heat_(1871).pdf), PDF pages 176 and 180, page images. The words on p. 163 are “If the lines are drawn close enough to each other”.

[^271-20]: Type D. Maxwell, 1871, p. 186, [PDF page 199](https://commons.wikimedia.org/wiki/File:J._Clerk_Maxwell._Theory_of_Heat_(1871).pdf). Gibbs, *Transactions* II, [p. 310, footnote](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=336), and [pp. 402–403, footnote](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=428), page images.



[^272-1]: Type D and R. Gibbs, “A Method of Geometrical Representation of the Thermodynamic Properties of Substances by Means of Surfaces”, *Transactions of the Connecticut Academy* II (1873), pp. 382–404; signature lines with “Dec., 1873” are at the foot of [p. 379](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=405), whose sheet runs into this paper, and of pp. 387, [395](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=421) and 403; the quotation is on [p. 382](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408). Publication month: Gibbs to Ostwald, 11 December 1891, a later recollection, secondary, in the transcription in [*Bull. Hist. Chem.* 27 (2002), p. 124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46). A sheet date is not a publication date.

[^272-2]: Type D. Gibbs, [pp. 382–383](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408), second footnote of p. 382, which runs onto p. 383, and the main text of p. 383 on the directions of the axes.

[^272-3]: Type D. Gibbs, [p. 385](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=411), continuation of the footnote begun on p. 384.

[^272-4]: Type D. Gibbs, [pp. 385–386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=411). The names primitive and derived surface are on p. 385.

[^272-5]: Type D. Gibbs, [p. 386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=412), main text and footnote, equations (α), (β), (γ). The words on parallel planes are on [p. 391](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=417).

[^272-6]: Type D. Gibbs, [pp. 387–388](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=413), with his Fig. 1. The rolling plane is on p. 387 and the two forms of the slope on p. 388.

[^272-7]: Type D. Gibbs, [p. 398](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=424). The two-sheet example is this book's.

[^272-8]: Type D. Gibbs, [p. 398](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=424).

[^272-9]: Type D. Gibbs, [pp. 388–391](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=414). Equation (27.72) is his (e) on p. 390, with ≤ for the printed sign; the quotation and the three cases are on pp. 391–392.

[^272-10]: Type D. Gibbs, [pp. 392–393](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=418).

[^272-11]: Not a claim about the past. Equations (27.77)–(27.79) describe a constructed energy, not measured quantities.

[^272-12]: Type D. Gibbs, [pp. 393–395](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=419), with Fig. 2. The limit of absolute stability is named on p. 393, the meeting of the contacts is on pp. 394–395, and the unstable region between two contacts, with the footnote on J. Thomson, and the limit of essential instability are on p. 395.

[^272-13]: Type D. Gibbs, [pp. 395–396](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=421).

[^272-14]: Type D. Gibbs, [pp. 400–403](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=426). The quotations are on pp. 400 and 401; Fig. 3, with $AB$ and $AC$, is in the footnote on pp. 401–402; the case with a medium is on p. 403.

[^272-15]: Type D. Gibbs, [p. 382](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408), states that the treatment of solids is for processes with pressure equal in every direction.

[^272-16]: Type D. Gibbs, [p. 386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=412), footnote, continued on p. 387.

[^272-17]: Type D for the first paper: Gibbs, [p. 340](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=366), footnote. Type H: M. J. Klein, “The Physics of J. Willard Gibbs in His Time”, *Physics Today*, September 1990, [p. 43](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=5).

[^272-18]: Type D. Gibbs, [pp. 402–403](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=428), footnote.

[^272-19]: Type D, in an extract printed by the editors: *The Scientific Papers of the Late Thomas Andrews*, ed. P. G. Tait and A. Crum Brown (London, 1889), memoir, [pp. liv](https://archive.org/details/cu31924012212019/page/n63/mode/1up)–[lv](https://archive.org/details/cu31924012212019/page/n64/mode/1up). The editors date the letter to November 1874.



[^273-1]: Type D through a period edition. Maxwell to Andrews, extract in *The Scientific Papers of the Late Thomas Andrews*, ed. P. G. Tait and A. Crum Brown (1889), Memoir [pp. liv–lv](https://archive.org/details/cu31924012212019/page/n64/mode/1up), page images. The editors date the letter to November 1874; no day is given.

[^273-2]: Type D through a period edition. Maxwell to Tait, 1 December 1873, in C. G. Knott, *Life and Scientific Work of Peter Guthrie Tait* (1911), [p. 115](https://archive.org/details/lifescientificwo00knotrich/page/n136/mode/1up), page image; the letter begins on p. 114. The identification of θΔcs and Tait’s use of the word entropy are from Knott’s footnote on p. 115.

[^273-3]: Type D. Maxwell, *Theory of Heat*, fourth ed. (1875), [title page](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=8) and [p. 195](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=212), with the footnote to the Connecticut *Transactions*, vol. II.

[^273-4]: Type D. Maxwell, *Theory of Heat*, fourth ed., [p. 197](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=214). The vector form (27.122) is this book’s.

[^273-5]: Type D. Maxwell, *Theory of Heat*, fourth ed., [p. 195](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=212) on the arbitrary plane of zero energy, and [p. 204](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=221) on the three sheets.

[^273-6]: Type D letter, secondary access. Maxwell to Andrews, 15 July 1875, as quoted, with these brackets, by M. Friedman and K. Krauthausen, [“How to Grasp an Abstraction: Mathematical Models and Their Vicissitudes Between 1850 and 1950. Introduction”](https://link.springer.com/chapter/10.1007/978-3-030-97833-4_1) (Springer, 2022), from E. Garber, S. G. Brush and C. W. F. Everitt, eds., *Maxwell on Heat and Statistical Mechanics* (1995), pp. 247–248. The edition was not seen.

[^273-7]: Type D. Maxwell, *Theory of Heat*, fourth ed., [pp. 197–198](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=214), page images.

[^273-8]: Type D. Maxwell, *Theory of Heat*, fourth ed., [p. 203](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=220), page image. Gibbs, *Transactions of the Connecticut Academy* II (1873), [p. 393](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=419), describes the rolling plane.

[^273-9]: Not a claim about the past. This book’s argument about the sheet of glass. It assumes rigid, accurate solids and contact at smooth points.

[^273-10]: Type D. Maxwell, *Theory of Heat*, fourth ed., [p. 204](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=221), page image; the print sets the letters S, L, V in small capitals. The corners in the drawing and the name SLG are on [pp. 206–208](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=223).

[^273-11]: Not a claim about the past. The contacts and the surface were chosen for calculation.

[^273-12]: Type D. Gibbs, *Transactions* II, [p. 394, Fig. 2](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=420).

[^273-13]: Type D. Gibbs, *Transactions* II, [p. 393](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=419) for the limit of absolute stability and [p. 395](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=421) for the limit of essential instability, page images. Gibbs draws the energy upward. Maxwell, *Theory of Heat*, fourth ed., [p. 205](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=222).

[^273-14]: Type D. Gibbs, *Transactions* II, [p. 395](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=421). Maxwell, *Theory of Heat*, fourth ed., [p. 205](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=222) and the legend on [p. 206](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=223).

[^273-15]: Type D. J. Clerk Maxwell, “On the Dynamical Evidence of the Molecular Constitution of Bodies”, [*Nature* 11 (4 March 1875), p. 359](https://archive.org/details/paper-doi-10_1038_011357a0), page image. The footnote there cites Gibbs’s paper on surfaces.

[^273-16]: Type D for the sketch; Type H for the plate list and for the library’s present-day description of the sketch. The [plate list of P. M. Harman, ed., *The Scientific Letters and Papers of James Clerk Maxwell*, III](https://assets.cambridge.org/97805212/56278/frontmatter/9780521256278_frontmatter.pdf#page=22), plates IV and V, letters 564 and 567; Cambridge Digital Library, [record of the photograph of the 15 July sketch](https://cudl.lib.cam.ac.uk/view/PH-CAVENDISH-P-00094). The letter to Thomson is not quoted, since the edition of its text was not seen. Type H for the making of the model: National Museums Scotland, [account of its models](https://www.nms.ac.uk/discover-catalogue/uncovering-the-history-of-a-thermodynamic-model-by-james-clerk-maxwell).

[^273-17]: Type H, for the date: [Maxwell bibliography of the James Clerk Maxwell Foundation, p. 18](https://clerkmaxwellfoundation.org/Bibliography.pdf#page=18). Gibbs to Ostwald, 11 December 1891, type D in a modern edition: [*Bulletin for the History of Chemistry* 27 (2002), p. 124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46). Gibbs to Lodge, 8 January 1887, as reprinted in *The Scientific Papers of J. Willard Gibbs*, I (1906), [p. 408](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=438), page image; the word “potential” is the subject of the passage, which begins on p. 407. The words of the address itself are not quoted here; they were not seen.

[^273-18]: Type D through a period edition. L. Campbell and W. Garnett, *The Life of James Clerk Maxwell* (1882), [pp. 396–397](https://archive.org/download/lifeofjamesclerk00camprich/lifeofjamesclerk00camprich.pdf#page=430), page images.

[^273-19]: Type R/H. Campbell and Garnett, *Life*, [p. 575](https://archive.org/download/lifeofjamesclerk00camprich/lifeofjamesclerk00camprich.pdf#page=617), page image.

[^273-20]: Type H and secondary. National Museums Scotland, [account of its models](https://www.nms.ac.uk/discover-catalogue/uncovering-the-history-of-a-thermodynamic-model-by-james-clerk-maxwell), which quotes the review signed C.G.K. in *Nature* of 14 February 1907 and describes the substance of the model. Type D for what Boynton saw and R for what he was told: W. B. Boynton, [*Nature* 61 (1 March 1900), p. 414](https://archive.org/details/paper-doi-10_1038_061414a0/page/n0/mode/1up), page image.

[^273-21]: Type R/H. H. A. Bumstead, biographical sketch in *The Scientific Papers of J. Willard Gibbs*, I (1906), [p. xvi](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=18), page image. Type H: Yale Peabody Museum, [account of the scanned copy](https://peabodyhsi.wordpress.com/2020/07/15/3d-scanning-the-famous-maxwell-gibbs-thermodynamic-model/).

[^273-22]: Type H. M. J. Klein, “The Physics of J. Willard Gibbs in his Time”, *Physics Today* 43, no. 9 (1990), [p. 44](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=6).

[^273-23]: Type D. J. Clerk Maxwell, “On the Equilibrium of Heterogeneous Substances”, *Proceedings of the Cambridge Philosophical Society* II, [pp. 427–430](https://archive.org/details/proceedingscamb06socigoog), page images; the heading of the meeting is on p. 422. The heading reads “March 8, 1876”, but it stands between meetings of 27 March and 22 May, so it may be a misprint for 8 May; that is an inference. (In 1876, 8 March was a Wednesday; 27 March, 8 May and 22 May were Mondays.) Reprinted in *Scientific Papers*, II (1890), [pp. 498–500](https://archive.org/details/scientificpapers02maxwuoft/page/n523/mode/1up). This is a communication to the Cambridge society, distinct in its heading from the address at South Kensington.



[^274-1]: Type H, secondary. Martin J. Klein, “The Physics of J. Willard Gibbs in His Time,” *Physics Today* 43, September 1990, [p. 44](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=6). Klein cites R. G. Osterweis, *Transactions of the Connecticut Academy* 38 (1949), p. 103, which was not opened.

[^274-2]: Type D. Gibbs, *Transactions of the Connecticut Academy of Arts and Sciences* III, dated sheets at [p. 113](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=133) and [p. 241](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=261). A sheet date is not a date of issue.

[^274-3]: Type D, a later recollection, read in an edited transcription. Gibbs to Ostwald, New Haven, 11 December 1891, letter 105 in C. E. Moore, A. von Smolinski and B. Jaselskis, “The Ostwald–Gibbs Correspondence,” [*Bulletin for the History of Chemistry* 27 (2002), p. 124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46).

[^274-4]: Type D. Gibbs, Academy III (1876), [p. 108](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128). The footnote there refers the two German lines to Clausius, *Pogg. Ann.* 125 (1865), p. 400.

[^274-5]: Type D. Gibbs, Academy III, [p. 109](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=129), equations (1) and (2), printed in italics, with the argument for their equivalence.

[^274-6]: Type D. Gibbs, Academy III, [p. 110](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=130), equations (3)–(8).

[^274-7]: Type D. Gibbs, Academy III, [pp. 110–111](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=130), on possible variations, passive forces and equation (9).

[^274-8]: Type D. Gibbs, Academy III, [pp. 112–114](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=132). The bracketed capital replaces a small letter of the print.

[^274-9]: Type D. Gibbs, Academy III, [pp. 114–115](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=134), with equation (10) for the reversible case.

[^274-10]: Type D. Gibbs, Academy III, [p. 116](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=136), equations (11) and (12) and the exclusion of capillarity.

[^274-11]: Type D. Gibbs, Academy III, [p. 149](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=169); the name “potential” is introduced on [p. 119](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=139).

[^274-12]: Type D. Gibbs, Academy III, [p. 117](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=137). “Substracted” is the spelling of the print. In the quotation $S_a$ and $S_b$ name substances; they are not entropies.

[^274-13]: Type D. Gibbs, Academy III, [pp. 118–119](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=138), equations (14)–(21).

[^274-14]: Type D. Gibbs, Academy III, [pp. 120–121](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=140), equation (22) and the statement in italics. Gibbs writes $M_1, M_2,\ldots$ for the constants called $\mu_i^*$ here; these are not molar masses.

[^274-15]: Not a claim about the past. The potentials, temperatures, masses and heat capacities are chosen values.

[^274-16]: Type D. Gibbs, Academy III, [pp. 138–140](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=158), equations (72)–(78) and (83)–(85).

[^274-17]: Type D. Gibbs, Academy III, [pp. 121–122](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=141), equations (23)–(29).

[^274-18]: Type D. Gibbs, Academy III, [pp. 122–123](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=142), equations (30)–(34). The ratio 1 to 8 for water is in his (p. 150) relation $9\mathfrak S_{Aq}=1\mathfrak S_H+8\mathfrak S_O$.

[^274-19]: Type D. Gibbs, Academy III, [p. 150](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=170).

[^274-20]: Type D. Gibbs, Academy III, [pp. 124–129](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=144), equations (52) and (53), where the constants are his $M_1,\ldots,M_n$, the $\mu_i^*$ here.

[^274-21]: Type D. Gibbs, Academy III, [p. 132](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=152), equations (55) and (56).

[^274-22]: Type D. Gibbs, Academy III, [pp. 131–133](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=151); the sentence is on p. 132.

[^274-23]: Type D. Gibbs, Academy III, [p. 133](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=153).

[^274-24]: Type D. Gibbs, Academy III, [p. 129](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=149).

[^274-25]: Type D. Gibbs, Academy III, [pp. 126–128](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=146); the sentence is on p. 128.

[^274-26]: Type D. Gibbs, Academy III, [p. 128](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=148), equations (50)–(52).

[^274-27]: Type D. Gibbs, Academy III, [pp. 162–163](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=182).

[^274-28]: Type D. Gibbs, Academy III, [p. 168](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=188), equations (170) and (171).

[^274-29]: Type D. Gibbs, Academy III, [pp. 168–169](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=188), equations (172)–(176) and the statements on minors.

[^274-30]: Type D. Gibbs, Academy III, [p. 167](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=187) and the errata on [p. 248](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=268).

[^274-31]: Type D. Gibbs, Academy III, [pp. 169–172](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=189); the words are on p. 171.

[^274-32]: Type D. Gibbs, Academy III, [p. 140](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=160).

[^274-34]: Type D. Gibbs, Academy III, the exclusions at [p. 115](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=135) and the sheet date at the foot of [p. 169](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=189).

[^274-33]: Type R, a recollection written about fifty years later. A. E. Verrill, “How the works of Professor Willard Gibbs were published,” *Science* 61, 9 January 1925, [pp. 41–42; the funds are on p. 42](https://archive.org/download/sim_science_1925-01-09_61_1567/sim_science_1925-01-09_61_1567.pdf#page=22).

[^274-35]: Type D. J. Clerk Maxwell, *Proceedings of the Cambridge Philosophical Society* II, [pp. 427–430](https://archive.org/details/proceedingscamb06socigoog), page images; the date stands in the heading of the meeting on p. 422. The doubt is stated in §27.3.



[^275-1]: Type D. F. Massieu, “Sur les fonctions caractéristiques des divers fluides”, *Comptes rendus* 69 (1869), [pp. 858–862](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=864), headed “Mémoire de M. F. Massieu. (Extrait par l’Auteur.)”; quotation from [p. 859](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=865), after equation (5). Page image. The date is that of the session, [p. 841](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=847).

[^275-2]: Type H, an obituary by a colleague in the same corps. E. Nivoit, “Notice sur la vie et les travaux de M. Massieu, inspecteur général des mines”, *Annales des mines*, 9th series, 11 (1897), [web transcription](https://www.annales.org/archives/x/massieu.html). The transcription was read, not the printed journal. Nivoit dates the presentation of the memoir to 1870; the extract of October 1869 and the note of November 1869 show that it was submitted in 1869.

[^275-3]: Type D. *Comptes rendus* 69, [p. 858](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=864), the three members; “Addition au précédent Mémoire sur les fonctions caractéristiques”, [pp. 1057–1061](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1063), heading on p. 1057. The session date is on [p. 1037](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1043).

[^275-4]: Type D. “Rapport sur un Mémoire de M. Massieu”, Regnault, Combes, Bertrand reporting, *Comptes rendus* 71, issue of 25 July 1870, [pp. 257–260](https://archive.org/download/comptes-rendus-hebdomadaires-academie-des-sciences_1870-07-25_71_4/comptes-rendus-hebdomadaires-academie-des-sciences_1870-07-25_71_4.pdf#page=13), quotation p. 259, recommendation and adoption p. 260. Page images.

[^275-5]: Type D for the formulas, report of 1870, [p. 258](https://archive.org/download/comptes-rendus-hebdomadaires-academie-des-sciences_1870-07-25_71_4/comptes-rendus-hebdomadaires-academie-des-sciences_1870-07-25_71_4.pdf#page=14). Type H for the advice and the extent of the memoir: R. Balian, “François Massieu and the thermodynamic potentials”, *Comptes Rendus Physique* 18 (2017), [pp. 526–530](https://doi.org/10.1016/j.crhy.2017.09.011). Balian cites the memoir as *Mémoires présentés par divers savants*, vol. XXII (1876), pp. 1–92. What is said here about the longer memoir rests on the report of 1870, on Gibbs's footnote of 1878 and on Balian, not on the memoir's own pages.

[^275-6]: Type D. Gibbs, *Transactions of the Connecticut Academy* III, [p. 142, footnote](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162), quoted whole, page image.

[^275-7]: Type D. Gibbs, abstract of the paper, *American Journal of Science*, 3rd series, 16 (December 1878), 441–458, as reprinted in *The Scientific Papers*, vol. I (1906), [p. 358, footnote](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=388). The note there also gives the title of Massieu's memoir, its volume (XXII) and the report of 1870. Page image of the reprint.

[^275-8]: Type D. Gibbs, [p. 141](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=161).

[^275-9]: Type D. Gibbs, [p. 141, equation (86)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=161), and [p. 143, equation (93)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163).

[^275-10]: Type D. Gibbs, [p. 142, (87)–(92)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162), and [p. 148, the name of the function $\chi$](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=168).

[^275-11]: Type D. Original [p. 142, (88)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162), compared with *The Scientific Papers*, vol. I (1906), [p. 87, (88)](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=117), page images.

[^275-12]: Type D. Gibbs, [p. 142](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162) for the sentence on $\psi$, [p. 143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163) for the sets (99)–(103) and the equivalence, [p. 144](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=164) for what may be deduced from a fundamental equation.

[^275-13]: Type D. Gibbs, footnote beginning on p. 143 and continued on [p. 144](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=164).

[^275-14]: Type D. Gibbs, [p. 144, equation (104)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=164).

[^275-15]: Type D. Gibbs, [p. 143, (93)–(97)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163).

[^275-16]: Type D. Original [p. 143, (98)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163), and the sentence after it, compared with the 1906 [p. 88](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=118). Neither (88) nor (98) is in the errata on [p. 248](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=268). Type H for the editors' account, 1906 [preface, p. vi](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=10), which covers corrections from Gibbs's own copies as well as obvious misprints.

[^275-17]: Type D. Massieu, [pp. 858–860](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=864), equations (1)–(8), and [pp. 1058–1060](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1064). Page images.

[^275-18]: Type D. Massieu, [p. 1059](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1065). He drops the constants; here they are kept and the logarithms are taken of ratios.

[^275-19]: Type D. Massieu, [p. 1060](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1066), page image.

[^275-20]: Type D. Massieu, [p. 860](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=866), the paragraphs after the formula for saturated vapor, page image. Compare [pp. 1059–1060](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1065). No correction of the word by the author was found in the pages read.

[^275-21]: Type D. Gibbs, [pp. 145–146](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=165), (105)–(110) and the paragraph on the source of heat.

[^275-22]: Type D. Gibbs, [p. 145, (111)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=165), quotation; [pp. 146–147](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=166), the proof of equivalence, (112)–(115).

[^275-23]: Type D. Gibbs, [p. 147, (116)–(117)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=167).

[^275-24]: Type D. Gibbs, footnote on [p. 159](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=179), page image. The criteria he refers to are those of p. 110.

[^275-25]: Type D. Gibbs, [p. 147](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=167).



[^276-1]: Type D. J. W. Gibbs, “On the Equilibrium of Heterogeneous Substances”, *Transactions of the Connecticut Academy* III, [p. 152](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172) (quotation) and [p. 153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173) (the salt example and the line “January, 1876”) and [p. 145](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=165) (the same line), page images. The meaning of the sheet dates and the month of issue rest on Gibbs to Ostwald, 11 December 1891, letter 105, secondary, in the transcription in [*Bulletin for the History of Chemistry* 27 (2002), p. 124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46).

[^276-2]: Type D. Gibbs, [p. 152](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172), image; relation (97) stands on [p. 143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163).

[^276-3]: Type D. Gibbs, [p. 153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173), image.

[^276-4]: Type D. Gibbs, [p. 117](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=137) for the vessel and [p. 150](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=170) for ordinary temperatures, images.

[^276-5]: Type D. Gibbs, [p. 150](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=170), the equation between units of water, hydrogen and oxygen and its limit; [p. 153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173) for the $h$ relations, with his references to (43) and (51). Images. The count with the catalyst is this book's.

[^276-6]: Type D. Gibbs, [p. 153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173), image.

[^276-7]: Type D. Gibbs, [p. 154, (124) to (129)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=174), and [p. 155, (130) and (131)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=175), images. Gibbs first reduces all potentials to those of $n$ components, as in §27.6.4.

[^276-8]: Type D. James Thomson, “A Quantitative Investigation of certain Relations between the Gaseous, the Liquid, and the Solid States of Water-Substance”, *Proceedings of the Royal Society* 22, received 20 June 1873, read 11 December 1873, [pp. 27–29](https://archive.org/download/philtrans06260824/06260824.pdf#page=1), page images of pp. 27–28; p. 29, with the sketch of the three lines, read in the machine text of the scan. The footnote of caution is on p. 28.

[^276-9]: Type D. Thomson, [p. 31](https://archive.org/download/philtrans06260824/06260824.pdf#page=5) (heats and 1·13), [p. 32](https://archive.org/download/philtrans06260824/06260824.pdf#page=6) (Regnault's remark on his curve, quoted in French by Thomson), [p. 34](https://archive.org/download/philtrans06260824/06260824.pdf#page=8) (Tables I and II) and [p. 35](https://archive.org/download/philtrans06260824/06260824.pdf#page=9) (Table III), page images; p. 32 read in the machine text of the scan. The tables print no unit; millimeters of mercury is inferred from p. 35, which speaks of millimeters in Regnault's tables. Regnault's memoir of 1847 was not opened for this section.

[^276-10]: Type D. F. Guthrie, “On Salt Solutions and Attached Water”, part IV, *Proceedings of the Physical Society of London* 2, from p. 53 (no reading date is printed there; the date 12 June 1875 on p. 1 belongs to part III); also *Philosophical Magazine*, series 5, vol. 1 (May 1876), [pp. 354–369](https://archive.org/details/londonedinburgh511876lond), read in the machine text of the scan. Page images of the *Proceedings*: [p. 59](https://archive.org/download/proceedings-of-the-physical-society_1875-06-12_2/proceedings-of-the-physical-society_1875-06-12_2.pdf#page=59) (Table XVI), with [p. 55](https://archive.org/download/proceedings-of-the-physical-society_1875-06-12_2/proceedings-of-the-physical-society_1875-06-12_2.pdf#page=55) (“subcryohydrate, Na Cl 2 H₂O (?)”), [p. 58](https://archive.org/download/proceedings-of-the-physical-society_1875-06-12_2/proceedings-of-the-physical-society_1875-06-12_2.pdf#page=58) (method) and [p. 60](https://archive.org/download/proceedings-of-the-physical-society_1875-06-12_2/proceedings-of-the-physical-society_1875-06-12_2.pdf#page=60) (the two or three degrees); [p. 54](https://archive.org/download/proceedings-of-the-physical-society_1875-06-12_2/proceedings-of-the-physical-society_1875-06-12_2.pdf#page=54) (the cryohydrate solidifies as a whole), read in the machine text of the scan. The values at 26.5 and 26.8 percent, which Guthrie takes from Poggiale, are not reproduced.

[^276-11]: Type D. Gibbs, [p. 155](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=175), image; the sentence on the separating line continues on [p. 156](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=176).

[^276-12]: Type R/H. P. Duhem, [*Josiah-Willard Gibbs à propos de la publication de ses Mémoires scientifiques*](https://archive.org/download/josiahwillardgib00duheuoft/josiahwillardgib00duheuoft.pdf#page=29) (Paris, 1908), p. 25, page image. Konovalov's paper was not opened.

[^276-13]: Type D. Gibbs, [p. 187](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=207) (heading and Andrews), [p. 188](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=208) (definition), [p. 189](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=209) (the count and (200)) and [p. 190](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=210) ((201), (202) and the warning), page images.

[^276-14]: Type R/H. Duhem (1908), [pp. 22–24](https://archive.org/download/josiahwillardgib00duheuoft/josiahwillardgib00duheuoft.pdf#page=26), page images of pp. 23–24; p. 22 read in the machine text of the scan. That Gibbs did not single the rule out is also the judgment of M. J. Klein, *Physics Today* 43, September 1990, [p. 44](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=6). Roozeboom's paper was not opened.



[^277-1]: Type D. J. Willard Gibbs, “On the Equilibrium of Heterogeneous Substances”, *Transactions of the Connecticut Academy* III, signature line “May, 1876” at the foot of [p. 225](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=245); heading and quotation on [p. 227](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247). Page images. Type D letter for the printer’s dates and the issue of the part in June 1876: Gibbs to Ostwald, 11 December 1891, [letter 105](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46), a modern transcription.

[^277-2]: Type D. Gibbs, [p. 217](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=237), equation (278). The print writes the sum sign with the subscript of the component.

[^277-3]: Type D. Gibbs, [pp. 210–212](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=230), equations (255) to (270).

[^277-4]: Type D. Gibbs, [p. 215](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=235). The second quotation is in italics in the print.

[^277-5]: Type D. Gibbs, [p. 216](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=236), equation (273).

[^277-6]: Type D. Gibbs, [pp. 216–218](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=236), equations (274) to (283). Quotation and the remark on gases that are not ideal on [p. 218](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=238).

[^277-7]: Type D. Gibbs, [p. 219](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=239).

[^277-8]: Type D. Gibbs, [pp. 219–220](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=239).

[^277-9]: Type D. Gibbs, [p. 229](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=249), equation (298) and the sentences before it.

[^277-10]: Type D. Lord Rayleigh, “On the Work that may be gained during the Mixing of Gases”, *Philosophical Magazine*, series 4, vol. 49, no. 325 (April 1875), [pp. 311–312](https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=325). Page images.

[^277-11]: Type D. Rayleigh, [pp. 312–313](https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=326).

[^277-12]: Type D. Rayleigh, [pp. 314–317](https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=328), equations (1) to (6).

[^277-13]: Type D. Rayleigh, [p. 314](https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=328) for the quotation, [p. 316](https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=330) for the proof that the work is not negative. The identification with $T\,\Delta S$ is this book's.

[^277-14]: Type D. Gibbs, [p. 220](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=240), text and footnote.

[^277-15]: Type D. Rayleigh, [pp. 318–319](https://archive.org/download/londonedinburg4491875lond/londonedinburg4491875lond.pdf#page=332).

[^277-16]: Type D. Gibbs, [pp. 227–228](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247), equation (297) and the passage that follows.

[^277-17]: Type D. Gibbs, [pp. 228–229](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=248).

[^277-18]: Type D. Gibbs, [p. 510](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=530). Month of issue of the second part: Gibbs to Ostwald, 11 December 1891, [letter 105](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46).



[^278-1]: Type D. H. Helmholtz, “Die Thermodynamik chemischer Vorgänge”, *Sitzungsberichte* of the Berlin Academy, 1882, first half, [pp. 22–23](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=37), page images; the date of the reading is in the [minutes before the paper](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=36). The running heads of the paper have “Zur Thermodynamik chemischer Vorgänge”. For July 1878 as the date of issue of Gibbs's second part see Gibbs to Ostwald, 11 December 1891, [letter 105](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46).

[^278-2]: Type D. J. W. Gibbs, “On the Equilibrium of Heterogeneous Substances”, *Transactions of the Connecticut Academy* III, [pp. 508–509](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=528), equations (691)–(694), page images.

[^278-3]: Type D. Gibbs, [p. 520](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=540), equations (697)–(700). The names Gibbs function and Helmholtz energy are later than these pages.

[^278-4]: Type D. Gibbs, [p. 503](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=523), equations (687) and (688) and the theorem in italics below them; the effect of gravity is neglected there.

[^278-5]: Type D. Gibbs, [p. 509](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=529), equations (695) and (696).

[^278-6]: Type D. Gibbs to Lodge, 21 November 1887, in *The Scientific Papers of J. Willard Gibbs*, vol. I (1906), [p. 409](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=439), page image. The reprint gives the earlier printing as *Report of the British Association* 1888, pp. 343–346, which was not opened.

[^278-7]: Type D. Gibbs, [p. 510](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=530), page image. His footnote cites Rayleigh, *Philosophical Magazine* 49, p. 311; that paper is discussed in §27.7.

[^278-8]: Type D. Gibbs, [pp. 510–511](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=530), page images.

[^278-9]: Type D. Gibbs, [pp. 512–514](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=532), page images; the italics are in the print. The values attributed to Sainte-Claire Deville are as Gibbs reports them; Deville's papers were not opened.

[^278-10]: Type D for Gibbs's argument and figures, [pp. 519–520](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=539), text and footnote, page images. Secondary for the experiment: Raoult, *Comptes rendus* 68, p. 643, is cited by Gibbs and was not opened.

[^278-11]: Type D. Gibbs, [pp. 511–512](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=531). He mentions anomalies of this couple when much zinc is united with the mercury, and states his argument for an amalgam with no more zinc than the mercury dissolves while it stays liquid.

[^278-12]: Type D for Gibbs's print, [pp. 515–516](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=535), page images. Secondary for Favre, whose papers in *Comptes rendus* 68 and 69 and in the *Mémoires des savants étrangers* were not opened. Gibbs notes that the Daniell numbers in the *Comptes rendus* differ slightly.

[^278-13]: Type D. Gibbs, [p. 515](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=535) for the Daniell cell and the footnote on [p. 516](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=536) for the cadmium cell.

[^278-14]: Type D. Gibbs, [p. 515](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=535) and [pp. 516–518](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=536), text and footnote on p. 517.

[^278-15]: Type D. Gibbs, [p. 518](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=538), page image.

[^278-16]: Type D. Helmholtz, [pp. 28–29](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=43), page images. His index on $p$ and $P$ is a gothic $\mathfrak a$. The links are continued on [pp. 30–31](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=45), equations (1a)–(1h).

[^278-17]: Type D. Helmholtz, [p. 33](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=48), page image.

[^278-18]: Type D for the addition as printed in Helmholtz, *Abhandlungen zur Thermodynamik*, ed. M. Planck (Leipzig, 1902), [p. 36](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=41), page image; it is not at the end of the print of 1882, [p. 39](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=54). Planck's note 29, [p. 78](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=83), gives the example of volume and pressure of a gas.

[^278-19]: Type D. Helmholtz, [p. 31](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=46), equation (1i), and [p. 39](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=54), page images.

[^278-20]: Type D. Helmholtz, [pp. 37–38](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=52), page images. The free work of an isothermal reversible change is $\mathfrak F_1-\mathfrak F_2$.

[^278-21]: Type D. Helmholtz, pp. [29](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=44), [32](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=47), [34](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=49) and [35](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=50), page images. Planck's note 30 on [p. 78](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=83) and note 34 on [p. 79](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=84). The sign on p. 35 is this book's correction, from the formula (1k) printed above it.

[^278-22]: Type D. Helmholtz, [pp. 24–25](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=39), page images.

[^278-23]: Type D. Gibbs to Lodge, 21 November 1887, [pp. 408–412](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=438) of the reprint of 1906, equations (1)–(11), page images.

[^278-24]: Type D. Helmholtz, [p. 26](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=41), with the print of Clark that p. 26 cites, *Proceedings of the Royal Society* XX, p. 444, not opened; the cell of zinc chloride is on [p. 27](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=42), page images. The print of 1882 writes these decimals with points.

[^278-25]: Type D for the ratio, Helmholtz, p. 26. Type H for the temperature: Planck's note 28 in the edition of 1902, [p. 78](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=83), page image.

[^278-26]: Type D. Gibbs, [p. 511](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=531), page image. The sheet carries the printer's date June 1878. The work of Helmholtz and Moser in the *Annalen* was not opened.

[^278-27]: Type D. Helmholtz, [p. 24](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=39). The pages [22–39](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=37) were read as images.

[^278-28]: Type D. Gibbs to Lodge, 8 January 1887, [pp. 406–408](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=436) of the reprint of 1906, page images.

[^278-29]: Type D. Unsigned notice of *Thermodynamische Studien*, *Nature* 46 (14 July 1892), [p. 245](https://archive.org/download/sim_nature-uk_1892-07-14_46_1185/sim_nature-uk_1892-07-14_46_1185.pdf#page=5), page image. The [edition record](https://ci.nii.ac.jp/ncid/BA29129975) gives the translator W. Ostwald, the author's participation, the publisher and the year. A title leaf of 1892 was not compared.

[^278-30]: Type D. Letters 88 and 89 in C. E. Moore, A. von Smolinski and B. Jaselskis, “The Ostwald–Gibbs Correspondence”, *Bulletin for the History of Chemistry* 27, no. 2 (2002), [pp. 115–116](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=37). Letter 88 is the editors' translation from German. The autographs were not seen.

[^278-31]: Type D. Letters 90, 91 and 92, [pp. 117–118](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=39). Letters 90 and 92 are Gibbs's English; letter 91 is in the editors' translation.

[^278-32]: Type R, a recollection written about fifty years after the printing. A. E. Verrill, “How the works of Professor Willard Gibbs were published”, *Science* 61 (9 January 1925), [p. 42](https://archive.org/download/sim_science_1925-01-09_61_1567/sim_science_1925-01-09_61_1567.pdf#page=22), page image. It puts the request “not long after the publication of his papers” and gives no date for the vote.

[^278-33]: Type D. Letter 97, [p. 120](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=42), with the editors' note 32 identifying the printing in *Zeitschrift für physikalische Chemie* 3 (1889), pp. 159–163, which was not opened; letters 94 and 98–100, [pp. 118–121](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=40).

[^278-34]: Type D. Letters 101–105, [pp. 122–124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=44). The German words of Ostwald's letters were not seen. Gibbs's letter of 11 December 1891 gives the issues as December 1873, June 1876 and July 1878.

[^278-35]: Type H, secondary. M. J. Klein, “The Physics of J. Willard Gibbs in His Time”, *Physics Today*, September 1990, [p. 45](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=7), page image. The letters of Rayleigh and Gibbs were not read.

[^278-36]: Type H, secondary. Klein, [p. 41](https://terpconnect.umd.edu/~cjarzyns/CHEM-CHPH-PHYS_703_Spr_20/resources/Physics-of-Gibbs-in-his-time.pdf#page=3).


