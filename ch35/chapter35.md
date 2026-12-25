## Chapter 35. Statistical mechanics

In 1902 two authors took up the challenge left open in Chapter 34. Each sought a mechanical foundation for the laws of heat.

In June 1902 the *Annalen der Physik*, a journal published in Leipzig, received a paper from Bern. Its author, Albert Einstein, opened with a gap in the theory of heat: “So gross die Errungenschaften der kinetischen Theorie der Wärme auf dem Gebiete der Gastheorie gewesen sind, so ist doch bis jetzt die Mechanik nicht im stande gewesen, eine hinreichende Grundlage für die allgemeine Wärmetheorie zu liefern”. In this book's translation: “Great as the achievements of the kinetic theory of heat have been in the field of gas theory, mechanics has not yet been able to supply a sufficient foundation for the general theory of heat”. The purpose of the paper was “diese Lücke auszufüllen”, to fill this gap.[^350-1] The same opening names the goal, to derive the laws of thermal equilibrium and the second law from the equations of mechanics and the calculus of probability alone, and says that the theories of Maxwell and Boltzmann had already come near to it.


<figure id="fig35-1" class="fig gallery">
<a href="img/leipzig-university-mendebrunnen.jpg"><img src="img/leipzig-university-mendebrunnen.jpg" alt="Leipzig, where the Annalen were published: the University and the Mende fountain. Photochrom of about 1890 to 1900." width="1500" height="1131"></a>
<figcaption><strong>Fig. 35.1.</strong> Leipzig, where the <em>Annalen</em> were published: the University and the Mende fountain. Photochrom of about 1890 to 1900. <a href="https://www.loc.gov/pictures/item/2002720592/">Library of Congress</a></figcaption>
</figure>
Three months before, in March 1902, a book on the same subject had been published in New York. Its author was Josiah Willard Gibbs of New Haven, and its title was *Elementary Principles in Statistical Mechanics*. The preface says of the laws that the book sets out: “The laws of statistical mechanics apply to conservative systems of any number of degrees of freedom, and are exact.”[^350-2] A gas is one such system. A solid body is another, and so is a single pendulum.

> **Question.** How can a theory of mechanical systems explain the laws of heat beyond the special case of a gas?

Both authors take a step that Boltzmann and Maxwell had taken before them (§§24.3, 28.8). Both consider very many bodies of the same kind, each in its own state of motion, and ask how the states are distributed. Gibbs chooses a distribution without following one body through time. Einstein's paper of 1903 starts from the share of time that one body spends in each region of states, and takes it for the share of bodies found there (§35.8). Gibbs begins with bodies whose energies differ and takes up bodies of one energy later. Einstein gives them nearly one energy, and looks at a small part of each.

For a body at rest in its surroundings the answer is yes, if some premises are granted. The averages obey the equation that Clausius had found for heat and work. The same distribution says more than the equation: it gives the size of the deviations from the average. For a body that is not in equilibrium the chapter ends with less. The laws of motion keep constant the quantity that would have to change, and each author adds something: Gibbs a “general case”, in which systems that are near one another at one time are later spread apart, Einstein an assumption on what is probable.

The chapter first follows the book of 1902. It then goes to Bern, to three papers of 1902, 1903 and 1904. Paragraphs marked as later comment bring in what P. Hertz, P. and T. Ehrenfest and Einstein wrote on these texts between 1909 and 1911.

### Starting quantities

Chapter 18 gives the second law and the entropy (18.544). Chapter 24 gives Boltzmann's papers of 1871. Section 28.8 gives the uniform distribution on a surface of constant energy (28.422), equal means for the squares (28.423) and (28.424), and what must hold if one system is to visit its whole surface (28.427). Section 31.6 gives the return of a motion in a bounded space (31.308). Section 27.7 gives the entropy of mixing (27.363). Section 28.1 gives the integrals of powers of the sine (28.10).

A letter that a section uses in another sense is listed after the last section.

| Symbol | Quantity | Meaning, and the letters of the prints |
|---|---|---|
| $q_i,p_i$; $n$ | Coordinates and momenta; number of degrees of freedom | As in Gibbs. Einstein's paper of 1902 has $p$ for the coordinates and $q$ for the momenta; in 1903 $p_1,\dots,p_n$ are any variables of state. |
| $z$, $dz$, $\Phi_t$ | Phase $(q_1,\dots,p_n)$; element $dq_1\cdots dp_n$; motion through the time $t$ | $dz$ is Gibbs's element of extension-in-phase. |
| $\varepsilon$, $\varepsilon_p$, $\varepsilon_q$ | Energy of a system; its kinetic and potential parts | Gibbs's letters. Einstein: $E$. Einstein's $\varepsilon$ is the entropy in 1902 (p. 432), a density in 1903 (p. 172) and the deviation of the energy in 1904 (p. 360). |
| $E$ | Fixed total energy of an isolated system; in §§35.7 to 35.9 the energy, as in the prints | |
| $a_i$, $A_i$ | External coordinates; force that the system exerts, $A_i=-\partial\varepsilon/\partial a_i$ | Gibbs's letters. |
| $D$, $P$ | Density-in-phase; probability density, $P=D/N$ with $N$ the number of systems | In §§35.3 and 35.9, $N$ is also a number of atoms or molecules in a gram-molecule. |
| $\eta$ | Index of probability, $\eta=\log P$ | A pure number. It is **not** the entropy. The entropy of Chapter 27, also $\eta$ in Gibbs's print, is $S$ here. |
| $\bar u$, $\langle u\rangle$ | Mean over the ensemble | |
| $\Theta$ | Modulus of a canonical ensemble | An energy. $\Theta=k_BT$ in later letters. Not an angle, not a time. |
| $\psi$ | Constant of the canonical distribution | An energy; stands beside the free energy. |
| $V(\varepsilon)$, $\phi$, $\omega$ | Extension-in-phase below the energy $\varepsilon$; $\phi=\log dV/d\varepsilon$; $\omega=dV/d\varepsilon=e^{\phi}$ | In Einstein's print of 1902 $\omega$ is the extension of a thin shell, which is $\omega\,\delta E$ here. $v$ is a volume in space. |
| $\beta$ | $1/\Theta$; for a large bath, the slope of $\log\omega$ | Modern letter; in none of the prints read. |
| $h$ | Einstein's temperature function, $h=\omega'/2\omega=\beta/2$ | 1/energy. **Not** Planck's constant. |
| $\kappa$ | Einstein's constant, $\Theta=2\kappa T$ | Energy per degree. $\kappa=k_B/2$. |
| $K$ | Gibbs's factor from units of energy to degrees, $T=K\Theta$ | $1/K=2\kappa=k_B$. Gibbs gives no number. |
| $T$, $S$, $R$ | Absolute temperature; entropy; gas constant for one gram-molecule | |
| $W$ | Probability, in §35.3 and §§35.7 to 35.9 | In 1903 also a number of distributions; the text says which. |
| $\nu$ | Number of like particles, in §§35.2 to 35.6 | Not a frequency. |
| $\log$ | Natural logarithm | |

Five words need care. An **ensemble** is a set of very many systems of one kind that do not act on each other. **Steady** (Gibbs: in statistical equilibrium) means that the density at each phase does not change. A **canonical** ensemble has $\log P$ linear in the energy. A **microcanonical** ensemble has one energy, as the limit of a thin shell. A **coarse** density is the mean over a cell of phases of fixed, finite size.

## 35.1 New Haven, 1884 to March 1902. The density that does not change

### Situation

<figure id="fig35-2" class="fig gallery">
<a href="img/yale-phelps-hall-1901.jpg"><img src="img/yale-phelps-hall-1901.jpg" alt="Yale College, Phelps Hall and the Lyceum. Detroit Photographic Co., 1901." width="1500" height="1166"></a>
<figcaption><strong>Fig. 35.2.</strong> Yale College, Phelps Hall and the Lyceum. Detroit Photographic Co., 1901. <a href="https://commons.wikimedia.org/wiki/File:Phelps_Hall_and_Lyceum,_Yale_College,_New_Haven,_Connecticut,_1901.jpg">Wikimedia Commons</a></figcaption>
</figure>

The *Proceedings* of the American Association for the Advancement of Science, vol. 33, for 1884, have an abstract by J. Willard Gibbs of New Haven with the title “On the fundamental formula of statistical mechanics, with applications to astronomy and thermodynamics”. The abstract supposes “a great number of systems” of material points, identical in character but different in configuration and velocities, in which the forces are determined by the configuration alone. It writes $L\,dx_1\,dy_1\cdots d\dot x_1\,d\dot y_1\cdots$ for the number of systems whose coordinates and velocities lie in given small intervals, and it states how $L$ changes with the time at fixed $x$ and $\dot x$:[^351-1]

$$\frac{dL}{dt}=-\sum\Bigl[\frac{dL}{dx}\,\dot x+\frac{dL}{d\dot x}\,\ddot x\Bigr].$$

Gibbs writes $d$ where a modern text writes the sign of a partial derivative. In this book's reading, $L$ is a density in the space of coordinates and velocities, and the equation says that $L$ keeps one value for an observer who moves with a system. The purpose of the paper was “to establish this proposition (which is not claimed as new, but which has hardly received the recognition which it deserves)” and to show its applications.[^351-1]

The proposition had indeed been printed before. In 1871 Boltzmann took a very large number of systems with no action between them and concluded that their density does not change along a motion whose equations have zero divergence (24.130). In 1879 Maxwell studied many systems of one kind with the same total energy (§28.8).

The year 1884 also has a paper of Boltzmann's on collections of systems, “Ueber die Eigenschaften monocyklischer und anderer damit verwandter Systeme” (On the properties of monocyclic systems and other systems related to them, this book's translation). It is read here in Crelle's journal, vol. 98. It imagines very many systems of the same constitution, “jedes System von jedem andern völlig unabhängig” (“each system completely independent of every other”, this book's translation). It calls a system a *Monode* if the motion at each of its points stays the same as long as the external forces do, and if no mass, kinetic energy or other agent enters or leaves it anywhere; a collection of copies can be such a system. Two kinds of Monode matter here. In a *Holode* the number of systems near each set of coordinates and momenta is proportional to $e^{-h(\chi+\psi)}$, where $\chi$ is the potential energy, $\psi$ the kinetic energy and $h$ a constant. An *Ergode* is a Monode that is restricted by the equation of energy alone, so that all its systems have one energy. For both kinds the paper states that the kinetic energy is an integrating denominator of the added heat, which gives an analogy with the second law. The density of the Holode is the one that Gibbs was to call canonical (§35.2). Gibbs's book does not cite this paper.[^351-2]

Gibbs is known to this book from Chapter 27, for the thermodynamics of the 1870s. In 1901 the Royal Society of London gave Gibbs the Copley Medal.[^351-3] In December 1901 Gibbs signed at New Haven the preface of a book, and in March 1902 the firm of Charles Scribner's Sons published it in the series of the Yale Bicentennial Publications: *Elementary Principles in Statistical Mechanics, Developed with Especial Reference to the Rational Foundation of Thermodynamics*. The title page calls the author Professor of Mathematical Physics in Yale University.[^351-4]

The preface names Clausius, Maxwell and Boltzmann as the principal founders of the subject. It distinguishes three kinds of inquiry: on the particles of one system; on the states that succeed one another in one system in the course of time; and on the distribution of a great number of systems, with the way in which that distribution stays or changes in time. The last, it says, “is perhaps first found in Boltzmann's paper” of 1871 on the connection with Jacobi's last multiplier. It adds that much of the matter of the volume had been obtained by the investigators named.[^351-5]

What the preface claims for the method is generality. The laws of statistical mechanics hold for conservative systems with any number of degrees of freedom, and they are exact. The laws of thermodynamics “may be easily obtained from the principles of statistical mechanics, of which they are the incomplete expression, but they make a somewhat blind guide in our search for those laws”.[^351-6]

> **Question.** Very many copies of one system move, each by itself. What stays the same?

### Work

#### 1. Systems, phases, ensemble

<figure id="fig35-3" class="fig gallery">
<a href="img/yale-old-library.jpg"><img src="img/yale-old-library.jpg" alt="Yale College, the Old Library. Printed card of the Detroit Photographic Co., 1901." width="1500" height="1016"></a>
<figcaption><strong>Fig. 35.3.</strong> Yale College, the Old Library. Printed card of the Detroit Photographic Co., 1901. <a href="https://commons.wikimedia.org/wiki/File:Old_Library,_Yale_Coll.,_New_Haven,_Conn_(NYPL_b12647398-62442).tiff">Wikimedia Commons</a></figcaption>
</figure>

A system has $n$ degrees of freedom. Its configuration is given by $n$ coordinates $q_1,\dots,q_n$, and its motion at one instant by the $n$ momenta $p_1,\dots,p_n$. The set of the $2n$ numbers is the *phase* of the system, written here $z=(q,p)$. Gibbs then changes the object of study: “Let us imagine a great number of independent systems, identical in nature, but differing in phase, that is, in their condition with respect to configuration and velocity.” Such a set of systems is an *ensemble*.[^351-7]

The number of systems whose phases lie in an infinitely small box with edges $dp_1,\dots,dq_n$ is written $D\,dp_1\cdots dq_n$. The number $D$, which depends on the phase and in general on the time, is the *density-in-phase*. A finite number of systems cannot be spread continuously, as the page says in a footnote; the continuous density is approached as the number of systems is increased without limit. The volume $\int dp_1\cdots dq_n$ of a region of phases is called its *extension-in-phase*; this book writes $\int dz$. It has the dimension of the $n$th power of an action, an energy times a time.[^351-8]

Let $\Phi_tz$ be the phase at the time $t$ of a system that had the phase $z$ at the time 0, and let $\Phi_tG$ be the set of the later phases of all systems that started in a region $G$. The result of the section is

$$\frac{d}{dt}D(\Phi_tz,t)=0,\qquad\int_{\Phi_tG}dz=\int_Gdz .\tag{35.1}$$

The first equation says that an observer who moves with one system always finds the same density about that system. The second says that a region of phases that is carried along keeps its volume. The premises are equations of motion with zero divergence in the variables $q,p$, and a smooth motion that exists for the times used. For zero divergence it is sufficient that the forces depend on the coordinates and the time only. The book gives three proofs. This section follows each, and then writes out a modern one with its premises.

#### 2. The equations of motion, and the one property used

Let $\varepsilon_p(q,p)$ be the kinetic energy, a quadratic function of the momenta with coefficients that may depend on the coordinates, and let $F_i$ be the force that belongs to the coordinate $q_i$. Hamilton's equations are then[^351-9]

$$\dot q_i=\frac{\partial\varepsilon_p}{\partial p_i},\qquad\dot p_i=-\frac{\partial\varepsilon_p}{\partial q_i}+F_i .\tag{35.2}$$

The page says of them: “These equations will hold for any forces whatever.” The forces may depend on the coordinates $a_1,a_2,\dots$ of external bodies, such as the position of a piston, and these may be moved in any given way. It “is not necessary” that the forces “should be derivable from a force-function”, that is, from a potential energy.[^351-10] So the class of systems is wider than the Hamiltonian systems of a modern course.

One property of (35.2) carries all three proofs. If $\varepsilon_p$ is twice continuously differentiable and the $F_i$ do not depend on the momenta, then

$$
\begin{aligned}
&\sum_i\Bigl(\frac{\partial\dot q_i}{\partial q_i}+\frac{\partial\dot p_i}{\partial p_i}\Bigr)\\
&=\sum_i\Bigl(\frac{\partial^2\varepsilon_p}{\partial q_i\,\partial p_i}-\frac{\partial^2\varepsilon_p}{\partial p_i\,\partial q_i}+\frac{\partial F_i}{\partial p_i}\Bigr)\\
&=0 .
\end{aligned} \tag{35.3}
$$

The two mixed derivatives are equal, and the last term vanishes. Gibbs's equation (16), p. 8, states this for each pair $q_i,p_i$ by itself. The condition on the forces is sufficient and not necessary. The magnetic force on a moving charge depends on the velocity, but each of its components is free of the velocity component in the same direction; so with $p=mv$ each $\partial F_i/\partial p_i$ is zero.

A force without a force-function shows how much (35.3) does not require. Take a point of unit mass in a plane, bound to the origin by a spring of unit stiffness, and add the force $0.3\,(-q_2,q_1)$, which turns about the origin. The divergence stays zero. A computation of this book follows the point from $q=(1,0)$, $p=(0,0.5)$: the sum of the kinetic energy and the energy of the spring rises from 0.625 to 3.350 by the time 6, while the determinant of the motion, which measures the change of volume, stays at 1 to eight decimals. Volume in phase is conserved although energy is not.

#### 3. First proof: the balance of a small box

Gibbs's first proof counts the systems that cross the faces of a box fixed in the space of phases. The box $dp_1\cdots dq_n$ has two faces for each of the $2n$ variables. Through the face at the lower value of $p_1$ there enter in the time $dt$ the systems that lie within the distance $\dot p_1\,dt$ of it, $D\dot p_1\,dt\,dp_2\cdots dq_n$ in number; through the opposite face the same expression, taken at the upper value of $p_1$, leaves. The net loss is the derivative of $D\dot p_1$ times $dp_1$. Adding all pairs of faces gives, in modern signs for partial derivatives,[^351-11]

$$\frac{\partial D}{\partial t}=-\sum_i\Bigl[\frac{\partial(D\dot q_i)}{\partial q_i}+\frac{\partial(D\dot p_i)}{\partial p_i}\Bigr].\tag{35.4}$$

Differentiate the products. The terms in which the derivative falls on $\dot q_i$ or $\dot p_i$ add up to $D$ times the sum in (35.3), which is zero. What remains is

$$\frac{\partial D}{\partial t}+\sum_i\Bigl(\dot q_i\frac{\partial D}{\partial q_i}+\dot p_i\frac{\partial D}{\partial p_i}\Bigr)=0 .\tag{35.5}$$

This is Gibbs's (21), p. 9. The first term is the change of $D$ at a fixed phase; the others are its changes from the displacement of a moving system in the time $dt$. Together they are the change of $D$ that the moving system finds, so the first part of (35.1) follows. The page states the theorem in italics: “the density-in-phase is constant in time for the varying phases of a moving system; provided, that the forces of a system are functions of its coördinates, either alone or with the time.” Gibbs names it the principle of conservation of density-in-phase. The premise that this proof adds to (35.3) is that $D$ has continuous first derivatives.[^351-12]

#### 4. Second proof: a boundary that moves with the systems

The same principle can be said without a density: when the phases that bound a region move by the laws of the system, “the value of the extension-in-phase thus bounded remains constant”. The page calls this conservation of extension-in-phase and, in some respects, the simplest statement of the principle, since it contains no explicit reference to an ensemble.[^351-13]

The proof takes a region so small that $D$ may be treated as constant in it, with volume $\int dz$. The number of systems in it is $D\int dz$. No system is created or destroyed, and none crosses the boundary, because the boundary moves as the systems do. So the product is constant in time. By the first theorem the factor $D$ is constant; therefore the volume is constant, if $D$ is not zero. A finite region is the sum of small ones. For a smooth motion and a finite time, a region that starts small enough stays small, so the treatment of $D$ as constant in it can be kept.[^351-13]

#### 5. Third proof: the determinant

Let $p',q'$ be the phase of a system at a time $t'$ and $p,q$ its phase at the time $t$. A change of variables gives the volume at the time $t$ as an integral over the old region, with the determinant of the $2n$ derivatives of the new variables with respect to the old as weight. Conservation of extension is therefore the statement that this determinant is 1, Gibbs's (33), p. 14:[^351-14]

$$\frac{\partial(p_1,\dots,q_n)}{\partial(p'_1,\dots,q'_n)}=1 .\tag{35.6}$$

Gibbs proves it directly. Choose a third time $t''$. By the chain rule the determinant from $t'$ to $t$ is the determinant from $t'$ to $t''$ times that from $t''$ to $t$; only the second depends on $t$. Now let $t''$ be the instant at which the derivative is wanted. There the second determinant is that of the unit matrix, with 1 on the diagonal and 0 elsewhere. Each term of its expansion other than the product of the diagonal elements has two factors that vanish, so its derivative with respect to $t$ is zero there. The derivative of the whole determinant reduces to that of the diagonal product, which is the sum of the derivatives of the diagonal elements:

$$\sum_i\Bigl(\frac{\partial\dot p_i}{\partial p_i}+\frac{\partial\dot q_i}{\partial q_i}\Bigr).$$

By (35.3) this is zero. The determinant from $t'$ to $t$ therefore does not change with $t$, and at $t=t'$ it is 1. This proof uses neither an ensemble nor a density. It needs that the later phase can be differentiated with respect to the earlier one, and that the order of differentiation in $t$ and in the initial phase can be exchanged. The book takes both for granted.[^351-14]

#### 6. The modern statement

Here is the theorem with its conditions written out; the proof is a modern one. Let $\dot z=X(z,t)$ be equations in $m$ variables, with $X$ and its first derivatives in $z$ continuous. Let $G$ be a bounded open set whose motions exist for $0\le t\le T$. A standard theorem on differential equations, not proved here, says that $\Phi_tz$ is then continuously differentiable in $z$, and that the matrix $M=\partial\Phi_tz/\partial z$ obeys $\dot M=AM$, where $A_{ik}=\partial X_i/\partial z_k$ is taken at the moving point. Let $J=\det M$. Then

$$\dot J=(\operatorname{div}X)\,J,\qquad\operatorname{div}X=\sum_i\frac{\partial X_i}{\partial z_i}.\tag{35.7}$$

*Proof.* A determinant is linear in each row. Its derivative is therefore the sum of $m$ determinants, the $i$th of which has the $i$th row of $M$ replaced by its derivative. That derivative is $\sum_kA_{ik}\times$ (row $k$ of $M$). A term with $k\ne i$ repeats a row that is already there, and a determinant with two equal rows vanishes. Only $k=i$ remains, and the $i$th determinant equals $A_{ii}J$. $\square$

At $t=0$ the matrix $M$ is the unit matrix, so $J=1$, and (35.7) gives $J=\exp\int_0^t\operatorname{div}X\,ds$, a positive number. Solutions are unique, so two different starting points never arrive at one point. The rule for a change of variables in an integral then gives $\int_{\Phi_tG}dz=\int_GJ\,dz$. If $\operatorname{div}X=0$, this is the second part of (35.1). For the first, let $D$ be a continuous density of systems that are neither created nor destroyed, $\int_{\Phi_tG}D(y,t)\,dy=\int_GD(z,0)\,dz$. Changing the variable on the left to $y=\Phi_tz$ gives

$$D(\Phi_tz,t)\,J(z,t)=D(z,0),\tag{35.8}$$

because the two integrals agree for each open set $G$ in the region and both integrands are continuous. With $J=1$ the density at the moving point is constant. This proof does not need derivatives of $D$.

Boltzmann had stated the invariance of the density for zero divergence in 1871 (24.130), and §31.6 has the invariance of volume for equations that do not contain the time (31.303). Gibbs's premise admits forces that change with the time, and (35.7) covers that case. Modern books call the statement Liouville's theorem; the name was not found in the pages of 1902 that were read for this book. Motions with hard walls or hard spheres are not smooth and need a separate proof (§28.8).

#### 7. The volume does not depend on the coordinates chosen

<figure id="fig35-4" class="fig gallery">
<a href="img/yale-vanderbilt-hall-1901.jpg"><img src="img/yale-vanderbilt-hall-1901.jpg" alt="New Haven, Vanderbilt Hall, about 1901. The photograph is attributed to William Henry Jackson." width="1500" height="1169"></a>
<figcaption><strong>Fig. 35.4.</strong> New Haven, Vanderbilt Hall, about 1901. The photograph is attributed to William Henry Jackson. <a href="https://commons.wikimedia.org/wiki/File:Vanderbilt_Hall,_Yale_College,_New_Haven,_Conn.jpg">Wikimedia Commons</a></figcaption>
</figure>

The coordinates of a system can be chosen in many ways: a point in a plane can be given by rectangular or by polar coordinates. A density that is defined with one choice should not change its meaning with another. Gibbs shows on pp. 11–13 that extension-in-phase is the same for every choice:[^351-15]

$$\int dp_1\cdots dq_n=\int dP_1\cdots dQ_n,\tag{35.9}$$

where the $Q_i$ are new coordinates, the $P_i$ the momenta that belong to them, and the two integrals are taken over the same states. A modern proof takes a few lines. Let $Q=Q(q)$ be twice continuously differentiable and invertible, not containing the time, with the matrix $B_{ij}=\partial Q_i/\partial q_j$ of nonzero determinant. The momenta are defined by the requirement that $\sum P_i\dot Q_i=\sum p_i\dot q_i$ for all velocities. Since $\dot Q=B\dot q$, this gives $P=(B^{-1})^{\mathsf T}p$. In the matrix of derivatives of $(Q,P)$ with respect to $(q,p)$, the block $\partial Q/\partial p$ is zero. The determinant of such a matrix is the product of the determinants of the two diagonal blocks, $\det B\cdot\det(B^{-1})^{\mathsf T}=1$. The unknown block $\partial P/\partial q$ does not enter. $\square$

The statement is about pairs: coordinates together with their momenta. Coordinates and velocities do not have this property. For polar coordinates $r,\vartheta$ of a point of mass $m$ one has $p_r=m\dot r$ and $p_\vartheta=mr^2\dot\vartheta$, so that $dr\,d\vartheta\,dp_r\,dp_\vartheta=m^2r^2\,dr\,d\vartheta\,d\dot r\,d\dot\vartheta$: a density that is uniform in coordinates and velocities is not uniform in coordinates and momenta. The abstract of 1884 could use velocities because it takes material points in rectangular coordinates, for which the two differ by constant factors.

#### 8. From numbers to probabilities

The footnote on continuity has a consequence that Gibbs draws on p. 16. A continuous density requires a great number of systems in the smallest region considered, which is not compatible with a finite total number. So let the total number $N$ and the density $D$ become infinite together. Their ratio stays finite:[^351-16]

$$P=\frac DN,\qquad\eta=\log P .\tag{35.10}$$

Then $\int P\,dz$ over a region is the probability that a system of the ensemble, of which nothing else is known, lies in it, and the integral over all phases is 1. Gibbs calls $P$ the coefficient of probability, and of $\eta$ the page says: “Its natural logarithm we shall call the index of probability of the phase, and denote it by the letter η.” By (35.1), $P$ and $\eta$ are constant for a moving system. The index is not an entropy. It is a property of one phase in one ensemble. Its value also depends on the units, since $P$ is a number per unit of extension-in-phase: a change of the units of time and energy adds one and the same constant to all indices.[^351-16]

#### 9. When the density stays at each phase

<figure id="fig35-5" class="fig gallery">
<a href="img/yale-alumni-hall-1901.jpg"><img src="img/yale-alumni-hall-1901.jpg" alt="Yale, Alumni Hall, about 1901. The photograph is attributed to William Henry Jackson." width="1024" height="792"></a>
<figcaption><strong>Fig. 35.5.</strong> Yale, Alumni Hall, about 1901. The photograph is attributed to William Henry Jackson. <a href="https://commons.wikimedia.org/wiki/File:Alumni_Hall_(Yale_University,_New_Haven,_CT).jpg">Wikimedia Commons</a></figcaption>
</figure>

Equation (35.1) speaks of an observer who moves. An observer who stays at one phase sees $\partial D/\partial t$. A distribution for which $\partial D/\partial t=0$ at each phase is said by Gibbs to be in *statistical equilibrium*; this book calls it steady. By (35.5) a differentiable density is steady exactly if $D$ keeps its value along each motion through each phase.[^351-17]

Let the forces come from a potential energy $\varepsilon_q(q)$, with the external bodies at rest, and let $\varepsilon=\varepsilon_p+\varepsilon_q$. Then along a motion

$$\frac{d\varepsilon}{dt}=\sum_i\Bigl(\frac{\partial\varepsilon}{\partial q_i}\frac{\partial\varepsilon}{\partial p_i}-\frac{\partial\varepsilon}{\partial p_i}\frac{\partial\varepsilon}{\partial q_i}\Bigr)=0,$$

so that each density of the form

$$D=f(\varepsilon)\tag{35.11}$$

is steady. Here $f$ is differentiable, not negative, and such that the number of systems in a finite region is finite. “In all cases which we are now considering, the energy, or any function of the energy, is such a function”, says the page, and its footnote states the premise: the positions of external bodies are the same for all systems and constant in time.[^351-17]

The form (35.11) is sufficient, not necessary. Take two oscillators that do not act on each other, with frequencies 1 and 2. The density $e^{-\varepsilon_1-2\varepsilon_2}$ is steady, because each of $\varepsilon_1,\varepsilon_2$ is constant. It is no function of $\varepsilon_1+\varepsilon_2$: with the total energy 0.5 it has the value 0.607 if the first oscillator holds all of it, and 0.368 if the second does.

If the forces change with the time, (35.11) fails, while (35.1) stays true. A computation of this book takes an oscillator with $\ddot q=-(1+0.5\sin t)\,q$ and starts the ensemble with $D$ proportional to $e^{-\varepsilon}$. The system that starts at $q=1$, $p=0$ carries the value $e^{-0.5}=0.607$. At $t=4$ it is at a phase whose energy at that time would give $e^{-\varepsilon}=0.685$. The density is carried along correctly, but it is no longer the same function of the energy.

#### 10. Where the theorem fails: friction

Replace each force by $F_i-\gamma p_i$ with a constant $\gamma>0$, the usual model of friction. The force now depends on the momenta, $\operatorname{div}X=-n\gamma$, and (35.7) and (35.8) give

$$J=e^{-n\gamma t},\qquad D(\Phi_tz,t)=D(z,0)\,e^{n\gamma t}.\tag{35.12}$$

A region of phases shrinks, and the density about a moving system grows. No system is lost; the same number occupies less room. Friction is therefore outside the theory of the book, as long as the system is described by $q$ and $p$ alone.

#### 11. A box of phases of the pendulum

Conservation of volume is not conservation of shape. Take the pendulum with unit mass, length and weight constant, $\varepsilon=p^2/2-\cos q$, and the box of phases $1.25<q<1.75$, $-0.25<p<0.25$, of area 0.25. Its energies lie between $-0.315$ and 0.209, and the periods of its motions between 6.96 and 7.82. This book followed 1,200 points of its boundary numerically and computed the enclosed area and the length of the boundary.

| $t$ | area, no friction | boundary length | area with $\gamma=0.1$ | $0.25\,e^{-0.1t}$ |
|---|---|---|---|---|
| 0 | 0.2500 | 2.00 | 0.2500 | 0.2500 |
| 5 | 0.2500 | 3.18 | 0.1516 | 0.1516 |
| 10 | 0.2500 | 4.14 | 0.0920 | 0.0920 |
| 20 | 0.2500 | 7.11 | 0.0338 | 0.0338 |

Without friction the area stays and the boundary becomes 3.6 times as long by $t=20$. The motions of longer period fall behind those of shorter period, by 0.32 of a turn between the extremes at $t=20$, and the box is drawn out into a band. With a force $0.5\cos1.3t$ added, which changes with the time, the area at $t=5$ is again 0.2500, while the boundary has the length 5.41.


<figure id="fig35-6" class="fig drawn">
<a href="fig/pendulum-cell.svg"><img src="fig/pendulum-cell.svg" alt="Four panels of the angle and momentum plane at times 0, 5, 10 and 20. A small square becomes a long curved band between two closed curves of constant energy." width="600" height="575"></a>
<figcaption><strong>Fig. 35.6.</strong> Modern reconstruction. A box of phases of the pendulum: the area stays 0.25, and the boundary grows from 2.00 to 7.11. </figcaption>
</figure>
### Consequence

<figure id="fig35-7" class="fig gallery">
<a href="img/gibbs-1902-title.jpg"><img src="img/gibbs-1902-title.jpg" alt="The title page of Gibbs’s Elementary Principles in Statistical Mechanics, 1902. Pencil marks are a reader’s." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.7.</strong> The title page of Gibbs’s <em>Elementary Principles in Statistical Mechanics</em>, 1902. Pencil marks are a reader’s. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n10">Internet Archive</a></figcaption>
</figure>

The theorem is a statement about the equations of motion. It holds for one pendulum as for a gas, since no number of degrees of freedom is assumed large, and it needs no force-function. It was not new in its substance: Gibbs's own abstract of 1884 said so, and the preface of 1901 gave the first explicit treatment of many systems, “perhaps”, to Boltzmann.[^351-18] What the book does with it is to make the density of an ensemble the object of the whole theory. Probability can be carried from one time to another: a region of phases and the region that it becomes hold the same fraction of the systems.

The same fact sets a problem that returns in §35.5. A density that never changes about a moving system seems to leave no room for an ensemble to settle down.

For equilibrium the theorem gives much freedom. Under fixed external conditions each function of the energy that can serve as a density gives a steady ensemble. The equations of motion do not choose among them. Which ensemble is to stand for a body of a given temperature? The book turns to that question on p. 32, in the chapter that introduces the distribution called canonical.[^351-19]

## 35.2 New Haven, 1902. The most simple case conceivable

### Situation

The first chapters of Gibbs's *Elementary Principles* (§35.1) follow very many systems of one kind, each moving by itself, and show that the density of their phases does not change along the motion, (35.1). A density that is a function of the energy therefore stays what it is (§35.1). That leaves a wide choice: each function of the energy that is never negative and has a finite, nonzero integral over all phases gives an ensemble at rest.[^352-1]

The preface names the one that the book picks. After saying that it considers ensembles in which the logarithm of the probability of a phase is a linear function of the energy, it continues: “This distribution, on account of its unique importance in the theory of statistical equilibrium, I have ventured to call *canonical*, and the divisor of the energy, the *modulus* of distribution.” The same page announces the two things that make the choice useful. Equal moduli are a condition of equilibrium between systems that can exchange energy, as equal temperatures are. And the averages over the ensemble obey an equation “identical in form with the fundamental differential equation of thermodynamics”.[^352-2]

This section asks why the density should be an exponential, and what an exponential has to do with temperature and entropy. It gives first the reason that the book prints, then what that reason proves and what it does not, then the thermodynamic equation with the conditions under which its derivation holds.

### Work

#### 1. What a density at rest has to satisfy

Chapter IV begins: “Let us now give our attention to the statistical equilibrium of ensembles of conservation systems, especially to those cases and properties which promise to throw light on the phenomena of thermodynamics.” A conservative system, in Gibbs's use, has forces that derive from a potential energy; the external bodies that act on it are here held fixed and are the same for all copies. Its energy $\varepsilon$ is a constant of each motion. *Statistical equilibrium* means that the density at each phase does not change. Gibbs writes the condition with the probability $P$, the density divided by the number of systems:

$$\sum_i\Bigl(\frac{\partial P}{\partial p_i}\,\dot p_i+\frac{\partial P}{\partial q_i}\,\dot q_i\Bigr)=0,$$

which is Gibbs's (88), p. 32, with the sign of the partial derivative written as $\partial$ where the print has $d$. It says that $P$ is constant along each motion. Since the energy is constant along each motion, any differentiable $P=F(\varepsilon)$ satisfies it.[^352-3]

Two further conditions have nothing to do with motion. A probability is never negative, and the probabilities of all phases add to one:

$$\int P\,dz=1 .$$

Here $dz=dq_1\cdots dq_n\,dp_1\cdots dp_n$ is the element of what Gibbs calls extension-in-phase, and the integral runs over all phases. This is Gibbs's (89), p. 33. The page draws the consequence that $P=\text{constant}\times\varepsilon$ and $P=\text{constant}$ are excluded.[^352-4] The second exclusion rests on a premise about the system that the two lines do not state: the extension of all its phases is infinite. That is so whenever the momenta can take all values. The first rests in addition on the energy not being bounded above.

#### 2. The choice

<figure id="fig35-8" class="fig gallery">
<a href="img/gibbs-1902-p033-canonical.jpg"><img src="img/gibbs-1902-p033-canonical.jpg" alt="Page 33: the canonical distribution, “the most simple case conceivable”. Pencil marks are a reader’s." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.8.</strong> Page 33: the canonical distribution, “the most simple case conceivable”. Pencil marks are a reader’s. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n56">Internet Archive</a></figcaption>
</figure>

The next sentences of p. 33 introduce the distribution. In the notation of this chapter it is the first of the three statements below; the second fixes its constant; the third is the equation of part 6. All three together, with their conditions, are

$$
\begin{gathered}
P=e^{(\psi-\varepsilon)/\Theta},\\
 e^{-\psi/\Theta}=\int e^{-\varepsilon/\Theta}dz,\\
 d\bar\varepsilon=-\Theta\,d\bar\eta-\sum_i\bar A_i\,da_i .
\end{gathered} \tag{35.61}
$$

In (35.61), $\Theta$ is a positive constant with the dimension of an energy, the *modulus*. The constant $\psi$, also an energy, is chosen so that the probabilities add to one. The quantity $\eta=\log P$ is the *index of probability*, a pure number, and $\log$ is the natural logarithm. A bar means the average over the ensemble, $\bar u=\int uP\,dz$. The numbers $a_i$ are the *external coordinates*, such as the position of a piston, and $A_i=-\partial\varepsilon/\partial a_i$ is the force with which the system acts on them. The premises are that the integral is finite for all $\Theta$ and $a_i$ in some open region, and that it may be differentiated under the integral sign; part 6 states sufficient conditions for that. The third statement follows from the first two. The first is a choice. It is not derived in Chapter IV from the equations of motion or from anything else.

This density was in print in 1884: it is the density $e^{-h(\chi+\psi)}$ of Boltzmann's *Holode* (§35.1), with $h=1/\Theta$. Here $\chi$ is the potential energy, and Boltzmann's $\psi$ is the kinetic energy, not Gibbs's constant $\psi$.[^352-5] Gibbs's book of 1902 does not cite that paper. The paper of 1884 also has a relation of thermodynamic form for the Holode: the total kinetic energy of the copies is an integrating denominator of the added heat (§35.1). Gibbs's equation of part 6 is written for the averages per system, with the modulus and the average index. The property of parts with separate energy (part 4) and the least average index (part 5) are taken here from Gibbs's book.

The words of the choice are these. With $\Theta$ and $\psi$ constants, and $\Theta$ positive, the distribution “seems to represent the most simple case conceivable, since it has the property that when the system consists of parts with separate energies, the laws of the distribution in phase of the separate parts are of the same nature,— a property which enormously simplifies the discussion, and is the foundation of extremely important relations to thermodynamics.” The page adds that the divisor $\Theta$ makes the distribution independent of the units employed, and that the minus sign of $\varepsilon$ is required by the condition that the probabilities add to one.[^352-6] An ensemble distributed so is called *canonically distributed*.[^352-7]

Two features can be checked at once. First, the zero of energy does not matter. Add a constant $c$ to $\varepsilon$; then the integral in (35.61) gains the factor $e^{-c/\Theta}$, so $\psi$ grows by $c$, and $\psi-\varepsilon$ is unchanged. Second, $\psi$ does depend on the units. The integral has the dimension of the $n$th power of an action, where $n$ is the number of degrees of freedom, so its logarithm changes by an added constant when the units change. Gibbs notes both on p. 34.[^352-7] The book of 1902 has no natural unit of action with which to remove that constant.

