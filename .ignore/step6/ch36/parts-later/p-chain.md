### R11: chain, gaps, exact proofs (agent's text where marked)

### E.1 Energy: the print's chain (January 1909, pp. 188-189)
1. S = (R/N) lg W read backwards: dW = const e^{NS/R} d eta [188-a]. Assumption: W = time fraction (p. 187); d eta as measure (no density of states factor: in Gaussian approximation harmless).
2. Expansion of Sigma + sigma to second order; V >> v; v >> lambda^3 [188-b,c].
3. Gaussian: eps^2 = -(R/N)/sigma'' (print [189-a] without the minus sign).
4. sigma'' from Planck's formula: with E = rho v dnu, 1/T = (k/h nu) ln(1 + 8 pi h nu^3/(c^3 rho)), so d(1/T)/dE = -k / {[h nu rho + c^3 rho^2/(8 pi nu^2)] v dnu}. (Agent's algebra; the print says "nach einfacher Rechnung".)
5. [189-b] with R/(Nk) = 1. VOLUME v (partial volume of the cavity, v >> lambda^3), FREQUENCY interval (nu, nu + dnu); eta_0 = rho v dnu; rho contains both polarisations.
Equivalent route with the formula of chapter 35 (agent; NOT used in 1909): mean square = k T^2 dE/dT. From Planck, d rho/dT = rho (h nu/kT^2)(1 + c^3 rho/(8 pi h nu^3)), so
  mean(eps^2) = [h nu rho + c^3 rho^2/(8 pi nu^2)] v dnu. (check 3)
The 1904 route and the 1909 route are the same second-order statement, since sigma'' = d(1/T)/dE = -1/(T^2 dE/dT).
Gaps: (a) the sub-volume is assumed to have the entropy and the statistics of a system in its own right, additive with the rest; (b) Gaussian approximation; (c) the meaning of v >> lambda^3 is stated, v^{1/3} dnu/c large is not; (d) the dimensional argument for the wave term fixes it only up to a number (stated by the author).

### E.2 Energy: exact modern proof (agent; not from the sources)
Assumptions: the cavity field is a set of independent harmonic modes in the canonical state at T (quantum theory); the region v, of side >> lambda and >> c/dnu, is counted as holding Z = 8 pi nu^2 v dnu/c^3 modes (Weyl count, both polarisations).
For one mode ln z = -ln(1 - e^{-beta h nu}) (zero-point energy dropped), mean energy h nu n-bar, variance = d^2 ln z/d beta^2 = (h nu)^2 (n-bar^2 + n-bar). Modes independent: var E = Z (h nu)^2 (n-bar + n-bar^2) = h nu E + E^2/Z, with E = Z h nu n-bar = rho v dnu. E^2/Z = c^3 rho^2 v dnu/(8 pi nu^2). QED. (check 3)
Limit: exact for a system whose modes these are (a box of volume v in weak contact). For a sharply bounded sub-region the modes are not independent sub-systems; the formula is then the leading term for large v, and the vacuum field adds boundary terms. The book must not claim more.

### E.3 Momentum: the print's chain (January pp. 189-190; September pp. 823-824)
1. Mirror moves along its normal (January prints "senkrecht zu seiner Normalen", an error; September: "senkrecht zu ihrer Ebene"), reflects only (nu, nu+dnu).
2. Stationarity: mean square velocity unchanged, mean(v Delta) = 0: mean(Delta^2) = (2 P tau/m) mean(v^2).
3. Equipartition: m mean(v^2)/2 = RT/(2N).
4. P = (3/2c)[rho - (nu/3) d rho/d nu] dnu f: NOT DERIVED in either paper read.
5. Planck: rho - (nu/3) d rho/d nu = (h nu rho/3kT)(1 + c^3 rho/(8 pi h nu^3)).
6. Momentum: mean((m Delta)^2)/tau = 2 P kT = (1/c)[h nu rho + c^3 rho^2/(8 pi nu^2)] dnu f. (checks 4, 5)
Assumptions: tau long against the correlation time of the force (at least 1/dnu) and short against m/P; v/c small; mirror energy classical (equipartition is used for the MIRROR while it is rejected for radiation); f large against lambda^2.
A PhD reader can check 1-3 and 5-6; step 4 needs a proof.

