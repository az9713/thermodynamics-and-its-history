## J. Poincaré after the meeting (both IMG, read in full)

Heads:
- Note: H. Poincaré, "Sur la théorie des quanta", Comptes rendus 153, 1911, p. 1103-1108, "Séance du lundi 4 décembre 1911", No 23. First printing. https://archive.org/details/comptesrendusheb153acad (leaf = page + 10).
- Memoir: H. Poincaré, "Sur la théorie des quanta", Journal de physique théorique et appliquée (5e série) 2, p. 5-34; signature line on p. 17 and p. 33: "J. de Phys., 5e série, t. II. (Janvier 1912.)". First printing, EDP Sciences scan: https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1912jp.pdf (PDF page = printed page - 4). Record of a second copy, not opened: https://hal.science/jpa-00241783. Collected Works vol. 9, p. 626-653, is a later reprint (REC, not opened).

### Motive (memoir p. 5): a tie with Nernst, in person
"Bien des personnes l'ont pensé; lors du récent Congrès de Bruxelles, M. Nernst m'avait communiqué certaines suggestions; il pensait qu'on pourrait rendre compte des faits, en supposant que les masses [...] soient dépendantes à la fois des composantes de la vitesse et de celles de l'accélération. Ce sont ces suggestions de M. Nernst qui m'ont déterminé à entreprendre ce travail, et je dois dire tout de suite que j'ai été conduit à répondre négativement à la question posée par l'éminent physicien."
(translation by the agent: Many people have thought so. At the recent Brussels congress Mr. Nernst told me some suggestions. He thought one could account for the facts by supposing that masses depend on the components of both velocity and acceleration. These suggestions of Mr. Nernst made me undertake this work, and I must say at once that I was led to answer No to the question of the eminent physicist.)
Same page, on the quantum theory: if it holds, "ce serait là, sans aucun doute, la plus grande révolution et la plus profonde que la philosophie naturelle ait subie depuis Newton" (translation by the agent: the greatest and deepest revolution that natural philosophy has had since Newton).
The note of 4 December does not name Nernst or Brussels. Its motive, p. 1103: "J'ai donc cherché, si l'on ne pouvait pas rendre compte de la loi de Planck par d'autres hypothèses et je suis arrivé à un résultat négatif."

### What he proved
Symbols: x_i, X_i system dx_i/dt = X_i; W (note), w (memoir) invariant density, "dernier multiplicateur"; eta_k energies of n short-period resonators; xi_i energies of p long-period resonators ("atoms"); h total energy (NOT Planck's constant); X mean atom energy (= temperature in fit units); Y mean short-period resonator energy; phi_n(x) density of the sum of n values of eta; Phi(alpha) = integral of w(eta) e^{-alpha eta} d eta; epsilon quantum; k = p/n (memoir; in the note K and k, and K is also a constant factor).

Assumptions:
P1. The motion obeys differential equations with a single-valued invariant density W (note p. 1104; memoir p. 7: needed by the second law). Hamilton's equations give W = 1, which gives equipartition.
P2. Resonators exchange energy only through collisions with "atoms"; between collisions each is a harmonic oscillator; incommensurable frequencies (memoir p. 6-10).
P3. The collision law is unknown ("modifiées d'une façon qui déroute toutes les prévisions", p. 9); only the atoms keep ordinary mechanics, so the weight of an atom's energy is 1 (p. 10, justified in section 10: otherwise Maxwell's velocity law and momentum conservation fail, p. 32-33).
P4. Only the total energy is conserved; n and p are very large (p. 13, 19).
P5. For the finiteness theorem also: Wien's law and Planck's 1899/1900 relation u_nu = K nu^2 Y (memoir (18), p. 28).

Chain (memoir): (1)-(2) multiplier; (3)-(5) two resonators; p. 12-13 the density factorizes; (6)-(8) averages; section 4: the law X(Y) is independent of n and p exactly only when w = eta^m (proof by centre of gravity, p. 17-18); section 5: for large n, X = F(Y)/F'(Y) (14); section 6: quanta, count (gamma+n-1)!/(gamma!(n-1)!), Stirling, Planck's law (p. 21-23); section 7: (15) Phi(alpha); saddle point of Theta = Phi(alpha) e^{alpha omega} (beta-omega)^k gives (17): Phi'/Phi = -Y, X = 1/alpha.