#### 3. The integral must be finite

“In treating of the canonical distribution, we shall always suppose” the integral “to have a finite value, as otherwise the coefficient of probability vanishes, and the law of distribution becomes illusory.” The page names what this excludes: systems that can spread over unlimited space while the energy stays below a finite limit, and many systems whose energy can decrease without limit.[^352-8] The three cases below are worth working out, because each shows a different way of failing.

*A free particle in unlimited space.* The energy is $p^2/2m$ and does not depend on the position. The integral over the momenta is finite; the integral over the positions is the volume, which is infinite.

*Two points that attract each other inversely as the square of the distance.* The potential energy is $-k/r$, with $k>0$ a constant and $r$ the distance. Let the pair be enclosed in a finite vessel, so that the first failure is removed. The configuration integral for the separation then contains, near $r=0$,

$$\int_{r_0}^{R}e^{k/(\Theta r)}\,4\pi r^2\,dr .\tag{35.62}$$

The exponential grows faster than any power of $1/r$ as $r\to0$, so (35.62) grows without bound as the inner limit $r_0$ goes to zero, for every $\Theta>0$. With $k=\Theta=1$ and $R=1$, and without the factor $4\pi$, the integral is 5.7 for $r_0=0.1$, $3.9\times10^{3}$ for $r_0=0.05$ and $9\times10^{14}$ for $r_0=0.02$ (a computation of this book).

*Two points that attract each other inversely as the distance.* Now the force is $c/r$ and the potential energy is $c\log r$ with $c>0$. The factor in the integral is $e^{-c\log r/\Theta}=r^{-c/\Theta}$, and the integrand is $r^{2-c/\Theta}$. Its integral down to $r=0$ is finite exactly when $2-c/\Theta>-1$, that is when $\Theta>c/3$. Gibbs's sentence says that such cases are excluded “for some values of Θ, and not for others”; the bound $c/3$ is this book's computation for two points in three dimensions.[^352-8]

A footnote on the same page observes that thermodynamics has limits of the same kind: a finite mass of gas has no equilibrium in an infinite space.[^352-8]

#### 4. Why an exponential: the property of parts

**The statement in the book.** Let a system $C$ consist of two parts $A$ and $B$, with energies $\varepsilon_A$ and $\varepsilon_B$ that depend each on the phase of one part only, so that the energy of $C$ is their sum. Let $A$ be canonically distributed, $B$ canonically distributed with the same modulus, and let the two be independent: the probability of a pair of phases is the product of the two probabilities. Then

$$
\begin{aligned}
&e^{(\psi_A-\varepsilon_A)/\Theta}\;e^{(\psi_B-\varepsilon_B)/\Theta}\\
&\quad=e^{(\psi_A+\psi_B-(\varepsilon_A+\varepsilon_B))/\Theta},
\end{aligned}\tag{35.63}
$$

