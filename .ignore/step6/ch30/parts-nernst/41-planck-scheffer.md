### D.2. Planck 1890 (two papers) and Scheffer 1888

#### Planck, first paper (named only; outside the result ids)

M. Planck, "Ueber die Erregung von Electricität und Wärme in Electrolyten", Annalen der Physik und Chemie (Wiedemann), N. F. 39 (1890) 161 ff. Dateline "Berlin, December 1889" (OCR). Scan: https://archive.org/details/sim_annalen-der-physik_1890_39_2 (p.161 = leaf 0). Read: pp.162–163 (OCR only).

What the pages say (historical claim, D, OCR): Planck credits Nernst with the diffusion coefficients and the voltages that follow from the combined action of the partial osmotic pressures and the electrostatic forces of the ionic charges ("Nernst hat nämlich lediglich aus dem Zusammenwirken der osmotischen Partialdrucke und der von den Ladungen der Ionen ausgehenden electrostatischen Kräfte..."). Planck judges Nernst's assumption (no free electricity in the interior) as very nearly correct and sufficient for Nernst's purpose, but exact only for infinitely large ionic charges. Planck then gives a stricter treatment with electrostatics and hydrodynamics. Class: Judgement in print. The paraphrase after the quoted words is by the agent; check the image before the chapter quotes more.

#### Planck, second paper

M. Planck, "Ueber die Potentialdifferenz zwischen zwei verdünnten Lösungen binärer Electrolyte", Wied. Ann. 40 (1890) 561–576. Dateline "Berlin, Mai 1890". Read in part to the Physikalische Gesellschaft zu Berlin on 18 April 1890. Scan: https://archive.org/details/sim_annalen-der-physik_1890_40_8 (p.561 = leaf 0; p.575 = leaf 14).

p.561 (IMG), first words: "Die von Nernst aufgestellte und dann von mir strenger begründete Theorie der Electricitätserregung in verdünnten electrolytischen Lösungen..." Planck says that for two different solutions, Nernst's work and Planck's first paper covered only the same electrolyte at two concentrations. The new paper does the general case.

What it adds (exact theorem within the model; not derived again here): the potential difference between two dilute solutions of different binary electrolytes. For equal total concentration it reduces to 0,0577 Volt times the logarithm of a ratio of mobility sums (IMG/OCR as read; p.574 prints a formula with "0,02507 .log").

p.575 (IMG), table "beobachtet Volt / berechnet Volt":

| pair | observed (V) | computed (V) |
|---|---|---|
| HCl, KCl | +0,0285 | +0,0282 |
| HCl, NaCl | +0,035 | +0,0334 |
| HCl, LiCl | +0,040 | +0,0358 |
| KCl, NaCl | +0,0040 | +0,0052 |
| KCl, LiCl | +0,0069 | +0,0077 |
| NaCl, LiCl | +0,0027 | +0,0024 |

Text on p.575, word for word: "die drei ersten verdanke ich einer gütigen brieflichen Mittheilung des Hrn. Nernst, welcher seine Beobachtungen, die mit einer HCl-Lösung vom Gehalte 0,086 normal angestellt wurden, auf den Gehalt 0,1 normal umgerechnet hat." A footnote says that solubility observations made it very probable that HCl is only as strongly dissociated as the salts. Another footnote cites Nernst, ZPC 4, 166.

Footnote 2 on p.575 (IMG), word for word: "Erstere Verdünnung hatte Hr. Nernst deshalb gewählt, weil aus dem Leitungsvermögen folgen würde, dass eine HCl-Lösung dieser Concentration ebenso viel freie Cl-Ionen enthält, wie eine 0,1 normale Lösung von KCl, NaCl oder LiCl. Inzwischen hat sich aber aus Beobachtungen über die Beeinflussung der Löslichkeit von Salzen als höchst wahrscheinlich ergeben, dass HCl nur ebenso stark dissociirt ist, wie die genannten Salze, sodass äquivalente Lösungen auch gleichviel freie Ionen enthalten würden. Demgemäss ist in der Tabelle auch für HCl die Concentration 0,1 normal eingeführt. Die Zahl für HCl | KCl ist berechnet auf Grund der l. c. p. 166 mitgetheilten Beobachtungen für die Concentrationen 0,086 und 0,098 normal durch eine kleine Extrapolation; die beiden anderen Zahlen sind aus den Beobachtungen einfach durch Vergrösserung um denselben Bruchtheil erhalten und demgemäss unsicherer."

What follows (checked in `cells.py`):
1. Tie (D): by May 1890 Nernst had sent Planck recalculated values by letter. The date of the letter is not printed.
2. The method reproduces from Nernst's p.166: 0,0215 V (0·086 n HCl) and 0,0275 V (0·098 n HCl, both against 0·1 KCl) extrapolate to 0,0285 V at 0·1 n. The factor 1,326 applied to 0·0265 and 0·0299 gives 0,0351 and 0,0396 V.
3. **The two HCl data fit one theory if HCl is as dissociated as the salts** (Planck's footnote 2). Then the two calomel electrodes do not see equal chloride pressures, and eq.(8) gives an electrode term: E = junction − (RT/F) ln(0.1/c_HCl). With the Henderson mixture formula for the junction (later knowledge), the p.133 mobilities and 18°:

| HCl (normal) against salt (0.1) | junction | full cell | observed | observed − calculated |
|---|---|---|---|---|
| 0.086 / KCl | 0.0265 | 0.0227 | 0.0215 | −0.0012 |
| 0.098 / KCl | 0.0280 | 0.0275 | 0.0275 | 0.0000 |
| 0.086 / NaCl | 0.0320 | 0.0282 | 0.0265 | −0.0017 |
| 0.086 / LiCl | 0.0345 | 0.0307 | 0.0299 | −0.0008 |

Nernst states 0.001 V for each value; the residuals are 0 to 0.0017 V.
4. In Nernst's model of 1889, 0·086 n HCl has the same chloride-ion pressure as 0·1 n salt, so the electrode term is zero and each Tab. VI value is a pure junction. Under that model the values are low (for HCl|KCl, 0.0215 against 0.0282 of the equal-concentration formula of 1890). The difference comes from the dissociation assigned to HCl, which was revised by 1890. Planck's conversion uses one factor, 1.326, for all three rows; the formula above gives 1.240, 1.187 and 1.168, so his NaCl and LiCl values are the "unsicherer" ones, as he says.

#### Scheffer 1888

J. D. R. Scheffer, ZPC 2 (1888), p.401 (IMG, leaf 416 of the vol. 2 scan). Printed values: Harnstoff 7°5, k = 0·81; Chloralhydrat 9°, 0·55; Mannit 10°, 0·38. They agree with Nernst's Tab. 1 of 1888. The footnotes on p.401 cite Graham, Weber and Schuhmeister (Wien. Ber. 79, 603). Scheffer's electrolyte values that Nernst uses in Tab. 3 were not checked (not opened).
