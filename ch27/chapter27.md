## Chapter 27. Gibbs and the equilibrium of heterogeneous substances

**Years.** 1869, 1871, 1873–1878, 1882 and 1887–1892.

**Places.** New Haven, Cambridge, Belfast, Paris, Berlin and Leipzig.

**Persons.** Josiah Willard Gibbs (1839–1903), James Clerk Maxwell, François Massieu, Hermann von Helmholtz and Wilhelm Ostwald.[^270-1]

### The question

What decides equilibrium when several phases may exchange heat, volume and matter?

For one substance the previous chapter obtained a coexistence pressure by comparing two free energies. Gibbs drew the same kind of problem as a plane touching an energy surface. A plane touching twice carries not only equal slopes but also a common height at the origin. A phase can then grow at the expense of another without changing the total energy to first order. When a mixture contains several independent substances, the directions in which the phases exchange these substances add new tests. In the later papers a solution, a solid and a vapour can each impose a condition on the same collection of intensives.[^270-2]

### Results used from earlier chapters

Chapter 18 gives the first-law differential on a homogeneous equilibrium branch. Section 26.3 distinguishes local stability from phase coexistence, and §26.7 obtains the free-energy supporting line and the equal-area condition for a pure substance at fixed temperature. This chapter uses those constructions, with the assumptions on equilibrium states, smooth branches and negligible interfacial contributions made explicit.

### Results

| Result | Status | Episode |
|---|---|---|
| Differential $dU=T\,dS-p\,dV$ at fixed composition and amount; its local reciprocal relations. | Exact on smooth homogeneous branches in independent state coordinates. | 27.1 |
| Equal slopes and intercept give the common energy plane. A globally supporting plane identifies equilibrium mixtures. | Exact for bulk phase separation using additive mass, volume, entropy and energy. | 27.2–27.3 |
| $dU=T\,dS-p\,dV+\sum_i\mu_i\,dm_i$ and equality of the intensives for unconstrained exchange. | Definitions of the derivatives and first-order consequences of the extremum principle. | 27.4–27.5 |
| $n+2-r$ degrees of freedom for $n$ independent components and $r$ phases. | Regular local count under the stated constraints and independence of the phase relations. | 27.6 |
| $\Delta S=-R\sum_i n_i\log x_i$ for separately identifiable ideal gas components initially at common temperature and pressure. | Exact consequence of the stipulated ideal model with the stated species variables. | 27.7 |

### Notation and units

| Symbol | Meaning | Use |
|---|---|---|
| $U,S,V$ | Energy, entropy and volume of the system | J, J/K and m³. Gibbs writes $\epsilon,\eta,v$. |
| $u,s,v$ | Energy, entropy and volume per unit mass | J/kg, J/(kg K) and m³/kg in pure-substance figures. A worked scaled example is explicitly dimensionless. |
| $T,p$ | Absolute temperature and pressure | K and Pa in modern formulas. Historical letter $t$ in Gibbs denotes absolute temperature. |
| $m_i,n_i,x_i$ | Mass and amount of component $i$, and a fraction | kg, mol and dimensionless. $x_i$ is a phase mass fraction in §27.3 and a species mole fraction in §27.7. |
| $F,G,H$ | Helmholtz energy $U-TS$, Gibbs energy $U-TS+pV$, enthalpy $U+pV$ | J. In pure-substance derivations $a,g,h$ denote the per-mass forms. Historical names and signs are cited in context. |
| $\mu_i$ | Chemical potential in the stated amount coordinate | J/kg with Gibbs’s mass coordinate, J/mol with moles. Do not substitute one without converting the coordinate. |
| $n,r$ | Number of independent components, number of phases | Dimensionless counts in the phase rule. $n_i$ in the mixing section denotes amount. |
| $R$ | Molar gas constant | J/(mol K). Specific gas constants are labeled by component. |
| $Q,E$ | Reversible heat entering the system, and electromotive force | J and V. State sign of work and charge before using the cell equations. |
| $d,\delta,\Delta$ | Differential, virtual variation or path increment, and finite change | The form of the increment is specified alongside each balance. |

## 27.1 New Haven, 1873. What an area of a diagram measures

### Situation

Josiah Willard Gibbs returned to New Haven in June 1869. He had earned his doctorate at Yale six years earlier, taught Latin and then natural philosophy there, and spent three years in Europe with his sisters. In 1871 Yale appointed him professor of mathematical physics. His first thermodynamic paper began with a familiar way of drawing the work of an engine. The paper asks how much of the method depends on using pressure and volume as coordinates.[^271-1]

In 1871 Maxwell had put a small Carnot cycle between two lines of constant temperature and two reversible adiabats. In his first *Theory of Heat* that little parallelogram yielded four relations between the slopes of thermodynamic curves. Gibbs began from the same possibility of controlled changes in two coordinates, with a more general question about how diagrams compare. In 1891 he recalled to Ostwald that he had distributed private copies of *Graphical Methods* some six months before the Academy part appeared in December 1873. The April and May dates on its folios belong to the printing. These are separate witnesses to how the paper reached readers.[^271-2]


<figure id="fig27-1" class="fig gallery">
<a href="img/gibbs-portrait.jpg"><img src="img/gibbs-portrait.jpg" alt="Josiah Willard Gibbs. Undated portrait with a facsimile signature. The photographer is unidentified. The imprint names Meisenbach Riffarth &amp; Co. and Wilhelm Engelmann. Courtesy of Science History Institute." width="2880" height="4201"></a>
<a href="img/gibbs-graphical-1873.jpg"><img src="img/gibbs-graphical-1873.jpg" alt="Gibbs’s first paper of 1873 opens with the distinction between quantities of state and the work and heat of a change." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.1.</strong> Josiah Willard Gibbs. Undated portrait with a facsimile signature. The photographer is unidentified. The imprint names Meisenbach Riffarth &amp; Co. and Wilhelm Engelmann. Courtesy of Science History Institute. <a href="https://digital.sciencehistory.org/works/ywkj3wc" style="display:inline">Science History Institute, Papers of Georg and Max Bredig, box 4, folder 41</a>. Gibbs’s first paper of 1873 opens with the distinction between quantities of state and the work and heat of a change. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=335" style="display:inline">Transactions of the Connecticut Academy II, p. 309</a>.</figcaption>
</figure>
### Work

#### What can be differentiated

**Definitions and reversible balance.** Gibbs begins with $v$ for volume, $p$ for pressure, $t$ for absolute temperature, $\epsilon$ for energy and $\eta$ for entropy. He takes the work $W$ done by the body as positive and the heat $H$ received as positive. He allows factors in the first expressions for work and energy when units differ and then sets them to one. In the coherent units of the following calculation write $U,S,V$ for his extensive quantities, $T$ for absolute temperature and $\delta Q,\delta W$ for reversible heat and work along a path. The first law gives $dU=\delta Q-\delta W$. In a simple compressible equilibrium system at fixed amount and composition the reversible expansion work is $p\,dV$ and the reversible heat is $T\,dS$. Substituting gives

$$dU=T\,dS-p\,dV .\tag{27.1}$$

The equality is a differential between equilibrium states. A real irreversible change between two such states can have a different heat transfer. The change in $S$ is still calculated as a difference of the state function. Under the independent variations in Gibbs’s argument the two coefficients are $T=(\partial U/\partial S)_V$ and $p=-(\partial U/\partial V)_S$. Those coefficients orient the slopes when Gibbs places the energy on the vertical axis.[^271-3]

#### The scaled area

In the pressure–volume diagram an infinitesimal cell bound by two nearby constant pressures and two nearby volumes gives a cycle work whose magnitude is the product of the pressure and volume intervals. Returning to the original state makes the net energy change zero, so net reversible heat received equals work done. For a cell bounded instead by two isotherms at $T$ and $T+\Delta T$ and two isentropes at $S$ and $S+\Delta S$, the reversible heat into the system on the hotter step is $(T+\Delta T)\Delta S$. The cooler step receives $-T\Delta S$. The isentropic legs exchange no heat. The total is

$$W_{\rm cycle}=Q_{\rm cycle}=(T+\Delta T)\Delta S-T\Delta S=\Delta T\,\Delta S .\tag{27.2}$$

This expression applies to a finite reversible Carnot cell when the four legs exist inside the domain. Maxwell’s picture in 1871 replaces a very small curving cell by a parallelogram in $(V,p)$. His convention uses a temperature interval of one degree and an entropy interval whose reversible heat on the isotherm has numerical value $T$. On that scale the leading area of the small cell has unit value. The first-order tangents and their relative slopes then give four equal geometric products in Fig. 24.[^271-4]

<figure id="fig27-2" class="fig gallery">
<a href="img/gibbs-ts-diagram.jpg"><img src="img/gibbs-ts-diagram.jpg" alt="Gibbs’s Figs. 3 and 4 (1873). Entropy increases to the right and absolute temperature upwards on linear, unnumbered scales. In Fig. 3 the circuit ABCD encloses the work of the cycle. The larger area ABFE measures the heat received." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.2.</strong> Gibbs’s Figs. 3 and 4 (1873). Entropy increases to the right and absolute temperature upwards on linear, unnumbered scales. In Fig. 3 the circuit ABCD encloses the work of the cycle. The larger area ABFE measures the heat received. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=345" style="display:inline">Academy II, p. 319</a>.</figcaption>
</figure>

Gibbs asks how to use a diagram where equal plotted areas need not represent equal work. Let the page coordinates be $X,Y$. For a smooth one-to-one change of diagram coordinates on a patch, the small area in $(T,S)$ has the magnitude of the determinant of its derivatives with respect to $X,Y$ times the page area. In coherent units this gives

$$|\delta W|=|\delta Q|=
\left|\frac{\partial(T,S)}{\partial(X,Y)}\right|\delta A .\tag{27.3}$$

To obtain the determinant, write the first-order changes of $(T,S)$ as a matrix multiplying each of the two small orthogonal increments of the page coordinates. The signed area of the resulting parallelogram is the product of that matrix determinant and the original signed area. Its magnitude gives the coefficient in (27.3). Gibbs calls the factor $1/\gamma$ and adds those weighted areas to compute work or heat for a finite circuit. That addition treats each small cell with a consistent orientation. Adjacent cell edges cancel when the heat or work line integrals are added. Thus the sum equals the integral around the remaining boundary, wherever the coordinate map is regular and the path stays in the region of the construction.[^271-5]

For example, on a dimensionless rescaling of the pressure–volume plane take $X=V$ and $Y=p^2$ with $p>0$. An increment $dY$ corresponds to $dp=dY/(2\sqrt Y)$. A rectangular circuit with $3\le V\le5$ and $4\le Y\le9$ has plotted area 10. In the original scaled variables it gives

$$\int_3^5\!dX\int_4^9\frac{dY}{2\sqrt Y}
=(5-3)(3-2)=2 .\tag{27.4}$$

The two numbers differ because the page axis is nonlinear. A contour with the same plotted area at larger $Y$ would carry less work. For a single path instead of a circuit, Gibbs closes it along paths where either work or heat is zero. An isometric contributes no expansion work and an isentrope contributes no reversible heat. His additional zero-pressure and absolute-zero lines are limiting lines in the construction, with the requisite zero integrands. They do not demonstrate that every such closing path is an accessible laboratory process.[^271-5]

#### Four ways to keep a variable fixed

The slope relations can be checked from (27.1). Work per unit mass for this argument, so that $u,s,v$ are the scaled energy, entropy and volume. The differential is $du=T\,ds-p\,dv$. Define $h=u+pv$, $a=u-Ts$ and $g=u+pv-Ts$. Apply the product rule to each sum and replace $du$ with its expression. This gives

$$\begin{aligned}
du&=T\,ds-p\,dv, & dh&=T\,ds+v\,dp,\\
da&=-s\,dT-p\,dv, & dg&=-s\,dT+v\,dp .
\end{aligned}\tag{27.5}$$

If each indicated pair of independent variables can serve as smooth local coordinates and the associated potential is twice continuously differentiable, its mixed partial derivatives commute. For $u$, differentiate $T=u_s$ with respect to $v$ at fixed $s$, and $-p=u_v$ with respect to $s$ at fixed $v$. They give the first equality below. For $h$, $a$ and $g$ use the coefficients of their two differentials in the same order. The complete set is

$$\begin{aligned}
\left(\frac{\partial T}{\partial v}\right)_s&=-\left(\frac{\partial p}{\partial s}\right)_v, &
\left(\frac{\partial T}{\partial p}\right)_s&=\left(\frac{\partial v}{\partial s}\right)_p,\\
\left(\frac{\partial s}{\partial v}\right)_T&=\left(\frac{\partial p}{\partial T}\right)_v, &
\left(\frac{\partial s}{\partial p}\right)_T&=-\left(\frac{\partial v}{\partial T}\right)_p .
\end{aligned}\tag{27.6}$$

Maxwell’s p. 167 footnote uses $\theta$ for absolute temperature and $\phi$ for the quantity he calls the thermodynamic function. In the indicated local comparisons it is $\phi$ whose reversible heat increment at fixed temperature is $T\,d\phi$. His four relations agree with (27.6) with changes of notation and order. He expressly says that the relations are mutually dependent. The potential calculation uses one underlying state differential and several ways to change variables. A two-phase segment on which $p$ and $T$ stay fixed while the phase fraction changes would invalidate the use of $(T,p)$ as independent state coordinates for all points of that segment.[^271-6]

### Consequence

Maxwell’s same first edition also used the word *entropy* in an account of available work. Gibbs in his second 1873 paper calls this use “as synonymous with available energy” and distinguishes that work from Clausius’s entropy, whose dimension is energy divided by temperature. His first paper had used Clausius’s definition and already marked off Tait’s convention. When Gibbs put entropy on an axis, a slope with respect to it could be a temperature. An axis of available work would have given a different slope and a different surface.[^271-7]

<figure id="fig27-3" class="fig gallery">
<a href="img/gibbs-surface-fig3.jpg"><img src="img/gibbs-surface-fig3.jpg" alt="Gibbs’s Fig. 3 in his second paper of 1873. Energy increases upwards and entropy to the right, with no numerical graduations. AB measures available energy and AC capacity for entropy. The footnote discusses the meaning Maxwell gave to entropy." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.3.</strong> Gibbs’s Fig. 3 in his second paper of 1873. Energy increases upwards and entropy to the right, with no numerical graduations. AB measures available energy and AC capacity for entropy. The footnote discusses the meaning Maxwell gave to entropy. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=428" style="display:inline">Academy II, p. 402</a>.</figcaption>
</figure>