and $C$ is canonically distributed with the modulus $\Theta$ (Gibbs's (94) and (95), p. 36). Read from right to left, with the integral taken over the phases of $B$, (35.63) says that a part of a canonical ensemble with separate energy is itself canonical with the same modulus. That is the property of p. 33.

The book then says that this result, “so far as statistical equilibrium is concerned, is rather nugatory”: calling two separate systems one system creates no interaction between them. What matters is what happens when forces are added between the parts, with an energy $\varepsilon_{AB}$. If the variable part of $\varepsilon_{AB}$ is infinitely small, the density $e^{-(\varepsilon_A+\varepsilon_B+\varepsilon_{AB})/\Theta}$, which is at rest under the new motion, differs infinitely little from the product (35.63). So the product stays nearly unchanged, even over a very long time, while the parts can now pass energy to one another. With different moduli $\Theta_A$ and $\Theta_B$ the product is $e^{(\psi_A-\varepsilon_A)/\Theta_A+(\psi_B-\varepsilon_B)/\Theta_B}$, which is not approximately a function of $\varepsilon_A+\varepsilon_B$, and nothing keeps it at rest.[^352-9] This is the sense in which the modulus behaves as a temperature. A footnote compares it with the test of equal temperature by thermal contact, and notes that the test fails when the energy of the forces between the bodies cannot be neglected.[^352-10]

**A converse, not in the book.** The book shows that the exponential has the property. It is this book's step to ask whether any other density has it. The premises must be written out. The density of $A$ is a function $f_1(\varepsilon_1)$ of its energy, the density of $B$ a function $f_2(\varepsilon_2)$; the parts are independent, so the density of $C$ is the product; and the density of $C$ depends on the total energy only, as it may if the parts can exchange energy through a negligible interaction.

**Theorem** (modern form). Let $I_1$ and $I_2$ be open intervals, let $f_1>0$ be continuous on $I_1$ and $f_2>0$ continuous on $I_2$, and let $F$ be a function with

$$
\begin{aligned}
&f_1(\varepsilon_1)\,f_2(\varepsilon_2)=F(\varepsilon_1+\varepsilon_2)\\
&\quad (\varepsilon_1\in I_1,\ \varepsilon_2\in I_2).
\end{aligned} \tag{35.64}
$$

Then there are constants $b$, $C_1$, $C_2$ with $f_1=C_1e^{-b\varepsilon_1}$ on $I_1$ and $f_2=C_2e^{-b\varepsilon_2}$ on $I_2$.

**Proof.** Put $g_i=\log f_i$ and $G=\log F$. Then $g_1(x)+g_2(y)=G(x+y)$. Fix $x_0\in I_1$, $y_0\in I_2$ and a number $r>0$ so small that $[x_0-2r,x_0+2r]$ lies in $I_1$ and $[y_0-2r,y_0+2r]$ in $I_2$. Take $x$ within $r$ of $x_0$, $y$ within $r$ of $y_0$, and $|u|<r$. Since $(x+u)+y=x+(y+u)$,

$$g_1(x+u)-g_1(x)=g_2(y+u)-g_2(y).\tag{35.65}$$

The left side does not depend on $y$ and the right side does not depend on $x$. So both are one function $c(u)$, the same for all $x$ and $y$ in question. Now let $|u|,|v|<r/2$. Then

$$
\begin{aligned}
&c(u+v)=\bigl[g_1(x_0+u+v)-g_1(x_0+u)\bigr]\\
&\quad+\bigl[g_1(x_0+u)-g_1(x_0)\bigr]=c(v)+c(u).
\end{aligned} \tag{35.66}
$$

This is Cauchy's equation on a short interval. It gives $c(mu)=m\,c(u)$ for a whole number $m$ as long as $mu$ stays in the interval, hence $c\bigl((m/k)u\bigr)=(m/k)\,c(u)$ for fractions, and $c$ is continuous because $g_1$ is. So $c(u)=-bu$ for a constant $b$. Therefore $g_1$ has the constant slope $-b$ near $x_0$, and by (35.65) $g_2$ has the same slope near $y_0$. The point $x_0$ was arbitrary. Pairing any other point of $I_1$ with the same $y_0$ gives there the slope of $g_2$ near $y_0$, which is $-b$. So $g_1$ has the slope $-b$ on all of $I_1$, and in the same way $g_2$ on all of $I_2$. $\square$

The sign of $b$ is a separate matter. If the phases with energy above any given value have infinite extension, as for a system with unbounded kinetic energy, then $e^{-b\varepsilon}$ with $b\le0$ has an infinite integral. So normalization forces $b>0$, and $\Theta=1/b$. The theorem gives one modulus for both parts, which is (35.63) read backwards.

*A density that does not have the property.* Let each of two parts have a density proportional to $(1+\varepsilon)^{-k}$, with $k$ a number large enough for the integral to be finite and the energy counted in a chosen unit. The product is proportional to $[(1+\varepsilon_A)(1+\varepsilon_B)]^{-k}$, and $(1+\varepsilon_A)(1+\varepsilon_B)=1+(\varepsilon_A+\varepsilon_B)+\varepsilon_A\varepsilon_B$. At a fixed total energy the last term still depends on how the energy is divided. So the compound ensemble is not a function of the total energy, and an exchange of energy between the parts, however weak, is not guaranteed to leave it at rest (this book's example).

**What the theorem does not say.** It does not say that a body in equilibrium must be canonically distributed. It says this only for an ensemble that satisfies the three premises, and each can fail. An ensemble in which all copies of $A$ and $B$ together have one total energy (§35.4) has parts that are not independent: a large energy of $A$ forces a small energy of $B$.

And the density need not depend on the energy only. The motion may keep other quantities constant. The book takes particles enclosed between two concentric spheres and pushed back from the surfaces only along lines through the center. Each such system then keeps, besides its energy, its three moments of momentum $\omega_1,\omega_2,\omega_3$ about three axes through the center. The book gives such an ensemble the index of probability

$$A-\frac{\varepsilon}{\Theta}+\frac{\omega_1}{\Omega_1}+\frac{\omega_2}{\Omega_2}+\frac{\omega_3}{\Omega_3},$$

where $A$ and the $\Omega_i$ are constants; it is Gibbs's (98), p. 38. In this formula Gibbs's letter $A$ is a constant, not a force and not the system $A$ of part 4. Combine two such ensembles, in two separate pairs of spheres about one center, with the same $\Theta$ and the same $\Omega_i$. The indices add to a constant minus the total energy over $\Theta$ plus the total moments over $\Omega_i$. That is a function of quantities that the added forces keep, if the forces conserve the total energy and the total moments. So it has the property of the canonical ensemble, without being a function of the energy alone. A second case in the book is that of systems made of independent vibrations. There the added forces leave the compound ensemble nearly in equilibrium when vibrations of the same period have the same divisor of their energy; vibrations of different periods may keep different divisors. The conclusion there is modest: “Yet the canonical distribution evidently constitutes the most simple case of the kind, and that for which the relations described hold with the least restrictions.”[^352-11]

#### 5. A second ground: the least average index

Chapter XI compares distributions that need not be at rest. Its second theorem reads: “If an ensemble of systems is canonically distributed in phase, the average index of probability is less than in any other distribution of the ensemble having the same average energy.” Its third theorem removes the condition on the energy: for a given $\Theta>0$, the average of $\eta+\varepsilon/\Theta$ is least for the canonical distribution of modulus $\Theta$.[^352-12]

The proof rests on one inequality. The function $x e^x+1-e^x$ has the derivative $x e^x$, which is negative for $x<0$ and positive for $x>0$, and the function is zero at $x=0$. So it is never negative, and it is zero only at $x=0$. Gibbs writes the other distribution with the index $\eta+\Delta\eta$, where $\eta=(\psi-\varepsilon)/\Theta$.[^352-13]

Here is the proof in modern form, for the third theorem. Let $P$ be canonical, with a finite integral in (35.61), and let $Q\ge0$ be another density with $\int Q\,dz=1$ and $\int|\varepsilon|\,Q\,dz$ finite. Put $r=Q/P$. Since $\log P+\varepsilon/\Theta=\psi/\Theta$,

$$
\begin{aligned}
&\int Q\Bigl(\log Q+\frac{\varepsilon}{\Theta}\Bigr)dz-\frac{\psi}{\Theta}=\int Q\log r\,dz\\
&=\int P\,(r\log r-r+1)\,dz\;\ge0 .
\end{aligned} \tag{35.67}
$$

The second equality uses $\int P=\int Q=1$. With $r=e^{\Delta\eta}$ the bracket is Gibbs's $\Delta\eta\,e^{\Delta\eta}+1-e^{\Delta\eta}$. Where $Q=0$ the product $r\log r$ is read as its limit 0, and the bracket is 1. The integral may be $+\infty$; the inequality then holds all the same. Equality holds only if $r=1$ except on a set of extension zero. If in addition $Q$ has the same mean energy $\bar\varepsilon$ as $P$, the terms with $\varepsilon$ cancel in (35.67), and the mean index of $Q$ is not less than $\bar\eta=(\psi-\bar\varepsilon)/\Theta$. That is the second theorem. $\square$

*An example.* Take one oscillator of angular frequency $\omega$ and mass 1, with $\varepsilon=\tfrac12(p^2+\omega^2q^2)$. Its canonical ensemble of modulus $\Theta$ has $\bar\varepsilon=\Theta$ (part 7). A different ensemble with the same mean energy spreads its systems evenly over all phases with $\varepsilon\le2\Theta$; these fill an ellipse of area $4\pi\Theta/\omega$. Its mean index is $-\log(4\pi\Theta/\omega)$, the canonical one is $-\log(2\pi\Theta/\omega)-1$, and the difference is $1-\log2=0.307$ in favor of the canonical ensemble (this book's example). An ensemble with all energies exactly $\Theta$ has no density in the phase plane at all, and the theorem does not compare it.

The average index with its sign reversed will turn out to stand for entropy, so the second theorem is the statement that among ensembles of a given mean energy the canonical one has the largest entropy. It compares ensembles. It does not say that an ensemble that is not canonical will become canonical.

#### 6. The differential equation

<figure id="fig35-9" class="fig gallery">
<a href="img/gibbs-1902-p043.jpg"><img src="img/gibbs-1902-p043.jpg" alt="Page 43: the differentiation that leads to the thermodynamic form, (105) to (107)." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.9.</strong> Page 43: the differentiation that leads to the thermodynamic form, (105) to (107). <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n66">Internet Archive</a></figcaption>
</figure>

The averages of the canonical ensemble depend on $\Theta$ and on the external coordinates. Gibbs differentiates the equation for $\psi$,

$$e^{-\psi/\Theta}=\int e^{-\varepsilon/\Theta}dz,$$

with respect to $\Theta$ and to each $a_i$, with the words: “If we imagine their values varied, and the ensemble distributed canonically according to their new values, we have by differentiation of the equation” the result. The derivatives are taken inside the integral. After multiplication by $\Theta e^{\psi/\Theta}$, and with $\bar u=\int uP\,dz$, the pages 43 and 44 arrive at

$$d\psi=\bar\eta\,d\Theta-\sum_i\bar A_i\,da_i,\tag{35.68}$$

Gibbs's (112), and, using $\bar\eta=(\psi-\bar\varepsilon)/\Theta$, at the third statement of (35.61), Gibbs's (114).[^352-14]

Pages 42 to 44 do not state when the derivative may be taken inside the integral. Here is a proof with sufficient conditions, a modern one. Put $\beta=1/\Theta$ and $Z(\beta,a)=\int e^{-\beta\varepsilon(z,a)}dz$. Assume:

1. $Z$ is finite for $\beta$ in an open interval, for all $a$ in an open region;
2. $\varepsilon$ is continuously differentiable in the $a_i$;
3. near each $(\beta,a)$ there is one function $M(z)$ with a finite integral such that $|\partial\varepsilon/\partial a_i|\,(1+|\varepsilon|)\,e^{-\beta'\varepsilon}\le M(z)$ for all $(\beta',a')$ in that neighborhood.

The derivatives in $\beta$, at fixed $a$, need the first premise only. Fix $\beta_0$ and $\delta>0$ so that $\beta_0\pm2\delta$ lie in the interval. For every real number $\varepsilon$ one has $|\varepsilon|\le(e^{\delta\varepsilon}+e^{-\delta\varepsilon})/\delta$ and $\varepsilon^2\le2(e^{\delta\varepsilon}+e^{-\delta\varepsilon})/\delta^2$. Hence for $|\beta-\beta_0|\le\delta$,

$$\begin{aligned}|\varepsilon|^k\,e^{-\beta\varepsilon}&\le C_\delta\,\bigl(e^{-(\beta_0-2\delta)\varepsilon}+e^{-(\beta_0+2\delta)\varepsilon}\bigr),\\&\qquad k=0,1,2,\end{aligned}\tag{35.69}$$

with a constant $C_\delta$ that does not depend on the phase. The right side has a finite integral by the first premise. By the mean value theorem each difference quotient of the integrand is bounded by the integrand's derivative at an intermediate point, and dominated convergence then allows the limit inside the integral. So $\partial Z/\partial\beta=-\int\varepsilon\,e^{-\beta\varepsilon}dz$, and a second derivative exists. With the third premise the same argument gives $\partial Z/\partial a_i=\beta\int A_i\,e^{-\beta\varepsilon}dz$, and it lets $\int\varepsilon\,e^{-\beta\varepsilon}dz$ be differentiated in $a_i$. Hence $\psi=-\Theta\log Z$ is differentiable, with

$$
\begin{aligned}
&\frac{\partial\psi}{\partial\Theta}=-\log Z-\frac{\bar\varepsilon}{\Theta}=\frac{\psi-\bar\varepsilon}{\Theta}=\bar\eta,\\
&\quad \frac{\partial\psi}{\partial a_i}=-\bar A_i .
\end{aligned} \tag{35.70}
$$

This is (35.68). Now $\bar\varepsilon=\psi-\Theta\bar\eta$ and $\bar\eta=\partial\psi/\partial\Theta$, both differentiable by the bounds above, and

$$
\begin{aligned}
&d\bar\varepsilon=d\psi-\Theta\,d\bar\eta-\bar\eta\,d\Theta\\
&\quad =-\Theta\,d\bar\eta-\sum_i\bar A_i\,da_i . \qquad\square
\end{aligned} \tag{35.71}
$$

No number of degrees of freedom was assumed to be large. The equation holds for $n=1$ as for $n=10^{24}$.


<figure id="fig35-10" class="fig gallery">
<a href="img/gibbs-1902-p044.jpg"><img src="img/gibbs-1902-p044.jpg" alt="Page 44: the equation of the thermodynamic form, (108) to (116)." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.10.</strong> Page 44: the equation of the thermodynamic form, (108) to (116). <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n67">Internet Archive</a></figcaption>
</figure>
#### 7. Two systems worked by hand

**The oscillator.** For $\varepsilon=\tfrac12(p^2+\omega^2q^2)$ the integral in (35.61) is a product of two Gaussian integrals, $\sqrt{2\pi\Theta}\cdot\sqrt{2\pi\Theta}/\omega$. So

$$\begin{gathered}\psi=-\Theta\log\frac{2\pi\Theta}{\omega},\qquad\bar\varepsilon=\Theta,\\\bar\eta=-\log\frac{2\pi\Theta}{\omega}-1.\end{gathered}\tag{35.72}$$

Take the frequency as an external coordinate, as when the stiffness of the spring is set from outside. Then $A=-\partial\varepsilon/\partial\omega=-\omega q^2$ and $\bar A=-\Theta/\omega$. The right side of (35.71) is

$$\begin{aligned}-\Theta\,d\bar\eta-\bar A\,d\omega&=\Bigl(d\Theta-\Theta\,\frac{d\omega}{\omega}\Bigr)+\Theta\,\frac{d\omega}{\omega}\\&=d\Theta ,\end{aligned}$$

which is $d\bar\varepsilon$.

**A gas between soft walls.** A hard wall has no derivative of the energy with respect to its position, so the third premise of part 6 does not apply to it. Take first a wall that yields: one particle of mass $m$ on a line with the potential energy $(q/a)^s$, where $s$ is a large even number. The energy is then small for $|q|<a$ and large beyond. The configuration integral is $\int e^{-(q/a)^s/\Theta}dq=2a\,\Gamma(1+1/s)\,\Theta^{1/s}$, where $\Gamma$ is Euler's gamma function. Hence $\bar A=\Theta\,\partial\log Z/\partial a=\Theta/a$ for every $s$. As $s$ grows the integral tends to $2a$, the length of a box with hard walls. So in this limit the force that belongs to the half width $a$ keeps the mean $\Theta/a$ for a box with hard walls. It takes both walls together: each wall of the box takes $\Theta/2a$ (this book's computation).

For $\nu$ point particles in a box of volume $v$, taken as the limit of soft walls in the same way, the integral in (35.61) is $v^\nu(2\pi m\Theta)^{3\nu/2}$, and

$$\begin{gathered}\psi=-\Theta\Bigl(\nu\log v+\tfrac32\nu\log(2\pi m\Theta)\Bigr),\\\bar p=-\frac{\partial\psi}{\partial v}=\frac{\nu\Theta}{v},\end{gathered}\tag{35.73}$$

where $\bar p$ is the mean pressure. So $\bar p\,v=\nu\Theta$: the law of Boyle, with the temperature replaced by the modulus. Gibbs writes it as $pv=\Theta\nu$ on p. 185.[^352-15]

The same $\psi$ gives the entropy side. By (35.70), and with $\bar\varepsilon=\tfrac32\nu\Theta$ from the Gaussian momentum integrals,

$$\begin{aligned}-\bar\eta&=\frac{\bar\varepsilon-\psi}{\Theta}\\&=\nu\log v+\tfrac32\nu\log(2\pi m\Theta)+\tfrac32\nu .\end{aligned}\tag{35.74}$$

The differential relation can be read off:

$$\begin{aligned}-\Theta\,d\bar\eta-\bar p\,dv&=\nu\Theta\,\frac{dv}{v}+\tfrac32\nu\,d\Theta-\nu\Theta\,\frac{dv}{v}\\&=d\bar\varepsilon .\end{aligned}$$

A slow change at constant $-\bar\eta$, the analogue of a change without exchange of heat, keeps $v\,\Theta^{3/2}$ constant, and with $\bar p\,v=\nu\Theta$ this is $\bar p\,v^{5/3}=$ constant. That is the adiabatic law of a gas whose ratio of specific heats is $5/3$ (this book's step). The expression (35.74) does not double when $\nu$ and $v$ are both doubled, because of the term $\nu\log v$; §35.6 returns to this.

### Consequence

Equation (114) stands in the book beside the equation of thermodynamics. The print writes the thermodynamic equation as (116), $d\varepsilon=T\,d\eta-A_1\,da_1-\ldots$, with $\eta$ for the entropy, the same letter that means the index elsewhere. With $S$ for the entropy it reads

$$d\varepsilon=T\,dS-\sum_iA_i\,da_i .\tag{35.75}$$

In words: the energy changes by the heat taken in, $T\,dS$, less the work done on the external bodies. The second term of (35.71) is that work, so $-\Theta\,d\bar\eta$ takes the place of the heat, and dividing it by $\Theta$ gives an exact differential, as (18.544) requires of heat divided by temperature. “This equation,” the page says of (114), “if we neglect the sign of averages, is identical in form with the thermodynamic equation”. The pairs are these: the modulus $\Theta$ stands where temperature stands; the average index with its sign reversed, $-\bar\eta$, stands where entropy stands; and $\psi$ stands where the free energy $\varepsilon-TS$ stands, since $\psi=\bar\varepsilon+\Theta\bar\eta$.[^352-16]

Gibbs calls these analogies. They stop short of an identification in three respects. First, the statistical equation is about averages over many systems, and a body on the table is one system. Second, to turn modulus into temperature needs a unit: one must set $T=K\Theta$ and $S=-\bar\eta/K$ with a constant $K$, the same for all bodies, which leaves (35.75) true. On p. 184 the book says: “We are not able to determine the numerical value of $K$, as it depends on the number of molecules in the bodies with which we experiment.”[^352-17] In later letters $1/K$ is the constant $k_{\rm B}$; the book of 1902 gives no number for it. Third, $d$ in (35.71) compares two canonical ensembles with slightly different $\Theta$ and $a_i$. It does not say that a change of the external bodies, carried out in time, turns the first ensemble into the second. It need not. Let the stiffness of an oscillator's spring be doubled at one instant. Positions and momenta have not had time to change, so the mean kinetic energy is still $\Theta/2$, while the mean potential energy is now $\Theta$. A canonical ensemble of an oscillator has the two equal, by (35.72) and the symmetry of the Gaussian integrals. So the new ensemble is not canonical (this book's example).

The book itself puts off the question of what the likeness proves: “How far, or in what sense, the similarity of these equations constitutes any demonstration of the thermodynamic equations, or accounts for the behavior of material systems, as described in the theorems of thermodynamics, is a question of which we shall postpone the consideration until we have further investigated the properties of an ensemble of systems distributed in phase according to the law which we are considering”.[^352-18] The preface says that the subject of these analogies is discussed somewhat at length in Chapter XIV. Two things that the second law also says are not in (35.71). Nothing in it makes $-\bar\eta$ increase; it relates neighboring states of equilibrium. And nothing in Chapter IV says why a given body should be represented by a canonical ensemble. Much later in the book Gibbs argues for that from a large system with one energy (pp. 179–183); §35.4 takes up that argument.

The equation holds for the averages. A body that is measured once has one energy, not the average of many. How far from $\bar\varepsilon$ can that one energy be? The same exponential answers the question, and Chapter VII of the book computes the answer.

## 35.3 New Haven, 1902. The spread, and six degrees against five

### Situation

The preface of Gibbs's book (§35.1) announces two results about the canonical ensemble. The first is the equation between averages that has the form of the thermodynamic one (§35.2). The second follows on the same page: “For the average square of the anomalies of the energy, we find an expression which vanishes in comparison with the square of the average energy, when the number of degrees of freedom is indefinitely increased.” An *anomaly* is a deviation from the average. The preface draws the conclusion that a canonical ensemble of systems whose number of degrees of freedom is of the order of the number of molecules in a body of experiment would appear to human observation as one in which all systems have the same energy.[^353-1]

The averaged equation by itself does not say this. A body on the table has one energy. If the energies of the copies were spread widely about their mean, the mean would describe no particular copy, and the likeness with thermodynamics would concern a quantity that no one measures on one body. The section asks when an average stands for one body. Chapter V of the book computes the average kinetic energy, and Chapter VII the mean square of the anomalies; the answer is a short formula, and the formula also leads to a difficulty that the book states and does not solve.

### Work

#### 1. The mean square of the anomaly

<figure id="fig35-11" class="fig gallery">
<a href="img/gibbs-1902-p072.jpg"><img src="img/gibbs-1902-p072.jpg" alt="Page 72: the average square of the anomaly of the energy, (205)." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.11.</strong> Page 72: the average square of the anomaly of the energy, (205). <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n95">Internet Archive</a></figcaption>
</figure>

The statement, with its premises, is

$$\langle(\varepsilon-\bar\varepsilon)^2\rangle=\Theta^2\,\Bigl(\frac{\partial\bar\varepsilon}{\partial\Theta}\Bigr)_a .\tag{35.121}$$

Here $\langle\ \rangle$ and the bar both mean the average over a canonical ensemble of modulus $\Theta$, and the subscript $a$ says that the external coordinates are held fixed. The premises are those of (35.61), with a finite mean of $\varepsilon^2$. No number of degrees of freedom is required to be large. In the book it is equation (205), on p. 72:

$$\overline{(\varepsilon-\bar\varepsilon)^2}=\Theta^2\,\frac{d\bar\varepsilon}{d\Theta}=-\Theta^3\,\frac{d^2\psi}{d\Theta^2}.$$

**The derivation in the book.** The average energy is $\bar\varepsilon=\int\varepsilon\,e^{(\psi-\varepsilon)/\Theta}dz$. Differentiate with respect to $\Theta$. The exponent depends on $\Theta$ through $\psi$ and through the divisor, and

$$\begin{aligned}\frac{\partial}{\partial\Theta}\,\frac{\psi-\varepsilon}{\Theta}&=\frac{\varepsilon-\psi}{\Theta^2}+\frac1\Theta\frac{d\psi}{d\Theta}\\&=\frac{\varepsilon-\bar\varepsilon}{\Theta^2},\end{aligned}\tag{35.122}$$

where the second line uses $d\psi/d\Theta=\bar\eta=(\psi-\bar\varepsilon)/\Theta$, which is part of the equation for $d\psi$, (35.68). So $d\bar\varepsilon/d\Theta$ is the average of $\varepsilon\,(\varepsilon-\bar\varepsilon)/\Theta^2$. Since the average of $\varepsilon-\bar\varepsilon$ is zero, the factor $\varepsilon$ may be replaced by $\varepsilon-\bar\varepsilon$, and (35.121) follows. The second form of (205) comes from $\bar\varepsilon=\psi-\Theta\,d\psi/d\Theta$, whose derivative is $-\Theta\,d^2\psi/d\Theta^2$.[^353-2]

**The conditions.** The one step that needs a justification is the differentiation under the integral. In the variable $\beta=1/\Theta$, with $Z=\int e^{-\beta\varepsilon}dz$, the exponential bound (35.69) shows that when $Z$ is finite on an open interval of $\beta$, it may be differentiated twice there, and that the mean of $\varepsilon^2$ is finite. So for an interior modulus no premise beyond those of (35.61) is needed. Then $\bar\varepsilon=-\partial\log Z/\partial\beta$, and one more derivative gives

$$\begin{aligned}-\frac{\partial\bar\varepsilon}{\partial\beta}&=\frac{1}{Z}\int\varepsilon^2e^{-\beta\varepsilon}dz-\bar\varepsilon^{\,2}\\&=\langle(\varepsilon-\bar\varepsilon)^2\rangle .\end{aligned}\tag{35.123}$$

Since $\partial/\partial\beta=-\Theta^2\,\partial/\partial\Theta$, this is (35.121) again. $\square$

Two consequences follow. The left side of (35.121) is an average of squares, so $\bar\varepsilon$ never decreases when the modulus rises. And it is zero only if the energy has one value on all phases except a set of extension zero. The book draws the first consequence for the potential energy on p. 72.[^353-3] The derivative $d\bar\varepsilon/d\Theta$ is the heat capacity at fixed external coordinates, measured in statistical units. So (35.121) reads: the mean square spread of the energy is the heat capacity times $\Theta^2$. A quantity that one finds by warming a body in a calorimeter fixes how much the energies of the copies differ.

*A check on a system that is not a set of springs.* Let $\varepsilon=\tfrac12p^2+q^4$, one degree of freedom. The momentum has the mean kinetic energy $\Theta/2$ and the mean square anomaly $\Theta^2/2$. For the coordinate, the substitution $u=q^4/\Theta$ turns the integrals into gamma integrals and gives the mean $\Theta/4$ and the mean square anomaly $\Theta^2/4$. Hence $\bar\varepsilon=\tfrac34\Theta$ and $\langle(\varepsilon-\bar\varepsilon)^2\rangle=\tfrac34\Theta^2$, which is $\Theta^2\,d\bar\varepsilon/d\Theta$ (this book's example).

#### 2. The kinetic energy

For the kinetic part the numbers come out without knowing anything of the forces. Let the kinetic energy be $\varepsilon_p=\tfrac12\sum_{ij}p_iB_{ij}(q)\,p_j$, where the matrix $B$, which may depend on the coordinates, is symmetric and positive definite. That premise is met by the kinetic energy of any set of mass points, with or without rigid bonds, in any coordinates. The momenta run over all real values. For a fixed configuration a linear change of variables turns the momenta into new variables $u_1,\ldots,u_n$ with $\varepsilon_p=\tfrac12\sum u_i^2$. Its Jacobian does not depend on the momenta. So, for each configuration, the canonical density in the $u_i$ is a product of $n$ equal Gaussians with $\langle u_i^2\rangle=\Theta$. The Gaussian integrals give $\langle u_i^4\rangle=3\Theta^2$, hence for one square

$$
\begin{gathered}
\Bigl\langle\tfrac12u_i^2\Bigr\rangle=\tfrac12\Theta,\\
\Bigl\langle\bigl(\tfrac12u_i^2-\tfrac12\Theta\bigr)^2\Bigr\rangle=\tfrac12\Theta^2 .
\end{gathered}
$$

The $n$ squares are independent, so their mean squares of anomaly add:

$$\begin{gathered}\bar\varepsilon_p=\tfrac12n\Theta,\qquad\langle(\varepsilon_p-\bar\varepsilon_p)^2\rangle=\tfrac12n\Theta^2,\\
\frac{\langle(\varepsilon_p-\bar\varepsilon_p)^2\rangle}{\bar\varepsilon_p^{\,2}}=\frac2n .\end{gathered}\tag{35.124}$$

These are Gibbs's (124), p. 47, (207), p. 72, and (209), p. 73. The first of them says that each square has the same mean, $\Theta/2$; Chapter 28 proved that for squared terms in (28.424). This section adds the spread.[^353-4]

The result for each configuration does not depend on the configuration. So the kinetic energy is independent of the potential energy $\varepsilon_q$, and the mean square of the anomaly of $\varepsilon=\varepsilon_p+\varepsilon_q$ is the sum of the two, which is Gibbs's (208).[^353-4]

*Harmonic systems.* If the potential energy is also a positive quadratic form in $n$ coordinates, measured from its least value $\varepsilon_a$, and $B$ does not depend on the coordinates, then the same computation applies to the coordinates. So $\bar\varepsilon-\varepsilon_a=n\Theta$, the mean square anomaly is $n\Theta^2$, and the ratio of the two is $1/n$ for the total energy. The book gives these in footnotes on pp. 54 and 72.[^353-5]

#### 3. Potential and total energy

For the whole energy the book compares with the mean kinetic energy, because that quantity does not depend on where the zero of the potential energy is put. With (35.121) and $d\bar\varepsilon_p/d\Theta=n/2$,

$$\begin{aligned}\frac{\langle(\varepsilon-\bar\varepsilon)^2\rangle}{\bar\varepsilon_p^{\,2}}&=\frac{4}{n^2}\frac{d\bar\varepsilon}{d\Theta}=\frac2n\,\frac{d\bar\varepsilon}{d\bar\varepsilon_p}\\&=\frac2n+\frac2n\,\frac{d\bar\varepsilon_q}{d\bar\varepsilon_p}.\end{aligned}\tag{35.125}$$

This is (211), with the potential part (210). The text below the equations says that the mean squares of the anomalies are very small “in comparison with the mean square of the kinetic energy”; the equations show that the comparison is with the square of the mean kinetic energy, $\bar\varepsilon_p^{\,2}$. The exception is named at once: unless $d\bar\varepsilon_q/d\bar\varepsilon_p$ “is of the same order of magnitude as $n$”.[^353-6] The ratio of heat capacity of the potential part to that of the kinetic part decides. If it stays bounded as $n$ grows, the ratio (35.125) falls like $1/n$.

#### 4. From a mean square to a share of systems

A small mean square does not by itself say how many systems are far from the mean. The step is short and modern. Let $\delta>0$. Every system with $|\varepsilon-\bar\varepsilon|\ge\delta$ contributes at least $\delta^2$ to the average of $(\varepsilon-\bar\varepsilon)^2$. Therefore the probability of such a system is at most

$$W\bigl(|\varepsilon-\bar\varepsilon|\ge\delta\bigr)\le\frac{\langle(\varepsilon-\bar\varepsilon)^2\rangle}{\delta^2}.\tag{35.126}$$

This is Chebyshev's inequality, with $W$ for probability; its premise is a finite mean square. Gibbs instead computes higher powers of the anomaly (part 6 below).

The numbers show what “large” does here. Take point atoms, whose energy is three squares each. For one atom the root of the mean square is $\sqrt{2/3}=0.816$ times the mean, and only about 9 systems in 100 have an energy within 10 percent of the mean (computed here from the distribution of three squares). For one gram-molecule of atoms, $N=6.02\times10^{23}$, a number that is later than the book of 1902, the relative root of the mean square is

$$\sqrt{\frac{2}{3N}}=1.05\times10^{-12}.\tag{35.127}$$

By (35.126) the share of systems that differ from the mean by more than one part in a million is then below $1.2\times10^{-12}$. The order of the two quantities matters. Fix the relative distance $\delta/\bar\varepsilon$ first; then the share of systems beyond it goes to zero as $n$ grows. For a fixed $n$ there are systems at any distance, with small probability.

#### 5. The shape of the distribution in energy

The mean square gives a width. The book also gives the shape. Let $V(\varepsilon)$ be the extension of all phases with energy below $\varepsilon$, and $\phi=\log dV/d\varepsilon$, so that $e^{\phi}d\varepsilon$ is the extension between $\varepsilon$ and $\varepsilon+d\varepsilon$. In a canonical ensemble the probability of an energy in that range is $e^{(\psi-\varepsilon)/\Theta+\phi}d\varepsilon$; Gibbs calls that coefficient, multiplied by the number of systems, the *density-in-energy*, (317). It is the product of a factor that falls with the energy and a factor that rises. Where it is greatest, at the most probable energy, $d\phi/d\varepsilon=1/\Theta$, which is (319); and an integration by parts shows that for more than two degrees of freedom $1/\Theta$ is also the average of $d\phi/d\varepsilon$, (321).[^353-17]

For an energy that is a sum of $n$ squares, such as the kinetic energy of $n$ degrees of freedom, the extension below $\varepsilon$ grows as $\varepsilon^{n/2}$, and the probability density of the energy is

$$p(\varepsilon)=\frac{\varepsilon^{n/2-1}\,e^{-\varepsilon/\Theta}}{\Theta^{n/2}\,\Gamma(n/2)}.\tag{35.128}$$

The most probable energy is $(n/2-1)\Theta$, one unit of $\Theta$ below the mean $n\Theta/2$. Chapter IX of the book argues that for very large $n$ the distribution about the most probable value approaches the “law of errors”, the Gaussian, with a mean square given by $-1/(d^2\phi/d\varepsilon^2)$ there, (343).[^353-18] For (35.128) that gives $(n/2-1)\Theta^2$, against the exact $n\Theta^2/2$; the two differ by the fraction $2/n$. A limit statement with a proof, in modern form: put $k=n/2$ and $\varepsilon/\Theta=k+x\sqrt k$. Then for each fixed $x$ the density of $x$ tends to the standard Gaussian,

$$\sqrt k\,\Theta\,p(\varepsilon)\;\longrightarrow\;\frac{e^{-x^2/2}}{\sqrt{2\pi}}\qquad(k\to\infty).\tag{35.129}$$

**Proof.** The logarithm of the left side is

$$\begin{aligned}&\tfrac12\log k+(k-1)\log(k+x\sqrt k)\\&\quad-k-x\sqrt k-\log\Gamma(k).\end{aligned}$$

Stirling's formula (proved in §28.1 for whole $k$; for $k=j+\tfrac12$ it follows from the whole case through $\Gamma(k)=(2j)!\sqrt\pi/(4^j\,j!)$) gives $\log\Gamma(k)=(k-\tfrac12)\log k-k+\tfrac12\log2\pi$, with an error that goes to zero as $k\to\infty$. Insert it. What remains is $(k-1)\log(1+x/\sqrt k)-x\sqrt k-\tfrac12\log2\pi$. For fixed $x$, $\log(1+x/\sqrt k)=x/\sqrt k-x^2/2k+O(k^{-3/2})$. So the whole tends to $-x^2/2-\tfrac12\log2\pi$. $\square$

The width in $x$ is fixed, so in the energy it is $\Theta\sqrt k$ while the mean is $\Theta k$. The share of systems within 10 percent of the mean is 0.093 for 3 squares, 0.30 for 30, 0.78 for 300 and 0.9999 for 3000 (computed here from (35.128)). The most common energy and the mean energy then differ by less than the width, and either may stand for the body.


<figure id="fig35-12" class="fig drawn">
<a href="fig/energy-spread.svg"><img src="fig/energy-spread.svg" alt="Three curves of the density of energy divided by its mean, for 2, 20 and 200 squares. The curve for 2 falls from the left edge; the curve for 200 is a narrow peak at 1." width="600" height="525"></a>
<figcaption><strong>Fig. 35.12.</strong> Modern reconstruction. The density in energy of the canonical ensemble for $n$ squares, the energy divided by its mean. </figcaption>
</figure>
#### 6. The higher powers

The book continues with all powers of the anomaly. With the operator $D=\Theta^2\,d/d\Theta$ it finds, on p. 78,

$$\begin{gathered}\overline{(\varepsilon-\bar\varepsilon)^2}=D\bar\varepsilon,\qquad\overline{(\varepsilon-\bar\varepsilon)^3}=D^2\bar\varepsilon,\\
\overline{(\varepsilon-\bar\varepsilon)^4}=D^3\bar\varepsilon+3\,(D\bar\varepsilon)^2,\end{gathered}$$

and two more.[^353-7] They follow from (35.122): for any function $u$ of the phase that does not depend on $\Theta$, $D\bar u=\overline{u\,(\varepsilon-\bar\varepsilon)}$, so each application of $D$ brings down one more factor of the anomaly. For the kinetic energy $D\bar\varepsilon_p=\tfrac12n\Theta^2$, and the powers of the anomaly, divided by the same power of the mean, are

$$\begin{aligned}&\text{second: }\frac2n,\qquad\text{third: }\frac8{n^2},\\&\text{fourth: }\frac{12}{n^2}+\frac{48}{n^3}.\end{aligned}\tag{35.130}$$

They fall off as the distribution narrows. A reader of the book who checks the powers of $\varepsilon_p$ on p. 76 will meet a misprint in (225): the first form prints $\tfrac n2\Theta+{}^2\Theta\,d/d\Theta$ where the operator must be $\tfrac n2\Theta+\Theta^2\,d/d\Theta$; the second form of the same line is right.[^353-8]

#### 7. Not observable, with an exception

From these results the book draws its conclusion on p. 74. For an ensemble whose number of degrees of freedom is of the order of the number of molecules in the bodies of experiment, the anomalies of the total, kinetic and potential energy “would be in general vanishing quantities, since such experience would not be wide enough to embrace the more considerable divergencies from the mean values, and such observation not nice enough to distinguish the ordinary divergencies. In other words, such ensembles would appear to human observation as ensembles of systems of uniform energy”.[^353-9]

The words “in general” are followed by the exception. It may happen that for particular moduli $d\bar\varepsilon_q/d\bar\varepsilon_p$ takes a very large value. To human observation the mean potential energy at such a critical modulus would then appear indeterminate within limits, and “such indeterminateness corresponds precisely to what we observe in experiments on the bodies which nature presents to us.” A footnote gives a fluid in a cylinder under a weighted piston, at the temperature at which the pressure of its saturated vapor carries the weight.[^353-10] Boiling is the case in point: a small change of temperature moves a large amount of energy.

A model of this book shows the mechanism with numbers. Let a system have $n$ degrees of freedom. Let its configurations fall into two regions, with constant potential energy 0 in the first and $n$ in the second, in a chosen unit of energy, and let the extension in configuration of the second be larger than that of the first by the factor $e^{n}$. The kinetic energy is the same in both. The canonical probability of the second region is then

$$w_2=\frac{1}{1+e^{\,n(1/\Theta-1)}},\tag{35.131}$$

and, adding the spread within a region to the spread between the regions,

$$\begin{gathered}\bar\varepsilon=\tfrac12n\Theta+n\,w_2,\\\langle(\varepsilon-\bar\varepsilon)^2\rangle=\tfrac12n\Theta^2+n^2w_2(1-w_2).\end{gathered}\tag{35.132}$$

At $\Theta=1$ one has $w_2=\tfrac12$, $\bar\varepsilon=n$, and a mean square anomaly of $n/2+n^2/4$. The ratio to $\bar\varepsilon^{\,2}$ tends to $1/4$, not to zero: half of the systems have an energy near $n/2$ and half near $3n/2$. The heat capacity there is $n/2+n^2/4$, which grows faster than $n$. At any other fixed modulus $w_2$ tends to 0 or to 1 as $n$ grows, and the relative mean square tends to zero. The critical region has a width in $\Theta$ of the order $1/n$. Across it the mean kinetic energy $n\Theta/2$ changes by a fraction of itself of the order $1/n$, which is the order that p. 73 gives for the intervals in which such large values occur.[^353-6]

#### 8. The forces, for which no such statement holds

The book asks the same question about the force $A$ on an external body, and there the answer is different. The mean square of the anomaly of $A$ cannot be found from $\psi$ by differentiation alone, because it contains the mean of the second derivative of the energy:

$$\begin{gathered}\overline{(A-\bar A)^2}=\Theta\Bigl(\overline{\frac{\partial^2\varepsilon}{\partial a^2}}-\frac{\partial^2\psi}{\partial a^2}\Bigr),\end{gathered}\tag{35.133}$$

which is (242), p. 81, for one external coordinate. The book says that the mean squares of the anomalies of the energy, and of the energy with the force, vanish in general for large $n$, but that it does not appear that the same can be asserted of the forces alone.[^353-11]

The soft wall of §35.2 shows why. One particle has the potential energy $(q/a)^s$. The force $A$ that belongs to the half width $a$, which takes both walls together, has the mean $\Theta/a$ for every even $s$, and the mean square of its anomaly is $s\,\Theta^2/a^2$ (computed here with the gamma integrals). The harder the wall, the larger the spread of the force, while its mean stays the same. For $\nu$ independent particles the relative mean square is $s/\nu$. It goes to zero as $\nu$ grows with the wall fixed, and grows without bound as the wall hardens with $\nu$ fixed (this book's example).

#### 9. Six degrees of freedom against five

<figure id="fig35-13" class="fig gallery">
<a href="img/gibbs-1902-p-x.jpg"><img src="img/gibbs-1902-p-x.jpg" alt="Page x of the preface: the degrees of freedom of a diatomic gas. Pencil marks are a reader’s." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.13.</strong> Page x of the preface: the degrees of freedom of a diatomic gas. Pencil marks are a reader’s. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n015">Internet Archive</a></figcaption>
</figure>

The formula (35.121) ties the spread to the heat capacity, and the heat capacity of a gas is measured. For a molecule treated as a set of squared terms the ensemble gives a definite value. If the energy of a molecule consists of $f$ squared terms, each has the mean $\Theta/2$, and the ratio of the specific heats at constant pressure and constant volume is $\gamma=1+2/f$, by (28.425).

The preface states where this fails. It first says: “In the present state of science, it seems hardly possible to frame a dynamic theory of molecular action which shall embrace the phenomena of thermodynamics, of radiation, and of the electrical manifestations which accompany the union of atoms. Yet any theory is obviously inadequate which does not take account of all these phenomena.” It goes on: “Even if we confine our attention to the phenomena distinctively thermodynamic, we do not escape difficulties in as simple a matter as the number of degrees of freedom of a diatomic gas. It is well known that while theory would assign to the gas six degrees of freedom per molecule, in our experiments on specific heat we cannot account for more than five. Certainly, one is building on an insecure foundation, who rests his work on hypotheses concerning the constitution of matter.”[^353-12] The same difficulty returns on p. 167, with a wider doubt before it. “The phenomena of radiant heat, which certainly should not be neglected in any complete system of thermodynamics, and the electrical phenomena associated with the combination of atoms, seem to show that the hypothesis of systems of a finite number of degrees of freedom is inadequate for the explanation of the properties of bodies.” A diatomic gas, the page goes on, “so far as it could be treated independently of the phenomena of radiation, or of any sort of electrical manifestations, would have six degrees of freedom for each molecule. But the behavior of such a gas seems to indicate not more than five.” A footnote on these difficulties refers to Boltzmann's paper of 1871.[^353-13]

In squares the numbers are these. Two atoms as points have six coordinates. If all six degrees contribute one square each, then $\gamma=4/3$; if five do, $\gamma=7/5$. If the sixth is a vibration, with a potential as well as a kinetic square, the count is seven and $\gamma=9/7$ (the last count is this book's addition; see §28.7). The measured ratio for air that Maxwell used was 1·408 (§28.7). So air agrees with five.

One case agrees with the theory as it stands. For a gas of single atoms the book takes three degrees of freedom for each atom, “which seems to be the case”.[^353-14] The ratio is then $5/3$. On p. 171 the book says of the theorem that connects the kinetic energy with its analogue of temperature that “we meet the gravest difficulties when we endeavor to apply the theorem to the theory of gases, except in the simplest case, that of the gases known as monatomic.”[^353-19] Section 28.7 gave the measurement for mercury vapor, 1.666 with Röntgen's value for air, and §32.5 the values 1·644 and 1·61 for argon, printed in 1895.

The book does not solve the difficulty, and it does not try. It says on p. x that difficulties of this kind have deterred the author from attempting to explain the mysteries of nature, and that the aim is the more modest one of deducing propositions of the statistical branch of mechanics, where nothing is assumed about the agreement of the hypotheses with nature.[^353-15] The theorem (35.121) is a statement of that kind. It holds for whatever Hamiltonian is put into it.

### Consequence

The canonical ensemble of a system with very many degrees of freedom has, except at critical moduli, a relative spread of energy of order $1/\sqrt n$. To observation it looks like an ensemble of one energy. The book says that the spread is in general not observable and names one place, a change of state, where it shows.

A later line belongs here by its date. In a paper signed in Bern on 27 March 1904, Albert Einstein derived the mean square of the energy deviation as $2\kappa T^2\,d\bar E/dT$, where $T$ is the temperature, $\bar E$ the mean energy and $\kappa$ a constant.[^353-16] With $\Theta=2\kappa T$ and $\bar\varepsilon=\bar E$ this is the right side of (35.121). Gibbs had printed the formula in March 1902 (§35.1). The paper of 1904 does not name Gibbs. What Einstein made of the formula is the subject of §35.9.

For the present the result suggests a shortcut. If almost all systems of a large canonical ensemble have nearly the same energy, then an ensemble in which every system has exactly one energy might serve as well. Gibbs's book takes up that ensemble in Chapter X, and §35.4 follows it: what a small part of such a system does, and which quantity then stands for temperature.

## 35.4 New Haven, 1902. One energy for all

### Situation

The first large tool of Gibbs's book (§35.1) is the canonical ensemble (35.61), in which the systems have different energies and the probability of a phase falls exponentially with the energy. The tenth chapter of the book turns to the opposite choice. Its subject is the case “in which all systems of the ensemble have the same energy”.[^354-1]

The second choice had been made before. Maxwell had counted many systems with one total energy in a paper read in 1878 and printed in 1879 (§28.8), and Boltzmann in 1871 had started from one energy for a gas and a body in it, and had arrived at an exponential factor for the body (Chapter 24, (24.133)–(24.139)).

Boltzmann's paper of 1884 had given collections of both kinds names, *Holode* and *Ergode* (§35.1). Gibbs's preface names a paper of Boltzmann of 1871 as the place where the consideration of many systems “is perhaps first found”.[^354-2]

Gibbs's own remark on the standing of the two is this: “From a certain point of view, the microcanonical distribution may seem more simple than the canonical, and it has perhaps been more studied, and been regarded as more closely related to the fundamental notions of thermodynamics.” The sentence that closes the paragraph gives a reason for the other preference: “analytically the canonical distribution is much more manageable than the microcanonical.”[^354-3]

The word “microcanonical” is Gibbs's. An ensemble is first given a uniform density between two energies $\varepsilon'$ and $\varepsilon''$, and no density outside. The two energies are then brought together: “We shall call the limiting distribution at which we arrive by this process microcanonical.” The limit is that of a thin shell. It is the measure (28.422) of Chapter 28, in which an element of the surface has the weight $1/|\nabla H|$, and not the area.[^354-4] Boltzmann's Ergode is also a collection of systems with one energy. The paper gives it a density over all the coordinates and momenta but one, with the derivative of the kinetic energy by the remaining momentum in the denominator.[^354-5] In this book's comparison that is the weight $1/|\nabla H|$ of the thin shell, so the Ergode is the ensemble that Gibbs calls microcanonical; its analogue of entropy is compared with Gibbs's in subsection 7.

The question of this section is whether the choice matters. A canonical ensemble has a modulus $\Theta$ and a spread of energies. A microcanonical ensemble has no spread and no modulus. Do the two give the same distribution for a body, and the same equation between heat and work?

### Work

#### 1. A part of a shell

<figure id="fig35-14" class="fig gallery">
<a href="img/gibbs-1902-p115.jpg"><img src="img/gibbs-1902-p115.jpg" alt="Page 115: the opening of Chapter X, on systems that all have the same energy. Pencil marks are a reader’s." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.14.</strong> Page 115: the opening of Chapter X, on systems that all have the same energy. Pencil marks are a reader’s. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n138">Internet Archive</a></figcaption>
</figure>

Let a system consist of two parts. Its phase is $z=(z_1,z_2)$. The premises are these.

1. The energy is $\varepsilon_1(z_1)+\varepsilon_2(z_2)$: there is no energy of interaction, and the external coordinates are fixed.
2. Both energies have a least value, taken as zero.
3. The extension of phase of part 2 below the energy $y$, $V_2(y)=\int_{\varepsilon_2<y}dz_2$, is finite, and it has a continuous derivative $\omega_2(y)=dV_2/dy$ for all real $y$; it is zero for $y\le0$. The extension of part 1 below any energy is finite.

For the whole system write in the same way $V(E)$ for the extension below $E$, and $\omega(E)=dV/dE$. Gibbs writes $e^{\phi}$ for $\omega$. Let $E$ be an energy with $\omega(E)>0$, and let the whole be distributed microcanonically with the energy $E$. Then part 1 has in its own phase the probability density

$$
\begin{gathered}
P_1(z_1)=\frac{\omega_2\bigl(E-\varepsilon_1(z_1)\bigr)}{\omega(E)}\\
\;\longrightarrow\;\frac{e^{-\beta\varepsilon_1(z_1)}}{Z_1},\\
\beta=\lim\frac{\omega_2'(E)}{\omega_2(E)} .
\end{gathered} \tag{35.181}
$$

The equality is exact for every size of part 2. The arrow is a limit, with conditions given below.

**Proof of the equality.** This is a modern proof. Take the shell $E<\varepsilon_1+\varepsilon_2<E+\delta$. A set $A$ of phases of part 1 has in the shell the extension
$$\int_A\bigl[V_2(E+\delta-\varepsilon_1)-V_2(E-\varepsilon_1)\bigr]dz_1 .$$
The probability of $A$ is this divided by $V(E+\delta)-V(E)$. Divide both by $\delta$. The difference quotient of $V_2$ is a mean value of $\omega_2$ over an interval of length $\delta$. For $\delta<1$ it is bounded by the largest value of $\omega_2$ up to $E+1$, and it is zero where $\varepsilon_1\ge E+1$. The set where $\varepsilon_1<E+1$ has a finite extension. So the limit $\delta\to0$ may be taken under the integral. The probability of $A$ becomes $\int_A\omega_2(E-\varepsilon_1)\,dz_1/\omega(E)$. The choice of $A$ as the whole space shows that $\omega(E)=\int\omega_2(E-\varepsilon_1)\,dz_1$.

The density depends on $z_1$ through $\varepsilon_1$ alone. The reason is visible in the proof: a phase of part 1 with more energy leaves less for part 2, and part 2 then has a smaller extension of phase for it to be combined with.

**Proof of the limit.** Now take a sequence of second parts, numbered by $k$, and for each a total energy $E_k$. Assume two things. First, for each $x\ge0$,
$$\frac{\omega_{2,k}(E_k-x)}{\omega_{2,k}(E_k)}\longrightarrow e^{-\beta x}.$$
Second, these ratios are bounded, for all large $k$, by one function $b(x)$ for which $\int b(\varepsilon_1(z_1))\,dz_1$ is finite. Then divide the numerator and the denominator of $P_1$ by $\omega_{2,k}(E_k)$. The numerator tends to $e^{-\beta\varepsilon_1}$. By the bound, the denominator, which is the integral of the numerator, tends to $Z_1=\int e^{-\beta\varepsilon_1}dz_1$. So the density tends to $e^{-\beta\varepsilon_1}/Z_1$ at each phase. Both sides are probability densities, so the probability of each set of phases converges too: the positive part of the difference is at most the limit density, and the positive and negative parts have equal integrals.

The first assumption holds if the slope of $\log\omega_{2,k}$ at $E_k-s$ tends to $\beta$ uniformly for $0\le s\le x$, by the mean value theorem. That is the sense of the last formula in (35.181). The result is the canonical law (35.61) for part 1, with $\Theta=1/\beta$.

#### 2. A bath of squares

Let part 2 be a bath whose energy is a sum of $m$ squares of coordinates or momenta, $\varepsilon_2=u_1^2+\dots+u_m^2$, as for the kinetic energy of $m$ velocity components. The letter $m$ counts squares; Gibbs's $n$ counts degrees of freedom. The set $\varepsilon_2<y$ is a ball of radius $\sqrt y$ in $m$ dimensions, so $V_2=\pi^{m/2}y^{m/2}/\Gamma(m/2+1)$ and $\omega_2=\pi^{m/2}y^{m/2-1}/\Gamma(m/2)$. The premise 3 holds for $m\ge3$. Fix the energy of the bath for each square, $E=m\Theta/2$. The ratio of the limit is

$$
\begin{aligned}
\frac{\omega_2(E-x)}{\omega_2(E)}&=\Bigl(1-\frac{2x}{m\Theta}\Bigr)^{m/2-1}\\
&\longrightarrow e^{-x/\Theta}
\end{aligned}\tag{35.182}
$$

for each fixed $x$; for $x\ge E$ the ratio is zero. Since $1-s\le e^{-s}$, the ratio is at most $e^{-(1-2/m)x/\Theta}$. For all $m\ge M$ one may take $b(x)=e^{-(1-2/M)x/\Theta}$. Its integral over the phases of part 1 is the integral of (35.61) at the modulus $\Theta/(1-2/M)$. The premises of (35.61) make that integral finite on an open interval of moduli around $\Theta$, so a large enough $M$ exists.

How fast is the limit reached? With $t=x/\Theta$, the expansion of the logarithm gives

$$
\begin{aligned}
&\Bigl(\frac m2-1\Bigr)\log\Bigl(1-\frac{2t}m\Bigr)+t\\
&\quad =\frac{2t-t^2}{m}+O\Bigl(\frac1{m^2}\Bigr).
\end{aligned} \tag{35.183}
$$

At an energy of a few $\Theta$ the relative error is of the order $1/m$. It is not small for all energies at once. At $x=E/2=m\Theta/4$ the ratio of (35.182) to $e^{-x/\Theta}$ is $0.761$ for $m=10$, $1.3\times10^{-4}$ for $m=100$ and $2.3\times10^{-42}$ for $m=1000$. The limit is taken at a fixed energy of the part, and then the bath grows.

The smallest case shows the whole normalized density. Let part 1 be a single square, $\varepsilon_1=u^2$. Then $\omega(E)$ is that of $m+1$ squares, and (35.181) gives

$$
\begin{gathered}
P_1(u)=\frac{\Gamma\bigl(\frac{m+1}2\bigr)}{\sqrt{\pi E}\;\Gamma\bigl(\frac m2\bigr)}\Bigl(1-\frac{u^2}{E}\Bigr)^{m/2-1},\\
 u^2<E.
\end{gathered} \tag{35.184}
$$

Compare it with the canonical density $e^{-u^2/\Theta}/\sqrt{\pi\Theta}$ at the modulus $\Theta=2E/(m+1)$. With that choice the square has the same mean energy, $\Theta/2$, in both, because the $m+1$ squares of the shell share $E$ equally. At $u^2=3\Theta$ the exact density divided by the canonical one is $0.797$ for $m=10$, $0.992$ for $m=100$ and $0.9992$ for $m=1000$. These numbers are this book's.

Boltzmann's second paper of 1871 had taken this road for atoms of a gas and a body among them, with many atoms and a small body, and had reached the factor $e^{-h\chi_1}$ in the potential energy $\chi_1$ of the body ((24.137) and (24.138)). That paper rested on the hypothesis that the atoms of warm bodies run through all states compatible with their energy, and said that the proof of this had not yet been given ((24.135) and (24.139)).


<figure id="fig35-15" class="fig drawn">
<a href="fig/shell-and-bath.svg"><img src="fig/shell-and-bath.svg" alt="Density on a logarithmic scale against the square of the coordinate. The canonical law is a straight line; the exact curve for a bath of 10 squares falls away and ends; the curve for 100 squares stays near the line." width="600" height="875"></a>
<figcaption><strong>Fig. 35.15.</strong> Modern reconstruction. One square with a bath of $m$ squares and one total energy $E=(m+1)\Theta/2$: the exact density and the canonical limit. </figcaption>
</figure>
#### 3. Gibbs's argument for the bath

Gibbs comes to the bath in Chapter XIV from the side of the thermometer. A body is given a temperature by placing it in a bath. Which ensemble represents it then? Body and bath together are taken microcanonically, and the bath is made larger. The argument on pp. 180–182 does not integrate the bath out as (35.181) does. It takes the whole system canonically with the modulus $\Theta$. Then the body, which has a separate energy, is canonical with the same modulus. That is exact. The canonical ensemble of the whole is a mixture of microcanonical ensembles of different energies. By (35.121) the energy of the whole has a mean square spread $(\Delta\varepsilon)^2=\Theta^2\,d\bar\varepsilon/d\Theta$, and Gibbs finds the change of modulus that moves the mean energy by $\Delta\varepsilon$:
$$(\Delta\Theta)^2=\frac{2\Theta^2}{n}\,\frac{d\bar\varepsilon_p}{d\bar\varepsilon},$$
where $\bar\varepsilon_p=n\Theta/2$ is the mean kinetic energy. This tends to zero as the bath grows, since $d\bar\varepsilon_p/d\bar\varepsilon$ cannot exceed $1$ (this book's remark): the mean potential energy does not fall when the modulus rises, because its derivative by $\Theta$ is its mean square deviation divided by $\Theta^2$. So a change of the modulus by $2\Delta\Theta$, which covers the spread of the energies in the mixture, has a vanishing effect on the body.[^354-6]

The next step is the one to watch. The shift raises the energy of each microcanonical member of the mixture. “We may assume that they will all be affected in about the same way, as all the differences which come into account may be treated as small.” A footnote on the same page grants that an observer with a finer perception would see the differences of energy among the phases of the body as large, and holds that the parts that belong to two of these shells would still not be told apart when the bath is large enough. If each member is affected in the same way as the mixture, then each member hardly changes. The members near the mean therefore give the body the same distribution, and that distribution must be the canonical one of the mixture. The conclusion reads: “If a system of a great number of degrees of freedom is microcanonically distributed in phase, any very small part of it may be regarded as canonically distributed.” A footnote adds the premise that the part “may be regarded as having separate energy”.[^354-7]

The assumption in that step does not follow from the smallness of the spread. This book's example: let a bath have $\omega_2(y)=y^{m/2-1}\bigl(1+\tfrac12\sin(y/\ell)\bigr)$ for $y>0$, and zero for $y\le0$, with $m\ge3$ and a small fixed length $\ell$ on the energy scale. It is a choice made for the test, not a model of matter. Take the whole canonically with the modulus $\Theta$. The part then has the density proportional to $e^{-\varepsilon_1/\Theta}$ exactly. For large $m$ the oscillation averages out of the energy of the whole: its spread divided by its mean is about $\sqrt{2/m}$, and $\Delta\Theta$ is about $\Theta\sqrt{2/m}$. So the conditions of the argument are met. But the members of the mixture do not agree with each other. Take $x=\pi\ell$, and members with energies $E$ near $m\Theta/2$. The ratio $\omega_2(E-x)/\omega_2(E)$ compares the densities of the part at $\varepsilon_1=x$ and at $\varepsilon_1=0$ in the member of energy $E$. For large $m$ this ratio, divided by $e^{-x/\Theta}$, is close to $1$ where $\sin(E/\ell)=0$ and close to $1/3$ where $\sin(E/\ell)=1$. A mixture averages over the oscillation. A single shell does not. What a proof needs is a property of the single shell, the first assumption under (35.181). It holds for the bath of squares. For a bath of general constitution it has to be shown, and the pages read do not show it.

#### 4. Heat and work on one shell

The second question is the equation of thermodynamics. Gibbs finds on a shell
$$
\begin{aligned}
&d\varepsilon=e^{-\phi}V\,d\log V-\overline{A_1}|_\varepsilon\,da_1-\overline{A_2}|_\varepsilon\,da_2\\
&\quad -\dots,
\end{aligned}
$$
his (418), where $\overline{A}|_\varepsilon$ is the average over the microcanonical ensemble of the force with which the system acts on the external coordinate $a$. In the letters of this book:

$$
d\varepsilon=\frac{V}{\omega}\,d\log V-\sum_i\bar A_i\,da_i .\tag{35.185}
$$

“It will be observed that the two last equations have the form of the fundamental differential equations of thermodynamics, $e^{-\phi}V$ corresponding to temperature and $\log V$ to entropy.”[^354-8] The equation holds for each number of degrees of freedom, one included.

**The original argument.** Gibbs takes the shell as a narrow Gaussian in the energy, integrates by parts, and finds a relation between $\bar A_i\,e^{\phi}$ and $\partial V/\partial a_i$ up to unknown functions of the external coordinates. These are removed by following the relation down to the least energy, where the kinetic energy is zero for all systems.[^354-9]

**A modern proof.** The premises are these. The energy $H(z,a)$ has continuous first derivatives. The sets $H<\varepsilon'$ are bounded, for $\varepsilon'$ near $\varepsilon$ and $a$ near its value. The shell means are defined by $\langle g\rangle_x\,\omega(x)=\frac d{dx}\int_{H<x}g\,dz$, and both $\omega(x,a)$ and $\omega\,\langle A_i\rangle$ are continuous in $(x,a)$, where $A_i=-\partial H/\partial a_i$; finally $\omega>0$. Replace the sharp edge of the set $H<\varepsilon$ by a smooth step $S_\sigma(\varepsilon-H)$, which rises from $0$ to $1$ within a width $\sigma$, and set $V_\sigma=\int S_\sigma(\varepsilon-H)\,dz$. Differentiation under the integral is allowed on a bounded set, and gives
$$
\begin{gathered}
\frac{\partial V_\sigma}{\partial\varepsilon}=\int S_\sigma'(\varepsilon-x)\,\omega(x,a)\,dx,\\
\frac{\partial V_\sigma}{\partial a_i}=\int S_\sigma'(\varepsilon-x)\,\omega(x,a)\,\langle A_i\rangle_x\,dx .
\end{gathered}
$$
The function $S_\sigma'$ is not negative, has the integral 1 and lives within the width $\sigma$. So the right sides tend, uniformly near the point, to $\omega$ and $\omega\bar A_i$, while $V_\sigma\to V$. Hence $V$ has these derivatives:
$$dV=\omega\Bigl(d\varepsilon+\sum_i\bar A_i\,da_i\Bigr).$$
Divide by $\omega$ and write $dV=V\,d\log V$. This is (35.185).

**One oscillator.** Take $H=p^2/2+a^2q^2/2$, where the external coordinate $a$ is the frequency. The set $H<\varepsilon$ is an ellipse of area $V=2\pi\varepsilon/a$, so $\omega=2\pi/a$ and $V/\omega=\varepsilon$. The force is $A=-aq^2$, and its shell mean is $-\varepsilon/a$. Then $(V/\omega)\,d\log V=\varepsilon(d\varepsilon/\varepsilon-da/a)$ and $-\bar A\,da=\varepsilon\,da/a$; the sum is $d\varepsilon$. When $\log V$ is held fixed, $\varepsilon/a$ stays fixed. This is a statement about two ensembles with neighboring energies and frequencies. It does not say what happens to one oscillator whose frequency is changed in time.

The same $V/\omega$ has a second property. In a canonical ensemble its mean is the modulus:

$$
\Bigl\langle\frac{V}{\omega}\Bigr\rangle_{\Theta}=\Theta .\tag{35.186}
$$

This is Gibbs's (362). He remarks that it “is subject to no restriction in regard to the value of $n$”.[^354-10] **Proof.** The density of the energy in the canonical ensemble is $\omega(\varepsilon)\,e^{(\psi-\varepsilon)/\Theta}$. The factor $\omega$ cancels, and the mean is $e^{\psi/\Theta}\int V e^{-\varepsilon/\Theta}d\varepsilon$, taken from the least energy, where $V=0$. Integrate by parts. The boundary term $-\Theta Ve^{-\varepsilon/\Theta}$ vanishes at the lower end with $V$. At the upper end, take a larger modulus $\Theta'$ at which the integral of (35.61) is still finite: then $V(\varepsilon)\le e^{\varepsilon/\Theta'}\int e^{-H/\Theta'}dz$, so $Ve^{-\varepsilon/\Theta}$ tends to zero. What remains is $\Theta e^{\psi/\Theta}\int\omega e^{-\varepsilon/\Theta}d\varepsilon=\Theta$. The premises are those of (35.61), with $V$ the integral of $\omega$.

#### 5. Three pairs

Gibbs has thus two pairs of quantities that satisfy an equation of the form $d\varepsilon=T\,dS-A\,da$, and Chapter XIV adds a third, built on $\phi=\log\omega$ in place of $\log V$.[^354-11]

| Pair | “Temperature” | “Entropy” | The equation is exact for |
|---|---|---|---|
| canonical | $\Theta$ | $-\bar\eta$ | averages over the canonical ensemble |
| volume of the shell | $V/\omega$ | $\log V$ | each shell, with averaged forces |
| surface of the shell | $d\varepsilon/d\phi$ | $\phi$ | $\varepsilon(\phi,a)$, with forces defined by $-\partial\varepsilon/\partial a$ at fixed $\phi$ |

In the third pair the equation is the total differential of the function $\varepsilon(\phi,a)$. Its physical content lies in the meaning of the force $-(\partial\varepsilon/\partial a)_\phi$, which Gibbs relates to the value of $a$ that is most probable.

For $m$ squares, with $V$ proportional to $\varepsilon^{m/2}$, the three temperatures can be written out:

$$
\begin{gathered}
\Theta=\frac{2\bar\varepsilon}{m},\\
\frac{V}{\omega}=\frac{2\varepsilon}{m},\qquad\frac{d\varepsilon}{d\phi}=\frac{2\varepsilon}{m-2}.
\end{gathered}\tag{35.187}
$$

The first two agree for every $m$ when $\varepsilon=\bar\varepsilon$. The third is three times the second at $m=3$, one and a half times at $m=6$, and larger by one part in a thousand at $m=2000$. At $m=2$ it is infinite, and at $m=1$ negative.

The entropies differ too. For squares $-\bar\eta=\frac m2\bigl(\log(\pi\Theta)+1\bigr)$. At $\varepsilon=m\Theta/2$, Stirling's formula (§28.1; for odd $m$ as in §35.3) for $\Gamma(m/2+1)$ gives $-\bar\eta-\log V\approx\tfrac12\log(\pi m)$. The exact difference is $1.000$ for $m=2$, $2.079$ for $m=20$, $3.222$ for $m=200$ and $5.524$ for $m=20\,000$, while $-\bar\eta$ itself, at $\Theta=1$, is $1.07\,m$. The difference grows without limit, but its ratio to either entropy tends to zero. Gibbs states in Chapter IX that the corresponding difference between $-\bar\eta$ and $\phi$ at the most common energy is of the order of $\log n$.[^354-12]

Which pair is the temperature and the entropy? Gibbs answers that the canonical quantities give “the most complete correspondence” with the equation of thermodynamics, although the canonical ensemble itself “may seem to some artificial”. Between the two pairs of the shell, average values favor $\log V$, and the simplicity of the definition favors $\phi$; and with $\phi$ one is “embarrassed by the necessity of making numerous exceptions for systems of one or two degrees of freedom”. The book does not fix one of them.[^354-13]

#### 6. Parts, and two bodies joined

A temperature must be the same in the parts of a body at equilibrium, and two bodies at one temperature must keep it when joined. Three statements are to be held apart.

**First: the parts of one shell.** Let $\varepsilon=\varepsilon_1+\varepsilon_2$ as before, and let $V_1$ also have a derivative $\omega_1$ that is positive for positive energies. Then

$$
\Bigl\langle\frac{V_1}{\omega_1}\Bigr\rangle_E=\Bigl\langle\frac{V_2}{\omega_2}\Bigr\rangle_E=\frac{V(E)}{\omega(E)} .\tag{35.188}
$$

**Proof.** The energy $\varepsilon_1=x$ has on the shell the density $\omega_1(x)\,\omega_2(E-x)/\omega(E)$, by (35.181) taken over all phases with $\varepsilon_1=x$. In the mean of $V_1/\omega_1$ the factor $\omega_1$ cancels, and there remains $\int V_1(x)\,\omega_2(E-x)\,dx/\omega(E)$. The integral is the extension of the whole below $E$: for each phase of part 2, part 1 has the room $V_1(E-\varepsilon_2)$. So it is $V(E)$. The second equality is the same with the parts exchanged. Gibbs obtains the statement in Chapter X and reads it as the equality of the temperatures of the parts. A footnote there says that an ensemble of a whole with exactly separate parts is “too arbitrary a conception to have a real interest”, and that the interest lies in cases where the separation holds nearly.[^354-14]

**Second: two isolated bodies joined.** Let each have its own energy, with equal values of $V/\omega$, and let them then be placed in one shell with the sum of the energies. The value need not stay. This book's example: take twice $V(\varepsilon)=\varepsilon+\varepsilon^2$, a function chosen for the test, increasing and zero at $\varepsilon=0$. At $\varepsilon=1$ each has $V/\omega=2/3$. The joined system at $E=2$ has $\omega_{12}=\int_0^2\omega(x)\,\omega(2-x)\,dx=46/3$ and $V_{12}=\int_0^2\omega(x)\,V(2-x)\,dx=10$, so $V_{12}/\omega_{12}=15/23$, less than $2/3$ by one part in 46. Gibbs gives the general reason: by (35.188) the joined value is the mean of $V_1/\omega_1$ over the divisions of the energy, and that equals the value at the mean division if $V_1/\omega_1$ is linear in the energy. “Therefore the equation in question cannot be true in general. It is true, however, in some very important particular cases, as when the energy is a quadratic function of the $p$'s and $q$'s, or of the $p$'s alone.”[^354-15] A pure power $V\propto\varepsilon^s$ keeps the value as well.

**Third: the most probable division.** For $d\varepsilon/d\phi$ the equality holds at a different place. The most probable value of $\varepsilon_1$ maximizes $\omega_1(x)\,\omega_2(E-x)$. If both factors vanish at the ends of the range and are smooth and positive inside, the maximum lies inside, and there

$$
\frac{d\phi_1}{d\varepsilon_1}=\frac{d\phi_2}{d\varepsilon_2}\tag{35.189}
$$

(Gibbs's (488)). Gibbs asks for more than two degrees of freedom in each part, which gives the vanishing at the ends.[^354-16] The value of the whole need not be the common value of the parts. For squares, $m_1=6$ and $m_2=10$, the parts have $d\varepsilon_i/d\phi_i=2E/(m_1+m_2-4)=0.167\,E$ at the most probable division, and the whole has $2E/(m_1+m_2-2)=0.143\,E$; this computation is this book's. With three parts Gibbs finds that the most probable set of energies differs from the set of the most probable single energies, and writes: “These distinctions vanish for very great values of $n_1$, $n_2$, $n_3$.”[^354-17]

The canonical pair meets the tests of this subsection without such reservations. Two independent canonical ensembles of one modulus have the product of their densities, $e^{(\psi_1+\psi_2-\varepsilon_1-\varepsilon_2)/\Theta}$, which is canonical for the pair with the same modulus, exactly.

#### 7. One system in the course of time

Gibbs says of the microcanonical ensemble that it “in many cases represents simply the *time-ensemble*, or ensemble of phases through which a single system passes in the course of time.”[^354-18] In the chapter on the bath there is a reservation: “The series of phases through which the whole system runs in the course of time may not be entirely determined by the energy, but may depend on the initial phase in other respects.” In such cases, the page continues, the microcanonical ensemble includes all the time-ensembles “in the proportion which seems least arbitrary”.[^354-19] So the replacement of one system by the shell is not claimed as a theorem. Its condition is (28.427): no part of the shell that has a probability other than 0 or 1 is carried into itself.

Boltzmann's paper of 1884 had put the condition in a footnote: “Jedesmal, wenn jedes einzelne System der Monode im Verlaufe der Zeit alle an den verschiedenen Systemen gleichzeitig neben einander vorkommenden Zustände durchläuft, kann an Stelle der Monode ein einziges System gesetzt werden.” (“Whenever each single system of the Monode runs in the course of time through all states that occur side by side and at once in the different systems, a single system can be put in place of the Monode”, this book's translation.)[^354-20] In that paper an Ergode is a collection, and the step to one system needs a further property.

The same paper had the analogy with heat for the Ergode. The added heat of the whole collection, divided by its kinetic energy, is the differential of a function, which the print writes as $\log\bigl(\int\psi^{g/2}d\sigma\bigr)^{2/g}$; there $\psi$ is the kinetic energy, $g$ the number of coordinates, and $d\sigma$ an element of the space of the coordinates.[^354-21] In this book's reading the integral is proportional to $V$, so the function is $(2/g)\log V$ plus a constant. The link with (35.185) is an identity that Gibbs also proves. Let $\varepsilon_q$ be the potential energy and $\varepsilon_p$ the kinetic energy. Let $\varepsilon_p$ be a sum of $n$ squares of momenta, after a linear change of the momenta at each configuration, and let $n\ge1$. At the configuration $q$ the momenta with $\varepsilon_p<\varepsilon-\varepsilon_q$ fill a ball, of volume proportional to $(\varepsilon-\varepsilon_q)^{n/2}$, with a positive factor $c(q)$ from the change of variables. So $V=\int c\,(\varepsilon-\varepsilon_q)^{n/2}dq$ over the configurations with $\varepsilon_q<\varepsilon$, and $\omega=\frac n2\int c\,(\varepsilon-\varepsilon_q)^{n/2-1}dq$, on the premise that the derivative may be taken under the integral. The shell mean of $\varepsilon_p=\varepsilon-\varepsilon_q$ is $\frac n2\int c\,(\varepsilon-\varepsilon_q)^{n/2}dq/\omega$. Hence

$$
\frac V\omega=\frac2n\,\langle\varepsilon_p\rangle_\varepsilon .\tag{35.190}
$$

This is in Gibbs's (375)–(377).[^354-22] With $g=n$, the two equations agree for one system of the collection: $\frac2n\langle\varepsilon_p\rangle\,d\log V=(V/\omega)\,d\log V$. They divide the same product in two ways. Boltzmann takes the mean kinetic energy as the divisor of the heat, and then the function is $\frac2n\log V$. Gibbs takes the pair $(e^{-\phi}V,\log V)$ of (35.185), so the factor $\frac2n$ goes into the temperature, $V/\omega=\frac2n\langle\varepsilon_p\rangle$.

#### 8. The unit of temperature

Every quantity so far is measured in units of mechanics. To compare with a thermometer, Gibbs multiplies $\Theta$, $V/\omega$ and $d\varepsilon/d\phi$ by a constant $K$, and divides the three entropies by it. “We are not able to determine the numerical value of $K$, as it depends on the number of molecules in the bodies with which we experiment.” For a monatomic gas of $\nu$ atoms Gibbs writes $d\bar\varepsilon_p/d\Theta=\tfrac32\nu$ and $d\varepsilon_p/dT=c_v$, where $c_v$ is the specific heat of the mass considered at constant volume in the limit of great rarefaction. Gibbs sets the two energies equal and obtains $1/K=d\Theta/dT=2c_v/(3\nu)$, number (493) of the book. A measured $c_v$ gives $1/K$ only if $\nu$ is known.[^354-23]

### Consequence

The canonical law has two readings in the book. In Chapter IV it is chosen. In Chapter XIV it is what a small part of a large system with one energy has, and (35.181) puts the second reading on two premises that can be checked: no energy of interaction, and a slope of $\log\omega$ of the bath that settles at a limit. For a bath of squares the premises hold, and the error at a fixed energy is of the order of one over the number of squares. The equation between heat and work holds on each shell as it does on the canonical average, with other quantities in the places of temperature and entropy. For large systems the three pairs come together in the sense computed above: the temperatures in ratio, the entropies up to a term of the order of the logarithm of the size.

For equilibrium, then, the two choices lead to the same laws when the number of squares is large. All of this concerns ensembles at rest. A body that is stirred is not at rest, and the second law speaks of exactly such a body. How does an ensemble come to rest?

## 35.5 New Haven, 1902. Coloring matter in a liquid

### Situation

The first chapters of Gibbs's book (§35.1) prove that a density in phase is carried along unchanged by the motion,[^355-1] and its theory of equilibrium rests on distributions that do not change at all (§§35.2 to 35.4). Thermodynamics speaks also of bodies that are not yet in equilibrium and come to it. A theory of ensembles must say what answers to that.

The obstacle is a theorem of the first chapter. An ensemble that is not in equilibrium at one time has, about each of its moving systems, the same density at every later time. Whatever is computed from the density values and the volumes that carry them keeps its value. Gibbs takes up the matter in the twelfth chapter, on motion through long periods of time, and applies the result in the thirteenth to bodies brought into contact.

> **Question.** If the density never changes along the motion, how can an ensemble approach equilibrium?

The words are this book's. The answer has three parts that need different premises: an inequality that holds at each time, an approach that holds as a limit, and a statement about two bodies that holds exactly if they start unconnected.

### Work

#### 1. The return of an ensemble

The twelfth chapter opens with the question whether a system returns to its initial phase, and gives a theorem about an ensemble: “If we imagine an ensemble of identical systems to be distributed with a uniform density throughout any finite extension-in-phase, the number of the systems which leave the extension-in-phase and will not return to it in the course of time is less than any assignable fraction of the whole number”. The proviso is that the extension in phase between two limiting values of the energy, one below and one above all the energies of the systems considered, is finite.[^355-2] The proof, on pp. 139–140, counts the extension that the departing systems sweep out in equal times.[^355-3] The modern form of the theorem is (31.308), and §31.6 proves it.

The statement is about systems one by one. Almost every system comes back to the region, each at its own times. It does not say that at some one time the ensemble as a whole has again the form that it had. §§31.7 and 31.8 follow the dispute about single systems. The question here is about the ensemble.

#### 2. The stirred liquid

<figure id="fig35-16" class="fig gallery">
<a href="img/gibbs-1902-p145.jpg"><img src="img/gibbs-1902-p145.jpg" alt="Page 145: the stirred coloring matter and the order of the two limits. Pencil marks are a reader’s." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.16.</strong> Page 145: the stirred coloring matter and the order of the two limits. Pencil marks are a reader’s. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n168">Internet Archive</a></figcaption>
</figure>

Gibbs asks next “whether an ensemble of isolated systems has any tendency in the course of time toward a state of statistical equilibrium”.[^355-4] The first answer is negative. The index of probability $\eta=\log P$ is constant for each system. Gibbs draws the consequence: “The average index is therefore constant, and we find by this method no approach toward statistical equilibrium in the course of time.” A warning follows that the method may be at fault: “One function may approach indefinitely near to another function, while some quantity determined by the first does not approach the corresponding quantity determined by the second.” A crooked line may come as close to a straight one as one likes while its length stays what it was.[^355-5]

The example that carries the chapter is a liquid with a coloring matter that does not diffuse. The liquid is incompressible, so each drop keeps its density of color; a footnote says that the liquid meant is the continuous body of hydrodynamics, without molecules. The average of the square of the density over the vessel, or of any other function of it, is then the same before and after stirring, “Yet no fact is more familiar to us than that stirring tends to bring a liquid to a state of uniform mixture”.[^355-6] Gibbs finds the source of the contradiction in the way the density is evaluated. The density can be taken on small elements of volume that are fixed in space, and then two limits are in play, the duration of the stirring and the size of the elements:

> “The case is evidently one of those in which the limit of a limit has different values, according to the order in which we apply the processes of taking a limit.”

With elements of fixed size and stirring without end, the density on each element becomes uniform, and this remains so however small the elements were chosen. With a finite amount of stirring and elements made smaller without end, one gets back the distribution of densities that there was before. “The question is largely one of language and definition.”[^355-7]

#### 3. Two quantities at one time

Let $P(z,t)$ be the density of probability of the phase $z$, with $\int P\,dz=1$ and $\int P\,|\log P|\,dz$ finite, and call $\int P\log P\,dz$ the mean index. Let $C_1,C_2,\ldots$ be cells of finite, nonzero volume $|C_j|$ that cover the space without overlapping, and let $\bar P_j(t)$ be the mean of $P$ over $C_j$. The values of $P$ itself will be called *fine* and the means $\bar P_j$ *coarse*; the two words are later ones, used here for short.

$$
\begin{aligned}
&\int P\log P\,dz=\text{const},\\
&\quad \sum_j|C_j|\,\bar P_j\log\bar P_j\le\int P\log P\,dz .
\end{aligned} \tag{35.241}
$$

The first statement has the premise (35.1) and a finite integral. The second has the cells as premise. It compares two quantities at one time and says nothing about growth in time.

**Proof of the first.** Let $\Phi_t$ carry a phase from time 0 to time $t$. By (35.1) the density about a moving system is constant, $P(\Phi_tz,t)=P(z,0)$, and $\Phi_t$ keeps volumes. Substitute $z\to\Phi_tz$ in the integral: the integrand takes at $\Phi_tz$ the value that it had at $z$ at time 0, and the volume element is unchanged. $\square$

**Proof of the second.** The function $x\log x$, with the value 0 at $x=0$, lies above each of its tangents. So for $x\ge0$ and $y>0$,

$$x\log x\ge y\log y+(\log y+1)(x-y),$$

with equality only for $x=y$. Put $x=P$ and $y=\bar P_j$ and integrate over $C_j$. The last term has the integral zero, by the definition of the mean, and what remains is $\int_{C_j}P\log P\,dz\ge|C_j|\,\bar P_j\log\bar P_j$. A cell with $\bar P_j=0$ has $P=0$ almost everywhere, and both sides vanish. Add over the cells. If infinitely many terms on the left are negative, their sum may be $-\infty$; the inequality stands. $\square$

Equality holds only if $P$ is constant on each cell. The inequality is a relative of the theorems that Gibbs proves in the eleventh chapter; the ninth of them says that among distributions with a given number of systems within given limits the uniform one has the least mean index.[^355-8]

#### 4. The cylinder with a black sector

<figure id="fig35-17" class="fig gallery">
<a href="img/gibbs-1902-p146.jpg"><img src="img/gibbs-1902-p146.jpg" alt="Page 146: the cylinder with a black sector of 90°." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.17.</strong> Page 146: the cylinder with a black sector of 90°. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n169">Internet Archive</a></figcaption>
</figure>

Gibbs makes the stirred liquid definite. A cylinder of liquid has one sector of 90° black and the rest white, and turns about its axis with an angular velocity that depends on the distance from the axis. The colored parts are drawn into thin spiral ribbons. In Gibbs's words, “in any given element of space, the proportion of the black and white would approach 1 : 3 as a limit. Yet after any finite time, the total volume would be divided into two parts, one of which would consist of the white liquid exclusively, and the other of the black exclusively.”[^355-9]

The claim can be proved. Take a cross section of radius 1 and measure area so that the whole disk has area 1. With $s=r^2$ and the polar angle $\theta$, the element of area is $ds\,d\theta/2\pi$. Let the angular velocity be $\omega=s$, which increases strictly from the axis to the rim (this book's choice). Let the density $P$ be 4 on the black sector $0\le\theta\le\pi/2$ and 0 elsewhere. A drop keeps its radius and turns by $\omega t$, so

$$P(s,\theta,t)=P(s,\theta-st,0).\tag{35.242}$$

Take a fixed cell: the part of a ring $s_1\le s\le s_2$ between two angles $a$ and $b$, and write $\Delta s=s_2-s_1$. The mean of (35.242) over the angles of the cell is $4g(st)$, where $g(u)$ is the fraction of the angles $a\le\theta\le b$ for which $\theta-u$ lies in the black sector. The function $g$ is continuous, has the period $2\pi$, lies between 0 and 1, and has the average $1/4$ over a period, since each angle is black for a quarter of all turns $u$. So the share of black in the cell is

$$
\begin{gathered}
\frac1{\Delta s}\int_{s_1}^{s_2}g(st)\,ds=\frac14+\frac{G(s_2t)-G(s_1t)}{t\,\Delta s},\\
 G(u)=\int_0^u\Bigl(g(v)-\frac14\Bigr)dv .
\end{gathered}
$$

Now bound a difference of two values of $G$. Whole periods contribute nothing, so the difference is an integral of $g-\frac14$ over less than one period, and in absolute value it is at most half of $\int_0^{2\pi}|g-\frac14|\,dv$. For $0\le g\le1$ one has $|g-\frac14|\le\frac14+\frac g2$, since the left side is convex in $g$ and the right side joins its end values. The average of the right side is $\frac38$. Hence

$$\Bigl|\,\text{share}-\frac14\,\Bigr|\le\frac{3\pi}{8\,\Delta s\,|t|}.\tag{35.243}$$

So in each fixed cell the share of black tends to $1/4$, the mean density $\bar P_j$ tends to 1, and, for a finite number of cells that fill the disk, $\sum|C_j|\bar P_j\log\bar P_j$ tends to 0. The fine value stays at $\log4=1.386$ by (35.241). The gap between the two is the drop that an even spread over the whole disk would bring, $\log 4$.

The same proof covers any initial density that is integrable. Rings and sectors with step values are handled one by one in the same way, the mean of $g$ replacing $1/4$. A general density differs from such a sum by as little as one likes in the integral of the absolute difference, and by (35.1) the difference stays equally small at every time. The limit in each cell is then the mean of the density averaged over the angle, a function of $r$ alone, which is what Gibbs states on pp. 146–147.[^355-9]

A computed run with 32 fixed cells, four rings of equal area and eight equal angles, shows the size of the thing (this book's computation). The coarse value is 1.386 at $t=0$ and 0.560 at $t=10$. At 101 sampled times from 100 to $100+8\pi$ the largest value found is 0.0039, and from 1000 to $1000+8\pi$ it is 0.000048. Run backward from $t=0$, it gives the same numbers, because the sector and the cells are mirror images of themselves in the line $\theta=\pi/4$; (35.243) by itself gives only the same bound.


<figure id="fig35-18" class="fig drawn">
<a href="fig/stirred-cylinder.svg"><img src="fig/stirred-cylinder.svg" alt="Four disks at times 0, 10, 30 and 100 with 32 fixed cells. A black quarter is drawn out into thinner and thinner spiral bands." width="600" height="700"></a>
<figcaption><strong>Fig. 35.18.</strong> Modern reconstruction of the cylinder with a black sector, angular velocity $r^2$. Each point keeps its color; the value from the 32 fixed cells falls from 1.386. </figcaption>
</figure>
#### 5. The two orders

Now hold the time fixed and make the cells small. At every point where $P(z,t)$ is continuous the mean over a shrinking cell tends to the value at the point; the black sector has a boundary of zero area, and $\bar P_j$ is never above 4. So the coarse value tends to the fine value. In the same computation at $t=10$, grids of 4 by 8, 16 by 32, 64 by 128 and 256 by 512 cells give 0.560, 1.174, 1.333 and 1.373. Together with subsection 4,

$$
\begin{gathered}
\lim_{\text{cells}\to0}\ \lim_{|t|\to\infty}\sum_j|C_j|\bar P_j\log\bar P_j=0,\\
\lim_{|t|\to\infty}\ \lim_{\text{cells}\to0}\sum_j|C_j|\bar P_j\log\bar P_j=\log4 .
\end{gathered}
$$

In the second expression the inner limit is $\log4$ at each time, by (35.241), so the outer one has nothing to change. Gibbs's sentence on the limit of a limit is this pair of equations in words. An approach to equilibrium belongs to the first order only: cells of a size chosen once, then long times.

#### 6. Equal periods and unequal periods

A single plane through the cylinder, Gibbs says, is almost the diagram of an ensemble of systems with one degree of freedom whose motion is periodic. Its phases run round closed curves of constant energy, and areas are kept. What the liquid does then depends on how the period varies with the energy. For an energy proportional to $p^2+q^2$ the curves are circles with one period: “There is then no tendency toward a state of statistical equilibrium. The diagram turns about the origin without change of form.”[^355-10]

This is the harmonic oscillator, and it shows what (35.241) leaves open. Turn the whole disk rigidly, and keep the 32 cells. When the black sector has turned by $\pi/8$, it covers half of one cell, all of the next and half of a third in each ring, with $\bar P=2,4,2$ on cells of area $1/32$. The coarse value is $\tfrac32\log2=1.040$. When it has turned by $\pi/4$, it again fills whole cells, and the coarse value is $\log4=1.386$. So the coarse value *rises* between these two times, and after a full period it returns to its first value exactly (this book's example). No size of cell and no length of time changes that.


<figure id="fig35-19" class="fig drawn">
<a href="fig/rigid-turn.svg"><img src="fig/rigid-turn.svg" alt="Three disks with a black quarter turned by zero, an eighth and a quarter of a half turn, with 32 fixed cells." width="600" height="288"></a>
<figcaption><strong>Fig. 35.19.</strong> Modern reconstruction. Equal periods: the disk turns rigidly, and the value from the cells falls to 1.040 and returns to 1.386. </figcaption>
</figure>
The pendulum is Gibbs's other case. Take $H=\tfrac12p^2-\cos q$, with units in which the mass, the length of the pendulum and the acceleration of gravity are 1, and energies $-1<E<1$, for which it swings to and fro. Put $k^2=(1+E)/2$ and $\sin(q/2)=k\sin\varphi$. Energy conservation gives $p=2k\cos\varphi$, and then $dt=dq/p=d\varphi/\sqrt{1-k^2\sin^2\varphi}$. A full swing takes the time

$$T(E)=4\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-k^2\sin^2\varphi}} .\tag{35.244}$$

The integrand increases with $k$ at each $\varphi>0$, so the period increases strictly with the energy: 6.74, 7.42 and 8.63 at $E=-0.5$, 0 and 0.5. The derivative is not zero: the derivative of the integrand in $k^2$ is $\tfrac12\sin^2\varphi\,(1-k^2\sin^2\varphi)^{-3/2}$, which is positive for $\varphi>0$, and $k^2=(1+E)/2$, so $dT/dE>0$. In the same way $T$ has derivatives of every order for $-1<E<1$. Now take as variables the energy and the time $t$ along the curve, counted from the passage through $q=0$ toward positive $q$. By Hamilton's equations,

$$
\begin{aligned}
&\frac{\partial q}{\partial t}\frac{\partial p}{\partial E}-\frac{\partial p}{\partial t}\frac{\partial q}{\partial E}\\
&\quad=\frac{\partial H}{\partial p}\frac{\partial p}{\partial E}+\frac{\partial H}{\partial q}\frac{\partial q}{\partial E}=\frac{\partial H}{\partial E}=1,
\end{aligned}
$$

so that $dq\,dp=dE\,dt$. With the angle $\theta=2\pi t/T(E)$ and a variable $J$ defined by $dJ=T\,dE/2\pi$, this is $dq\,dp=dJ\,d\theta$, and the motion is $\theta\to\theta+\omega t$ with $\omega=2\pi/T$. That is the cylinder again, with an angular velocity that decreases strictly outward. The proof of subsection 4 applies when $\omega$ has two continuous derivatives and the first is nowhere zero: put $u=\omega$ and $h=dJ/du$; then $\int(g(ut)-\tfrac14)\,h\,du$ is of the order of $1/|t|$ by one integration by parts, since $G$ is bounded. It follows that, on cells bounded by two values of the energy and two of $\theta$, the coarse densities of a pendulum ensemble tend to functions of the energy alone, provided that its energies lie in a closed band inside $(-1,1)$.

#### 7. The general case

For systems of many degrees of freedom Gibbs offers a rule and a reason. “We might perhaps fairly infer from such considerations as have been adduced that an approach to a limiting condition of statistical equilibrium is the general rule, when the initial condition is not of that character.” The reason runs as follows. Divide the space into elements $DV$, small but fixed, so small that at a time $t'$ the index is sensibly constant in each. The systems of one element fill at a later time $t''$ an equal volume, which “will probably be distributed among a very great number of the elements”. An element then holds at $t''$ systems from many elements of $t'$, with different densities, and the index computed from its total is less than the average of the indices that they carry. Gibbs adds that there are exceptions, “in cases in which the laws of motion are such that systems having small differences of phase will continue always to have small differences of phase”.[^355-11]

The step from the spreading of the systems to the lower index is (35.241), and it is exact. If the density at $t'$ is constant on each element, then the coarse value at $t'$ equals the fine value, and by (35.241) the coarse value at *any* other time, later or earlier, is not greater than the coarse value at $t'$. No statement about spreading is needed for that. The inequality does not say that the coarse value falls from each time to the next; the oscillator of subsection 6 shows that it can rise.

What Gibbs's argument does not prove is the spreading itself, and with it a limit. Gibbs supports it on p. 149: paths that are not very close take different times from one element to the other, and as the interval grows this difference has no limit. A sufficient premise can be named in the language that the theory of dynamical systems built later. Let the energy not depend on the time, write $dz=d\mu_E\,dE$, where $\mu_E$ is the invariant measure on the surface of energy $E$ (§28.8), and let the total $\mu_E$ of each surface be finite. The motion is *mixing* on a surface if for all square-integrable functions $f$ and $g$ on it

$$
\begin{aligned}
&\int f(\Phi_tx)\,g(x)\,d\mu_E\;\\
&\quad \longrightarrow\;\frac{\int f\,d\mu_E\,\int g\,d\mu_E}{\int d\mu_E}\qquad(t\to\infty).
\end{aligned} \tag{35.245}
$$

Suppose the motion is mixing on almost every surface, take a region of finite volume that the motion carries into itself, cut into finitely many cells, and let the initial density $P_0$ be square integrable there. The content of the cell $C$ at time $t$ is $\int P_0(\Phi_{-t}z)\,1_C(z)\,dz$, where $1_C$ is 1 in the cell and 0 outside. On each surface the inner integral tends by (35.245), which holds toward the past as well by the invariance of $\mu_E$, to $\int1_C\,F\,d\mu_E$, where $F(E)$ is the average of $P_0$ over the surface of energy $E$. By Schwarz's inequality the inner integrals are bounded, for all $t$, by a function of $E$ that can be integrated, so the limit passes through the integral over $E$. Each $\bar P_j$ tends to the mean of $F(\varepsilon)$ over its cell, and hence

$$
\begin{aligned}
\lim_{t\to\pm\infty}\sum_j|C_j|\bar P_j\log\bar P_j&=\sum_j|C_j|\bar F_j\log\bar F_j\\
&\le\int F\log F\,dz\\
&\le\int P_0\log P_0\,dz .
\end{aligned}\tag{35.246}
$$

The first inequality is (35.241) for $F$. The second is the same inequality applied on each surface, with the whole surface as one cell. $\square$

So under this premise the coarse densities approach a distribution that depends on the energy alone. It has the same distribution of energies as the ensemble had at the start, since no system changes its energy. It is therefore canonical only if the energies were distributed canonically to begin with. No proof that the motion of a gas is mixing is given here, and (35.246) rests on that premise. The premise is sufficient and is not necessary: the cylinder is not mixing on any one circle, where the drops turn rigidly, and yet its coarse densities tend to a function of $r$, because neighboring circles turn at different rates. Mixing on a surface is more than the ergodic property of §28.8, which speaks of averages in time.

#### 8. Toward the past

Nothing in subsections 4 to 7 distinguishes later from earlier. Gibbs says so: “it is not necessarily priority in time which determines the greater average index.” If a distribution is given at a time $t'$ and followed backward, it too will in general approach a limit of equilibrium. The difference that counts, Gibbs writes, is “that between a definite distribution at a definite time and the limit of a varying distribution when the moment considered is carried either forward or backward indefinitely”.[^355-12] In (35.241) the time that is singled out is the one at which the density is assumed constant on the cells. The mechanics does not single it out; the premise does.

Gibbs then separates the mathematics from its use: “while the distinction of prior and subsequent events may be immaterial with respect to mathematical fictions, it is quite otherwise with respect to the events of the real world.” When ensembles stand for the probabilities of real events, the probabilities of later events may often be found from those of earlier ones, but the reverse is rarely possible, “for we are rarely justified in excluding the consideration of the antecedent probability of the prior events.”[^355-12] This is a statement about inference. It is not derived from the equations of motion, and Gibbs does not offer it as derived. The older dispute on the same point is in §31.7.

Gibbs closes the chapter with a remark that needs no limit: any indefiniteness in the time at which a system is taken from an ensemble has the effect of lowering the average index of the ensemble from which the system may be supposed to be drawn, unless the given ensemble is in equilibrium.[^355-12]

#### 9. Two bodies brought together

The thirteenth chapter lets outside bodies move and computes what happens to the indices. Its case of contact starts with two ensembles $E_1$ and $E_2$ of separate systems. Pairs are formed, one system from each, taken in all combinations; the systems are then brought within range of each other's forces for a time and separated again. A single prime marks the start and a double prime the end, $\bar\eta_1$ and $\bar\eta_2$ are the mean indices of the two parts taken singly, and $\bar\eta_{12}$ is that of the pair.[^355-13]

**The theorem on parts.** Let $P_{12}(z_1,z_2)$ be a density of pairs for which the integrals below are finite, $P_1=\int P_{12}\,dz_2$ and $P_2=\int P_{12}\,dz_1$. Then

$$
\begin{aligned}
&\int P_{12}\log P_{12}\,dz_1dz_2\\
&\quad \ge\int P_1\log P_1\,dz_1+\int P_2\log P_2\,dz_2,
\end{aligned} \tag{35.247}
$$

with equality exactly when $P_{12}=P_1P_2$ (Gibbs's Theorem VII of Chapter XI).[^355-8]

**Proof.** With $r=P_{12}/(P_1P_2)$ the left side minus the right is $\int P_{12}\log r=\int P_1P_2\,(r\log r-r+1)\,dz_1dz_2\ge0$, as in (35.67). $\square$

At the start the pairs are all combinations, so the density is the product and $\bar\eta_{12}'=\bar\eta_1'+\bar\eta_2'$. The two systems with their forces form one mechanical system with external coordinates that change with the time, for which (35.1) holds. Hence $\bar\eta_{12}''=\bar\eta_{12}'$, and with (35.247) at the end:

$$\bar\eta_1''+\bar\eta_2''\le\bar\eta_{12}''=\bar\eta_{12}'=\bar\eta_1'+\bar\eta_2' .\tag{35.248}$$

Gibbs writes $\bar\eta_{12}''\le\bar\eta_{12}'$ at this place and supports it by the preceding chapter: “The considerations adduced in the last chapter show that it is safe to write”.[^355-13] For the density itself the two are equal, and the outer inequality of (35.248) follows from that equality and (35.247), with no limit, no cells and no mixing. Its premise is that the pair was unconnected at the start. Since $-\bar\eta$ stands for entropy, the sum of the two entropies cannot end below where it began. The statement compares any time with the start and no two later times with each other. Take two oscillators of mass 1 and angular frequency 1 that start independent with the moduli 2 and 1, and add the energy $\tfrac3{10}(q_1-q_2)^2$. The sum of their indices falls below its first value and then rises and falls again (this book's computation).

**The direction of the heat.** Let both ensembles be canonical at the start, with moduli $\Theta_1$ and $\Theta_2$.

One more premise is needed here: at the end the external coordinates of each part have the values that they had at the start, so that $\varepsilon_1$ and $\varepsilon_2$ are the same functions of the phase. Gibbs writes “perhaps a return to their original values” (p. 159). Without the return the step can fail. Halve the frequency of one oscillator of a canonical ensemble with the modulus $\Theta_1$ at one instant, and leave the other part alone. Then $\bar\varepsilon_1''-\bar\varepsilon_1'=-3\Theta_1/8$, and the left side of (35.249) below is $-3/8$. The bound on the work below fails in the same case.

Gibbs's Theorem III, (35.67), says that for each part $\bar\eta_i''+\bar\varepsilon_i''/\Theta_i\ge\bar\eta_i'+\bar\varepsilon_i'/\Theta_i$. Add the two and use (35.248):

$$\frac{\bar\varepsilon_1''-\bar\varepsilon_1'}{\Theta_1}+\frac{\bar\varepsilon_2''-\bar\varepsilon_2'}{\Theta_2}\ge0 .\tag{35.249}$$

This is Gibbs's (467). If the average work done on outside bodies is negligible, the second difference is minus the first, and $(\bar\varepsilon_1''-\bar\varepsilon_1')(1/\Theta_1-1/\Theta_2)\ge0$. With $\Theta_1>\Theta_2$ the first ensemble cannot gain energy. If work $\bar W=(\bar\varepsilon_1'-\bar\varepsilon_1'')+(\bar\varepsilon_2'-\bar\varepsilon_2'')$ is done, (35.249) gives $\bar W\le\frac{\Theta_1-\Theta_2}{\Theta_1}(\bar\varepsilon_1'-\bar\varepsilon_1'')$. Gibbs reaches this bound, number (481) of the book, with a further ensemble for a working body that goes through a cycle and returns to its first mean energy, and remarks that the relations are “precisely those which hold in a Carnot's cycle”.[^355-14]

Gibbs also says why pairs in all combinations are the right description of two real bodies: “The states of the bodies which we handle are certainly not known to us exactly.” What we know of one can be given as a body taken at random from an ensemble, and two such bodies brought together are a pair drawn from all the combinations.[^355-14] The independence in (35.248) is this description of what is known before the contact.

#### 10. What was said later

Three statements on the twelfth chapter stand here side by side. The first is Gibbs's own, above: the limits have two orders, and the claim concerns the limit of long times with elements fixed. The other two are later.

Paul Ehrenfest, born at Vienna in 1880, took the doctorate under Boltzmann in June 1904.[^355-15] P. and T. Ehrenfest wrote an article on the foundations of the statistical view for the mathematical encyclopedia. It was issued, according to the publisher's list in the bound volume, on 12 December 1911; it had been closed in December 1909, with additions of September 1911.[^355-16] It grants that Gibbs derives the preparatory results, on the canonical ensemble and on the minimum properties of the index, by transformations that can be carried out completely. Where the book turns to ensembles not at rest, it says, the place of these transformations is taken by “skizzenhafte Erwägungen” (sketch-like considerations, this book's translation). Its objection to the computation is this:

> “Die rechnerische Analyse, welche Gibbs und Lorentz für den Vermischungsprozess geben, enthält eine wesentliche Unvollkommenheit: sie benützt die Bezeichnung „Dichte“ schwankend im Sinne von ρ und P, und nur dadurch wird verständlich, wie jener Kalkul so einfach und ohne besondere Annahmen eine mit wachsender Zeit wachsende Vermischung ergeben konnte.”

(The computation that Gibbs and Lorentz give for the mixing process contains an essential imperfection: it uses the word “density” now in the sense of $\rho$, now of $P$, and only this makes it understandable how that calculation could give, so simply and without special assumptions, a mixing that increases with time; this book's translation.) Their $\rho$ is the fine density and their $P$ the coarse one. The article says that H. A. Lorentz gave Gibbs's computation again in a clearer form. It states that the measure built from $\rho$ stays exactly constant, that the one built from $P$ can change, that Gibbs claims a limit and not a fall from each time to a later one (and it remarks that Gibbs here evidently felt that the proof gave more than its premises allowed), and that even if the limit densities depend on the energy alone, the limit can still lie as far as one likes above the value of the canonical distribution. It adds that an argument which uses no more than the stirring of a dye lets one expect a nearly steady coarse density only after many of the enormous recurrence times of Poincaré and Zermelo. It calls the next-to-last paragraph of the chapter, which in the English text is the one on prior and subsequent events, “uns unverständlich” (incomprehensible to us).[^355-16] The additions of 1911 speak more sharply, of the incorrectness of Gibbs's procedure. They state that Jan Kroó proved the limit statement for periodic systems, first with one degree of freedom, where circles turn at different rates, and they hold that the further step to a density depending on the energy alone needs a special hypothesis of the ergodic kind.[^355-17]

Paul Hertz, writing in May 1910 on the mechanical foundations of thermodynamics, before the article was issued, judged the objections then in print, those of Zermelo and of the Ehrenfests in 1906, not to be decisive. Einstein, in Hertz's account, had assumed that more probable distributions follow less probable ones. That needs proof, Hertz wrote, and:

> “Ein solcher ist allerdings von Gibbs gegeben worden und scheint mir trotz der dagegen erhobenen Einwände zutreffend.”

(Such a proof has indeed been given by Gibbs and seems to me correct in spite of the objections raised against it; this book's translation.)[^355-18] In the next paragraph Hertz sets aside, for the time being, a definition of entropy that rests on a virtual ensemble, because the temperature would there have to be the modulus of a canonical ensemble, which probably has no physical meaning. Hertz prefers another definition, which is also Gibbs's.

What this book proves is narrower than a proof of the second law. The coarse value at any time does not exceed the value at a time when the density was constant on the cells: proved, (35.241). A limit of the coarse densities: proved for the sector on the cylinder and, with one integration by parts, for the pendulum in a band of energies on cells of energy and angle; for many degrees of freedom only on a premise such as (35.245). A fall from each time to the next: not true in general. A canonical limit: not true without a canonical distribution of energies at the start.

### Consequence

The laws of equilibrium of §§35.2 to 35.4 do not depend on this gap, since they concern ensembles at rest. The Ehrenfests, who contest the argument for the approach, grant that Gibbs derives completely the preparatory results on the canonical ensemble that they list, among them the mean values, the small spread of the energy and the minimum properties of the index; the list does not name the shell or the bath of §35.4.[^355-16] For contact between bodies that start unconnected, and whose external coordinates return to their first values in the case of the heat, (35.248) and (35.249) give the direction of the change of entropy and of heat without the twelfth chapter.

One property of the entropy of thermodynamics is still missing from the account. Two equal bodies of the same gas at the same temperature and pressure, taken together, have twice the entropy of one. The logarithm of a volume in phase does not by itself behave so, because it depends on whether systems that differ only by an exchange of equal molecules are counted as different. Gibbs's book comes to this question in its last chapter, on molecules: when are two phases that differ by an exchange of equal molecules to be counted as one?

## 35.6 New Haven, 1902. Molecules without names

### Situation

The last chapter of Gibbs's book (§35.1) is headed “Systems composed of molecules”. Its subject is bodies made of very many particles of one kind, or of a few kinds, and it lets the numbers of the particles vary. Before any formula it puts a question: “If two phases differ only in that certain entirely similar particles have changed places with one another, are they to be regarded as identical or different phases?”[^356-1]

The question has a consequence that can be computed. The canonical ensemble of §35.2 gives for a gas of $\nu$ point molecules in a volume $v$ a value of $-\bar\eta$, the quantity that stands where entropy stands. It contains the term $\nu\log v$. Double the molecules and the volume, and it does not double. Gibbs's own memoir of 1876 had held that when two portions of one gas at one temperature and pressure are joined, nothing happens that changes the entropy, while two different gases raise it (§27.7, (27.361) to (27.363)). A statistical theory of heat has to give the same.[^356-2]

The question of this section is what one state of a gas is, when its molecules are alike.

### Work

#### 1. Two definitions of a phase

<figure id="fig35-20" class="fig gallery">
<a href="img/gibbs-1902-p188.jpg"><img src="img/gibbs-1902-p188.jpg" alt="Page 188: generic and specific phases. Pencil marks are a reader’s." width="861" height="1500"></a>
<figcaption><strong>Fig. 35.20.</strong> Page 188: generic and specific phases. Pencil marks are a reader’s. <a href="https://archive.org/details/elementaryprinci00gibbrich/page/n211">Internet Archive</a></figcaption>
</figure>

Gibbs first states the case for counting exchanged phases once. The particles of one system of an ensemble have no identity with those of another system beyond their qualities; so one might say that there is nothing by which to tell the two phases apart. The book does not accept that this settles the matter. It says that the argument would hold “if the ensemble of systems had a simultaneous objective existence. But it hardly applies to the creations of the imagination.” The copies of an ensemble may be read as possible cases of the motion of one system, and in one system a particle can be followed. The page concludes: “The question is one to be decided in accordance with the requirements of practical convenience in the discussion of the problems with which we are engaged.”[^356-3]

Both countings are therefore kept, with two names. Where the exchange of like particles does not alter the phase, the phases are *generic*. Where it does, they are *specific*. One generic phase of a system with $\nu_1,\dots,\nu_h$ particles of $h$ kinds comprises $\nu_1!\cdots\nu_h!$ specific phases. The specific ones are simpler to integrate over: an integral over them needs no care against counting a phase twice.[^356-4]

Two molecules on a line of length $2$ show the difference. The specific phases of their positions fill a square, one side for each molecule. An exchange of the two is a reflection of the square in its diagonal. The generic phases fill one of the two triangles. A uniform density over the square is $1/4$; over the triangle it is $1/2$.

Let $P$ be the density over specific phases, and let it be unchanged when like particles are exchanged. Then the index over generic phases is

$$
\eta_{\rm gen}=\eta+\sum_{i=1}^{h}\log\nu_i! .\tag{35.301}
$$

This is Gibbs's (546), p. 203. **Proof**, in modern form. The phases in which two like particles have the same position and momentum have no extension, and they may be left out. The other phases fall into sets of $\nu_1!\cdots\nu_h!$ that differ by exchanges. Take a region $G$ of generic phases, and a set $A$ of specific phases that contains exactly one member of each set of exchanged phases in $G$. The images of $A$ under the exchanges do not overlap, and an exchange does not change extension, since it only permutes coordinates and momenta. The probability of $G$ is the probability of all the images together, $\nu_1!\cdots\nu_h!\int_AP\,dz$. The extension of $G$, with each generic phase once, is that of $A$. So the generic density is $\nu_1!\cdots\nu_h!\,P$, and its logarithm is (35.301). Here $\eta=\log P$ is the specific index of the earlier sections.

The premise that $P$ is symmetric matters. A density that favors the first molecule over the second has a generic density, the sum of $P$ over the exchanges, that is not $\nu!$ times any one value. It can be at rest for generic phases while it is not at rest for specific ones; the converse cannot happen: the equations treat like particles alike, so each exchanged copy of a density at rest is at rest, and a sum of densities at rest is at rest. Gibbs states this order.[^356-5]

For a system with fixed numbers, what can the choice change? A quantity $u$ that does not distinguish like particles has the same mean in both countings, since it is the same number on every specific phase that belongs to one generic phase. Energy and pressure are of this kind. The index is not: by (35.301) the two means $\bar\eta$ and $\bar\eta_{\rm gen}$ differ by $\sum\log\nu_i!$. Gibbs concludes that for fixed numbers “it is immaterial whether we use the average of $\eta_{\rm gen}$ or of $\eta$ for entropy, since this only affects the arbitrary constant of integration which is added to entropy.”[^356-6] The choice matters when the numbers change.


<figure id="fig35-21" class="fig drawn">
<a href="fig/generic-phases.svg"><img src="fig/generic-phases.svg" alt="Left, a square of the two positions with its diagonal and two points that mirror each other. Right, the triangle above the diagonal with one of the two points." width="600" height="500"></a>
<figcaption><strong>Fig. 35.21.</strong> Modern reconstruction. Two like molecules on a line of length 2: specific phases with density 1/4 and generic phases with density 1/2. </figcaption>
</figure>
#### 2. Numbers that vary

For that case Gibbs builds a larger ensemble. A collection of systems that differ only in phase is now called a *petit ensemble*. A *grand ensemble* is composed of a multitude of petit ensembles, one for each set of numbers of particles.[^356-7] In the canonical grand ensemble the number of systems with $\nu_1,\dots,\nu_h$ particles and with coordinates and momenta in $dz$ is

$$
\frac{N\,e^{(\Omega+\mu_1\nu_1+\dots+\mu_h\nu_h-\varepsilon)/\Theta}}{\nu_1!\cdots\nu_h!}\,dz,
$$

Gibbs's (498), with $N$ the number of systems, the modulus $\Theta$, and constants $\Omega$ and $\mu_i$, which are energies.[^356-8] Over generic phases, by (35.301), the density is $N$ times $e^{H}$ with

$$
H=\frac{\Omega+\sum_i\mu_i\nu_i-\varepsilon}{\Theta},\tag{35.302}
$$

Gibbs's (503); this $H$ is his letter, a capital eta, and is not a Hamiltonian. For one kind of particle, write $Z_\nu=\int e^{-\varepsilon_\nu/\Theta}dz_\nu$ for the integral of (35.61) over the specific phases of $\nu$ particles, with $Z_0=1$. Since the probabilities add to one,

$$
e^{-\Omega/\Theta}=\sum_{\nu=0}^{\infty}\frac{Z_\nu}{\nu!}\,e^{\mu\nu/\Theta}.\tag{35.303}
$$

The premise is that this series converges for all $\mu$ in an open interval. Gibbs gives a condition that is sufficient: the quantity $-\psi$ of the petit ensembles grows no faster than a linear function of the numbers. In a footnote Gibbs adds that for a system confined in a volume the contrary would mean that an infinite amount of work could be had by crowding an infinite quantity of matter into that volume.[^356-9]

Why does the factor $1/\nu!$ stand in (498)? Take two grand ensembles of one kind of particle in two separate vessels, with the same $\Theta$ and $\mu$, and combine each system of one with each of the other. The specific densities multiply. With $\nu'$ and $\nu''$ particles, energies $\varepsilon'$ and $\varepsilon''$,

$$
\begin{aligned}
&\frac{e^{(\Omega^\prime+\mu\nu^\prime-\varepsilon^\prime)/\Theta}}{\nu^\prime!}\,\frac{e^{(\Omega^{\prime\prime}+\mu\nu^{\prime\prime}-\varepsilon^{\prime\prime})/\Theta}}{\nu^{\prime\prime}!}\\
&\quad=\frac{e^{(\Omega^\prime+\Omega^{\prime\prime}+\mu\nu-\varepsilon)/\Theta}}{\nu!}\,\binom{\nu}{\nu^\prime},
\end{aligned}\tag{35.304}
$$

where $\nu=\nu'+\nu''$ and $\varepsilon=\varepsilon'+\varepsilon''$. The binomial coefficient counts the ways of choosing which of $\nu$ particles are in the first vessel. In generic phases this count disappears: the particles of a generic phase have no labels to distribute, the positions already say how many are in each vessel, and the density of the combined system is $e^{(\Omega'+\Omega''+\mu\nu-\varepsilon)/\Theta}$. That is (35.302) for one system made of the two vessels, with $\Omega=\Omega'+\Omega''$. In specific phases the combined density is not $1/\nu!$ times an exponential; it carries the factor of (35.304).[^356-10]

Now let the wall between the vessels open. The energy changes only where particles can pass. Gibbs argues that equilibrium for generic phases then needs only a trifling change, while equilibrium for specific phases “has therefore entirely ceased to exist”.[^356-11] The premise of the generic statement is that the two ensembles had the same $\Theta$ and $\mu$; with different values the combined density is not a function of $\nu$ and $\varepsilon$, and particles pass.

#### 3. The spread of the number

The grand ensemble answers a question that the petit ensemble cannot ask: how much does the number of particles vary? Differentiating (35.303) twice gives

$$
\overline{(\nu-\bar\nu)^2}=\Theta\,\frac{\partial\bar\nu}{\partial\mu},\tag{35.305}
$$

Gibbs's (539), p. 201, with $\Theta$ and the volume fixed.[^356-12] **Proof**, in modern form. Put $x=e^{\mu/\Theta}$ and $F=\sum(Z_\nu/\nu!)\,x^\nu=e^{-\Omega/\Theta}$. A power series with terms that are not negative, convergent for $x$ in an interval, may be differentiated term by term inside it. So
$$\frac{\Theta F_\mu}{F}=\bar\nu,\qquad\frac{\Theta^2F_{\mu\mu}}{F}=\overline{\nu^2},$$
where a subscript $\mu$ is a derivative in $\mu$. Then $\Theta\,\partial\bar\nu/\partial\mu=\Theta^2\bigl(F_{\mu\mu}/F-F_\mu^2/F^2\bigr)=\overline{\nu^2}-\bar\nu^2$. For several kinds the same steps give Gibbs's (540), the mean of the product of two deviations. No particle number was assumed large. The book states the formula; an application of it is not made here.

For an ideal gas of point molecules of mass $m$, $Z_\nu=(v\lambda)^\nu$ with $\lambda=(2\pi m\Theta)^{3/2}$. The series (35.303) is an exponential series and converges for every $\mu$, so

$$
\begin{aligned}
&\Omega=-\Theta\,v\lambda\,e^{\mu/\Theta},\\
&\quad \bar\nu=v\lambda\,e^{\mu/\Theta}=\overline{(\nu-\bar\nu)^2},
\end{aligned} \tag{35.306}
$$

and the probability of $\nu$ is $e^{-\bar\nu}\bar\nu^\nu/\nu!$. The relative spread is $1/\sqrt{\bar\nu}$. Gibbs finds that in general the numbers vary too little to be perceived, except where the constants are such that the densities are not determined by them: “when the conditions are such as determine coexistent phases of matter.”[^356-13] (The formulas (35.306) are this book's computation.)

For this gas $\Omega$ is proportional to the volume. So the quantity $-\bar H$ of the grand ensemble, which by (35.302) is $(\bar\varepsilon-\Omega-\mu\bar\nu)/\Theta$, is proportional to $v$ at fixed $\Theta$ and $\mu$: two equal vessels have twice the value of one, exactly, with the wall open or closed. Gibbs takes $\bar H$, with its sign reversed, as the analogue of entropy for the grand ensemble.

#### 4. The valve

The book ends with an example. “To fix our ideas, let us suppose that we have two identical fluid masses in contiguous chambers. The entropy of the whole is equal to the sum of the entropies of the parts, and double that of one part. Suppose a valve is now opened, making a communication between the chambers. We do not regard this as making any change in the entropy, although the masses of gas or liquid diffuse into one another, and although the same process of diffusion would increase the entropy, if the masses of fluid were different.” The conclusion is that it is equilibrium with respect to generic phases “with which we have to do in the evaluation of entropy”, and that the generic index, not the specific, is the equivalent of entropy except where the numbers of molecules are constant.[^356-14]

The example can be computed for an ideal gas with fixed numbers. The premises are these: point molecules of one kind without forces between them; $\nu$ molecules in each of two chambers of volume $v$, the numbers fixed while the valve is closed; and the same $\Theta$ on both sides, so that the energy does not change. By (35.74), for point molecules, one chamber has $-\bar\eta=\nu\log v+c\,\nu$, with $c=\frac32\log(2\pi m\Theta)+\frac32$. Before the valve opens the two chambers are independent and their values add. After it, one gas of $2\nu$ molecules fills $2v$. In specific phases the change of $-\bar\eta$ is

$$
\begin{aligned}
&\bigl(2\nu\log 2v+2\nu c\bigr)-2\bigl(\nu\log v+\nu c\bigr)\\
&\quad =2\nu\log2 .
\end{aligned} \tag{35.307}
$$

The quantity $-\bar\eta$ rises in proportion to the number of molecules. That is the change for two unlike gases, and it is what Gibbs rejects for like ones.

In generic phases, by (35.301), subtract $\log\nu!$ for each chamber before and $\log(2\nu)!$ after. The change is

$$
\Delta(-\bar\eta_{\rm gen})=2\nu\log2-\log\binom{2\nu}{\nu}.\tag{35.308}
$$

It is not zero. It is small. **Bounds.** The coefficient $\binom{2\nu}{\nu}$ is the largest of the $2\nu+1$ terms of $(1+1)^{2\nu}=4^\nu$. It is therefore not greater than $4^\nu$, and not less than $4^\nu/(2\nu+1)$. So

$$
0\le\Delta(-\bar\eta_{\rm gen})\le\log(2\nu+1).\tag{35.309}
$$

Sharper bounds need no approximation. Put $c_\nu=\binom{2\nu}{\nu}4^{-\nu}$ and $I_j=\int_0^{\pi/2}\sin^jx\,dx$. By (28.10), $I_{2\nu}=\pi c_\nu/2$ and $I_{2\nu+1}=1/((2\nu+1)c_\nu)$, and therefore $I_{2\nu-1}=1/(2\nu c_\nu)$. Since $0\le\sin x\le1$ on the interval, $I_j$ does not rise when $j$ rises: $I_{2\nu+1}\le I_{2\nu}\le I_{2\nu-1}$. The left inequality gives $c_\nu^2\ge2/(\pi(2\nu+1))$, the right one $c_\nu^2\le1/(\pi\nu)$. The right side of (35.308) is $-\log c_\nu$. Hence, for each $\nu\ge1$,

$$
\begin{aligned}
\tfrac12\log(\pi\nu)&\le\Delta(-\bar\eta_{\rm gen})\\
&\le\tfrac12\log\bigl(\pi(\nu+\tfrac12)\bigr).
\end{aligned}\tag{35.310}
$$

For $\nu=10$ the specific change is $13.863$ and the generic one $1.736$. For $\nu=1000$ they are $1386.3$ and $4.026$. For one mole in each chamber, $\nu=6.022\times10^{23}$ with the modern value of Avogadro's number, the specific change is $8.35\times10^{23}$ and the generic one $27.95$. These numbers are this book's. The residual divided by the number of molecules tends to zero. To give an entropy in ordinary units it is multiplied by $1/K$ (§35.4), and Gibbs remarks that $K$ is of the same order of magnitude as the number of molecules in ordinary bodies.[^356-15]

What is the residual? Put the $2\nu$ molecules in the open vessel. The number found in one half then varies. For an ideal gas at rest each molecule is in either half with probability $1/2$, independently, so the probability of exactly $\nu$ in each half is $\binom{2\nu}{\nu}4^{-\nu}$. Hence the right side of (35.308) is $-\log$ of the probability that the open gas shows the split that the wall had enforced (this book's remark). The wall was a constraint, and opening it removes it. In the grand ensemble of the same gas, where the numbers were not fixed, there is no such constraint and the values add exactly. Gibbs meets the same structure in general: the difference $H-\eta_{\rm gen}$ is the logarithm of the probability of the petit ensemble, and he estimates its mean and finds it negligible in ordinary units.[^356-15]

For two unlike gases the factorials do not combine. There are $\nu!\,\nu!$ specific phases for each generic phase, before and after. Each gas passes from $v$ to $2v$, and $-\bar\eta_{\rm gen}$ rises by $\nu\log2$ twice:

$$
\Delta(-\bar\eta_{\rm gen})=2\nu\log2\qquad\text{(unlike gases)}.\tag{35.311}
$$

With $K$ of §35.4, $pv=\Theta\nu$ and $T=K\Theta$, this is $(2\nu/K)\log2$, or $(pV/T)\log2$ with $V=2v$: the value of the memoir of 1876 (§27.7).

The count with $\nu!$ therefore gives the entropy of like gases, up to a term of the order of $\log\nu$, and leaves the entropy of unlike gases as it was. The book supports it with practical convenience (p. 188) and with what thermodynamics requires when quantities of one substance are joined (pp. 196–197 and 206–207). This book found there no reason drawn from the motion of one set of particles. The mechanics is the same in both countings.

One line on p. 206 has a misprint. It states that the difference of the petit averages of $\eta_{\rm gen}$ and $\eta_{\rm spec}$ equals $\nu_1!\cdots\nu_h!$; by (35.301) it is the logarithm of that product.[^356-16]

### Consequence

Chapter XV adds two tools to the book: a count of states that does not name the molecules, and an ensemble whose systems hold different numbers of them. With the first, the statistical analogue of entropy behaves under the joining of equal gases as the memoir of 1876 asked, apart from a term that is $28$ for two moles against $8\times10^{23}$ in the other count. With the second, the spread of a particle number is given by a derivative, as the spread of an energy is in (35.121). Both depend on the canonical form of the density, which the book chooses, and on the premise that like particles are treated alike.

The book's text ends on p. 207 with the valve. Gibbs died in New Haven on 28 April 1903.[^356-17] By then two papers on the same subject had been printed in Leipzig: one issued on 18 September 1902, the other on 16 April 1903.[^356-18] Their author, Albert Einstein, signed both in Bern. This book found no sign that Einstein and Gibbs knew of each other's work at that time. What had Einstein built without Gibbs's book, and from which premises?

## 35.7 Bern, June 1902. Many systems, one energy

### Situation

<figure id="fig35-22" class="fig gallery">
<a href="img/bern-zytglogge-photochrom.jpg"><img src="img/bern-zytglogge-photochrom.jpg" alt="Bern, the Zytglogge. Photochrom of about 1890 to 1900." width="1089" height="1500"></a>
<figcaption><strong>Fig. 35.22.</strong> Bern, the Zytglogge. Photochrom of about 1890 to 1900. <a href="https://www.loc.gov/pictures/item/2001701089/">Library of Congress</a></figcaption>
</figure>

In June 1902 Albert Einstein, then 23 years old, signed in Bern a paper with the title *Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik* (Kinetic theory of thermal equilibrium and of the second law of thermodynamics). The *Annalen der Physik* received it on 26 June and issued it on 18 September 1902.[^357-1] In the same month its author entered the Swiss patent office. The Federal Council made the appointment, a provisional one as technical expert of the third class at 3,500 francs a year, on 16 June, and the first day of work was 23 June.[^357-2]


<figure id="fig35-23" class="fig gallery">
<a href="img/einstein-1898.jpg"><img src="img/einstein-1898.jpg" alt="Einstein in 1898, as a student. Studio portrait, photographer unknown." width="1019" height="1500"></a>
<figcaption><strong>Fig. 35.23.</strong> Einstein in 1898, as a student. Studio portrait, photographer unknown. <a href="https://commons.wikimedia.org/wiki/File:ETH-BIB-Einstein,_Albert_(1879-1955)-Portrait-Portr_03142.tif">Wikimedia Commons</a></figcaption>
</figure>
The way to that desk had not been straight. Einstein was born in Ulm on 14 March 1879. The family moved to Munich in 1880, and in December 1894 Einstein left the Gymnasium there without a certificate and followed the family to Milan.[^357-3] In 1895, at sixteen, Einstein took the entrance examination of the engineering department of the Zurich Polytechnic and failed. More than half a century later Einstein wrote of the result: “Daß ich durchfiel empfand ich als voll berechtigt.” (“That I failed I felt to be fully justified”, this book's translation.) The physicist H. F. Weber let it be known that Einstein might hear the physics lectures if Einstein stayed in Zurich. The director, Professor Herzog, recommended the cantonal school of Aarau, and a year there ended with the certificate that opened the Polytechnic without an examination.[^357-4]


<figure id="fig35-24" class="fig gallery">
<a href="img/aarau-aerial-mittelholzer.jpg"><img src="img/aarau-aerial-mittelholzer.jpg" alt="Aarau from the air. Photograph by Walter Mittelholzer, between 1918 and 1937, later than Einstein’s school year there." width="1500" height="1047"></a>
<figcaption><strong>Fig. 35.24.</strong> Aarau from the air. Photograph by Walter Mittelholzer, between 1918 and 1937, later than Einstein’s school year there. <a href="https://commons.wikimedia.org/wiki/File:ETH-BIB-Aarau-Inlandflüge-LBS_MH03-1652.tif">Wikimedia Commons</a></figcaption>
</figure>
The register of the Polytechnic gives October 1896 as the date of admission and August 1900 as the date of leaving, in the department that trained teachers of mathematics and physics. It also records, for March 1899, a reprimand by the director for lack of diligence in the elementary physics practical.[^357-5] On 27 July 1900 Adolf Hurwitz reported the results of the final examination to the president of the school board. Five candidates had sat it. Einstein's marks summed to 54, a mean of 4.91 on a scale on which 6 is best. Marcel Grossmann had 5.23. The examiners proposed the diploma for four of the five, and the president approved on 28 July. The fifth, Mileva Marić, with a mean of 4.00, did not receive it.[^357-6]


<figure id="fig35-25" class="fig gallery">
<a href="img/zurich-limmatquai-polytechnic.jpg"><img src="img/zurich-limmatquai-polytechnic.jpg" alt="Zurich, the Limmatquai, with the Polytechnic on the hill. Photochrom of about 1890 to 1900." width="1500" height="1109"></a>
<figcaption><strong>Fig. 35.25.</strong> Zurich, the Limmatquai, with the Polytechnic on the hill. Photochrom of about 1890 to 1900. <a href="https://www.loc.gov/pictures/item/2001703376/">Library of Congress</a></figcaption>
</figure>
No assistant's post followed. Einstein was a temporary teacher at the technical school of Winterthur from May to July 1901 and then at a private school in Schaffhausen. A doctoral thesis handed in at Zurich in November 1901 was withdrawn. In January 1902 Marić bore a daughter, whose later life is not established by any document read for this book. In February 1902 Einstein moved to Bern and advertised private lessons.[^357-7] A website on Einstein's life reports that the post at the patent office was advertised on 11 December 1901 and that Einstein applied for it on 18 December.[^357-30] The recommendation came through Grossmann. In a recollection written in 1955 Einstein said that about a year after the studies Grossmann, with the help of Grossmann's father, recommended the friend to the director of the office, Haller, and that the post freed Einstein “von Existenz-Sorgen” (from the worry of making a living) from 1902 to 1909.[^357-8]


<figure id="fig35-26" class="fig gallery">
<a href="img/bern-telegraph-building-1895.jpg"><img src="img/bern-telegraph-building-1895.jpg" alt="The Federal Telegraph Building in Bern, built 1891 to 1893, print of 1895. In June 1902 the Patent Office was on its upper floors, according to the website einstein-website.de." width="1500" height="1118"></a>
<figcaption><strong>Fig. 35.26.</strong> The Federal Telegraph Building in Bern, built 1891 to 1893, print of 1895. In June 1902 the Patent Office was on its upper floors, according to the website einstein-website.de. <a href="https://www.e-rara.ch/zuz/doi/10.3931/e-rara-78482">e-rara</a></figcaption>
</figure>
The physics had a longer history than the post. On 30 April 1901 Einstein wrote to Mileva Marić: “Ich studiere gegenwärtig wieder Boltzmanns Gastheorie. Alles ist sehr schön, aber zu wenig Wert gelegt auf den Vergleich mit der Wirklichkeit.” (“At present I am again studying Boltzmann's theory of gases. Everything is very fine, but too little weight is put on the comparison with reality”, this book's translation.)[^357-9] Boltzmann had shown in 1871 that a small part of a large system, spread uniformly over one energy, has a distribution with an exponential factor (§24.3). Maxwell, in 1878 and 1879, had studied very many systems with one energy in place of one system followed through time (§28.8). Three months before Einstein's paper was received, Gibbs had published in New York a book whose central case is a distribution with an exponential factor (§35.2). In a note of 1910, which names the papers of 1902 and 1903, Einstein wrote that Gibbs's book had not been known to Einstein at the time (§35.9).

The paper says what it wants in its first paragraph. Mechanics had not supplied a sufficient foundation for the general theory of heat, because nobody had derived the theorems on thermal equilibrium and the second law from the mechanical equations and the calculus of probability alone, “obwohl Maxwell's und Boltzmann's Theorien diesem Ziele bereits nahe gekommen sind” (“although Maxwell's and Boltzmann's theories have already come close to this goal”, this book's translation). The purpose was to fill this gap.[^357-10]

This section follows the paper step by step and names each assumption where it enters. It asks whether one can start from an isolated system of fixed energy and arrive at the laws of equilibrium. The answer is yes, with four places where the paper assumes or omits something that a proof needs. The paper has no argument that the entropy of an isolated system increases.

### Work

#### 1. The result

<figure id="fig35-27" class="fig gallery">
<a href="img/einstein-1902-p417.jpg"><img src="img/einstein-1902-p417.jpg" alt="Annalen der Physik (4) 9, page 417: the first page of the paper of 1902." width="1019" height="1500"></a>
<figcaption><strong>Fig. 35.27.</strong> <em>Annalen der Physik</em> (4) 9, page 417: the first page of the paper of 1902. <a href="https://archive.org/details/sim_annalen-der-physik_1902_9_2/page/n172">Internet Archive</a></figcaption>
</figure>

The central result is the form of the distribution of a small system that is mechanically joined to a very large one, together with the meaning of the constant in its exponent. Let $E$ be the energy of the two together, $\varepsilon$ the energy of the small one, and $\omega(x)\,\delta x$ the volume of phase space of the large one with energy between $x$ and $x+\delta x$. Then

$$
\begin{aligned}
&h=\frac{\omega'(E)}{2\omega(E)},\qquad dW\propto e^{-2h\varepsilon},\\
&\quad \kappa T=\frac1{4h},
\end{aligned} \tag{35.361}
$$

where $dW$ is the probability that the state of the small system lies in a given small range, $T$ is the absolute temperature, and $\kappa$ is a universal constant. The print writes $\omega$ for the volume of the thin shell itself, $\omega(x)\,\delta x$ here; the factor $\delta x$ cancels in $h$. The premises are those of (35.181): the density of the two together is uniform on a thin shell of one energy; the energy of their interaction is neglected; and the large system grows with the slope $\omega'/\omega$ held fixed, the ratio $\omega(E-\varepsilon)/\omega(E)$ tending to the exponential with an integrable bound. The paper adds a premise of its own, that the systems reach the uniform distribution on their shell. The scale of $T$ is taken from the theory of gases.

The letter $h$ is Einstein's and has nothing to do with Planck's constant of the same letter. Einstein calls $h$ the temperature function. Its dimension is one over an energy. In later letters $h=1/(2k_BT)$ and $\kappa=k_B/2$. The paper does not give a number to $\kappa$.

#### 2. The mechanical picture

The first section of the paper imagines any physical system as a mechanical one with very many coordinates $p_1,\dots,p_n$ and velocities $dp_\nu/dt$. The print uses $p$ for coordinates and $q$ for momenta, the reverse of the convention in this book. The sections below use $q$ for coordinates and $p$ for momenta, with $z=(q,p)$ and $dz=dq_1\cdots dp_n$. The energy is $E=L+V$, where $V$ depends on the coordinates alone and the kinetic energy $L$ is a quadratic function of the velocities whose coefficients may depend on the coordinates. Two kinds of external force act. The first comes from a potential $V_a$ and stands for external conditions such as gravity or walls without thermal action; $V_a$ may depend slowly on the time. The second does not come from a potential, changes quickly, and is what “die Wärmezufuhr bewirken” (brings about the supply of heat). With no force of the second kind and $V_a$ changing in time, the process is called adiabatic.[^357-11]

The premise of the whole paper is that a system of this kind, with all its degrees of freedom, obeys Hamilton's equations. The motion then preserves volume in phase space, the statement the paper calls the theorem of Liouville. The second section also assumes that the systems are conservative: no heat force acts, and $V_a$ does not depend on the time.

#### 3. Very many systems and one assumption

The second section takes “unendlich viele ($N$) Systeme” (infinitely many, $N$, systems) of the same kind, whose energies lie between two values $\bar E$ and $\bar E+\delta E$ that differ very little. Their distribution over the states is assumed to be stationary. So Einstein too starts from an ensemble. It is not one system followed through time.[^357-12] Then comes the assumption that carries the weight:

> “Wir machen die Voraussetzung, dass ausser der Energie $E=L+V_a+V_i$ oder einer Function dieser Grösse, für das einzelne System keine Function der Zustandsvariabeln $p$ und $q$ allein vorhanden sei, welche mit der Zeit sich nicht ändert”

In this book's translation: “We make the assumption that, apart from the energy $E=L+V_a+V_i$ or a function of it, there is for the single system no function of the state variables $p$ and $q$ alone that does not change with time.” Here $V_i$ is the internal potential energy, so that $V=V_a+V_i$. The paper continues that the assumption is equivalent to saying that the distribution of the systems is fixed by the value of $E$ and establishes itself of its own accord from any initial values of the state variables that satisfy the condition on the energy.[^357-13]

The argument offered for the equivalence goes one way. Suppose there were a second function $\varphi(q,p)$ that stays constant along the motion and is not a function of $E$. By a suitable choice of the initial states one could give $\sum\varphi$, taken over all $N$ systems, different values. The sum does not change in time and is computed from the distribution. So the energy alone would not fix the distribution.[^357-14] This shows that a second integral would spoil the fixing of the distribution by the energy. It does not show the converse, that without one the distribution is fixed by the energy, and still less that it is reached from every initial state.

What the converse needs is known from §28.8. By (28.427) the constant is the only stationary density on the energy surface exactly if the motion is ergodic, that is, if each set that the motion carries onto itself has measure 0 or 1; and exactly then the time average of each quantity equals its average over the surface. The thin shell of the paper is a stack of such surfaces. On it the energy is constant along each path and is not constant on the shell, so the shell as a whole is not ergodic, and each function of the energy is a stationary density. If the motion is ergodic on each surface of the shell, a stationary density depends on the energy alone, and on a thin shell the paper treats such a function as constant. So everything turns on the word “function”. If it includes every measurable function, for instance the function that is 1 on an invariant set and 0 outside it, then Einstein's assumption is the ergodic property of the surfaces of the shell, apart from surfaces that together have no volume, and it follows from (28.427) that a stationary density depends on the energy alone. If only smooth functions are meant, the argument on p. 419 does not rule out invariant sets that no smooth integral describes. The paper does not say which is meant.

Nor does this uniqueness give what the words “von selbst herstelle” suggest. By (35.1) a density is carried along unchanged, so it does not tend to a constant at each point. What can tend to a limit are the averages of fixed functions against it, and the ergodic property alone does not give that. Mixing is a sufficient premise (§35.5). This is the first gap of the paper: the uniform distribution is assumed to be reached, and the assumption is stronger than the condition on the integrals.

That mechanics allows a second integral is not a remote case. Two uncoupled harmonic oscillators keep their two energies separately, and the average of the kinetic energy of one of them along one motion is half its own energy, which in general differs from its average over the whole shell, a quarter of the total energy (§28.8). The equality of the two averages is the subject of (28.427), and it concerns one system over a long time. Einstein's ensemble does not need it until §8 of the paper, below.

#### 4. The uniform shell

Given stationarity, the number of systems in a small region $g$ is $dN=\psi(q,p)\int_g dz$ with some function $\psi$. The systems found in $g$ at time $t$ are those found at time 0 in the region $G$ that the motion carries onto $g$. The theorem of Liouville gives $\int_Gdz=\int_gdz$, so $\psi$ takes the same value at the point where a system starts and at the point where it arrives. A footnote on this equation points to §§32 and 37 of the second part of Boltzmann's lectures on gas theory of 1898. Section 32 takes a very large number of equal mechanical systems of one total energy and shows that their distribution is stationary if its density, with a factor that the choice of variables requires, depends only on quantities that stay constant during the motion. The simplest case sets that dependence constant, and the section ends: “Ich habe mir einmal erlaubt, die durch diese Formel ausgedrückte Zustandsvertheilung unter einer unendlichen Anzahl von Systemen eine ergodische zu nennen.” (“I once took the liberty of calling the distribution of states among an infinite number of systems that is expressed by this formula an ergodic one”, this book's translation.) In 1898 the word therefore names a distribution over many systems. Section 37 assumes an exponential distribution in the energy for molecules that do not interact and shows that their free motion leaves it unchanged.[^357-15] Hence $\psi$ is a constant of the motion, and by the assumption it is a function of $E$ alone. All the systems have energies that differ infinitely little from $\bar E$, so $\psi$ is constant:

$$dN=A\int_g dz,\tag{35.362}$$

where $A$ does not depend on $q$ and $p$. This is the uniform distribution on the thin shell.[^357-16] The premises used are stationarity, the theorem of Liouville and the assumption of section 3.

#### 5. A small system joined to a large one

The third section joins a system $S$ with variables $z$ and energy $\varepsilon$ to a system $\Sigma$ with variables $\pi$ and energy $H$. Two assumptions are stated here. The terms of the energy that come from the action of one part on the other are neglected against $\varepsilon$; and the energy of $\Sigma$ is infinitely large compared with $\varepsilon$. The energy of the whole is then $E=H+\varepsilon$. The assumption of section 3 is now applied to the joined system, so $dN=A\int dz\,d\pi$ on its shell.[^357-17] Because all systems of the ensemble have energies within $\delta E$ of $\bar E$, one may replace the constant $A$ by any continuous function of the energy that equals $A$ there. Einstein takes $A'e^{-2h(H+\varepsilon)}$ with a constant $h$ that is left open:

$$dN=A'\int_g e^{-2h(H+\varepsilon)}\,dz\,d\pi .\tag{35.363}$$

Integrating over all states of $\Sigma$ that fit the shell gives the number of systems whose small part lies in $dz$:

$$
\begin{gathered}
dN'=A'e^{-2h\varepsilon}\,\chi(\bar E-\varepsilon)\,dz,\\
\chi(x)=\int_{x<H<x+\delta E}e^{-2hH}d\pi .
\end{gathered} \tag{35.364}
$$

To first order in $\delta E$, $\chi(x)=e^{-2hx}\omega(x)\,\delta E$. The product of the two exponentials in (35.364) is $e^{-2h\bar E}$, which does not depend on $\varepsilon$. So the exact statement is simply that the density of $S$ is proportional to $\omega(\bar E-\varepsilon)$. This is (35.181) before the limit, with $\omega_2=\omega$. Einstein's $h$ is a device for moving the dependence on $\varepsilon$ from $\chi$ into the factor in front of it. The paper chooses $h$ so that $\chi(\bar E-\varepsilon)$ does not depend on $\varepsilon$, expands to first order,

$$\chi(\bar E-\varepsilon)=\chi(\bar E)-\varepsilon\,\chi'(\bar E),\tag{35.365}$$

and requires $\chi'(\bar E)=0$. Differentiation of $e^{-2hx}\omega(x)$ gives $e^{-2h\bar E}\omega(\bar E)\{-2h+\omega'(\bar E)/\omega(\bar E)\}=0$, hence $h=\tfrac12\omega'(\bar E)/\omega(\bar E)$, and then

$$dN'=A''e^{-2h\varepsilon}\,dz .\tag{35.366}$$

This is the canonical distribution (35.61), obtained for a part of an isolated system rather than postulated. The paper says that it holds “wenn der Zustand stationär geworden ist” (when the state has become stationary).[^357-18]

The second gap is in (35.365). The terms of second order are dropped with the remark that $\varepsilon$ is infinitely small against $\bar E$. That remark does not show that they are small, because what matters is how fast the slope of $\log\omega$ changes. By Taylor's theorem with remainder, for some $\theta$ between 0 and 1,

$$
\begin{aligned}
&\ln\frac{\omega(E-\varepsilon)}{\omega(E)}+2h\varepsilon\\
&\quad=\frac{\varepsilon^2}{2}\,(\ln\omega)''(E-\theta\varepsilon).
\end{aligned}\tag{35.367}
$$

The right side is the error of the exponential, on the scale of the logarithm. It tends to zero if $\varepsilon^2(\ln\omega)''$ does, which is a statement about the bath and has to be checked for each bath. Take a bath of $n$ squares, that is, $n$ harmonic terms in the energy, for which $\omega(x)\propto x^{n/2-1}$. Write $a=n/2-1$ and hold $\beta=a/E=2h$ fixed while $n$ grows. The exact value of the left side is $a\,[\ln(1-u)+u]$ with $u=\varepsilon/E=\beta\varepsilon/a$, whose leading term is

$$-\frac{a u^2}{2}=-\frac{(\beta\varepsilon)^2}{2a}=-\frac{(\beta\varepsilon)^2}{n-2}.\tag{35.368}$$

For fixed $\beta\varepsilon$ it tends to zero as $n\to\infty$. At $\beta\varepsilon=1$ the exact ratio $\omega(E-\varepsilon)/\omega(E)=(1-1/a)^a$ is 0.3164 for $n=10$, 0.36751 for $n=1000$ and 0.367876 for $n=100\,000$, against $e^{-1}=0.367879$. For baths of this kind the gap closes. For a general bath it is closed by the condition written in (35.181).

#### 6. Why $h$ is positive

The fourth section shows that $h>0$. It begins with a lemma. Let $\varphi$ be a homogeneous quadratic function of $n$ variables, positive except at the origin, and $z(y)$ the volume where $y<\varphi<y+\Delta$ with $\Delta$ infinitely small. Substituting $x_\nu=\alpha x'_\nu$ multiplies volumes by $\alpha^n$ and $\varphi$ by $\alpha^2$, and the width $\Delta$ by $\alpha^{-2}$ on the primed side. So

$$
\begin{gathered}
z(y)=\alpha^{n-2}\,z\!\left(\frac{y}{\alpha^2}\right),\\
\text{hence}\quad z(y)=z(y_0)\left(\frac{y}{y_0}\right)^{n/2-1}.
\end{gathered} \tag{35.369}
$$

The second form follows with $\alpha=\sqrt{y/y_0}$. The paper concludes that $z(y)/z(y/\alpha^2)>1$ for $n>2$ and every positive $\alpha$; the inequality needs $\alpha>1$, and then $z$ increases with $y$.[^357-19]

The result is used for the kinetic energy. The paper cuts the shell of the whole energy into slices at fixed coordinates, in each of which the momenta have a kinetic energy between $E-V$ and $E-V+\delta E$, and concludes that $\omega$ increases with $E$. In a modern form: let $L=\tfrac12 p^{T}M(q)^{-1}p$ with $M$ positive definite. The momenta with $L<x$ fill an ellipsoid of volume $c_n x^{n/2}\sqrt{\det M}$, where $c_n=(2\pi)^{n/2}/\Gamma(n/2+1)$. Integrating over the coordinates with $V<E$ and differentiating,

$$
\begin{aligned}
\omega(E)&=c_n\,\frac n2\int_{V<E}(E-V)^{n/2-1}\\
&\qquad\times\sqrt{\det M}\;dq .
\end{aligned}\tag{35.370}
$$

The premises are that $V$ is bounded below, that the integral is finite, and that the differentiation under the integral is allowed. For $n>2$ both the integrand and the region grow with $E$, so $\omega$ increases and $\omega'\ge0$. If the differentiation may be repeated, $\omega'$ is an integral of a positive function, and then $h>0$. For $n=2$ the integrand does not depend on $E$ and only the region grows. The momenta enter here through the quadratic form of $L$. For a system without such a form nothing of this follows.

#### 7. Two systems with one $h$

The fifth section turns $h$ into a temperature. A small system $S$, the “Thermometer”, is joined to $\Sigma$. Every quantity that can be observed on $S$ is then determined by $h$, and $h$ depends only on the state of $\Sigma$. Two thermometers on the same $\Sigma$ therefore have the same $h$. The paper then argues that two systems $\Sigma_1,\Sigma_2$ can be joined into one stationary system only if $h_1=h_2$. For the converse it joins them with very small coupling terms, attaches one thermometer, and lets the coupling go to zero infinitely slowly. The values of $h_1$ and $h_2$, it says, stay equal and the distribution changes infinitely little, because the distributions depend on the energy alone. The process is called “streng umkehrbar” (strictly reversible). Equality of $h$ is therefore necessary and sufficient for thermal equilibrium, and the relation is transitive.[^357-20] The third gap is the slow separation: the paper argues for it and does not prove it. After separation each part keeps its own energy, so the joined system has a second integral at that moment, and the assumption of section 3 cannot be applied to it. P. Hertz raised this in 1910 (§35.9).

A modern argument for equal $h$ avoids the separation. Join two systems with negligible interaction and give the whole the energy $E$. On the shell of the whole, the energy $E_1$ of the first part has the probability density

$$
\begin{gathered}
\frac{\omega_1(E_1)\,\omega_2(E-E_1)}{\omega_{12}(E)},\\
\omega_{12}(E)=\int\omega_1(E_1)\,\omega_2(E-E_1)\,dE_1,
\end{gathered} \tag{35.371}
$$

which is the premise of (35.181) read for both parts. Suppose that $\omega_1$ and $\omega_2$ have derivatives and that the largest value of this density lies inside the range of $E_1$, not at an end. Then at the largest value the derivative of $\ln\omega_1(E_1)+\ln\omega_2(E-E_1)$ vanishes, that is,

$$
\begin{gathered}
\frac{\omega_1'(E_1)}{2\omega_1(E_1)}=\frac{\omega_2'(E-E_1)}{2\omega_2(E-E_1)},\\
 h_1=h_2 .
\end{gathered} \tag{35.372}
$$

The most probable division gives the two parts one value of $h$. That the energy is near the most probable division needs a further statement. For two baths of $2a_1$ and $2a_2$ squares, $E_1/E$ has the density proportional to $u^{a_1-1}(1-u)^{a_2-1}$. Its mean and standard deviation are

$$
\begin{gathered}
\frac{a_1}{a_1+a_2},\\
\sqrt{\frac{a_1a_2}{(a_1+a_2)^2\,(a_1+a_2+1)}} .
\end{gathered}\tag{35.373}
$$

For $a_1=3$, $a_2=9$ the mean is 0.25, the most probable value 0.2, and the deviation 0.120. For $a_1=3000$, $a_2=9000$ the mean is 0.25, the most probable value 0.249958, and the deviation 0.0040. For large systems the division is near the one with equal $h$, with a spread that shrinks like one over the square root of the size.

#### 8. Equal means for the squares

The sixth section writes the kinetic energy as $L=\tfrac12(\alpha_1r_1^2+\dots+\alpha_nr_n^2)$, with variables $r_\nu$ that Boltzmann calls momentoids, and uses $\int dq\cdots=\int dr\cdots$, which holds if the substitution from the momenta to the $r$ keeps volume. A footnote points to §§33, 34 and 42 of Boltzmann's second part. Section 33 introduces the momentoids. Section 34 shows that in the ergodic distribution each momentoid has the same mean kinetic energy, and adds that this is proved for that distribution and for no other. Section 42 derives the same equality from the exponential distribution of §37, with the value $1/(4h)$, the same for all gases in the vessel.[^357-21] The average of one term in the canonical distribution of a system joined to a much larger one is then, at fixed coordinates, a ratio of two Gaussian integrals:

$$\frac{\displaystyle\int\frac{\alpha_\nu r_\nu^2}{2}\,e^{-h\alpha_\nu r_\nu^2}\,dr_\nu}{\displaystyle\int e^{-h\alpha_\nu r_\nu^2}\,dr_\nu}=\frac1{4h}.\tag{35.374}$$

To prove it, note that the weight is a Gaussian in $r_\nu$ with variance $1/(2h\alpha_\nu)$, so the mean of $\alpha_\nu r_\nu^2/2$ is $1/(4h)$. The integrals over the other variables cancel between numerator and denominator, and the value does not depend on the coordinates, so it survives the integration over them. In the print the exponent reads $-2h[V+\alpha_1r_1^2+\dots]$, without the factor $\tfrac12$ of $L$. With that exponent the ratio would be $1/(8h)$. The result $1/(4h)$ belongs to the exponent with the factor.[^357-22] Summing over the $n$ momentoids gives

$$\bar L=\frac{n}{4h}.\tag{35.375}$$

Every momentoid has the same mean kinetic energy. This is the equipartition of (28.423) and (28.424), here for a small system joined to a large one.

#### 9. The temperature scale

The seventh section takes one gas molecule as the small system and all the others as the large one. The canonical law gives the distribution of the variables of the molecule, and $h$ is the same for a molecule of another kind in the same vessel, so the generalized Maxwell distribution for ideal gases is proved. The motion of the center of gravity of a molecule has three momentoids, with mean kinetic energy $3/(4h)$. The kinetic theory of gases says that this is proportional to the pressure at constant volume. Setting it by definition proportional to the absolute temperature gives $1/(4h)=\kappa T=\tfrac12\,\omega(\bar E)/\omega'(\bar E)$, “wobei $\kappa$ eine universelle Constante” (where $\kappa$ is a universal constant).[^357-23] This is the third relation of (35.361). The temperature is not derived from the mechanics. It is fixed by a choice of scale that makes it agree with the gas thermometer, and the number $\kappa$ remains open. The kinetic energy of each momentoid is $\kappa T$, so $2\kappa T$ plays the part of Gibbs's modulus $\Theta$:

| Einstein, 1902 | Gibbs, 1902 (§35.2) | Later letters |
|---|---|---|
| $h$ | $1/(2\Theta)$ | $1/(2k_BT)$ |
| $2\kappa T$ | $\Theta$ | $k_BT$ |
| $2\kappa$ | $1/K$ | $k_B$ |

#### 10. Heat and the entropy

The eighth section considers the same system under slow changes. From Lagrange's equations the heat taken in during a time $dt$, in mechanical units, is the work of the forces $\Pi_\nu$ of the second kind, and it can be rewritten as

$$dQ=\sum_\nu\frac{\partial V}{\partial q_\nu}\,dq_\nu+dL .\tag{35.376}$$

(The printed line has a prime on the coordinate in the first derivative; the line above it in the print shows that $\partial V/\partial q_\nu$ is meant.) With $T=1/(4\kappa h)=\bar L/(n\kappa)$, from (35.375) (the print writes $L$ for this mean),[^357-24]

$$\frac{dQ}{T}=n\kappa\,\frac{dL}{\bar L}+4\kappa h\sum_\nu\frac{\partial V}{\partial q_\nu}\,dq_\nu .\tag{35.377}$$

Here the paper takes the step that is its fourth gap. The time $dt$ is chosen so long that the sum may be replaced by its average over infinitely many systems of equal temperature, and so short that $h$ and $V$ change infinitely little through the explicit time. The average over time is set equal to the average over the ensemble. For one system this equality is the content of (28.427); the paper does not prove it.

Suppose now that the systems pass from the values $(h,V)$ to $(h+\delta h,V+\delta V)$. Let $N$ systems have the density $e^{-2h(V^*+L)}$, where $V^*$ is $V$ with its additive constant chosen so that the factor in front is 1. Conservation of the number $N$ gives $\langle\delta(hV^*)\rangle+\bar L\,\delta h=0$, where the angle brackets denote the average over the systems of the change at fixed state. The average of $\sum\partial V^*/\partial q\,dq$ is the increase that the mean potential energy would have if the distribution changed but $V$ did not change explicitly, $\delta\bar V^*-\langle\delta V^*\rangle$. Multiplying by $4\kappa h$ and using the conservation of $N$,

$$4\kappa h\sum_\nu\frac{\partial V}{\partial q_\nu}\,dq_\nu=4\kappa\,\delta(h\bar V^*)-n\kappa\,\frac{\delta\bar L}{\bar L},\tag{35.378}$$

because $h=n/(4\bar L)$ and so $\delta h=-n\,\delta\bar L/(4\bar L^2)$. Put (35.378) into (35.377), with $dL$ now the change of the mean $\bar L$. The terms in $\delta\bar L$ cancel, and $4\kappa h=1/T$ gives

$$\frac{dQ}{T}=\delta\!\left(\frac{\bar E^*}{T}\right),\qquad\bar E^*=\bar V^*+\bar L .\tag{35.379}$$

(The step from $\bar V^*$ to $\bar E^*$ uses $\bar L/T=n\kappa$, a constant.) So $dQ/T$ is a complete differential. “Der zweite Hauptsatz erscheint also als notwendige Folge des mechanischen Weltbildes”, the paper says (“The second law thus appears as a necessary consequence of the mechanical picture of the world”, this book's translation). $\bar E^*/T$ is the entropy up to an additive constant.[^357-25]

The same identity follows in a few lines in the variables of §35.2. For the canonical density with $\beta=2h$ and $Z=\int e^{-\beta H}dz$, a slow change that keeps the distribution canonical, with external parameters $a$, takes in the heat $\delta Q=d\bar E-\overline{\partial H/\partial a}\,da$, by the definition of heat as the change of mean energy less the mean work. Differentiating $\ln Z$ under the integral, $d\ln Z=-\bar E\,d\beta-\beta\,\overline{\partial H/\partial a}\,da$, so that

$$d\,(\ln Z+\beta\bar E)=\beta\,\delta Q .\tag{35.380}$$

This is the third formula of (35.61) with $\Theta=1/\beta$, and the premises are those of (35.61), together with the premise that the state stays canonical during the change. The fourth gap of the paper is there: to assume that a slow process passes through canonical states is to assume what the average over time was meant to give.

The ninth section computes the entropy. The paper writes $\varepsilon$ for it, a letter that this book has used for an energy; here it is $S$. With $E^*=E+E_0$ and the condition that fixes $E_0$,

$$S=\frac{E}{T}+2\kappa\log\int e^{-2hE(q,p)}\,dz+\text{const}.\tag{35.381}$$

The print gives the condition as $\int e^{-2h(E-E_0)}dz=N$; with $E^*=E+E_0$ and the factor 1 it must be $e^{-2h(E+E_0)}$, and then $E_0/T=2\kappa\ln(\int e^{-2hE}dz/N)$. The final formula on the page is right.[^357-26] In later letters $S=U/T+k_B\ln Z$. It agrees, up to the constant, with $-k_B\bar\eta$ of the canonical ensemble of §35.2, since $-\bar\eta=\ln Z+\beta\bar E$.

A last short section, the tenth, widens the second law. Nothing was assumed about the forces that come from $V_a$, so Carnot's principle may be applied to ideal processes made with any choice of them, and the results mean something in reality only where those auxiliary forces no longer appear.[^357-27]

### Consequence

<figure id="fig35-28" class="fig gallery">
<a href="img/einstein-1902-p433.jpg"><img src="img/einstein-1902-p433.jpg" alt="Page 433, the last page, dated Bern, June 1902." width="938" height="1500"></a>
<figcaption><strong>Fig. 35.28.</strong> Page 433, the last page, dated Bern, June 1902. <a href="https://archive.org/details/sim_annalen-der-physik_1902_9_2/page/n188">Internet Archive</a></figcaption>
</figure>

The paper of June 1902 derives, for a small system joined to a very large one, the canonical distribution with $h=\omega'/2\omega$, the positivity of $h$, the equality of $h$ in equilibrium and its transitivity, equipartition over the momentoids, the statement that $dQ/T$ is a complete differential, and an expression for the entropy. It does not say that the entropy of an isolated system cannot decrease, and it gives no argument for a direction of any process.

Four places hold an assumption that the paper states in part or not at all. The distribution on the shell is taken to be reached from any initial state. The second order in the bath is dropped, which (35.181) and (35.368) repair for the baths they cover. The two systems are separated slowly, at a moment when the premise on the integrals fails. The sum over a short time is replaced by an average over systems.

The paper asks its own next question. After the fifth section it says that up to this point the mechanical nature of the systems has been used only through the theorem of Liouville and the principle of energy, and continues: “Wahrscheinlich lassen sich die Fundamente der Wärmetheorie für noch weit allgemeiner definirte Systeme entwickeln.” (“Probably the foundations of the theory of heat can be developed for systems defined far more generally”, this book's translation.) It will not try this here.[^357-28] The entropy formula contains only $E$ and $T$, without the form of $E$ as a sum of potential and kinetic energy, and the last pages take this as a sign that the results are more general than the mechanical picture used.[^357-29] How much of the mechanics was needed, and what can be added to get the increase of the entropy, is the subject of a paper signed in Bern in January 1903 (§35.8).

## 35.8 Bern, January 1903. Without mechanics

### Situation

A second paper by Einstein was signed “Bern, Januar 1903” and received by the *Annalen der Physik* on 26 January 1903. The issue that holds it is dated 16 April. Its title is *Eine Theorie der Grundlagen der Thermodynamik* (A theory of the foundations of thermodynamics).[^358-1] A chronology of Einstein's life gives 6 January 1903 as the day of the marriage to Mileva Marić.[^358-2] A letter to Michele Besso that an auction house dates to January 1903 speaks of a piece of work just sent off. In the English of the sale catalogue: “I sent off my work on Monday in the end, after many modifications and corrections. But it is now all completely clear and straightforward, so that I am completely happy with it.”[^358-3] Besso, born in 1873, later worked beside Einstein at the patent office; in June 1905 Einstein thanked “mein Freund und Kollege M. Besso” for standing faithfully by while the problem of moving bodies was being worked on.[^358-4]


<figure id="fig35-29" class="fig gallery">
<a href="img/einstein-1905-p921.jpg"><img src="img/einstein-1905-p921.jpg" alt="Annalen der Physik (4) 17, page 921: the end of the paper of 1905 on moving bodies, with the thanks to M. Besso." width="998" height="1481"></a>
<figcaption><strong>Fig. 35.29.</strong> <em>Annalen der Physik</em> (4) 17, page 921: the end of the paper of 1905 on moving bodies, with the thanks to M. Besso. <a href="https://archive.org/details/sim_annalen-der-physik_1905_17_5/page/n144">Internet Archive</a></figcaption>
</figure>
The new paper begins from the old one. In a recently published work, it says, the theorems on thermal equilibrium and the concept of entropy were derived with the help of the kinetic theory of heat, and a question now follows of itself:

> “Es drängt sich nun naturgemäß die Frage auf, ob die kinetische Theorie auch wirklich notwendig ist, um jene Fundamente der Wärmetheorie herleiten zu können, oder ob vielleicht bereits Voraussetzungen allgemeinerer Art dazu genügen können.”

In this book's translation: “The question now naturally arises whether the kinetic theory is really necessary in order to derive those foundations of the theory of heat, or whether assumptions of a more general kind may already be enough for it.” The paper says that they are, and sets out to show by what kind of reasoning.[^358-5]

The paper of June 1902 had already said that the foundations of the theory of heat could probably be developed for systems defined far more generally (§35.7). It also lacked an argument for the increase of the entropy. The new paper has 18 pages, no footnote and no citation.[^358-6] The questions of this section are two. What is left of the premises when the equations of mechanics are removed? And what must be added to obtain the second law?

### Work

#### 1. Any equations with one integral

<figure id="fig35-30" class="fig gallery">
<a href="img/einstein-1903-p170.jpg"><img src="img/einstein-1903-p170.jpg" alt="Annalen der Physik (4) 11, page 170: the first page of the paper of 1903." width="974" height="1500"></a>
<figcaption><strong>Fig. 35.30.</strong> <em>Annalen der Physik</em> (4) 11, page 170: the first page of the paper of 1903. <a href="https://archive.org/details/sim_annalen-der-physik_1903_11_1/page/n177">Internet Archive</a></figcaption>
</figure>

The state of a system, the paper says, is fixed by very many scalar quantities $p_1,\dots,p_n$, the variables of state. In this section the letters $p_i$ are any such variables and not momenta. A system is isolated if it does not interact with others, and then its state at one instant fixes its change in the next:

$$\frac{dp_i}{dt}=\varphi_i(p_1,\dots,p_n),\qquad i=1,\dots,n,\tag{35.421}$$

with single-valued functions $\varphi_i$.[^358-7] The equations need not be linear, although the next sentence of the print calls them linear. There is one quantity that the motion keeps, the energy $E(p)$, and the paper adds: “Wir nehmen zugleich an, daß keine weitere, von dieser unabhängige Integralgleichung solcher Art vorhanden sei.” (“We assume at the same time that there is no further integral equation of this kind independent of it”, this book's translation.)[^358-8] Call this premise B1.

The second section adds two premises from outside the equations. B2: experience shows that an isolated system reaches after some time a state in which no perceptible quantity changes, the stationary state. B3: a perceptible quantity is a time average of some function of the variables, and the variables take the same sets of values again and again with a frequency that stays the same. The paper makes B3 precise. Let the system be followed through a time $T$, and let it spend the time $\tau$ in a region $\Gamma$ of the variables. Then $\tau/T$ has a definite limit as $T\to\infty$ for each region, and the limit is infinitely small for an infinitely small region.[^358-9]

#### 2. The density that stays

Take very many, $N$, independent systems, all obeying (35.421), with energies between $E^*$ and $E^*+\delta E^*$. From B3 the paper concludes that the number of systems in a region $\Gamma$ is $N\lim\tau/T$, which does not depend on the time, and writes it for a small region $g$ as $dN=D(p)\int_gdp$. The print's letter for this density is $\varepsilon$; here it is $D$, as for Gibbs's density.[^358-10] The step from one system to $N$ assumes that every system on the shell has the same limit $\tau/T$. One system's time average says what that system does. It says what a system chosen at random does only if the others do the same, which is the ergodic property of (28.427). Unless B1 is read for every measurable function, it does not give this, as §35.7 showed for the assumption of 1902.

Now the density must be stationary. Under (35.421) the number of systems in a fixed region changes only by what flows across its boundary, so $\partial D/\partial t+\sum_i\partial(D\varphi_i)/\partial p_i=0$, and stationary means

$$
\begin{gathered}
\sum_i\frac{\partial(D\varphi_i)}{\partial p_i}=0,\\
\text{or, if }D>0,\quad \frac{d}{dt}\ln D=-\operatorname{div}\varphi ,
\end{gathered} \tag{35.422}
$$

where $\operatorname{div}\varphi=\sum_i\partial\varphi_i/\partial p_i$ and $d/dt$ is taken along the motion. The paper integrates the second form along the motion:

$$D=e^{-m+\psi(E)},\qquad m=\int dt\,\operatorname{div}\varphi .\tag{35.423}$$

The function $\psi$ is the constant of integration. It may depend on the variables only through what does not change in time, hence by B1 only through $E$; and on the shell it is constant. So $dN=\text{const}\cdot e^{-m}\int_gdp$.[^358-11]

Here the paper has a gap. The integral in (35.423) is taken along one orbit. That it defines a single-valued function of the state is the existence of a positive stationary density. It is a premise on the equations, not a theorem about them.

**Theorem.** Let the functions $\varphi_i$ be continuously differentiable and let $D$ be a positive, continuously differentiable stationary density on a region that the motion does not leave. Then at each point where all $\varphi_i$ vanish, $\operatorname{div}\varphi=0$; and along each closed orbit of period $\tau$, $\int_0^\tau\operatorname{div}\varphi\,dt=0$.

**Proof.** By (35.422), $\ln D(p(t_2))-\ln D(p(t_1))=-\int_{t_1}^{t_2}\operatorname{div}\varphi\,dt$. At a rest point $p(t)$ is constant, so the left side is zero while the right side is $-(t_2-t_1)\operatorname{div}\varphi$. On a closed orbit $p(\tau)=p(0)$, so the integral over one period is zero. $\square$

The last sentence of B3 shuts out the simplest way of failing this condition. Take two variables with

$$
\begin{aligned}
&\frac{dp_1}{dt}=-p_1p_2,\qquad\frac{dp_2}{dt}=0,\\
&\quad E=p_2>0 .
\end{aligned} \tag{35.424}
$$

A continuous function that stays constant along the motion takes at $(p_1,p_2)$ its value at $(0,p_2)$, because $p_1\to0$; so it is a function of $E$, and B1 holds among continuous functions. Each system comes to rest at $p_1=0$, so B2 holds. It breaks the last sentence of B3: a system with $p_2=E$ spends nearly all of a long time in any small region around $(0,E)$, so $\tau/T$ does not become small with the region. And $\operatorname{div}\varphi=-p_2\ne0$ on the line of rest points. By the theorem there is no positive, continuously differentiable stationary density on any region that contains a part of the line. The stationary distributions of a shell are concentrated on $p_1=0$, a set of zero volume, and the paper's $e^{-m}$ does not exist there. The theorem asks for more than B3 states: that the limit go to zero in proportion to the volume of the region, with a factor that is positive and smooth.

A system with nonzero divergence can also have a smooth density. For

$$
\begin{aligned}
&\frac{dx}{dt}=x(1-y),\qquad\frac{dy}{dt}=y(x-1),\\
&\quad x,y>0,
\end{aligned} \tag{35.425}
$$

the divergence is $x-y$, the quantity $E=x-\ln x+y-\ln y$ is kept, and $D=1/(xy)$ satisfies (35.422), since $D\varphi_1=(1-y)/y$ does not depend on $x$ and $D\varphi_2=(x-1)/x$ does not depend on $y$. Here $m=\ln x+\ln y$.

#### 3. Variables that keep volume

The paper then changes variables. It seeks new ones $\pi_1,\dots,\pi_n$ whose Jacobian determinant is $\partial(\pi)/\partial(p)=e^{-m}$, and gives one choice: $\pi_k=p_k$ for $k\ge2$ and

$$\pi_1=\int e^{-m}\,dp_1 .\tag{35.426}$$

The matrix of derivatives is triangular, with $\partial\pi_1/\partial p_1=e^{-m}$ on the diagonal and ones elsewhere, so the determinant is $e^{-m}$. It is positive, so the substitution is one to one along each line on which the integral is taken. Then $dN=\text{const}\int d\pi_1\cdots d\pi_n$, and by (35.422) the equations in the new variables have zero divergence.[^358-12] From here the paper always supposes such variables. In (35.425) the choice $\pi=(\ln x,\ln y)$ gives $\dot\pi_1=1-e^{\pi_2}$, $\dot\pi_2=e^{\pi_1}-1$, the equations of a mechanical system with one degree of freedom.

This step replaces the theorem of Liouville in the paper of 1902. That theorem was a property of Hamilton's equations. Here the preserved volume is put in by the choice of variables, after the existence of a stationary density has been assumed.

#### 4. Contact and temperature

The third section composes each isolated system of two parts, $\Sigma$ with variables $\Pi$ and $\sigma$ with variables $\pi$, with energy $E=H+\eta$ up to a relatively infinitely small term, and $\eta$ infinitely small against $H$.[^358-13] Two premises are stated: the interaction energy is negligible, and the bath is large. A third is used without being stated, that the preserved volume of the joined system is the product $d\Pi\,d\pi$ of one for each part. The argument of §35.7 then repeats. The number of systems with the small part in $d\pi$ is $e^{-2h\eta}d\pi$ times a bath integral $\chi(E^*-\eta)=\int e^{-2hH}d\Pi$, and $h$ is chosen so that $\chi$ does not depend on $\eta$ to first order:

$$
\begin{gathered}
h=\frac{\omega'(E^*)}{2\omega(E^*)},\\
dN_2\propto e^{-2h\eta}\,d\pi_1\cdots d\pi_l .
\end{gathered}\tag{35.427}
$$

This is (35.181) and (35.361) again, with $\omega$ the shell volume of $\Sigma$ in the variables $\Pi$.[^358-14] The equations of motion have dropped out. What has not been carried over from 1902 is the proof that $h>0$: without the quadratic form of the kinetic energy nothing forces $\omega$ to grow with $E$. For example, if $E=z_1+\dots+z_k$, $k\ge2$, with each $z_i$ spread evenly between $-1$ and $1$, the volume $\omega(E)$ rises for $E<0$ and falls for $E>0$, and $h$ is negative in the upper half. The paper does not repeat the proof.

The fourth section defines the absolute temperature by $T=1/(4h\kappa)$, with $\kappa$ a universal constant. It shows that the state of a small thermometer depends only on $T$, that two systems that give one thermometer the same state have the same $T$, and, by coupling two systems and then reducing the coupling infinitely slowly, that the two parts of an isolated system keep one temperature when separated. The last step is the gap of §35.7 again.[^358-15]

It then joins one monatomic molecule of mass $\mu$ and velocity $(\xi,\eta,\zeta)$ to an ideal gas, obtains the distribution $\text{const}\cdot e^{-h\mu(\xi^2+\eta^2+\zeta^2)}$, and prints the mean kinetic energy of the molecule as $1/(4h)$.[^358-16] Each component is Gaussian with variance $1/(2h\mu)$, so

$$
\begin{aligned}
&\overline{\frac{\mu}{2}(\xi^2+\eta^2+\zeta^2)}\\
&\quad=\frac{\mu}{2}\cdot\frac{3}{2h\mu}=\frac3{4h}=3\kappa T .
\end{aligned}\tag{35.428}
$$

The printed $1/(4h)$ lacks the factor 3; the paper of 1902 had $3/(4h)$, and the paper of 1904 has $3\kappa T$. The argument that follows is not changed. The quantity is proportional to the pressure of the gas at constant volume, and so to the temperature of a gas thermometer. Therefore, the paper says, what it calls absolute temperature is nothing else than the temperature measured with a gas thermometer.[^358-17]

#### 5. Slow processes, heat and entropy

The fifth and sixth sections let the system change so slowly that its distribution is at each instant the stationary one up to the infinitely small. Such a change may come from a change of $E$, or from an explicit, slow dependence of the functions $\varphi_i$ on the time. The paper calls a change “adiabatisch” when other systems act only through quantities $\lambda_1,\lambda_2,\dots$ that enter the equations, and “isopyknisch” when contact with a system of another temperature takes place, after which the $\varphi_i$ are as before; the energy then given is the heat. It says that, apart from the relatively infinitely small, each slow process can “offenbar” (evidently) be built from a succession of infinitely small steps of these two kinds.[^358-18] That is assumed and not shown.

With $E$ depending on the variables and on the $\lambda$, $dE=\sum_\lambda(\partial E/\partial\lambda)\,d\lambda+dQ$, where $dQ$ is the heat. Before and after each step the distribution is canonical, $dW=e^{c-2hE}dp$ with $\int e^{c-2hE}dp=1$. Differentiating the normalization gives

$$
\begin{aligned}
&\int\Bigl(dc-2E\,dh-2h\sum_\lambda\frac{\partial E}{\partial\lambda}\,d\lambda\Bigr)\\
&\qquad\times e^{c-2hE}\,dp=0 .
\end{aligned} \tag{35.429}
$$

The paper now says that in the integral the bracket may count as a constant, because the energy of the system never differs noticeably from a mean value, and sets the bracket to zero.[^358-19] The bracket also holds $\partial E/\partial\lambda$, which depends on the state. The step is exact if $E$ and $\partial E/\partial\lambda$ are read as means over the distribution, and then (35.429) is simply $dc=2\bar E\,dh+2h\sum\overline{\partial E/\partial\lambda}\,d\lambda$. With $dQ=d\bar E-\sum\overline{\partial E/\partial\lambda}\,d\lambda$ and $1/(4h)=\kappa T$, the two equations give

$$
\begin{gathered}
\frac{dQ}{T}=d\!\left(\frac{\bar E}{T}-2\kappa c\right)=dS,\\
 S=\frac{\bar E}{T}+2\kappa\log\int e^{-2hE}\,dp ,
\end{gathered} \tag{35.430}
$$

the entropy that the paper of 1902 had found, (35.381).[^358-20] It is the identity $\beta\,\delta Q=d(\ln Z+\beta\bar E)$ (35.380) with $\beta=2h$.

The identity rests on a premise that mechanics supplied and that the general equations do not: the volume $dp$ must be the same before and after the step. If the preserved volume of (35.423) depends on $\lambda$, a term appears that need not be a differential. Here is a system, made for this book, that shows it. Take two variables with

$$
\begin{gathered}
\frac{dp_1}{dt}=e^{\lambda p_1^2/2}\,p_2,\\
\frac{dp_2}{dt}=-e^{\lambda p_1^2/2}\,p_1,\\
 E=\frac{p_1^2+p_2^2}{2} .
\end{gathered} \tag{35.431}
$$

The orbits are circles, one on each energy, so B1 holds, and each system spends the same fraction of time in each arc as every other system of the same energy. The preserved density is $e^{-\lambda p_1^2/2}$, because $e^{-\lambda p_1^2/2}\varphi=(p_2,-p_1)$ has zero divergence. In the variables $\pi_1=\int_0^{p_1}e^{-\lambda s^2/2}\,ds$ and $\pi_2=p_2$ each pair obeys Hamilton's equations with the Hamiltonian $E$. Now let a system consist of a large number $n$ of such pairs, coupled by a very small term added to the sum of these Hamiltonians. The preserved volume is then the product of those of the pairs. Assume that only the total energy, again called $E$, is kept; this is not proved here. The coupling energy is neglected. The energy is then sharp, and the canonical distribution in the preserved volume, $\propto e^{-\beta E-\lambda\sum p_1^2/2}$ with $\beta=2h$, $\beta>0$ and $\beta+\lambda>0$, describes it. Its mean energy is $\bar E=\tfrac n2\bigl[1/(\beta+\lambda)+1/\beta\bigr]$. The energy does not contain $\lambda$. So a slow change of $\lambda$ does no work on any system and, with no contact, leaves $E$ as it was: $dQ=d\bar E$ in every step. But

$$
\begin{aligned}
&\frac{\partial}{\partial\lambda}\Bigl(\beta\frac{\partial\bar E}{\partial\beta}\Bigr)-\frac{\partial}{\partial\beta}\Bigl(\beta\frac{\partial\bar E}{\partial\lambda}\Bigr)\\
&\quad=-\frac{\partial\bar E}{\partial\lambda}=\frac n{2(\beta+\lambda)^2}\ne0 .
\end{aligned}\tag{35.432}
$$

So $\beta\,dQ$ is not the differential of any function of $\beta$ and $\lambda$: around a closed loop of the two, $\oint dQ/T$ need not vanish. Also, $\bar E=$ const shows that raising $\lambda$ lowers $\beta$, which raises $T$ at no cost in energy. The substitution (35.426) does not remove the difficulty, because it depends on $\lambda$ when the preserved volume does, and a change of $\lambda$ then moves the state in the new variables in addition to the motion (35.421). Hamilton's equations avoid it, since their preserved volume $dq\,dp$ does not depend on any parameter. The premise needed is that the preserved volume does not depend on $\lambda$.

#### 6. The probability of a distribution

The paper turns to the second law “in seiner allgemeinsten Form” (in its most general form) and studies the probability of distributions of $N$ isolated systems of nearly one energy.[^358-21] In the stationary distribution each system is equally likely to be in any part of the shell of equal volume. Cut the shell into $l$ equal cells $g_1,\dots,g_l$; then each cell has probability $1/l$, and the probability that $N_1$ systems are in $g_1$, $N_2$ in $g_2$, and so on is

$$
\begin{gathered}
W=\Bigl(\frac1l\Bigr)^N\frac{N!}{N_1!\,N_2!\cdots N_l!},\\
\log W=\text{const}-\sum_{i=1}^lN_i\log N_i .
\end{gathered} \tag{35.433}
$$

(The print writes $\varepsilon_i$ for the $N_i$ and, as the last index of the first formula, $n$ where $l$ is meant.) The second form holds for large $N_i$ by Stirling's formula (28.11), with terms of the order of $\log N_i$ for each cell dropped. It is the count of §28.4, applied to whole systems. For large $l$ the paper writes $\log W=\text{const}-\int D\log D\,dp$.[^358-22] With $P=D/N$ this is $\text{const}-N\int P\log P\,dp$, that is, $-N$ times Gibbs's mean index $\bar\eta$ plus a constant.

The uniform distribution gives the largest value. Since $x\log x$ is convex, for any numbers $N_i\ge0$ with sum $N$,

$$\sum_{i=1}^lN_i\log N_i\ge N\log\frac{N}{l},\tag{35.434}$$

with equality exactly if all $N_i$ are equal. The paper says that this is easy to prove, and that if the density depends on the variables there are neighboring distributions with larger $W$. Then comes the premise on which the rest hangs, B4:

> “Verfolgen wir die betrachteten $N$ Systeme eine beliebige Zeit hindurch, so wird sich die Zustandsverteilung, also auch $W$ beständig mit der Zeit ändern, und wir werden anzunehmen haben, daß immer wahrscheinlichere Zustandsverteilungen auf unwahrscheinliche folgen werden, d. h. daß $W$ stets zunimmt, bis die Zustandsverteilung konstant und $W$ ein Maximum geworden ist.”

In this book's translation: “If we follow the $N$ systems under consideration through any time, the distribution of states, and so also $W$, will change continually with time, and we shall have to assume that more probable distributions of states will always follow improbable ones, that is, that $W$ always increases until the distribution of states has become constant and $W$ a maximum.” Hence, for a later time $t'$,[^358-23]

$$-\int D'\log D'\,dp\ \ge\ -\int D\log D\,dp .\tag{35.435}$$

If $\log D$ and $\log D'$ differ little among the $N$ systems, then, since both densities integrate to $N$, (35.435) reduces to $-\log D'\ge-\log D$.[^358-24]

#### 7. The inequality of the second law

<figure id="fig35-31" class="fig gallery">
<a href="img/einstein-1903-p187.jpg"><img src="img/einstein-1903-p187.jpg" alt="Page 187: the second law, and the date, Bern, January 1903." width="901" height="1500"></a>
<figcaption><strong>Fig. 35.31.</strong> Page 187: the second law, and the date, Bern, January 1903. <a href="https://archive.org/details/sim_annalen-der-physik_1903_11_1/page/n194">Internet Archive</a></figcaption>
</figure>

The eighth section takes a finite number of parts $\sigma_1,\sigma_2,\dots$ of an isolated whole, thermally separate at first and each nearly stationary, at any temperatures. Each has $dw_\nu=e^{c_\nu-2h_\nu E_\nu}dp^{(\nu)}$, and the paper writes for the whole

$$dw=e^{\sum_\nu(c_\nu-2h_\nu E_\nu)}\,dp ,\tag{35.436}$$

which is the premise that the parts are independent. After any interaction the parts are again separate and stationary, and the same form holds with primes. Put $D=Ne^{\sum(c-2hE)}$ and $D'$ likewise, nearly the same for all the systems, and use $-\log D'\ge-\log D$. This gives $\sum(2h'E'-c')\ge\sum(2hE-c)$, and by §6 of the paper each term is an entropy up to a universal factor:

$$S_1'+S_2'+\dots\ \ge\ S_1+S_2+\dots\tag{35.437}$$

In the paper's words, the sum of the entropies of the parts of an isolated system is after any process equal to or greater than the sum before the process.[^358-25] The ninth section applies this to a machine that runs through a cycle, takes heat $Q$ from a reservoir much larger than the machine, and works only on systems that it influences adiabatically and infinitely slowly. The entropy changes are $-Q/T$ for the reservoir and zero for the machine and for the others, so $-Q/T\ge0$, and $Q\le0$. No perpetual motion of the second kind exists.[^358-26]

#### 8. Why the assumption does not follow from the equations

B4 is not a consequence of (35.421). In the variables of the third section the motion keeps volume, and then the density moves unchanged with the systems, by the reasoning of (35.1). By the first line of (35.241),

$$\int D\log D\,dp\quad\text{is the same at every time.}\tag{35.438}$$

So the integral form of $\log W$ does not change, and a strict increase of $W$ for the exact density is impossible. The paper does not say this.

The counting of (35.433) with cells of finite size behaves differently. Let $D_c$ be the mean of $D$ over each cell, $N_i$ divided by the cell volume. The second line of (35.241) says that $-\int D_c\log D_c\,dp\ge-\int D\log D\,dp$ at each time. Suppose that at time $t$ the density is constant on each cell. Then, at any time $t'$,

$$
\begin{aligned}
-\int D_c'\log D_c'\,dp&\ge-\int D'\log D'\,dp\\
&=-\int D\log D\,dp\\
&=-\int D_c\log D_c\,dp .
\end{aligned}\tag{35.439}
$$

The coarse quantity at $t'$ is not less than at $t$. This is a theorem, and it is weaker than B4 in two ways. It compares with one time at which the density is uniform within cells, not two later times with each other; and it holds for $t'$ before $t$ as much as after. The coarse quantity need not grow. Let four equal cells divide a circle and the density be spread uniformly over one cell, and turn the circle. After half a cell's turn the coarse value has risen by $\log2$ times $N$; after a full cell's turn it is back.


<figure id="fig35-32" class="fig drawn">
<a href="fig/two-chains.svg"><img src="fig/two-chains.svg" alt="Two columns of boxes joined by arrows. The column of 1902 goes from mechanics to the uniform density on the shell; the column of 1903 goes from any equations through premises B1 to B4." width="600" height="862"></a>
<figcaption><strong>Fig. 35.32.</strong> Modern reconstruction. Premises of the papers of 1902 and 1903 up to the density on the shell, and premise B4; the premises on the contact of two parts and on the size of the bath are not drawn. A dashed box is assumed; a solid box is derived. </figcaption>
</figure>
#### 9. A modern argument for the inequality

The inequality (35.437) can be proved without B4, if the premise (35.436) on the parts holds at the start. This proof is modern. It uses two facts that Gibbs's book contains for canonical ensembles and for parts of an ensemble. Write $\mathcal S(\rho)=-2\kappa\int\rho\log\rho$ for the entropy of a probability density $\rho$ in this sense, assumed finite.

**Theorem.** Let parts 1 and 2 have variables $p_1$ and $p_2$, let the motion of the whole preserve $dp_1\,dp_2$, and let the density at time 0 be the product of canonical densities $\rho_i\propto e^{-2h_iE_i(p_i)}$. At a later time $t$, assume that there is a value $h_i'$ for which the canonical density of part $i$ has the mean energy that part $i$ has at $t$, and that the entropies used are finite. Then

$$S_1(h_1')+S_2(h_2')\ \ge\ S_1(h_1)+S_2(h_2),\tag{35.440}$$

where $S_i(h)$ is the entropy (35.430) of part $i$.

**Proof.** Let $\rho_{12}(t)$ be the density of the whole and $\rho_i(t)$ the density of part $i$, obtained by integrating out the other. First, $\mathcal S(\rho_{12}(t))=\mathcal S(\rho_{12}(0))$, by (35.1) and the first line of (35.241). Second, $\mathcal S(\rho_{12}(0))=\mathcal S(\rho_1(0))+\mathcal S(\rho_2(0))$, because the density is a product. Third,

$$
\begin{aligned}
&\mathcal S(\rho_1(t))+\mathcal S(\rho_2(t))-\mathcal S(\rho_{12}(t))\\
&\quad=2\kappa\int\rho_{12}\log\frac{\rho_{12}}{\rho_1\rho_2}\ \ge\ 0,
\end{aligned}\tag{35.441}
$$

since $\log x\ge1-1/x$ and both $\rho_{12}$ and $\rho_1\rho_2$ integrate to 1. Fourth, for a density $\rho$ of mean energy $U$ and the canonical density $\rho_h$ of the same mean energy, $\int\rho\log(\rho/\rho_h)\ge0$ gives $\mathcal S(\rho)\le\mathcal S(\rho_h)$, because $\log\rho_h$ is linear in $E$ and so has the same mean in both. Now $\mathcal S(\rho_i(0))=S_i(h_i)$ and $\mathcal S(\rho_i(t))\le S_i(h_i')$, and the four facts give (35.440). $\square$

Apart from the preservation of $dp_1\,dp_2$, nothing is assumed about the interaction, and nothing about mixing or about the state at time $t$. The premise that singles out one time is the independence of the parts at time 0. At that time the entropies of the parts add to the entropy of the whole, and at each other time, later or earlier, their sum is not smaller than at time 0. The inequality does not compare two later times with each other. For the machine, the same four facts give a short proof of the last section of the paper for one reservoir: if a system starts in the canonical density $\rho_h$, its parameters run through a cycle, and the motion preserves the volume $dp$ at each value of the parameters, then $\int\rho(t)\log\rho(t)=\int\rho_h\log\rho_h$ and $\int\rho(t)\log(\rho(t)/\rho_h)\ge0$, which together give $2h\,(\bar E(t)-\bar E(0))\ge0$. No work comes out on the average if $h>0$.

#### 10. Beside Gibbs

The book of 1902 reaches the same inequality for bodies brought into contact, on pp. 158–160 (§35.5). It starts with two independent ensembles, so that the mean index of the pair is the sum of the two, uses the theorem that the mean index of the pair is not less than that sum, and then writes that the mean index of the pair does not increase with time, on the strength of its earlier consideration of cells and stirring.[^358-27] The paper of 1903 starts from the same independence and adds B4. The added premise is different: Gibbs adds a general case of mixing, Einstein an assumption on what is probable. For the exact density of the pair, the step that each of them adds is not needed for the inequality, by (35.438), provided the entropies after contact are those of the parts.

### Consequence

The paper of January 1903 keeps from mechanics the existence of an energy and drops the rest. In its place it has one equation of motion of any form, and premises: no second integral, the approach to a stationary state, time averages with one frequency for all systems of the shell, weak contact, a large bath, and for the second law that $W$ always grows. This book's account adds premises that the paper does not state: the stationary density is positive and smooth, the preserved volume of a joined system is the product of those of its parts, and it does not depend on the parameters. The first is (35.423) read as an assumption; the example (35.431) shows the need for the third.

The second law in the paper rests on one sentence of assumption. What Paul Hertz objected to that sentence in 1910, and what Einstein answered, is told in §35.9. A second derivation is in a paper signed in Bern fourteen months after this one, which also gives the constant $\kappa$ a number (§35.9).

## 35.9 Bern, March 1904. A number for κ, and a size of space

### Situation

The third paper on heat from Bern was signed “Bern, den 27. März 1904”, received by the *Annalen der Physik* two days later, and issued on 2 June. Its title is *Zur allgemeinen molekularen Theorie der Wärme* (On the general molecular theory of heat). It opens: “Im folgenden gebe ich einige Ergänzungen zu einer letztes Jahr von mir publizierten Abhandlung” (“In what follows I give some supplements to a paper published by me last year”), meaning the paper of January 1903.[^359-1] By a general molecular theory of heat it means a theory that rests essentially on the premises of §1 of that paper (§35.8).


<figure id="fig35-33" class="fig gallery">
<a href="img/einstein-habicht-solovine-1903.jpg"><img src="img/einstein-habicht-solovine-1903.jpg" alt="Einstein with Conrad Habicht and Maurice Solovine, about 1903. Studio photograph, Emil Vollenweider und Sohn, Bern." width="1500" height="984"></a>
<figcaption><strong>Fig. 35.33.</strong> Einstein with Conrad Habicht and Maurice Solovine, about 1903. Studio photograph, Emil Vollenweider und Sohn, Bern. <a href="https://commons.wikimedia.org/wiki/File:Einstein-with-habicht-and-solovine.jpg">Wikimedia Commons</a></figcaption>
</figure>
By the time the third paper was issued, the author's circle and household had changed. A chronology dates to the spring of 1903 the founding, with Maurice Solovine and Conrad Habicht, of the reading circle that the friends called the Olympia Academy, and to 14 May 1904 the birth in Bern of a son, Hans Albert.[^359-2] On 6 April 1904, between the dispatch of the paper and its issue, Einstein wrote to Marcel Grossmann, the fellow student who, with the help of Grossmann's father, had recommended Einstein for the post at the patent office (§35.7). As a historian of physics quotes the letter:

> “Es waltet eine merkwürdige Ähnlichkeit zwischen uns. … Du behandelst die Geometrie ohne das Parallelenaxiom, ich die atomistische Wärmelehre ohne die kinetische Hypothese.”

In this book's translation: “There is a curious likeness between us. … You treat geometry without the parallel axiom, I the atomistic theory of heat without the kinetic hypothesis.”[^359-3]

The paper announces four things: an expression for the entropy that is wholly analogous to the one Boltzmann found for ideal gases and Planck assumed in the theory of radiation; a simple derivation of the second law; an inquiry into the meaning of a universal constant $\kappa$; and an application to the radiation of black bodies, which is to tie $\kappa$ to the order of magnitude of the wavelengths “ohne Zuhilfenahme speziellerer Hypothesen” (without the help of more special hypotheses).[^359-1] The questions of this section are what each of the four results rests on, and what number for $\kappa$ comes out.

### Work

#### 1. The entropy of one energy

<figure id="fig35-34" class="fig gallery">
<a href="img/einstein-1904-p354.jpg"><img src="img/einstein-1904-p354.jpg" alt="Annalen der Physik (4) 14, page 354: the first page of the paper of 1904." width="932" height="1500"></a>
<figcaption><strong>Fig. 35.34.</strong> <em>Annalen der Physik</em> (4) 14, page 354: the first page of the paper of 1904. <a href="https://archive.org/details/sim_annalen-der-physik_1904_14_2/page/n149">Internet Archive</a></figcaption>
</figure>

For a system that can take up energy only as heat, the paper starts from the relation of January 1903 between temperature and energy,

$$h=\frac12\,\frac{\omega'(E)}{\omega(E)}=\frac1{4\kappa T},\tag{35.481}$$

where $\omega(E)\,\delta E$ is now the volume of the variables between the energies $E$ and $E+\delta E$ for the system itself, a definition that the paper calls somewhat different from the earlier one.[^359-4] In §35.8 the function $\omega$ belonged to a large bath. Here (35.481) assigns to a system of energy $E$ the temperature that it would have as a bath. Then

$$S=\int\frac{dE}{T}=2\kappa\log\omega(E),\tag{35.482}$$

with an arbitrary constant of integration left out.

**Proof.** By (35.481), $1/T=4\kappa h=2\kappa\,\omega'/\omega=\dfrac{d}{dE}\bigl(2\kappa\log\omega\bigr)$. $\square$

The paper says that the same expression holds for systems that undergo any slow changes, of both kinds of §35.8, and that the proof can be taken from §6 of the earlier paper; it omits the proof because it will make no use of the general statement.[^359-4]

Two comparisons show what (35.482) is. For an energy that is a sum of $n$ squares, $\omega(E)=a\,E^{n/2-1}$ with a constant $a$, and (35.482) gives

$$T=\frac{E}{\kappa\,(n-2)} .\tag{35.483}$$

This is the temperature that (35.361) gives for such a bath, and it is the third of the three pairs of (35.187), in which Gibbs takes $\log\omega$ for the entropy: with $\Theta=2\kappa T$ the quotient $d\varepsilon/d\phi=2\varepsilon/(n-2)$ is (35.483). The paper names no Gibbs. The second comparison is with the entropy of January 1903, (35.430), taken at the mean energy $\bar E=n/(4h)$. There $\int e^{-2hE}dp=a\,\Gamma(n/2)\,(2h)^{-n/2}$, and Stirling's formula (§28.1; for odd $n$ as in §35.3) gives

$$
\begin{aligned}
\frac{S_{1903}-S}{2\kappa}&=\frac12\log(\pi n)\\
&\quad-\log(2h)+O(1/n)
\end{aligned}\tag{35.484}
$$

(computed for this book; $S_{1903}$ is the earlier expression). The difference grows as the logarithm of $n$, while each entropy grows as $n$. So for a body of many molecules the difference is a part of order $(\log n)/n$ of either; for a few variables it is not small.

#### 2. The second derivation of the second law

A system in surroundings of constant temperature $T_0$, in thermal contact with them, takes the temperature $T_0$ and keeps it: this is what experience says, and the paper adds that by the molecular theory it does not hold strictly, only with an approximation that is very close for all systems open to direct investigation. After an infinitely long time in the surroundings, the probability that at an instant taken at random the energy lies between $E$ and $E+1$ is[^359-5]

$$
\begin{aligned}
W(E)&=C\,e^{-E/2\kappa T_0}\,\omega(E)\\
&=C\,e^{(S-E/T_0)/2\kappa},
\end{aligned}\tag{35.485}
$$

the second form by (35.482). The first form is the canonical law (35.181) for a system joined to a much larger one, written for the energy. The paper notes that $W$ is not zero for any $E$, has a maximum at one $E$, and for systems open to investigation is very small for each noticeably larger or smaller $E$. It calls such a system a heat reservoir. The maximum is where $dS/dE=1/T_0$, that is, where the reservoir's temperature is $T_0$. For $n$ squares it lies at $E=(n-2)\kappa T_0$, while the mean energy is $n\kappa T_0$.

Take now $l$ reservoirs, all in surroundings of temperature $T_0$. The paper multiplies their probabilities,

$$
\begin{aligned}
&\mathfrak W=W_1W_2\cdots W_l\\
&\quad =C_1C_2\cdots C_l\\
&\qquad\times\exp\frac{1}{2\kappa}\Bigl(\sum S-\frac{\sum E}{T_0}\Bigr).
\end{aligned} \tag{35.486}
$$

A machine then runs through a cycle while acting with the reservoirs, with no exchange of heat between the reservoirs and the surroundings or between the machine and the surroundings. Afterwards the energies and entropies are $E'$ and $S'$, and $\mathfrak W'$ is (35.486) with primes. Now the premise:

> “Nehmen wir nun an, daß nie unwahrscheinlichere Zustände auf wahrscheinlichere folgen, so ist: $\mathfrak W'\geqq\mathfrak W$.”

(“Let us now assume that less probable states never follow more probable ones; then $\mathfrak W'\ge\mathfrak W$”, this book's translation.)[^359-6] By the principle of energy the paper sets $\sum E=\sum E'$, and then (35.486) before and after gives at once

$$\sum S'\ge\sum S .\tag{35.487}$$

The temperature $T_0$ of the surroundings has dropped out. The premises are four: the law (35.485) for each reservoir; independent reservoirs, so that the probabilities multiply; the assumption just quoted; and $\sum E'=\sum E$, which says that the cycle leaves no work behind. The last makes (35.487) a statement about heat passing between the reservoirs, such as heat that cannot go from a colder to a hotter one and change nothing else. Work from one reservoir follows with one more step (this book's). The law (35.486) holds for each choice of the energies, so two reservoirs may have different temperatures at the start of the cycle. If a cycle turned heat $A$ from a reservoir at $T$ wholly into work, the work could be turned by friction into heat in a reservoir at $T_h>T$, and then $\sum S$ would have changed by $-A/T+A/T_h<0$ for small $A$.

The assumption has the form of the one of 1903, that more probable distributions follow improbable ones (§35.8). It speaks of the energies of a few reservoirs in place of the distribution of very many systems. It is not derived. The paper's own law (35.485) shows that it cannot hold without exception for a reservoir in contact with its surroundings: each energy has a probability above zero, so a reservoir found at the most probable energy is at some later time found at a less probable one. The cycle excludes that contact, but the same question arises for the reservoirs acting through the machine. A modern theorem says how rare a large fall is.

**Theorem.** Let a motion $U$ keep volume on a shell of finite volume, and let the shell be divided into $K$ parts $M_1,\dots,M_K$ of positive volume $|M_i|$. Let the state at the start be spread uniformly over the part $M_a$. Then for $0<\delta<1$, the probability that $U$ takes it into a part with $|M_i|\le\delta\,|M_a|$ is at most $K\delta$.

**Proof.** For a part with $|M_i|\le\delta\,|M_a|$, the probability of ending in $M_i$ obeys

$$
\begin{aligned}
\frac{|M_a\cap U^{-1}M_i|}{|M_a|}&\le\frac{|U^{-1}M_i|}{|M_a|}\\
&=\frac{|M_i|}{|M_a|}\le\delta .
\end{aligned}
$$

There are at most $K$ such parts. $\square$

To apply the theorem to the cycle, assume also that the change from before the cycle to after it is a map, which keeps volume, of the shell of fixed total energy of the reservoirs onto itself. The variables of the machine are left out by this assumption. Let the parts be specified by narrow intervals of the energies of the reservoirs. Then $\log|M_i|$ is $\sum S/2\kappa$ up to a constant and to small terms from the widths, and with $\delta=e^{-\Delta/2\kappa}$

$$\text{Prob}\Bigl(\sum S'\le\sum S-\Delta\Bigr)\le K\,e^{-\Delta/2\kappa}.\tag{35.488}$$

The theorem uses only that volume is kept and that the start is spread evenly over its part. It gives no direction in time, since the same holds for $U^{-1}$. An example shows its size. Take two reservoirs of $n=10^{20}$ squares each with equal energies, and let a fraction $10^{-8}$ of the energy of one pass to the other. Then $\Delta/2\kappa=-(n/2-1)\log(1-10^{-16})\approx5000$, and even with $K=10^{20}$ parts the probability bound is below $e^{-4900}$.

#### 3. What κ is

<figure id="fig35-35" class="fig gallery">
<a href="img/einstein-1904-p359.jpg"><img src="img/einstein-1904-p359.jpg" alt="Page 359: the number for κ from Meyer’s count." width="919" height="1500"></a>
<figcaption><strong>Fig. 35.35.</strong> Page 359: the number for κ from Meyer’s count. <a href="https://archive.org/details/sim_annalen-der-physik_1904_14_2/page/n154">Internet Archive</a></figcaption>
</figure>

The third part of the paper asks what $\kappa$ means in the kinetic theory of atoms, “auf folgendem, aus Boltzmanns Arbeiten über Gastheorie geläufigen Wege” (by the following way, familiar from Boltzmann's works on the theory of gases).[^359-7] A system touches one of far larger energy and temperature $T_0$, so its distribution is $dW=C\,e^{-E/2\kappa T_0}\,dp_1\cdots dp_n$. Let the variables be the rectangular coordinates and velocities of the atoms, taken as points, so that $E=\Phi(x_1,\dots,z_n)+\sum_\nu\frac{m_\nu}{2}(\xi_\nu^2+\eta_\nu^2+\zeta_\nu^2)$. In each region of the coordinates the factor with $\Phi$ cancels from the average, and each velocity component is Gaussian with variance $2\kappa T_0/m_\nu$. So the mean kinetic energy of an atom is

$$\bar L_\nu=\frac{m_\nu}{2}\cdot3\cdot\frac{2\kappa T_0}{m_\nu}=3\kappa T_0 ,\tag{35.489}$$

the same for every atom and every region. So $3\kappa$ is the mean kinetic energy of an atom divided by the absolute temperature. The print's computation has slips that do not reach the result: its last fraction lacks the factor $\tfrac12$ before $m_\nu\xi_\nu^2$ and lacks minus signs in the exponents, and it writes $4\kappa T_0$ under $\Phi$ where $2\kappa T_0$ is meant.[^359-7]

Then comes the number of molecules. For the quantity of an ideal gas that a chemist calls one molecule, with gram and centimeter as units, $pv=RT$ with $R=8{,}31\cdot10^7$. By the kinetic theory $pv=\tfrac23N\bar L$, where $N$ is the number of actual molecules in that quantity and $\bar L$ the mean kinetic energy of the motion of the center of gravity of one molecule, which the paper sets equal to (35.489). So[^359-8]

$$N\cdot2\kappa=R,\qquad\kappa=\frac{R}{2N}.\tag{35.490}$$

> “Setzt man mit O. E. Meyer $N=6{,}4\cdot10^{23}$, so erhält man $\kappa=6{,}5\cdot10^{-17}$.”

(“If one puts, with O. E. Meyer, $N=6.4\cdot10^{23}$, one obtains $\kappa=6.5\cdot10^{-17}$”, this book's translation.)[^359-8] In the units of the print, erg per degree, $8{,}31\cdot10^7/(2\cdot6{,}4\cdot10^{23})=6.49\cdot10^{-17}$. Meyer's book gives 640 trillion molecules of hydrogen in one milligram, a trillion being $10^{18}$, so that a gram-molecule, about 2 g of hydrogen, holds $1.29\cdot10^{24}$, twice the number used here; §34.8 gives the account.[^359-9] With $1.29\cdot10^{24}$ the paper's $\kappa$ would be $3.2\cdot10^{-17}$ (computed for this book). $2\kappa$ is the quantity that Chapter 34 writes $k$. The present value, later knowledge, gives $\kappa=6.90\cdot10^{-17}$, so the printed number is 6 percent below it.

#### 4. The spread of the energy

<figure id="fig35-36" class="fig gallery">
<a href="img/einstein-1904-p360.jpg"><img src="img/einstein-1904-p360.jpg" alt="Page 360: the spread of the energy." width="939" height="1500"></a>
<figcaption><strong>Fig. 35.36.</strong> Page 360: the spread of the energy. <a href="https://archive.org/details/sim_annalen-der-physik_1904_14_2/page/n155">Internet Archive</a></figcaption>
</figure>

The fourth part takes a system that touches one of far larger energy and temperature $T$. The probability that its energy lies between $E$ and $E+dE$ is $dW=C\,e^{-E/2\kappa T}\,\omega(E)\,dE$. The mean $\bar E$ then satisfies[^359-10]

$$\int_0^\infty(\bar E-E)\,e^{-E/2\kappa T}\,\omega(E)\,dE=0 .\tag{35.491}$$

Assume that the integrals converge for $T$ in an interval and may be differentiated under the integral. Differentiate with respect to $T$. The factor $\bar E$ and the exponential depend on $T$, and $\omega$ does not:

$$
\begin{aligned}
&\int_0^\infty\Bigl(2\kappa T^2\frac{d\bar E}{dT}+\bar E\,E-E^2\Bigr)\\
&\qquad\times e^{-E/2\kappa T}\,\omega(E)\,dE=0 .
\end{aligned}\tag{35.492}
$$

(The print has a bar over the last $E^2$, a slip.) The bracket has mean zero, so with $E=\bar E+\varepsilon$, where $\varepsilon$ is the energy fluctuation,

$$\overline{\varepsilon^2}=\overline{E^2}-\bar E^2=2\kappa T^2\,\frac{d\bar E}{dT}.\tag{35.493}$$

This is (35.121) with $\Theta=2\kappa T$: the left side is the mean square of the anomaly of the energy, and $\Theta^2\,\partial\bar\varepsilon/\partial\Theta=4\kappa^2T^2\cdot(1/2\kappa)\,d\bar E/dT$. Gibbs had printed the formula in 1902, as his (205) on p. 72 (§35.3). The paper names no Gibbs, and nothing read for this book says whether its author had seen the book by then; no statement of priority or of borrowing follows. The paper reads (35.493) in its own way:[^359-10]

> “Die Größe $\overline{\varepsilon^2}$ ist ein Maß für die thermische Stabilität des Systems; je größer $\overline{\varepsilon^2}$, desto kleiner diese Stabilität. Die absolute Konstante $\varkappa$ bestimmt also die thermische Stabilität der Systeme. Die zuletzt gefundene Beziehung ist darum interessant, weil in derselben keine Größe mehr vorkommt, welche an die der Theorie zugrunde liegenden Annahmen erinnert.”

In this book's translation: “The quantity $\overline{\varepsilon^2}$ is a measure of the thermal stability of the system; the larger $\overline{\varepsilon^2}$, the smaller this stability. The absolute constant $\kappa$ therefore fixes the thermal stability of systems. The relation last found is interesting because no quantity appears in it any longer that recalls the assumptions on which the theory rests.” The formula holds $\kappa$, the temperature, the mean energy and its change with temperature, and nothing of the variables, the equations of motion or the atoms. The paper adds that the higher means $\overline{\varepsilon^3}$, $\overline{\varepsilon^4}$ follow by repeated differentiation.

#### 5. A space full of radiation

<figure id="fig35-37" class="fig gallery">
<a href="img/einstein-1904-p361.jpg"><img src="img/einstein-1904-p361.jpg" alt="Page 361: the application to radiation." width="940" height="1500"></a>
<figcaption><strong>Fig. 35.37.</strong> Page 361: the application to radiation. <a href="https://archive.org/details/sim_annalen-der-physik_1904_14_2/page/n156">Internet Archive</a></figcaption>
</figure>

The relation (35.493) would fix $\kappa$ exactly if the mean square of the fluctuation of some system could be measured; this, the paper says, the knowledge of the time does not allow. It continues that experience lets one suppose a fluctuation “nur bei einer einzigen Art physikalischer Systeme” (in one single kind of physical system): empty space filled with thermal radiation.[^359-11] If such a space is very large compared with the wavelength at which the radiation has its maximum of energy, the fluctuation will evidently be small against the mean energy; if the space has the size of that wavelength, fluctuation and energy will be of one order of magnitude. The paper raises its own objection:

> “Es ist allerdings einzuwenden, daß wir nicht behaupten können, daß ein Strahlungsraum als ein System von der von uns vorausgesetzten Art zu betrachten sei, auch dann nicht, wenn die Anwendbarkeit der allgemeinen molekularen Theorie zugestanden wird. Vielleicht müßte man zum Beispiel die Grenzen des Raumes als mit den elektromagnetischen Zuständen desselben veränderlich annehmen. Diese Umstände kommen indessen hier, wo es sich nur um Größenordnungen handelt, nicht in Betracht.”

In this book's translation: “It is to be objected, however, that we cannot assert that a space of radiation is to be regarded as a system of the kind that we presuppose, even if the applicability of the general molecular theory is granted. Perhaps one would have to assume, for example, that the boundaries of the space vary with its electromagnetic states. These circumstances, however, do not matter here, where only orders of magnitude are in question.”[^359-11]

The argument then sets the two sides equal. This is an assumption about which size of space to look at, and not a result:

$$\overline{\varepsilon^2}=\bar E^2,\qquad\bar E=c\,v\,T^4,\tag{35.494}$$

where the second is the law of Stefan and Boltzmann for the volume $v$, the fourth power of (33.121). The paper takes $c=7{,}06\cdot10^{-15}$ erg per cm³ and degree⁴, without naming a source on the page. By (35.493), $\overline{\varepsilon^2}=2\kappa T^2\cdot4cvT^3=8\kappa cvT^5$, and setting this equal to $c^2v^2T^8$ gives $v=8\kappa/(cT^3)$, so

$$\sqrt[3]{v}=\frac{2\sqrt[3]{\kappa/c}}{T}=\frac{0{,}42}{T},\tag{35.495}$$

with $\sqrt[3]{v}$ in cm. With the printed $c$, the constant is 0.4192 for the printed $\kappa$ and 0.4190 for the recomputed $\kappa=6.49\times10^{-17}$. The paper then turns to experience for the wavelength $\lambda_m$ of the maximum:[^359-12]

$$\lambda_m=\frac{0{,}293}{T}.\tag{35.496}$$


<figure id="fig35-38" class="fig gallery">
<a href="img/einstein-1904-p362.jpg"><img src="img/einstein-1904-p362.jpg" alt="Page 362: the wavelength of the maximum, and the date, 27 March 1904." width="943" height="1500"></a>
<figcaption><strong>Fig. 35.38.</strong> Page 362: the wavelength of the maximum, and the date, 27 March 1904. <a href="https://archive.org/details/sim_annalen-der-physik_1904_14_2/page/n157">Internet Archive</a></figcaption>
</figure>
The paper cites nothing for this number. This book has not found its source; a paper by M. Thiesen of 1900 on constants of nature prints 0,293 and names no measurement for it, and the search behind this remark covered only part of the literature.[^359-13] The same page of Thiesen gives, from a measurement of Kurlbaum, the logarithm of the constant of the fourth-power law, from which the constant is $7.06\cdot10^{-15}$, the number that the paper takes for $c$. The paper names neither Thiesen nor Kurlbaum, and the agreement does not show where its author took the number. The ratio of the two constants is $0{,}42/0{,}293=1.43$. The paper concludes:

> “Man sieht, daß sowohl die Art der Abhängigkeit von der Temperatur als auch die Größenordnung von $\lambda_m$ mittels der allgemeinen molekularen Theorie der Wärme richtig bestimmt werden kann, und ich glaube, daß diese Übereinstimmung bei der großen Allgemeinheit unserer Voraussetzungen nicht dem Zufall zugeschrieben werden darf.”

(“One sees that both the kind of dependence on temperature and the order of magnitude of $\lambda_m$ can be determined correctly by means of the general molecular theory of heat, and I believe that, given the great generality of our assumptions, this agreement cannot be ascribed to chance.”)[^359-12]

The two parts of this agreement rest on different things. The dependence $1/T$ follows from the fourth power alone, whatever ratio is chosen.

**Theorem.** Let $\bar E=cvT^4$ and $\overline{\varepsilon^2}=q\,\bar E^2$ with any fixed $q>0$, and let (35.493) hold. Then

$$\sqrt[3]{v}=\frac{2\sqrt[3]{\kappa/(qc)}}{T}.\tag{35.497}$$

**Proof.** $8\kappa cvT^5=q\,c^2v^2T^8$ gives $v=8\kappa/(qcT^3)$. $\square$

The size of the space therefore varies as $1/T$ for $q=1$, for $q=0.1$ and for every other choice. The constant does depend on the choice: with $q=0.1$ it is 0.90 in place of the printed 0,42. So the agreement in magnitude is an agreement within a factor that the word “order” leaves open. The paper does not derive the displacement law $\lambda_mT=$ const of Chapter 33; it finds a length that varies as $1/T$ and identifies it in order of magnitude with $\lambda_m$. The fourth power is taken from the law of radiation, and the number for $\kappa$ from the kinetic theory of gases and Meyer's count. With the count of $1.29\cdot10^{24}$ the length would be $0.33/T$; with constants known later, $\kappa=6.90\cdot10^{-17}$ and $c=7.566\cdot10^{-15}$, it is $0.42/T$ (both computed for this book).


<figure id="fig35-39" class="fig drawn">
<a href="fig/size-of-space.svg"><img src="fig/size-of-space.svg" alt="Three parallel falling lines on logarithmic scales: the edge of the radiation space for q of 0.1 and of 1, and the printed wavelength of the maximum." width="600" height="600"></a>
<figcaption><strong>Fig. 35.39.</strong> Modern reconstruction. The edge of the space, $\sqrt[3]{v}$, and the printed $\lambda_m=0.293/T$. Each line varies as $1/T$; the constant depends on $q$. </figcaption>
</figure>
#### 6. Later: the comment of 1910

<figure id="fig35-40" class="fig gallery">
<a href="img/einstein-1911-p175.jpg"><img src="img/einstein-1911-p175.jpg" alt="Annalen der Physik (4) 34, page 175: the note of 1910, with the mention of P. Hertz." width="1008" height="1490"></a>
<figcaption><strong>Fig. 35.40.</strong> <em>Annalen der Physik</em> (4) 34, page 175: the note of 1910, with the mention of P. Hertz. <a href="https://archive.org/details/sim_annalen-der-physik_1911_34_1/page/n186">Internet Archive</a></figcaption>
</figure>

In 1910 Paul Hertz, then in Heidelberg, published in the *Annalen* a long treatment of the mechanical foundations of thermodynamics that went through Einstein's papers. Einstein's answer takes up two objections from it. One concerns the rule that two bodies keep one temperature when they are separated, argued in 1902 and 1903 by a slow separation (§35.7). Hertz wrote that what is brought forward there cannot count even as an argument for plausibility, because each division creates a new mechanism: “Und doch bedeutet jede Teilung die Schaffung eines neuen Mechanismus”. In a footnote he added that the two separated systems cannot count as one mechanism, since they contradict the condition that closes §1 of the paper of 1903, that there is no second integral (B1 of §35.8); so at the moment of complete separation two new mechanisms appear in place of the one.[^359-14] The other objection concerns the assumption of 1903 on p. 184:

> “Wenn man wie Einstein annimmt, daß wahrscheinlichere Verteilungen auf unwahrscheinlichere folgen, führt man damit eine besondere Annahme ein, die keinerlei Evidenz besitzt und durchaus des Beweises bedarf.”

(“If one assumes, as Einstein does, that more probable distributions follow less probable ones, one thereby introduces a special assumption that has no evidence whatever and by all means needs proof”, this book's translation.) Hertz added that Gibbs had given such a proof, which seemed to Hertz correct in spite of the objections raised against it (§35.5). A footnote on the same page says that a second derivation by Einstein uses the calculus of probability in the other sense, the one of Hertz's own text, and cites it as “III, p. 326”, as printed; the derivation is on pp. 355–357 of the paper of 1904.[^359-15]

Einstein's answer was signed “Zürich, Oktober 1910”, was received on 30 November and issued on 30 December 1910. It says that it gives the result of a talk with Hertz in which the two agreed completely. On the assumption of 1903:

> “Ich halte diese Kritik für vollkommen zutreffend. Meine Ableitung hatte mich schon damals nicht befriedigt, weshalb ich kurz darauf eine zweite Ableitung gab, die auch von Hrn. Hertz zitiert ist.”

(“I consider this criticism entirely apt. My derivation had not satisfied me even at the time, for which reason I gave shortly afterwards a second derivation, which Mr. Hertz also cites.”) On the separation it grants less: the objection rests on a misunderstanding caused by a formulation that was too brief and not careful enough, and the author does not take the point further, since others have made the subject clear.[^359-16] Then it closes:

> “Ich bemerke nur noch, daß der von Gibbs in seinem Buche eingeschlagene Weg, der darin besteht, daß man gleich von einer kanonischen Gesamtheit ausgeht, nach meiner Meinung, dem von mir eingeschlagenen vorzuziehen ist. Wenn mir das Gibbssche Buch damals bekannt gewesen wäre, hätte ich jene Arbeiten überhaupt nicht publiziert, sondern mich auf die Behandlung einiger weniger Punkte beschränkt.”

(“I only remark further that the way taken by Gibbs in his book, which consists in starting at once from a canonical ensemble, is in my opinion to be preferred to the one that I took. Had Gibbs's book been known to me at the time, I would not have published those papers at all, but would have confined myself to the treatment of a few points.”)[^359-17] The words “jene Arbeiten” are read here as the papers of 1902 and 1903, which are the ones that the answer names; it is a recollection written some years after them, and it does not say what is meant for the paper of 1904.

The second derivation that the answer speaks of is read here as that of §2 above, with the premise on p. 357. That premise is assumed, not derived. It differs from the one of 1903 in what it speaks of, the energies of a few reservoirs and not the distribution of very many systems. The answer does not discuss it.


<figure id="fig35-41" class="fig gallery">
<a href="img/einstein-1911-p176.jpg"><img src="img/einstein-1911-p176.jpg" alt="Page 176 of the note of 1910: the sentences on Gibbs’s book." width="952" height="1493"></a>
<figcaption><strong>Fig. 35.41.</strong> Page 176 of the note of 1910: the sentences on Gibbs’s book. <a href="https://archive.org/details/sim_annalen-der-physik_1911_34_1/page/n187">Internet Archive</a></figcaption>
</figure>
### Consequence

The paper of March 1904 has four results, and they rest on different things. The entropy $2\kappa\log\omega$ is the integral of $dE/T$ with $T$ defined by the bath. The second law comes from an assumption that improbable states never follow probable ones. The number $\kappa=6{,}5\cdot10^{-17}$ comes from the kinetic theory of gases and a count of molecules taken from Meyer, that is, from the theory that the paper of 1903 had asked whether it could do without. The size $0{,}42/T$ comes from the fluctuation formula, the fourth-power law, and the assumption that a space of radiation is a system of the kind presupposed and that at the wavelength of the maximum the fluctuation is as large as the energy.

The fluctuation formula, on the way to the fourth result, needs only the canonical distribution and nothing about the variables. It ties $\kappa$ to a quantity that belongs to one body at one temperature. The paper found one system to try it on and said that it could not be sure that the system was of the right kind.

That question on p. 361, whether a space filled with radiation may be treated as a system of this kind, is taken up in Chapter 36: §36.2 adds it as a premise and finds that every mode of the radiation then has the mean energy $kT$, so that the total energy has no finite value. Chapter 37 returns to $\kappa$ and to the number of molecules.

## Symbols used in individual sections

A letter can change its meaning from one section to another. Subscripts name a particular value of the quantity.

### §35.1

| Symbols | Meaning in this section |
|---|---|
| $q_i$, $p_i$, $n$ | Coordinates, momenta (action divided by the unit of $q_i$); number of degrees of freedom. In the example of polar coordinates, $m$ is the mass of a point and $r$, $\vartheta$ are its coordinates. |
| $z$, $dz$, $\Phi_t$, $G$ | Phase $(q,p)$; element of extension-in-phase (action$^n$); motion from time 0 to time $t$; region of phases. |
| $D$, $N$, $P$, $\eta$ | Density-in-phase; number of systems; $P=D/N$ (action$^{-n}$); $\eta=\log P$, a pure number that depends on the units by an added constant. |
| $\varepsilon_p$, $\varepsilon_q$, $\varepsilon$, $F_i$, $a_i$ | Kinetic, potential and total energy; force that belongs to $q_i$; external coordinates. |
| $X$, $m$, $M$, $A$, $J$ | Subsection 6: right side of the equations; number of variables; matrix of derivatives of the motion; matrix of derivatives of $X$ (1/time); determinant of $M$. |
| $Q_i$, $P_i$, $B$ | New coordinates and momenta; matrix of the derivatives $\partial Q_i/\partial q_j$. |
| $\gamma$ | Constant of friction (1/time). |
| $T$ | Subsection 6: end of the time interval; not a temperature. |
| $L$, $\chi$, $\psi$, $h$ | In the abstract of 1884, $L$ is a density in coordinates and velocities. In Boltzmann's paper, $\chi$ is the potential energy, $\psi$ the kinetic energy and $h$ a constant (1/energy); they are not the $\psi$ and $h$ of the table at the head of the chapter. |
| $t$, $s$, $i$, $k$, $f$, $v$, $r$, $x$, $y$ | Time and a time of integration; indices; a function of the energy in (35.11); velocity; radius of polar coordinates; in the abstract of 1884, $x$, $y$ and their rates are coordinates and velocities, and $y$ is also a variable of integration. |

### §35.2

| Symbols | Meaning in this section |
|---|---|
| $\varepsilon$, $\Theta$, $\psi$, $\eta$ | Energy of a system; modulus; constant of the canonical distribution (all energies); index of probability. |
| $a_i$, $A_i$, $\bar u$ | External coordinates; force on them, $-\partial\varepsilon/\partial a_i$; mean over the ensemble. |
| $k$, $c$, $r_0$, $R$, $r$ | Constants of the two forces of subsection 3 (energy times length; energy); radii (length). |
| $f_1$, $f_2$, $F$, $g_i$, $b$, $k$ | Densities as functions of the energy; $g_i=\log f_i$; $b$ a constant (1/energy); in the last example of subsection 4, $k$ an exponent. |
| $\omega_i$, $\Omega_i$, $A$ | Only in Gibbs's formula (98): moments of momentum, their constant divisors, a constant. |
| $Q$, $r$, $\Delta\eta$ | Subsection 5: another density; $r=Q/P$; $\Delta\eta=\log r$. |
| $\omega$ | Angular frequency of the oscillator (1/time); here not the $\omega$ of the table at the head of the chapter. |
| $\beta$, $Z$, $M(z)$, $\delta$, $C_\delta$ | $\beta=1/\Theta$; the integral of $e^{-\beta\varepsilon}$; a bounding function and constants of the proof. |
| $s$, $a$, $v$, $\nu$, $m$, $\bar p$ | Exponent of the soft wall; half width of the box; volume; number of particles; mass; mean pressure. |
| $\chi$, $h$, $K$, $S$, $T$, $k_{\rm B}$ | $\chi$ (potential energy) and $h$ are Boltzmann's letters; $K$ is Gibbs's factor, $T=K\Theta$; entropy; absolute temperature; $k_{\rm B}=1/K$ is a later letter. |
| $C$, $C_1$, $C_2$ | The system of two parts; constants of the theorem (35.64). |
| $B$, $G$, $I_1$, $I_2$, $x$, $y$ | The second part of a system; $\log F$; two intervals; arguments of $g_1$ and $g_2$ in the proof of the theorem. |

### §35.3

| Symbols | Meaning in this section |
|---|---|
| $\varepsilon_p$, $\varepsilon_q$, $\varepsilon_a$ | Kinetic and potential parts of the energy; least potential energy. |
| $B_{ij}$, $u_i$, $n$ | Matrix of the kinetic energy; transformed momenta; number of degrees of freedom or of squares. |
| $D$ | The operator $\Theta^2\,d/d\Theta$; not the density of §35.1. |
| $\delta$, $W$, $N$ | Distance from the mean; probability; number of atoms in one gram-molecule. |
| $V$, $\phi$, $p(\varepsilon)$, $k$, $x$ | Extension of phase below an energy; $\log dV/d\varepsilon$; density of the energy; $n/2$; the scaled deviation in (35.129). |
| $w_2$, $A$, $a$, $s$, $\nu$ | Probability of the second region; force on an external body, in the example the force that belongs to the half width $a$; half the width of the soft-walled box; exponent of the soft wall; number of particles. |
| $f$, $\gamma$ | Number of squared terms in a molecule; ratio of the specific heats. |
| $\kappa$, $T$, $\bar E$ | Einstein's letters of 1904, in the Consequence. |
| $Z$, $j$ | Integral of $e^{-\beta\varepsilon}$; a whole number with $k=j+\tfrac12$. |

### §35.4

| Symbols | Meaning in this section |
|---|---|
| $z_1$, $z_2$, $\varepsilon_1$, $\varepsilon_2$, $E$, $\delta$ | Phases and energies of two parts; energy of the whole; width of the shell. |
| $V$, $V_1$, $V_2$, $\omega$, $\omega_1$, $\omega_2$, $\phi$ | Extension of phase below an energy; $\omega=dV/d\varepsilon$; $\phi=\log\omega$. |
| $\beta$, $Z_1$, $k$, $b(x)$ | Slope of $\log\omega_2$ of the bath; normalizing integral of part 1; label of a sequence of baths; bounding function. |
| $m$, $n$, $u_i$, $t$, $\ell$ | Number of squares; number of degrees of freedom; variables whose squares are the energies; $t=x/\Theta$; an energy scale in the example of the oscillating bath. |
| $a_i$, $A_i$, $S_\sigma$, $\sigma$ | External coordinates; forces; a smooth step of width $\sigma$. |
| $A$, $g$ | In the proof of (35.181), $A$ is a set of phases of part 1; in $\langle g\rangle_x$, $g$ is a function of the phase. |
| $g$, $d\sigma$, $\psi$, $c(q)$ | In the quotation of 1884, $g$ counts coordinates, $\psi$ is the kinetic energy and $d\sigma$ an element of the coordinate space; $c(q)$ is the factor of a ball of momenta. |
| $K$, $\nu$, $c_v$ | Gibbs's factor to degrees; number of atoms; specific heat of the mass at constant volume. |
| $H$, $M$, $s$, $y$ | Energy as a function of the phase, in the proof of (35.185) and in the thin shell; a fixed number of squares; a number between 0 and $x$; an energy at which a volume is taken. |

### §35.5

| Symbols | Meaning in this section |
|---|---|
| $P$, $\bar P_j$, $C_j$, $\lvert C_j\rvert$ | Density of probability (fine); its mean over a cell (coarse); cell; extension of the cell. |
| $s$, $r$, $\theta$, $\omega$ | $s=r^2$ on the disk; radius; angle; angular velocity. |
| $g(u)$, $G(u)$, $a$, $b$ | Share of black among the angles of a cell; its integral less $u/4$; bounds of the angles. |
| $H$, $E$, $k$, $\varphi$, $T(E)$, $J$ | Energy function of the pendulum and its value; $k^2=(1+E)/2$; a variable of integration; period; action. |
| $u$, $h(u)$ | In the pendulum proof, $u=\omega$ and $h=dJ/du$; not the $h$ of the table at the head of the chapter. |
| $\mu_E$, $F(E)$, $DV$ | Invariant measure on the surface of energy $E$; average of the initial density on it; Gibbs's element of volume. |
| $E_1$, $E_2$, $\bar\eta_{12}$, $P_{12}$, $r$ | Two ensembles; mean index of the pair; density of pairs; in the proof of (35.247), a ratio of densities. |
| $\Theta_i$, $\bar\varepsilon_i$, $\bar W$ | Moduli; mean energies; mean work. |
| $t$, $x$, $y$, $f$, $v$, $\rho$ | Time; arguments of $x\log x$ and a point of an energy surface; a function in (35.245); variable of integration; the Ehrenfests' letter for the fine density. |

### §35.6

| Symbols | Meaning in this section |
|---|---|
| $\nu$, $\nu_i$, $h$ | Numbers of like particles; $h$ is the number of kinds, not Einstein's $h$. |
| $\eta$, $\eta_{\rm gen}$, $H$ | Index over specific phases; over generic phases; in (35.302) the index of the grand ensemble (Gibbs's capital eta). |
| $\Omega$, $\mu$, $\mu_i$ | Constant of the grand ensemble and coefficients of the numbers (energies). |
| $Z_\nu$, $\lambda$, $N$, $F$, $x$ | Integral over the specific phases of $\nu$ particles; $(2\pi m\Theta)^{3/2}$; number of systems; the series (35.303); $e^{\mu/\Theta}$. |
| $v$, $V$, $m$, $c$ | Volume of a chamber; $V=2v$; mass of a molecule; $c=\tfrac32\log(2\pi m\Theta)+\tfrac32$. |
| $c_\nu$, $I_j$ | $\binom{2\nu}{\nu}4^{-\nu}$; the integral of $\sin^jx$ from 0 to $\pi/2$. |
| $K$, $p$, $T$ | Gibbs's factor to degrees; pressure; absolute temperature. |
| $G$, $j$ | Region of generic phases; power of the sine. |

### §35.7

| Symbols | Meaning in this section |
|---|---|
| $q_i$, $p_i$ | Coordinates and momenta. The print of 1902 writes $p$ for the coordinates and $q$ for the momenta. |
| $E$, $\bar E$, $\delta E$, $\varepsilon$, $H$ | Energy of the whole; reference energy and width of the shell; energy of the small system; energy of the large one. |
| $\omega(x)$, $\chi(x)$, $h$, $\kappa$ | Volume of phase of the large system for each unit of energy; the bath integral; $\omega'/2\omega$; a universal constant. |
| $L$, $V$, $V_a$, $V_i$, $M(q)$, $c_n$ | Kinetic and potential energy; its external and internal parts; matrix of the momenta; a constant of volume. |
| $\psi$, $\varphi$, $A$, $A'$, $A''$ | A density; a second function that stays constant, and in subsection 6 a quadratic form; constants. |
| $z(y)$, $\Delta$, $\alpha$, $y$ | Volume between two values of a quadratic form; width; factor of a substitution; value of the form. |
| $a$, $u$, $\theta$, $a_1$, $a_2$ | $a=n/2-1$, and in subsection 10 also the external parameters; $u=\varepsilon/E$; a number between 0 and 1; half the numbers of squares of two baths. |
| $r_\nu$, $\alpha_\nu$, $n$ | Momentoids, their coefficients, their number. |
| $Q$, $\Pi_\nu$, $T$, $S$, $\beta$, $Z$, $N$ | Heat; forces of the second kind; absolute temperature; entropy (the print writes $\varepsilon$); $2h$; integral of $e^{-\beta H}$; number of systems. |
| $\Theta$, $K$, $k_B$ | Gibbs's modulus and factor, and the later constant, in the table of translation. |
| $g$, $G$, $t$, $U$ | A small region of phases; the region that the motion carries onto $g$; time; in later letters, the mean energy. |

### §35.8

| Symbols | Meaning in this section |
|---|---|
| $p_i$, $\varphi_i$, $n$, $s$ | Any variables of state (not momenta); their rates of change; their number; a variable of integration. In (35.431), $n$ is the number of pairs. |
| $E$, $E^*$, $H$, $\eta$ | Energy; reference energy of the shell; energy of the bath and of the small part. |
| $T$, $\tau$, $\Gamma$, $g$ | In subsection 1, $T$ is a time of observation and $\tau$ the time spent in the region $\Gamma$; $\tau$ is also the period of a closed orbit; $g$ is a small region. Elsewhere $T$ is the absolute temperature. |
| $D$, $m$, $\psi(E)$, $\pi_i$, $\Pi$ | Density of systems (the print writes $\varepsilon$); integral of the divergence over time; constant of integration; variables with preserved volume. |
| $h$, $\kappa$, $\omega$, $\chi$, $c$, $\beta$ | As in §35.7; $c$ is the constant of normalization. |
| $\lambda$, $\lambda_i$, $Q$, $S$ | Parameters that other systems set; heat; entropy. |
| $\mu$, $\xi$, $\eta$, $\zeta$ | Mass of a molecule and its velocity components; here $\eta$ is a velocity, as in the print. |
| $W$, $N$, $N_i$, $l$, $D_c$, $P$ | Probability of a distribution; numbers of systems; number of cells; mean of $D$ over a cell; $D/N$. |
| $\rho$, $\mathcal S(\rho)$, $U$ | Probability density; $-2\kappa\int\rho\log\rho$; a mean energy. |
| $i$, $k$, $t$, $x$, $y$, $Z$, $\delta$, $\sigma$, $w$, $dw$ | Indices and a number of variables; time; variables of the two examples; the integral of $e^{-\beta E}$; width of the shell ($\delta E^*$) and heat ($\delta Q$); a part of a system; in (35.436), a probability. |

### §35.9

| Symbols | Meaning in this section |
|---|---|
| $E$, $\bar E$, $\varepsilon$ | Energy of a system; its mean; here $\varepsilon=E-\bar E$, not Gibbs's $\varepsilon$. |
| $\omega(E)$, $S$, $T$, $T_0$, $T_h$ | Volume of the variables for each unit of energy of the system itself; entropy; temperatures. |
| $W$, $\mathfrak W$, $C$, $C_i$, $l$ | Probability densities in the energy; constants; number of reservoirs. |
| $K$, $M_i$, $U$, $\delta$, $\Delta$, $A$, $a$ | Number of parts and parts of a shell; a motion that keeps volume; numbers; heat; a constant. |
| $m_\nu$, $\xi_\nu$, $\eta_\nu$, $\zeta_\nu$, $\Phi$, $\bar L_\nu$ | Mass, velocity components, potential energy and mean kinetic energy of the atoms. |
| $p$, $v$, $R$, $N$ | Pressure and volume of a gas; gas constant; number of molecules in one gram-molecule. |
| $c$, $v$, $q$, $\lambda_m$ | Constant of the total radiation; volume of the space of radiation; the ratio $\overline{\varepsilon^2}/\bar E^2$; wavelength of the maximum. |
| $k$, $x$ | The letter of Chapter 34 for $2\kappa$; a coordinate of an atom. |

## Not found

- **Boltzmann, 1884.** The paper on ensembles is read in Crelle's journal. Its earlier printing in the Vienna *Sitzungsberichte* was not opened.
- **Gibbs.** The first printing of the abstract of 1884 and the German edition of the book of 1905 were not opened. No document read says whether Gibbs knew Boltzmann's paper of 1884.
- **Einstein and Gibbs.** No tie between them was found. The three papers of 1902 to 1904 do not name Gibbs.
- **The life before June 1902.** The posts at Winterthur and Schaffhausen, the thesis, the birth of the daughter and the move to Bern rest on secondary pages, and the later life of the daughter is not established. The letters to Besso of January 1903 and to Grossmann of 6 April 1904 are read at second hand.
- **The number 0,293.** The paper of 1904 names no source for it, and this book found none. The search covered part of the literature only.
- **The comment of 1910 and 1911.** Kroó's paper of 1911 and the cover of the single issue of the Ehrenfests' article were not seen. The place that P. Hertz cites as “III, p. 326” was not identified.
- **Meyer's count.** The paper of 1904 names no work and no page of O. E. Meyer.
- **Mixing.** No proof that the motion of a gas is mixing, or ergodic, is given in this chapter, and none was found in the sources of 1902 to 1904.

## Problems

Each problem states its data and assumptions. Where a problem takes a formula from a section, it says so. Numbers that are not from a section are set for the exercises; they are not measurements and are not claims about the past.

**Problem 35.1. Friction (§35.1).** A system has $n$ degrees of freedom, a kinetic energy $\varepsilon_p(q,p)$ that is twice continuously differentiable, and forces $F_i(q,t)$ that are continuously differentiable. Its equations are $\dot q_i=\partial\varepsilon_p/\partial p_i$ and $\dot p_i=-\partial\varepsilon_p/\partial q_i+F_i$. Its motions exist for the times used. Take (35.7) and (35.8) as known. (a) Show that these equations preserve extension-in-phase. (b) Add $-\gamma p_i$, with a constant $\gamma$, to each momentum equation. Find the determinant $J(t)$. What are $J$ and the factor of the density at $t=5$ for $n=3$ and $\gamma=0.2$ per unit of time?

**Problem 35.2. One oscillator (§35.2).** For an oscillator of mass 1 and angular frequency $\omega$ the energy is $\varepsilon=\tfrac12(p^2+\omega^2q^2)$. The ensemble is canonical with the modulus $\Theta$ (35.61). Find $\psi$, the mean energy and the mean index. Check that $d\bar\varepsilon=\Theta\,d(-\bar\eta)$ at fixed $\omega$. Give $\psi$ and $\bar\eta$ for $\Theta=\omega=1$, in units in which the unit of action is 1.

**Problem 35.3. How many squares? (§35.3).** The energy of a system is a sum of $n$ independent squares, and the ensemble is canonical. By (35.124), which applies to any $n$ independent squares, the energy has the mean $n\Theta/2$ and the mean square anomaly $n\Theta^2/2$. For which $n$ is the root of the mean square anomaly 1 percent of the mean? How many atoms of a monatomic gas, with three squares each, is this?

**Problem 35.4. Two temperatures of a shell (§35.4).** The energy is a sum of $m$ squares, $\varepsilon=u_1^2+\dots+u_m^2$. Let $V(y)$ be the extension of the region $\varepsilon<y$ in the space of the $u_i$, $\omega=dV/dy$ and $\phi=\log\omega$. Find $e^{-\phi}V$ and $dy/d\phi$. For which $m$ is the second positive and finite?

**Problem 35.5. A quarter of a circle (§35.5).** A circle has the total measure 1. A density is 4 on a quarter of it and 0 elsewhere. (a) Find the mean index, $\int P\log P$. (b) The density is spread evenly over the circle. Find the mean index and its change. (c) Instead, the density is turned rigidly by one eighth of the circle. The circle is cut into four equal cells, and the first cell is the quarter occupied at the start. Find the value of $\sum_j\lvert C_j\rvert\,\bar P_j\log\bar P_j$.

**Problem 35.6. The valve (§35.6).** Two chambers of equal volume each hold $\nu=10$ like point molecules of an ideal gas, at the same modulus, and the numbers are fixed while the valve is closed. By (35.307) and (35.308), find the change of $-\bar\eta$ on opening the valve in specific and in generic phases, and compare the second with the bounds (35.310).

**Problem 35.7. The temperature of a bath (§35.7).** The energy of a large system is a sum of $n$ squares of coordinates or momenta with positive weights, and $x$ is its total energy, with $n>2$. By (35.361), show that $\kappa T=x/(n-2)$. Compare this with the mean energy of one square when the large system alone has the energy $x$ and its shell is weighted uniformly.

**Problem 35.8. Preserved densities (§35.8).** A density $D$ that does not depend on the time is preserved if the number of systems in each region that moves with them stays the same, which gives (35.422) for a smooth density. (a) Find a preserved density for $dx/dt=y$, $dy/dt=-x$. (b) Show that $dx/dt=-x$ has no preserved density that is continuous, positive and finite at $x=0$.

**Problem 35.9. The size of the space (§35.9).** A space of volume $v$ has the mean energy $\bar E=cvT^4$, the fluctuation formula (35.493) holds, and the mean square fluctuation is $q\bar E^2$ with a fixed $q>0$. Show that the edge of the space is $2(\kappa/qc)^{1/3}/T$. Compute the constant for $q=1$ and $q=0.1$ with $\kappa=6.49\times10^{-17}$ erg per degree, the value recomputed from the printed data of 1904, and the printed $c=7.06\times10^{-15}$ erg per cm³ and degree⁴.

## Solutions

**Solution 35.1.** (a) The divergence is

$$
\begin{aligned}
\operatorname{div}X&=\sum_i\Bigl[\frac{\partial^2\varepsilon_p}{\partial q_i\,\partial p_i}-\frac{\partial^2\varepsilon_p}{\partial p_i\,\partial q_i}+\frac{\partial F_i}{\partial p_i}\Bigr]\\
&=0,
\end{aligned}
$$

since the mixed derivatives are equal and $F_i$ does not depend on the momenta. By (35.7), $\dot J=0$; with $J(0)=1$, $J=1$, so the extension of a region is preserved. (b) Each of the $n$ added terms contributes $-\gamma$ to the divergence, so $\operatorname{div}X=-n\gamma$, $\dot J=-n\gamma J$ and $J=e^{-n\gamma t}$. For $n=3$, $\gamma=0.2$ and $t=5$, $J=e^{-3}=0.0498$. By (35.8) the density at the moving phase grows by the factor $1/J=20.1$.

**Solution 35.2.** The integral of $e^{-\varepsilon/\Theta}$ is a product of two Gaussian integrals, $\sqrt{2\pi\Theta}$ for $p$ and $\sqrt{2\pi\Theta}/\omega$ for $q$. So $\psi=-\Theta\log(2\pi\Theta/\omega)$. Each of $p^2/2$ and $\omega^2q^2/2$ has the Gaussian mean $\Theta/2$, so $\bar\varepsilon=\Theta$, and $\bar\eta=(\psi-\bar\varepsilon)/\Theta=-\log(2\pi\Theta/\omega)-1$. At fixed $\omega$, $d(-\bar\eta)=d\Theta/\Theta$, so $\Theta\,d(-\bar\eta)=d\Theta=d\bar\varepsilon$. For $\Theta=\omega=1$, $\psi=-1.838$ and $\bar\eta=-2.838$.

**Solution 35.3.** The ratio of the mean square anomaly to the square of the mean is $2/n$. Set $\sqrt{2/n}=0.01$. Then $2/n=10^{-4}$ and $n=20{,}000$, which is about 6,667 atoms.

**Solution 35.4.** The region $\varepsilon<y$ is a ball of radius $\sqrt y$ in $m$ dimensions, so $V=Cy^{m/2}$ with $C=\pi^{m/2}/\Gamma(m/2+1)$. Then $\omega=(m/2)\,Cy^{m/2-1}$ and $e^{-\phi}V=V/\omega=2y/m$. Also $\phi=(m/2-1)\log y+\text{const}$, so $dy/d\phi=2y/(m-2)$. It is positive and finite for $m\ge3$, infinite for $m=2$ and negative for $m=1$.

**Solution 35.5.** (a) $\int P\log P=\tfrac14\cdot4\log4=\log4=1.386$. (b) Now $P=1$ everywhere and the mean index is 0; the change is $-\log4=-1.386$. (c) The quarter after the turn covers half of the first cell and half of the second. Both cell means are 2, and the value is $2\cdot\tfrac14\cdot2\log2=\log2=0.693$. It is below $\log4$ although nothing is mixed; a turn by one more eighth restores $\log4$.

**Solution 35.6.** In specific phases the change is $2\nu\log2=20\log2=13.863$. In generic phases subtract $\log\binom{20}{10}=\log184756=12.127$; the change is 1.736. The bounds $\tfrac12\log(10\pi)=1.724$ and $\tfrac12\log(10.5\pi)=1.748$ enclose it.

**Solution 35.7.** The volume of the region where a positive quadratic form in $n$ variables is less than $x$ is $Cx^{n/2}$ with a constant $C$. So $\omega=(n/2)\,Cx^{n/2-1}$ and $\omega'/\omega=(n-2)/2x$. Hence $h=\omega'/2\omega=(n-2)/4x$, and by (35.361), $\kappa T=1/4h=x/(n-2)$. The mean energy of one square is $x/n$; $x/(n-2)$ is larger by the factor $n/(n-2)$, which tends to 1 and is 1.002 for $n=1000$.

**Solution 35.8.** (a) The divergence of $(y,-x)$ is zero, so $D=\text{const}$ solves (35.422); so does each differentiable function of $x^2+y^2$, which the motion keeps. On one energy shell $D$ is constant. (b) The motion is $x(t)=x(0)\,e^{-t}$. The region of width $dx$ at $x$ comes to the width $e^{-t}dx$ at $xe^{-t}$, so a preserved density obeys $D(xe^{-t})\,e^{-t}=D(x)$ for all $x$ and $t\ge0$. Put $x=1$ and $y=e^{-t}$ in $(0,1]$: $D(y)=D(1)/y$. A finite value at 0 and continuity require that $D(1)/y$ stay bounded as $y\to0$, so $D(1)=0$ and $D=0$ on $x>0$, hence $D(0)=0$. So no continuous density is positive and finite at 0.

**Solution 35.9.** By (35.493), $\overline{\varepsilon^2}=2\kappa T^2\cdot4cvT^3=8\kappa cvT^5$. Set it equal to $qc^2v^2T^8$. Then $v=8\kappa/(qcT^3)$ and $\sqrt[3]{v}=2(\kappa/qc)^{1/3}/T$. Here $\kappa/c=9.19\times10^{-3}$, with the cube root 0.2095. For $q=1$ the edge is $0.419/T$ cm; for $q=0.1$ it is $0.419\cdot10^{1/3}/T=0.90/T$ cm.

[^350-1]: Type D. A. Einstein, “Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik”, [*Annalen der Physik* (4) 9](https://archive.org/details/sim_annalen-der-physik_1902_9_2), 1902, p. 417; signed “Bern, Juni 1902”, received 26 June, p. 433.
[^350-2]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich) (New York and London, 1902), preface, pp. viii–ix; month of publication on the copyright leaf of the New York issue.

[^351-1]: Type D. J. W. Gibbs, “On the fundamental formula of statistical mechanics, with applications to astronomy and thermodynamics”, *Proceedings of the American Association for the Advancement of Science* 33 (1884), pp. 57–58 (abstract). Read in the reprint in [*The Scientific Papers of J. Willard Gibbs*, vol. II](https://archive.org/details/scientificpapers02gibbuoft) (1906), p. 16; the printing of 1884 was not opened. The reading of $L$ as a conserved density is this book's.
[^351-2]: Type D. L. Boltzmann, “Ueber die Eigenschaften monocyklischer und anderer damit verwandter Systeme”, [*Journal für die reine und angewandte Mathematik* 98](https://archive.org/details/sim_journal-fuer-die-reine-und-angewandte-mathematik_1885_98), pp. 68–94: Monode, p. 75; the copies and the Holode, pp. 76–78 (the quotation, p. 77); Ergode, p. 79. A footnote on p. 68 states that the first three sections are a slightly changed reprint from the Vienna *Sitzungsberichte*, pp. 231–245. It prints the volume as 110; the collected edition (*Wissenschaftliche Abhandlungen* III, 1909, No. 73; read in the machine text of a scan) gives vol. 90, 1884, from which the year in the text is taken. The Vienna printing was not opened. The comparison of the Holode with the canonical distribution is this book's. That the book of 1902 does not cite the paper rests on its footnotes and preface passages that name Boltzmann. The paper of 1884 itself cites Gibbs's memoir on thermodynamics (*Transactions of the Connecticut Academy* III, 1875, p. 108), pp. 75–76.
[^351-3]: Type R. H. A. Bumstead, “Josiah Willard Gibbs”, in [*The Scientific Papers of J. Willard Gibbs*, vol. I](https://archive.org/details/bub_gb_-neYVEbAm4oC) (1906), p. xxv.
[^351-4]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich) (New York: Charles Scribner's Sons; London: Edward Arnold, 1902): title page, series leaf, copyright leaf (“Published, March, 1902”) and p. xii (“New Haven, December, 1901”). Page numbers in the notes below without a further title are of this book.
[^351-5]: Type D. Preface, pp. viii and x. The quotation is on p. viii.
[^351-6]: Type D. Preface, pp. viii–ix.
[^351-7]: Type D. Pp. 3 and 5; the quotation is on p. 5.
[^351-8]: Type D. Pp. 5 (with the footnote), 10 and 13.
[^351-9]: Type D. Pp. 3–5; Gibbs's (3), p. 4.
[^351-10]: Type D. The first quotation, p. 4; the second, p. 5. On external coordinates and the time, p. 9, footnote.
[^351-11]: Type D. Pp. 6–8, Gibbs's (13) to (19). The print writes $d$ for partial derivatives.
[^351-12]: Type D. P. 9, Gibbs's (21) and (22).
[^351-13]: Type D. Pp. 10–11. The remark on small regions and finite times is this book's.
[^351-14]: Type D. Pp. 13–15, Gibbs's (31) to (37). The two analytic points named at the end are this book's.
[^351-15]: Type D. Pp. 11–13, Gibbs's (24) to (30). The proof and the example of polar coordinates are this book's writing.
[^351-16]: Type D. Pp. 16–19, Gibbs's (38) to (47); the quotation is on p. 16. In (41) and (42) the print has a stray $d$ before $\dot q_1$.
[^351-17]: Type D. P. 6 for the name; p. 32, Gibbs's (88), the quotation and the footnote. The proofs and examples in the text are written in this book.
[^351-18]: Type D. P. viii, and the abstract of note 1.
[^351-19]: Type D. P. 32.

[^352-1]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich) (New York: Charles Scribner's Sons; London: Edward Arnold, 1902). The principle of conservation of density is in chapter I, p. 9.

[^352-2]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), preface, p. xi.

[^352-3]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), ch. IV, p. 32, eq. (88) and footnote. “Conservation systems” is so printed. The remark on the use of the word conservative is from p. 4.

[^352-4]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/33), p. 33, eq. (89). The two premises added after it are this book's.

[^352-5]: Type D. L. Boltzmann, “Ueber die Eigenschaften monocyklischer und anderer damit verwandter Systeme”, [*Journal für die reine und angewandte Mathematik* 98](https://archive.org/details/sim_journal-fuer-die-reine-und-angewandte-mathematik_1885_98), pp. 76–78: the density, p. 77. That the book of 1902 does not cite the paper rests on its footnotes and preface passages that name Boltzmann. The comparison is this book's. The year 1884 is that of the Vienna printing, as the note on this paper in §35.1 explains.

[^352-6]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/33), p. 33, eqs. (90)–(92).

[^352-7]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/33), pp. 33–34.

[^352-8]: Type D for the sentences, the excluded cases and the footnote: Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/35), p. 35. The quoted sentence has “the multiple integral in equation (92)” where the text here writes “the integral”. The integrals, the numbers and the bound $c/3$ are this book's.

[^352-9]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/35), pp. 35–37, eqs. (94)–(97).

[^352-10]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/37), p. 37, footnote.

[^352-11]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/37), pp. 37–42, eqs. (98)–(103); the quoted sentence is on p. 42.

[^352-12]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), ch. XI, pp. 130–131, theorems II and III. The statement of theorem III is given here in the words of this book.

[^352-13]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/130), pp. 130–131, eqs. (423)–(427). The modern form and the conditions in (35.67) are this book's.

[^352-14]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/42), pp. 42–44, eqs. (104)–(114). The quoted words are on p. 43.

[^352-15]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/185), p. 185, eq. (494).

[^352-16]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/44), p. 44, eqs. (114)–(116); p. 45, eq. (117).

[^352-17]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/183), pp. 183–184. The letter $k_{\rm B}$ is later and is not in the book.

[^352-18]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/45), p. 45; on Chapter XIV, preface, p. xii.

[^353-1]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich) (New York and London, 1902), preface, pp. xi–xii.

[^353-2]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), ch. VII, pp. 70–72, eqs. (195)–(198), (204), (205). The arrangement of the steps in (35.122) is this book's.

[^353-3]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/72), p. 72.

[^353-4]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), ch. V, p. 47, eq. (124); ch. VII, pp. 72–73, eqs. (207)–(209). The proof with the variables $u_i$ follows the sums of squares of pp. 50–53 in this book's words.

[^353-5]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), footnotes on pp. 54–55 and p. 72.

[^353-6]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/73), p. 73, eqs. (209)–(211) and the text below them.

[^353-7]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/77), pp. 77–78, eqs. (231) and the list after (232). The one-line reason is this book's.

[^353-8]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/76), p. 76, eq. (225). The numbers in (35.130) are computed here from the distribution of $n$ squares.

[^353-9]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/74), pp. 74–75. The quoted words are on p. 74.

[^353-10]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/75), p. 75 and footnote. The first letter of the quoted sentence is in small type here.

[^353-11]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/80), pp. 80–81, eqs. (241)–(245). The sentence on the forces begins on p. 81. Equation (35.133) is (242) with the print's $d$ written as $\partial$.

[^353-12]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), preface, pp. ix–x. Both quotations begin on p. ix; the second ends on p. x.

[^353-13]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/167), p. 167 and footnote.

[^353-14]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/184), p. 184.

[^353-15]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), preface, p. x.

