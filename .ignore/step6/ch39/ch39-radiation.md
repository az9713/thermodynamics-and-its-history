STATUS: COMPLETE

# Chapter 39, task radiation: Radiation at Brussels and Planck's second theory (E:Planck:R10)

## 1. Summary for the main agent

**Arguments**
- Lorentz, p. 12-48: Hamilton's equations, Liouville and the canonical ensemble give the Rayleigh-Jeans law; a cut-off wavelength is assumed. Jeans's slow approach to equilibrium is rejected with a silver plate. A free-electron calculation follows. (Part A.)
- Rayleigh letter to Nernst, p. 49-52: Rayleigh does not like Planck's solution; Nernst answers. (Part B, letter copied whole.)
- Warburg, p. 78-86: the tests of Planck's law are not contrary to it, and do not fully verify it (c2 = 14200 to 14600). (Part C.)
- Rubens, p. 87-92: long waves fit Planck within the errors; this supports quanta less than it appears, because the law tends to Rayleigh-Jeans there. (Part D.)
- Planck, report p. 93-132: first theory contradicts itself; absorption continuous, emission in quanta; U = h nu/2 + h nu/(e^x - 1). Discussion. (Parts E, F.)
- Planck, February 1911 (p. 138-148), July 1911 (p. 723-731), January 1912 (p. 642-656): three derivations. (Parts G, H, I.)
- Poincaré, 4 December 1911 (p. 1103-1108) and January 1912 (p. 5-34): the quantum hypothesis is necessary. (Part J.)

