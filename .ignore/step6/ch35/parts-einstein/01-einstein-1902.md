## PART 1. Einstein 1902 (E:Einstein P1)

### 1.1 Head

- Title (p. 417, IMG): "6. Kinetische Theorie des Wärmegleichgewichtes und des zweiten Hauptsatzes der Thermodynamik; von A. Einstein."
- Journal: Annalen der Physik, IV. Folge, Band 9, pp. 417 to 433 (running signature "Annalen der Physik. IV. Folge. 9." on p. 425). First printing.
- Signed (p. 433): "Bern, Juni 1902." Received (p. 433): "(Eingegangen 26. Juni 1902.)". No reading date is printed.
- Issued: the title leaf of the scanned issue (Band 9, Heft 2) has "(Ausgegeben am 18. September 1902.)" (IMG, cover leaf n0).
- Scan: https://archive.org/details/sim_annalen-der-physik_1902_9_2
- Page rule: image n(p - 245); tested on p. 417 = n172 and p. 433 = n188. All 17 pages read on the image (IMG).
- Notation: Einstein writes "lebendige Kraft L" for kinetic energy. E and a second, upright sans-serif E (energy of the big combined system in section 3, energy of Sigma in section 5) are two different letters in the print; below E_t stands for the sans-serif E.

### 1.2 Symbol table