[^353-16]: Type D. A. Einstein, “Zur allgemeinen molekularen Theorie der Wärme”, [*Annalen der Physik* (4) 14](https://archive.org/details/sim_annalen-der-physik_1904_14_2/page/360) (1904), pp. 354–362: the formula on p. 360; signed Bern, 27 March 1904, received 29 March, p. 362.

[^353-17]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), ch. VIII, pp. 87–88, and ch. IX, pp. 100–101, eqs. (317)–(321).

[^353-18]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich), ch. IX, pp. 104–106, eqs. (338)–(343); the words “law of errors” are on p. 105. The application to (35.128) and the proof of (35.129) are this book's.

[^353-19]: Type D. Gibbs, [*Elementary Principles*](https://archive.org/details/elementaryprinci00gibbrich/page/171), p. 171.

[^354-1]: Type D. J. Willard Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich/page/115) (New York: Scribner's; London: Arnold, 1902), p. 115. Pages without another title in these notes are pages of this book.

[^354-2]: Type D. Gibbs, preface, p. viii.

[^354-3]: Type D. Gibbs, p. 116.

[^354-4]: Type D. Gibbs, p. 115.

[^354-5]: Type D. L. Boltzmann, “Ueber die Eigenschaften monocyklischer und anderer damit verwandter Systeme”, [*Journal für die reine und angewandte Mathematik* 98](https://archive.org/details/sim_journal-fuer-die-reine-und-angewandte-mathematik_1885_98), pp. 78–79.

[^354-6]: Type D. Gibbs, pp. 179–182. The formula for $(\Delta\Theta)^2$ is on p. 181.

[^354-7]: Type D. Gibbs, p. 182 (the first quotation and the footnote on that page) and p. 183 (the theorem and its footnote).

[^354-8]: Type D. Gibbs, p. 128, equations (416)–(418). The print has “de” for $d\varepsilon$ in the numerator of (417).

[^354-9]: Type D. Gibbs, pp. 124–128.

[^354-10]: Type D. Gibbs, p. 111, equation (362). The bound by the integral at a larger modulus is used on pp. 110–111.

[^354-11]: Type D. Gibbs, pp. 167–178: equations (483), (485), (489).

[^354-12]: Type D. Gibbs, pp. 104–106. Page 106 prints $\bar\eta-\phi_0$ where the next sentence there shows that $\bar\eta+\phi_0$ is meant. The numbers in the text are this book's.

[^354-13]: Type D. Gibbs, pp. 178–179.

[^354-14]: Type D. Gibbs, pp. 121–123; the footnote is on p. 121; the reading as temperatures of parts is on pp. 170–171.

[^354-15]: Type D. Gibbs, pp. 171–172; the quotation is on p. 172.

[^354-16]: Type D. Gibbs, pp. 174–175, equation (488).

[^354-17]: Type D. Gibbs, p. 175. In the first of the three formulas of that page the print has $\varepsilon_1$ under $n_2-1$ where $\varepsilon_2$ is meant. The letters $n_1$, $n_2$, $n_3$ there count degrees of freedom.

[^354-18]: Type D. Gibbs, p. 169. The italics are the print's.

[^354-19]: Type D. Gibbs, p. 180.

[^354-20]: Type D. Boltzmann, [*Journal* 98](https://archive.org/details/sim_journal-fuer-die-reine-und-angewandte-mathematik_1885_98), p. 90, footnote. The same footnote adds conditions on how slowly and how evenly the external parameters change.

[^354-21]: Type D. Boltzmann, [*Journal* 98](https://archive.org/details/sim_journal-fuer-die-reine-und-angewandte-mathematik_1885_98), p. 79. The paper states that the full proof will follow in a later one (p. 81).

[^354-22]: Type D. Gibbs, pp. 118–119.

[^354-23]: Type D. Gibbs, pp. 183–185; the quotation is on p. 184, with equations (491) and (492); equation (493) is on p. 185.

[^355-1]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich) (New York: Charles Scribner's Sons; London: Edward Arnold, 1902). Page numbers in the notes below without a further title are of this book.
[^355-2]: Type D. P. 139.
[^355-3]: Type D. Pp. 139–140; the application to canonical and microcanonical ensembles, pp. 141–142.
[^355-4]: Type D. P. 143.
[^355-5]: Type D. P. 144.
[^355-6]: Type D. Pp. 144–145; the footnote on the liquid, p. 144.
[^355-7]: Type D. Pp. 145–146; the first quotation runs from p. 145 to p. 146, the second is on p. 146.
[^355-8]: Type D. Chapter XI, pp. 129–138, Theorems VII and IX.
[^355-9]: Type D. Pp. 146–147.
[^355-10]: Type D. P. 147.
[^355-11]: Type D. Pp. 148–150, the quotations on pp. 148 and 150; the footnote on p. 150 refers to Chapter XI, Theorem IX.
[^355-12]: Type D. Pp. 150–151.
[^355-13]: Type D. Pp. 158–160; the quotation, p. 159.
[^355-14]: Type D. Pp. 160–163; the quotations on p. 163.
[^355-15]: Type H. H. B. G. Casimir, article on Paul Ehrenfest in the *Biografisch Woordenboek van Nederland* (secondary).
[^355-16]: Type D. P. and T. Ehrenfest, “Begriffliche Grundlagen der statistischen Auffassung in der Mechanik”, *Encyklopädie der mathematischen Wissenschaften* IV 2 II, article 32, [scan](https://archive.org/details/p4encyklopdieder04akaduoft), pp. 60–62; the quotations on p. 60, on pp. 61–62, and on p. 62, footnote 186; the dates of closing, p. 90. The day of issue is from the list of parts and their dates at the front of the same scan (leaf n7); the cover of the single part was not seen.
[^355-17]: Type D. The same article, pp. 77–78. Kroó's paper is *Annalen der Physik* 34 (1911), p. 907; it was not opened for this book.
[^355-18]: Type D. P. Hertz, “Über die mechanischen Grundlagen der Thermodynamik”, *Annalen der Physik* (4) 33 (1910), [p. 552](https://archive.org/details/sim_annalen-der-physik_1910_33_13); dated Heidelberg, 24 May, received 25 May 1910.

[^356-1]: Type D. J. Willard Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich/page/187) (New York: Scribner's; London: Arnold, 1902), p. 187. Pages without another title in these notes are pages of this book.

[^356-2]: Type D. The value of $-\bar\eta$ for point molecules in a box is (35.74); the memoir of 1876 is treated in §27.7. That a statistical theory has to give the same is the requirement of Gibbs, pp. 206–207.

[^356-3]: Type D. Gibbs, pp. 187–188. The sentences before the quotation are this book's summary of the two pages.

[^356-4]: Type D. Gibbs, p. 188. The print writes the factorials in the old notation with a half box. The example of two molecules on a line is this book's.

[^356-5]: Type D. Gibbs, p. 189.

[^356-6]: Type D. Gibbs, p. 206. The words are the print's; the text here begins the quotation inside the sentence, which starts “For constant values of these numbers, therefore,”.

[^356-7]: Type D. Gibbs, pp. 189–190.

[^356-8]: Type D. Gibbs, p. 190, equation (498); equation (503) is on p. 191.

[^356-9]: Type D. Gibbs, pp. 192–193, equations (504)–(508); the condition is (507). The footnote on p. 193 is paraphrased.

[^356-10]: Type D. Gibbs, pp. 194–196, equations (509)–(515). The display (35.304) is this book's way of writing the difference of the two coefficients.

[^356-11]: Type D. Gibbs, pp. 196–197; the quoted words are on p. 197.

[^356-12]: Type D. Gibbs, p. 201, equations (536)–(540).

[^356-13]: Type D. Gibbs, pp. 202–203; the quoted words are on p. 203.

[^356-14]: Type D. Gibbs, pp. 206–207.

[^356-15]: Type D. Gibbs, p. 203, equations (545)–(548), and pp. 204–206.

[^356-16]: Type D. Gibbs, p. 206.

[^356-17]: Type R. H. A. Bumstead, “Josiah Willard Gibbs”, as reprinted in [*The Scientific Papers of J. Willard Gibbs*, vol. 1](https://archive.org/details/bub_gb_-neYVEbAm4oC) (1906), p. xiii, for the date and place of death; the page number is inferred from the next page, which is marked xiv.

[^356-18]: Type D. A. Einstein, [*Annalen der Physik* (4) 9](https://archive.org/details/sim_annalen-der-physik_1902_9_2), 1902, pp. 417–433, and [(4) 11](https://archive.org/details/sim_annalen-der-physik_1903_11_1), 1903, pp. 170–187. The dates of issue are on the title leaves of the two issues. That no sign was found is a statement about what this book read and searched.

[^357-1]: Type D. A. Einstein, “Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik”, [*Annalen der Physik* (4) 9](https://archive.org/details/sim_annalen-der-physik_1902_9_2), 1902, pp. 417–433; signed “Bern, Juni 1902” and “Eingegangen 26. Juni 1902” on p. 433; the date of issue, 18 September 1902, is on the title leaf of the issue.
[^357-2]: Type H. Questions and answers on Einstein at the [Swiss Institute of Intellectual Property](https://www.ige.ch/de/ueber-uns/die-geschichte-des-ige/einstein/faq) (first day and salary). The date of the Federal Council's decision is in the office's confirmation, which reached Einstein on 19 June 1902, as quoted in English on the page [Patent Office](https://einstein-website.de/en/patent-office/) of einstein-website.de, a private site (secondary).
[^357-3]: Type H, secondary. Date and place of birth from the register of the Polytechnic (note 357-5); the family's moves and the leaving of the school from the [chronology](https://einstein-website.de/en/timeline/) of einstein-website.de, a private site that draws on published biography.
[^357-4]: Type R. A. Einstein, “Erinnerungen – Souvenirs”, *Schweizerische Hochschulzeitung*, centenary number of the Polytechnic, 1955, pp. 145–146; read on page images of the ETH-Bibliothek, Zurich. The admission without an entrance examination on the strength of the Aarau certificate is in the register of the Polytechnic.
[^357-5]: Type D. Register (Matrikel) of the Polytechnic, entry for Einstein, ETH-Bibliothek, Zurich, read on page images.
[^357-6]: Type D. A. Hurwitz to the president of the Swiss school board, 27 July 1900, with the table of marks and the approval dated 28 July 1900, ETH-Bibliothek, Zurich, read on the page image.
[^357-7]: Type H, secondary. The website einstein-website.de, a private site: the [chronology](https://einstein-website.de/en/timeline/) for the posts, the thesis and the birth, and the page on [Einstein's residences in Bern](https://einstein-website.de/en/bern-residences/) for the arrival in February 1902 and the private lessons. None of these is taken from documents read for this book.
[^357-8]: Type R. Einstein, “Erinnerungen – Souvenirs” (note 357-4), pp. 147–148.
[^357-9]: Type D, read in another person's work (secondary): quoted by J. Renn, “Einstein's invention of Brownian motion”, *Annalen der Physik* (Leipzig) 14, Supplement, 2005, note 19, [as an offprint](https://www.physik.uni-augsburg.de/theo1/hanggi/History/Renn.pdf), from the *Collected Papers* of Einstein, vol. 1, Doc. 102.
[^357-10]: Type D. Einstein 1902 (note 357-1), p. 417.
[^357-11]: Type D. Einstein 1902, pp. 417–418.
[^357-12]: Type D. Einstein 1902, p. 418.
[^357-13]: Type D. Einstein 1902, pp. 418–419.
[^357-14]: Type D. Einstein 1902, p. 419.
[^357-15]: Type D. Einstein 1902, p. 420, footnote 1: “Vgl. L. Boltzmann, Gastheorie, II. Teil. § 32 u. § 37.” L. Boltzmann, [*Vorlesungen über Gastheorie*, II. Theil](https://archive.org/details/vorlesungenber02bolt) (Leipzig, 1898), §32, pp. 89–92 (the quotation on p. 92, read on the page image); §§36 and 37, pp. 105–110, read in the machine text of the scan.
[^357-16]: Type D. Einstein 1902, pp. 419–420.
[^357-17]: Type D. Einstein 1902, pp. 420–421.
[^357-18]: Type D. Einstein 1902, pp. 421–422.
[^357-19]: Type D. Einstein 1902, p. 423. The substitution is printed without a prime on the first new variable.
[^357-20]: Type D. Einstein 1902, pp. 425–427.
[^357-21]: Type D. Einstein 1902, p. 427, footnote 1: “Vgl. L. Boltzmann, Gastheorie, II. Teil, §§ 33, 34, 42.” Boltzmann, *Gastheorie* II (note 357-15), pp. 93–101 and 122–126; the equations of §34 on p. 100 and the sentence on the mean value on p. 125 read on the page image, the other places in the machine text of the scan.
[^357-22]: Type D. Einstein 1902, p. 427.
[^357-23]: Type D. Einstein 1902, p. 428.
[^357-24]: Type D. Einstein 1902, pp. 429–430. The printed lines on p. 430 have a prime in the wrong place or lack it; the forms in the text are the ones that follow from the preceding equations.
[^357-25]: Type D. Einstein 1902, pp. 430–432. The printed formulas on p. 431 have three slips: the set of differentials lacks $dq_1\cdots dq_n$, one index reads $n$ for $\nu$, and one $\delta(L)$ stands where $L$ is meant.
[^357-26]: Type D. Einstein 1902, p. 432.
[^357-27]: Type D. Einstein 1902, p. 433.
[^357-28]: Type D. Einstein 1902, p. 427.
[^357-29]: Type D. Einstein 1902, p. 433.
[^357-30]: Type H, secondary. The page [Patent Office](https://einstein-website.de/en/patent-office/) of einstein-website.de, a private site, which shows the advertisement in the Federal Gazette of 11 December 1901 and quotes the application of 18 December; neither original was read.

[^358-1]: Type D. A. Einstein, “Eine Theorie der Grundlagen der Thermodynamik”, [*Annalen der Physik* (4) 11](https://archive.org/details/sim_annalen-der-physik_1903_11_1), 1903, pp. 170–187; signed “Bern, Januar 1903” and “Eingegangen 26. Januar 1903” on p. 187; the date of issue, 16 April 1903, on the title leaf of the issue.
[^358-2]: Type H, secondary. [Chronology](https://einstein-website.de/en/timeline/) of the website einstein-website.de, a private site that cites A. Fölsing's biography and the Collected Papers.
[^358-3]: Type D, read in translation in another publication (secondary). Catalogue of Christie's for the sale of Einstein's letters to Besso, lot [“Einstein as a newly married man”](https://onlineonly.christies.com.cn/s/einstein-letters-friend-part-i/einstein-newly-married-man-1/42201), English quotation from the edition of P. Speziali; the German original was not read.
[^358-4]: Type D. A. Einstein, *Annalen der Physik* (4) 17, 1905, p. 921, signed “Bern, Juni 1905”. The year of birth, and the years 1904 to 1908 at the Patent Office, from the Bibliothèque nationale de France's authority record, secondary.
[^358-5]: Type D. Einstein 1903 (note 358-1), p. 170.
[^358-6]: Type D. Einstein 1903, pp. 170–187.
[^358-7]: Type D. Einstein 1903, p. 170.
[^358-8]: Type D. Einstein 1903, p. 171.
[^358-9]: Type D. Einstein 1903, pp. 171–172.
[^358-10]: Type D. Einstein 1903, p. 172.
[^358-11]: Type D. Einstein 1903, p. 173.
[^358-12]: Type D. Einstein 1903, p. 174.
[^358-13]: Type D. Einstein 1903, pp. 174–175.
[^358-14]: Type D. Einstein 1903, pp. 175–176.
[^358-15]: Type D. Einstein 1903, pp. 176–177.
[^358-16]: Type D. Einstein 1903, pp. 177–178.
[^358-17]: Type D. Einstein 1903, p. 178.
[^358-18]: Type D. Einstein 1903, pp. 178–179.
[^358-19]: Type D. Einstein 1903, pp. 181–182.
[^358-20]: Type D. Einstein 1903, p. 182.
[^358-21]: Type D. Einstein 1903, p. 182.
[^358-22]: Type D. Einstein 1903, pp. 183–184.
[^358-23]: Type D. Einstein 1903, p. 184.
[^358-24]: Type D. Einstein 1903, pp. 184–185.
[^358-25]: Type D. Einstein 1903, pp. 185–186.
[^358-26]: Type D. Einstein 1903, p. 187.
[^358-27]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich), 1902, pp. 158–160.

[^359-1]: Type D. A. Einstein, “Zur allgemeinen molekularen Theorie der Wärme”, [*Annalen der Physik* (4) 14](https://archive.org/details/sim_annalen-der-physik_1904_14_2), 1904, pp. 354–362; the opening and the list of results on p. 354, the signature and “Eingegangen 29. März 1904” on p. 362.
[^359-2]: Type H, secondary. [Chronology](https://einstein-website.de/en/timeline/) of the website einstein-website.de, a private site that cites A. Fölsing's biography and the Collected Papers.
[^359-3]: Type D, secondary: the letter to Grossmann of 6 April 1904 (*Collected Papers*, vol. 5, document 17) as quoted in [J. Renn's article](https://www.physik.uni-augsburg.de/theo1/hanggi/History/Renn.pdf), *Annalen der Physik* 14, supplement, 2005, note 31; the edition was not read.
[^359-4]: Type D. Einstein 1904 (note 359-1), pp. 354–355.
[^359-5]: Type D. Einstein 1904, pp. 355–356.
[^359-6]: Type D. Einstein 1904, pp. 356–357.
[^359-7]: Type D. Einstein 1904, pp. 357–358; a footnote there points to §42 of the second part of Boltzmann's lectures on gas theory, 1898.
[^359-8]: Type D. Einstein 1904, pp. 358–359. The print names no work or page of Meyer's.
[^359-9]: Type D. O. E. Meyer, [*The Kinetic Theory of Gases*](https://archive.org/details/kinetictheoryofg00meyeuoft), translated by R. E. Baynes, London, 1899, p. 335; see §34.8.
[^359-10]: Type D. Einstein 1904, pp. 359–360. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich), 1902, p. 72.
[^359-11]: Type D. Einstein 1904, pp. 360–361.
[^359-12]: Type D. Einstein 1904, pp. 361–362.
[^359-13]: Type D. M. Thiesen, “Ueber allgemeine Naturconstanten”, [*Verhandlungen der Deutschen Physikalischen Gesellschaft* 2](https://archive.org/details/verhandlungende01goog), 1900, p. 117.
[^359-14]: Type D. P. Hertz, “Über die mechanischen Grundlagen der Thermodynamik”, [*Annalen der Physik* (4) 33](https://archive.org/details/sim_annalen-der-physik_1910_33_12), 1910, pp. 247–248.
[^359-15]: Type D. Hertz 1910, second part, [p. 552](https://archive.org/details/sim_annalen-der-physik_1910_33_13); signed “Heidelberg, den 24. Mai”, received 25 May 1910.
[^359-16]: Type D for the print; type R for what it says of the years of the papers. A. Einstein, “Bemerkungen zu den P. Hertzschen Arbeiten”, [*Annalen der Physik* (4) 34](https://archive.org/details/sim_annalen-der-physik_1911_34_1), 1911, p. 175; the date of issue, 30 December 1910, from the cover of the number.
[^359-17]: Type D. Einstein 1911 (note 359-16), pp. 175–176.
