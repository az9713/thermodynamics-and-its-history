## Nernst, "Application de la théorie des quanta à divers problèmes physico-chimiques"

Source: same volume, report pp.254-290, discussion pp.291-303 (type D). Scan https://archive.org/details/lathoriedurayo00inst , leaf = page + 16. All 50 pages read on page images (IMG). German edition (contents list: Nernst pp.208-234): not opened.

### The report in ten lines

1. pp.254-259 (§I): solid = atoms on circular orbits; energy taken only in quanta hν; a staircase on Maxwell's curve gives Einstein's formula (3), (4).
2. pp.259-263 (§II): Einstein's formula falls too fast at low temperature (copper, KCl). A broad or damped band cannot explain it.
3. p.264 (§III): Nernst and Lindemann, formula (5), found "empiriquement"; one frequency per substance. Cp = Cv + Cp² TA.
4. pp.265-275: tables for 16 substances, about 15 K to 1250 K.
5. pp.275-279 (§IV): meaning of (5): potential energy in half quanta, kinetic energy in whole quanta. Difficulties.
6. pp.279-281: claims for the formula; molar heats of gases; rotation.
7. pp.281-283 (§V): frequency from melting point (Lindemann).
8. pp.283-286 (§VI): near T = 0 all properties are independent of temperature; the heat theorem is a special case.
9. pp.286-288: heat and electric conductivity, thermoelectricity.
10. pp.288-290: vapour pressure; applications to chemistry.

### Symbols

| Symbol | Meaning | Unit | First page | Flag |
|---|---|---|---|---|
| A | elastic force constant (p.255); constant in Cp - Cv (p.264); free energy (p.286) | | 255 | three uses |
| N0 | atoms per gram atom; N = running atom number (p.257) | 1/mol | 257 | Perrin calls it N |
| E0 | RT/N0 | erg | 257 | |
| ε | quantum hν = (R/N0)βν | erg | 258 | |
| βν | Einstein temperature of the substance | K | 258 | |
| W | heat content per gram atom | cal | 259 | |
| F(βν) | value of formula (5) for one frequency | cal/(K mol) | 271 | |
| α | expansion coefficient (p.265); α in V = V0 + αE (p.284) | 1/K | 265 | two uses |
| K | compressibility | | 265 | |
| Ts | melting temperature | K | 282 | |
| V | atomic volume | cm³ | 282 | |
| A, U | free energy and total energy of a change | cal | 286 | |
| λ0 | latent heat of vaporisation at T = 0 | cal/mol | 289 | |

### Data set (pp.260-275)