He now had two slopes for every homogeneous equilibrium state. What if the same two slopes occurred at two widely separated points? Andrews had once gone around the liquid–gas boundary in a tube. Gibbs would take the two corresponding points of contact together and look for the plane containing them.

## 27.2 New Haven, December 1873. The plane that touches twice

### Situation

Gibbs sent a second geometrical paper into the same volume of the Connecticut Academy. He put volume, entropy and energy on three axes. On p. 382 he names James Thomson’s surface and distinguishes its coordinates, volume, pressure and temperature, from his own. Pressure and temperature on Gibbs’s surface are inclinations, read from the derivatives of the energy. Once they are fixed, one freedom remains in the position of a plane of those inclinations. Two tangent planes with the same slopes may be parallel and at different heights.[^272-1]

In the footnote where Gibbs states the condition for a common tangent, he refers to Andrews’s experiments. Andrews had followed a path from a condition ordinarily called liquid to one ordinarily called gas without separating the material into two phases. Gibbs draws the same alternatives as choices of paths on the surface. He now asks which points can be joined as the endpoints of a real two-phase state with specified totals.[^272-2]

### Work

#### Variations of the two portions

**Bulk equilibrium with fixed totals.** Take unit total mass of one substance with no interface contribution to energy, entropy or volume. Write $u_i(s_i,v_i)$ for the smooth energy per mass of phase $i$ as a function of specific entropy and volume. With mass fraction $0<x<1$ in phase 2, the totals per unit mass are

$$\begin{aligned}
u&=(1-x)u_1+xu_2,\\
s&=(1-x)s_1+xs_2,\\
v&=(1-x)v_1+xv_2 .
\end{aligned}\tag{27.61}$$

For the energy test, minimize the first quantity with the other two held fixed. Introduce multipliers $T_0$ and $-p_0$ for the entropy and volume equations. The expression whose variations vanish is

$$u-T_0[(1-x)s_1+xs_2-s]+p_0[(1-x)v_1+xv_2-v] .\tag{27.62}$$

Differentiating with respect to $s_1$ gives $(1-x)(u_{1,s}-T_0)$ and with respect to $s_2$ gives $x(u_{2,s}-T_0)$. Since both weights are positive, $u_{1,s}=u_{2,s}=T_0$. The two derivatives with respect to $v_1,v_2$ similarly give $u_{1,v}=u_{2,v}=-p_0$. The derivative with respect to $x$ gives the remaining condition,

$$u_1-T_0s_1+p_0v_1=u_2-T_0s_2+p_0v_2 .\tag{27.63}$$

The two equal derivatives give the same slopes in the entropy and volume directions. The two equal values in (27.63) give the same intercept on the energy axis. Gibbs writes that the tangent planes must “cut the axis of ε at the same point”. All three conditions are required for one plane to touch the surface at both phases. If a phase is absent, division by its weight is unavailable and the stationarity test has to be replaced by the appropriate inequality for its possible appearance.[^272-2]

To see what makes a pair an equilibrium, call the common intercept $c$. If $u_i(s_i,v_i)\ge T_0s_i-p_0v_i+c$ at every admissible homogeneous state, weighting any collection of such states by their mass fractions preserves the inequality and gives $u\ge T_0s-p_0v+c$. The mixture of the two contact states attains this lower bound throughout its segment. It is therefore a bulk minimum of energy at the corresponding $(s,v)$. This is a global comparison. A tangent plane through two stationary points supplies only a candidate until one knows where the rest of the surface lies. For each pair of mean coordinates in the convex hull, let $f$ be the infimum of the energies of finite mixtures. The supporting plane bounds $f$ below. Every point of the convex hull has at least one trial mixture of finite energy, and a pure state gives $f\le u$ on each homogeneous branch. To compare two mean states, choose a trial mixture within a positive error of $f$ at each state. Combining the two trials gives the weighted mean of their energies. Letting the errors tend to zero proves that $f$ is convex. Any convex function below each homogeneous branch is at most every weighted trial energy by convexity, so it is at most their infimum. This proves the lower convex envelope statement. The contact segment attains the infimum, which elsewhere may only be approached. Gibbs’s p. 392 distinguishes an unstable finite change from the stability one might see under small changes on one branch. The bulk comparison uses the equilibrium premise of §26.3, with the positive-temperature entropy comparison derived in §27.4.[^272-3]

#### The test with infinitesimal displacements

On a twice differentiable homogeneous branch let $H_u$ be the matrix of second derivatives of $u$ in $(s,v)$. Expanding about a contact and subtracting its tangent plane cancels the constant and linear terms. The leading difference is the quadratic form $\tfrac12(\Delta s,\Delta v)H_u(\Delta s,\Delta v)^{\mathsf T}$. Since $u_s=T$ and $u_v=-p$, its entries are

$$H_u=\begin{pmatrix}
(\partial T/\partial s)_v &(\partial T/\partial v)_s\\
-(\partial p/\partial s)_v &-(\partial p/\partial v)_s
\end{pmatrix} .\tag{27.64}$$

The equality of the two off-diagonal entries is the first of (27.6). Positive definite curvature makes the plane a strict local support. A negative quadratic direction excludes local stability. A zero curvature direction can require higher terms.

To compare with the pressure test at fixed temperature, suppose $u_{ss}>0$ and solve $u_s(s(T,v),v)=T$ near the homogeneous state. Differentiating at constant $T$ gives $s_v=-u_{sv}/u_{ss}$. Define $a(T,v)=u(s(T,v),v)-Ts(T,v)$. On differentiating at constant $T$ the terms multiplying $s_v$ cancel because $u_s=T$. A second differentiation then gives

$$a_v=u_v=-p,\qquad
a_{vv}=u_{vv}+u_{vs}s_v=u_{vv}-\frac{u_{sv}^2}{u_{ss}} .\tag{27.65}$$

Completing the square in the quadratic form gives $u_{ss}(\Delta s+u_{sv}\Delta v/u_{ss})^2+a_{vv}(\Delta v)^2$. Therefore with $u_{ss}>0$, stability in both directions by the quadratic test is equivalent to $a_{vv}=-(\partial p/\partial v)_T>0$. This recovers the local volume criterion of §26.3 together with the assumed stability in entropy. A local support of this kind leaves finite phase changes undecided.

#### A surface on which the two contacts can be calculated

**Constructed example in scaled coordinates.** Define

$$q(v)=(v-1)^2(v-3)^2,\qquad
u(s,v)=20s-10v+7+[s-(2+v/2)]^2+q(v).\tag{27.66}$$

Both residual terms are squares. Equality with the plane $u=20s-10v+7$ requires simultaneously $v=1$ or $v=3$ and $s=2+v/2$. The contacts are $(5/2,1)$ and $(7/2,3)$ in the order $(s,v)$. The contact temperature is 20 and pressure is 10 at both. The entropy difference is one, giving latent heat $T\Delta s=20$ in these units for a reversible transfer from the first contact to the second. At their midpoint $(3,2)$ the plane has value $60-20+7=47$. The homogeneous energy adds $q(2)=1$, giving 48. The equal mixture thus improves on the homogeneous midpoint while preserving both its total entropy and total volume.

For the local test, the second derivatives of (27.66) are $u_{ss}=2$, $u_{sv}=-1$ and $u_{vv}=1/2+q''(v)$. The determinant of $H_u$ is $2q''(v)$. Differentiate $q$ to obtain $q'=4(v-1)(v-2)(v-3)$. Differentiating again at $1,2,3$ gives $q''=8,-4,8$, so the determinant at those three volumes is $16,-8,16$. In particular the two contacts have positive definite curvature. At the midpoint a direction of negative curvature exists. The model has a plane that supplies both the local and global comparisons, and the two tests give information about different states.

At $T=20$, minimizing $u-20s$ at fixed $v$ sets the entropy square to zero at its unique minimum $s=2+v/2$. The resulting homogeneous $a$ and $p$ are

$$a(20,v)=-10v+7+q(v),\qquad p(20,v)=10-q'(v).\tag{27.67}$$

At the two coexistence volumes the equation has pressure 10. Integrating the pressure less 10 from 1 to 3 gives $-[q(3)-q(1)]=0$. The middle stationary volume is unstable by $a_{vv}(20,2)=-4$. The exactly equal areas follow here from the supporting plane and its two contacts, which are known without constructing a thermodynamic path between homogeneous states. This polynomial has no fitted material parameters and was constructed for this calculation.[^272-4]


<figure id="fig27-4" class="fig drawn">
<a href="fig/supporting-plane.png"><img src="fig/supporting-plane.png" alt="Mathematical reconstruction from (27.66) in scaled units. Volume increases to the right in both panels. Above, entropy increases upwards. The contours measure energy above the supporting plane. The dashed line joins A and B at (s, v) = (2.5, 1) and (3.5, 3). Below, the energy gap increases upwards along this section. At the midpoint the homogeneous state has energy 48 and the equal mixture 47." width="1620" height="1580"></a>
<figcaption><strong>Fig. 27.4.</strong> Mathematical reconstruction from (27.66) in scaled units. Volume increases to the right in both panels. Above, entropy increases upwards. The contours measure energy above the supporting plane. The dashed line joins A and B at (s, v) = (2.5, 1) and (3.5, 3). Below, the energy gap increases upwards along this section. At the midpoint the homogeneous state has energy 48 and the equal mixture 47.</figcaption>
</figure>
### Consequence

The same plane could touch at three points. Then its slopes and intercept would be shared by all three states, and phase proportions could range over the triangle of the three contacts when their projections are noncollinear. Gibbs draws a projection of such a case in Fig. 2. Where the liquid and gas contacts merge at the critical point, a segment of coexisting states contracts to a point. This was the disappearance Andrews had approached in the tube. Maxwell turned the drawing into a solid model. He used grazing light to trace curves of fixed pressure and curves of fixed temperature. The plane and its contacts still had to satisfy the supporting test.[^272-5]

<figure id="fig27-5" class="fig gallery">
<a href="img/gibbs-triple-projection.jpg"><img src="img/gibbs-triple-projection.jpg" alt="Gibbs’s Fig. 2 (1873). S, L and V project the solid, liquid and vapour contacts into a triangle. His volume–entropy convention on p. 330 has volume increasing to the right and entropy upwards. The projection is schematic, without numerical graduations." width="934" height="1659"></a>
<figcaption><strong>Fig. 27.5.</strong> Gibbs’s Fig. 2 (1873). S, L and V project the solid, liquid and vapour contacts into a triangle. His volume–entropy convention on p. 330 has volume increasing to the right and entropy upwards. The projection is schematic, without numerical graduations. <a href="https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=420" style="display:inline">Academy II, p. 394</a>.</figcaption>
</figure>

## 27.3 Cambridge, 1874–1876. A surface in grazing light

### Situation

In a letter to Thomas Andrews placed by the editors in November 1874, Maxwell reported that he had finished a clay model of a “fancy surface” with solid, liquid and gaseous states. The letter also identifies a gap in the available heat measurements for carbon dioxide. It gives a reason to use an imagined substance when trying out the geometry. The model paragraph contains no reference to Gibbs. Maxwell explicitly credited Gibbs of Yale in his Chemical Society lecture the following February and cited the Academy volume in the fourth edition of *Theory of Heat*. The drawing in that edition lets us follow which parts of the geometry Maxwell wanted a reader to see.[^273-1][^273-2]


<figure id="fig27-6" class="fig gallery">
<a href="img/maxwell-andrews-clay-1874.jpg"><img src="img/maxwell-andrews-clay-1874.jpg" alt="At the top, Maxwell tells Andrews about the clay model and the missing heat data for carbon dioxide. The editors of Andrews’s papers (1889) place this letter in November 1874 on the preceding page. A separate extract from 1876 follows." width="1411" height="2402"></a>
<figcaption><strong>Fig. 27.6.</strong> At the top, Maxwell tells Andrews about the clay model and the missing heat data for carbon dioxide. The editors of Andrews’s papers (1889) place this letter in November 1874 on the preceding page. A separate extract from 1876 follows. <a href="https://archive.org/download/cu31924012212019/page/n64/mode/1up" style="display:inline">Tait and Crum Brown, Scientific Papers of the Late Thomas Andrews, Memoir p. lv, n64</a>.</figcaption>
</figure>
### Work

#### Turning the energy axis over

Maxwell assigned volume to the eastward direction, entropy to the northward direction, and energy to the downward direction. Let $z$ increase vertically upwards on the drawing. In scaled coordinates with unit plotting factors and common origins, $z=-u$. With separate positive axis scales the numerical slopes acquire conversion factors, but the reflection keeps the same signs. In the normalized coordinates the reflected tangent and the inequality for support are

$$
z_{\rm tan}=-Ts+pv-g,\qquad
u\ge Ts-pv+g\ \Longleftrightarrow\ z\le z_{\rm tan}.
\tag{27.121}
$$

The stable mixture of §27.2 has lower energy than the competing homogeneous state. In Maxwell's drawing it therefore sits higher. His description of the dissipated-energy surface above the primitive surface on p. 208 uses precisely this orientation. The two coordinates in the plane of the model and the vertical drawing coordinate describe the state. Pressure and temperature are recovered from the orientation of its tangent plane.[^273-3]

This made a beam of nearly parallel light a way to trace a family of slopes. In modern notation a direction $(d_s,d_v,d_z)$ can graze the graph of $z(s,v)$ only where it lies in the local tangent plane, so

$$d_z=-T\,d_s+p\,d_v.\tag{27.122}$$

For light directed in a volume–energy plane, $d_s=0$ and $d_v\ne0$, so a fixed ratio $d_z/d_v$ picks out a pressure. For light in an entropy–energy plane, $d_v=0$ and $d_s\ne0$, so $-d_z/d_s$ picks out a temperature. The fourth edition describes using the boundary of the illuminated region in these two orientations. A visible trace can indicate the slope of a patch. To establish coexistence one must also check that one plane reaches both patches at the same intercept and supports the admissible surface.[^273-4]