**Flags**
1. E:Planck:R10 is confirmed on the images (was "recollection").
2. The Brussels report does NOT derive the formula for U. It states it. Take the derivation from February 1911, July 1911 or January 1912.
3. "The second theory" has three emission laws. February: one quantum, rate proportional to n. July: all the energy, only when U = n eps, probability eta. January 1912: July's law plus (1 - eta)/eta = pJ. The July paper does not give the radiation law.
4. h nu/2 does not appear in the specific heat (Planck says so). January 1912 gives it inertial and ponderable mass and makes it the source of radioactivity. Do not merge it with the modern zero-point energy.
5. Chapter entry: Poincaré's proof is first in Comptes rendus of 4 December 1911, not only 1912. The memoir says Nernst's suggestions at Brussels caused the work (p. 5): a tie with a printed motive.
6. State Poincaré's theorem exactly. Finite total radiation forces an atom of probability at zero energy; alone it does not prove that all levels are discrete (counterexample of the integration, 2026-12-22, code/ch39/plan_numbers.py: a point weight at zero energy and beside it the continuous density e^4/(1 + e^4), e = energy/(h nu): the total is finite, and equal shares hold at small nu/T). It uses Planck's u = K nu^2 Y and Wien's scaling of the weight. The uniqueness step is the theorem (36.309), (36.310) of Chapter 36; do not prove it again.
7. Poincaré judges the second theory "moins bien confirmée" (note) and its result "inexact" (memoir p. 30).
8. Lorentz eq. (39): the coefficient is 5 times too large, so (45) is 0.063 kT, not 0.315 kT. Second check done on 2026-12-22 (part A, "Second check"). Do not derive (39)-(45) as correct.
9. Step-5 quotes (p. 115 and p. 129) are correct word for word.
10. No speaker in the discussion of Planck's report says that the second theory is confirmed (my reading of p. 115-132).
11. Misprints: Rubens table heading "36 µ" (read 31,6); Warburg exponent "4,9551" (probably 4,9651); Poincaré memoir p. 29 "K'/X" (read X/K').

**Visitor ties (both sides quoted):** Einstein - Planck (p. 115), Nernst - Planck (p. 129), and others in part K.

**Not done:** the German edition (1914) was not opened. Jeans's report belongs to task matter. No outside review: the advisor tool was rate-limited.

## 2. Heads, symbols, page maps, chains
Each part below holds the head, the symbols and the chain of its papers. Page maps of the 1911-1912 papers are in part L.

## A. Lorentz, report and discussion (p. 12-48, leaves 28-64), all read IMG

Head. H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie", in P. Langevin and M. de Broglie (eds.), La théorie du rayonnement et les quanta (Paris, Gauthier-Villars, 1912), report p. 12-39, discussion p. 40-48. Scan https://archive.org/details/lathoriedurayo00inst , leaf = page + 16. The report prints no date. Footnote p. 20: Lorentz uses their own rational units. First printing in this volume. Who translated it: not stated on the pages read.

### What the report adds against the lecture of 1908 (ch36/ep367.md)
Same: box with reflecting walls, coordinates of three kinds, canonical ensemble, Liouville, cut-off lambda_0, electric energy per field coordinate (1/2)kT, Rayleigh's formula. New: (i) Planck's notation k, Theta = kT (p. 14, 26); (ii) the Lagrangian with the coupling term and the coefficient for a spherical electron, eq. (16)-(19); (iii) mean kinetic energy of a free electron in the ensemble, eq. (24)-(28), with the collapse m' = 0 as lambda_0 -> 0; (iv) van der Waals junior's objection (electrons without material mass), eq. (29)-(32); (v) Jeans's slow approach rejected with the silver plate (p. 32); (vi) dimensional argument h (=) e^2/c (p. 33); (vii) light quanta cannot stay concentrated (p. 34-35); (viii) a free electron in black radiation by the Einstein-Hopf method, eq. (36)-(45). The lecture's example of the 1/x^3 force is not in the report; Lorentz mentions it only in the discussion (p. 40).

### Symbols (as printed)
F(lambda,T) dlambda (script F): radiation energy per volume in (lambda, lambda+dlambda), p. 13. phi(lambda T): p. 13. T: temperature. k: Planck's constant, 3kT/2 per molecule (p. 14). f, g, h: edges of the box (p. 15, 23) -- h ALSO means Planck's constant from p. 33: a double use. script E: total energy; Theta: modulus; C: constant of the ensemble; dtau: element of (q,p) space (p. 19). D, H, C, rho, c, v (p. 20). script L: magnetic (and kinetic) energy; script U (printed like a round U): electric (and potential) energy (p. 21). q1 uncharged particles, q2 electrons, q3, q3' field (p. 22-23). u, v, w: positive integers (v ALSO velocity: double use). alpha, beta, gamma, primed: direction cosines (p. 23). e: charge; R: radius of the electron (p. 24). lambda_0 (p. 24). m: mass (also molecule mass). nu (p. 26): a NUMBER of molecules, not a frequency. m' (p. 29). A (script): resistance coefficient; X (script): momentum from the fluctuating force; tau: time interval, not dtau (p. 36). l: distance at which e^2/l = kT (p. 33).

### Page map and chain of the proof (sections 1-11)
p. 12-13 (leaves 28-29) IMG. Question: why does iron at room temperature not emit light. Kirchhoff, Boltzmann, Wien: eq. (1) F(lambda,T) = phi(lambda T)/lambda^5.
p. 14-15 IMG. Equipartition stated for kinetic energy sum of (1/2) a qdot^2; each degree of freedom (1/2)kT; each standing-wave system is one degree of freedom; electric = magnetic, so kT in total. Mode number 8 pi fgh dlambda/lambda^4; eq. (2) F = 8 pi k T / lambda^4. "C'est la formule que Lord Rayleigh a trouvée et qui a été déduite de nouveau et amplement discutée par M. Jeans". Step: follows. Cites Jeans, Phil. Mag. (6) 10, 1905, 91; 17, 1909, 229; 17, 773; 18, 1909, 209 (footnote p. 15, IMG; volume and page of the second read as XVII, p. 229, the last digits faint).
p. 15-17 IMG. Total energy infinite; all energy goes to the ether in very short waves; agrees with experiment at long waves; no maximum; a polished silver plate at 15 C should glow with 1/50 of a black body at 1200 C. Step: 288/1473 = 0.196, times absorption 1/10 = 0.0196: follows.
p. 17-19 (leaves 33-35) IMG. Basis in probability: time average, ergodic (Boltzmann) / microcanonical (Gibbs), canonical ensembles. Quote p. 18: "On ne saurait nier, à ce qu'il me semble, que leur emploi n'implique toujours un élément d'incertitude, l'identité de l'état que l'on considère comme le plus probable avec l'état réel ne pouvant guère être démontrée avec une rigueur entièrement satisfaisante." and "Il est toujours permis d'espérer qu'on pourra ébranler le théorème de l'équipartition par une critique de la démonstration qu'on en donne, mais je crois que c'est là un espoir bien faible". (translation by the agent: the use of these methods always carries an element of uncertainty ...; one may always hope to shake the theorem by criticizing its proof, but I think that is a very weak hope.) Assumption A1: probable state = observed state.
p. 19 (leaf 35) IMG. Eq. (3) C e^{-E/Theta} dtau. Eq. (4) Liouville dtau' = dtau, from Hamilton's equations. Assumption A2: Hamilton's equations apply to everything in the system.
p. 20-22 (leaves 36-38) IMG. Perfectly conducting envelope. Eq. (5)-(8) Maxwell-Lorentz; walls: D normal, H tangential, electrons do not reach the wall; eq. (9) force D + v x H / c. Eq. (10) delta int (L - U) dt = 0, "Par un calcul un peu compliqué, mais qui n'offre aucune difficulté" (NOT PRINTED: gap G1). Eq. (11) L = (1/2) int H^2 dS; (12) U = (1/2) int D^2 dS. Uncharged particles and non-electromagnetic forces added into U and L.
p. 22-24 IMG. Field = electrostatic field of the electrons at their positions + source-free part, eq. (13) div D = 0, expanded as eq. (14) (cos sin sin), two polarizations per (u,v,w); eq. (15) lambda = 2 / sqrt(u^2/f^2 + v^2/g^2 + w^2/h^2). Eq. (16) U = U0 + (1/16) fgh sum q3^2; eq. (17) L = L0 + (fgh/(64 pi^2 c^2)) sum lambda^2 qdot3^2 + sum_ij l_ij qdot2i qdot3j (calculation not printed: gap G2); eq. (18) l_(1)j = (alpha lambda^3 e/(8 pi^3 c^2 R)) sin(2 pi R/lambda) cos(u pi q(1)/f) sin(v pi q(2)/g) sin(w pi q(3)/h). Agent's check of (16): each mode averages cos^2 sin^2 sin^2 to 1/8, alpha^2+beta^2+gamma^2 = 1, so (1/2) int D^2 = fgh q^2/16: follows. Magnetic coefficient: |H| = |dD/dt| lambda/(2 pi c) gives fgh lambda^2 qdot^2/(64 pi^2 c^2): follows.
p. 24-26 (leaves 40-42) IMG. Constraints remove all fields with lambda < lambda_0 (footnote eq. (19)): fictitious system S. Eq. (20) Lagrange; (21) p = dL/dqdot = dE/dqdot; (22) pdot = -dE/dq; Liouville; stationary canonical ensemble. Assumption A3: constraints exist; limit lambda_0 -> 0 not proved. Footnote p. 25: "Il va sans dire qu'il est bien difficile de se représenter la nature des liaisons requises." Footnote: taking lambda_0 much larger than R neglects the field correction of order v^2/c^2.
p. 26-27 (leaves 42-43) IMG. A variable entering E only as a q^2 or b p^2 has mean Theta/2 ("On démontre alors": not proved here; chapter 36 has it). Molecule: (3/2) Theta; eq. (23) Theta = kT. Each q3 only in (1/16) fgh q3^2: mean (1/2)kT. Electric energy per volume in dlambda: 4 pi k T dlambda/lambda^4; magnetic equal; total eq. (2). Quote p. 27: "Il importe de remarquer que cette démonstration de la formule de Rayleigh est tout à fait générale." (all motions of electrons, free or bound; no distinction needed).
Verdict on completeness: a PhD reader can check A1 -> (3) -> (4) -> q3 quadratic -> (2). What the report does NOT prove: (10) from (5)-(9); (17)-(18) by integration; Liouville; the half-Theta theorem; the limit lambda_0 -> 0; that the time average equals the ensemble average. Modern addition (agent's step, short): for S, H(q,p) is smooth, the flow (qdot, pdot) = (dH/dp, -dH/dq) has zero divergence, so e^{-H/kT} dq dp is invariant; for a coordinate x entering only as a x^2, the integrals factor and <a x^2> = a int x^2 e^{-a x^2/kT} dx / int e^{-a x^2/kT} dx = kT/2.

### Section 12 (p. 28-29): the free electron in the ensemble
Eq. (24) m = e^2/(6 pi c^2 R); (25) ensemble mean of v^2; (26) (1/2) m' <v^2> = (3/2) kT; (27) m' = m - (e^2/(6 pi^3 c^2 R^2)) int_{lambda_0}^inf sin^2(2 pi R/lambda) dlambda. For lambda_0 >> R the last term is 2e^2/(3 pi c^2 lambda_0) << m, eq. (28) (1/2) m <v^2> = (3/2) kT. For lambda_0 = 0 the term equals m, m' = 0, <v^2> infinite; "cette conclusion n'a pas de sens physique". Agent's check: int_0^inf sin^2(2 pi R/lambda) dlambda = pi^2 R, so the term is e^2/(6 pi c^2 R) = m: follows.

### Section 13 (p. 29-31): van der Waals junior
Verbatim: "M. van der Waals junior a eu l'obligeance, il y a déjà quelque temps, de me faire observer que, lorsque les électrons sont dépourvus de masse matérielle, leurs vitesses sont complètement déterminées dès que l'on connaît en tous ses détails le champ électromagnétique." (class: tie; a private remark, date "some time ago"). Then Hamilton's equations would not apply and no canonical ensemble in the usual sense. "Une remarque analogue a été faite récemment par M. Mc Laren" (Phil. Mag. (6) 21, 1911, 15). Eq. (29)-(32) show the velocities qdot2 are fixed by the field when all wavelengths are kept; the constraint lambda > lambda_0 restores a term sum (1/2) m v^2, "comme si les électrons étaient doués d'une masse m, non électromagnétique mais matérielle". sigma_j = fgh lambda^2/(32 pi^2 c^2), s_ij = l_ij/sigma_j. Quote p. 31: the introduction of the constraints "n'est pas à l'abri des objections".

### Section 14 (p. 31-33): Jeans's way out, rejected
Statement of the way out, p. 32: as Jeans once put it, the theorem would give the "état normal" of matter and ether, reached only "dans un temps infini", and experiment would see a "final" state, perhaps Planck's formula. Lorentz: "Je ne crois pas qu'on puisse venir à bout des difficultés au moyen de cette distinction." Reason: the disagreement is strong already in the visible and infrared. A silver plate at 15 C in a reflecting box can be in equilibrium with yellow light of Rayleigh's intensity, by equality of absorption and emission; with the known absorption it would fill the space with that light "dans une fraction extrêmement petite d'une seconde". Premise (p. 33): the emission of the metal is the same whether the space around is full of rays or empty. (translation by the agent: I do not think the difficulties can be overcome by this distinction.)

### Section 15 (p. 33-34): h
Eq. (33) lambda_m T = 0.201 ch/k (check: ch/(k lambda_m T) = 4.965, 1/4.965 = 0.2014: follows). Eq. (34) h (=) e^2/c (=) c m R, "(=)" = equal up to a pure number, charge in electrostatic measure; (35) lambda_m (=) c^2 R/<v^2> (=) e^2/(m <v^2>) (=) l. Conclusion p. 34: one can hardly hope to derive h from ordinary electron theory; "il faudra imaginer des actions auxquelles ces équations [de Hamilton] ne soient pas applicables".

### Sections 16-18 (p. 34-39): constitution of the radiation
p. 34-35: light quanta that stay concentrated are inadmissible: interference over more than 1 dm along or across the beam, so an element must extend over more than 1 dm^3. Quote p. 35: "on peut démontrer qu'une concentration des unités dans de très petits espaces est inadmissible". Fluctuations; Einstein-Hopf method (Ann. der Phys. 33, 1910, 1105). Eq. (36) v' = v(1 - A tau/m) + X/m; (37) (1/2) m <v^2> = <X^2>/(4 A tau). Einstein and Hopf with Planck's resonator found clearly less than (1/2)kT; but in the quantum theory the inside of the resonator escapes analysis, so Lorentz treats one free electron: eq. (38) A = (8 pi R^2/c) int F dlambda; (39) <X^2> = (5 R^2 tau/(2c)) int lambda^4 F^2 dlambda; (40) (1/2) m <v^2> = (15/(64 pi)) int lambda^4 F^2 dlambda / int F dlambda (all three: calculation not printed).
p. 38: with F of equipartition cut at lambda_0, eq. (41) (1/2) m <v^2> = (15/8) kT. Verbatim: "J'avais espéré trouver, comme au paragraphe 12, (3/2) kT. Le facteur 5/4, par lequel le résultat se distingue de cette valeur, provient probablement d'une erreur de calcul, mais il m'a été impossible de la trouver." Eq. (42): for any Wien-law F, mean energy proportional to T. Eq. (43) F = (8 pi ch/lambda^5) / (e^{ch/(k lambda T)} - 1). p. 39 eq. (44)-(45): (1/2) m <v^2> = (15/8) kT x [int x^4/(e^x-1)^2 dx]/[int x^3/(e^x-1) dx] = 0.315 kT, ratio of integrals 0.168; "le coefficient numérique est presque 5 fois trop petit". Conclusion: interference fluctuations alone cannot give (3/2) kT.

AGENT'S CHECK OF (39)-(45) (important). The arithmetic from (39) is right (0.1679, 0.315). The coefficient in (39) is not: for a Thomson scatterer of cross section sigma = 6 pi R^2 (rational units; (38) equals (4/3) sigma u/c, so (38) agrees), the wave part of the momentum fluctuation along one axis is <X^2>/tau = (2 sigma/(3c)) pi^2 c^3 int u_w^2/w^2 dw = (R^2/(2c)) int lambda^4 F^2 dlambda, five times smaller than (39). Test: with the particle part (hbar w u) added it satisfies <X^2>/tau = 2kT x (resistance), frequency by frequency, for Planck's u (resistance from u - w u'/3). With it, (45) becomes 0.063 kT, about 24 times below (3/2) kT, not 5. The equipartition case (41) then gives 3/8 kT with (38), not 3/2: a sharp cut-off is not an equilibrium of this unconstrained calculation, because the int of u - w u'/3 includes the step at lambda_0 (resistance 4 times the in-band value (1/3) u). Lorentz's doubt about (41) is in print; where the error entered Lorentz's calculation is not known, because the calculation was not printed. Script: code/ch39/step6-checks/radiation/lorentz_free_electron.py. The chapter must not derive (39)-(45) as correct.

SECOND CHECK (integration, 2026-12-22; script code/ch39/plan_numbers.py). Page images of p. 37 and p. 38 (leaves 53, 54) read again: (39) prints 5 R^2 tau/(2c); (40) 15/(64 pi) and (41) 15/8 follow from (37), (38) and this 5/2. So the 5/2 is not an error of the printer in one formula.
- Another route, without scattered energy: the slow part of the second-order force on a free charge is minus the gradient of e^2 E^2/(2 m w^2). For an isotropic Gaussian field the product of the two polarization sums and the directions, (1/4)(1 + cos^2 g)(n_x - n'_x)^2, has the mean 2/9. With sigma = e^4/(6 pi m^2 c^4) this gives <X^2>/tau = (2 pi^2 c^2 sigma/3) int u_w^2/w^2 dw = (R^2/(2c)) int lambda^4 F^2 dlambda. The same coefficient 1/2.
- Lorentz's own factor 5/4 on p. 38 = 5 x 1/4. The 5 is the coefficient of (39). The 1/4 has another cause: with a sharp cut-off, (38) is the whole resistance (4/3) sigma u/c, and the resistance inside the band is (1/3) sigma u/c. So with the coefficient 1/2 the result for the cut spectrum is 3/8 kT, not 3/2 kT.
- Certain: the coefficient that follows from Lorentz's stated premises is 1/2; the printed one fails the test of equilibrium by the factor 5. Not certain: where the factor entered (Lorentz, p. 44: not published).

### Discussion of Lorentz (p. 40-48, leaves 56-64) IMG; edited text, in the third person in part
- p. 40 Lorentz: tried a thin metal plate with free electrons (gives Rayleigh for long waves, after Hagen, Rubens, Drude); Doppler reflection by moving electrons, "L'auteur en a parlé autrefois avec M. Langevin qui avait eu la même idée. Mais cela n'aboutit à rien."; the 1/r^3 repulsion, "ne donne aucun résultat". "Plus tard, l'auteur a reconnu que tous les mécanismes qu'on peut inventer conduiraient à la formule de Rayleigh, si ces mécanismes étaient d'une telle nature que les équations de Hamilton leur soient applicables." ... "Il n'y a pas là un moyen d'arriver à une autre formule que celle de Rayleigh."
- p. 41 Brillouin: is the distribution stable at all frequencies? Lorentz: excluding states for instability "serait, en effet, une échappatoire". Footnote of Poincaré: Hamilton's equations imply that equipartition is stable. Brillouin: what if the variables are bounded? Poincaré: "Les anciennes théories sont, par définition, celles qui admettent sans restriction les équations de Hamilton; le raisonnement de M. Lorentz montre qu'elles conduisent toutes au même résultat." Langevin: not Hamiltonian at v near c (deformable electrons), of no importance here.
- p. 42 Lorentz: deformable electrons would need Poincaré's internal stresses; Langevin: then again infinitely many degrees of freedom; Lorentz: constraints.
- p. 42-44 Langevin: one-dimensional electron with radiation reaction m gamma - (2 mu0 e^2/(3c)) dgamma/dt = e h_x; with Rayleigh-Jeans (1/2) m<v^2> = (kT/pi) int_0^inf dx/(1+x^2) = kT/2, x = 4 pi mu0 e^2 n/(3mc); cut at lambda_0: (kT/pi) arctan(4 pi mu0 e^2/(3 m lambda_0)) = (kT/pi) arctan(2 pi R/lambda_0): small unless lambda_0 ~ R. With Planck's law the energy is very small and goes as T^2, which could explain conductivity as 1/T. Notes "Note de M. Poincaré" and "Note de M. Langevin" (p. 45-46): Poincaré: the reaction term is a rough approximation (the equation gives an unstable electron at rest); Langevin agrees it fails there.
- p. 44 Lorentz: Langevin omitted the light pressure (v x H). Langevin disagrees. Langevin asks whether (38), (39) are published. Verbatim: "M. LORENTZ n'a pas publié ces calculs. Il espère revenir sur cette question."
- p. 46 Brillouin: resonance at lambda ~ R. Planck: doubts (36), thinks the contradiction of (41) comes from it: no tau exists that is long against the periods and short against the change of velocity; gives m dv_x/dt = e f_x + (e/c)(v_y H_z - v_z H_y) + (2 e^2/(3c^3)) d^2v_x/dt^2, and for one dimension (1/2)m<v_x^2> = (e^2/(6 pi c^2 m)) int_0^inf lambda^2 F dlambda/(1 + (4 pi e^2/(3 c^3 m lambda))^2): kT/2 with Rayleigh, much less with Planck (p. 47). [Units of the denominator as printed: c^3 m lambda; not checked further.]
- p. 47-48 Lorentz: the calculation concerns the progressive motion, not the oscillation; answers Langevin: two causes of force, the drift velocity (resistance -Av) and the interference fluctuations. Einstein: "Plus la densité d'énergie dans le rayonnement est petite, plus on peut séparer exactement l'énergie oscillatoire de l'électron..." Langevin objects to adding a constant velocity. Einstein: the differential equations neglect the terms that change the mean progressive energy; "A mon avis, et sur ce terrain, ni les considérations de M. Langevin, ni celles de M. Planck ne résolvent la question." (translation by the agent: In my opinion, on this ground, neither Mr Langevin's considerations nor Mr Planck's solve the question.)
- p. 48 Wien: is there a system of proper vibrations that does not satisfy Hamilton's equations and still has no discontinuity? Footnote "Note de M. Wien": Liouville's theorem is more general than Hamilton's equations, so non-Hamiltonian systems could still give equipartition.

## B. Rayleigh's letter and its discussion (p. 49-52, leaves 65-68) IMG

Heading "LETTRE DE LORD RAYLEIGH." No date, no place printed. French text; translator not named. Complete text:

"CHER PROFESSEUR NERNST,
Ayant eu l'honneur d'être invité à faire partie de la Conférence de Bruxelles, le moins que je puisse faire est de communiquer mon opinion, bien que je craigne de ne pouvoir ajouter que peu de chose à ce qui a déjà été dit sur le sujet.
Je voudrais insister sur la difficulté signalée dans mon Mémoire de 1900 (Phil. Mag., t. XLIX, p. 118; Sc. Papers, t. IV, p. 451) au sujet de l'emploi des coordonnées généralisées. La possibilité de représenter l'état d'un corps par un nombre fini de semblables coordonnées (inférieur en tout cas au nombre total des molécules), repose sur l'hypothèse que le corps peut être considéré comme rigide ou incompressible, ou simplifié de tout autre manière. La justification, suffisante dans beaucoup de cas, de cette hypothèse est qu'un écart à partir de l'état simple admis correspondrait à un changement d'énergie potentielle trop grand pour pouvoir être produit sous l'action des forces en jeu. Mais la loi d'équipartition affirme que chaque degré de liberté doit avoir sa part d'énergie cinétique. Si nous considérons d'abord un corps élastique à peu près rigide, les vibrations correspondantes ont leur part complète et celle-ci ne peut pas être diminuée par un accroissement de la rigidité. A ce point de vue, la simplification échoue, ce qui revient à dire que la méthode des coordonnées généralisées ne peut pas s'appliquer. Le raisonnement devient, en fait, contradictoire.
On pourrait peut-être invoquer cet échec comme argument en faveur de l'opinion de Planck et son école, que les lois de la Dynamique (sous leur forme habituelle) ne peuvent pas être appliquées aux dernières particules des corps. Mais je dois avouer que je n'aime pas cette solution de la difficulté. Je ne vois naturellement aucun inconvénient à ce qu'on cherche à suivre les conséquences de la théorie des éléments d'énergie; cette méthode a déjà conduit à des conséquences intéressantes, grâce à l'habileté de ceux qui l'ont appliquée. Mais il m'est difficile de la considérer comme donnant une image de la réalité.
Nous ferons bien, je pense, de porter notre attention sur la molécule gazeuse diatomique. Sous l'action dés collisions, cette molécule acquiert facilement et rapidement un mouvement de rotation. Pourquoi n'entre-t-elle pas aussi en vibration le long de la ligne qui joint les deux atomes? Si je la comprends bien, la réponse de Planck est qu'en raison de la rigidité du lien qui unit les atomes, la quantité d'énergie qui devrait être acquise à chaque collision tombe au-dessous du minimum possible et que, par conséquent, rien n'est absorbé, raisonnement qui semble réellement paradoxal.
D'un autre côté, Boltzmann et Jeans considèrent qu'il s'agit seulement là d'une question de temps et que les vibrations nécessaires pour l'équilibre statistique complet pourraient ne s'établir qu'après des milliers d'années. Les calculs de Jeans semblent montrer qu'une telle opinion n'a rien d'arbitraire. Je voudrais savoir si elle est contredite par des faits expérimentaux précis. Autant que je puis savoir, les expériences ordinaires de laboratoire n'apportent rien de décisif à ce sujet.
Je suis sincèrement vôtre
RAYLEIGH."

(The accent "dés collisions" is as printed. Translation of the key lines, by the agent: "I must confess that I do not like this solution of the difficulty." "it is hard for me to regard it as giving a picture of reality.")
Note: the cited page p. 118 of Phil. Mag. 49 is not the page of "Remarks upon the law of complete radiation" (p. 539, which Lorentz cites on p. 13). Probably Rayleigh's other paper of 1900 on the partition of energy: NOT opened; do not state.

Discussion (p. 51-52). Nernst answers: specific heats have never been seen to grow with time; explosion method (milliseconds) and Regnault's method (minutes) agree; no difference of melting point between natural and synthetic minerals, so equilibrium "n'aurait pas encore lieu après 400 millions d'années" while another part of the energy settles at once: "c'est bien peu probable"; if part of the energy takes so long, then for the part that matters one needs "une autre théorie comme, par exemple, celle des quanta." Marie Curie: can a rigid bond exist absolutely? Kinetic theory can hardly admit rigid molecules in diatomic gases whose rigidity goes away in condensed states. Kamerlingh Onnes: rigid bonds and van der Waals's equation of state (Communication 121 of Leiden, on argon, with Crommelin). Rayleigh did not attend: the discussion answers the letter, not Rayleigh in person.

## C. Warburg (p. 78-86, leaves 94-102) IMG

Head: E. Warburg, "Vérification expérimentale de la formule de Planck pour le rayonnement du corps noir", same volume, report p. 78-85, discussion p. 86. No date printed. Symbols: E_lambda dlambda = energy in erg crossing 1 cm^2 from one side (one-sided flux, footnote p. 79); C, c radiation constants (c here = c_2, in micrometre K; NOT the speed of light); V speed of light; phi = beta nu/T = c/(lambda T) (p. 79); R gas constant; N molecules per gram-molecule; sigma Stefan constant; e elementary charge (electrostatic units).

Argument. Sections 1-2: Lummer-Pringsheim 1899-1900, then Rubens-Kurlbaum 1900 showed that Wien's law fails; Planck's law 1900. Test of quanta is at small lambda T (large phi); Nernst's specific heats are the other large-phi test. Section 3: c from two intensities must not depend on lambda, T. Section 4: isochromats, log E = a - b/T, c = (lambda log q21/log e) T1 T2/(T2 - T1), q21 = E(lambda,T2)/E(lambda,T1).

Table p. 80, visible isochromats (as printed):
| Authors | lambda, um | T, K | lambda T | c (mean) | phi |
|---|---|---|---|---|---|
| H. Wanner (Ann. 2, 1900, 141) | 0,49-0,65 | 1000-1600 | 490-1056 | 14580 | 29 à 14 |
| Lummer et Pringsheim (Verh. 1901, 36) | 0,5-0,64 | 1059-1876 | 530-1200 | 14580 | 27 à 12 |
Table p. 80, isotherms:
| Lummer et Pringsheim | < 4,53 | 621-1646 | - | 14600 | - |
| F. Paschen | < 9,3 | 373-720 | - | 14500 | - |
Then "il semble y avoir ici une conformation [sic] remarquable de la formule du rayonnement, c'est-à-dire de la théorie des quanta, jusqu'à phi = 29."
Section 5 (p. 80-81): confidence lowered. Holborn and Valentiner 1907 (Ann. 22, 1), 1073-1723 K on the same scale: mean 14600 but c rises with T from about 14200 to 15000; cause: the temperature scale (Holborn-Day Pt/Pt-Rh quadratic extrapolated above 1100 C). Holborn-Valentiner: the extrapolation is 48 degrees too low at 1600; Day and Sosman (Am. J. Sci. 29, 1910, 93) about 20. With the new scale: c independent of T, 14200, against about 14600 from isotherms. "On ne peut donc pas dire qu'une confirmation complète de la formule soit donnée par les résultats indiqués." (p. 81).
Section 6: Paschen (Ann. 4, 1901, 277), infrared isochromats 420-1600 K, 1-9 um, c = 14500; same scale problem; phi above 8 only rarely.
Section 7: Baisch (Ann. 35, 1911, 543), in Wien's laboratory, ultraviolet, photographic: 0,36-0,49 um, 1200-1500 K, lambda T 500-650, c = 15000; does not decide constancy.
Section 8 (p. 82-83): isotherms: E_l/E_lm = (lm/l)^5 (e^4,9651 - 1)/(e^{4,9651 lm/l} - 1); the denominator exponent looks like "4,9551" on the image (probable misprint; the constant is 4.965114). c = 4,9651 lambda_m T. Coblentz (Phys. Rev. 31, 1910, 317): 2,28-6,6 um, 700-1400 C, phi 1,5-4,3, mean c 14600; not decisive (scale).
Section 9 (p. 83): the Reichsanstalt: "En désaccord avec Lummer et Pringsheim, nous trouvons une température plus élevée par la loi de Stefan-Boltzmann que par la loi de Wien."; cause not yet found. (Primary data: own work of Warburg's institute, not published here.)
Section 10 (p. 83-85): e from radiation. Rayleigh limit E = CT/(c lambda^4); C = 2 pi h V^2; c = Vh/k; C/c = 2 pi k V; h drops out; R/k = N, so long-wave intensities would give N from equipartition (Lorentz reached this too); not yet done experimentally; Planck's way uses total radiation: int E dlambda = 6,4938 C T^4/c^4 = sigma T^4; C/c = sigma c^3/6,4938 = 2 pi k V; e = sigma c^3 9654/(6,4938 x 2 pi R) esu.
Table p. 84 (as printed, units 10^-10 esu):
| 1. radiation formula with Kurlbaum's sigma and c = 14600 | 4,69 |
| 1. same with c = 14200 | 4,32 |
| 2. charge and number of alpha particles: Rutherford et Geiger | 4,65 |
| 2. same: Regener | 4,79 |
| 3. fall of charged particles in an electric field: Millikan | 4,89 |
| 4. Brownian motion, after Perrin | 4,23 |
Recompute: sigma is NOT printed. With Kurlbaum's 5.32e-5 erg cm^-2 s^-1 K^-4 (agent's input, take from chapter 34): e = 4.711 (c=14600), 4.335 (c=14200): agrees to 0.5% (printed 4,69 and 4,32). 6,4938 = pi^4/15 ok. c = Vh/k with h = 6.55e-27, k = 1.346e-16: 1.460 cm K ok. Modern value 4.803e-10 (separate line, not an uncertainty). Uncertainties: none printed; the spread of c (14200-14600) moves e by 8%.
p. 85: e goes as sigma c^3; 14600 probably a little high; Kurlbaum's sigma probably a few percent low, because platinum black absorbs only 97 of 100 (Kurlbaum, Wied. Ann. 67, 1899, 846), measured on a 100 C enclosure with a platinum-black bolometer.
Section 11 verdict, verbatim (p. 85): "En résumé, je crois pouvoir dire que les recherches effectuées jusqu'ici ne sont pas en désaccord avec la formule de Planck mais qu'elles n'en ont pas fourni non plus une vérification complète puisque les valeurs de c obtenues par diverses méthodes varient encore entre 14 200 et 14 600." (translation by the agent: the studies so far do not disagree with Planck's formula, but have not fully verified it either.)

Discussion p. 86 IMG, complete.
- Poincaré: "Il y a de petites divergences avec la formule de M. Planck. Ces divergences seraient-elles atténuées en prenant la dernière formule de M. Planck?"
- Planck: "Il n'y a aucune différence entre les résultats expérimentaux prévus par les deux formules."  (tie in person: question and answer; both theories give the same radiation formula)
- Wien: he had prompted Baisch's work to test the law at small lambda T ("j'ai provoqué ce travail"); method capable of much improvement, spectrograph of low light power.
- Kamerlingh Onnes: lambda T also small at low T; test with a liquid-hydrogen enclosure on a thermocouple in liquid helium?
- Warburg answers: at fixed lambda T the density goes as T^5, so at very low T the radiation is too weak to measure.

## D. Rubens (p. 87-92, leaves 103-108) IMG

Head: H. Rubens, "Vérification de la formule du rayonnement de Planck dans le domaine des grandes longueurs d'onde", report p. 87-91, discussion p. 92. No date printed.
p. 87: difficulties at long waves (black sources and receivers, prism absorption; no prisms above 20 um); of four long-wave studies three used isochromats, one isotherms. H. Beckmann (Dissertation, Tübingen, 1898): residual rays of fluorite (24,0 and 31,6 um), 193-873 K; curve almost straight; Wien would need c = 26000 (Paschen at short waves: 14500). p. 88: Rubens and Kurlbaum (1901) showed Planck's formula fits within errors. Lummer and Pringsheim 1899, 1900: c needed in Wien's law varies with lambda:
| lambda | 2 um | 3 um | 4 um | 5 um |
| c | 14500 | 15000 | 15400 | 16400 |
At 12,3 um c from 14200 to 24000 with T. Their curves agree with Planck's formula, "comme M. Planck l'a montré lui-même". p. 89: Lummer-Pringsheim up to 18 um, 1760 K, lambda T = 32000, phi = 0,45 (check: 31680, 0.456). Rubens and Kurlbaum 1900: residual rays of quartz 8,85, fluorite 24,0 and 31,6, rock salt 51,2 um, up to 1740 K, lambda T up to 90000, phi = 0,16 (check ok). Rock salt and fluorite isochromats almost straight. Verbatim p. 89: "La nouvelle formule proposée par M. Planck, en partie pour rendre compte des résultats qui lui avaient été communiqués, montre la concordance la plus complète avec l'expérience." and agreement below experimental error from 85 to 1740 K. Primary data: H. Rubens and F. Kurlbaum, 1900 (thermopile at 20 C). Averaging/fit: constants of each formula fixed at 1000 C (p. 90).

Table p. 90, fluorite, printed heading "lambda = 24 um,0 et 36 um" (36 is a misprint for 31,6 of p. 87 and 89). E = deflection relative to the 20 C pile.
| t C | T | observed | Planck | Wien | Rayleigh-Jeans |
| -188 | 85 | -15,5 | -15,0 | -41 | -28,3 |
| 20 | 293 | 0 | 0 | 0 | 0 |
| 500 | 773 | 64,3 | 62,5 | 88,9 | 64,7 |
| 1000 | 1273 | 132 | 132 | 132 | 132 |
| 1500 | 1773 | 201,5 | 202 | 155 | 199,6 |
Rock salt, 51,2 um:
| -188 | 85 | -20,6 | -21,9 | -107,5 | -28,3 |
| 20 | 293 | 0 | 0 | 0 | 0 |
| 500 | 773 | 64,5 | 63,8 | 96 | 64,7 |
| 1000 | 1273 | 132 | 132 | 132 | 132 |
| 1500 | 1773 | 196,8 | 200 | 147,5 | 199,6 |
Uncertainty: none printed; only "below the experimental errors". Recompute (script warburg_rubens.py, c = 14500): Rayleigh-Jeans gives -28.0, 64.7, 199.3 (print -28,3 and 199,6: difference 0.3, unexplained; 64,7 agrees). Rock salt at 51.2 um: Planck -22.4, 63.9, 200.3 (print -21,9, 63,8, 200); Wien -108.3, 98.3, 148.3 (print -107,5, 96, 147,5; the 773 K entry differs by 2.3). Fluorite: the mixed wavelengths have no printed effective value; 24.0 um gives Planck -12.7, 61.4, 203.8, 31.6 um gives -16.8, 62.7, 202.0; the printed column lies between; 28 um (agent's fit) gives -15.1, 62.2, 202.7. Do not present the fluorite columns as recomputed exactly.
p. 90: at -188 the Rayleigh-Jeans difference from observation is six times Planck's for rock salt and twenty-six times for fluorite (check: 7.7/1.3 = 5.9; 12.8/0.5 = 25.6). Quartz agreement weaker: inhomogeneous rays, 12,5 um reflection (Coblentz).
p. 91: Paschen 1901, 1-9 um, lambda T to 15000 (phi = 1): clear confirmation of Planck, neither Wien nor Rayleigh-Jeans. All observers: Planck holds within precision at long waves. BUT verbatim: "On ne peut cependant pas tirer de là, comme l'a fait remarquer M. Warburg, dans son Rapport, des conclusions aussi favorables à la théorie des quanta que de l'accord entre la formule de Wien et l'expérience pour les petites valeurs de lambda T." because Planck tends to Rayleigh-Jeans there; still Rayleigh-Jeans cannot represent the low-temperature data.

Discussion p. 92 IMG, complete: Brillouin asks for the range where theory and experiment differ; Rubens: "Il n'y a aucune différence appréciable entre ces expériences et la formule de M. Planck. La formule de M. Wien est absolument en défaut dans la région des températures élevées; la formule de Lord Rayleigh, pour les températures basses." Lindemann asks about Reinganum's formula u_nu = 8 pi nu^2 RT/(V^3 (1 + r e^{beta nu/T})); Rubens: Reinganum admits incomplete agreement; at very short waves it becomes E = (C/lambda^4) T e^{-c/(lambda T)}, once proposed by Rayleigh and refuted by Lummer and Pringsheim; fairly good at long waves.

## E. Planck's report (p. 93-114, leaves 109-130) IMG, read in full

Head: M. Planck, "La loi du rayonnement noir et l'hypothèse des quantités élémentaires d'action", La théorie du rayonnement et les quanta (Paris, Gauthier-Villars, 1912), p. 93-114. French text; no translator named on p. 93; the German edition (1914) was not opened. No date on the report. Scan: https://archive.org/details/lathoriedurayo00inst (leaf = page + 16; tested p. 94 = leaf 110).

Symbols (page of first use): u_lambda, u_nu energy density (94, 106); C, C1, C2 constants (94); T; k (98); h (99); W probability = number of complexions (97); q, p coordinate and momentum (98); epsilon = h nu (102-103); q also electric moment of the oscillator (102, double use); K, L oscillator constants (102); N number of identical oscillators (103; NOT Avogadro's number); P = E_N/epsilon number of energy elements (103); E_N energy of N oscillators, E-bar mean of one (103, 106); N_0, N_1, ... (105); V speed of light (107); sigma mean logarithmic decrement (110; NOT Stefan's constant); n, rho integer part and remainder of E (110; rho is NOT a density).

Argument (my summary). Section 1 (p. 93-98): classical dynamics gives u_lambda dlambda = CT/lambda^4 dlambda (1), "donnée d'abord par Lord Rayleigh, puis démontrée par H.-A. Lorentz pour les grandes longueurs d'onde, et par J.-H. Jeans pour toutes les longueurs d'onde" (p. 94; footnotes Phil. Mag. 49, 1900, 539; Proc. Amsterdam 1903, 666; Phil. Mag. février 1909, 229). Measurements are represented best by (2): u_lambda = (C1/lambda^5)/(e^{C2/lambda T} - 1); "si elle n'est pas absolument exacte" (p. 94). Jeans's non-equilibrium explanation is rejected (p. 95: opaque walls, independence of the wall substance). Temperature: 1/T = k dlog W/dE (5) from maximum of W1 W2.
Section 2 (p. 98-100): classical elements of equal probability dq dp (Liouville); the new hypothesis: finite elements, integral dq dp = h (7). Larmor and Debye stop at this phenomenological statement.
Section 3 (p. 100-108): is h a property of free radiation (Einstein, Stark, J. J. Thomson) or of emission and absorption? Light quanta set aside: irreconcilable with Maxwell (p. 101). Free radiation in a mirror box keeps its spectrum for ever; a trace of absorbing matter changes it (p. 102). Oscillator (8), (9); ellipse area gives h = 2 pi sqrt(L/K) epsilon = epsilon/nu (10), so epsilon = h nu. Four routes to E_N = N h nu/(e^{h nu/kT} - 1) (13): (a) counting W = (N+P)!/(N! P!) (12); (b) Gibbs canonical distribution with sums (note: Einstein 1907); (c) Boltzmann most probable distribution (14) (note: Lorentz, Phys. Z. 11, 1910, 1255); (d) Nernst's collision model, "moins correct mais d'une signification physique plus concrète" (p. 106). With (15), u_nu dnu = 8 pi nu^2 E-bar dnu/V^3 (Planck 18 May 1899), this gives (16), Planck's law.
Constants (p. 107): from lambda_max T = 0,294 cm deg (Lummer-Pringsheim) and S100 - S0 = 7,31 x 10^5 erg cm^-2 s^-1 (Kurlbaum): k = 1,346 x 10^-16 erg/deg, h = 6,548 x 10^-27 erg s (Planck, Verh. DPG 2, 1900, 239-241). Recompute (script planck_second.py): sigma = 5.30e-5, k = 1.346e-16, h = 6.55e-27: agrees. Uncertainty: none printed. Modern: k = 1.3806e-16, h = 6.626e-27.

The difficulty of the first theory that Planck names (p. 108-110):
1. p. 108: "la théorie actuelle du rayonnement noir ne peut en aucune manière être considérée comme satisfaisante, parce que les hypothèses à partir desquelles l'équation (13) d'un côté et l'équation (15) de l'autre ont été obtenues se contredisent mutuellement." (13) needs E = n h nu; (15) needs E continuous.
2. p. 108-109: models with all of classical dynamics (Haas, Schidlof) give Jeans's law.
3. p. 109-110: an oscillator that takes a whole quantum needs too long: t = (e^{h nu/kT} - 1)/(2 sigma nu). Agent's check: in equilibrium the absorption power is 2 sigma nu E-bar, so t = h nu/(2 sigma nu E-bar) = the printed value. "on ne saurait parler de l'absorption brusque d'un élément d'énergie." With non-stationary radiation the oscillator cannot know whether to begin.

The second theory in the report (p. 110-112). Verbatim p. 110: "il me paraît inévitable de renoncer à la supposition que l'énergie d'un oscillateur soit nécessairement un multiple entier de l'élément d'énergie epsilon = h nu, et d'admettre au contraire que le phénomène d'absorption du rayonnement libre est essentiellement continu." Emission is discontinuous, in integer multiples of h nu. E = n epsilon + rho, rho < epsilon (17). Only n is subject to chance; rho "augmente continûment et uniformément en fonction du temps". If n = 0 nothing is emitted until the first quantum is full, "après quoi l'émission se produit tôt ou tard" (p. 111). Result:
(18) E-bar = (h nu/2) (e^{h nu/kT} + 1)/(e^{h nu/kT} - 1) = h nu/2 + h nu/(e^{h nu/kT} - 1).
At very low T, E-bar = h nu/2, "c'est-à-dire que les oscillateurs possèdent presque tous seulement l'énergie rho qu'ils ne peuvent pas perdre". Footnote p. 111: equation (15) is then replaced by u_nu dnu = (8 pi nu^2/V^3) dnu (E-bar - epsilon/2), so (16) is unchanged. Footnote (1) cites Verh. DPG 13, 1911, and Sitz. Berliner Akad., 13 juillet 1911.
FLAG: the report does NOT derive (18) or the footnote replacement of (15). It states hypothesis and result. The derivation must come from the 1911 papers (section F).
Uses claimed (p. 111-112): the residual energy removes the need for light quanta: radiation only has to fill rho up to a quantum before an electron leaves; the electron speed depends on frequency only.
"Cette conséquence, que l'énergie d'un oscillateur ne tend pas vers zéro ... semble apporter une solution satisfaisante de la difficulté signalée plus haut" (p. 111).

Section 6 (p. 112-113), specific heats: derivative of (13) OR of (18) gives the same dE_N/dT = N k (h nu/kT)^2 e^{h nu/kT}/(e^{h nu/kT} - 1)^2. So the term h nu/2 does not appear in the specific heat. Einstein's formula agrees "au moins en gros" with measurement. (Footnote p. 112 prints Ann. Phys. 22, 1908; the right year is 1907, as on p. 105.) The word "zero point" is not used.
Section 7 (p. 113-114): the hypothesis is one of action, not of energy; h must matter also in non-periodic processes (Sommerfeld, 7 January 1911); Planck inclines to an essential difference between processes by quanta of action and continuous ones, perhaps the border between chemistry and physics; a more general least action principle is needed. Last paragraph, verbatim: "Si l'on considère le résultat général des efforts tentés jusqu'ici pour interpréter théoriquement les lois du rayonnement, on ne peut, en aucune façon, le considérer comme satisfaisant."

Page map (author numbers): p. 93-94 history, (1), (2); 95 Jeans rejected; 96 (3), (4); 97 probability maximum; 98 (5), (6); 99 (7); 100-101 light quanta; 102 (8), (9); 103 (10), (11); 104 (12), (13), Gibbs; 105 sums, (14); 106 Nernst; 107 (15), (16), constants; 108-110 difficulties; 110 (17); 111 (18); 112 photoeffect, specific heat; 113-114 general remarks. Gaps a reader meets: the maximum for (14) is not shown (Lagrange multiplier, one line: N_n proportional to x^n with x = P/(N+P)); (15) is taken from the 1899 paper; (18) is not derived. A PhD-level reader can check (10)-(16) on these pages; not (18).

## F. Discussion of Planck's report (p. 115-132, leaves 131-148) IMG, read in full

The printed discussion is edited text (type D), not a transcript. Scan: https://archive.org/details/lathoriedurayo00inst . All quotes IMG.

Speakers in order: Einstein, Lorentz, Planck (p. 115-116), Hasenöhrl, Poincaré (116-117, with two signed notes), Planck, Poincaré, Lorentz (117), Planck, Jeans (118), Langevin (118-119), Planck, Langevin, Lorentz, Einstein, Wien (119-120), Poincaré, Planck, Poincaré, Planck, Lorentz (120-121), Langevin, Lorentz (121-123), Brillouin (123-124), Sommerfeld, Lorentz, Langevin, Lorentz, Langevin, Planck, Langevin, Nernst (124-126), Hasenöhrl, Nernst, Wien, Planck (126-127), Poincaré, Planck, Langevin, Poincaré, Planck, Marie Curie, Lorentz, Curie, Poincaré, Planck (127-129), Einstein, Nernst, Planck, Sommerfeld, Kamerlingh Onnes (129-130), Lorentz, Planck (printed "Plank"), Langevin, Wien, Sommerfeld, Wien, Lorentz, Planck (130-131), Lorentz, Nernst, Kamerlingh Onnes (132).

Ties in person (both sides quoted):
1. Einstein - Planck (p. 115). Einstein: "Il paraît un peu choquant d'appliquer l'équation de Boltzmann comme M. Planck le veut, en introduisant une probabilité W sans en donner une définition physique. Si l'on agit ainsi, l'équation de Boltzmann n'a pas de contenu physique." Planck: "Il serait sans doute désirable qu'on puisse donner de la probabilité thermodynamique une définition physique valable dans tous les cas, mais il n'est effectivement pas possible d'en trouver une dans l'état actuel de nos connaissances." (The step-5 quotes on p. 115 are confirmed word for word; leaf 131.) Planck, p. 116: the question is which way of counting gives the measured radiation entropy.
2. Poincaré - Planck on the elements (p. 116-117, 120). Poincaré asks if the way of cutting the (p,q) plane changes the result; Planck: the cells "doivent être limités par des lignes d'énergie constante" (ellipses). Poincaré p. 120 returns; then a resonator with three degrees of freedom, isotropic: energies alpha h nu, beta h nu, gamma h nu on any axes: "cela est impossible." Planck: "Une hypothèse des quanta pour plusieurs degrés de liberté n'a pas encore été formulée, mais je ne crois nullement impossible d'y parvenir." Also p. 117 Poincaré: "dans quelle mesure peut-on dire qu'il y a conservation de l'action?"
3. Poincaré - Planck on exchange between frequencies (p. 127-128). Poincaré: with fixed resonators only, no exchange between periods; a direct exchange would have to be a multiple of h nu and of h nu1, "ce qui en général est impossible". Planck: "Les intermédiaires pourraient être les électrons." Poincaré on rho: exchange by collisions need not keep the energy proportional to time. Planck: while only absorbing it does; on collisions "nous ne savons actuellement rien de plus précis"; he does not doubt the theory can be extended without changing the entropy.
4. Nernst - Planck on zero temperature (p. 129, leaf 145, confirmed). Nernst: "La nouvelle hypothèse de M. Planck ne rendrait-elle pas nécessaire que les atomes soient encore en mouvement au zéro absolu et, par conséquent, que les corps solides doivent avoir encore à ce moment une tension de vapeur?" Planck: "La tension de vapeur devrait être nulle au zéro absolu, même si les atomes conservent de l'énergie, parce que l'émission d'énergie ne peut avoir lieu que par quanta et qu'aucun quantum entier n'est présent."
5. Lorentz - Planck on the equations (p. 130). Lorentz asks how Planck wants to change the electron theory. Planck: "Je ne puis apporter une théorie précise." Field equations exact outside the linear oscillator; between two emissions the oscillator obeys m d2x/dt2 + n x = e f_x (no radiation reaction). Langevin: this loses the agreement between damping and the measured limit of interference.
6. Lorentz - Planck on h (p. 131). Lorentz: h also has the dimensions of e^2/V; the universal element might be a charge; "je reconnais volontiers que le succès de la théorie parle en faveur d'une constante qui représente une action." Planck: "Je ne puis, en principe, qu'être d'accord sur ce point ... Il est parfaitement possible, à mon avis, qu'une connaissance plus précise des lois élémentaires de la dynamique conduise à relier h à e et V ou inversement e à h et V."
7. Wien - Planck on accumulation time (p. 126). Wien: the first theory's difficulty is the long time; "on ne peut pas dire que le développement de cette théorie soit impossible"; coupled resonators? Planck: "Je ne pense pas qu'il soit possible d'éviter la difficulté de l'absorption d'un quantum d'énergie tout entier" by coupled oscillators.
8. Jeans - Planck (p. 118-119). Jeans: does the theory not need an element of action for the ether too? otherwise "la formule de Rayleigh". Planck: no in the propagation; yes in absorption and emission.
9. Marie Curie - Lorentz (p. 128). Curie: is emission of an element instantaneous? then Maxwell fails even in vacuum. Lorentz: "L'émission peut avoir lieu pendant un grand nombre de vibrations." Planck (p. 128-129): Maxwell modified inside and near the oscillator; the hypothesis says nothing on where the quantum is; only the start instant must be sharp.
10. Einstein - Planck (p. 129), one remark, answered only indirectly: a different emission law means leaving Maxwell's equations near the oscillator.
11. Langevin - Planck on Haas's model (p. 125): Langevin: Planck's argument against Haas is the one Planck himself avoids by continuous absorption; Planck replies only on Hamilton's equations. Lorentz (p. 121-123) defends Haas's model; Lorentz (p. 125) then concedes to Langevin a "difficulté très grave".
12. Hasenöhrl - Nernst (p. 126) on Nernst's two-dimensional oscillator. Lorentz - Nernst - Kamerlingh Onnes on physical and chemical forces (p. 132).

Who accepts, who doubts (from these pages only; my reading):
- Doubts the foundation: Einstein (115: W has no physical definition), Poincaré (117, 120: cells, several degrees of freedom; 127-128: exchange), Jeans (118: ether then needs the element or Rayleigh follows), Lorentz (117: the energy element came first historically; 121: in the new form, why is h nu the only choice allowed by Carnot?).
- Poincaré's footnote p. 118: the probability is not constant inside a cell: it is zero everywhere except at isolated points, one per cell (an objection note added by Poincaré).
- Wien (126, 130-131): the theory is not impossible; emission by quanta still contradicts Maxwell inside the atom.
- Sommerfeld (129): both hypotheses are "plutôt comme une forme d'explication que comme une réalité physique"; he believes he found a contradiction between the new hypothesis and X-ray data (end of his report).
- Kamerlingh Onnes (129-130): the second theory gives a lowest "internal temperature" (silver, beta nu = 200 K: about 100 K); resistance of mercury predicted to vanish a little below 4 K: "Le phénomène serait difficile à expliquer avec la nouvelle formule."
- No speaker on these pages says the second theory is confirmed.

Step-5 point: Lorentz p. 121 calls the earlier form "la théorie de M. Planck sous sa première forme" and the report's "le nouvel énoncé": the names first/second are in the 1912 print.
Zero-point: no speaker uses the word; Nernst and Planck discuss "énergie" of atoms at "zéro absolu". Modern h nu/2 (quantum mechanics, 1925) is a different result; do not merge.

## G. Planck, February 1911 (IMG, p. 138-148 read in full)

Head: M. Planck, "Eine neue Strahlungshypothese", Verhandlungen der Deutschen Physikalischen Gesellschaft 13, 1911, Nr. 3, p. 138-148. "Vorgetragen in der Sitzung vom 3. Februar 1911." Issue date of Nr. 3 not seen. First printing. Scan https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13 (leaf = page + 17; p. 138 = leaf 155).

Symbols: E_z field component along the oscillator; J = mean square of E_z; J_nu (printed as gothic I) spectral "intensity of the exciting vibration" (139); c speed of light; sigma logarithmic damping decrement (140); u_nu energy density; U oscillator energy (140); S entropy; W probability; k = 1,346 x 10^-16; N oscillators; P elements (141); epsilon = h nu; h = 6,55 x 10^-27 (138); n whole quanta in the oscillator; rho remainder; eta emission constant (143).

Credit and reason (p. 139): the new hypothesis was formed "zum Teil auf Grund der von anderen Forschern an meiner Theorie geübten Kritiken, von denen ich hier besonders die jüngste von H. A. Lorentz hervorhebe" (note: Phys. ZS. 11, 1248, 1910). He wants to keep Maxwell's electrodynamics. He calls it "einen Versuch".
Difficulty of the first theory (p. 142): how can the oscillator take a whole epsilon? A finite quantum from a finite intensity needs a finite time, very long for short waves; if the radiation stops, the oscillator cannot get its quantum. Reinganum's threshold does not remove this.
Hypothesis (p. 142-143): absorption "vollkommen stetig"; U may have any value from 0 to infinity; emission in jumps, by quanta, by chance, independent of absorption: probability of emission of one quantum in dt = eta n dt (13), U = n epsilon + rho, 0 < rho < epsilon (14).

Chain (author numbers; PhD reader can check all of it):
(1) absorbed in dt: (3 c^3 sigma/(16 pi^2 nu)) J_nu dt. (2) u_nu = (3/4 pi) J_nu. (3) emitted (classical) 2 sigma nu U dt. (4) u_nu = 8 pi nu^2 U/c^3. (5) 1/T = dS/dU. (6) S = k log W. (7)-(11) old theory: N U = P epsilon, W = (N+P)!/(N! P!), U = h nu/(e^{h nu/kT} - 1). (12) u_nu = (8 pi h nu^3/c^3)/(e^{h nu/kT} - 1).
New: mean balance over long times: (3 c^3 sigma/16 pi^2 nu) J_nu = eta n-bar epsilon = eta (U-bar - rho-bar), rho-bar "offenbar" epsilon/2 (p. 144: assumed, not proved). Matching (4) at large U gives (15) eta = 2 sigma nu. So (16) u_nu = (8 pi nu^2/c^3)(U-bar - h nu/2). Only the integers n enter the counting: (17) P = N(U-bar - epsilon/2)/epsilon. (18) S = k{(U/h nu + 1/2) log(U/h nu + 1/2) - (U/h nu - 1/2) log(U/h nu - 1/2)}. (19) U-bar = (h nu/2)(e^{h nu/kT} + 1)/(e^{h nu/kT} - 1). Then (12) again: the radiation law is unchanged.
Assumptions to name: (a) emission law (13); (b) rho uniform, mean epsilon/2; (c) correspondence with the classical relation at large U; (d) combinatorial W for the integers only; (e) fluctuations of the exciting intensity neglected (footnote p. 144).
Zero-point term, verbatim p. 145-146: "Denn für T = 0 wird U nicht gleich 0, sondern gleich h nu/2. Diese Restenergie verbleibt einem Oszillator im Mittel auch noch beim absoluten Nullpunkt der Temperatur. Er kann sie nicht verlieren, weil er, wenn U kleiner als h nu ist, überhaupt keine Energie emittiert."
Specific heats, verbatim p. 146: "Die Messung der spezifischen Wärme liefert aber keine Entscheidung zwischen den Formeln 11) und 19), weil beim Differenzieren von U nach T das additive konstante Glied h nu/2 fortfällt. Somit scheint eine direkte experimentelle Prüfung des neuen Ausdrucks von U einstweilen nicht gut möglich zu sein." Einstein 1907 and Nernst's measurements (Sitz. Ber. 1910, p. 247, 262) are credited there.
Arguments for the hypothesis (p. 146-148): canal-ray Doppler observations (Stark); electron collisions; specific heat of free electrons ("mit aller Reserve"); photoeffect and X rays; radioactivity. He says the problem is not solved but pushed back: chance gives up complete causality (p. 148).

## H. Planck, July 1911 (IMG, p. 723-731 read in full)

Head: Max Planck, "Zur Hypothese der Quantenemission", Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften, 1911, p. 723-731, "Gesammtsitzung vom 13. Juli 1911" (running head p. 724). Date of issue of the Stück not seen. So "July 1911" is confirmed. Scan https://archive.org/details/sitzungsberichte1911deutsch (leaf = page - 704; p. 723 = leaf 19).

Difficulty named (p. 723): the old hypothesis meets "unüberwindliche Schwierigkeiten", because at low temperatures one cannot see how an oscillator can absorb at all.

WHAT CHANGED since February (p. 724): the February emission law (rate proportional to n, one quantum per act) gives an equilibrium in which the cells of equal probability are NOT the energy quanta; he therefore tries another law. New law, verbatim p. 725: "Der Oszillator emittiert in unregelmäßigen, den Gesetzen des Zufalls unterworfenen Intervallen, jedoch stets nur in einem solchen Zeitpunkt, wo seine Schwingungsenergie gerade ein ganzes Vielfaches n des Elementarquantums epsilon ist, und zwar emittiert er dann jedesmal seine ganze Schwingungsenergie n epsilon." He says it is not the real process of nature, only one consistent example (p. 724). Figure p. 725: saw-tooth U(t).
Symbols: a absorption rate (2); R_n,rho distribution density (5); eta now the PROBABILITY (< 1) of emission when U crosses n epsilon (double use against February); beta defined by U-bar = epsilon/2 + beta epsilon (17); P_n (20); S entropy.
Chain: (1)-(2) a = (3 c^3 sigma/16 pi^2 nu) J_nu; (3) U = n epsilon + rho; (4) dU/dt = a; (5)-(7) stationarity: R_n,rho independent of rho; (8)-(9) R_n = R_0 (1-eta)^n; (10)-(14) R_n = (eta/epsilon)(1-eta)^n; check: emitted = absorbed = N a dt; (15)-(16) U-bar = (1/eta - 1/2) epsilon; (18) eta = 1/(1+beta); (21) P_n = beta^n/(1+beta)^{n+1}; (23) S = -N k sum P_n log P_n (Boltzmann, Gastheorie p. 41); (24)-(27) this P_n maximizes S; (28) S-bar = k{(1+beta) log(1+beta) - beta log beta}; (29)-(30) beta = 1/(e^{epsilon/kT} - 1); (31) eta = 1 - e^{-epsilon/kT}; (32) U-bar = (epsilon/2)(e^{epsilon/kT} + 1)/(e^{epsilon/kT} - 1). At T = 0: eta = 1, U-bar = epsilon/2.
Radiation law NOT derived (p. 731): the link between oscillator and free radiation "läßt sich aber aus den bisher gemachten Annahmen nicht ableiten, sondern muß durch eine neue physikalische Hypothese eingeführt werden": u_nu proportional to beta. He does not follow it here.
Gap: none inside (1)-(32); a PhD reader can check each step (script planck_second.py checks (14), (16), (21), (28)-(32) numerically).

## Comparison (agent)
| | Feb 1911 | July 1911 | Brussels report (undated; sent out before the meeting; print of 1912) | Jan 1912 |
|absorption| continuous | continuous | continuous | see part I |
|emission| one quantum, rate eta n dt, any time | all energy n epsilon, only when U = n epsilon, with probability eta | "multiples" of h nu; n random, rho keeps rising (February picture); cites both papers | see part I |
|U-bar| h nu/2 + h nu/(e^x - 1) | same | same, stated not derived | |
|radiation law| derived with eta = 2 sigma nu | needs a new hypothesis | (16) kept with E-bar - epsilon/2, not derived | |
Poincaré's description in the discussion (p. 127: N_n,rho independent of rho) is the July argument.

## I. Planck, January 1912 (IMG, p. 642-656 read in full)

Head: "Über die Begründung des Gesetzes der schwarzen Strahlung; von Max Planck", Annalen der Physik (4) 37, 1912, p. 642-656. "Im Auszug vorgelegt in der Deutschen Physikalischen Gesellschaft, Sitzung vom 12. Januar 1912." Signed "Berlin, Dezember 1911." "Eingegangen 14. Januar 1912." (p. 656). Issue date not seen. First printing. Scan https://archive.org/details/sim_annalen-der-physik_1912_37_4 (leaf = page - 597; p. 642 = leaf 45; p. 656 = leaf 59).

Purpose (p. 642-643): the old derivation uses a continuous U in electrodynamics and a discrete U in statistics. "Der Widerspruch der beiden Betrachtungsweisen ist evident" (p. 643). He aims at a derivation free of inner contradiction, "an der es bisher, streng genommen, fehlte" (p. 643). He says it is probably not the only one or the best one (p. 643).

Symbols: f electric moment; K, L constants of the oscillator (1)-(2); E_z field; nu_0 own frequency (3); A_n, B_n Fourier coefficients, period T-gothic (5); omega, omega_0; tau absorption interval (9); J_nu intensity (17); eta PROBABILITY of emission at U = n epsilon (as July); p proportionality factor (19); P_n (20); tau_1 time to absorb one epsilon (28); e, m electron charge and mass (32).

Assumptions (p. 643-645):
(a) cavity with mirror walls and many resting oscillators of one frequency, too far apart to act on each other directly;
(b) the radiation damping term is DELETED: K f + L f'' = E_z (4). He says this contradicts classical electron theory, only inside or at the surface of the oscillator (p. 644);
(c) emission only at an instant when U = n h nu_0; whether it emits is left to chance; the causes are hidden (p. 644; he compares chemical reactions and radioactive decay);
(d) then the WHOLE U is emitted and U starts again at 0 (p. 644-645);
(e) NEW against July: "Das Verhältnis der Wahrscheinlichkeit, daß keine Emission stattfindet, zu der Wahrscheinlichkeit, daß Emission stattfindet, ist proportional der Intensität der den Oszillator erregenden Schwingung." (p. 645), i.e. (1-eta)/eta = p J (19);
(f) p is fixed by the classical (Rayleigh) law at large intensity (p. 645, 652).
Assumption (e) is the "new physical hypothesis" that the July paper said was needed.

Chain: (1)-(8) solution of (4) from rest; (9)-(16) with estimates of the three integrals: absorbed energy in tau = (J_0/4L) tau; (18) dU/dt = J_0/4L. (20) P_n = (1-eta)^n eta. (21) U-bar = sum P_n (n + 1/2) epsilon = (1/eta - 1/2) epsilon. (22) U-bar = (pJ + 1/2) epsilon. (23) p = 3 c^3/(32 pi^2 h nu^3). (24) 1/eta = 1 + pJ. Entropy S_N = -kN sum P_n ln P_n (cites July, eq. 23). dS/dU = 1/T gives (25) U-bar = (h nu/2)(e^{h nu/kT} + 1)/(e^{h nu/kT} - 1). (26) J = (32 pi^2 h nu^3/3c^3)/(e^{h nu/kT} - 1). (27) J = 4 pi u/3, so u = (8 pi h nu^3/c^3)/(e^{h nu/kT} - 1) (agent's step).
Check by a PhD reader: every step is on the page. The estimates (13)-(16) use large omega_0 tau and replace A_n^2, B_n^2 by their means near omega_0.

Zero-point energy, verbatim p. 653: "Für T = 0 wird J = 0 und u = 0, aber U-bar = h nu/2. Dieser von der Temperatur unabhängige Energierest gehört also zur „latenten“ Energie, welche nicht zur Wärmekapazität, wohl aber zur trägen (und ponderablen) Masse beiträgt und auch die Quelle der radioaktiven Wirkungen bildet." ([U-bar stands for the printed barred U.] He cites his own 1907/1908 work on latent energy.) This says more than February: the residue has inertia and weight and feeds radioactivity.

Numbers (p. 654-655; script planck_second.py): (29) emissions per second N eta/tau_1 = (8 pi^2 nu^2/3 c^3 L) e^{-h nu/kT} N; (30) mean accumulation time (3c^3 L/8 pi^2 nu^2) e^{h nu/kT}. With L = m/e^2, e/m = 1,77 x 10^7 c (Bestelmeyer), e = 4,69 x 10^-10, c = 3 x 10^10, k = 1,35 x 10^-16, h = 6,55 x 10^-27: undisturbed oscillations 1,37 x 10^7 lambda e^{14600/(lambda T)} (33); emissions per second (2,18 x 10^7/lambda^2) e^{-14600/(lambda T)} (34); accumulation time 4,58 x 10^-8 lambda^2 e^{14600/(lambda T)} s (35), lambda in micrometres. Script recomputes all three prefactors and they agree with the print.
Open points he names (p. 655-656): the emitted wavelengths; a link of each emission with an electron given off or taken up; oscillators in matter are neither linear nor independent.

Use of work: Planck (own papers of 3 Feb and 13 July 1911, footnotes p. 652); Rayleigh law; Bestelmeyer's e/m.

## Comparison of the four forms (agent)

| | Feb 1911 | July 1911 | Report (Brussels) | Jan 1912 |
|---|---|---|---|---|
| Absorption | continuous, classical damped oscillator | continuous | continuous | continuous, radiation damping deleted |
| Emission | one quantum, rate eta n dt, any time | whole n epsilon, only at U = n epsilon, probability eta | multiples of h nu; February picture; cites both papers | as July |
| U-bar | h nu/2 + h nu/(e^x - 1) | same | same, stated, not derived | same |
| Link to radiation | from classical limit, eta = 2 sigma nu | missing, needs new hypothesis | u = (8 pi nu^2/c^3)(E-bar - epsilon/2), not derived | (1-eta)/eta = pJ, p from classical limit |
| Entropy | counting W = (N+P)!/(N!P!) | -k sum P ln P | | -k sum P ln P |
x = h nu/kT.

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

## K. Ledger entries

All quotes IMG. All translations by the agent. Type D = document of the time.

### L39-R01
- claim: Planck read the new radiation hypothesis to the German Physical Society on 3 February 1911.
- class: date
- source: M. Planck, "Eine neue Strahlungshypothese", Verh. Dtsch. Phys. Ges. 13, 1911 (read 3 February 1911); first printing; p. 138 (leaf 155).
- type: D
- quote: "Vorgetragen in der Sitzung vom 3. Februar 1911."
- translation: "Read at the sitting of 3 February 1911." (translation by the agent)
- edition opened: https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13, p. 138 (leaf 155), IMG
- note: Issue date of the number not seen.

### L39-R02
- claim: Planck's note on quantum emission belongs to the Berlin Academy sitting of 13 July 1911.
- class: date
- source: M. Planck, "Zur Hypothese der Quantenemission", Sitzungsber. Berlin, 1911 (sitting of 13 July 1911); first printing; p. 724 (leaf 20).
- type: D
- quote: "Gesammtsitzung vom 13. Juli 1911"
- translation: "Plenary sitting of 13 July 1911." (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deutsch, p. 724 (leaf 20), IMG
- note: Running head. Issue date not seen.

### L39-R03
- claim: Planck signed the Annalen memoir in Berlin in December 1911; the journal received it on 14 January 1912.
- class: date
- source: M. Planck, "Über die Begründung des Gesetzes der schwarzen Strahlung", Ann. Phys. (4) 37, 1912; first printing; p. 656 (leaf 59).
- type: D
- quote: "Berlin, Dezember 1911. / (Eingegangen 14. Januar 1912.)"
- translation: "Berlin, December 1911. (Received 14 January 1912.)" (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1912_37_4, p. 656 (leaf 59), IMG
- note: none

### L39-R04
- claim: An extract of that memoir was presented to the German Physical Society on 12 January 1912.
- class: date
- source: M. Planck, "Über die Begründung des Gesetzes der schwarzen Strahlung", Ann. Phys. (4) 37, 1912; first printing; p. 642 (leaf 45).
- type: D
- quote: "Im Auszug vorgelegt in der Deutschen Physikalischen Gesellschaft, Sitzung vom 12. Januar 1912."
- translation: "Presented in extract at the sitting of 12 January 1912." (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1912_37_4, p. 642 (leaf 45), IMG
- note: The presentation date is two days before the printed receipt date.

### L39-R05
- claim: Poincaré's note on the quanta belongs to the Academy sitting of 4 December 1911.
- class: date
- source: H. Poincaré, "Sur la théorie des quanta", Comptes rendus 153, 1911 (sitting of 4 December 1911); first printing; p. 1103 (leaf 1113).
- type: D
- quote: "SÉANCE DU LUNDI 4 DÉCEMBRE 1911."
- translation: "Sitting of Monday 4 December 1911." (translation by the agent)
- edition opened: https://archive.org/details/comptesrendusheb153acad, p. 1103 (leaf 1113), IMG
- note: The chapter entry names 1912 only.

### L39-R06
- claim: Poincaré's long memoir was printed in the January 1912 number.
- class: date
- source: H. Poincaré, "Sur la théorie des quanta", J. de Phys. (5) 2, January 1912; first printing; p. 17 (PDF page 13).
- type: D
- quote: "J. de Phys., 5e série, t. II. (Janvier 1912.)"
- translation: "J. de Phys., 5th series, vol. II (January 1912)." (translation by the agent)
- edition opened: https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1912jp.pdf, p. 17 (PDF page 13), IMG
- note: Signature line. Day of issue not seen.

### L39-R07
- claim: Planck names Lorentz's criticism in particular as a ground of the new hypothesis.
- class: motive
- source: M. Planck, "Eine neue Strahlungshypothese", Verh. Dtsch. Phys. Ges. 13, 1911 (read 3 February 1911); first printing; p. 139 (leaf 156).
- type: D
- quote: "Ich habe mir dieselbe gebildet zum Teil auf Grund der von anderen Forschern an meiner Theorie geübten Kritiken, von denen ich hier besonders die jüngste von H. A. Lorentz hervorhebe"
- translation: "I formed it partly on the basis of criticisms of my theory by other researchers, of which I single out the recent one by H. A. Lorentz." (translation by the agent)
- edition opened: https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13, p. 139 (leaf 156), IMG
- note: Use of work (Phys. ZS. 11, 1248, 1910; not opened). Not a tie.

### L39-R08
- claim: In February 1911 Planck judged that absorption must be treated as continuous.
- class: content of a paper
- source: M. Planck, "Eine neue Strahlungshypothese", Verh. Dtsch. Phys. Ges. 13, 1911 (read 3 February 1911); first printing; p. 142 (leaf 159).
- type: D
- quote: "Diese Erwägungen legen, wie mir scheint, die Auffassung nahe, den Vorgang der Absorption doch als einen vollkommen stetig verlaufenden anzusehen"
- translation: "These considerations suggest, it seems to me, that absorption be regarded as completely continuous." (translation by the agent)
- edition opened: https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13, p. 142 (leaf 159), IMG
- note: Quote is the start of a longer sentence.

### L39-R09
- claim: In February 1911 Planck states that the residual energy h nu/2 stays at absolute zero.
- class: content of a paper
- source: M. Planck, "Eine neue Strahlungshypothese", Verh. Dtsch. Phys. Ges. 13, 1911 (read 3 February 1911); first printing; p. 145 (leaf 162).
- type: D
- quote: "Denn für T = 0 wird U nicht gleich 0, sondern gleich hν/2. Diese Restenergie verbleibt einem Oszillator im Mittel auch noch beim absoluten Nullpunkt der Temperatur."
- translation: "For T = 0, U does not become 0 but h nu/2. On average this residual energy stays with an oscillator even at absolute zero." (translation by the agent)
- edition opened: https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13, p. 145 (leaf 162), IMG
- note: Model of the time. Keep apart from the modern zero-point energy.

### L39-R10
- claim: Planck states that specific heats cannot decide between the old and the new expression for U.
- class: content of a paper
- source: M. Planck, "Eine neue Strahlungshypothese", Verh. Dtsch. Phys. Ges. 13, 1911 (read 3 February 1911); first printing; p. 146 (leaf 163).
- type: D
- quote: "Die Messung der spezifischen Wärme liefert aber keine Entscheidung zwischen den Formeln 11) und 19)"
- translation: "Measurement of specific heat gives no decision between formulas 11) and 19)." (translation by the agent)
- edition opened: https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13, p. 146 (leaf 163), IMG
- note: none

### L39-R11
- claim: Planck says in July 1911 that he cannot see how the oscillator of the first hypothesis absorbs at low temperature.
- class: content of a paper
- source: M. Planck, "Zur Hypothese der Quantenemission", Sitzungsber. Berlin, 1911 (sitting of 13 July 1911); first printing; p. 723 (leaf 19).
- type: D
- quote: "Indes scheinen mir der Durchführung dieser Hypothese unüberwindliche Schwierigkeiten entgegenzustehen"
- translation: "Insuperable difficulties seem to me to stand against carrying out this hypothesis." (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deutsch, p. 723 (leaf 19), IMG
- note: none

### L39-R12
- claim: The July 1911 assumptions do not give the radiation law without a further hypothesis.
- class: content of a paper
- source: M. Planck, "Zur Hypothese der Quantenemission", Sitzungsber. Berlin, 1911 (sitting of 13 July 1911); first printing; p. 731 (leaf 27).
- type: D
- quote: "Eine solche läßt sich aber aus den bisher gemachten Annahmen nicht ableiten, sondern muß durch eine neue physikalische Hypothese eingeführt werden."
- translation: "Such a relation cannot be derived from the assumptions made so far; a new physical hypothesis must introduce it." (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deutsch, p. 731 (leaf 27), IMG
- note: Supplied in the January 1912 memoir.

### L39-R13
- claim: Planck states that the old derivation contains an evident contradiction.
- class: content of a paper
- source: M. Planck, "Über die Begründung des Gesetzes der schwarzen Strahlung", Ann. Phys. (4) 37, 1912; first printing; p. 643 (leaf 46).
- type: D
- quote: "Der Widerspruch der beiden Betrachtungsweisen ist evident"
- translation: "The contradiction between the two ways of treatment is evident." (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1912_37_4, p. 643 (leaf 46), IMG
- note: Statement about Planck's own earlier derivation.

### L39-R14
- claim: In January 1912 Planck gives the h nu/2 residue inertial and ponderable mass and makes it the source of radioactive effects.
- class: content of a paper
- source: M. Planck, "Über die Begründung des Gesetzes der schwarzen Strahlung", Ann. Phys. (4) 37, 1912; first printing; p. 653 (leaf 56).
- type: D
- quote: "welche nicht zur Wärmekapazität, wohl aber zur trägen (und ponderablen) Masse beiträgt und auch die Quelle der radioaktiven Wirkungen bildet."
- translation: "which does not add to the heat capacity, but does add to inertial (and ponderable) mass and is also the source of radioactive effects." (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1912_37_4, p. 653 (leaf 56), IMG
- note: A model claim of 1912, later dropped or changed; date of change not researched.

### L39-R15
- claim: Planck says in the report that no theoretical interpretation of the radiation laws so far is satisfactory.
- class: quote
- source: M. Planck, "La loi du rayonnement noir et l'hypothèse des quantités élémentaires d'action", same volume, 1912; first printing of the French text; p. 114 (leaf 130).
- type: D
- quote: "Si l'on considère le résultat général des efforts tentés jusqu'ici pour interpréter théoriquement les lois du rayonnement, on ne peut, en aucune façon, le considérer comme satisfaisant."
- translation: "If one considers the general result of the efforts so far to interpret the radiation laws, one can in no way regard it as satisfactory." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 114 (leaf 130), IMG
- note: none

### L39-R16
- claim: The report credits Rayleigh, then Lorentz, then Jeans for the classical law.
- class: content of a paper
- source: M. Planck, "La loi du rayonnement noir et l'hypothèse des quantités élémentaires d'action", same volume, 1912; first printing of the French text; p. 94 (leaf 110).
- type: D
- quote: "donnée d'abord par Lord Rayleigh, puis démontrée par H.-A. Lorentz pour les grandes longueurs d'onde, et par J.-H. Jeans pour toutes les longueurs d'onde"
- translation: "given first by Lord Rayleigh, then proved by H. A. Lorentz for long waves and by J. H. Jeans for all wavelengths." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 94 (leaf 110), IMG
- note: Use of work.

### L39-R17
- claim: Lorentz reports a factor in the free-electron calculation that they could not explain.
- class: quote
- source: H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie" and its discussion, in La théorie du rayonnement et les quanta (Langevin, de Broglie, eds.), Paris, Gauthier-Villars, 1912; first printing; p. 38 (leaf 54).
- type: D
- quote: "Le facteur 5/4, par lequel le résultat se distingue de cette valeur, provient probablement d'une erreur de calcul, mais il m'a été impossible de la trouver."
- translation: "The factor 5/4 by which the result differs from that value probably comes from a calculation error, but I could not find it." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 38 (leaf 54), IMG
- note: The agent's location of the error (eq. 39) was tested by a second route on 2026-12-22 (part A, "Second check"): the coefficient is confirmed as 5 times too large; where the error entered is not known.

### L39-R18
- claim: Warburg concludes that the measurements do not disagree with Planck's formula and do not fully verify it.
- class: content of a paper
- source: E. Warburg, "Vérification expérimentale de la formule de Planck pour le rayonnement du corps noir", same volume, 1912; first printing; p. 85 (leaf 101).
- type: D
- quote: "les recherches effectuées jusqu'ici ne sont pas en désaccord avec la formule de Planck mais qu'elles n'en ont pas fourni non plus une vérification complète"
- translation: "the studies so far do not disagree with Planck's formula but have not fully verified it either." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 85 (leaf 101), IMG
- note: c varies between 14200 and 14600.

### L39-R19
- claim: Rubens states that the long-wave data support the quantum theory less than Wien's formula was supported at small lambda T.
- class: content of a paper
- source: H. Rubens, "Vérification de la formule du rayonnement de Planck dans le domaine des grandes longueurs d'onde", same volume, 1912; first printing; p. 91 (leaf 107).
- type: D
- quote: "On ne peut cependant pas tirer de là, comme l'a fait remarquer M. Warburg, dans son Rapport, des conclusions aussi favorables à la théorie des quanta"
- translation: "One cannot, however, draw from this, as Mr Warburg remarked, conclusions as favourable to the quantum theory." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 91 (leaf 107), IMG
- note: Quote is the start of a longer sentence.

### L39-R20
- claim: Van der Waals junior told Lorentz privately of an objection to the statistical proof.
- class: tie
- source: H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie" and its discussion, in La théorie du rayonnement et les quanta (Langevin, de Broglie, eds.), Paris, Gauthier-Villars, 1912; first printing; p. 29 (leaf 45).
- type: D
- quote: "M. van der Waals junior a eu l'obligeance, il y a déjà quelque temps, de me faire observer que"
- translation: "Mr van der Waals junior was kind enough, some time ago, to point out to me that" (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 29 (leaf 45), IMG
- note: Date of the remark not given.

### L39-R21
- claim: Lorentz had earlier discussed with Langevin a mechanism with moving electrons that Langevin had also thought of.
- class: tie
- source: H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie" and its discussion, in La théorie du rayonnement et les quanta (Langevin, de Broglie, eds.), Paris, Gauthier-Villars, 1912; first printing; p. 40 (leaf 56).
- type: D
- quote: "L'auteur en a parlé autrefois avec M. Langevin qui avait eu la même idée. Mais cela n'aboutit à rien."
- translation: "The author once spoke of it with Mr Langevin, who had had the same idea. But it leads nowhere." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 40 (leaf 56), IMG
- note: Date not given. 'L'auteur' is Lorentz.

### L39-R22
- claim: Rayleigh wrote to Nernst, for the conference, that he did not like Planck's solution.
- class: tie
- source: Lord Rayleigh, "Lettre de Lord Rayleigh" and its discussion, same volume, 1912; first printing of this French text; p. 49 (leaf 65).
- type: D
- quote: "Mais je dois avouer que je n'aime pas cette solution de la difficulté."
- translation: "But I must confess that I do not like this solution of the difficulty." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 49 (leaf 65), IMG
- note: Letter headed 'Cher Professeur Nernst', no date. It answers an invitation.

### L39-R23
- claim: Nernst answered Rayleigh's question about very slow equilibrium with specific-heat and mineral evidence; Rayleigh was absent.
- class: content of a paper
- source: Lord Rayleigh, "Lettre de Lord Rayleigh" and its discussion, same volume, 1912; first printing of this French text; p. 51 (leaf 67).
- type: D
- quote: "c'est bien peu probable"
- translation: "that is very improbable." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 51 (leaf 67), IMG
- note: Answer to the letter, not an exchange in person. Short quote; argument in part B.

### L39-R24
- claim: Poincaré asked Warburg's session whether the newest Planck formula reduces the discrepancies, and Planck answered that the two give the same predictions.
- class: tie
- source: E. Warburg, "Vérification expérimentale de la formule de Planck pour le rayonnement du corps noir", same volume, 1912; first printing; p. 86 (leaf 102).
- type: D
- quote: "Ces divergences seraient-elles atténuées en prenant la dernière formule de M. Planck? / Il n'y a aucune différence entre les résultats expérimentaux prévus par les deux formules."
- translation: "Would these discrepancies be reduced with Mr Planck's latest formula? / There is no difference between the experimental results predicted by the two formulas." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 86 (leaf 102), IMG
- note: Poincaré - Planck, in person.

### L39-R25
- claim: Wien says that Wien prompted Baisch's measurement at small lambda T.
- class: act
- source: E. Warburg, "Vérification expérimentale de la formule de Planck pour le rayonnement du corps noir", same volume, 1912; first printing; p. 86 (leaf 102).
- type: D
- quote: "j'ai provoqué ce travail"
- translation: "I prompted this work." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 86 (leaf 102), IMG
- note: Tie Wien - Baisch (Baisch worked in Wien's laboratory, p. 82).

### L39-R26
- claim: Lorentz answered Brillouin, and Poincaré added that all classical theories lead to the same result.
- class: tie
- source: H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie" and its discussion, in La théorie du rayonnement et les quanta (Langevin, de Broglie, eds.), Paris, Gauthier-Villars, 1912; first printing; p. 41 (leaf 57).
- type: D
- quote: "Les anciennes théories sont, par définition, celles qui admettent sans restriction les équations de Hamilton; le raisonnement de M. Lorentz montre qu'elles conduisent toutes au même résultat."
- translation: "The old theories are by definition those that admit Hamilton's equations without restriction; Mr Lorentz's reasoning shows that they all lead to the same result." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 41 (leaf 57), IMG
- note: Poincaré - Brillouin - Lorentz.

### L39-R27
- claim: Langevin asked whether two of Lorentz's formulas were published; Lorentz had not published them.
- class: tie
- source: H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie" and its discussion, in La théorie du rayonnement et les quanta (Langevin, de Broglie, eds.), Paris, Gauthier-Villars, 1912; first printing; p. 44 (leaf 60).
- type: D
- quote: "M. LORENTZ n'a pas publié ces calculs. Il espère revenir sur cette question."
- translation: "Mr Lorentz has not published these calculations. They hope to return to this question." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 44 (leaf 60), IMG
- note: Printed in the third person.

### L39-R28
- claim: Einstein said that neither Langevin's nor Planck's considerations solve the question of the free electron.
- class: tie
- source: H.-A. Lorentz, "Sur l'application au rayonnement du théorème de l'équipartition de l'énergie" and its discussion, in La théorie du rayonnement et les quanta (Langevin, de Broglie, eds.), Paris, Gauthier-Villars, 1912; first printing; p. 48 (leaf 64).
- type: D
- quote: "A mon avis, et sur ce terrain, ni les considérations de M. Langevin, ni celles de M. Planck ne résolvent la question."
- translation: "In my opinion, on this ground, neither Mr Langevin's considerations nor Mr Planck's solve the question." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 48 (leaf 64), IMG
- note: In person.

### L39-R29
- claim: Einstein objected that Planck used a probability without a physical definition.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 115 (leaf 131).
- type: D
- quote: "Il paraît un peu choquant d'appliquer l'équation de Boltzmann comme M. Planck le veut, en introduisant une probabilité W sans en donner une définition physique."
- translation: "It seems a little shocking to apply Boltzmann's equation as Mr Planck wishes, introducing a probability W without giving a physical definition of it." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 115 (leaf 131), IMG
- note: Step-5 quote confirmed.

### L39-R30
- claim: Planck answered Einstein that no generally valid physical definition can yet be given.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 115 (leaf 131).
- type: D
- quote: "Il serait sans doute désirable qu'on puisse donner de la probabilité thermodynamique une définition physique valable dans tous les cas, mais il n'est effectivement pas possible d'en trouver une dans l'état actuel de nos connaissances."
- translation: "It would no doubt be desirable to give thermodynamic probability a physical definition valid in all cases, but it is in fact not possible to find one in the present state of our knowledge." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 115 (leaf 131), IMG
- note: Step-5 quote confirmed.

### L39-R31
- claim: Jeans asked Planck whether the theory needs an element of action for the ether, and Planck answered no for propagation and yes for absorption and emission.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 118 (leaf 134).
- type: D
- quote: "La théorie n'exige-t-elle pas l'existence d'un élément d'action pour l'éther aussi bien que pour la matière? / [p. 119] la question de cette existence doit être résolue par la négative. Mais si elle signifie que cet élément d'action intervient dans les lois de l'absorption ou de l'émission du rayonnement électromagnétique par la matière, on doit répondre affirmativement."
- translation: "Does the theory not require an element of action for the ether as well as for matter? / the question must be answered in the negative. But if it means that this element acts in the laws of absorption or emission by matter, one must answer yes." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 118 (leaf 134), IMG
- note: Planck's answer is on leaf 135.

### L39-R32
- claim: Poincaré added a note that in Planck's use the probability is zero except at isolated points.
- class: content of a paper
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 118 (leaf 134).
- type: D
- quote: "la probabilité est nulle partout, sauf en certains points isolés; elle est la même en ces divers points isolés et il y a un seul point dans chaque domaine. (Note de M. Poincaré.)"
- translation: "the probability is zero everywhere except at certain isolated points; it is the same at these points, and there is one point in each cell." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 118 (leaf 134), IMG
- note: Added note; time of writing not stated.

### L39-R33
- claim: Poincaré objected that the quanta cannot hold on any axes for a resonator with three degrees of freedom, and Planck answered that no such hypothesis existed yet.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 120 (leaf 136).
- type: D
- quote: "cela est impossible. / Une hypothèse des quanta pour plusieurs degrés de liberté n'a pas encore été formulée, mais je ne crois nullement impossible d'y parvenir."
- translation: "that is impossible. / A quantum hypothesis for several degrees of freedom has not yet been formulated, but I do not think it at all impossible to reach one." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 120 (leaf 136), IMG
- note: In person.

### L39-R34
- claim: Wien and Planck disagreed on whether coupled oscillators can remove the accumulation-time difficulty.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 126 (leaf 142).
- type: D
- quote: "on ne peut pas dire que le développement de cette théorie soit impossible / Je ne pense pas qu'il soit possible d'éviter la difficulté de l'absorption d'un quantum d'énergie tout entier"
- translation: "one cannot say that the development of this theory is impossible / I do not think it possible to avoid the difficulty of the absorption of a whole quantum of energy." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 126 (leaf 142), IMG
- note: The first quote is Wien, the second Planck.

### L39-R35
- claim: Marie Curie asked whether emission is instantaneous, and Lorentz answered that it can last many vibrations.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 128 (leaf 144).
- type: D
- quote: "M. Planck suppose-t-il que l'émission d'un élément d'énergie se fait de manière instantanée? / L'émission peut avoir lieu pendant un grand nombre de vibrations."
- translation: "Does Mr Planck suppose that an element of energy is emitted instantaneously? / Emission can take place during a large number of vibrations." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 128 (leaf 144), IMG
- note: In person.

### L39-R36
- claim: Nernst asked Planck whether the new hypothesis gives solids a vapour pressure at absolute zero, and Planck answered no.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 129 (leaf 145).
- type: D
- quote: "La nouvelle hypothèse de M. Planck ne rendrait-elle pas nécessaire que les atomes soient encore en mouvement au zéro absolu / La tension de vapeur devrait être nulle au zéro absolu, même si les atomes conservent de l'énergie"
- translation: "Would Mr Planck's new hypothesis not require the atoms still to move at absolute zero / The vapour pressure should be zero at absolute zero, even if the atoms keep energy." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 129 (leaf 145), IMG
- note: Step-5 quote confirmed (leaf 145).

### L39-R37
- claim: Kamerlingh Onnes said that the predicted vanishing of mercury's resistance would be hard to explain with the new formula.
- class: quote
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 130 (leaf 146).
- type: D
- quote: "Le phénomène serait difficile à expliquer avec la nouvelle formule."
- translation: "The phenomenon would be hard to explain with the new formula." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 130 (leaf 146), IMG
- note: Page range of the remark 129-130.

### L39-R38
- claim: Lorentz and Planck agreed in principle that h may follow from e and the speed of light or the reverse.
- class: tie
- source: Discussion of Planck's report, same volume, 1912; edited text; first printing; p. 131 (leaf 147).
- type: D
- quote: "Je ne puis, en principe, qu'être d'accord sur ce point"
- translation: "In principle I can only agree on this point." (translation by the agent)
- edition opened: https://archive.org/details/lathoriedurayo00inst, p. 131 (leaf 147), IMG
- note: Planck's words, answering Lorentz.

### L39-R39
- claim: Nernst's suggestions at Brussels made Poincaré undertake the work.
- class: motive
- source: H. Poincaré, "Sur la théorie des quanta", J. de Phys. (5) 2, January 1912; first printing; p. 5 (PDF page 1).
- type: D
- quote: "Ce sont ces suggestions de M. Nernst qui m'ont déterminé à entreprendre ce travail, et je dois dire tout de suite que j'ai été conduit à répondre négativement à la question posée par l'éminent physicien."
- translation: "It is these suggestions of Mr Nernst that made me undertake this work, and I must say at once that I was led to answer No to the question put by the eminent physicist." (translation by the agent)
- edition opened: https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1912jp.pdf, p. 5 (PDF page 1), IMG
- note: Also a tie in person Nernst - Poincaré ("lors du récent Congrès de Bruxelles, M. Nernst m'avait communiqué certaines suggestions").

### L39-R40
- claim: Poincaré states that he looked for other hypotheses giving Planck's law and found a negative result.
- class: act
- source: H. Poincaré, "Sur la théorie des quanta", Comptes rendus 153, 1911 (sitting of 4 December 1911); first printing; p. 1103 (leaf 1113).
- type: D
- quote: "J'ai donc cherché, si l'on ne pouvait pas rendre compte de la loi de Planck par d'autres hypothèses et je suis arrivé à un résultat négatif."
- translation: "So I looked for whether Planck's law could not be explained by other hypotheses, and I reached a negative result." (translation by the agent)
- edition opened: https://archive.org/details/comptesrendusheb153acad, p. 1103 (leaf 1113), IMG
- note: The note does not name Nernst.

### L39-R41
- claim: Poincaré states that the quantum hypothesis is the only one that leads to Planck's law.
- class: content of a paper
- source: H. Poincaré, "Sur la théorie des quanta", Comptes rendus 153, 1911 (sitting of 4 December 1911); first printing; p. 1107 (leaf 1117).
- type: D
- quote: "L'hypothèse des quanta est donc la seule qui conduise à la loi de Planck."
- translation: "The quantum hypothesis is therefore the only one that leads to Planck's law." (translation by the agent)
- edition opened: https://archive.org/details/comptesrendusheb153acad, p. 1107 (leaf 1117), IMG
- note: Exact theorem under assumptions P1-P4.

### L39-R42
- claim: Poincaré states that a finite total radiation forces discontinuities like those of the quantum hypothesis.
- class: content of a paper
- source: H. Poincaré, "Sur la théorie des quanta", J. de Phys. (5) 2, January 1912; first printing; p. 29 (PDF page 25).
- type: D
- quote: "Donc, quelle que soit la loi du rayonnement, si l'on suppose que le rayonnement total est fini, on sera conduit à une fonction w présentant des discontinuités analogues à celles que donne l'hypothèse des quanta."
- translation: "So, whatever the radiation law, if one supposes the total radiation finite, one is led to a function w with discontinuities like those of the quantum hypothesis." (translation by the agent)
- edition opened: https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1912jp.pdf, p. 29 (PDF page 25), IMG
- note: Also under Wien's law and Planck's relation u = K nu^2 Y.

### L39-R43
- claim: Poincaré judged Planck's second theory less well confirmed than the first by this analysis.
- class: content of a paper
- source: H. Poincaré, "Sur la théorie des quanta", Comptes rendus 153, 1911 (sitting of 4 December 1911); first printing; p. 1108 (leaf 1118).
- type: D
- quote: "Cette seconde théorie est donc moins bien confirmée que la première par l'analyse qui précède."
- translation: "This second theory is therefore less well confirmed than the first by the preceding analysis." (translation by the agent)
- edition opened: https://archive.org/details/comptesrendusheb153acad, p. 1108 (leaf 1118), IMG
- note: Judgement in print; no printed answer was looked for.

## L. Page maps of the 1911-1912 papers (all IMG; equations are in parts G-J)

**Planck, February 1911** (leaf = p. + 17). 138 first theory, h = 6,55 x 10^-27. 139 doubts, Lorentz named, J, (1). 140 (2)-(6). 141 (7)-(12). 142 difficulty of finite absorption time; absorption continuous. 143 emission law (13), (14). 144 balance, rho-bar = eps/2, (15), (16). 145 (17)-(19), zero-point residue. 146 specific heats, Stark. 147 electrons, photoeffect. 148 radioactivity, open problem.

**Planck, July 1911** (leaf = p. - 704). 723 difficulty. 724 February law gives cells unequal to quanta; (1). 725 new law, figure, (2)-(4). 726 (5)-(9). 727 (10)-(15). 728 (16)-(22). 729 (23)-(25). 730 (26)-(32). 731 radiation law needs a new hypothesis.

**Planck, January 1912** (leaf = p. - 597). 642 (1), (2). 643 (3), purpose, section 2. 644 (4), emission only at n eps. 645 emission law in words, section 3. 646 (5)-(9). 647 (10), (11). 648 (12), integrals J1, J2, J3. 649 (13)-(16). 650 (17), (18). 651 (19), (20). 652 (21)-(24), entropy. 653 (25)-(27), T = 0, section 5. 654 (28)-(31). 655 (32)-(35), numbers. 656 open points, signature, receipt.

**Poincaré, note** (leaf = p. + 10). 1103 motive, (1). 1104 (2), model of collisions. 1105 M, X, Y, large numbers. 1106 F(Y), Planck case, (3) inversion. 1107 X = 1/alpha, Y = -Phi'/Phi, theorem 1. 1108 finite radiation, second theory.

**Poincaré, memoir** (PDF page = p. - 4). 5 motive, Nernst. 6 two exchange mechanisms. 7 (1), (2). 8 Hamilton, section 2. 9 (3), (4). 10 W depends on the energies only. 11 (5), section 3. 12-13 factorization, (6). 13-14 (7), (8). 15-16 (9), (10), case eta^m. 17-18 only case of exact independence. 19-20 (11)-(14). 21-23 quanta and Stirling, Planck's law. 23-26 (15)-(17), (15 bis), (16 bis), (11 bis), (12 bis). 27 theorem 1; limit Phi(infinity). 28 Wien, (18). 29 theorem 2. 30 second theory. 31-33 restrictive assumptions removed. 34 second article promised.

## M. Inputs from other persons (cited pages NOT opened)
| Used by | Datum or result | Citation as printed |
|---|---|---|
| Lorentz p. 36 | fluctuation method | Einstein and Hopf, Ann. der Phys. 33, 1910, 1105 |
| Lorentz p. 31 | non-Hamiltonian remark | Mc Laren, Phil. Mag. (6) 21, 1911, 15 |
| Warburg p. 80-83 | c2 values | Wanner, Lummer-Pringsheim, Paschen, Holborn-Valentiner, Day-Sosman, Baisch, Coblentz (part C) |
| Warburg p. 84 | values of e | Rutherford-Geiger, Regener, Millikan, Perrin; Kurlbaum's sigma (not printed) |
| Rubens p. 87-90 | residual rays | Beckmann 1898; Rubens-Kurlbaum 1900, 1901 |
| Planck report p. 107 | S100 - S0, lambda_max T | Kurlbaum; Lummer-Pringsheim |
| Planck 1912 p. 655 | e/m = 1,77 x 10^7 c | Bestelmeyer, Ann. d. Phys. 35, p. 928, 1911 |
| Poincaré p. 28 | u = K nu^2 Y | Planck, Sitzungsber. 1899, p. 461; Physik. Zeitschrift 1900-1901 |

## N. Episode proposals
1. **A new hypothesis, then a changed one.** Situation: Planck reads it on 3 February 1911 (Verh. 13, p. 138). Work: continuous absorption, emission by quanta, residue h nu/2 (p. 142-146). Consequence: the Academy note of 13 July 1911 changes the emission law (p. 723-731).
2. **A question from Nernst, a theorem from Poincaré.** Situation: at Brussels Nernst tells Poincaré the suggestions (memoir p. 5); Poincaré questions Planck (report discussion, p. 116-128). Work: the two theorems. Consequence: note of 4 December 1911; memoir in January 1912.
3. **The report and the memoir.** Situation: Planck states the second theory without a derivation and answers Einstein and Nernst (p. 93-132). Work: the January memoir derives U and the radiation law. Consequence: signed December 1911, presented 12 January 1912. No document read here says that the discussion caused a change in the memoir.

## O. Not found, not legible, not opened
- German edition (Eucken 1914): not opened (REC). HathiTrust was not requested. Task room reports: no open readable copy found so far; only the table of contents, with German page numbers, at https://d-nb.info/365613061/04 (not opened by this task). Do not quote German text from it.
- Issue dates of Verh. DPG 13 Nr. 3, of the Academy Stück and of the Annalen Heft: not on the pages read.
- Translators of the French texts: not named on the pages read.
- Dates of the Brussels meeting: not read on the pages of this task (task room).
- Rayleigh's letter has no date. Lorentz's calculations for (38)-(40) were not published (p. 44).
- Poincaré's promised second article and any printed answer by Planck to the note: not searched.
- Poincaré, Oeuvres vol. 9, and the HAL copy: not opened.
- The cited pages in part M: not opened. Rayleigh's 1900 paper at the page that the letter cites: not opened.
- No text was illegible. Faint digits of one Jeans reference are marked in part A.

## P. Sites and tools
- archive.org page images: opened, HTTP 200: lathoriedurayo00inst, verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-13, sitzungsberichte1911deutsch, sim_annalen-der-physik_1912_37_4, comptesrendusheb153acad. The second Solvay scan was not used.
- henripoincarepapers.univ-nantes.fr: PDF of the memoir, HTTP 200. Exa search: one query (located the memoir).
- No site refused a request in this task.
- advisor tool: rate-limited; no review.
- Check scripts in code/ch39/step6-checks/radiation/: lorentz_free_electron.py, warburg_rubens.py, planck_second.py.

