## Zermelo 1896 (first paper), read whole, IMG

### Head
- Title as printed: "13. Ueber einen Satz der Dynamik und die mechanische Wärmetheorie; von E. Zermelo."
- Annalen der Physik und Chemie (Wiedemann's series), vol. 57 (1896), pp. 485-494. First and last page seen on the image.
- Dateline, p. 494: "Berlin, im December 1895." Reading date: none printed. Date of issue: not read on a page.
- Scan: https://archive.org/details/sim_annalen-der-physik_1896_57_3 ; printed page p = leaf p - 397 (p. 485 = leaf 88, tested on the image).

### Symbols (Zermelo's)
| symbol | meaning in the words of the paper | first page |
|---|---|---|
| N | number of material points | 486 |
| n = 6N | number of state variables | 486 |
| x_1 ... x_n | 3N coordinates and 3N velocity components | 486 |
| X_mu | right sides of the equations of motion; forces single-valued continuous functions of the coordinates | 486 |
| xi | values of x at t = t_0 (initial state P_0) | 486 |
| phi_mu | solution x = phi(t - t_0, xi), for positive and negative t | 486 |
| g_0 | region of initial states F(xi) < 0 | 487 |
| gamma | "Ausdehnung" (volume) of a region, the integral of dx_1...dx_n | 487 |
| g_t, G_0, Gamma | phase of g_0 after time t; union of all later phases ("Zukunft"); its extension | 487 |
| S | any single-valued continuous function of the state (the entropy candidate) | 489 |

### Page map
- p. 485: states the aim. Poincaré's theorem (chapter 2 of the prize essay) shows that the current ideas of heat motion need "einer wesentlichen Abänderung" to agree with the law of entropy increase. Theorem in Zermelo's words: "dass in einem System von materiellen Punkten unter Einwirkung von Kräften, die allein von der Lage im Raume abhängen, im allgemeinen ein einmal angenommener durch Configuration und Geschwindigkeiten charakterisirter Bewegungszustand im Laufe der Zeit, wenn auch nicht genau, so doch mit beliebiger Annäherung noch einmal, ja beliebig oft wiederkehren muss, vorausgesetzt, dass die Coordinaten, sowie die Geschwindigkeiten nicht ins Unendliche wachsen." Footnote cites Acta Mathematica 13, pp. 1-270, theorem pp. 67-72.
- p. 486: equations (1) dx_mu/dt = X_mu; (2) sum of dX_mu/dx_mu = 0 (no X_mu contains x_mu); (3) x_mu = phi_mu(t - t_0, xi). Footnote 1 also cites Poincaré, Compt. rend. 108, pp. 550-552 (1889), and "Vorles. über Thermodynamik", pp. 294-296.
- p. 487: region g_0; Liouville's theorem, eq. (4) d gamma = d gamma_0 (cites Jacobi, Dynamik p. 93; Kirchhoff, Theorie der Wärme pp. 142-144).
- pp. 487-488: hypothesis: the x stay inside fixed finite limits for all initial states of g_0. Then G_0 has finite extension Gamma >= gamma.
- p. 488: proof. G_t contains all later phases, so Gamma can only decrease; by (4) it is constant. The states that leave fill no region of finite extension. Therefore g_0 is, up to singular states, inside G_tau for any tau: states of g_0 return to g_0 after tau. They are in every small part of g_0, and with each returning state its neighbourhood returns, so they fill g_0 up to singular states of total extension 0.
- p. 489: consequence: no single-valued continuous S(x) can increase for all initial states of any region. Two proofs: (a) through recurrence; (b) directly, the integral of S over G cannot change. Fluid picture for n = 3: stationary incompressible flow in a closed vessel.
- p. 490: conclusion in italics: "In einem System beliebig vieler materieller Punkte, deren Beschleunigungen nur von ihrer Lage im Raum abhängen, gibt es keine „irreversiblen" Vorgänge für alle Anfangszustände, die ein noch so kleines Gebiet von endlicher Ausdehnung erfüllen, falls sowohl die Coordinaten als die Geschwindigkeiten der Punkte endliche Grenzen niemals überschreiten." Extends to Hamiltonian systems. The image prints dp/dt = +dH/dq and dq/dt = -dH/dp, the signs exchanged against the usual convention. The divergence is zero in both cases.
- p. 491: the mechanical theory makes all nature such a system. Elastic walls that pass no heat and the energy principle exclude escape to infinity.
- p. 492: initial states with permanent change exist, but far more initial states repeat periodically. To keep the second law one must assume that nature realises only the rarer ones. "So unwiderleglich eine solche Annahme auch wäre, so wenig entspräche sie unserem Causalitätsbedürfniss und jedenfalls dem Geiste der mechanischen Naturbetrachtung selbst"; such an assumption would be alone in physics.
- pp. 492-493: the reversal objection is old; the Nature discussion of winter 1894-95 was "angeregt durch eine Aeusserung Culverwell's" and did not, in Zermelo's view, reach a satisfactory solution. Only Poincaré's theorem closes the two ways out.
- p. 493: conclusion: give either the Carnot-Clausius principle or the mechanical view an essentially different form.
- p. 494: without restriction of the initial states, neither the second law nor the Maxwell-Boltzmann distribution as final state can be derived. Detailed examination of Boltzmann's and Lorentz's derivations is left aside for the present.

### Own check of the proof

Label: exact theorem (forces from position only, bounded coordinates and velocities for the whole region), up to sets of measure 0; gaps as listed.
- Sound: the volume argument. mu(G_tau) = mu(G_0) and G_tau is inside G_0, so mu(G_0 minus G_tau) = 0; hence the states of g_0 that are not in G_tau have measure 0.
- Gap 1: "no region of finite extension" is not the same as measure 0. A set can contain no region and still have positive measure. Measure theory that closes this is Lebesgue's later theory (from memory, not checked).
- Gap 2: the step "the returning states are everywhere dense and open, hence they fill g_0" does not follow from density alone: an open dense set need not have full measure. The volume statement above is what carries the result.
- Gap 3: "return infinitely often" needs a countable union of the exceptional sets (one for each tau); the paper does not state countable additivity.
- Hypothesis used: forces depend on position only; bounded coordinates and velocities for every state of the region; volume conservation. No assumption on collisions, no probability model, no time estimate.