Figure 26d distinguishes the $P$ and $T$ curves, the branches of the node-couple curve, and the branches Maxwell called spinodes. In the modern bulk description the node-couple contacts are endpoints of coexistence lines. The spinodal marks a loss of local homogeneous stability. In the interval between those tests a homogeneous state can pass a local test while another state at the same aggregate coordinates has lower energy. Figure 26d gives the liquid–gas critical point the single letter $C$. The legend and the following page put three contacts, $S,L,G$, on the plane of a solid, liquid and gas in equilibrium.[^273-3]


<figure id="fig27-7" class="fig gallery">
<a href="img/maxwell-surface-legend.jpg"><img src="img/maxwell-surface-legend.jpg" alt="The key to Maxwell’s Fig. 26d distinguishes equal pressures and temperatures, the node-couple branches and the spinodes." width="762" height="1222"></a>
<a href="img/maxwell-surface-26d.jpg"><img src="img/maxwell-surface-26d.jpg" alt="The imagined substance in the fourth edition of Theory of Heat (1875). From O, volume runs up and right, entropy down and right, and energy vertically down the page. The axes are schematic. C marks the liquid–gas critical point." width="762" height="1213"></a>
<figcaption><strong>Fig. 27.7.</strong> The key to Maxwell’s Fig. 26d distinguishes equal pressures and temperatures, the node-couple branches and the spinodes. <a href="https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=223" style="display:inline">Theory of Heat, fourth edition, p. 206</a>. The imagined substance in the fourth edition of Theory of Heat (1875). From O, volume runs up and right, entropy down and right, and energy vertically down the page. The axes are schematic. C marks the liquid–gas critical point. <a href="https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=224" style="display:inline">Theory of Heat, fourth edition, p. 207</a>.</figcaption>
</figure>
#### Three contacts and the dimension of the drawing

Let $(s_i,v_i,u_i)$ be three contacts. Suppose the same plane $u=Ts-pv+g$ supports every admissible homogeneous branch, and ignore the energy and entropy of interfaces. For mass fractions $x_i$, bulk additivity gives

$$
\begin{gathered}
x_i\ge0,\qquad \sum_{i=1}^{3}x_i=1,\\
(\bar s,\bar v,\bar u)=\sum_{i=1}^{3}x_i(s_i,v_i,u_i),\\
\bar u=T\bar s-p\bar v+g.
\end{gathered}
\tag{27.123}
$$

Any mixture of other homogeneous states at the same $\bar s,\bar v$ has energy at least this large, since the bound on each constituent can be multiplied by its nonnegative mass fraction and added. Thus $S,L,G$ in Maxwell's drawing are vertices, their edges contain two-phase mixtures, and the interior contains three-phase mixtures. Gibbs's Fig. 2 projects such a triangle onto the entropy–volume plane.[^273-5]

For prescribed $(\bar s,\bar v)$ the fractions satisfy

$$
\begin{pmatrix}
1&1&1\\
s_1&s_2&s_3\\
v_1&v_2&v_3
\end{pmatrix}
\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}
=
\begin{pmatrix}1\\\bar s\\\bar v\end{pmatrix}.
\tag{27.124}
$$

Subtracting the first column from the other two shows that the determinant is the signed area of the parallelogram spanned by the two contact differences in $(s,v)$. With nonzero determinant, entropy and volume determine the fractions anywhere in the triangle. The map to $(T,p)$ has rank zero on its interior because both slopes are constant there. Hence the two intensive coordinates cannot recover the two independent fractions. The drawing lets different points share an orientation even though they have different heights.

**Constructed example in the scaled units of §27.2.** Retain the plane $20s-10v+7$ and the two contact projections $(5/2,1)$ and $(7/2,3)$. Add $(9/2,1)$ as a third contact. For a separate surface with exactly these contacts one can add to the plane the product of the squared distances from the three projections. That product is nonnegative and vanishes precisely at the contacts. Their energies are $47,47,87$, and the determinant in (27.124) is $-4$. The fractions $1/6,1/3,1/2$, in that order, give $(\bar s,\bar v,\bar u)=(23/6,5/3,67)$. The plane passes through the mixture, and reflecting the plot puts it at $z=-67$. The two wells of §27.2 and this three-contact construction are polynomial examples. Maxwell's printed drawing represents a constructed substance, and the carbon dioxide comparison belongs to Andrews's measurements. The shared facts are the support geometry and the meaning of the slopes. Neither polynomial supplies a material fit.[^273-6]

Along liquid–vapour coexistence the corresponding two-contact segment has projected difference $(s_{\rm g}-s_{\rm l},v_{\rm g}-v_{\rm l})$. When both differences go to zero at the critical point and the intensives remain finite, (27.123) also gives $u_{\rm g}-u_{\rm l}\to0$. At that limit every fraction on the segment gives the same specific entropy, volume and energy. This is the collapse of the liquid–vapour segment at $C$. The solid contact in the separate three-phase construction is not involved in that limiting argument.[^273-7]

### Consequence

The objects passed through several hands, and their records have different dates. The dated drawing registered with Maxwell's 8 July 1875 letter to James Thomson and the one registered with his 15 July letter to Andrews are separate witnesses. Maxwell’s published 1875 procedure describes tracing the two families of slopes with a horizontal ray and solar light. At Christmas 1876 he wrote to Lewis Campbell from Glenlair, “I have also been making a clay model,” and named Gibbs’s work as its subject. Campbell and Garnett later put the clay modelling at the Cavendish and describe the making of several casts. The letters leave the relation between the November 1874 clay and the work mentioned at Christmas 1876 unresolved.[^273-8][^273-9]

Bumstead later says Maxwell sent Gibbs a cast “very shortly before his death.” The evidence for the gift comes from this later account, with the Yale Physics collection providing evidence of custody. The dispatch and receipt dates remain unestablished. The cast digitally scanned by the Peabody Museum is Frederick E. Beach's 1909 replica. The printed diagram, the clay described in the letters and the plaster held by Yale Physics each give a different way to approach the model.[^273-10]

<figure id="fig27-8" class="fig gallery">
<a href="img/bumstead-cast-account.jpg"><img src="img/bumstead-cast-account.jpg" alt="Bumstead’s account (1906) places the sending of a cast to Gibbs very shortly before Maxwell’s death. It gives neither a dispatch nor a receipt date." width="1560" height="2574"></a>
<figcaption><strong>Fig. 27.8.</strong> Bumstead’s account (1906) places the sending of a cast to Gibbs very shortly before Maxwell’s death. It gives neither a dispatch nor a receipt date. <a href="https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=18" style="display:inline">Scientific Papers of J. Willard Gibbs I, p. xvi</a>.</figcaption>
</figure>

Each contact still represents the same substance. The amounts transferred between contacts can therefore be accounted for by one set of fractions that add to one. The phases of a solution can change their compositions when material moves. The next equilibrium test has to specify which component totals are conserved and which transfers each phase can make.

## 27.4 New Haven, 1876. What can cross between phases

### Situation

Gibbs opened *On the Equilibrium of Heterogeneous Substances* with two lines from Clausius about energy and entropy. On the following page Gibbs set out two comparisons for an isolated system. One compares its entropy at the same energy. The other compares its energy at the same entropy. When Gibbs later supplied publication dates to Wilhelm Ostwald, he distinguished the dates on which individual folios had closed for printing from the June 1876 issue of the first Academy part. The signatures include October 1875 and May 1876. Gibbs also recalled circulating advance sheets and pointed to Maxwell’s mention at South Kensington in May 1876. This gives an instance of access before the collected issue, while the date on which Maxwell received a sheet remains unestablished.[^274-1][^274-2]

For the surface of one substance a shift in the mass of one phase could be balanced by an opposite shift in another. Now consider two portions that can transfer several components independently. The allowed directions of transfer will determine which of Gibbs's comparisons can be made and which derivatives must agree.


<figure id="fig27-9" class="fig gallery">
<a href="img/gibbs-equilibrium-opening.jpg"><img src="img/gibbs-equilibrium-opening.jpg" alt="The Clausius epigraph opens the first part of Gibbs’s Equilibrium. The two tests follow on p. 109. Gibbs later dated publication of this part to June 1876." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.9.</strong> The Clausius epigraph opens the first part of Gibbs’s Equilibrium. The two tests follow on p. 109. Gibbs later dated publication of this part to June 1876. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128" style="display:inline">Academy III, p. 108</a>.</figcaption>
</figure>
### Work

#### Two comparisons between the same neighbouring states

Let $U_0,S_0$ label the reference state, and let $X$ stand for the other independent variables that can change while the imposed constraints are respected. The total volume $V$ and total mass of each independent component are fixed in the bulk example below. Gibbs's criteria, his equations (1) and (2), can be expressed as first variations on the appropriate constrained sets.[^274-3]

$$
(\delta S)_{U,V,\{m_i\}}\le 0,\qquad
(\delta U)_{S,V,\{m_i\}}\ge 0.
\tag{27.181}
$$

Choose a local branch $U=U(S,X)$ on which $T=(\partial U/\partial S)_X>0$. Suppose that at the trial $X'$ both the state at $S_0$ and the state at $U_0$ are available, with a connected interval of entropies between them. If $U(S',X')=U_0$, then

