## Additive properties (pp. 640-648, all IMG). Arithmetic: `additive1887.py` (PASS)

The argument (p. 641): if a salt is completely split, most of its properties must be sums of ion properties; the law "property(KCl) − property(NaCl) = property(KNO3) − property(NaNO3)" tests it. Arrhenius says the reasoning is not strictly valid because complete dissociation is never reached in the solutions studied; for salts 80 or 90 % dissociated (nearly all salts of strong bases with strong acids) the error is not large. A second group (HgCl2, CdJ2, CdSO4, FeSO4, MgSO4, ZnSO4, CuSO4, Cu(C2H3O2)2, weak bases and acids) is far from complete dissociation. p. 642: several researchers were led to complete dissociation by additive properties (Valson 1871, 1872; Favre and Valson 1872; Raoult Ann. (6) 4, 426); chemists resisted, "nicht ohne eine gewisse Berechtigung", because at the dilutions used dissociation is never complete.

### 1. Heat of neutralisation (p. 642 equations, p. 643 table "nach Thomsen und Berthelot")
Equations (1)-(4), p. 642: (NaOH) + ½(H2SO4) − (H2O) − [Na] − ½[SO4] (1); (NaOH) + (HCl) − (H2O) − [Na] − [Cl] (2); (KOH) + ½(H2SO4) − (H2O) − [K] − ½[SO4] (3); (KOH) + (HCl) − (H2O) − [K] − [Cl] (4). Round brackets: energies of bodies whether ions or not; square brackets: energies of ions. "Offenbar ist (1) − (2) = (3) − (4), unter Annahme von vollkommener Dissociation der Salze." Exact algebra (both sides = ½(H2SO4) − (HCl) − ½[SO4] + [Cl]). Assumption: complete dissociation of all four salts (and no heat of dilution).

Table "Bildungswärmen einiger Salze in verdünnter Lösung" (heads: HCl, HBr oder HJ | HNO3 | C2H4O2 | CH2O2 | ½(CO2H)2 | ½H2SO4 | ½H2S | HCN | ½CO2; brackets = difference from the chloride column). No unit printed.

| base | chloride | HNO3 | C2H4O2 | CH2O2 | ½(CO2H)2 | ½H2SO4 | ½H2S | HCN | ½CO2 |
|---|---|---|---|---|---|---|---|---|---|
| NaOH | 13.7 | 13.7 (0.0) | 13.3 (−0.4) | 13.4 (−0.3) | 14.3 (+0.6) | 15.8 (+2.1) | 3.8 (−9.9) | 2.9 (−10.8) | 10.2 (−3.5) |
| KON [sic] | 13.7 | 13.8 (+0.1) | 13.3 (−0.4) | 13.4 (−0.3) | 14.3 (+0.6) | 15.7 (+2.0) | 3.8 (−9.9) | 3.0 (−10.7) | 10.1 (−3.6) |
| NH3 | 12.4 | 12.5 (+0.1) | 12.0 (−0.4) | 11.9 (−0.5) | 12.7 (+0.3) | 14.5 (+2.0) | 3.1 (−9.3) | 1.3 (−11.1) | 5.3 (−7.1) |
| ½Ca(OH)2 | 14.0 | 13.9 (−0.1) | 13.4 (−0.6) | 13.5 (−0.5) | — | — | 3.9 (−10.1) | — | — |
| ½Ba(OH)2 | 13.8 | 13.9 (+0.1) | 13.4 (−0.4) | 13.5 (−0.3) | — | — | — | — | — |
| ½Sr(OH)2 | 14.1 | 13.9 (−0.2) | 13.3 (−0.8) | 13.5 (−0.6) | — | — | — | — | — |

Checks: 34 bracket values; 33 correct; NH3 with ½H2SO4: 14.5 − 12.4 = 2.1, printed +2.0 (rounding of unrounded data or slip; not decided). "KON" is a misprint for KOH (checked at full size). Arrhenius (p. 643): each column is "einigermassen konstant" if the last columns are neglected; salts of weak bases and weak acids are probably partly decomposed by water. Column spreads of the bracket values (agent): HNO3 0.3, acetic 0.4, formic 0.3, oxalic 0.3, H2SO4 0.1, H2S 0.8, HCN 0.4, CO2 3.6.

