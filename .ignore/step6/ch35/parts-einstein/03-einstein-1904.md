## PART 3. Einstein 1904 (E:Einstein P3)

### 3.1 Head

- Title (p. 354, IMG): "6. Zur allgemeinen molekularen Theorie der Wärme; von A. Einstein."
- Annalen der Physik (4) 14, pp. 354 to 362. First printing.
- Signed (p. 362): "Bern, den 27. März 1904." Received: "(Eingegangen 29. März 1904.)". No reading date.
- Issue: the title leaf in the file sim_annalen-der-physik_1904_14_2 has "(Ausgegeben am 2. Juni 1904.)" (IMG, cover leaf n0).
- Scan: https://archive.org/details/sim_annalen-der-physik_1904_14_2 ; p. 354 = n149, p. 362 = n157 (IMG, all 9 pages read).

### 3.2 Symbol table (new or changed against 1902 and 1903)

| Symbol | Meaning in the paper | Unit | Page | Modern |
|---|---|---|---|---|
| p_1..p_n | ALL "Zustandsvariabeln", which fix the momentary state completely (not only coordinates) | | 355, 357 | phase-space point |
| omega(E) | omega(E) dE... : omega(E) delta E = int_E^{E+delta E} dp_1...dp_n ("etwas abweichend von der zitierten Abhandlung") | 1/energy x phase volume | 355 | density of states |
| kappa | "absolute Konstante" (p. 355), "universelle Konstante" (p. 357) | erg/K | 354-355 | k/2 |
| S | entropy | erg/K | 355 | S |
| W, dW | probability | 1 | 355-356 | P |
| T_0 | temperature of the surroundings | K | 355 | T of bath |
| curly W (printed in Fraktur), W' | joint probability of l heat reservoirs before and after a cycle | 1 | 356-357 | joint weight |
| N | number of real molecules in one "Molekül im Sinne des Chemikers (Äquivalentgewicht bezogen auf 1 g Wasserstoff als Einheit)" | 1 | 358-359 | number per gram-molecule (about Avogadro's number) |
| R | gas constant, 8,31.10^7 | erg/K per gram-molecule | 359 | R |
| L-bar | mean kinetic energy of the centre-of-mass motion of a molecule | erg | 359 | (3/2)kT |
| Ebar, epsilon | mean energy; "Energieschwankung" E - Ebar | erg | 359-360 | U; energy fluctuation |
| c | constant of the Stefan-Boltzmann law in Ebar = c v T^4, 7,06.10^-15 | erg cm^-3 K^-4 | 361 | radiation constant a |
| v | volume of the radiation space | cm^3 | 361 | V |
| lambda_m | wavelength of the energy maximum | cm | 362 | lambda_max |

### 3.3 Page map

**p. 354.** "Im folgenden gebe ich einige Ergänzungen zu einer letztes Jahr von mir publizierten Abhandlung." (footnote 1: A. Einstein, Ann. d. Phys. 11. p. 170. 1903.) "Allgemeine molekulare Wärmetheorie" = a theory resting on the assumptions of section 1 of that paper. Plan of the paper (quote):
> "Zuerst wird ein Ausdruck für die Entropie eines Systems abgeleitet, welcher dem von Boltzmann für ideale Gase gefundenen und von Planck in seiner Theorie der Strahlung vorausgesetzten vollständig analog ist. Dann wird eine einfache Herleitung des zweiten Hauptsatzes gegeben. Hierauf wird die Bedeutung einer universellen Konstanten untersucht, welche in der allgemeinen molekularen Theorie der Wärme eine wichtige Rolle spielt. Schließlich folgt eine Anwendung der Theorie auf die Strahlung schwarzer Körper, wobei sich zwischen der erwähnten, durch die Größen der Elementarquanta der Materie und der Elektrizität bestimmten universellen Konstanten und der Größenordnung der Strahlungswellenlängen, ohne Zuhilfenahme speziellerer Hypothesen, eine höchst interessante Beziehung ergibt."
Section 1, for a system that takes energy only as heat:
  (1) h = (1/2) omega'(E)/omega(E) = 1/(4 kappa T).

**p. 355.** omega defined by omega(E) delta E = int_E^{E+delta E} dp_1...dp_n over all state variables. From (1):
  [355-a] S = int dE/T = 2 kappa log[omega(E)]
("unter Weglassung der willkürlichen Integrationskonstanten"). Claimed also for adiabatic and isopycnic changes; "Der Beweis kann aus der letzten Gleichung von § 6, l. c., geführt werden; ich unterlasse dies". Follows from (1) by integration (own algebra). Gap: the omitted proof of the general case.
Section 2 "Herleitung des zweiten Hauptsatzes". A system in surroundings of temperature T_0 takes T_0 by experience and keeps it; but by the molecular theory this holds "nicht streng, sondern nur mit gewisser — wenn auch für alle der direkten Untersuchung zugänglichen Systeme mit sehr großer — Annäherung."

**p. 356.** After infinite time in the surroundings the probability that the energy lies between E and E + 1:
  [356-a] W = C e^{-E/(2 kappa T_0)} omega(E)   (citing section 3 of 1903)
It is not zero for any E but has a maximum and is very small away from it. The system is called "Wärmereservoir". With [355-a]:
  [356-b] W = C e^{(1/(2 kappa))(S - E/T_0)}.
l reservoirs in the same surroundings:
  (a) curly-W = W_1 W_2 ... W_l = C_1 C_2 ... C_l e^{(1/(2 kappa)) {sum S - sum E / T_0}}.
A machine runs a cycle with them; no heat passes between reservoirs and surroundings or between machine and surroundings. After it: E'_i, S'_i.

**p. 357.**
  b) curly-W' = C_1...C_l e^{(1/(2 kappa))(sum S' - sum E'/T_0)}.