$$
U(S_0,X')-U_0=-\int_{S_0}^{S'} T(\sigma,X')\,d\sigma.
\tag{27.182}
$$

An entropy gain at fixed $U_0$ therefore corresponds to an energy decrease at fixed $S_0$, and conversely. To first order the two changes for the same displacement in $X$ obey $(\delta S)_U=-(\delta U)_S/T$. The thermal adjustment in Gibbs's explanation supplies this comparison of states. The actual isolated system exchanges neither heat nor work with its surroundings. A global use of (27.182) requires the relevant comparison states and monotonicity throughout the intervals used. The first-order conditions alone test only the admissible infinitesimal directions.[^274-3]

#### Increments in one portion, decrements in the other

Take homogeneous portions $A$ and $B$ within a closed rigid boundary. Use additive bulk energies and entropies and neglect interfacial contributions. For a portion, start with $T\,dS-p\,dV$ at fixed quantities of material, with work done by outward pressure positive. If the independent component masses can vary, the homogeneous energy has the differential

$$
\begin{gathered}
dU=T\,dS-p\,dV+\sum_i\mu_i\,dm_i,\\
\mu_i=\left(\frac{\partial U}{\partial m_i}\right)_{S,V,m_{j\ne i}} .
\end{gathered}
\tag{27.183}
$$

Gibbs calls $\mu_i$ the “potential” for the component and usually measures the quantity by mass, while allowing units such as chemical equivalents. With $m_i$ in kilograms, $\mu_i$ is in joules per kilogram. Writing $m_i=M_i n_i$ for molar mass $M_i$ gives the coefficient $M_i\mu_i$ in joules per mole. The independent components parametrize possible composition changes. If two chemical species are interconverted, independently fixing their two masses may forbid a reaction that the system can make. For a reaction that only rearranges elements, one can conserve the independently specified elemental totals and allow reaction progress when comparing the states. In a general choice of component coordinates, the value zero alone does not determine whether the corresponding variation is two-sided. That depends on the states the phase can reach.[^274-4]

<figure id="fig27-10" class="fig gallery">
<a href="img/gibbs-transfer-1876.jpg"><img src="img/gibbs-transfer-1876.jpg" alt="Gibbs’s first part (1876). The change from (11) to (12) allows the quantities of the constituents to vary independently. The upper paragraph states the approximation of neglecting the interfaces." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.10.</strong> Gibbs’s first part (1876). The change from (11) to (12) allows the quantities of the constituents to vary independently. The upper paragraph states the approximation of neglecting the interfaces. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=136" style="display:inline">Academy III, p. 116</a>.</figcaption>
</figure>

First constrain the total entropy, volume and each independent component amount. For a transfer to $A$, write $\delta S_A=-\delta S_B$, $\delta V_A=-\delta V_B$, and $\delta m_{iA}=-\delta m_{iB}$. Substituting in the sum of the two differentials gives

$$
\begin{aligned}
(\delta U)_{S,V,\{m_i\}}
={}&(T_A-T_B)\delta S_A+(p_B-p_A)\delta V_A\\
 &+\sum_i(\mu_{iA}-\mu_{iB})\delta m_{iA}.
\end{aligned}
\tag{27.184}
$$

If one transfer can be varied independently with either sign, its coefficient must vanish. Otherwise the sign opposite the coefficient makes $(\delta U)_S$ negative. Thus freely allowed thermal, mechanical and material exchanges impose $T_A=T_B$, $p_A=p_B$ and $\mu_{iA}=\mu_{iB}$ for each component that can move in either direction, respectively. A partition that constrains two changes to occur together gives a test on their combined coefficient. With an impermeable wall there is no material-transfer variation through that wall.[^274-5]

The entropy comparison can also be made directly. Divide (27.183) by $T$ after solving for $dS$. With the total energy, volume and component amounts now fixed, one obtains

$$
\begin{aligned}
(\delta S)_{U,V,\{m_i\}}
={}&(1/T_A-1/T_B)\delta U_A\\
 &+(p_A/T_A-p_B/T_B)\delta V_A\\
 &+\sum_i(\mu_{iB}/T_B-\mu_{iA}/T_A)\delta m_{iA}.
\end{aligned}
\tag{27.185}
$$

With all the transfers free, the coefficient of energy transfer first gives equality of the positive temperatures. The volume and component coefficients then give the same pressure and potential equalities as (27.184). An energy transfer from warmer to cooler increases entropy to first order when the volume and composition are held fixed.

#### An admissible addition and a stable exchange

Suppose $A$ can take up component $i$ but cannot give any of it to $B$. Assume the right derivative at the boundary exists and is finite. When this transfer is the only variable changed in (27.184), $\delta m_{iA}\ge0$. Equilibrium requires $\mu_{iA}\ge\mu_{iB}$. At common temperature the entropy coefficient is then nonpositive, as required by (27.185). Gibbs's equations (21) and (22) distinguish exactly these circumstances. For instance, at a common $300\ {\rm K}$, potentials of $7$ and $5\ {\rm kJ/kg}$ in $A$ and $B$ give a first-order energy increase of $10\ {\rm J}$ for a $5\ {\rm g}$ addition to $A$ at fixed total entropy. The corresponding first-order entropy change at fixed total energy is $-1/30\ {\rm J/K}$. Where a direction of transfer is entirely blocked, neither of these directional comparisons supplies an equality or inequality for that transfer.[^274-6][^274-7]

First-order equalities leave the sign of higher-order terms open. Consider a purely thermal exchange at common temperature, with the volume and composition of each portion fixed. Let $q$ be the energy given to $A$, and let $C_A,C_B$ be the heat capacities of the two portions under those constraints. The first derivative of total entropy with respect to $q$ vanishes at $q=0$. Since $dS/dU=1/T$ and $dT/dU=1/C$ for either portion,

$$
\begin{gathered}
\left.\frac{d^2 S_{\rm tot}}{dq^2}\right|_{q=0}
=-\frac{1}{T^2}\left(\frac{1}{C_A}+\frac{1}{C_B}\right),\\
S_{\rm tot}(q)-S_{\rm tot}(0)=
-\frac{q^2}{2T^2}\left(\frac{1}{C_A}+\frac{1}{C_B}\right)+o(q^2).
\end{gathered}
\tag{27.186}
$$

For $C_A=200\ {\rm J/K}$ and $C_B=300\ {\rm J/K}$ at $300\ {\rm K}$, the $q^2$ term for $q=10\ {\rm J}$ is $-1/216000\ {\rm J/K}$. Positive heat capacities make the stationary point a strict local entropy maximum along this direction. With several freely varying transfers, a negative definite constrained entropy Hessian gives a strict local maximum at an interior stationary point. When a first-order boundary inequality is strict, it decides the change along that direction for small displacements. Directions along which the first variation vanishes may require the second variation along admissible paths, and a vanishing quadratic term may require higher orders. Gibbs distinguishes the first-order conditions from the full changes on pp. 109–110. A comparison with a finite rearrangement, such as separating into an additional phase, needs a larger set of competing states.[^274-7][^274-8]

### Consequence

Equal potentials tell us what must match for material to pass in either direction without an adverse first-order change. The potential in (27.183) is defined by varying the amount while holding a phase's entropy and volume fixed. At coexistence, different phases can have different volumes and entropies while sharing temperature, pressure and the allowed potentials. To describe coexistence it will help to express the energy in terms of those shared quantities.

## 27.5 Paris, 1869, and New Haven, 1876. What one function can tell us

### Situation

Give the temperature and pressure of a kilogram of water at the boil. How much of the kilogram is steam? At constant pressure a little heat can turn more water into steam while both readings stay where they were. The volume distinguishes the states. If a fraction $x$ by mass has evaporated, the volume per kilogram is $(1-x)v_l+xv_g$. Given the specific volumes $v_l$ and $v_g$ of the saturated liquid and vapour, this determines $x$ wherever $v_l\ne v_g$.

The choice between these pairs of readings occupied François Massieu in a memoir reported to the Paris Academy of Sciences on Monday 18 October 1869. He called a function from which he could recover the thermodynamic properties of the body a “fonction caractéristique du corps”, a characteristic function of the body. In that first communication he gave two such functions, one for volume and temperature, the other for pressure and temperature. Five weeks later, on Monday 22 November, a second note showed how to obtain both from energy and entropy. Its heading reads “présentée par M. Combes”, presented by Mr Combes.[^275-1]

In the first part of his *Equilibrium* in 1876 Gibbs cited both papers. Massieu, he wrote, had shown how to obtain the properties in question “from a single function”. In the same footnote he drew attention to the fixed kilogram and its invariable composition. Consider one of Gibbs’s own examples, a salt solution in contact with water vapour and salt crystals. We can add water to the liquid by condensing some vapour, or salt by dissolving some crystal. The two additions have different effects even when they increase the weight of the solution by exactly the same amount. What derivatives of a single function will distinguish them?[^275-2]

### Work

#### Enlarging a sample without changing its state

**Exact for a homogeneous bulk phase.** Let $X=(S,V,m_1,\ldots,m_n)$, with each independent component measured by mass. Ignore surface energy and external fields and assume isotropic pressure. Imagine taking twice as much of the solution at unchanged concentration, temperature and pressure. Every entry of $X$ doubles, as does the energy. Gibbs uses this proportionality for arbitrary positive scale $\lambda$.[^275-3]

For differentiable $U$, differentiating $U(\lambda X)=\lambda U(X)$ with respect to any entry of $X$ gives the same factor $\lambda$ on both sides, multiplying the derivatives at $\lambda X$ and at $X$ respectively. Thus $T$, $-p$ and the $\mu_i$ of §27.4 stay constant on that ray. Now differentiate in $\lambda$ at $\lambda=1$. The chain rule gives Euler’s identity

$$U=S\,U_S+V\,U_V+\sum_i m_i U_{m_i}
=TS-pV+\sum_i\mu_i m_i .\tag{27.241}$$

Gibbs obtains his (93) by integrating his differential (86) from zero amount at fixed nature and state. Differentiating at unit scale avoids having to assign a temperature to a sample of zero mass. An interface whose area scales differently from the bulk would need a term of its own.

#### Holding temperature and pressure while transferring salt

In Gibbs’s language a *fundamental equation* lets one obtain all the relations among the state quantities under consideration. In his equations (87)–(92) he wrote $\psi,\chi,\zeta$ for three alternatives to the energy. We shall use the modern names Helmholtz energy $F$, enthalpy $H$ and Gibbs energy $G$. Each change of variables is a Legendre transformation.[^275-4]

**Derivation.** Abbreviate $\sum_i\mu_i\,dm_i$ by $B$. In $dU=T\,dS-p\,dV+B$, subtraction of $d(TS)=T\,dS+S\,dT$ cancels the entropy differential and leaves $-S\,dT$. Adding $d(pV)=p\,dV+V\,dp$ cancels the volume differential and leaves $V\,dp$. Apply each operation separately and then both together.

$$\begin{aligned}
F&=U-TS,&dF&=-S\,dT-p\,dV+B,\\
H&=U+pV,&dH&=T\,dS+V\,dp+B,\\
G&=U-TS+pV,&dG&=-S\,dT+V\,dp+B .
\end{aligned}\tag{27.242}$$

There is a check here on the first printing. In the differential of $\psi$ on p. 142 Gibbs’s (88) prints $m_2\,dm_2$. Subtracting $d(TS)$ altered only the thermal term. The material term must still be $\mu_2\,dm_2$. This has units of energy, whereas the printed product has units of mass squared. The 1906 edition gives the required reading.[^275-5]

At fixed masses let $U$ be twice continuously differentiable. To replace $S$ by $T=U_S$ with $V$ fixed, $U_{SS}\ne0$ suffices for a smooth local inverse. To replace $V$ by $p=-U_V$ at fixed $S$ use $U_{VV}\ne0$. For both replacements the test is

$$\frac{\partial(T,p)}{\partial(S,V)}
=\det\begin{pmatrix}
U_{SS}&U_{SV}\\
-U_{VS}&-U_{VV}
\end{pmatrix}
=U_{SV}^2-U_{SS}U_{VV}\ne0 .\tag{27.243}$$

Within such a branch each coefficient of an independent differential gives a partial derivative at the other arguments fixed. Keeping all masses fixed, $-F_T=S$ at fixed $V$ and $-F_V=p$ at fixed $T$. Similarly $H_S=T$ at fixed $p$ and $H_p=V$ at fixed $S$. For $G(T,p,\mathbf m)$ the two derivatives are $G_T=-S$ and $G_p=V$. Hence $U=G-TG_T-pG_p$. Distinct branches can still have the same $T,p$.

Keep all masses except $m_i$ fixed in each of the following derivatives. For an independently variable component, (27.242) gives the same potential under four different constraints.

$$\begin{aligned}
\mu_i&=\left(\frac{\partial U}{\partial m_i}\right)_{S,V}
=\left(\frac{\partial F}{\partial m_i}\right)_{T,V}\\
&=\left(\frac{\partial H}{\partial m_i}\right)_{S,p}
=\left(\frac{\partial G}{\partial m_i}\right)_{T,p} .
\end{aligned}\tag{27.244}$$

For the solution the last derivative is the one we need. Transfer $dm_i>0$ from the donor to the recipient. To first order the total Gibbs energy changes by $(\mu_{i,\rm recipient}-\mu_{i,\rm donor})\,dm_i$. Thus free exchange of water tests one equality and free exchange of salt tests another. If one reads amounts instead in moles $n_i$ with fixed molar masses $M_i$, then $dm_i=M_i\,dn_i$. The molar chemical potential is $M_i\mu_i$, in J/mol.

#### How many of those derivatives can we choose?

Write $C=\sum_i\mu_i m_i$. Substitution of (27.241) in the three definitions gives Gibbs’s (94)–(96) in our letters,

$$F=-pV+C,\qquad H=TS+C,\qquad G=C .\tag{27.245}$$

For one substance of mass $m$, $G/m=\mu=u-Ts+pv$. This is the intercept of the tangent plane in §27.2. For the solution it is the entire sum that gives $G$. It might seem that varying the potentials in this sum would add another term to the last differential in (27.242). In fact, differentiating $G=C$ gives $dG=B+\sum_i m_i\,d\mu_i$. Subtract the two expressions for $dG$ to obtain

$$S\,dT-V\,dp+\sum_i m_i\,d\mu_i=0 .\tag{27.246}$$

This is Gibbs’s (97), now called the Gibbs–Duhem relation. At fixed temperature and pressure the potentials of a solution of water and salt must vary together. If both masses are positive, an increase in the potential of the water entails a decrease in that of the salt, in the ratio $d\mu_{\rm salt}/d\mu_{\rm water}=-m_{\rm water}/m_{\rm salt}$. Solving (27.246) for pressure gives

$$dp=\frac{S}{V}\,dT+\sum_i\frac{m_i}{V}\,d\mu_i .\tag{27.247}$$

The first printing ends this formula, (98), with a second equality, $=0$. That would make every variation isobaric. For a pure phase compressed isothermally, (27.246) gives $d\mu=(V/m)\,dp$, which allows any small positive pressure increment on a regular compressible branch. The 1906 edition drops the final equality. The editors describe incorporating corrections “without comment”. They leave the authorship of these two repairs open.[^275-6]

Here is why an equation for pressure alone could contain so much information. Wherever $(T,\mu_1,\ldots,\mu_n)$ serve as independent local coordinates, differentiate $p$ with all its other arguments held fixed. We obtain $p_T=S/V$ and $p_{\mu_i}=m_i/V$. Divide (27.241) by $V$ to recover the last density,

$$\frac UV=T p_T-p+\sum_i\mu_i p_{\mu_i} .\tag{27.248}$$

These are all the extensive quantities per unit volume. One further datum, the volume of the sample, restores their scale.

#### Massieu’s two functions for one kilogram

We can now check the translation Gibbs supplied in his footnote. A trap lies in his use of $\psi$, the same letter Massieu had used for a quantity with the dimensions of entropy. Return to the kilogram of fixed composition. Massieu measured $U$ in heat units and wrote $A=1/424$ for the conversion of mechanical work into those units. In his formulas $v$ is the volume of that kilogram, $t$ the centigrade reading and $T=273+t$ his absolute temperature, so $dT=dt$.[^275-7]

<figure id="fig27-11" class="fig gallery">
<a href="img/massieu-functions-1869.jpg"><img src="img/massieu-functions-1869.jpg" alt="Massieu’s communication of 18 October 1869. Equation (5) defines the differential of the characteristic function of temperature and volume. The factor A converts mechanical work to heat units." width="1205" height="1714"></a>
<figcaption><strong>Fig. 27.11.</strong> Massieu’s communication of 18 October 1869. Equation (5) defines the differential of the characteristic function of temperature and volume. The factor A converts mechanical work to heat units. <a href="https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=865" style="display:inline">Comptes rendus 69, p. 859</a>.</figcaption>
</figure>

**Reconstruction in Massieu’s units.** Along reversible changes $T\,dS=dU+Ap\,dv$. In independent variables $t,v$ write $U_t$ for the derivative at fixed $v$, $U_v$ for that at fixed $t$, and similarly for other functions. Then $S_t=U_t/T$ and $S_v=(U_v+Ap)/T$. For smooth functions the two mixed derivatives of $S$ agree. Therefore

$$\frac{U_{tv}}T=\frac{U_{vt}}T-\frac{U_v}{T^2}
+\partial_t\!\left(\frac{Ap}{T}\right) .\tag{27.249}$$

Cancel the mixed derivatives of $U$. What remains says $\partial_t(Ap/T)=\partial_v(U/T^2)$. This is precisely the condition that the following differential be exact locally. The subscript M marks Massieu’s notation.

$$d\psi_{\rm M}=\frac{U}{T^2}\,dt+\frac{Ap}{T}\,dv,\qquad
\psi_{\rm M}=S-\frac UT .\tag{27.250}$$

Indeed, $d(S-U/T)=dS-dU/T+U\,dt/T^2$, which gives the stated coefficients with consistent choices of the zeros. The function gives back $U=T^2(\psi_{\rm M})_t$, $Ap=T(\psi_{\rm M})_v$ and $S=\psi_{\rm M}+T(\psi_{\rm M})_t$.

For his second choice, $t,p$, put $U'=U+Apv$. Then $dU'=T\,dS+Av\,dp$. Now $dS-dU'/T=-Av\,dp/T$, yielding

$$d\psi'_{\rm M}=\frac{U'}{T^2}\,dt-\frac{Av}{T}\,dp,\qquad
\psi'_{\rm M}=S-\frac{U'}T .\tag{27.251}$$

Thus $U'=T^2(\psi'_{\rm M})_t$ at fixed pressure and $Av=-T(\psi'_{\rm M})_p$ at fixed temperature. Gibbs writes the two functions as $-\psi/t$ and $-\zeta/t$ in his notation, with $t$ now absolute. Express all energies in common units. His translation for the kilogram becomes

$$\psi_{\rm M}=-\frac FT,\qquad
\psi'_{\rm M}=-\frac GT .\tag{27.252}$$

**Check with Massieu’s gas.** Let $k,k'$ be the constant heat capacities of the kilogram at fixed pressure and fixed volume respectively. Choose zeros $U_0=S_0=0$ at $T_0,v_0$. In the November note Massieu takes the gas to volume $v$ along an isobar, reaching $\Theta=T_0v/v_0$ by the ideal expansion law. He next brings it to $T$ at fixed $v$. Integrating the reversible heat divided by temperature on each leg gives[^275-8]

$$\begin{aligned}
S&=k\log(\Theta/T_0)+k'\log(T/\Theta)\\
 &=k'\log(T/T_0)+(k-k')\log(v/v_0).
\end{aligned}\tag{27.253}$$

