# Chapter 35 writing frame

## Chapter 35. Statistical mechanics

In 1902 two authors took up the challenge left open in Chapter 34. Each sought a mechanical foundation for the laws of heat.

In June 1902 the *Annalen der Physik*, a journal published in Leipzig, received a paper from Bern. Its author, Albert Einstein, opened with a gap in the theory of heat: “So gross die Errungenschaften der kinetischen Theorie der Wärme auf dem Gebiete der Gastheorie gewesen sind, so ist doch bis jetzt die Mechanik nicht im stande gewesen, eine hinreichende Grundlage für die allgemeine Wärmetheorie zu liefern”. In this book's translation: “Great as the achievements of the kinetic theory of heat have been in the field of gas theory, mechanics has not yet been able to supply a sufficient foundation for the general theory of heat”. The purpose of the paper was “diese Lücke auszufüllen”, to fill this gap.[^350-1] The same opening names the goal, to derive the laws of thermal equilibrium and the second law from the equations of mechanics and the calculus of probability alone, and says that the theories of Maxwell and Boltzmann had already come near to it.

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

### Notes of the chapter head

[^350-1]: Type D. A. Einstein, “Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik”, [*Annalen der Physik* (4) 9](https://archive.org/details/sim_annalen-der-physik_1902_9_2), 1902, p. 417; signed “Bern, Juni 1902”, received 26 June, p. 433.
[^350-2]: Type D. J. W. Gibbs, [*Elementary Principles in Statistical Mechanics*](https://archive.org/details/elementaryprinci00gibbrich) (New York and London, 1902), preface, pp. viii–ix; month of publication on the copyright leaf of the New York issue.

# Part 2. Writing and assembly instructions

The reader does not see this part.

| Section | Title | Equation range | Constraint and join |
|---|---|---|---|
| 35.1 | New Haven, 1884 to March 1902. The density that does not change | (35.1)–(35.60) | Goes back to 1884 in its first sentences. Ends with the choice of a distribution. |
| 35.2 | New Haven, 1902. The most simple case conceivable | (35.61)–(35.120) | Canonical law, postulated there. Ends with the spread. |
| 35.3 | New Haven, 1902. The spread, and six degrees against five | (35.121)–(35.180) | Formula before Einstein. Ends with one energy for all. |
| 35.4 | New Haven, 1902. One energy for all | (35.181)–(35.240) | Shell, bath, three pairs. Ends with the approach to rest. |
| 35.5 | New Haven, 1902. Coloring matter in a liquid | (35.241)–(35.300) | Two limits; later comment, labeled. Ends with two equal bodies. |
| 35.6 | New Haven, 1902. Molecules without names | (35.301)–(35.360) | Generic phases. Ends with the death of Gibbs and the two papers from Bern. |
| 35.7 | Bern, June 1902. Many systems, one energy | (35.361)–(35.420) | Goes back to 1879 for the life. Equilibrium only. Ends with the mechanics as a premise. |
| 35.8 | Bern, January 1903. Without mechanics | (35.421)–(35.480) | Second law with an assumption. Ends with the open assumption. |
| 35.9 | Bern, 27 March 1904. A constant that measures fluctuation | (35.481)–(35.540) | κ, spread, radiation; note of October 1910, labeled. Ends with the hand-over to Chapter 36. |

## Shared results with fixed tags

The section that owns the range states the result and prints it as its **first numbered display**, then proves it. The other sections cite the tag. There are no other fixed tags.

| Tag | Result | Premises |
|---|---|---|
| (35.1) | $\dfrac{d}{dt}D(\Phi_tz,t)=0,\qquad\displaystyle\int_{\Phi_tG}dz=\int_Gdz$ | equations of motion with zero divergence in $q,p$; for this it is sufficient that the forces depend on the coordinates and the time only; smooth motion that exists for the times used |
| (35.61) | $P=e^{(\psi-\varepsilon)/\Theta},\quad e^{-\psi/\Theta}=\displaystyle\int e^{-\varepsilon/\Theta}dz,\qquad d\bar\varepsilon=-\Theta\,d\bar\eta-\sum_i\bar A_i\,da_i$ | the integral is finite on an open interval of $\Theta$ and the $a_i$; differentiation under the integral. The first equation is a choice, not a theorem |
| (35.121) | $\langle(\varepsilon-\bar\varepsilon)^2\rangle=\Theta^2\,(\partial\bar\varepsilon/\partial\Theta)_a$ | (35.61); fixed external coordinates; finite second moment. No large number |
| (35.181) | $P_1(z_1)=\dfrac{\omega_2(E-\varepsilon_1)}{\omega(E)}\;\longrightarrow\;\dfrac{e^{-\beta\varepsilon_1}}{Z_1},\qquad\beta=\lim\dfrac{\omega_2'(E)}{\omega_2(E)}$ | exact part: uniform density on the shell of 1 and 2 together; no energy of interaction. Limit: the bath grows with $\beta$ fixed; $\omega_2(E-x)/\omega_2(E)\to e^{-\beta x}$ with an integrable bound |
| (35.241) | $\displaystyle\int P\log P\,dz=\text{const},\qquad\sum_j|C_j|\,\bar P_j\log\bar P_j\le\int P\log P\,dz$ | first: (35.1), finite integral. Second: cells $C_j$ of finite size that cover the space, $\bar P_j$ the mean over $C_j$. The second compares two quantities at one time; it says nothing about growth in time |
| (35.361) | $h=\dfrac{\omega'(E)}{2\omega(E)},\qquad dW\propto e^{-2h\varepsilon},\qquad\kappa T=\dfrac1{4h}$ | $\omega$ belongs to the large bath; premises of (35.181); that a system visits its shell uniformly is an added premise of the print; the scale of $T$ from the gas |

Cited from finished chapters, not numbered again: (18.544), (24.130), (24.133) to (24.139), (27.361) to (27.364), (28.421) to (28.428), (31.303), (31.308), (31.310), (33.121).

Rules for the assembly. Every section has its own numbered notes and begins with its opening evidence. Declare a local use of a symbol in the paragraph and in the final symbol table. The assembly fills the cross-references that a writer gave by section and content. The nine worked exercises are in `CH35-PLAN.md`, section 11. Chapter 34 is not written: when it is, compare the first paragraph of the head with its last paragraph, and add one sentence of join if the reader needs it.