### E.4 Proof of P (agent; fills gap 4)
Mirror velocity V = beta c along x. In its rest frame the intensity per frequency per solid angle of isotropic radiation follows from I/nu^3 invariant: to first order, with nu = nu'(1 + beta mu'), I'(nu', mu') = (c/4 pi)[rho(nu') + beta mu' (nu' rho'(nu') - 3 rho(nu'))], mu' = cosine of the direction of propagation to x. A perfectly reflecting face takes momentum 2 (I'/c) |mu| mu per unit area, time, frequency, solid angle. Sum over both faces (all directions), integral of mu^2 |mu| over the sphere = pi: force = -(3V/2c)[rho - (nu/3) rho'] f dnu. QED. Differences between force and time in the two frames are of second order in beta. (check 4, numerical)

### E.5 Momentum: direct proof without equipartition (agent; mirror at rest)
Assumptions: radiation on each face is a set of independent thermal modes (wave packets), each with photon-number variance n-bar(n-bar+1); tau >> 1/dnu; f >> lambda^2; the two faces are independent.
Modes reaching one face in tau from dOmega at angle theta: 2 (nu^2/c^3) dOmega dnu · c cos(theta) f tau (two polarisations). Each reflected photon gives 2 h nu cos(theta)/c. Variance for both faces:
  2 · integral over the half sphere (2 nu^2/c^2) f tau cos(theta) (2 h nu cos(theta)/c)^2 n-bar(n-bar+1) dOmega dnu = 8 pi h^2 nu^4 f tau dnu n-bar(n-bar+1)/c^4,
using integral cos^3 = pi/2. With rho = 8 pi h nu^3 n-bar/c^3 this equals (1/c)[h nu rho + c^3 rho^2/(8 pi nu^2)] f tau dnu. QED. (check 6)
This agrees with E.3 and does not use the mirror's equipartition. Independent confirmation of the print.

## Step 5 rows (tested)
| row | verdict | page | correction |
|---|---|---|---|
| E:Einstein:R9 (1906; resonator energy only multiples of (R/N) beta nu; jumps) | CONFIRMED, words on p. 202 | 199-203 | add: the paper shows sufficiency, not necessity; it adds the second postulate (mean energy from Maxwell theory although Maxwell theory does not hold for the resonator, p. 203); it names Planck's element "Lichtquantenhypothese". The jumps are "um ein ganzzahliges Vielfache", not by one quantum only. |
| E:Einstein:R11 (energy fluctuation, both terms; momentum fluctuation of a mirror) | CORRECTED | Jan. 188-190; Sept. 823-824 | (1) The energy formula is printed only in the January paper (P10), not in the Salzburg text (P11). (2) The print writes mean(eps^2) = (R/Nk){nu h eta_0 + c^3 eta_0^2/(8 pi nu^2 v dnu)}; with R/(Nk) = 1 this is the step 5 form. (3) It comes from S = (R/N) lg W, not from the 1904 formula. (4) The mirror formula has other coefficients: (1/c)[h rho nu + c^3 rho^2/(8 pi nu^2)] f dnu tau; "the same two terms" holds for the bracket. |
| P10 pages 185-193 `[R]` | confirmed | 185-193 | received 23 January 1909; issue 15 March 1909 |
| P11 pages 817-825, discussion to 826; 21 September `[R]` | confirmed | 777-778, 817-826 | received 14 October 1909; issue 10 November 1909 |
| P8 title `[S-ocr]` | confirmed | 199 | "Zur Theorie der Lichterzeugung und Lichtabsorption" |
| P8 pages 199-206 `[C]` | confirmed | 199-206 | received 13 March 1906 |
| P10 title `[S-ocr]` | confirmed | 185 | "Zum gegenwärtigen Stand des Strahlungsproblems" |
| P11 title `[S-ocr]` | confirmed | 817 | the print has "Über die Entwicklung unserer Anschauungen über das Wesen und die Konstitution der Strahlung"; the "Ueber" in the reading list of the task file is not the print's spelling |