The gas model has $U=k'(T-T_0)$. Subtracting $U/T$ adds $-k'+k'T_0/T$ to (27.253). Differentiate the result at fixed volume and multiply by $T^2$. This returns $k'T-k'T_0$ as required. The volume derivative multiplied by $T$ gives $Ap=(k-k')T/v$. Consequently $\psi_{\rm M}-\psi'_{\rm M}=Apv/T=k-k'$ at the same state. The difference is a constant for this gas.

Steam supplies the more delicate check. On p. 860 two successive passages begin “Pour les vapeurs surchauffées”, for superheated vapours. In the first, pressure and temperature are linked. In the second Massieu takes them as independent. Reading the first as *saturated* fits both the preceding formula for saturated vapour and the cases he worked out in November. At saturation the pressure is fixed once the temperature is given. A change of the vapour fraction changes the volume, so $p,t$ together miss a state variable. After all the liquid is gone one can heat the vapour further at the same pressure. The proposed change of word is an inference from that argument. The October printing repeats “surchauffées”.[^275-9]

### Consequence

Return to the solution. In a reversible isothermal change of a closed system delivering work $W$ and receiving heat $Q$, $U_2-U_1=Q-W$ and $Q=T(S_2-S_1)$. Subtraction gives $F_1-F_2=W$. If the only work is expansion against constant pressure, $W=p(V_2-V_1)$ and hence $G_2=G_1$.[^275-10]

For comparison with a possible spontaneous change, take a closed sample in contact with an ideal bath at $T_0>0$ and subject to a constant external pressure $p_0$. With expansion as the only work, $Q=\Delta U+p_0\Delta V$. The bath loses entropy $Q/T_0$. For endpoints at $T_0,p_0$, the second law $\Delta S_{\rm total}\ge0$ therefore gives

$$-T_0\Delta S_{\rm total}
=\Delta U+p_0\Delta V-T_0\Delta S=\Delta G\le0 .\tag{27.254}$$

A minimum of $G$ over the allowed states gives the equilibrium test. The first variation alone still needs the qualification of §27.4.

Gibbs takes a portion of solution containing $a$ parts by weight of water and $b$ of salt. If it can trade water with pure vapour and salt with pure crystal in either direction, the two equalities of potential and (27.245) give $G_{\rm solution}=a\mu_{\rm water}+b\mu_{\rm salt}$. This equals the sum of the Gibbs energies of $a$ parts of vapour and $b$ of crystal. The three phases have three different compositions. Each contributes a relation like (27.246) on the quantities they share. When does each new relation actually remove one degree of freedom?

## 27.6 New Haven, 1876. How many things can still vary?

### Situation

Suppose a solution, a crystal of the dissolved salt and water vapour coexist in a vessel. A second crystal appears. Does the experimenter now lose a choice of temperature or pressure? It depends on what kind of crystal has appeared.

In a section headed “On Coexistent Phases of Matter”, Gibbs asked for a term referring to the composition and thermodynamic state of a homogeneous body “without regard to its quantity or form”. He chose *phase*. Several crystals of the same kind in the same state count once. In his example on the next page he included *two different kinds* of salt crystal. With the solution and vapour that made four phases from two components. His other example had three phases of one substance, solid, liquid and gas. He reached the same conclusion in both cases. With all the phases remaining together in equilibrium, the experimenter could vary neither temperature nor pressure independently.[^276-1]

The setting matters. Gibbs specified plane dividing surfaces and excluded an equilibrium that depends on “passive resistances to change”. A barrier keeping a substance in one part of a vessel can prevent a transfer that would lower the energy at fixed entropy and volume. Removing such a barrier changes the conditions of the problem.


<figure id="fig27-12" class="fig gallery">
<a href="img/gibbs-phase-rule.jpg"><img src="img/gibbs-phase-rule.jpg" alt="Gibbs’s count of independent variations in coexistent phases (1876). Each phase contributes one condition on the shared quantities. The count requires independent conditions at a regular intersection." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.12.</strong> Gibbs’s count of independent variations in coexistent phases (1876). Each phase contributes one condition on the shared quantities. The count requires independent conditions at a regular intersection. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172" style="display:inline">Academy III, p. 152</a>.</figcaption>
</figure>
### Work

#### First count, using what the phases share

**Gibbs’s count with a modern independence test.** Begin with $r$ distinct bulk phases, each with the same $n$ independently variable components. Each phase has positive mass. Suppose each component can move between phases in either direction, and that temperature and pressure are free to adjust. For coexistence we have a common list of $n+2$ quantities,

$$y=(T,p,\mu_1,\ldots,\mu_n) .\tag{27.301}$$

How many of them can vary while preserving coexistence? Denote this number of intensive degrees of freedom by $D$. For phase $\alpha$ divide (27.246) by the total phase mass $M_\alpha=\sum_i m_{i\alpha}$. Write $s_\alpha=S_\alpha/M_\alpha$, $v_\alpha=V_\alpha/M_\alpha$ and $z_{i\alpha}=m_{i\alpha}/M_\alpha$. These $z_{i\alpha}$ are mass fractions. Taking $dy$ as a column gives one row per phase.[^276-2]

$$\begin{aligned}
W_\alpha\,dy&=0,\\
W_\alpha&=(s_\alpha,-v_\alpha,z_{1\alpha},\ldots,z_{n\alpha}).
\end{aligned}\tag{27.302}$$

Every term in the product has units J/kg. Each row is nonzero since the fractions sum to one. Why should this single equation exhaust the restrictions imposed by a phase?

On one smooth branch take $T,p$ and $n-1$ independent fractions as coordinates. The last fraction is one minus the sum of the rest. Mapping these $n+1$ quantities into $y$ by evaluating the potentials, suppose the derivative of the map has rank $n+1$. Then we can select $n+1$ entries of $y$ with independent derivatives. By local inversion these determine the original coordinates, and the last entry of $y$ is a smooth function of those selected. The phase therefore occupies a hypersurface in the space of shared quantities.

Its tangent space has dimension $n+1$. By (27.302) it lies in the kernel of $W_\alpha$, also of dimension $n+1$. Hence these spaces coincide. The row therefore agrees with the gradient of a local defining equation up to a nonzero factor. Stack the $r$ rows to form $W$. If they are independent at a common state, the gradients of the $r$ local equations are independent there. The implicit function theorem lets us solve for $r$ of the common quantities in terms of the rest. Thus

$$D=n+2-\operatorname{rank}W=n+2-r .\tag{27.303}$$

The rank hypothesis makes the passage from infinitesimal variations to an actual local set of solutions. We still have to check that the proposed phases can remain in equilibrium against competitors.

#### Second count, keeping each composition in view

**Independent derivation.** Start afresh with two common variables $T,p$ and the compositions of the $r$ phases. We have $2+r(n-1)$ coordinates. No chemical potential is an extra coordinate this time. Each is a function of temperature, pressure and its own phase composition. Write $\mathbf z_\alpha$ for the independent fractions. Match each phase after the first with phase 1,

$$\begin{aligned}
f_{i\alpha}&=\mu_i^\alpha(T,p,\mathbf z_\alpha)
-\mu_i^1(T,p,\mathbf z_1)=0,\\
&\quad i=1,\ldots,n,\qquad \alpha=2,\ldots,r .
\end{aligned}\tag{27.304}$$

There are $n(r-1)$ differences. Once they vanish every other pair agrees by subtraction. If their Jacobian in these coordinates has full row rank, the implicit function theorem removes precisely $n(r-1)$ independent variables. The result is again

$$D=2+r(n-1)-n(r-1)=n+2-r .\tag{27.305}$$

This calculation leaves out the amount of each phase. For example, at a given boiling temperature one can convert liquid to vapour at constant pressure. The mass fraction converted changes even though the phases have kept their original states. Fixing the total volume as well as the total mass can determine that fraction, as in §27.5.

#### Two intersections, then three

**Constructed examples in scaled variables.** Choose units $T_u,p_u,\mu_u$ for temperature, pressure and potential per mass. Then $\mu_u/T_u$ is the unit for entropy per mass and $\mu_u/p_u$ that for volume per mass. In the next examples all symbols stand for numerical values in those units. Write $\tau=T-T_*$ and $\pi=p-p_*$ about a positive reference temperature and pressure. For three pure branches $a,b,c$, take the simple linear formulas[^276-3]

$$\begin{aligned}
\mu^\alpha&=\mu_*-s_\alpha\tau+v_\alpha\pi,\\
(s_a,v_a)&=(1,1),\quad(s_b,v_b)=(2,3),\quad(s_c,v_c)=(4,4).
\end{aligned}\tag{27.306}$$

For one branch either pressure or temperature can be varied while the other is held fixed. Its potential follows, so $D=2$. For two branches subtract the row for $a$ from that for $b$. The resulting equation is $(s_b-s_a)dT-(v_b-v_a)dp=0$. Provided the volume difference is nonzero the slope is

$$\frac{dp}{dT}=\frac{s_b-s_a}{v_b-v_a}
=\frac{2-1}{3-1}=\frac12 .\tag{27.307}$$

With both branches present only one variable is free. Directly equating their potentials gives $\tau-2\pi=0$ and the same positive slope. The third phase requires $3\tau-3\pi=0$ as well. The determinant for these two equations is

$$\det\begin{pmatrix}1&-2\\3&-3\end{pmatrix}
=-3+6=3 .\tag{27.308}$$

Thus the three coexist only at $\tau=\pi=0$, and $D=0$. In the first proof the same determinant appears after subtracting row $a$ from each of the other rows and expanding along the potential column. Which half of the two-phase line survives competition with $c$? On $\pi=\tau/2$ we have $\mu^c-\mu^a=-3\tau/2$. For $\tau>0$ the third branch has lower Gibbs energy per mass, so a mixture of $a,b$ loses to $c$. For $\tau<0$ the third lies above the pair.

#### A solution whose two compositions can be calculated

**Two components, two phases.** Let $z=m_1/(m_1+m_2)$ and use the first two entropy and volume pairs of (27.306). For a test with independently adjustable compositions choose these Gibbs energies per mass,

$$\begin{aligned}
g_\alpha(T,p,z)&=\mu_*-s_\alpha\tau+v_\alpha\pi+2(z-b_\alpha)^2,\\
b_a&=\tfrac14,\qquad b_b=\tfrac34 .
\end{aligned}\tag{27.309}$$

Differentiating $G=(m_1+m_2)g$ at fixed $T,p$ requires the variation of $z$ as well as that of total mass. The identity $(m_1+m_2)z=m_1$ gives $(m_1+m_2)\,dz=(1-z)\,dm_1-z\,dm_2$. Collect the coefficients of the two mass changes,

$$\mu_1=g+(1-z)g_z,\qquad \mu_2=g-zg_z .\tag{27.310}$$

At the reference temperature and pressure both minima have height $\mu_*$. At $z_a=b_a$ and $z_b=b_b$ both slopes vanish, so all four potentials equal $\mu_*$. The horizontal line there supports both curves because the remaining terms are squares.

In (27.302) the last two columns give the minor

$$\det\begin{pmatrix}1/4&3/4\\3/4&1/4\end{pmatrix}
=-\frac12 .\tag{27.311}$$

The two rows are independent. For the second proof differentiate (27.310) in $z$. The terms $g_z$ cancel and $g_{zz}=4$, so the derivatives are $4(1-z)$ and $-4z$. Taking phase $b$ as the reference, the two potential differences $a-b$ therefore have the following Jacobian at the contact, in column order $T,p,z_a,z_b$,

$$J=\begin{pmatrix}1&-2&3&-1\\1&-2&-1&3\end{pmatrix} .\tag{27.312}$$

The last two columns have determinant $9-1=8$. We can specify both $T$ and $p$ near the contact and solve for both compositions. In fact, subtracting the two rows gives $dz_a=dz_b$, and either row then gives $dz_a=-(dT-2\,dp)/2$. Raising temperature at fixed pressure lowers both fractions in this model. Both proofs give $D=2$. The number of phases is the same as for the pair in (27.307). The extra freedom comes from a change in composition.

#### What a zero determinant leaves open

**Singular test.** An equation with vanishing gradient can still restrict the state. Suppose the difference between two trial potentials is $\tau^2+\pi^2$. At the origin the linearized equality is $0=0$. Both $\tau$ and $\pi$ appear free. Yet the sum of two real squares vanishes only at the origin. This example concerns the geometry of the matching equations. It gives no evidence for two physically distinct phases there. Likewise two copies of the very same phase would duplicate a row, in which case the equality holds everywhere on the branch. First derivatives alone cannot tell these outcomes apart.

If $r>n+2$, the rows of (27.302) cannot be independent. A negative value of $n+2-r$ rules out a regular intersection of that many independent constraints. Gibbs himself wrote cautiously, “It does not seem probable that $r$ can ever exceed $n+2$.” Even when $D=0$, isolation of a regular intersection is local. Other triples of phases can have their own triple points.[^276-4]

#### Different components in different phases

Gibbs returned on p. 153 to a restriction of his first argument. A solution can contain independently variable amounts of salt and water. A pure salt crystal cannot. Keep $n$ for the number of independent components of the whole system. If the several descriptions together call for $n+h$ potentials, he supplies $h$ additional relations among them.[^276-5]

**Why the extra variables cancel.** As an illustration suppose a compound can form from water and salt in the fixed mass fractions $q$ and $1-q$, respectively. At fixed $T,p$, forming an infinitesimal mass $d\xi$ of the compound changes $G$ by

$$\left[\mu_{\rm compound}-q\mu_{\rm water}
-(1-q)\mu_{\rm salt}\right]d\xi .\tag{27.313}$$

At equilibrium, when both signs are allowed, the bracket vanishes. This extra potential therefore brings an equation of its own. More generally represent the mass changes of each independent conversion by a row of coefficients. The change of $G$ per unit conversion is that row times the column of potentials. Independence of the $h$ rows gives $h$ independent linear conditions. Solve for $h$ potentials using an invertible minor. If the phase conditions after substitution still have rank $r$, the count is

$$D=(n+h+2)-h-r=n+2-r .\tag{27.314}$$

A component allowed only to enter a phase may supply an inequality as in §27.4. A blocked conversion gives no such equality. If a phase disappears, the count must be made for the phases left.

