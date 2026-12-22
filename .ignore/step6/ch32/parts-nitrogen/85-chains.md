## 5. Chains of the result ids, with the modern steps

### B:Rayleigh:R1 (the discrepancy of 1892)
N92 p. 512: method 1 (copper) and method 2 (ammonia), difference about 1/1000. p. 513: oxygen (about 1 per cent needed, none found), hydrogen (added on purpose, no effect), dissociation asked. Gap: no weights.
Modern step, share of nitrogen that comes from ammonia. Assume: the ammonia removes all O2 by 4 NH3 + 3 O2 -> 2 N2 + 6 H2O; dry air has O2 fraction x = 0.2095 (agent's value); all other gas is counted as nitrogen. For 1 mole of O2 in air there are (1-x)/x = 3.773 moles of other gas, and 2/3 mole of new N2. Share f = (2/3)/(2/3 + 3.773) = 0.150 = 1/6.7 (A94 and RI95: about 1/7).
If the air-to-chemical deficiency of pure chemical gas is d = (2.3102 - 2.2990)/2.3102 = 0.485 per cent, the ammonia-method gas is light by f d = 1/1374. Rayleigh prints "about 1/1000" (agent's calculation; no interpretation).

### B:Rayleigh:R2 (the discrepancy of 1894)
D93 p. 146 -> A94 pp. 340-344 -> RR95 pp. 187-192. What changed between 1/1000 and 1/2 per cent: oxygen in place of air in the ammonia method, so that all of the nitrogen is from ammonia (D93 p. 146; A94 p. 340). Arithmetic: 0.485 per cent / 0.150 share gives a factor 6.7; RI95 p. 525 says "some five times" (1/1000 to 1/2 per cent).
Modern step, oxygen excluded (A94 p. 341): the globe weights of O2 and N2 are 2.62760 and 2.31082 g, so a mole fraction y of O2 raises the weight by 0.1371 y. For 1/200, y = 1/27 (print 1/30) = 1/5.7 of the oxygen of air (print "one sixth").

### Argon share that explains 2.3102 against 2.2990 (agent's estimate)
Assume: ideal mixture at equal volume, temperature, pressure; chemical gas is pure N2; the atmospheric gas is N2 with mole fraction a of argon. Then W_atm = (1 - a) W_N + a W_Ar, so a = (W_atm - W_N)/(W_Ar - W_N). W_Ar = 2.62760 x 19.9/16 = 3.268 g. The weights must both carry, or both omit, the contraction correction. With 2.3108 and 2.2996: a = 1.156 per cent. In air: a x 0.7905 = 0.91 per cent (the factor is the agent's; RR95 p. 221 prints 0.79). With density 20.6 (first estimate): 1.03 and 0.82 per cent. Authors: "approximately 1 per cent. of the 'atmospheric' nitrogen" (p. 214); 0.0104 and 0.0103 (p. 221, "too high" densities note).

### B:Rayleigh:R4 (densities, and what enters Avogadro)
D93 pp. 146-148: weight w (corrected for contraction) x 0.99914 (pp. 146-147: reduction to 760 mm of mercury at 0 C under the gravity of Paris) / water content 1836.52 cc = density. Air 0.00129327, O2 0.00142952, N2 0.00125718 g/cc. H2 = O2/15.882 = 0.000090009 (computed). Ratio 15.882 is H92 p. 461: 2.51777/0.158531.
Equality of molecules in equal volumes holds only in the limit of low pressure (C05 p. 352). So a molecular weight ratio is the ratio of densities times the ratio of the (1 + alpha p) factors (below).

### B:Rayleigh:R9 (the limit of low pressure)
C05 pp. 365-369: measure B; with pv = PV(1 + alpha p), B = (1 + alpha/2)/(1 + alpha), printed as B = 1 - alpha/2, alpha = 2(1 - B). Exact solution of the linear law: alpha = 2(1 - B)/(2B - 1) (agent; the difference changes M of N2O by 0.0019 and of CO2 by 0.0014).
Modern derivation. Assume one pure gas, molar mass M, virial equation p V_m = R T (1 + B2/V_m + C/V_m^2). With density rho = M/V_m: p = (rho R T/M)(1 + B2 rho/M + C (rho/M)^2). Put rho = (M p/(R T))(1 + c1 p + c2 p^2) and compare the powers of p: c1 = -B2/(R T), c2 = (2 B2^2 - C)/(R T)^2 (checked with SymPy, compress.py). Therefore M = lim (rho R T/p) for p -> 0, and M = (rho R T/p)(1 + B2 p/(R T) + O(p^2)). To first order p V_m = R T (1 + B2 p/(R T)), so alpha = B2/(R T) at temperature T in units of 1/pressure. For two gases at the same T and p: M1/M2 = (rho1/rho2)(1 + alpha1 p)/(1 + alpha2 p). Conditions: T must be the temperature of the filling (0 C); C05 takes alpha at room temperature and moves it to 0 C by the Berthelot form (p. 367). That move is a model of the time.
Result p. 369 (O2 = 32): N2 28.005 -> 28.016; H2 2.0149 -> 2.0173; CO 28.000 -> 28.003; CO2 44.268 -> 44.014; N2O 44.285 -> 43.996.

### Measurement equation of one weighing (modern)
Balance with a dummy globe of external volume V_e (D93 p. 135). Full: G + m - rho_a V_e + w_f = D. Empty: G - rho_a (V_e - dV) + w_e = D, with dV the shrinkage of the evacuated globe. Hence m = w_e - w_f + rho_a dV. rho_a dV = 0.00056 g (D93; 0.000533 g in H92 p. 461). Buoyancy of the weights is neglected (D93 pp. 138-140). Residual gas in the "empty" globe is neglected. The A94 tables omit rho_a dV (p. 342); RR95 p. 189 says to add 0.0006.