| Symbol | Meaning in the paper | Unit | First page | Modern |
|---|---|---|---|---|
| p_1..p_n | "Coordinaten" of the system (NOT momenta) | any | 417 | generalized coordinates q_i |
| p'_v = dp_v/dt | "Geschwindigkeiten" | any/s | 417 | generalized velocities |
| q_v = dL/dp'_v | "Momente" (momenta) | any | 418 | momenta p_i |
| E = L + V_a + V_i | energy | energy | 418 | H |
| V, V_a, V_i | potential energy; V_a from external conditions (may depend slowly on t); V_i inner; V = V_a + V_i | energy | 417-418, 429 | potential energy |
| L | lebendige Kraft, quadratic in p' with coefficients depending on p | energy | 417 | kinetic energy |
| N | number of identical systems ("unendlich viele") | 1 | 418 | ensemble size |
| psi(p,q) | density of the state distribution | 1/volume | 419 | phase-space density |
| g, G | infinitely small region of all p, q | | 419 | phase cell |
| phi(p,q) | a hypothetical second integral | | 419 | conserved quantity |
| S, Sigma | small system; system of relatively infinitely large energy joined to it | | 420 | system, heat bath |
| pi_1..chi_n | state variables of Sigma | | 420 | bath coordinates and momenta |
| H | energy of Sigma (pp. 421-422); on p. 425 "H" is the temperature reading of the thermometer S (a second use of the letter) | | 421, 425 | H_bath; thermometer reading |
| h | first "eine vorläufig beliebige Constante" (p. 421), then "die Temperaturfunction" (p. 425). NOT Planck's h | 1/energy | 421 | 1/(2kT) |
| chi(E_t) | integral of exp(-2hH) over the bath shell | | 421 | |
| omega(E_t) | integral of d pi ... d chi over the shell E_t .. E_t + delta E | volume | 422 | density of states times shell width |
| W | probability | 1 | 425 | probability |
| r_v, alpha_v | "Momentoiden" (the word is Boltzmann's, p. 427) and coefficients, L = (1/2) sum alpha_v r_v^2 | | 427 | normal momentum variables |
| n | number of coordinates (also of momenta) | 1 | 417 | degrees of freedom f |
| kappa | "eine universelle Constante" | energy/temperature | 428 | k/2 |
| T | absolute temperature | temperature | 428 | T |
| P_v, P_v^(1), P_v^(2) = Pi_v | external forces; Pi_v are the forces "welche die Wärmezufuhr vermitteln" | | 429 | generalized forces; heat-supplying forces |
| dQ | heat taken up in dt, "in mechanischem Maass" | energy | 430 | delta Q |
| epsilon | entropy | energy/temperature | 432 | S |
| E*, E_0, V* | energy with a fixed additive constant | energy | 431-432 | E - F-type shift |

### 1.3 Page map

**p. 417 (introduction).** Purpose sentence:
> "So gross die Errungenschaften der kinetischen Theorie der Wärme auf dem Gebiete der Gastheorie gewesen sind, so ist doch bis jetzt die Mechanik nicht im stande gewesen, eine hinreichende Grundlage für die allgemeine Wärmetheorie zu liefern, weil es bis jetzt nicht gelungen ist, die Sätze über das Wärmegleichgewicht und den zweiten Hauptsatz unter alleiniger Benutzung der mechanischen Gleichungen und der Wahrscheinlichkeitsrechnung herzuleiten, obwohl Maxwell's und Boltzmann's Theorien diesem Ziele bereits nahe gekommen sind. Zweck der nachfolgenden Betrachtung ist es, diese Lücke auszufüllen. Dabei wird sich gleichzeitig eine Erweiterung des zweiten Hauptsatzes ergeben, welche für die Anwendung der Thermodynamik von Wichtigkeit ist. Ferner wird sich der mathematische Ausdruck für die Entropie vom mechanischen Standpunkt aus ergeben."

Section 1 "Mechanisches Bild für ein physikalisches System": any physical system is pictured as a mechanical system; E = V + L, V a function of the coordinates only, L quadratic in p'. Two kinds of external force act (p. 418).

**p. 418.** Forces from a potential V_a (gravity, walls without thermal action) may depend on time, but the time derivative is very small. The other forces are not from a potential, change quickly, and are "diejenigen Kräfte ..., welche die Wärmezufuhr bewirken". No such force and V_a depending on time = adiabatic process. Momenta q_v = dL/dp'_v.

Section 2 "Ueber die Verteilung der möglichen Zustände unter N identischen adiabatischen stationären Systemen, bei nahezu gleichem Energieinhalt". N systems with energy between E-bar and E-bar + delta E, conservative, distribution assumed stationary.
**Assumption A1 (only integral), p. 418:**
> "Wir machen die Voraussetzung, dass ausser der Energie E = L + V_a + V_i oder einer Function dieser Grösse, für das einzelne System keine Function der Zustandsvariabeln p und q allein vorhanden sei, welche mit der Zeit sich nicht ändert; auch fernerhin seien nur Systeme betrachtet, welche diese Bedingung erfüllen. Unsere Voraussetzung ist gleichbedeutend mit der Annahme, dass die Zustandsverteilung unserer Systeme durch den Wert von E bestimmt sei, und sich aus jeden beliebigen Anfangswerten der Zustandsvariabeln, welche nur [p. 419] unserer Bedingung für den Wert der Energie Genüge leisten, von selbst herstelle."

**p. 419.** Argument for the equivalence: if a second integral phi existed, the initial conditions could be chosen so that sum phi takes any value; the sum does not change and is computable from the distribution; so E alone would not fix the distribution. Gap G1: this shows only "second integral => distribution not fixed by E". It does not show the converse (no second integral => the distribution is fixed and is reached "von selbst"). The converse is an ergodic property and is not proved.
Stationary distribution:
  [419-a] dN = psi(p_1..q_n) int_g dp_1 ... dq_n
  [419-b] dN = psi(P_1..Q_n) int_G dP_1 ... dQ_n  (capitals = values at t = 0)

**p. 420.** The systems in G at t = 0, and only these, are in g at time t:
  [420-a] dN = psi(p_1..q_n) int_g
(the print omits "dp_1...dq_n" after the integral sign; misprint).
Liouville, named: [420-b] int dP_1..dQ_n = int dp_1..dq_n.
  [420-c] psi(P_1..Q_n) = psi(p_1..q_n), footnote 1: "Vgl. L. Boltzmann, Gastheorie, II. Teil. § 32 u. § 37." (use of work; the cited pages were not opened: NO).
psi is an invariant, so psi = psi*(E) (by A1), and psi*(E) differs from psi*(E-bar) infinitely little:
  [420-d] dN = A int_g dp_1 ... dq_n, A independent of p and q.
This is the microcanonical (uniform shell) distribution. Follows from A1 + stationarity + Liouville.

Section 3 "Ueber die (stationäre) Wahrscheinlichkeit der Zustände eines Systems S, das mit einem System Sigma von relativ unendlich grosser Energie mechanisch verbunden ist". The energy terms from the action of one part on the other are negligible against E of S (**Assumption A2: weak coupling**), and H of Sigma is infinitely large against E (**A3**).

**p. 421.** [421-a] E_t = H + E. From section 2 (A1 is now applied to the combined system): [421-b] dN = A int_g dp_1 ... d chi_n. A may be replaced by any continuous function of the energy that equals A on the shell; Einstein chooses [421-c] A' e^{-2h E_t}, h arbitrary so far. Then
  [421-d] dN' = A' e^{-2hE} dp_1...dq_n int e^{-2hH} d pi_1 ... d chi_n,
bath integral over H between E_t-bar - E and E_t-bar - E + delta E_t. "Wir behaupten nun, der Wert von h sei auf eine und nur eine Weise so zu wählen, dass das in unserer Gleichung auftretende Integral von E unabhängig wird." The bath integral with fixed width is a function chi of the bath energy alone.

**p. 422.** [422-a] bath integral = chi(E_t-bar - E). [422-b] chi(E_t-bar - E) = chi(E_t-bar) - E chi'(E_t-bar). Condition chi'(E_t-bar) = 0. With chi(E_t) = e^{-2hE_t} omega(E_t):
  [422-c] e^{-2hE_t} omega(E_t) { -2h + omega'/omega } = 0
  [422-d] h = (1/2) omega'(E_t-bar) / omega(E_t-bar)
  [422-e] dN' = A'' e^{-2hE} dp_1 ... dq_n
> "Dies ist also auch bei anderer Bedeutung von A'' der Ausdruck für die Wahrscheinlichkeit, dass die Zustandsvariabeln eines mit einem System von relativ unendlich grosser Energie mechanisch verbundenen Systems zwischen unendlich nahen Grenzen liegen, wenn der Zustand stationär geworden ist."
This is the canonical distribution, on the image. Check (own algebra): [422-b] to [422-d] follow. Gap G2: the first-order Taylor step needs the second-order term (E^2/2) chi'' to be negligible, i.e. d^2(ln omega)/dE_t^2 * E^2 -> 0; this needs a large bath (heat capacity large against that of S). The paper states only "E infinitely small against E_t".

**p. 423.** Section 4 "Beweis dafür, dass die Grösse h positiv ist". Lemma: phi(x) homogeneous quadratic in x_1..x_n, z(y) = volume with y < phi < y + Delta, Delta infinitely small; then z increases with y if n > 2. Substitution x = alpha x' (print: "x_1 = alpha x_1 ... x_n = alpha x_n'", the first prime is missing: misprint).
  [423-a] z = alpha^n int dx'; [423-b] z = alpha^{n-2} int dx'; [423-c] z(y) = alpha^{n-2} z(y/alpha^2); [423-d] z(y)/z(y/alpha^2) > 1.
Text: "Wählt man alpha positiv und n > 2". Flag F-slip: [423-d] needs alpha > 1, not only alpha positive (for 0 < alpha < 1 the ratio is below 1). With alpha > 1 the conclusion "z increases with y" holds. Also phi must be positive definite (L is) for finite z.

**p. 424.** omega(E) > 0 by definition; to show omega'(E) > 0, take E_2 > E_1, split omega(E_1) into slices at fixed p with V <= E_1, L between E_1 - V and E_1 + delta E - V. By the lemma (applied to the momenta q) each slice grows: d[omega(E_2)] > d[omega(E_1)]; the sum over the larger p region V <= E_2 is larger still. So omega(E_2) > omega(E_1). Note: the text writes "Das Gebiet der p ... V <= E_2 ... vollständig in sich einschliesst". Follows, given n > 2 and L positive definite.

**p. 425.** Section 5 "Ueber das Temperaturgleichgewicht". S = "Thermometer", in interaction with Sigma:
  [425-a] dW = A e^{-2hE} dp_1...dq_n; [425-b] 1 = A int e^{-2hE} dp_1...dq_n (all states).
> "Wir nennen h die Temperaturfunction"
Every observable H of S is a function of h alone (V_a fixed); h depends only on the state of Sigma (section 3). So two thermometers on one Sigma have one h; identical thermometers give one H. H = "das beobachtbare Temperaturmaass".

**pp. 425-427.** Two systems Sigma_1, Sigma_2 joined form no stationary system unless h_1 = h_2 (p. 425-426). Converse (pp. 426): join them with infinitely small coupling terms, attach one small thermometer, then let the coupling go to zero infinitely slowly; h_1 = h_2 stays and the distribution changes infinitely little. "Unser Process ist streng umkehrbar". p. 427: equality of h is necessary and sufficient for thermal equilibrium; transitivity (zeroth law) follows. Gap G3: the adiabatic-slow step is argued, not proved.
p. 427 remark (bridge to 1903):
> "Ich will hier bemerken, dass wir bis jetzt von der Voraussetzung, dass unsere Systeme mechanische seien, nur insofern Gebrauch gemacht haben, als wir den Liouville'schen Satz und das Energieprincip verwendet haben. Wahrscheinlich lassen sich die Fundamente der Wärmetheorie für noch weit allgemeiner definirte Systeme entwickeln. Solches wollen wir hier jedoch nicht versuchen, sondern uns auf die mechanischen Gleichungen stützen."

**p. 427.** Section 6 "Ueber die mechanische Bedeutung der Grösse h", footnote 1: "Vgl. L. Boltzmann, Gastheorie, II. Teil, §§ 33, 34, 42." (use of work; NO). L = (1/2) sum alpha r^2, int dq = int dr, "Die Grössen r nennt Boltzmann Momentoiden."
  [427-a] mean of alpha_v r_v^2 / 2 = ratio of integrals = 1/(4h).
Flag F-misprint: the exponent is printed -2h[V + alpha_1 r_1^2 + ... + alpha_n r_n^2] in numerator and denominator, without the factor 1/2 of L. With the printed exponent the ratio is 1/(8h); with -2h[V + (1/2) sum alpha r^2] it is 1/(4h) (own algebra, check script). The result 1/(4h) is right.

**p. 428.** [428-a] 1/(4h) = L/n. Equipartition: every momentoid has the same mean kinetic energy.
Section 7 "Ideale Gase. Absolute Temperatur". With S = one gas molecule: dW = A e^{-2hE} int_g dp...dq; h is the same for a molecule of another kind: "Damit ist die verallgemeinerte Maxwell'sche Zustandsverteilung für ideale Gase erwiesen." Centre-of-mass motion of a molecule = three momentoids, mean 3/(4h). Kinetic theory: this is proportional to the pressure at constant volume; take it proportional to T by definition:
  [428-b] 1/(4h) = kappa T = (1/2) omega(E_t)/omega'(E_t), "wobei kappa eine universelle Constante, omega die in § 3 eingeführte Function bedeutet."
First print of kappa in the three papers; no numerical value. Own check: kappa T = mean kinetic energy per momentoid = kT/2, so kappa = k/2 and e^{-2hE} = e^{-E/(2 kappa T)} = e^{-E/kT}.

**p. 429.** Section 8 "Der zweite Hauptsatz der Wärmetheorie als Folgerung der mechanischen Theorie". Lagrange equations:
  [429-a] d(V_i - L)/dp_v + d/dt [dL/dp'_v] - P_v = 0.
P = P^(1) + P^(2): P^(1)_v = dV_a/dp_v (conditions: adiabatic walls, gravity), V_a may depend on t with infinitely small time derivative of dV_a/dp_v; P^(2) = Pi_v not from a potential, the heat-supplying forces. With V = V_a + V_i:
  [429-b] Pi_v = d(V - L)/dp_v + d/dt {dL/dp'_v}.
Remark: the text says "so gehen die Gleichungen (1) über in", but [429-a] has no number; the printed number (1) is on dQ/T (p. 430). Note also that the sign convention for P^(1) = +dV_a/dp makes [429-a], (1) consistent with V = V_a + V_i.

**p. 430.** [430-a] dQ = sum Pi_v dp_v = sum dV/dp dp - sum dL/dp dp + sum (dp_v/dt) d/dt{dL/dp_v} dt (the last brace lacks the prime on p_v: misprint). [430-b] sum p'_v d/dt{dL/dp'_v} dt = d sum p'_v dL/dp'_v - sum dL/dp'_v dp_v (the last dp_v should be dp'_v: misprint). [430-c] sum dL/dp' p' = 2L; sum dL/dp dp + sum dL/dp' dp' = dL. So
  [430-d] dQ = sum dV/dp'_v dp_v + dL (printed with a prime, dp'_v in the denominator: misprint for dV/dp_v).
Own algebra: [430-d] (without the prime) follows.
With T = 1/(4 kappa h) = L/(n kappa):
  (1) dQ/T = n kappa dL/L + 4 kappa h sum (dV/dp_v) dp_v.
Then dt is chosen long enough that the sum may be replaced by its mean over infinitely many systems of equal temperature, but short enough that h and V change infinitely little in explicit time. Gap G4: replacement of a time-interval sum by an ensemble mean is an assumption (time average = ensemble average), not proved.
N systems pass from (h, V) to (h + delta h, V + delta V); "d" now means a differential of definite integrals.

**p. 431.** [431-a] dN = A e^{-2h(V+L)} int dp_1...dp_n (the print ends at dp_n; dq are missing: misprint). The additive constant of V is chosen so that A = 1; the fixed function is V*.
  (2) sum (dV*/dp_n) dp_n = (1/N) int delta{e^{-2h(V*+L)}} V* dp_1...dq_n (the index n should be v: misprint).
  (3) 4 kappa h sum (dV/dp_v) dp_v = 4 kappa delta[h V-bar] - (4 kappa/N) int e^{-2h(V*+L)} delta[hV] dp...dq.
Conservation of N: int delta(e^{-2h(V*+L)}) = 0, i.e. int e^{..} delta(hV) + delta h int e^{..} delta(L) = 0 (the print has delta(L) where L is needed: misprint), hence
  (4) (4 kappa/N) int e^{-2h(V*+L)} delta(hV) + 4 kappa L-bar delta h = 0.
Own algebra: (2), (3), (4) follow with these corrections.

**p. 432.** (3)+(4): 4 kappa h sum (dV*/dp) dp = 4 kappa delta[h V-bar] + 4 kappa L-bar delta h. With h = n/(4 L-bar), delta h = -(n/(4 L-bar^2)) delta L: 4 kappa h sum (dV/dp) dp = 4 kappa delta[h V-bar] - n kappa delta L/L. In (1):
  [432-a] dQ/T = delta[4 kappa h V-bar*] = delta[V-bar*/T].
"dQ/T ist also ein vollständiges Differential." Since L-bar/T = n kappa, delta(L/T) = 0, so
  [432-b] dQ/T = delta(E*/T), E* = V* + L.
> "E*/T ist also bis auf eine willkürliche additive Constante der Ausdruck für die Entropie des Systems, wobei E* = V* + L gesetzt ist. Der zweite Hauptsatz erscheint also als notwendige Folge des mechanischen Weltbildes."
Section 9 "Berechnung der Entropie". epsilon = E*/T; E* = E + E_0, with E_0 fixed by
  [432-c] int e^{-2h(E - E_0)} dp_1...dq_n = N,
  [432-d] epsilon = E*/T = E/T + 2 kappa log { int e^{-2hE} dp_1...dq_n } + const.
Flag F-sign: with E* = E + E_0 and A = 1 the condition must read int e^{-2h(E + E_0)} = N; the printed "E - E_0" would give a minus sign before the logarithm. The final result [432-d] is right (own algebra). [432-d] = S = E/T + k ln Z (2 kappa = k).

**p. 433.** The entropy depends only on E and T, "die specielle Form von E als Summe potentieller Energie und lebendiger Kraft aber nicht mehr hervortreten lässt. Diese Thatsache lässt vermuten, dass unsere Resultate allgemeiner sind als die benutzte mechanische Darstellung, zumal der in § 3 für h gefundene Ausdruck dieselbe Eigenschaft aufweist."
Section 10 "Erweiterung des zweiten Hauptsatzes": nothing was assumed about the nature of the forces V_a, so Carnot's principle may be applied to ideal processes made with any V_a; the results have real meaning only if the auxiliary forces V_a no longer appear in them.

### 1.4 Persons named in 1902

Maxwell (p. 417, judgement in print; "Maxwell'sche Zustandsverteilung", p. 428, use of work); Boltzmann (p. 417 judgement in print; footnotes pp. 420, 427, use of work; "Momentoiden", p. 427); Liouville (pp. 420, 427, use of work); Lagrange (p. 429); Carnot (p. 433). Gibbs: not named (all 17 pages read).

### 1.5 Chain of the results of 1902

1. Mechanical model: p, q, E = L(p, p') + V(p), L quadratic (pp. 417-418).
2. A1: no integral but E (p. 418) + stationarity + Liouville (pp. 419-420) => uniform density on a thin shell [420-d].
3. A1 for S + Sigma, A2 weak coupling, A3 H >> E (pp. 420-421) => dW of S proportional to e^{-2hE}, h = omega'/(2 omega) [422-c..e].
4. h > 0 for n > 2 by the scaling lemma (pp. 423-424).
5. h as temperature function; equilibrium of two systems iff h_1 = h_2 (pp. 425-427).
6. Equipartition: mean kinetic energy per momentoid = 1/(4h) (pp. 427-428).
7. kappa T = 1/(4h) by the kinetic gas theory and the definition of T (p. 428). Maxwell distribution (p. 428).
8. Lagrange equations => dQ = sum dV/dp dp + dL (pp. 429-430); replacement of the sum by the ensemble mean (p. 430) => dQ/T = delta(E*/T) (pp. 431-432).
9. S = E/T + 2 kappa log int e^{-2hE} + const (p. 432).
NOT in 1902: the statement that entropy cannot decrease; no probability argument for the direction of processes (none on pp. 429-433).
Gaps: G1 (converse of the only-integral condition), G2 (large bath), G3 (slow separation), G4 (time sum = ensemble mean, and the change (h, V) -> (h+dh, V+dV) is taken between stationary states). A PhD-level reader can check every algebraic step after the listed misprints are corrected. An exact proof needs: (a) an ergodicity assumption on the energy surface (or take the microcanonical ensemble as a postulate); (b) a bath limit with ln omega_bath expandable, beta = d ln omega/dE, with error O(E^2/(C T^2)); (c) for the second law, quasi-static change of parameters in Z(beta, a): d(ln Z + beta U) = beta (dU - sum <dH/da> da) = beta delta Q.