For Gibbs’s salt vessel take the vapour to be pure water and the crystals to be pure salt of two different kinds. This simple case needs just the two common potentials. In (27.302) the composition entries for vapour are $(1,0)$ in water, salt order. For each pure salt crystal they are $(0,1)$. The row for vapour determines $d\mu_{\rm water}$ from $dT,dp$. That for the first crystal determines $d\mu_{\rm salt}$. The rows for the solution and the second crystal now each give an equation in $dT,dp$ alone. If independent, they force $dT=dp=0$. The original three phases would have left one degree of freedom. An extra piece of the first crystal would only have repeated an equation.

### Consequence

The rank calculation still leaves open whether another phase could lower the energy. Gibbs gives a test on p. 157. Take the common intensive values $T_*,p_*,\mu_i^*$ and form, for any candidate homogeneous portion,[^276-6]

$$U-T_* S+p_* V-\sum_i\mu_i^* m_i .\tag{27.315}$$

For an existing phase the expression vanishes by (27.241). Suppose it is nonnegative for every candidate. Add the inequalities for all portions of any trial assemblage at the same total entropy, volume and component masses as the original. The linear terms have exactly the original totals. Therefore the trial energy cannot be lower. Other zeroes can give a competing assemblage only if its portions also satisfy the balances. This is the supporting plane of §27.2 with a slope for each independently transferable substance.

Now let the resistance to change be a solid partition. Imagine two different ideal gases, each with a volume of its own, already at equal temperature and pressure. Pull out the partition. The two readings can stay the same while the volume available to each gas changes. How much does that change of constraint add to the entropy?

## 27.7 New Haven, 1876. The partition comes out

### Situation

The phase rule counted the variables that can change while several phases stay in equilibrium. Gibbs considered another kind of change in the first part of the *Equilibrium*. Someone removes a partition between two ideal gases. The temperatures and pressures on either side were equal. After the removal there is still one temperature and one pressure, but each separately distinguishable constituent can occupy the entire vessel. If the gases were of the same kind, the same act of pulling out a partition would leave one homogeneous gas at the same density. Gibbs put both operations on facing sides of his argument about entropy.[^277-1]

The calculation belongs to a part published in June 1876 according to Gibbs’s later letter. The April 1876 date printed on the leaf containing his equation (278) concerns the printing of that folio. His subsequent comparison starts from the entropy already given on that leaf, so the starting formula can be checked in the same journal printing.[^277-2]

### Work

#### One formula used twice

**Exact within the ideal model.** Gibbs writes the entropy of a mixture of ideal gases as the sum of contributions at a common absolute temperature and common accessible volume. With his $m_i$ for the masses, $a_i$ for the specific gas constants, $c_i$ for constant specific heats at fixed volume in J/(kg K) and $H_i$ for integration constants, the equation on p. 217 is

$$\eta=\sum_i m_i\left[H_i+c_i\log t+a_i\log(v/m_i)\right].\tag{27.361}$$

For a pure portion at fixed mass in the ideal model, $dU_i=m_ic_i\,dt$ and $p_i=m_ia_it/v$. Thus $t\,dS_i=dU_i+p_i\,dv$ gives $dS_i=m_i(c_i\,dt/t+a_i\,dv/v)$. Integration from a fixed reference temperature and specific volume gives the constituent expression. The reference logarithms are absorbed into $H_i$. The mixture model adds those constituent entropies evaluated at the same $t$ and at the full volume $v$ accessible to each species.

Here $t$ is absolute and $v$ is the historical volume of the gas or mixture. The logarithms of dimensional quantities in the historical form take the values in his original reference units. Ratios between two states taken in those same units are dimensionless. Fit the constants to each distinct constituent. Before mixing, the formula applies separately in each portion of volume $v_i>0$. After mixing in a rigid vessel, each constituent uses $V=\sum_i v_i$. For the initial and final equilibrium states at common unchanged $T$, subtract the initial sum from the final sum. Terms with $H_i$ and $\log T$ cancel at the same masses and temperature. The remaining difference is

$$\Delta S=\sum_i m_i a_i\log\frac{V/m_i}{v_i/m_i}
=\sum_i m_i a_i\log\frac{V}{v_i}.\tag{27.362}$$

An ideal gas at the initial pressure $p$ and temperature $T$ satisfies $pv_i=m_i a_i T$. The mixture’s equilibrium pressure in the same model is $T\sum_i m_i a_i/V$, equal to the initial common pressure. This is a comparison of equilibrated endpoints. The statement imposes no uniform pressure on the transient flow after the partition moves.

The same-temperature ideal-gas assumption permits the compared end states for an isolated rigid vessel. The model has energy additive in the components with each term depending only on that component’s amount and temperature. Thus the final common equilibrium temperature is the initial one if the sum of heat capacities is positive, and energy conservation then fixes it uniquely among the temperatures considered. To see the volume independence for a pure ideal gas, the relation in §27.1 gives $(\partial S/\partial V)_T=(\partial p/\partial T)_V$. Insert this into $dU=T\,dS-p\,dV$ at fixed temperature and amount. With $pV=nRT$ the volume derivative is $TnR/V-p=0$. Additivity in the mixture is part of the ideal model.[^277-3]

<figure id="fig27-13" class="fig gallery">
<a href="img/gibbs-mixing.jpg"><img src="img/gibbs-mixing.jpg" alt="Gibbs’s calculation for different gases initially occupying equal volumes (1876). The result at the foot of the page is proportional to the logarithm of two." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.13.</strong> Gibbs’s calculation for different gases initially occupying equal volumes (1876). The result at the foot of the page is proportional to the logarithm of two. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247" style="display:inline">Academy III, p. 227</a>.</figcaption>
</figure>

#### Which fraction belongs inside the logarithm?

For distinct species the modern notation writes $m_i a_i=n_iR$. The initial gas law at fixed $T,p$ gives $v_i/V=n_i/\sum_j n_j=x_i$. In Gibbs’s original counting form let $r_i$ denote the number of molecules in portion $i$ and $M=\sum_i r_i$. Then the same fraction is $r_i/M$. Gibbs uses his constant $C$ such that $m_i a_i=r_i/C$. Substitute into (27.362), and expand the logarithm of $M/r_i$ to recover his expression (298).

$$\Delta S=\frac1C\left(M\log M-\sum_i r_i\log r_i\right)
=-R\sum_i n_i\log x_i .\tag{27.363}$$

When there are two equal volumes initially, each of the two factors inside the first volume-ratio logarithms is 2. The result is $(pV/T)\log 2$, which is Gibbs’s (297) with $p,V,T$ the common pressure, total volume and absolute temperature. With one mole and two moles, initially in volumes in the ratio 1:2, the final partial pressures are $p/3$ and $2p/3$. The entropy change in units of $R$ is

$$\frac{\Delta S}{R(1\,\mathrm{mol})}=\log 3+2\log(3/2)=\log(27/4)\simeq1.90954 .\tag{27.364}$$

Every positive constituent with $x_i<1$ adds a positive term. As a constituent amount tends to zero at fixed total amount, its own contribution tends to zero. For $x=e^{-y}$ the product $-x\log x$ is $ye^{-y}$, bounded by $2/y$ for positive $y$ by $e^y\ge y^2/2$. This proves the limit as $y\to\infty$ without assigning a value to $\log 0$.

#### Two ways to specify what was divided

**Modern reversible comparison.** Imagine a separate movable boundary permeable to each of the other species and impermeable to the chosen one. The chosen ideal component then expands isothermally against its own pressure. If the expansion is quasistatic and its internal energy stays fixed, the reversible heat received is its work delivered, $\int_{v_i}^V(n_iRT/v)\,dv$. Dividing by $T$ gives the entropy term $n_iR\log(V/v_i)$. This hypothetical comparison between endpoint states uses the ability to distinguish components by their physical response to a selective partition. Gibbs obtains the number directly by subtracting the two uses of his entropy equation. The actual diffusion experiment with no external work does not perform the work of the constructed reversible comparison.[^277-4]

With the same ideal gas on both sides there is only one component. At equal pressure and temperature the specific volumes agree, so $v_1/m_1=v_2/m_2=V/(m_1+m_2)$. Use the expression in (27.361) once for the final mass $m_1+m_2$, and once for each of the two initial portions with the same $H,c,a$. They have the same logarithmic argument and temperature. Their two contributions add to the final value. The entropy change from removing the partition is precisely zero in this case. Assigning a new measurable variable for the origin of every particle would impose a further physical distinction and change what has to be restored to reverse the operation. Gibbs describes the significance of such distinctions in the printed discussion on pp. 228–229.[^277-5]

### Consequence

The entropy calculation let Gibbs decide which states count as different for equilibrium. It also made a number available for reversible work at a specified temperature. To restore the two distinct portions by the reversible comparison, the work to be supplied is $T\Delta S$ under the same ideal isothermal model. That relation had a second use. A device that supplies reversible electrical work can reveal the change in a thermodynamic function, and the variation of its voltage with temperature can reveal the part of the energy that was exchanged as heat. Gibbs’s later equations and Helmholtz’s measurements put that possibility to a test.

## 27.8 Berlin, 2 February 1882, and Leipzig, 1892. Work from a cell and a book through the post

### Situation

Gibbs had already put an electrically reversible cell in the later part of the *Equilibrium*. In his ideal apparatus, reversing the current reverses the changes in the cell. He asks what remains to be accounted for when that apparatus delivers work at fixed temperature. An imagined battery involving hydrogen and nitrogen brings him back to gases whose accessible volumes change. According to the ideal-gas model their energy can be independent of their separate volumes at fixed temperature, even while the work to separate them is finite. The heat term in a reversible calculation can therefore survive when the temperature is held fixed.[^278-1]

On Thursday 2 February 1882 Hermann von Helmholtz read his paper on the thermodynamics of chemical processes to the Berlin Academy. He set out to relate the electrical work of a cell to the heat released and the variation of its electromotive force. The distinction he calls “die freie und die gebundene Energie”, free and bound energy, made it possible to compare the output of a cell at the same temperature before and after a change. His account refers back to his own 1877 communication. Gibbs's work and Helmholtz’s can be compared through their equations. The Berlin paper does not settle whether Helmholtz knew Gibbs’s result.[^278-2]

### Work

#### What the source of work must supply

**Exact for reversible changes under stated constraints.** Let $dq$ be positive charge delivered in the direction in which the cell does positive electrical work $E\,dq$, with $E$ the electromotive force. Let $\delta W_G$ and $\delta W_P$ be gravitational and pressure work done on the cell. Gibbs’s balance in modern notation is

$$dU=T\,dS-E\,dq+\delta W_G+\delta W_P .\tag{27.421}$$

The heat received equals $T\,dS$ for this reversible comparison. If gravity does no work and the external pressure $p$ is fixed and uniform, $\delta W_P=-p\,dV$. At constant temperature, differentiating $G=U-TS+pV$ cancels both $T\,dS$ and $-p\,dV$. For a rigid enclosure the latter term is zero already and $F=U-TS$ is the appropriate function. Thus

$$\begin{aligned}
E\,dq&=-dG &&(T,p\text{ fixed}),\\
E\,dq&=-dF &&(T,V\text{ fixed}).
\end{aligned}\tag{27.422}$$

<figure id="fig27-14" class="fig gallery">
<a href="img/gibbs-electrical.jpg"><img src="img/gibbs-electrical.jpg" alt="Gibbs’s electrical comparison (1878). In (697) the pressure work appears separately. At constant temperature and pressure, with gravity neglected, (699) uses the derivative of ζ, which includes the pressure–volume term." width="920" height="1585"></a>
<figcaption><strong>Fig. 27.14.</strong> Gibbs’s electrical comparison (1878). In (697) the pressure work appears separately. At constant temperature and pressure, with gravity neglected, (699) uses the derivative of ζ, which includes the pressure–volume term. <a href="https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=540" style="display:inline">Academy III, p. 520</a>.</figcaption>
</figure>

These are the constraints behind Gibbs’s equations (697) and (699). From the first law the actual electrical work is the heat supplied plus the non-electrical work supplied, less the increase in energy. If heat is exchanged with a single bath at $T$, the entropy of the cell increases by at least the heat it receives divided by $T$. At the same fixed-temperature endpoints and mechanical constraints, $Q\le T\Delta S$ therefore makes actual electrical work at most $-\Delta G$ or $-\Delta F$ respectively. An inequality about the work increment need not be divided by a charge of unknown sign.[^278-1]

Helmholtz’s general argument covers several independently controlled parameters. Label them $x_a$, and write $P_a\,dx_a$ for work delivered, so the reversible first law in common energy units is $dU=T\,dS-\sum_a P_a\,dx_a$. He uses a heat-equivalent factor when entropy is in heat units. Expressing all terms in energy units gives, for his free energy,

$$dF=-S\,dT-\sum_a P_a\,dx_a,\qquad
U=F-T\left(\frac{\partial F}{\partial T}\right)_{\{x_a\}}.\tag{27.423}$$

The first relation follows by differentiating $F=U-TS$ and substituting for $dU$. Its temperature derivative at fixed parameters is $-S$. Substitute that derivative in $U=F+TS$ for the second relation. Differentiating the second again at fixed parameters gives $C_x=(\partial U/\partial T)_{\{x_a\}}=-T F_{TT}$. The comparison assumes that changing temperature at fixed parameters entails no other work. Helmholtz’s later printed addition makes that restriction explicit. At positive temperature a positive heat capacity therefore implies negative curvature of $F$ in temperature for the stipulated variables. The signs of its curvatures in the work coordinates remain to be determined by a different test.[^278-3]

#### What the temperature slope tells the experimenter

For a reversible cell at fixed other parameters take charge $q$ as the work coordinate and write $dF=-S\,dT-E\,dq$. The derivatives $F_T=-S$ and $F_q=-E$ on a smooth branch have equal mixed partials. It follows that $(\partial S/\partial q)_T=(\partial E/\partial T)_q$. Hence at a fixed temperature the reversible heat received per increment of charge is $T(\partial E/\partial T)_q$. The same sign follows by equating the coefficients after writing $dU=T\,dS-E\,dq$. If temperature is fixed then $(\partial U/\partial q)_T=T(\partial E/\partial T)_q-E$. In particular the heat received divided by the work delivered, for positive current and $E>0$, is

$$\frac{\delta Q_{\rm rev}}{E\,dq}=\frac{T}{E}\left(\frac{\partial E}{\partial T}\right)_q .\tag{27.424}$$

