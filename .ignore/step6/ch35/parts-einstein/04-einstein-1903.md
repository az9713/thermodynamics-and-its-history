## PART 4. Einstein 1903 (E:Einstein P2)

### 4.1 Head

- Title (p. 170, IMG): "9. Eine Theorie der Grundlagen der Thermodynamik; von A. Einstein."
- Annalen der Physik (4) 11, pp. 170 to 187. First printing.
- Signed (p. 187): "Bern, Januar 1903." Received: "(Eingegangen 26. Januar 1903.)". No reading date.
- Issue: the title leaf in the file sim_annalen-der-physik_1903_11_1 has "(Ausgegeben am 16. April 1903.)" (IMG, cover leaf n0).
- Scan: https://archive.org/details/sim_annalen-der-physik_1903_11_1 ; p. 170 = n177, p. 187 = n194 (IMG, all 18 pages read).
- No footnote and no citation in the whole paper (18 pages). The only person named is Maxwell (p. 177).

Opening (p. 170), the reason why 1903 replaces 1902:
> "In einer neulich erschienenen Arbeit habe ich gezeigt, daß die Sätze vom Temperaturgleichgewicht und der Entropiebegriff mit Hülfe der kinetischen Theorie der Wärme hergeleitet werden können. Es drängt sich nun naturgemäß die Frage auf, ob die kinetische Theorie auch wirklich notwendig ist, um jene Fundamente der Wärmetheorie herleiten zu können, oder ob vielleicht bereits Voraussetzungen allgemeinerer Art dazu genügen können. Daß dieses letztere der Fall ist, und durch welche Art von Überlegungen man zum Ziele gelangen kann, soll in dieser Abhandlung gezeigt werden."
Translation by the agent: "In a recently published work I showed that the theorems on thermal equilibrium and the concept of entropy can be derived with the help of the kinetic theory of heat. The question now arises whether the kinetic theory is really necessary to derive those foundations, or whether assumptions of a more general kind may already suffice. That the latter is the case, and by what kind of reasoning one reaches the goal, will be shown in this paper."

### 4.2 Symbol table

| Symbol | Meaning in the paper | Unit | Page | Modern |
|---|---|---|---|---|
| p_1..p_n | "Zustandsvariabeln": n scalar quantities ("sehr viele") that fix the state completely. Positions, velocities, momenta are NOT distinguished | any | 170 | state x in R^n |
| phi_i | single-valued functions: dp_i/dt = phi_i(p_1..p_n) | | 170 | vector field F(x) |
| E(p) | energy, the one integral | energy | 171 | H(x) |
| T, tau, Gamma | (section 2) observation time, the part of it spent in the region Gamma | s | 171 | sojourn time. T is used again for temperature from p. 176 |
| N | number of independent systems | 1 | 172 | ensemble size |
| epsilon(p) | density of the state distribution (NOT the energy fluctuation of 1904) | | 172 | phase-space density |
| g, G | small region | | 172, 178 | cell |
| m | int dt sum dphi/dp | 1 | 173 | minus log of the invariant density |
| pi_i | new variables with Jacobian e^{-m} | | 174 | coordinates with invariant measure |
| Sigma, sigma | large system (bath) with variables Pi_1..Pi_lambda, energy H; small system with pi_1..pi_l, energy eta. (In 1902 the names were Sigma and S.) | | 174 | bath, system |
| h | constant in e^{-2h E}; fixed by h = omega'/(2 omega) | 1/energy | 175-176 | 1/(2kT) |
| chi(E), omega(E) | bath integral of e^{-2hH} over the shell; bath shell volume | | 175-176 | density of states |
| T | absolute temperature, T = 1/(4 h kappa) | K | 176 | T |
| kappa | "eine universelle Konstante" | erg/K | 176 | k/2 |
| mu, x y z, xi eta zeta | mass, position, velocity of one monatomic gas molecule | | 177 | |
| P | a system of another temperature brought into contact | | 179 | |
| lambda_1, lambda_2.. | external parameters in E | | 180 | work parameters |
| dQ | heat: sum dE/dp_v dp_v | energy | 180 | delta Q |
| c | normalization: int e^{c - 2hE} dp = 1 | 1 | 181 | c = -ln Z = F/kT |
| S | entropy | erg/K | 182 | S |
| W, W_i, g_i, l, epsilon_i | probability of a distribution; l equal cells; occupation numbers | | 183 | multinomial weight |
| sigma_1.., W, M, Sigma_1.. | subsystems; in section 9 W = heat reservoir, M = machine, Sigma_i = work-storing systems | | 185, 187 | |

### 4.3 Page map

**p. 170.** Section 1 "Über eine allgemeine mathematische Darstellung der Vorgänge in isolierten physikalischen Systemen".
  (1) dp_i/dt = phi_i(p_1..p_n), phi single-valued.
