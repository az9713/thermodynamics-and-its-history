## The comparison table (pp. 634-636, IMG) and its recomputation

Script: `code/ch30/step6-checks/dissociation/table1887.py` (holds all 90 rows as read on the image; prints PASS).

Heads as printed: "Substanz | Formel | α | i = t | 18·5 | i = 1 + (k − 1) α". The third column is "der Wert des Aktivitätskoeffizienten (Lodges Dissociation ratio)". k is NOT a printed column; the k used below is the agent's (number of ions from the formula), with examples of p. 633 (KCl 2; BaCl2, K2SO4 3).

Counts (agent's count): 90 substances: non-conductors 12, bases 15, acids 23, salts 40. Rows with both i values: 86 (tetramethyl- and tetraethylammonium hydrate share one bracket, one column each; CuCl2 and ZnCl2 likewise).

### The column i = 1 + (k − 1)α
75 rows reproduce exactly from the printed α; 13 differ by 0.01: Ba(OH)2 2.67 (2.68), Ca(OH)2 2.59 (2.60), H2SO4 2.19 (2.20), H2SeO4 2.31 (2.32), oxalic 1.49 (1.50), tartaric 1.11 (1.12), malic 1.07 (1.08), K2SO4 2.33 (2.34), (NH4)2SO4 2.17 (2.18), Ba(NO3)2 2.13 (2.14), Sr(NO3)2 2.23 (2.24), Ca(NO3)2 2.33 (2.34), HgCl2 1.05 (1.06). All 13 have k = 3 and lie within the rounding of a two-decimal α. So: rounding (α carried with more places), not misprint. No row fails.

### The column i = t/18.5
The table prints no t. The column cannot be recomputed from the paper itself. See the unit flag and the sample check against Raoult.

### Sources of the columns (p. 636, IMG)
- Freezing: Raoult, Ann. de ch. et de phys. [5] 28, 133 (1883); [6] 2, 66, 99, 115 (1884); [6] 4, 401 (1885). "Die drei letzten Ziffern in der vorletzten Kolumne" (CdI2 0.94, Cd(NO3)2 2.32, CdSO4 0.75) are NOT Raoult's but Rüdorff's older data, taken from Ostwald's Lehrbuch 1, 414; Rüdorff used very large quantities, so these three "nicht allzugrosse Genauigkeit beanspruchen können".
- α: Kohlrausch, Wied. Ann. 6, 1 and 145 (1879); 26, 161 (1885); Ostwald (acids and bases), J. f. prakt. Ch. [2] 32, 300 (1885); [2] 33, 352 (1886); Z. phys. Chem. 1, 74 and 97 (1887); a few from Grotrian, Wied. Ann. 18, 177 (1883) and Klein, Wied. Ann. 27, 151 (1886). Arrhenius computed α (who averaged: Arrhenius).
- CuCl2 and tetramethylammonium hydrate had no conductivity data; α of ZnCl2 and of tetraethylammonium hydrate are set beside them (pp. 636-637).

### Uncertainty, as the author states it (p. 636, IMG)
α from Ostwald: errors of i "dürften nicht mehr als 5 Prozent erreichen"; from Kohlrausch somewhat less sure (the limit of the molecular conductivity is hard to compute); from Grotrian and Klein: 10 to 15 per cent in unfavourable cases; Raoult: hard to estimate, "Fehler von 5 Prozent (oder sogar etwas mehr) nicht unwahrscheinlich".
Temperatures (p. 637): freezing values slightly below 0 °C; conductivity of acids and bases (Ostwald) at 25 °C, the others at 18 °C.

### Agreement, computed by the agent (not in the paper)
d = i(freezing) − i(conductivity); relative value = |d| / i(conductivity).

| set | n | mean d | mean abs d | rms d | mean relative | rows > 10 % | rows > 15 % |
|---|---|---|---|---|---|---|---|
| all rows with both values | 86 | −0.038 | 0.140 | 0.224 | 9.0 % | 22 | 13 |
| non-conductors | 12 | −0.057 | 0.063 | 0.074 | 6.3 % | 1 | 1 |
| bases | 13 | −0.012 | 0.068 | 0.090 | 4.7 % | 2 | 1 |
| acids | 23 | +0.043 | 0.174 | 0.304 | 11.8 % | 7 | 5 |
| salts | 38 | −0.090 | 0.169 | 0.230 | 9.7 % | 12 | 6 |
| electrolytes without his 7 named exceptions (H2SiF6, MgSO4, FeSO4, CuSO4, ZnSO4, CdSO4, CdI2) | 67 | −0.009 | 0.118 | 0.191 | 7.0 % | 14 | 5 |

Pearson correlation of the two columns: 0.926 (86 rows), 0.905 (74 electrolyte rows).
The stated 5 per cent for each column does not cover the spread: 43 of 86 rows differ by more than 5 per cent. The non-conductor rows are not a test of dissociation (α = 0 gives i = 1 by construction); they test the value 18.5.

### Rows with |d| ≥ 0.15 (agent's list) and what Arrhenius says
| substance | freezing | conductivity | d | in the paper |
|---|---|---|---|---|
| H3PO4 | 2.32 | 1.24 | +1.08 (+87 %) | NOTHING (the largest disagreement in the table; p. 641 lists H3PO4 only as weakly dissociated) |
| H2SiF6 | 2.46 | 1.75 | +0.71 | p. 637: excluded; it breaks into 6 HF and SiO2 (Ostwald) |
| CdI2 | 0.94 | 1.56 | −0.62 | p. 639: exception; association (Hittorf); Rüdorff datum |
| CdSO4 | 0.75 | 1.35 | −0.60 | p. 639: exception; association; Rüdorff datum |
| HIO3 | 1.30 | 1.73 | −0.43 | NOTHING |
| ZnSO4, CuSO4, MgSO4, FeSO4 | 0.98, 0.97, 1.04, 1.00 | 1.38, 1.35, 1.40, 1.35 | −0.35 to −0.40 | p. 639: exception; association |
| Na2SO4 | 1.91 | 2.24 | −0.33 | nothing |
| Ca(NO3)2 | 2.02 | 2.33 | −0.31 | nothing |
| AgNO3 | 1.60 | 1.86 | −0.26 | nothing |
| SrCl2, MgCl2, CaCl2 | 2.76, 2.64, 2.70 | 2.50, 2.40, 2.50 | +0.26, +0.24, +0.20 | nothing |
| H2SO3, oxalic | 1.03, 1.25 | 1.28, 1.49 | −0.25, −0.24 | nothing |
| LiCl, LiOH | 1.99, 2.02 | 1.75, 1.83 | +0.24, +0.19 | nothing |
| K2SO4, H2SeO4, (NH4)2SO4 | 2.11, 2.10, 2.00 | 2.33, 2.31, 2.17 | −0.22, −0.21, −0.17 | nothing |
| aniline, phenol | 0.83, 0.84 | 1.00, 1.00 | −0.17, −0.16 | nothing |
| P(OH)3 | 1.29 | 1.46 | −0.17 | nothing |