Experimenters named in the tables: Nernst, Koref, Eucken, Pollitzer, Magnus, Schimpff, Bartoli and Stracciati, Gaede, Weber, Dewar, Regnault, Bogojawlensky.
Substances with tables: Cu and KCl (against Einstein's formula); Ag (βν 221), KCl (232,4 and 203,2), NaCl (265,2 and 309,3), KBr (177,4), HgCl, Al (405), Cu (321), Pb (95), I (98), graphite, rhombic sulphur, AgI, AgCl, PbCl2, quartz crystal and glass, benzene, diamond (1940).

p.268: "Pour répondre au désir exprimé par certains membres du Conseil, je donne ici quelques Tableaux numériques complémentaires." **The tables from p.269 were added at the wish of members: the printed report is longer than the text they had.**

### The formula, p.264 (quote)

"Nous avons trouvé empiriquement que la formule" (5) Cv = (3/2) R [ E(βν/T) + E(βν/2T) ], with E(x) = x² e^x/(e^x - 1)². (Notation E is the agent's.) "... satisfait à toutes les conditions".

p.265: "il me semble difficile d'admettre qu'il s'agit uniquement d'une heureuse formule empirique." p.278: (5) and (6) are "complètement justifiées au point de vue expérimental, uniquement comme empiriques."

### Recomputation (code/ch39/step6-checks/matter/check_nernst.py, PASS)

183 rows of the tables were recomputed with R = 5,955/3. Most agree to the printed digits. 30 printed values do not reproduce; the script lists all of them. The large ones:

| Table, T | Printed | Recomputed | Remark |
|---|---|---|---|
| Cu, Einstein, p.260, 22,5 K | calc 0,023 | 0,016 | |
| KCl p.266, Cv at 26,9 K | 0,70 | 0,95 | neighbours 0,61 and 1,23: the printed value is wrong |
| AgI p.272, calc at 79,8 K | 11,10 | 10,05 | the printed value is wrong by 1,05; observed 10,17 |
| AgCl p.272, calc at 207,5 K | 12,24 | 12,06 | |
| benzene p.274, calc at 209 K | 1,71 | 1,81 | |
| sulphur p.271, calc at 138 and 297 K | 3,88; 5,25 | 3,96; 5,34 | |
| HgCl p.268, 86 K, difference | -0,09 | -0,07 | from the printed values |

The first six printed readings were confirmed on the single page images. The cause of each difference is not known.

Einstein's formula against the measurements, as printed (the evidence of §II):

| Cu, p.260, βν = 240 | T | observed | calculated |
|---|---|---|---|
| | 88 | 3,38 | 3,31 |
| | 33,4 | 0,538 | 0,234 |
| | 22,5 | 0,223 | 0,023 |

| KCl, p.261, βν = 218 (Rubens and Hollnagel) | T | observed | calculated |
|---|---|---|---|
| | 86 | 4,36 | 3,54 |
| | 52,8 | 2,80 | 1,70 |
| | 30,1 | 0,98 | 0,235 |
| | 22,8 | 0,58 | 0,039 |

### Numbered equations as printed

(1) mu²/ρ = Aρ (p.255). (2) E = E0 log N0/(N0 - N) (p.257). (3) W = 3R βν/(e^(βν/T) - 1) (p.259). (4) Einstein's atomic heat, the derivative of (3) (p.259). (5) Nernst-Lindemann, below (p.264). (6) W = (3/2)R [βν/(e^(βν/T) - 1) + (βν/2)/(e^(βν/2T) - 1)] (p.276).

Cp was recomputed only where the table prints A (Ag, KCl, NaCl, KBr).

### Frequencies from the melting point, pp.282-283

ν = 2,8 x 10^12 sqrt(Ts/(m V^(2/3))). Table p.283 (ν in 10^12/s):

| | m | T_s | V | ν calculated | ν observed |
|---|---|---|---|---|---|
| Al | 23,1 [sic] | 930 | 10,0 | 7,6 | 8,3 |
| Cu | 63,6 | 1357 | 7,1 | 6,8 | 6,6 |
| Zn | 65,4 | 692 | 9,2 | 4,4 | 4,8 |
| Ag | 107,9 | 1234 | 10,3 | 4,4 | 4,5 |
| Pb | 206,9 | 600 | 18,3 | 1,8 | 1,9 |
| diamond | 12,0 | 3600? | 3,4 | 32,5 | 40 |
| I | 127 | 386 | 25,7 | 1,7 | 2,0 |
| NaCl | 29,2 | 1083 | 13,5 | 7,2 | 5,9 |
| KCl | 37,2 | 1051 | 18,9 | 5,6 | 4,5 |

p.283: this gives "une vérification de l'hypothèse des quanta uniquement basée sur des mesures de chaleurs spécifiques, de poids atomiques, de volumes atomiques et de températures de fusion."

The printed Al mass "23,1" does not give 7,6; 27,1 does (misprint). The other rows reproduce.

**Elasticity:** the report does not derive a frequency from elastic constants. p.281: "Je n'insisterai pas ici sur la relation entre la fréquence propre et la compressibilité dont Madelung, Sutherland et Einstein se sont occupés." The chapter must not say that Nernst's report computes frequencies from elasticity.

### Section VI, pp.283-286: the general law at low temperature

p.283: "Il résulte, sans aucune espèce de doute, des mesures de chaleurs spécifiques citées plus haut, que, conformément aux résultats de la théorie des quanta, il y a pour tout corps solide, au voisinage du zéro absolu, un domaine de température dans lequel la notion même de température disparaît pratiquement. Dans ce domaine toutes les propriétés, le volume par exemple, doivent devenir indépendantes de la température."

p.286: lim dA/dT = lim dU/dT = 0 for T = 0, then: "Ceci n'est autre chose que le théorème énoncé par moi il y a déjà six ans, et qui apparaît ici comme un cas particulier d'une loi plus générale dérivant de la théorie des quanta."

What is printed here and not in the memoir of 1906 (compare .ignore/step6/ch38/ch38-theorem.md):

1. In 1906 the atomic heat of each solid at T = 0 was 1,5 cal/K. Here the specific heat goes to zero.
2. Here the theorem is a special case of a law from quantum theory. In 1906 it was a separate postulate.
3. All properties become independent of T: ∂ⁿV/∂Tⁿ = 0 for each n (p.283-284); expansion proportional to specific heat (Grüneisen, C. Lindemann); compressibility constant; thermoelectric force and Peltier effect vanish.
4. The theorem in Planck's form S = ∫0^T (Cp/T) dT (p.285).
5. The domain named in §VI is the solid body. In 1906 it was solids and liquids.

Derivation p.285 (∂V/∂T = -∂S/∂p with Cp = F(ν/T)) follows; it assumes one frequency.

### Other printed errors

- p.289: "les coefficients βν et R/λ0": the text means λ0/R. For lead λ0/R is more than 100 times βν.
- p.289: the simple vapour-pressure formula has no term 2,5 log T; Nernst says why.

### Discussion, pp.291-303 (edited printed text)

The printed text is grouped in six parts (I to VI). It holds notes written after the meeting: "(Note de M. Einstein.)" p.297; "(Note de M. Nernst, février 1912.)" p.300; a Rubens-Hertz paper of 1912 cited p.295.

| Page | Speakers in order | Subject |
|---|---|---|
| 291-293 | Kamerlingh Onnes, Lorentz, Planck, Lorentz, Einstein, Langevin, Lindemann | finite atomic volume; circular vibrations; 3-dimensional oscillator |
| 294-297 | Rubens, Einstein, Poincaré, Langevin, Hasenöhrl, Rutherford, Nernst, Einstein | damping and band width |
| 297-298 | Poincaré, Nernst, Lorentz, Poincaré, Nernst, Mme Curie, Nernst | the formula and A |
| 298-301 | Wien, Kamerlingh Onnes, Einstein, Lindemann, Einstein, Poincaré, Nernst, Poincaré, Nernst, Rutherford, Kamerlingh Onnes, Einstein, Langevin | two frequencies; gases |
| 302 | Lindemann | Koref's compounds |
| 302-303 | Einstein, Lorentz, Nernst, Einstein | the heat theorem; heat conduction |

Quotes:

- p.292 Lorentz: doubts the splitting into three circular vibrations. Planck: each such ellipse can be split into three circles. Lorentz: "M. Planck a parfaitement raison, mais la décomposition en mouvements circulaires n'en reste pas moins un peu artificielle."
- p.293 Einstein: "La théorie des quanta, dans son état actuel, conduit ainsi à une contradiction, dès qu'on cherche à l'appliquer à des systèmes ayant plusieurs degrés de liberté." No reply by Nernst. Lindemann reports Eucken's three-dimensional formula.
- p.294 Rubens: the Nernst-Lindemann formula "ne peut pas être expliquée, comme le propose M. Einstein, par une seule bande fortement amortie."
- p.296 Nernst (to Rutherford): "Je ne crois pas que des actions chimiques soient probables à des températures si basses".
- p.298 Nernst: "Quand on emploie une autre formule que celle proposée par Lindemann et moi, l'accord avec les rayons restants (pour KCl, NaCl, etc.) disparaît."
- p.299 Einstein: "La formule de Nernst et Lindemann est sans doute un grand progrès, mais je suis d'avis qu'on ne devrait pas la regarder comme autre chose qu'une formule empirique". Lindemann speaks next: the formula always agrees with experiment for crystals of the regular system, and two Einstein terms one octave apart can have a geometric cause.
- p.300 Poincaré asks for low-temperature gas data; Nernst: "Les difficultés que rencontre l'application de la théorie des quanta à ce cas sont effectivement grandes." Note of February 1912: Eucken found 3R/2 for hydrogen at 30 to 60 K.
- p.302 Einstein: "Je voudrais faire remarquer qu'à mon avis, on ne peut pas déduire le théorème de Nernst du fait que les chaleurs spécifiques disparaissent près du zéro absolu; cependant, sa légitimité en devient plus probable". He states the content: a change from A to B stays possible in a purely static way (molecular mechanics).
- p.303 Lorentz: "J'ai cru autrefois qu'on pouvait démontrer le théorème thermodynamique de M. Nernst en se basant sur le décroissement rapide" of the kinetic energy; "La remarque que M. Einstein vient de faire me fait voir maintenant que, dans cette démonstration, il s'est glissé une hypothèse accessoire qui pourrait ne pas être vraie".
- p.303 Nernst: "répond qu'il ne peut comprendre pourquoi on met en doute la possibilité d'appliquer la théorie habituelle de l'énergie potentielle" at very low temperatures, where very few atoms move.
- p.303 Einstein: "La grande conductibilité calorifique des isolants n'est explicable ni dans la théorie mécanique ordinaire, ni avec l'hypothèse des quanta d'énergie."

### Tie Nernst-Einstein: proved (both sides printed)

1. pp.302-303: Einstein denies that vanishing specific heats prove the theorem; Lorentz agrees and withdraws a proof; Nernst answers. This is the act that proves the tie.
2. p.299: a judgement in Nernst's presence on the Nernst-Lindemann formula; the co-author Lindemann answers, not Nernst.
3. Before the meeting, no date: Einstein report p.420, "D'après une communication personnelle de Eucken et Nernst" (diamond conducts heat like copper).

Planck-Nernst: p.292, Planck answers Lorentz in defence of Nernst's circular vibrations ("chaque oscillation elliptique ... peut être décomposée en trois mouvements circulaires uniformes"). Nernst does not answer there. This is not a proved Planck-Nernst tie. Planck's own report and its discussion are not in my pages.