**Assumption (the second law's direction), p. 357:**
> "Nehmen wir nun an, daß nie unwahrscheinlichere Zustände auf wahrscheinlichere folgen, so ist: curly-W' >= curly-W."
With sum E = sum E' (energy principle):
  [357-a] sum S' >= sum S.
Follows. The assumption is stated, not derived; it contradicts the paper's own remark that all E have nonzero probability (p. 356) unless read as an approximation. This is the "zweite Ableitung" that Einstein names in 1910 (see Part 2).
Section 3 "Über die Bedeutung der Konstanten kappa in der kinetischen Atomtheorie". State variables p_1..p_n; contact with a system of relatively infinite energy at T_0:
  [357-b] dW = C e^{-E/(2 kappa T_0)} dp_1 ... dp_n,
"kappa eine universelle Konstante, deren Bedeutung nun untersucht werden soll." The interpretation follows "auf folgendem, aus Boltzmanns Arbeiten über Gastheorie geläufigen Wege". The p_v are taken as x_v y_v z_v and the velocities of point atoms.

**p. 358.** Allowed because sum d phi_v / d p_v = 0 (l. c. section 2).
  [358-a] E = Phi(x_1..z_n) + sum_1^n (m_v/2)(xi_v^2 + eta_v^2 + zeta_v^2).
Mean of (m_v/2)(xi^2+eta^2+zeta^2) in a cell dx_1...dz_n:
  [358-b] Lbar_v = ... = 3 kappa T_0.
Footnote 1: "Vgl. L. Boltzmann, Vorl. über Gastheorie 2. § 42. 1898."
Flag F-misprint (p. 358): in [358-b] as printed (i) the exponents of the velocity Gaussians have no minus sign; (ii) the potential factor is e^{-Phi/(4 kappa T_0)} instead of e^{-Phi/(2 kappa T_0)} (it cancels); (iii) the reduced ratio 3 int m xi^2 e.. / int e.. lacks the factor 1/2 (as printed it would give 6 kappa T_0). The result 3 kappa T_0 is right: variance of xi = 2 kappa T_0/m, so (3/2) m xi^2-bar = 3 kappa T_0 (own algebra, check script).
"Die Größe 3 kappa ist gleich dem Quotienten aus der mittleren lebendigen Kraft eines Atoms in die absolute Temperatur."

**pp. 358-359.** kappa and N. For one gram-equivalent of ideal gas, in g and cm:
  [359-a] p v = R T, R = 8,31.10^7; kinetic theory p v = (2/3) N L-bar; L-bar = L-bar_v. Hence
  [359-b] N . 2 kappa = R.
> "Die Konstante 2 kappa ist also gleich dem Quotienten der Konstanten R in Anzahl der in einem Äquivalent enthaltenen Moleküle. Setzt man mit O. E. Meyer N = 6,4.10^23, so erhält man kappa = 6,5.10^-17."
Recomputed: 8.31e7 / (2 x 6.4e23) = 6.492e-17; rounds to 6.5e-17: agrees. 2 kappa = 1.298e-16 erg/K (modern value of k 1.3807e-16, modern, not from the source: the 1904 value is 6 % low, because N = 6.4e23 is 6 % above the modern 6.022e23). The paper gives no citation for O. E. Meyer's number (NO: Meyer not opened).

**p. 359.** Section 4 "Allgemeine Bedeutung der Konstanten kappa". System in contact with a system of relatively infinite energy at T:
  [359-c] dW = C e^{-E/(2 kappa T)} omega(E) dE
(printed "omega E dE", without parentheses)
  [359-d] E-bar = int_0^inf C E e^{-E/(2 kappa T)} omega(E) dE
  [359-e] 1 = int_0^inf C e^{-E/(2 kappa T)} omega(E) dE

**p. 360.**
  [360-a] int_0^inf (E-bar - E) e^{-E/(2 kappa T)} omega(E) dE = 0.
Differentiate by T:
  [360-b] int_0^inf (2 kappa T^2 dE-bar/dT + E-bar E - <E^2>) e^{-E/(2 kappa T)} omega(E) dE = 0
(flag: the print has a bar over the last E^2 inside the integral; inside the integral it must be the running E^2: misprint)
  [360-c] 2 kappa T^2 dE-bar/dT = <E^2> - E-bar E-bar
(the print writes the mean square as E with a bar, squared).
> "Im allgemeinen unterscheidet sich der Momentanwert E der Energie von E-bar um eine gewisse Größe, welche wir „Energieschwankung" nennen; wir setzen: E = E-bar + epsilon."
  [360-d] <E^2> - E-bar E-bar = <epsilon^2> = 2 kappa T^2 dE-bar/dT.
> "Die Größe epsilon^2-bar ist ein Maß für die thermische Stabilität des Systems; je größer epsilon^2-bar, desto kleiner diese Stabilität. Die absolute Konstante kappa bestimmt also die thermische Stabilität der Systeme. Die zuletzt gefundene Beziehung ist darum interessant, weil in derselben keine Größe mehr vorkommt, welche an die der Theorie zugrunde liegenden Annahmen erinnert."
"Durch wiederholtes Differenzieren kann man ohne Schwierigkeit die Größen epsilon^3-bar, epsilon^4-bar etc. berechnen."
Own algebra: d/dT of [360-a] gives int [dE-bar/dT + (E-bar - E) E/(2 kappa T^2)] e^.. omega = 0; times 2 kappa T^2 gives [360-b]. Assumptions used: C and the normalization absorb the T-dependence (correct, since [360-a] has C as a common factor); omega does not depend on T (external parameters fixed, so dE-bar/dT is at constant volume); the integrals converge and may be differentiated under the sign (not discussed). The repeated-differentiation claim holds for the central moments by the same method (cumulants); Einstein does not write them.
Section 5 "Anwendung auf die Strahlung":
> "Die zuletzt gefundene Gleichung würde eine exakte Bestimmung der universellen Konstanten kappa zulassen, wenn es möglich wäre, den Mittelwert des Quadrates der Energieschwankung eines Systems zu bestimmen; dies ist jedoch bei dem gegenwärtigen Stande unseres Wissens nicht der Fall."

**p. 361.** Only one kind of system where experience lets us suppose an energy fluctuation: empty space filled with temperature radiation. If the linear size is very large against the wavelength of the energy maximum, the fluctuation is small against the mean; if the space is of the order of that wavelength, the fluctuation is of the order of the energy (assumption A-rad, no proof). Objection stated by the author:
> "Es ist allerdings einzuwenden, daß wir nicht behaupten können, daß ein Strahlungsraum als ein System von der von uns vorausgesetzten Art zu betrachten sei, auch dann nicht, wenn die Anwendbarkeit der allgemeinen molekularen Theorie zugestanden wird. Vielleicht müßte man zum Beispiel die Grenzen des Raumes als mit den elektromagnetischen Zuständen desselben veränderlich annehmen. Diese Umstände kommen indessen hier, wo es sich nur um Größenordnungen handelt, nicht in Betracht."
  [361-a] <epsilon^2> = E-bar^2
  [361-b] E-bar = c v T^4 ("nach dem Stefan-Boltzmannschen Gesetze")
  [361-c] v^{1/3} = 2 (kappa/c)^{1/3} / T = 0,42/T,
with kappa from kinetic gas theory and c = 7,06.10^-15.
Own algebra: <eps^2> = 2 kappa T^2 (4 c v T^3) = 8 kappa c v T^5 = c^2 v^2 T^8 -> v = 8 kappa/(c T^3). Follows. Recomputed with kappa = 6.5e-17: 2 (kappa/c)^{1/3} = 0.4192 cm K; with the unrounded 6.492e-17: 0.4190. Agrees with 0,42.

**p. 362.** "Ist lambda_m die Wellenlänge des Energiemaximums der Strahlung, so liefert die Erfahrung:"
  [362-a] lambda_m = 0,293/T.
No citation and no experimenter is named (measured number, source not given). Modern Wien constant 0.2898 cm K (modern, not from the source). Ratio 0.42/0.293 = 1.43 (recomputed 1.431).
> "Man sieht, daß sowohl die Art der Abhängigkeit von der Temperatur als auch die Größenordnung von lambda_m mittels der allgemeinen molekularen Theorie der Wärme richtig bestimmt werden kann, und ich glaube, daß diese Übereinstimmung bei der großen Allgemeinheit unserer Voraussetzungen nicht dem Zufall zugeschrieben werden darf."
Note (agent): the T-dependence 1/T of v^{1/3} comes from c T^4 and the fluctuation formula; kappa fixes only the size.

### 3.4 Persons named in 1904
Boltzmann (p. 354 entropy of ideal gases; p. 357 gas theory; footnote p. 358; use of work); Planck (p. 354, "von Planck in seiner Theorie der Strahlung vorausgesetzten": use of work / judgement in print; no formula of Planck is used); O. E. Meyer (p. 359, the value of N); Stefan and Boltzmann (p. 361, law). Gibbs: not named (9 pages read).

### 3.5 Chain of the fluctuation result (R2)
Canonical law dW = C e^{-E/(2 kappa T)} omega(E) dE (from 1903, Einstein p. 356/359) -> mean and normalization [359-d,e] -> [360-a] -> differentiate by T -> [360-d]. No gap for a PhD-level reader beyond convergence and fixed external parameters. The universality of kappa rests on: kappa from T = 1/(4 kappa h) with h the same for all systems in equilibrium (1902 section 5, 1903 section 4) plus the gas-theory identification [359-b].
Chain of the radiation estimate: [360-d] + A-rad (<eps^2> ~ E-bar^2 at size ~ lambda_m; unproved) + E-bar = c v T^4 (experiment/thermodynamics) -> v^{1/3}. The author himself limits it to orders of magnitude and doubts that a radiation space is a system of the assumed kind. It is not a derivation of Wien's displacement law.

### 3.6 Inputs from other persons
| Datum | From | As printed | Opened |
|---|---|---|---|
| R = 8,31.10^7 | not named | none | - |
| N = 6,4.10^23 | O. E. Meyer | "mit O. E. Meyer", no work cited | NO |
| pv = (2/3) N L-bar | kinetic theory of gases | none | - |
| c = 7,06.10^-15 | not named (Stefan-Boltzmann law) | none | - |
| lambda_m = 0,293/T | "die Erfahrung" | none | - |
| equipartition route | Boltzmann, Gastheorie II § 42 (1898) | footnote p. 358 | NO |
