## D. Planck's count against Boltzmann 1877

**What Planck prints about Boltzmann (IMG).**

| place | print | what for |
|---|---|---|
| Verh. p. 238 | "deren Bedeutung für den zweiten Hauptsatz der Thermodynamik Hr. L. Boltzmann¹) zuerst aufgedeckt hat"; footnote "namentlich ... (II) 76. p. 373. 1877." | probability in the second law |
| Verh. p. 240 | "Jede solche Art der Verteilung nennen wir nach einem von Hrn. Boltzmann für einen ähnlichen Begriff gebrauchten Ausdruck eine „Complexion“." (no page) | the word |
| Verh. p. 244 | footnote "(II) 76. p. 428. 1877." | gas entropy = omega R log of the number of complexions |
| Verh. p. 245 | "Die Boltzmann-Drude'sche Constante alpha" (= 3/2 k) | name of a constant, not of k |
| Ann. p. 556 | footnote "(II) 76. p. 428. 1877." to "nahe Verwandtschaft mit einem Satze der kinetischen Gastheorie" | S = k log W |
| Ann. p. 557 | "nach einem von L. Boltzmann für einen ähnlichen Begriff gebrauchten Ausdruck" | the word |
| Ann. p. 559 | "das Stefan-Boltzmann'sche Gesetz" | name of a law |
| Ann. p. 564 (next paper) | footnotes (II) 76, p. 373 and p. 428; the paper of 1877 called "grundlegend" | gas entropy and constants |
| book 1906 p. 134 (OCR only) | footnote: Gastheorie 1, p. 21; Wiener Sitzungsber. 78 | elementary disorder |
| book 1906 p. 155 | footnote: "Gastheorie II, p. 62 ff.", with Gibbs | coordinates of the state plane |
| book 1906 p. 178 | footnote: "Gastheorie II, p. 92, 101, 1898" | "ergodic" distribution |
| book 1906 p. 140 | "Alles Wesentliche dieser Berechnung findet sich zwar schon in den ... Untersuchungen von L. Boltzmann¹) über die mechanische Theorie der Wärme"; footnote (II) 76, p. 373, and Gastheorie 1, p. 38 | the entropy of the GAS, not of the resonators |

Page 391 (the binomial number) is cited on none of the pages of Planck read here.

**The formulas side by side.** Boltzmann p. 391 (IMG): "Man findet zunächst leicht, dass J den Werth des folgenden Binomialcoefficienten hat", J = binom(lambda+n-1, lambda), for n molecules and lambda units of kinetic energy. Planck [p240-b]: (N+P-1)!/((N-1)! P!). **The same number, with n = N and lambda = P.** Ch. 28 (28.181)-(28.183) has J and the example of 7 molecules, J = 1716.

**What each does with it.**

- Boltzmann: J is the number of ALL complexions, the denominator of a probability. For each distribution w_0, w_1, ... (w_j molecules with j units; Sum w_j = n, Sum j w_j = lambda) he counts n!/Prod w_j! complexions, seeks the distribution with the largest number, finds w_j = w_0 x^j in the limit, and identifies the entropy with the measure of THAT distribution (ch. 28, (28.241) and sections 28.4-28.5).
- Planck 1900/1901: takes J itself as the number W(U_N) for a given total energy and puts S_N = k log J. He forms no distribution w_j and does no maximisation over occupation numbers. The maximum of 14 December is a different one: over the split E_0 = E + E' + ... between frequencies (p. 241).
- Planck 1906, pp. 151-152 (IMG): states the relation. One could proceed "ganz analog wie bei den Gasmolekülen"; then: "Betrachten wir nun alle mögliche Arten von Energieverteilungsgesetzen und berechnen für jedes derselben die ihm entsprechende Anzahl von Komplexionen, genau wie bei den Gasmolekülen, so erhalten wir durch Addition sämtlicher so erhaltener Komplexionszahlen die gesuchte Wahrscheinlichkeit W". "Schneller und bequemer" is the direct count. Thus W of 1906 is the sum over all distribution laws. Planck does not name Boltzmann there; that these are the numbers of Boltzmann's w-count, and that their sum is J, is this report's identification. In modern notation: Sum over w of N!/Prod w_j! = binom(N+P-1, P).
- Sum and largest term: ln(largest term)/ln J goes to 1 as N and P grow (script `boltzmann_modern.py`: at least 0.949 at N = P = 100 and at least 0.999 at N = P = 30000; the script builds a near-largest term, so each ratio is a lower bound). So the two choices give the same entropy per resonator in the limit. This is this report's remark, not Planck's.
- Order of limits: Boltzmann first lets the number of molecules grow and only then makes the energy unit small (ch. 28, section 28.5). Planck keeps the unit finite: epsilon = h nu.
- Equal probability: Planck states it as a hypothesis (Verh. p. 243; Ann. p. 557). Boltzmann 1877 has "jede Complexion gleich oft vorkommen" (as recorded in LEDGER.md; not re-read in this task).

**Influence.** Printed by Planck: the priority of probability considerations (p. 238), the word "Complexion" (pp. 240, 557), the kinship of S = k log W with p. 428 (p. 556). **Not printed in 1900/1901: that the count of the resonators is taken from Boltzmann's p. 391 or from his energy units.** The identity of the two numbers is a measured fact; a derivation of one from the other is not documented by these pages. The 1931 letter (E below) names Boltzmann for the idea that equilibria come from statistics, not for a formula. Ch. 24's device of 1872 (discrete energies) is not named by Planck on any page read: no influence claim.