### 2. Specific volume and weight (pp. 643-644)
x, y = small added quantities of the two ions; volume ≈ (1 + ax + by) litre; weight (1 + cx + dy) kilo; specific weight "1 + (c − a) x + (b − d) y". MISPRINT (agent's check): first-order expansion of (1+cx+dy)/(1+ax+by) is 1 + (c − a)x + (d − b)y; the page prints (b − d)y and calls (c − a) and (b − d) the ion constants. No data (the constants a, b are not determined). Valson found additivity. Volume change at neutralisation: additive; for salts from 19 acids "relativ genau konstante Zahlen" (Ostwalds Lehrbuch 1, 388); no table printed.

### 3. Molecular refraction equivalents (p. 645, from Ostwalds Lehrbuch p. 443; Gladstone's investigations)
Rule used (p. 644): P·(n − 1)/d is additive (n index, d density, P weight).

| salt | Kalium | Natrium | Wasserstoff | K−Na | K−H |
|---|---|---|---|---|---|
| Chlorid | 18.44 | 15.11 | 14.44 | 3.3 | 4.0 |
| Bromid | 25.34 | 21.70 | 20.63 | 3.6 | 4.7 |
| Jodid | 35.33 | 31.59 | 31.17 | 3.7 | 4.2 |
| Nitrat | 21.80 | 18.66 | 17.24 | 3.1 | 4.5 |
| Sulfat | 30.55 | — | 22.45 | — | 2×4.1 |
| Hydrat | 12.82 | 9.21 | 5.95 | 3.6 | 6.8 |
| Formiat | 19.93 | 16.03 | 13.40 | 3.9 | 6.5 |
| Acetat | 27.65 | 24.05 | 21.20 | 3.6 | 6.5 |
| Tartrat | 57.60 | 50.39 | 45.18 | 2×3.6 | 2×6.2 |

Checks: all differences agree to the last figure except Hydrat K−H (12.82 − 5.95 = 6.87, printed 6.8) and Nitrat K−H (4.56, printed 4.5): truncation, no effect on the argument. Inference (p. 645): K−Na is about equal everywhere (all salts highly dissociated); K−H is about equal for strong acids and larger for weakly dissociated acids (water, formic, acetic, tartaric).

### 4. Capillarity (p. 645): Valson's additivity follows from that of specific weight; not treated.

### 5. Conductivity (pp. 645-647)
Kohlrausch's values for dilute solutions, as printed (no unit printed; p. 645): K=48, NH4=47, Na=31, Li=21, Ag=40, H=278, Cl=49, Br=53, J=53, CN=50, OH=141, Fl=30, NO3=46, ClO3=40, C2H3O2=23, ½Ba=29, ½Sr=28, ½Ca=26, ½Mg=23, ½Zn=20, ½Cu=29. They hold only for salts of monobasic acids and strong acids and bases. For sulphates and carbonates of univalent metals (p. 646): K=40, NH4=37, Na=22, Li=11, Ag=32, H=166, ½SO4=40, ½CO3=36. For sulphates of the magnesium series: ½Mg=14, ½Zn=12, ½Cu=12, ½SO4=22.
So the law of independent migration works only for the most dissociated salts; with the activity coefficient it can be carried through for all (p. 647). Cited difficulties: Cu acetate; mercury salts (Grotrian); potassium antimonyl tartrate conducts more than 5 times worse than KCl in 0.001-normal solution (Bouty, Ann. (6) 3, 472 (1884)), where Kohlrausch's law asks for at least half.

### 6. Freezing point (pp. 647-648)
Raoult (Ann. (6) 4, 416 (1885)), ion values of the molecular lowering: monovalent negative ions 20 (Cl, Br, OH, NO3); divalent negative 11 (SO4, CrO4); monovalent positive 15 (H, K, Na, NH4); divalent or polyvalent positive 8 (Ba, Mg, Al2).
Footnote 6 (pp. 647-648), IMG: by Arrhenius's view every ion should have 18.5; Raoult "hat ... diese Körper in das allgemeine Gesetz von der Additivität der Gefrierpunktserniedrigung künstlich hineingezwungen" (forced these bodies artificially into the general law of additivity) by giving smaller values to ions of less dissociated salts; dissociation is smaller the higher the valence of the ions.

p. 648 table ("Es giebt aber sehr viele Ausnahmen ... ungewöhnlich kleine Dissociation"), ber. = computed from Raoult's ion values, gef. = found (molecular lowering):

| body | ber. | gef. | body | ber. | gef. |
|---|---|---|---|---|---|
| Schwache Säuren | 35 | 19 | Bleiacetat | 48 | 22.2 |
| Cu(C2H3O2)2 | 48 | 31.1 | Aluminiumacetat | 128 | 84.0 |
| Kaliumstibiotartrat | 41 | 18.4 | Ferriacetat | 128 | 58.1 |
| Quecksilberchlorid | 48 | 20.4 | Platinchlorid | 88 | 29.0 |

All "ber." values reproduce from 20, 11, 15, 8 (agent). CHECK OF THE t COLUMN: gef/18.5 gives Cu acetate 31.1/18.5 = 1.68 and HgCl2 20.4/18.5 = 1.10; the main table prints 1.68 and 1.11. So the t of the main table is Raoult's molecular lowering.

End (p. 648): vapour-pressure lowering, osmotic pressure, isotonic coefficient are proportional to the freezing-point lowering (Guldberg, Compt. rend. 70, 1349 (1870); van 't Hoff l.c. p. 20; de Vries, Pringsheims Jahrbücher 14, 519 [1883 as printed]) and are not treated. NOTE: chapter 29 cites the de Vries paper as 1884; Arrhenius prints 1883.