Flag: "Für ein solches System von linearen Differentialgleichungen existiert im allgemeinen keine Integralgleichung"; equations (1) are not assumed linear (author's slip of the word).

**p. 171. Assumption B1:** the energy equation E(p) = const exists, and
> "Wir nehmen zugleich an, daß keine weitere, von dieser unabhängige Integralgleichung solcher Art vorhanden sei."
Section 2 "Über die stationäre Zustandsverteilung unendlich vieler isolierter physikalischer Systeme, welche nahezu gleiche Energie besitzen". **Assumption B2 (approach to a stationary state, from experience). Assumption B3 (time averages):**
> "Nehmen wir nun an, daß eine wahrnehmbare Größe stets durch einen zeitlichen Mittelwert einer gewissen Funktion der Zustandsvariabeln p_1...p_n bestimmt sei, und daß diese Zustandsvariabeln p_1 ... p_n immer wieder dieselben Wertsysteme mit stets gleichbleibender Häufigkeit annehmen, so folgt aus dieser Bedingung, welche wir zur Voraussetzung erheben wollen, mit Notwendigkeit die Konstanz der Mittelwerte aller Funktionen der Größen p_1...p_n"

**p. 172.** Precise form: the fraction tau/T of the time spent in any region Gamma has a limit for T = infinity, infinitely small for an infinitely small region. N independent systems with E between E* and E* + delta E*; the probability that a random one is in Gamma at time t equals lim tau/T. Gap H1: this step identifies the time fraction of ONE orbit with the fraction of an ensemble. It needs that all orbits of the shell have the same time fraction (ergodicity). B1 alone does not give it.
  (2) dN = epsilon(p_1..p_n) int_g dp_1..dp_n, stationary.

**p. 173.** Continuity: dN_{t+dt} = dN_t - sum d(epsilon phi_v)/dp_v dp_1..dp_n dt, so sum d(epsilon phi_v)/dp_v = 0, so
  [173-a] - sum dphi_v/dp_v = sum (d log epsilon / dp_v) phi_v = d(log epsilon)/dt
  [173-b] epsilon = e^{- int dt sum dphi_v/dp_v + psi(E)} = e^{-m + psi(E)}
psi = integration constant, by B1 a function of E only; psi(E) = psi(E*) = const, so epsilon = konst. e^{-m} and dN = konst. e^{-m} int_g dp. Gap H2: m is defined by integration along an orbit; that it is a single-valued function of the state is the existence of a stationary density (assumed in B3, not proved).

**p. 174.** New variables pi with D(pi)/D(p) = e^{-m} (example: pi_2 = p_2, .., pi_n = p_n, pi_1 = int e^{-m} dp_1): dN = konst. int dpi_1..dpi_n. "Im folgenden wollen wir uns stets solche Variabeln eingeführt denken." In these variables sum dphi/dp = 0. This replaces the Liouville theorem of 1902: no Hamiltonian or Lagrangian form is used.
Section 3 "Über die Zustandsverteilung eines Systems, welches ein System von relativ unendlich großer Energie berührt": each isolated system = Sigma + sigma, E = H + eta "bis auf relativ unendlich kleines" (**B4** weak coupling). This is the definition of "sich berührende Systeme" (p. 175).

**p. 175.** eta infinitely small against H (**B5**). dN_1 = C dPi dpi, C a function of E; replaced by konst. e^{-2h E*} = konst. e^{-2h(H+eta)}:
  [175-a] dN_1 = konst. e^{-2h(H+eta)} dPi dpi
  [175-b] dN_2 = konst. e^{-2h eta} dpi int e^{-2hH} dPi  (H between E* - eta and E* + delta E* - eta)
  [175-c] chi(E) = int e^{-2hH} dPi; needed: chi(E* - eta) = chi(E*) - chi'(E*) eta.

**p. 176.** chi(E) = e^{-2hE} omega(E); chi'(E*) = e^{-2hE*}{omega' - 2h omega} = 0 ->
  [176-a] h = (1/2) omega'(E*)/omega(E*)
  (3) dN_2 = konst. e^{-2h eta} dpi_1 .. dpi_l
= canonical law of the small system. h depends only on the state of the large system. (Same method as 1902 pp. 421-422; same gap: large bath.) Note: 1903 does not repeat the 1902 proof that h > 0 (no such passage in pp. 170-187).
Section 4 "Über absolute Temperatur und Wärmegleichgewicht": "Wir nennen die Größe 1/4 h kappa = T die absolute Temperatur des Systems Sigma, wobei kappa eine universelle Konstante bedeutet." Theorems: (1) the state of a thermometer sigma depends only on T of Sigma, not on the manner of contact; (2) two systems that give one thermometer the same state have the same T and give any other thermometer the same state.

