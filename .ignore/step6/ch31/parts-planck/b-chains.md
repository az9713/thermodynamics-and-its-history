## 5. Chains of the results and own checks

Scripts in code/ch31/step6-checks/planck/, run with `python -X utf8 -I`, all end in PASS: planck_1879.py, planck_1887.py, planck_1896.py, planck_1897.py, modern_clausius.py, clausius_vol3.py.

### E:Planck:R1, Planck's statement of the second law
| year | steps (page or equation) | gaps |
|---|---|---|
| 1879 | axiom (footnote pp. 10-11); S = c log T + k log v (3)-(5); two and n gases (7)-(21); any body by a cycle with ideal-gas reservoirs (32)-(37); two bodies (39)-(46); statement pp. 36-37 | only bodies fixed by T and v; extension to all nature "hypothetical" (p. 43); the converse needs enough reversible routes |
| 1887 | axiom p. 564; definition p. 565; principle pp. 565-566 | existence proof not in the memoir; converse not derived |
| 1897 | axiom § 116; §§ 117-118; gas entropy (51)-(53); sums (54)-(56); § 126; §§ 128-129 gives ΣQ/ϑ <= 0; (60) | general system asserted by analogy (§ 132); mixtures and dilute solutions need ideal semipermeable walls, ideal gas law, first-order linearity and continuity to the gas state |

### Modern derivation from the Clausius inequality, with each assumption
Assumptions. M1: no cyclic device can have as its only effect the taking of heat from one reservoir and the doing of equal work. M2: the absolute temperature T is such that a reversible Carnot engine exchanges heats in the ratio of the temperatures. M3: any two equilibrium states of the system can be joined by a reversible path. M4: the system's entropy is defined by equilibrium states.
1. Let the system run any cycle and take heat dQ_i at boundary temperature T_i. Let a reversible Carnot engine between one reservoir T0 and T_i supply each dQ_i. It takes T0 dQ_i / T_i from the reservoir (M2).
2. After the cycle the system and the engines are unchanged. The total has taken Q0 = T0 ∮dQ/T from one reservoir and done work Q0. M1 gives Q0 <= 0, so ∮dQ/T <= 0.
3. A reversible cycle can run backwards, so also -∮dQ/T <= 0. Then ∮dQ_rev/T = 0.
4. So S(B) - S(A) = ∫_A^B dQ_rev/T does not depend on the reversible path (M3, M4).
5. Run a real process from A to B and return reversibly. Step 2 gives ∫_A^B dQ/T - (S(B) - S(A)) <= 0. So S(B) - S(A) >= ∫_A^B dQ/T.
6. With no heat exchange, S(B) >= S(A). For several bodies the entropies add.
7. If S(B) = S(A) with no heat exchange, the cycle of step 5 has Q0 = 0: the process can be undone with no lasting change. So an irreversible process gives S(B) > S(A).
What the script checks: (dU + p dV)/T is exact for the ideal gas; the two-reservoir bound 1 - T_C/T_H; positive entropy change in free expansion and in conduction. Steps 1-7 are the proof; the script does not prove them.
Scope: this is a law of thermodynamics from M1. Statistical mechanics gives it only with overwhelming probability; no paper read here argues that for Planck.

### D:Clausius:R11, the last version of the gas theory
| step | page or equation | check |
|---|---|---|
| pressure and translational energy | I; p = n m u²/3v | dK/dU = 0.615 (p. 36) |
| mean path with size correction | II (12), (12a) | factor 5/16 (4π/3) = 5π/12 |
| viscosity | III (1)-(25) | 0.395, 0.559, 20.23 recomputed |
| heat conduction | IV § 22 | not recomputed |
Gaps: Sections I-IV were not read line by line. No derivation of this volume uses or states the second law in Sections I-IV.

## 6. Measured findings
None. No text read here reports a new measurement. Clausius uses measured inputs (Regnault's density of air, 0.0012932).

## 7. Inputs from other persons
| person | what is used | where |
|---|---|---|
| Clausius | second law, entropy, inequality | 1879, 1887, 1897 |
| Gibbs | entropy of a gas mixture; dissociation theory | 1897 p. 201; 1891 p. 655 |
| Helmholtz | free energy | 1897 §§ 141-142 |
| Massieu, Horstmann, Rankine, Kirchhoff | functions and vapour equations | 1887 pp. 570-575 |
| Ostwald | name "perpetuum mobile zweiter Art"; law of dilution | 1897 p. 80; 1891 p. 655 |
| Maxwell | Theory of heat (German editions); viscosity formula of 1860 | 1882 p. 475; Clausius p. 98 |
| Boltzmann | objection to Kirchhoff's proof; reversal argument | 1894-95 |
| Kirchhoff | the proof of the Maxwell law | Lectures, 1894, pp. 145-148 |