At a negative temperature slope the cell releases heat. The positive ratio of heat released to work delivered is the negative of (27.424). The measured comparison estimates $(\partial E/\partial T)_q/E$ by $\Delta E/(E\Delta T)$ for a modest change of temperature and the same chemical state. A reversible measurement requires current small enough that dissipative heating is negligible in the comparison. Gibbs’s constant-pressure version uses $G$ in place of $F$ and holds the pressure fixed while the temperature derivative is taken.[^278-4]

**Measured finding and conditional precision.** Helmholtz attributes to Latimer Clark a decrease in electromotive force of 0.06 percent per degree. In his own comparison he reports 0.08 percent with powdered zinc salt, and 0.03 percent for a more dilute preparation. These are different preparations. A single averaged slope would blend changes in preparation with variation between observations. Helmholtz lists a heat-release-to-work ratio of $1:4.2$ in the more concentrated case. With the temperature of 298 K supplied by Planck’s 1902 editorial note, taking the magnitude of the negative slope gives

$$298\left(\frac{0.08}{100}\right)=0.2384=\frac{1}{4.194630\ldots}\simeq\frac1{4.2}.\tag{27.425}$$

The printed temperature derivative is negative. The comparison $1:4.2$ uses the magnitude of the heat released per unit of electrical work. The 25 °C substitution belongs to Planck’s note, with the historical zero at 273 K. The first print does not specify the temperature of an individual observation. If 0.08 percent per degree was rounded to the nearest hundredth of a percentage point, the rounding half-step is 0.005 percentage point per degree. Holding 298 fixed gives the interval from $298(0.075/100)=0.2235$ to $298(0.085/100)=0.2533$ for the modulus of the ratio. Individual voltages, repeat readings and the calibration of the thermometer are absent from the paper’s comparison. The interval measures only the effect of rounding the one input.[^278-5]


<figure id="fig27-15" class="fig gallery">
<a href="img/helmholtz-cell-data-1882.jpg"><img src="img/helmholtz-cell-data-1882.jpg" alt="Helmholtz’s Berlin paper, read on 2 February 1882. The lower paragraph compares Clark’s value with the results for two zinc salt preparations. The ratio 1 to 4.2 gives the heat released relative to the electrical work for the concentrated case." width="1400" height="2143"></a>
<figcaption><strong>Fig. 27.15.</strong> Helmholtz’s Berlin paper, read on 2 February 1882. The lower paragraph compares Clark’s value with the results for two zinc salt preparations. The ratio 1 to 4.2 gives the heat released relative to the electrical work for the concentrated case. <a href="https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&amp;pn=41" style="display:inline">Berlin Academy Sitzungsberichte, p. 26</a>.</figcaption>
</figure>
### Consequence

Gibbs’s papers were hard to obtain in the original journal. On 26 April 1887 Wilhelm Ostwald wrote to invite a contribution to the journal he had started with van ’t Hoff that year. He also offered to arrange for translation and a publisher. In October 1888 Gibbs told him that his spare copies of the equilibrium paper had run out. Ostwald wrote back that he had sent the six dollars to order the Academy volume and sought permission for the translation. On 31 March 1889 Ostwald told Gibbs he had taken the liberty “to translate your letter mailed to Prof. Lodge” and publish it in his journal. The letter concerned the relationship between chemical and electrical energy. By August 1891 he was sending proofs. “I have corrected such typographical errors as I have noticed”, Gibbs wrote from Goshen on 16 August. He also spotted a missing verb and asked for variables to be set in italics. Ostwald wrote back, “Today I received sheets 2-4 with your corrections.” He later requested the original dates. That request elicited the letter in which Gibbs set out the chronology of manuscript circulation, printer’s folios and collected publication.[^278-6]

The German edition appeared in 1892 with Gibbs’s participation named in its bibliographic record. The *Nature* notice of 14 July described the original papers as difficult to obtain and recognized the translation as a way to get them read. The evidence for the edition is distinct from the later collection of Gibbs’s papers. Maxwell had put the surface in his 1875 textbook, and Bumstead later recorded his sending Gibbs a cast. The corrected proofs document a second route to readers who could now follow the arguments in German. Gibbs remained at Yale and died in New Haven on 28 April 1903.[^278-7]

The voltage calculation attached numbers to a reversible work comparison between equilibrated states. Gibbs’s entropy criterion gave a direction for allowable changes when the system was left alone. To ask how that direction can follow from the mechanics of the particles, the next chapter returns to William Thomson’s reversal argument of 1874, before the first part of Gibbs’s *Equilibrium* was issued.

## Symbols used in individual sections

| Section | Symbols | Meaning |
|---|---|---|
| 27.1 | $X,Y,A,W,H,Q,a,g,h,t,\gamma,\theta,\phi,\epsilon$ | Diagram coordinates and area, work and heat, per-mass potentials, Gibbs’s temperature and energy, area factor and Maxwell’s temperature and thermodynamic function. |
| 27.2 | $x,c,H,q,a,i,f$ | Mass fraction, plane intercept, Hessian, quartic residual, specific Helmholtz energy, phase index and finite-mixture energy infimum. |
| 27.3 | $x,y,z,a,b,c,C,L,P,d,g$ | Scaled coordinates and labels in the contact constructions. $C$ labels the critical point, $L$ the liquid, $P$ pressure lines, $d$ the ray direction and $g$ the plane intercept. |
| 27.4 | $x,X,A,B,C,M,i,q,Q,W,\sigma$ | Admissible coordinates, labels of the two portions, heat capacity, molar mass, component index, energy transferred, heat and work, and entropy variable of integration. |
| 27.5 | $J,A,B,C,c,h,p,t,v,M,W,X,\lambda,a,b,k$ | Historical coefficients and heat-unit factors, Massieu’s and Gibbs’s variables, molar mass, total work done by the sample, extensive vector, scale factor, and the functions distinguished in the text. |
| 27.6 | $a,b,c,f,g,h,x,y,z,D,J,M,W,i,q,\alpha,\tau,\pi,\xi$ | Phase parameters, matching equations, local coordinates, dimension, derivative matrix, total mass, constraint row, component and phase indices, mass fraction of water in the compound, temperature and pressure offsets, and mass of compound formed. |
| 27.7 | $H,a,c,C,r,M,t,v,i,y$ | Constituent integration constant, specific gas constant and constant specific heat at fixed volume, historical particle-count proportionality, counts and state coordinates, component index, and exponential argument in the limiting calculation. |
| 27.8 | $q,x_a,P_a,C_x,W_G,W_P$ | Charge delivered, work parameters, generalized forces, heat capacity under fixed parameters and work delivered to the cell by gravity and pressure. |

The symbols $d$, $\delta$ and $\Delta$ mark differentials, virtual variations or path increments, and finite changes as specified in the text.

## Not found

- The exact day on which Gibbs’s private 1873 copies were distributed and the day on which each bound Academy part was released remain unestablished. The author’s later account distinguishes the circulation of sheets from the issue of the parts.
- The date Maxwell sent a cast to Gibbs and the date of receipt remain unresolved. The dated letters about making and examining models, the published plate and the later evidence of sending establish different acts.
- The correction history of individual symbols between Gibbs’s 1876 first print and the 1906 edition remains unresolved. No first-print erratum was found for Massieu’s conflicting descriptions on p. 860, or for the two Gibbs readings discussed in §27.5.
- The original voltage series and instrument calibrations for Helmholtz’s comparison, and the original title leaf of the 1892 German translation, were unavailable.

## Problems

1. A reversible Carnot cell between 300 and 310 K spans an entropy difference of 2 J/K. Find the two signed isothermal heat transfers, the net work and how the net work changes if the temperature interval is halved with the colder temperature fixed.
2. In (27.66), find the mixture’s lowest energy at $(s,v)=(13/4,5/2)$ and calculate the difference between the homogeneous energy and the energy of that mixture.
3. In a three-contact model with translated, scaled coordinates and projected contact points $(0,0),(2,0),(0,4)$, calculate the fractions needed at $(1/2,1)$. Would $(2,2)$ be accessible from the same three contacts?
4. Two parts can exchange heat freely and have temperatures 300 K and 320 K. What are the first-order entropy and energy changes associated with a positive energy transfer of 10 J into the colder part? Which equilibrium criterion does this variation violate if the parts are claimed to be in equilibrium?
5. For a one-component ideal gas at fixed amount, Euler and Gibbs–Duhem give $d\mu=-s_m\,dT+v_m\,dp$, with $s_m$ and $v_m$ molar. At fixed $T$ integrate from $p_1$ to $p_2$. State the required regularity and positive pressure conditions.
6. With two independent components and three coexisting phases, compute the regular local dimension. If two constraint derivatives become proportional, is the regular count justified? Explain what the linearized count does and what can still be decided only from the full equations.
7. Put two distinguishable ideal gases at a common temperature and pressure in volumes of ratio 3:1. Take 3 mol and 1 mol. Calculate the entropy change, the final partial pressure fractions and what the entropy change would be with the same gas in both parts.
8. At 300 K the temperature slope of the electromotive force is $-0.05$ percent per kelvin in a reversible cell. Find the signed heat into the cell per joule of work delivered. If the slope’s displayed last digit was rounded to the nearest 0.01 percentage point, give the corresponding interval for the magnitude of that ratio at fixed temperature.

## Solutions

1. The hot step receives $310\times2=620$ J and the cold step receives $-300\times2=-600$ J. The two adiabatic steps exchange no heat. Net work is 20 J. With a 5 K interval it is 10 J by (27.2).
2. The target point is one quarter of the first contact and three quarters of the second. The plane gives $20(13/4)-10(5/2)+7=47$. The entropy residual vanishes and the homogeneous energy lies above the plane by $(5/2-1)^2(5/2-3)^2=9/16$.
3. Coordinate matching gives fractions $1/4$ at the second contact and $1/4$ at the third, leaving $1/2$ at the first. For $(2,2)$ the second and third fractions would be 1 and $1/2$, forcing a negative first fraction. It lies outside the contact triangle.
4. The first-order entropy change at fixed total energy is $10(1/300-1/320)=1/480$ J/K, with zero total energy change. The positive sign violates the stationary maximum-entropy condition. For an energy comparison at fixed total entropy, that same added entropy of $10/300$ in the colder part requires removing energy $320(10/300)$ from the hotter part. The total energy then falls by $2/3$ J to first order.
5. The ideal-gas volume is $v_m=RT/p$, so $\mu(T,p_2)-\mu(T,p_1)=RT\log(p_2/p_1)$. Both pressures must be positive on the same smooth, homogeneous ideal-gas branch. The result compares the same chemical component reference.
6. With three independent constraints on four intensives the dimension is one. If the rows become dependent the dimension of the linearized nullspace increases. Without the local constant-rank assumptions that dimension need not be the dimension of actual nearby coexistence states, since nonlinear terms can constrain the solution set.
7. The partial pressure fractions are $3/4$ and $1/4$. Equation (27.363) gives $R(1\,\mathrm{mol})[3\log(4/3)+\log4]=R(1\,\mathrm{mol})\log(256/27)\simeq 2.24934\,R(1\,\mathrm{mol})$. With one gas the specific volumes and temperatures are already equal, so the entropy change is zero in that model.
8. The signed ratio in (27.424) is $300(-0.05/100)=-0.15$. The cell releases 0.15 J of heat for every joule of electrical work. Magnitudes of the printed slope between 0.045 and 0.055 percent per kelvin give a rounding interval of $[0.135,0.165]$ at 300 K.

