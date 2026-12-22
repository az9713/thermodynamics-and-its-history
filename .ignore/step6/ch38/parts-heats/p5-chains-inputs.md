## G. Chain of each main result

Reader check: with the agent's steps in A.3 and C.3, a reader with PhD-level mathematics can check each algebra step. The postulates stay postulates.

### G.1 Einstein 1907: atomic heat of a solid (label: derivation inside a model of the time)

1. Canonical distribution dW = C e^{-NE/RT} dp_1...dp_m for a small subsystem: eq. (2), p. 181. Input from Ann. 11 (1903).
2. Collect by energy: dW = C e^{-NE/RT} omega(E) dE: eq. (3), p. 181.
3. Linear oscillator: omega constant: eq. (3a), p. 182. Then mean E = RT/N: eq. (4), p. 182.
4. Resonator relation mean E = (L^3/8 pi nu^2) rho_nu: eq. (5), p. 182 (Planck 1900, input). With (4) it gives eq. (6), which is correct only for large T/nu.
5. Change: omega = 0 except near 0, epsilon, 2 epsilon, ..., with the same weight A for each: pp. 182-183. POSTULATE, not derived.
6. Mean E = epsilon/(e^{N epsilon/RT} - 1): p. 183 (geometric series, agent's step).
7. epsilon = (R/N) beta nu: eq. (7), p. 183. "gemäß der Quantenhypothese": input.
8. Solid: each atom is three independent sine oscillators of one frequency nu: pp. 184-185. ASSUMPTION.
9. Differentiate to T: c = 5,94 e^{u} u^2/(e^{u} - 1)^2, u = beta nu/T: eq. (8), p. 186; sum over kinds: eq. (8a).
Gaps: (a) step 5 has no derivation; (b) one frequency and independence: the author calls a fixed frequency "ohne Zweifel unzulässig" (p. 188); (c) no statement on c_p against c_v.
Note (agent): steps 4 and 6-7 are not necessary for each other. The specific heat uses only steps 1-2 and 5-9. Steps 3-4 show why the old weight fails.
Modern proof (agent's step): levels E_n = (n + 1/2) h nu. Z = sum e^{-E_n/kT} = e^{-h nu/2kT}/(1 - e^{-h nu/kT}). U = kT^2 d ln Z/dT = h nu/2 + h nu/(e^{h nu/kT} - 1). For 3N such oscillators C = 3Nk u^2 e^u/(e^u - 1)^2, u = h nu/kT. The term h nu/2 does not depend on T.

### G.2 Einstein 1907: the diamond test (label: measured finding compared with the formula)

1. Weber measures heats per gram from 0 degC (B.2-B.4).
2. Difference quotients give "true" heats at midpoints (B.5); platinum calorimetry gives the three high points (B.6).
3. Landolt-Börnstein table 139a prints them (B.7).
4. Einstein multiplies by 12 and adds 273 (table p. 190).
5. One point (331,3 K; 1,838) fixes x = 0,25 and lambda = 11,0 um (p. 190). Then each x = TL/(beta lambda).
6. The 12 points lie "nahezu auf der Kurve" (p. 190). Residuals: A.4.
Gaps: one adjusted constant; no uncertainty stated by Einstein; point 520,0 carries Weber's error.

### G.3 Einstein 1911a: wavelength from compressibility (label: approximation; order of magnitude by intent)

1. Cubic lattice, 26 neighbours at one distance d, central neighbour forces a Delta: p. 171.
2. d from (4/3) pi d^3 = 8 v/N: eq. (1), p. 172.
3. One molecule moves, neighbours at rest, sphere average: force -(26/3) a x: p. 172.
4. nu and lambda: eqs. (2), (2a), p. 172.
5. Work of uniform compression in two ways: kappa = (18/26) v/(a d^2 N): eq. (3), p. 173.
6. Remove a and d: lambda = 1,08.10^3 M^{1/3} rho^{1/6} kappa^{1/2}: p. 173.
7. Silver: 73 um against 90 um from Nernst's a = 162 K: p. 174.
Gaps: the 26 neighbours are not at one distance (author says so); neighbours at rest (removed in 1911b); only compression tests the force law; kappa at 18 degC used (footnote p. 173). A modern treatment gives a spectrum of lattice frequencies, not one value. That proof is not short and is not given here.

### G.4 Einstein 1911b: no sharp frequency (label: estimate)

1. Neighbours move with random phases: p. 681.
2. Energy received in half a period: mean square (pi^2/8) a^2 (mean A^2)^2 sum cos^2: p. 682.
3. sum cos^2 = 10: p. 682 (a 3x3x3 block gives 26/3, agent).
4. Root mean square energy change / mean energy 5 a mean A^2 = 0,70: p. 683.
Gaps: independent random phases; the trial motion is not self-consistent (author, p. 683).

### G.5 Einstein 1911b: frequency formulae from dimensions (label: heuristic)

1. Quantities m, d, kappa; only nu = C (d/(m kappa))^{1/2}: p. 688. Agent's check: d/(m kappa) = cm/(g cm^2/dyn) = dyn/(g cm) = 1/s^2.
2. C is of order one: "nicht mit voller Strenge" (p. 687). ASSUMPTION.
3. With m, d and tau = R T_s/N: Lindemann's formula: p. 689.
Gap: C is not fixed. Printed 1,9.10^7 for N^{1/3} is wrong (D.3, p. 688).

### G.6 Einstein 1911b: heat conduction (label: estimate that fails against the measurement)

pp. 690-693: k = alpha (9/13) nu v^{-1/3} N^{-2/3} dW/dT; KCl 0,0007 alpha against 0,016 measured (Eucken). Gaps: alpha not determined; factor 2 between kinetic and total energy (agent, p. 691).

### G.7 Nernst and Lindemann form, as Einstein reads it

p. 686: half the time nu, half nu/2. An empirical form. No derivation in Einstein's text. Task coldmeasure owns the form.

## H. Inputs from other persons

| Paper, page | Input | Citation as printed | Opened |
|---|---|---|---|
| 1907, p. 181 | distribution (2) | A. Einstein, Ann. 11 (1903), p. 170 f. | NO (chapter 35) |
| 1907, p. 182 | eq. (5) | M. Planck, Ann. 1, p. 99, 1900 | NO (chapter 34) |
| 1907, p. 182 fn. | discrete weights | Planck, Vorlesungen 1906, §§ 149, 150, 154, 160, 166 | NO |
| 1907, p. 185 | several movable masses per atom | Drude, Ann. 14, p. 677 (1904) | NO |
| 1907, p. 188 | atomic heats of the light elements | Lehrbuch der Chemie of Roskoe | NO |
| 1907, p. 189 | infrared wavelengths | tables of Landolt and Börnstein | NO (this table) |
| 1907, p. 190 | diamond data of H. F. Weber | "den Tabellen von Landolt und Börnstein" | YES: 3rd ed. 1905, table 139a p. 384; data confirmed (B.7) |
| Weber p. 393 | platinum heat | Pouillet, Compt. rend. 3, 782 (1836) | NO |
| Weber p. 376 ff. | ice calorimeter | Bunsen, Ann. 141, 1 (1870) | NO |
| 1911a, p. 170 | the question | Sutherland, Phil. Mag. (6) 20, p. 657, 1910 | YES (F.1) |
| 1911a, p. 173 | compressibilities | E. Grüneisen, Ann. 25, p. 848, 1908 | YES: leaf 27; Ag 0,92, Cu 0,74 |
| 1911a, p. 174 | a = 162 for silver | Nernst, Bulletin des Seances de la Société franç. de Phys. 1910, 1 fasc. | NO |
| 1911a note, p. 590 | priority | Madelung, Nachr. Göttingen 1909, 1910; Phys. Z. 11, 898 | YES: Phys. Z. only (F.2) |
| 1911b, p. 685 | two-frequency form | Nernst and Lindemann, Sitzungsber. 22, 1911 | NO (task coldmeasure) |
| 1911b, p. 689 | melting-point formula | Lindemann, Physik. Zeitschr. 11, p. 609, 1910 | NO |
| 1911b, p. 689 | data | Nernst, Sitzungsber. 13, p. 311, 1911 | NO (task coldmeasure) |
| 1911b, p. 692 | conductivity of KCl | A. Eucken, Ann. 34, p. 217, 1911 | NO |
