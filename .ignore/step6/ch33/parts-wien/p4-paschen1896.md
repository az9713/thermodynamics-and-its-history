## E. Paschen 1896

### Head
- "2. Ueber Gesetzmässigkeiten in den Spectren fester Körper; von F. Paschen. Erste Mittheilung." Wied. Ann. 58, pp. 455-492. Signed "Hannover, Mai 1896." (p. 492); supplement "Nachtrag im Juni 1896" (p. 487); "(Fortsetzung folgt.)".
- Scan https://archive.org/details/sim_annalen-der-physik_1896_58_3 ; printed p = image n(p-411). IMG pages: 459, 460, 474-478, 489, 491, 492; all others seen as reduced contact sheets or read as machine text (OCR).

### Apparatus and method (pp. 459-462)
The body is on a platinum strip heated by a constant current (accumulator battery); a Pt/Pt-Rh thermocouple between the two folded leaves (0.1 mm each) gives the temperature; calibrated against the boiling points of water, aniline, sulphur and melting silver, gold, palladium, platinum, and NaCl at 815.4 °C (V. Meyer, Riddle, Lamb). Spectrobolometer with fluorite prism, the same as in the author's gas and dispersion work; two silver concave mirrors; reflection correction from Rubens' numbers. Bodies: platinum, soot, iron oxide, copper oxide, graphite (p. 460). This part reports iron oxide (Fe2O3) only. No cavity. Who measured: Paschen.
- Author's temperature error: less than 5° up to 800°, less than 10° at 1100°; unknown above (p. 460).
- Measurement equation: J_λT = prismatic deflection × slit-width correction dλ/dδ, reflection corrections r, R, plus the emission of the shutter at T' (about 15 °C = 288 abs.) added (pp. 462, 484). Absolute zero used: -273 (117 °C = 390).

### Data: Tabelle V, "λ_m als Function der Temperatur" (pp. 475-476), λ in μ
Columns: "Temp. °C. | absolute Temp. | λ_m beob. | λ_m ber. Fl. (5) | λ_m × T abs. beob. | Bemerkungen". The full 47 rows are transcribed in code/ch33/step6-checks/wien/c4_paschen1896.py (IMG). Ends: 390 K: 6.501, 2536; 710 K: 3.604, 2560; 1397 K: 2.005, 2800. Range of the product 2512-2801; mean of first five 2533, of last five 2755.
Tabelle VI, "J_m als Function von der Temperatur" (pp. 477-478): J_m beob. from 0.167 (390 K) to 214.1 (1397 K); all rows in the same script.

### Inference and fits (the author's)
- p. 474: λ_m × T "nahezu constant"; not strictly: (5) λ_m T^β = c with c = 1866.5, β = 0.9500; better interpolation (6) λ_m T = 2506 + 928/λ_m^2. "An beiden Formeln sieht man, wie wenig an der Constanz von λ_m × T fehlt. β ist um 5 Proc. von Eins verschieden".
- p. 474: (7) J_m = c' T^α, c' = 3.519e-16, α = 5.6577. Recomputed slope of ln J_m on ln T from Tabelle VI: 5.655. J_m T^-5 grows by a factor 2.17 from 390 K to 1397 K: not constant for iron oxide.
- p. 478: total radiation ∝ T^(α-β) = T^4.708 (not T^4).
- pp. 457-458: Paschen states Wien's 1893 laws as (4a) J_λT/J_λmT = f(λ/λ_m), (4b) J_λmT = c T^5, (4c) λ_m T = const; "Keine der erwähnten Formeln hat bisher eine einwandfreie experimentelle Bestätigung erfahren." (OCR, pp. 457-458) (Formulas of Weber, Michelson, Kövesligethy, Wien.)
- p. 487 (June): (D) J/J_m = (λ_m/λ · e^{(λ-λ_m)/λ})^α; Tabelle of α for each curve; p. 489: mean α = 5.560 (column III) and 5.213 (column II); α shows no regular run with T; a 10 % spread of α is about 5 % in J/J_m.
- p. 489: (E) J = c1 (T/(λT^β))^α e^{-c2/(λT^β)}, c1 = c' c^α e^α, c2 = α c. The print has "c T^β" in the denominator: misprint for λT^β (the print's own c1 requires λ).
- p. 491: α best 5.609; c1 = 213 100, c2 = 10 470 for iron oxide. Footnote: for β = 1 "c2 müsste dann den Zahlenwerth 2600 × 5,61 = 1460 erhalten": 2600 × 5.61 = 14586, so "1460" is a misprint (lost digit).
- Uncertainty of λ_m: none stated; scatter at near-equal T in the table: 3.188 and 3.223 at 801 K (1.1 %).

### Misprint found (check c4)
Row "1084 °C / 1357" of Tabelle V (and VI): λ_m calc 2.002, product 2723 and J_m calc 170.4 all agree with T = 1337, not 1357. The temperature (°C and absolute) is misprinted or wrong.

### The letter to Wien (pp. 491-492, IMG)
Form (G): J = c1 λ^-α e^{-c2/(λT)}. "Diese Formel würde bereits für Eisenoxyd keine ungebührlich grossen Abweichungen ergeben ... Der gute Anschluss, den die Beobachtungen für einige der schwärzeren Körper, soweit sie bisher berechnet sind, an diese Formel ergeben, liess vermuthen, dass dieselbe nicht weit von dem wahren Gesetze der Emissionsfunction entfernt sei. Hr. W. Wien, dem ich dies mittheilte, schrieb mir, dass er genau das gleiche Gesetz mit dem Werthe a = 5 aus einigen Annahmen über die Erregung der Schwingungen für den absolut schwarzen Körper schon früher abgeleitet habe, und dass er seine Ableitung nunmehr publiciren wolle."
Order of dates: Paschen signs May 1896, Wien signs June 1896; Wien's text (p. 669) says Paschen found the form "unabhängig davon". The print dates of the two issues were not seen; 58 heft 3 precedes heft 4.
