## Part F. Chains of the result ids

### E:Nernst:R1. Diffusion of an electrolyte (1888)

| Step | Content | Where | Label |
|---|---|---|---|
| 1 | Osmotic pressure p = p₀c drives each dissolved substance; force per mole −(1/c)dp/dx | ZPC 2, p.615 | model of the time (van 't Hoff) |
| 2 | Terminal speed = force/K; so S = −(qz p₀/K) dc/dx, and Fick's law follows with k' = p₀/K | p.615, eq.(2) | exact under the assumptions |
| 3 | Ionic friction from conductivity: J = 0.8917 × 10⁴/u kg | p.618, eq.(3) | measurement equation (Kohlrausch) |
| 4 | Both ions have the same p (local neutrality) | p.619 | assumption |
| 5 | A potential P acts on both ions; zero current fixes dP/dx = (1/c)(u−v)/(u+v) dp/dx | p.621, eqs.(5),(6) | exact under the assumptions |
| 6 | Eq.(9): S = −1.121 × 10⁻⁴ qz p₀ · 2uv/(u+v) · dc/dx | p.621 | exact under the assumptions |
| 7 | Eq.(10): k = uv/(u+v) · 0.04768 × 10⁷ cm²/day at 18° | p.622 | number (recomputed 0.04766) |
| 8 | Comparison with 20 salts | pp.627–628, Tab.3 | measured finding against theory |

Gaps in the print: the signs and the single-ion potential P are handled by force balance, not by a flux equation; the no-solvent-flow assumption is not stated. The modern proof adds: the flux equation J_i with one D_i for both forces, A1–A6 of part E, general valence (the 1888 paper says that this "fällt es nicht schwer" but does not print it).

### E:Nernst:R2. The electrode, the "solution tension", and no E°

| Step | Content | Where | Label |
|---|---|---|---|
| 1 | Definition of a reversible electrode | ZPC 4, p.147 | definition |
| 2 | dE = −V dp with pV = p₀ gives E = A − p₀ ln p | pp.147–148 | exact for ideal ions |
| 3 | E = p₀ ln (P/p), P "eine andere Konstante" | p.148, eqs.(6),(7) | integration constant |
| 4 | P read as a pressure, the "elektrolytische Lösungstension" of the metal | pp.150–153; earliest printing found: Sitzungsber. 1889, pp.86–88 | model of the time |
| 5 | Electrodes reversible to the anion: E′ = p₀ ln (p/P′) | pp.148–149, eq.(8) | same |
| 6 | Eq.(18): E = (p₀/w) ln (P/p) + (p₀/w′) ln (P′/p′) + A | pp.176 ff. | A is the metal–metal contact term |

No standard electrode potential and no activity occur. The memoir has P, P′ (dimension of a pressure) and leaves their absolute values open (pp.180–181). The word "Aktivitätskoeffizient" occurs in 1888 in the sense of Arrhenius (fraction of dissociated molecules), not in the modern sense. The 1889 memoir does not use it (OCR search of the memoir text; only "inaktiven Molekeln", p.144). A modern reader can write P as exp of a standard potential, E° = (RT/nF) ln(P/p_ref), but that is a later translation.

### E:Nernst:R3. Junction and concentration cell (1888, 1889)

| Step | Content | Where | Label |
|---|---|---|---|
| 1 | Junction by integration of (6): 0.0235 (u−v)/(u+v) ln p₁/p₂ volt | 1888 p.635, eq.(16) | earliest printing found |
| 2 | Superposition principle: e.m.f. unchanged when all ion pressures are multiplied by n | 1889 pp.133–136 | argument with a gap that the author states (p.136), tested by experiment |
| 3 | Junction again by reversible work, eqs.(1)–(3): 0.860 T (u−v)/(u+v) ln(p₁/p₂) × 10⁻⁴ V | pp.136–138 | exact under the assumptions |
| 4 | Electrode forces (7), (8) | pp.147–149 | see R2 |
| 5 | Sum: E_II = 0.860 T · 2v/(u+v) · ln(p₂/p₁) × 10⁻⁴ (cation-reversible); P cancels | p.154, eqs.(9),(10) | exact algebra |
| 6 | E_III = 0.860 T · 2u/(u+v) · ln(p₁/p₂) × 10⁻⁴ (anion-reversible) | p.155, eq.(11) | same |
| 7 | General valence: eqs.(18),(19) | pp.176–180 | printed for valences w, w′ |
| 8 | Test of the silver cell: 0.0608 V computed (recomputed 0.0607), corrected 0.0572, observed 0.055 | pp.155–156 | measured finding |

The modern proof adds: the reversible-work derivation with the transference number (part E.4), which needs no P; the statement of the limit c → 0; activities for finite c.

## Part G. Measured findings

For each finding: (a) measurement equation; (b) data and who measured or averaged; (c) inference; (d) uncertainty.

**G1. Diffusion coefficients (1888, Tab.3).** (a) k from Fick's law. (b) Full table in part A.4. Measured: Scheffer, Schumeister, de Heen, Wroblewski; Graham computed by Stefan. Reduced to 18° and averaged: Nernst. Theory: eq.(10). (c) The authorʼs: agreement "lässt nichts zu wünschen übrig" (p.628). Agent's recomputation: mean signed deviation −3.5%, mean absolute 5.6%, largest 12.9%. (d) Author: k at least 5–8%, u and v 2–3%.

**G2. Mixed diffusion (1888, Tab.4, 5).** (a) weight ratio in the outer vessel against the ratio of ion speeds. (b) Marignac measured; Nernst computed III (part A). (c) Approximate theory: agreement for similar speeds (differences −0.08 to +0.13), disagreement as expected for very different speeds (HCl/KCl 3.0 against 5.3). (d) none given.

**G3. Liquid chain of one kind (1889, Tab. I).** (a) eq.(4). (b) Nernst: 0.0146 V and 0.0101 V. (c) Ratio 1.45 against ln10/ln5 = 1.43. Absolute values are 0.80 and 0.79 of eq.(4) (agent). (d) Electrometer and compensation to 1/10000 V (p.141); no error of the result printed.

**G4. Gas constant from liquid chains (Tab. II–IV).** (a) eqs.(4),(5) solved for the constant. (b) Part B.3; e.m.f. by Nernst; transport numbers by Loeb and Nernst. (c) Nernst finds 0.78 and 0.72 × 10⁻⁴ against 0.860 ("Discrepanz von 6 bez. 13%" after a conductivity correction). (d) Author: 1% error in u, v is enough to spoil the rows with small differences.

**G5. Silver concentration cell.** (a) eq.(10). (b) 0.055 V, mean of many determinations by Nernst; v/(u+v) = 0.527 from Hittorf and from Loeb and Nernst. (c) computed 0.0572 after correction. (d) none printed.

**G6. Twelve electrolytes with calomel electrodes (Tab. V).** (a) eq.(11) with conductivity ratio (column V) and with concentration ratio (column VI). (b) Part B.6; e.m.f. by Nernst, conductivities by Kohlrausch. (c) (observed − column V)/column V: HCl −1.0, −1.4%, HBr +1.6, KCl −1.8, NaCl −1.5, LiCl +5.4, NH₄Cl +2.8, NaBr +3.2, NaAc +9.3, NaOH −2.7, KOH +16.8, NH₄OH +27.7%. (d) means reliable to 1–2% in most cases (pp.156–158). Column V recomputes within 0.0003 V in 11 of 12 rows from Kohlrausch's conductivities interpolated in log m; the exception is the bracketed NH₄OH row: 0.0161 V recomputed against 0·0188 V printed (part D.1).

**G7. Junction of two electrolytes (§10, Tab. VI).** (a) By eq.(8) the electrode terms cancel. (b) Nernst, 18°. HCl|KCl 0.0275 V at 0.098/0.100 and 0.0276 V at 0.0098/0.010. (c) Independent of the common concentration. (d) each Tab. VI value uncertain to 0.001 V. The HCl rows are read at 0.086 normal; their meaning depends on the dissociation assigned to HCl (part D.2).

**G8. Thermocells (Tab. VII–IX).** (a) quotient (E₂−E₁)/((t₂−t₁) ln(μ₁/μ₂)), theory 0.860 × 10⁻⁴. (b) Nernst. (c) printed means 0.895, 0.697, 0.925, total 0.839; recomputed 0.904, 0.639, 0.923, total 0.822. (d) none printed.

**G9. Combined cell (pp.168–169).** (a) sum of three parts. (b) Nernst: 0.118 V at 18°. (c) printed sum 0.1222 V; part (1) recomputes 0.0607, not 0.0613; if HCl is as dissociated as KCl, part (3) is 0.0276 and the sum is 0.1277 V, 8% above observation (part B.7). (d) none printed.

## Part H. What Nernst says of the persons named in the task

| Person | 1888 | 1889 | Class |
|---|---|---|---|
| van 't Hoff | the osmotic-pressure "Hypothese" (pp.613, 637) | the basis (p.131); his vapour-pressure law (p.164) | use of work |
| Arrhenius | dissociation and "Aktivitätskoeffizient" (pp.618, 622, 637) | full dissociation (p.132); interpretation of van 't Hoff's law (p.164) | use of work |
| Ostwald | footnote on neutrality (p.619), temperature data (p.623) | "Ostwald und Nernst" (p.132); unpublished zinc data (Sitzungsber. p.89); thanks (p.181) | tie (D) and use of work |
| Planck | "vgl. auch Planck, Wied. Ann. 32, 499" (p.618) | second to derive van 't Hoff's law; his suspicion of a dissociation (p.164) | use of work |
| Boltzmann | not named | process for the work of gas diffusion (p.168) | use of work |

**Thanks (tie, quote, ZPC 4, p.181, IMG):** "Zum Schlusse dieser Arbeit erfülle ich die angenehme Pflicht, meinem hochverehrten Chef, Herrn Professor W. Ostwald, für die vielfache Anregung bei Ausführung dieser Arbeit meinen herzlichsten Dank auszusprechen. Auch meinem verehrten Kollegen, Herrn Dr. J. Wagner, bin ich für die freundliche Überlassung titrierter Lösungen grossen Dank schuldig." The 1888 paper thanks nobody.