[^270-1]: Type R/H. H. A. Bumstead, biographical sketch in Gibbs, *The Scientific Papers*, vol. I (1906), [p. xiv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=16), and the [Yale finding aid for Gibbs’s papers](https://ead-pdfs.library.yale.edu/584.pdf#page=4). The life and correspondence evidence is given with the particular episodes.

[^270-2]: Type D. Gibbs, *Transactions of the Connecticut Academy* II (1873), [pp. 382–386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408), and III, [p. 108](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128), [pp. 141–143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=161), [pp. 152–153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172). Original page images. The results in the table use this book’s notation and are proved in the episodes indicated.

[^271-1]: Type R/H. H. A. Bumstead, biographical sketch in Gibbs, *Scientific Papers*, vol. I (1906), [p. xiv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=16), image. For the dated Yale record see the [finding aid](https://ead-pdfs.library.yale.edu/584.pdf#page=4). Type D. Gibbs, *Transactions* II, [p. 309](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=335), original heading and opening quantities.

[^271-2]: Type D. Maxwell, *Theory of Heat*, 1871 first edition, pp. 163–167, [Commons scan](https://commons.wikimedia.org/wiki/File:J._Clerk_Maxwell._Theory_of_Heat_(1871).pdf), PDF pp. 176–180. Gibbs, *Transactions* II, [p. 315](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=341) and [p. 339](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=365) for the folios. Type D letter with R publication recollection. [Gibbs to Ostwald, 11 December 1891](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46), letter 105, p. 124 in the modern printed transcription.

[^271-3]: Type D. Gibbs, [pp. 309–310](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=335), signs and equations (a)–(c), (1)–(4). See p. 310 footnote for entropy names and chosen quantities. Our state-function notation and its conditions follow chapter 18.

[^271-4]: Type D. Maxwell, *Theory of Heat*, 1871, pp. 163–165, especially Fig. 24 and the normalized increments on p. 165. Equation (27.2) gives the work in modern notation.

[^271-5]: Type D. Gibbs, [pp. 314–315](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=340), especially equations (7)–(10), images. Equations (27.3)–(27.4) reconstruct the diagram-area calculation. The numerical change of axis is constructed here.

[^271-6]: Type D. Maxwell, 1871 first edition p. 167, footnote with calculus formulas. Equations (27.5)–(27.6) derive them from modern thermodynamic potentials.

[^271-7]: Type D. Maxwell, 1871 first edition p. 186 and Gibbs, *Transactions* II, [pp. 402–403](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=428), historical terminology comparison in the latter’s footnote. The first paper’s statement on Clausius, Tait and Rankine is on p. 310.

[^272-1]: Type D. Gibbs, “A Method of Geometrical Representation of the Thermodynamic Properties of Substances by Means of Surfaces”, *Transactions* II (1873), [pp. 382–383](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408), images. The footnote names J. Thomson’s alternative axes. On p. 383 Gibbs increases the energy upward, volume rightward and entropy forward.

[^272-2]: Type D. Gibbs, [p. 386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=412), image, main text and footnote. The footnote cites Andrews, *Phil. Trans.* 159 p. 575, and states the three equalities. Equations (27.61)–(27.63) reconstruct them by variations of mass, entropy and volume.

[^272-3]: Type D. Gibbs, [p. 392](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=418), image. His distinction on this page concerns stability with regard to continuous or discontinuous changes. Equations (27.64)–(27.65) and the supporting-plane proof are this book’s derivations.

[^272-4]: Not a claim about the past. Equations (27.66)–(27.67) describe a constructed energy, not a table of measured quantities. The pressure integral uses the argument of §26.7 in a model where the lowest energy and both contact points can be verified exactly.

[^272-5]: Type D. Gibbs, [pp. 394–395](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=420), images. Fig. 2 projects the three-phase plane. P. 395 gives the merging points of contact and bears a December 1873 folio date.

[^273-1]: Type D through a period edition. Maxwell to Andrews, dated November 1874 by the editors Tait and Crum Brown in *Scientific Papers of the Late Thomas Andrews* (1889), Memoir [pp. liv–lv](https://archive.org/details/cu31924012212019/page/n63/mode/1up), with the clay and heat-data passages on [p. lv](https://archive.org/details/cu31924012212019/page/n64/mode/1up). The letter names no author for this clay surface and supplies no exact day or dispatch.

[^273-2]: Type D. J. Clerk Maxwell, “On the Dynamical Evidence of the Molecular Constitution of Bodies,” lecture given 18 February 1875 and printed in [*Nature* 11 (1875), pp. 357–359](https://archive.org/details/paper-doi-10_1038_011357a0), with credit on p. 359. Maxwell, *Theory of Heat*, fourth ed. (1875), [p. 195](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=212), explicitly cites Gibbs and gives the three plotting directions.

[^273-3]: Type D. Maxwell, *Theory of Heat*, fourth ed., [pp. 206–208](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=223), with the legend, [Fig. 26d](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=224) and the explanation of the triangle and dissipated-energy surface. The transformation to $z$ is modern notation.

[^273-4]: Type D. Maxwell, *Theory of Heat*, fourth ed., [pp. 197–198](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=214), describes the two sunlight directions and contours. The tangent-vector calculation uses the orientation specified on p. 195.

[^273-5]: Type D. Gibbs, *Transactions of the Connecticut Academy* II (1873), [Fig. 2, p. 394](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=420), horizontal projection. Maxwell, *Theory of Heat*, fourth ed., [p. 208](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=225), reads the edges and triangle on the model. Equations (27.123)–(27.124) express the bulk geometry in modern notation.

[^273-6]: Not a claim about the past. The third contact and the residual product of squared distances were chosen for calculation. §27.2 gives a distinct polynomial with two contacts.

[^273-7]: Type D and modern inference. Gibbs, *Transactions* II, [pp. 394–395](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=420), discusses the convergence of the contacts at a critical state. Maxwell labels the point in [Fig. 26d and its legend](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=223).

[^273-8]: Type H for the dating and custody of the drawings in the [plate register of P. M. Harman, ed., *Scientific Letters and Papers of James Clerk Maxwell*, III](https://assets.cambridge.org/97805212/56278/frontmatter/9780521256278_frontmatter.pdf#page=22), plates IV and V, letters 564 and 567. The dated manuscript drawings are registered, while the full July letters were not inspected. Maxwell gives the grazing-light directions in the [1875 fourth edition, pp. 197–198](https://archive.org/download/theory-of-heat/Theory_of_Heat.pdf#page=214). The [National Museums Scotland account](https://www.nms.ac.uk/discover-catalogue/uncovering-the-history-of-a-thermodynamic-model-by-james-clerk-maxwell) separately describes tracing the cast with sunlight.

[^273-9]: Type D letter through a period edition and Type R/H biography. Lewis Campbell and William Garnett, *The Life of James Clerk Maxwell* (1882), [pp. 396–397](https://archive.org/download/lifeofjamesclerk00camprich/lifeofjamesclerk00camprich.pdf#page=430), Christmas 1876 letter. The biographers' Cavendish account is on [p. 575](https://archive.org/download/lifeofjamesclerk00camprich/lifeofjamesclerk00camprich.pdf#page=617).

[^273-10]: Type R/H. H. A. Bumstead, biographical sketch in Gibbs, *The Scientific Papers*, I (1906), [p. xvi](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=18). W. B. Boynton reports hearing of a Yale cast and personally seeing the Clark cast in [*Nature* 61 (1900), p. 414](https://archive.org/details/paper-doi-10_1038_061414a0/page/n0/mode/1up). The [Peabody Museum's curator account](https://peabodyhsi.wordpress.com/2020/07/15/3d-scanning-the-famous-maxwell-gibbs-thermodynamic-model/) distinguishes the Yale Physics cast from HST.290012, the Beach replica. No dispatch or receipt document was found.

[^274-1]: Type D. Gibbs, *Transactions of the Connecticut Academy* III, [pp. 108–109](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128), has the epigraph from Clausius on p. 108, equations (1) and (2) on p. 109. The first print has folio signatures including [p. 113](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=133) and [p. 241](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=261).

[^274-2]: Type D later recollection, accessed through the edited transcription. Gibbs to Ostwald, New Haven, 11 December 1891, letter 105 in C. E. Moore, A. von Smolinski and B. Jaselskis, “The Ostwald–Gibbs Correspondence,” [*Bulletin for History of Chemistry* 27 (2002), p. 124](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46). Gibbs specifies June 1876 for the first part and July 1878 for the rest, dates on closure of folios, and advance circulation with a reference to the May 1876 meeting.

[^274-3]: Type D with modern derivation. Gibbs, Academy III, [pp. 109–110](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=129), sets out both criteria, argues their equivalence by thermal adjustment, and specifies first-order and full changes separately. Equation (27.182) makes the monotone branch and its domain explicit.

[^274-4]: Type D. Gibbs, Academy III, [pp. 116–119](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=136), including equation (12), the independent differentials on p. 117, mass and chemical equivalents on p. 118 and his name for the derivative on p. 119. Molar conversion and the example of elemental conservation are modern.

[^274-5]: Type D with modern reduction to two portions. Gibbs, Academy III, [pp. 118–119](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=138), equation (15) subject to (16)–(18), leading to (19)–(21) for exchanges in either direction.

[^274-6]: Type D. Gibbs introduces the possible component in [Academy III, p. 117](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=137), and gives the one-sided potential test in equation (22) on [p. 120](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=140).

[^274-7]: Not a claim about the past. The potentials, transfer increments, temperature and heat capacities are chosen values for the first- and second-order calculations.

[^274-8]: Type D with modern curvature test. Gibbs, Academy III, [pp. 109–110](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=129), distinguishes first-order variations from the full changes determining stability, and discusses restrictions on permissible changes.

[^275-1]: Type D. F. Massieu, “Sur les fonctions caractéristiques des divers fluides”, *Comptes rendus* 69 (1869), [pp. 858–862](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=864), quotation p. 859, equations (5) and (8) on pp. 859–860. “Addition au précédent Mémoire sur les fonctions caractéristiques”, [pp. 1057–1061](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1063), heading p. 1057. The dates are those of the sessions on [p. 841](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=847) and [p. 1037](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1043).

[^275-2]: Type D. Gibbs, *Transactions of the Connecticut Academy* III, [p. 142, footnote](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162), for his explicit credit and comparison of functions. The salt example is on [p. 147](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=167).

[^275-3]: Type D. Gibbs, [pp. 141–143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=161), proportionality, differential (86) and integration in (93)–(96). Equation (27.241) gives the same result by differentiation.

[^275-4]: Type D. Gibbs, [pp. 142–143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162), (87)–(92) and (99)–(103). The names of the energy functions, the description as Legendre transformations and the local inversion test use modern terminology.

[^275-5]: Type D. Original [p. 142, (88)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=162), compared with *The Scientific Papers of J. Willard Gibbs*, vol. I (1906), [p. 87, (88)](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=117), page images.

[^275-6]: Type D. Original [p. 143, (97)–(98)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163), compared with the 1906 [p. 88](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=118). Neither (88) nor (98) occurs in the errata on [p. 248](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=268). Type H for the editorial account in the 1906 [preface, p. vi](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=10), which covers corrections in Gibbs’s own copies as well as obvious misprints.

[^275-7]: Type D. Massieu, [pp. 858–860](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=864), (1)–(8), and [pp. 1058–1060](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1064). The denominator in the middle member of (7) on p. 859 looks like $T$ alone. The derivative on the right and the explicit $dt$ on p. 1058 identify the operation. The prime on the second function distinguishes it from the first.

[^275-8]: Type D. Massieu, [p. 1059](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1065), first example. Here the reference constants are retained and logarithms are taken of ratios.

[^275-9]: Type D. Massieu, [p. 860](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=866), successive paragraphs after the saturated-vapour formula. Compare the two cases on [pp. 1059–1060](https://archive.org/download/comptesrendusheb69acad/comptesrendusheb69acad.pdf#page=1065). No authorial correction of this word has been located.

[^275-10]: Type D. Gibbs, [pp. 145–147](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=165), reversible work (106)–(110), the tests (111) and (117), and the example of salt, solution and vapour. The reservoir calculation in (27.254) is a modern check.

[^276-1]: Type D. Gibbs, “On the Equilibrium of Heterogeneous Substances”, *Transactions of the Connecticut Academy* III, [pp. 152–153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172), images. Definition, conditions and count on p. 152, both examples on p. 153. The January 1876 date at the foot of p. 153 is a printing date.

[^276-2]: Type D. Gibbs, [p. 152](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172), applies [p. 143, (97)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=163) once per phase. The tangent spaces and the independent proof in composition variables give modern conditions for his subtraction.

[^276-3]: Not a claim about the past. Equations (27.306)–(27.312) use constructed functions to test the ranks in both derivations. The linear branches specify slopes only. They provide no estimates of heat capacities or compressibilities of actual substances.

[^276-4]: Type D. Gibbs, [p. 153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173), also discusses the possibility of more than one triad in sulphur. The singular matching example is a mathematical illustration.

[^276-5]: Type D. Gibbs, [p. 153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=173), referring back to [pp. 125–126, (38) and (43)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=145), and [p. 128, (51)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=148). Equation (27.313) illustrates the use of consistent mass units. Gibbs does not specify the identity of the salt in the four-phase example.

[^276-6]: Type D. Gibbs, [p. 157, (133)](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=177), image. His prescribed values are $T,P,M_1,\ldots,M_n$. The page treats strict positivity for every distinct competitor and the qualification when there are additional zeroes.

[^277-1]: Type D. Gibbs, “On the Equilibrium of Heterogeneous Substances”, *Transactions of the Connecticut Academy* III, [pp. 227–229](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247), original page images. These pages give the two kinds of gas examples and the discussion of the distinguishable states.

[^277-2]: Type D. Ibid., [p. 217](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=237), original equation (278) and the printing date visible on the folio. Type D letter with R account of printing and issue. Gibbs to Ostwald, 11 December 1891, [letter 105](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=46), p. 124 in the modern transcription. The first part’s publication month is Gibbs’s later account.

[^277-3]: Type D for Gibbs’s ideal assumptions in the constituent expressions on p. 217 and his application on pp. 227–228. The derivative comparison and the conditions given for fixed temperature at the isolated endpoints are this book’s reconstruction.

[^277-4]: Type D for Gibbs’s equation (297) on [p. 227](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247) and (298) on [p. 229](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=249). The construction by separate reversible expansions is the modern state-function comparison in this episode.

[^277-5]: Type D. Gibbs, [pp. 228–229](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=248), historical discussion of which distinctions between gases are counted. The zero result uses one species coordinate and the same ideal-gas expression for each portion.

[^278-1]: Type D. Gibbs, *Transactions of the Connecticut Academy* III, [pp. 508–510](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=528) and [p. 520](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=540), images, including the ideal battery and equations (691)–(700). His symbols for the potentials are $\psi$ and $\zeta$. The modern notation here uses $F$ and $G$ under the distinct constraints specified in the derivation.

[^278-2]: Type D. H. Helmholtz, “Die Thermodynamik chemischer Vorgänge”, Berlin Academy *Sitzungsberichte* 1882, [reading minutes](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=36), [pp. 22–24](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=37), original images. Page 23 gives the words quoted here and p. 24 names the prior communication.

[^278-3]: Type D. Helmholtz, [pp. 28–31 and 34–38](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=43), first version. The later addition is in [Planck’s 1902 edition p. 36](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=41). In the first print the work expression p. 34 reuses the label (1k). The later edition calls it (1m). The general work identity and the following endpoint comparison require a negative sign on $dF$ in the special example on original p. 35.

[^278-4]: Type D. Helmholtz, [pp. 24–27](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=39), including heat and electromotive force. Equation (27.424) uses work positive out and heat positive in. Gibbs’s separate constant-pressure result is on p. 520.

[^278-5]: Type D. Helmholtz, [p. 26](https://digilib.bbaw.de/digitallibrary/digilib.html?fn=%2Fsilo10%2FBibliothek.tiff%2F10-sitz%2F1882-1%2Ftif%2F&pn=41). Type H for the editorial substitution in [Planck’s note 28 on p. 78](https://ubdocs.aau.at/open/voll/altbestand/AC04129603.pdf#page=83), image. The interval in the text follows from conditional rounding of the reported slope.

[^278-6]: Type D letters in modern transcription or translation. Ostwald’s first offer in [letter 88](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=37), the copies and order in [letters 90–91](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=39), the translation of the Lodge letter in [letter 97, p. 120](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=42), proofs in [letters 101–102](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=44) with the quoted Gibbs reply, and Ostwald’s acknowledgment and the exchange on dates in [letters 103–105](https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/bhc2002v027f2.pdf#page=45). The letters were compared in the published edition, without opening the autographs.

[^278-7]: Type D. [“Thermodynamische Studien” notice](https://archive.org/download/sim_nature-uk_1892-07-14_46_1185/sim_nature-uk_1892-07-14_46_1185.pdf#page=5), *Nature* 46 (14 July 1892), p. 245, image. The [edition record](https://ci.nii.ac.jp/ncid/BA29129975) gives translation by W. Ostwald with the author's participation, Leipzig, Wilhelm Engelmann, 1892. The title leaf of the 1892 copy was not compared. The [Royal Society obituary notice](https://mathshistory.st-andrews.ac.uk/RS/gibbs_rs.pdf#page=1) records Gibbs’s death.