**p. 177.** Sigma_1, Sigma_2 in contact with each other, thermometer on Sigma_1; the coupling is reduced infinitely slowly: h_1 = h_12 = h_2. So two parts of an isolated system at temperature T have equal temperature after separation. Then one monatomic molecule in contact with an ideal gas:
  [177-a] dW = konst. e^{-h mu (xi^2+eta^2+zeta^2)} dx .. dzeta ("den bekannten Maxwellschen Ausdruck")

**p. 178.** Printed:
  [178-a] mean of (mu/2)(xi^2+eta^2+zeta^2) = 1/(4h).
**Flag F-factor (author's error or misprint, important):** the integration of [177-a] gives 3/(4h): each velocity component has variance 1/(2 h mu), so (mu/2) x 3 x 1/(2 h mu) = 3/(4h) (check script). The 1902 paper p. 428 has the correct 3/(4h), and 1904 p. 358 has 3 kappa T. With T = 1/(4 h kappa) the correct value is 3 kappa T. The argument that follows (this quantity is proportional to the pressure at constant volume, hence to the gas-thermometer temperature) is not changed by the factor. Conclusion: "Die von uns als absolute Temperatur bezeichnete Größe ist also nichts anderes als die mit dem Gasthermometer gemessene Temperatur eines Systems."
Section 5 "Über unendlich langsame Prozesse": processes so slow that at each instant the distribution is the stationary one up to the infinitely small (quasi-static), by change of E or explicit time dependence of phi.

**p. 179.** Two kinds: "adiabatisch" = influence of other systems only through constants in phi (which may vary in time); "isopyknisch" = contact with a system P of another temperature, after which phi is the same as before; the energy given is "zugeführte Wärme". "Bis auf relativ unendlich kleines läßt sich nun offenbar jeder unendlich langsame Prozeß eines Systems Sigma aus einer Aufeinanderfolge von unendlich kleinen adiabatischen und isopyknischen Prozessen konstruieren". Gap H3 ("offenbar").

**p. 180.** Section 6 "Über den Entropiebegriff". E depends on p and on parameters lambda set by the adiabatically acting systems. Adiabatic: sum (dE/dp_v) phi_v = 0.
  (4) dE = sum (dE/dlambda) dlambda + sum (dE/dp_v) dp_v
For an isopycnic step dlambda = 0, so dQ = sum (dE/dp_v) dp_v.

**p. 181.** For an adiabatic step sum (dE/dp) dp = 0 = dQ. So in all cases
  (4') dE = sum (dE/dlambda) dlambda + dQ.
Before and after, the state is stationary; with contact to a large system ("welche Annahme nur von formaler Bedeutung ist"):
  dW = konst. e^{-2hE} dp = e^{c - 2hE} dp
  (5) int e^{c - 2hE} dp_1..dp_n = 1
  (5') int e^{(c+dc) - 2(h+dh)(E + sum (dE/dlambda) dlambda)} dp = 1
  int (dc - 2E dh - 2h sum (dE/dlambda) dlambda) e^{c-2hE} dp = 0.

**p. 182.** "da bei der Integration der Klammerausdruck als eine Konstante gelten kann, da die Energie E des Systems vor und nach dem Prozesse sich nie merklich von einem bestimmten Mittelwerte unterscheidet":
  (5'') dc - 2E dh - 2h sum (dE/dlambda) dlambda = 0.
Gap H4: the bracket also holds dE/dlambda, which is a function of p; the step needs that it is nearly constant on the states that matter, or the reading of E and dE/dlambda as canonical means. With means it is exact (own algebra: it is the first derivative of the normalization). With (4'): -2h dE + 2h sum (dE/dlambda) dlambda + 2h dQ = 0; adding: 2h dQ = d(2hE - c); with 1/(4h) = kappa T:
  [182-a] dQ/T = d(E/T - 2 kappa c) = dS
  [182-b] S = 2 kappa (2hE - c) = E/T + 2 kappa log int e^{-2hE} dp_1..dp_n.
"Diese Gleichung sagt aus, das dQ/T ein vollständiges Differential einer Größe ist, welche wir die Entropie S des Systems nennen wollen." Own algebra: follows from (5'') and (4'). Same S as 1902 p. 432. Modern: S = U/T + k ln Z.
Section 7 "Über die Wahrscheinlichkeit von Zustandsverteilungen": "Um den zweiten Hauptsatz in seiner allgemeinsten Form herzuleiten". N isolated systems of nearly one energy; (2') dN = epsilon(p_1..p_n, t) dp.

**p. 183.** Stationary: epsilon = const, dW = konst. int_g dp (uniform on the shell). Divide the shell into l regions of equal volume, W_1 = .. = W_l = 1/l. Probability that epsilon_1 systems are in g_1, ..:
  [183-a] W = (1/l)^N N!/(epsilon_1! epsilon_2! ... epsilon_n!)   (last index printed n; it is l: misprint)
  [183-b] log W = konst. - sum_{1}^{l} epsilon log epsilon.
(This is Boltzmann's 1877 count applied to whole systems; Boltzmann is not named.)

**p. 184.** For large l: log W = konst. - int epsilon log epsilon dp. Constant epsilon gives a maximum ("wie leicht zu beweisen"); if epsilon depends on p, neighbouring distributions have larger W. **Assumption B6 (direction of time), p. 184:**
> "Verfolgen wir die betrachteten N Systeme eine beliebige Zeit hindurch, so wird sich die Zustandsverteilung, also auch W beständig mit der Zeit ändern, und wir werden anzunehmen haben, daß immer wahrscheinlichere Zustandsverteilungen auf unwahrscheinliche folgen werden, d. h. daß W stets zunimmt, bis die Zustandsverteilung konstant und W ein Maximum geworden ist."
  [184-a] - int epsilon' log epsilon' dp >= - int epsilon log epsilon dp (t' later than t).
Gap H5 (the main one): B6 is assumed. For the exact (fine-grained) density in divergence-free variables, int epsilon log epsilon dp is constant in time (own algebra from the continuity equation of p. 173), so a strict increase can hold only for a coarse-grained density. The paper does not say this.

**p. 185.** If log epsilon and log epsilon' do not differ much among the N systems, with int epsilon = int epsilon' = N:
  (6) - log epsilon' >= - log epsilon.
Section 8: subsystems sigma_1, sigma_2, .. of an isolated total system, no thermal interaction, adiabatic influence allowed, each nearly stationary, temperatures arbitrary. Each dw_v = e^{c_v - 2h_v E_v} dp^{(v)};
  (7) dw = e^{sum (c_v - 2 h_v E_v)} dp.

**p. 186.** Arbitrary interaction, then again thermally separate and stationary: (7') with primes. epsilon = N e^{sum (c - 2hE)} and epsilon' nearly equal for all N systems; by (6):
  sum (2h'E' - c') >= sum (2hE - c), and by section 6:
  (8) S_1' + S_2' + ... >= S_1 + S_2 + ...
> "d. h. die Summe der Entropien der Teilsysteme eines isolierten Systems ist nach einem beliebigen Prozesse gleich oder größer als die Summe der Entropien der Teilsysteme vor dem Prozesse."

**p. 187.** Section 9 "Herleitung des zweiten Hauptsatzes". Total system = reservoir W (energy infinitely large against the machine M), M, and systems Sigma_1, Sigma_2, .. in adiabatic interaction (they store the work). M runs a cycle, takes Q from W. Entropy change: W: -Q/T; M: 0; Sigma_i: 0 ("nur unendlich langsame adiabatische Beeinflussung"). So S' - S = -Q/T >= 0, hence Q <= 0.
> "Diese Gleichung spricht die Unmöglichkeit der Existenz eines Perpetuum mobile zweiter Art aus."

### 4.4 Chain of 1903
B1 (only E) + B2, B3 (stationary; time fraction = ensemble fraction) -> continuity -> invariant density e^{-m} (pp. 170-173) -> invariant variables (p. 174) -> B4, B5 -> canonical law (pp. 175-176) -> T = 1/(4 h kappa), zeroth law (pp. 176-177) -> gas thermometer (pp. 177-178) -> quasi-static processes -> dQ/T = dS, S = E/T + 2 kappa ln Z (pp. 180-182) -> B6 (W increases) -> sum S' >= sum S -> Q <= 0 (pp. 183-187).
A PhD-level reader can check the algebra. A proof needs: ergodicity or a postulated microcanonical measure (H1, H2); a bath limit (p. 176); canonical means in place of values (H4); a coarse-graining and a law for it, or another argument for B6 (H5).

### 4.5 Where 1903 replaces 1902
- 1902: mechanics (Lagrange equations, Liouville, p and q). 1903: any first-order system dp/dt = phi(p) with one integral E (pp. 170-171); reason on p. 170 (quoted above). Announced on 1902 p. 427 and p. 433.
- 1902: stationarity from "von selbst herstelle" (p. 418-419). 1903: explicit time-average hypothesis (p. 171-172).
- 1902 section 4 proves h > 0; 1903 does not.
- 1902 ends with dQ/T = d(E*/T). 1903 adds sections 7 to 9: probability of distributions and the inequality for irreversible processes.
- Einstein's own later judgement (1910, Part 2): the criticised derivation of the entropy theorem for irreversible processes did not satisfy him even then, "weshalb ich kurz darauf eine zweite Ableitung gab" (Part 5: it is the 1904 paper, section 2).