THEOREM 1 (p. 27; note p. 1107), verbatim: "L'hypothèse des quanta est donc la seule qui conduise à la loi de Planck."
Argument: Y as a function of alpha fixes Phi'/Phi, so Phi up to a constant, so w.

THEOREM 2 (p. 29; note p. 1107-1108), verbatim: "Donc, quelle que soit la loi du rayonnement, si l'on suppose que le rayonnement total est fini, on sera conduit à une fonction w présentant des discontinuités analogues à celles que donne l'hypothèse des quanta."
(translation by the agent: So, whatever the radiation law, if the total radiation is finite, one is led to a function w with discontinuities like those of the quantum hypothesis.)
His own limit (p. 29-30): this assumes formula (18), and doubt is allowed, because Planck obtained it from classical electrodynamics, which his theory aims to replace.

### Modern form (agent's proof of the same statements)
Canonical ensemble: the law of one resonator is w(d eta) e^{-alpha eta}/Phi(alpha), alpha = 1/(kT), w a positive measure on [0, infinity). Mean energy Y(alpha) = -(d/d alpha) ln Phi.
Theorem 1: if Y is given for all alpha > 0, then ln Phi is fixed up to a constant. A Laplace transform fixes its measure. So w is unique up to a factor. For Y = eps/(e^{alpha eps} - 1): Phi = 1/(1 - e^{-alpha eps}) = sum e^{-n alpha eps}, so w = sum of unit point masses at n eps. QED.
Theorem 2: Wien: Phi depends on alpha and nu only through q = alpha h' nu, so Y = nu y(q) with y = -h' (ln phi)'(q) >= 0. Total radiation is proportional to integral nu^2 Y d nu, which is proportional to alpha^{-4} integral q^3 y(q) dq. If it is finite, then integral from 1 to infinity of y dq <= integral of q^3 y dq < infinity. So ln phi has a finite limit at infinity, and phi(infinity) > 0. But phi(infinity) = the w-mass of the point eta = 0. So w has an atom at 0: it is not a continuous density. QED. (h' is any constant.)
Gap to state in a chapter: theorem 2 proves a point mass at zero energy. It does not by itself prove that all the levels are discrete. Poincaré's words are "analogous discontinuities", not "the same levels".
Gap in Poincaré's derivation: the large-number step uses a saddle point with no error bound; P1 assumes without proof that time averages exist.

Printing notes (agent): memoir p. 29 prints u_lambda d lambda = (K'/X) dlog Phi / lambda^3; the next line and the algebra give X/K'. The note p. 1106 prints 1/(2 pi) in the inversion integral; the memoir (16 bis) has 1/(2 i pi). Neither changes a result.

### On Planck's second theory
Note p. 1108, verbatim: "Les règles précédentes, appliquées à cette loi, montrent que W est nul, sauf quand eta est un multiple impair de eps/2, auquel cas W est infinie. Ce n'est pas là l'hypothèse d'où était parti M. Planck. Cette seconde théorie est donc moins bien confirmée que la première par l'analyse qui précède." [eta, eps stand for the printed Greek letters]
Memoir p. 30, stronger: "Ce n'est pas là l'hypothèse d'où M. Planck était parti; si en effet, l'énergie d'un résonnateur devait toujours être un multiple impair de eps/2, il serait impossible que ce résonnateur absorbât de l'énergie d'une manière continue. Il serait curieux de rechercher comment deux raisonnements en apparence identiques ont pu conduire dans un cas à un résultat exact, dans un autre à un résultat inexact. J'observerai seulement que dans son raisonnement M. Planck ne fait pas intervenir les échanges d'énergie par choc, mais seulement par émission et absorption."
Agent's note: in Planck's model U is uniform inside each cell [n eps, (n+1) eps] with cell weight eta(1-eta)^n. That is not of the form w(eta) e^{-alpha eta} with a temperature-independent w. So Poincaré's test shows that the second theory is not an equilibrium of his class (which needs levels at (n+1/2) eps). It is not a proof of an algebra error in Planck.

### Use of work
Planck (hypothesis; 1899-1901 relation u = K nu^2 Y, Sitz. Ber. 1899 p. 461 and Physik. Zeitschrift cited p. 28), Wien (law), Boltzmann (theorems), Fourier, Nernst (question). The memoir promises a second article on the Doppler mechanism (p. 34). No such article was looked for.
