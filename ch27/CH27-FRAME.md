# Part 1. Chapter head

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

### Notes of the chapter head

[^270-1]: Type R/H. H. A. Bumstead, biographical sketch in Gibbs, *The Scientific Papers*, vol. I (1906), [p. xiv](https://archive.org/download/bub_gb_-neYVEbAm4oC/bub_gb_-neYVEbAm4oC.pdf#page=16), and the [Yale finding aid for Gibbs’s papers](https://ead-pdfs.library.yale.edu/584.pdf#page=4). The life and correspondence evidence is given with the particular episodes.

[^270-2]: Type D. Gibbs, *Transactions of the Connecticut Academy* II (1873), [pp. 382–386](https://archive.org/download/transactionsconn02conn/transactionsconn02conn.pdf#page=408), and III, [p. 108](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=128), [pp. 141–143](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=161), [pp. 152–153](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=172). Original page images. The results in the table use this book’s notation and are proved in the episodes indicated.

# Part 2. Reserved equation and note ranges

Use consecutive tags inside each episode’s range. Equation references to the historical texts keep the source's printed numbers inside its quotation or source discussion. Use note identifiers `[^27e-n]`, with episode number `e` and local index `n`, and `[^270-n]` for the head.

| Episode | Equations | First results to reserve |
|---|---|---|
| 27.1 | (27.1)–(27.60) | Energy differential, Carnot area and reciprocal derivatives. |
| 27.2 | (27.61)–(27.120) | Contact plane, exchange variations, curvature and scaled worked example. |
| 27.3 | (27.121)–(27.180) | Convex combinations of three contacts, changed plotting orientation, loss of independent coordinates at a coexistence facet. |
| 27.4 | (27.181)–(27.240) | Matched entropy and energy comparisons, allowed pair variations, blocked or one-sided exchange, first- and second-order tests. |
| 27.5 | (27.241)–(27.300) | Euler equation, Legendre variables, Gibbs–Duhem and both Massieu forms. |
| 27.6 | (27.301)–(27.360) | Phase-rule rank, an independent derivation, singular case and changed coordinates. |
| 27.7 | (27.361)–(27.420) | Equation (278) subtraction, counts, ideal mixing, identical gas and worked examples. |
| 27.8 | (27.421)–(27.480) | Electrical-work form, Helmholtz's heat term, signed cell data, rounding and interpretation. |

# Part 3. Locked joins

| From | To | Question carried forward |
|---|---|---|
| 26.8 | 27.1 | Can the equality of temperature and pressure at contact be read directly from a surface of state variables? |
| 27.1 | 27.2 | Heat and pressure are slopes. Under what condition can the same plane touch at two distinct points? |
| 27.2 | 27.3 | How can a reader inspect the double or triple contact on a physical model, and is the arrangement the same in the drawing and casts? |
| 27.3 | 27.4 | The model limits the transferable material to one substance. What changes if the phases can trade components? |
| 27.4 | 27.5 | The exchange tests identify potentials. Express the condition in variables that are shared by all the phases. |
| 27.5 | 27.6 | Each phase gives an equation in shared intensives. When does one equation remove one degree of freedom? |
| 27.6 | 27.7 | With the variables counted, compare equilibrium before and after the constraint separating two gases is released. |
| 27.7 | 27.8 | A change of constraint gives a change in available work. How can a reversible electrical measurement reveal that difference? |
| 27.8 | 28.1 | The equilibrium criterion orders allowable changes. Can reversible mechanical motion account for the direction? |
