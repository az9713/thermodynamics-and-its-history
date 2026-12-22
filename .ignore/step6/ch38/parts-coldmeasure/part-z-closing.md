## Symbol table

| Symbol | Meaning (author's words) | Unit | First place | Flag |
|---|---|---|---|---|
| T, t | absolute and ordinary mean temperature during heating | K, °C | A p. 409; II p. 268 (t) | T = t + 273; III p. 313 uses 273.09 |
| E | energy supplied in heating | cal | II p. 268 | second meaning: energy per g-atom (V p. 500; Festvortrag p. 82) |
| WC, WC korr. (WCcorr) | heat capacity of calorimeter with content; of the substance | cal/K | II p. 268 | |
| MW, AW (A.W.) | molar heat; atomic heat (compounds: mean per atom) | cal/(mol K) | II p. 268; A p. 409 | for KCl and NaCl "A.W." is per atom, half the molar heat |
| c | specific heat | cal/(g K) | I p. 251 | c is also the speed of light (V p. 499) |
| R | gas constant | cal/K | | 3R = 5.96 (Festvortrag p. 80) |
| ν, β, βν | frequency; 4.865·10^-11 (4.86 in A p. 424); a temperature | 1/s, s K, K | V p. 494 | |
| F(βν) | two-term function, = C_v | cal/(g-atom K) | A p. 425 | |
| W | (a) in WC, heat capacity; (b) A p. 424 eq. (1): energy; (c) IV p. 319: resistance | | | three meanings |
| w | electrical resistance over that at 0° | 1 | III p. 312; A p. 404 | |
| A, U | maximum work; change of total energy | cal | II p. 276 | A is also a constant in C_p − C_v = C_p^2 T A (A p. 425) and in A^2 of IV |
| a | (a) coefficient in a T^(3/2) (A p. 425); (b) atomic volume (Lindemann 1910 p. 610) | | | two meanings |
| V | atomic volume | cm^3 | III p. 310; A p. 425 | the voltage V in my measurement equation is the agent's notation |
| α | (a) linear expansion coefficient (A p. 425); (b) platinum rule constant (A p. 404); (c) force constant (Lindemann p. 610) | | | three meanings |
| K | compressibility | | A p. 425 | |
| T_s, M (m) | melting point; atomic weight | K, g | Lindemann p. 610; III p. 310 | |
| ρ | (a) gap as a fraction of the spacing (Lindemann 1910); (b) free electrons per atom (IV p. 317) | 1 | | two meanings |

## Tables: repeated values and changes (question 2)

All values are in `code/ch38/step6-checks/coldmeasure/values.csv` (element, T, unit, atomic heat, source, page).

| Substance | What is repeated | What changed |
|---|---|---|
| Pb | 15 runs of II reprinted in A; 8 runs of III reprinted in A | 3 runs re-evaluated in A: −208° 5.67 → 5.60; −210° 5.65 → 5.54; −212° 5.61 → 5.50. III → V: 36.5 K 4.13 became 36.8 K 4.40 (no reason given; A keeps 36.5 K 4.13); 28.3 K 3.93 → 3.92 |
| Ag | 5 runs of II and 7 runs of V reprinted in A | 2 runs: −207° 3.75 → 66 K 3.66; −209° 3.72 → 64 K 3.63 |
| Cu | V and A agree at 88, 33.4, 27.7, 23.5 K | V prints 87 K 3.33, the mean of A's 3.36 and 3.30 |
| Al | V = A (5 values) | none |
| Diamond | V = A at 205, 209, 220 K | V "88 K" is A "86.5 K"; V "42, 30 K: 0.00" are intervals in A |
| KCl | V Table VIII = A p. 419 (12 values) | none |
| NaCl | V Table IX = A p. 420 (6 values) | V 83.4 K 3.75; A has 83.3 K 3.73 and 83.8 K 3.82 |
| Zn | only A prints numbers (III prints a figure) | none |

## Fall toward zero and comparison with Einstein (question 3)

- Stated uncertainty: single runs "bis zu mehreren Prozenten", smoothed curves 1-2 percent (III p. 308; A p. 422); diamond near 90 K "einige Hundertstel" (V p. 497).
- V Table I recomputes: copper βν = 240 gives 3.31, 0.234, 0.023 against observed 3.38, 0.538, 0.223 at 88, 33.4, 23.5 K. The differences are 2 percent, 2.3 times and 10 times.
- Einstein fixed at the point nearest 4.4 cal, then compared at the coldest point (script section 3; the factor depends on the anchor): Cu 8.5 times; Al 3.9; KCl 2.9; NaCl 2.1; Ag 1.34; **Pb only 1.07** (2.96 against 2.76 at 23 K). Lead is the weakest case: one frequency fits 16 of 17 lead points to 5 percent.
- III p. 309 says Einstein fits "gut" from 5.6 down to 2-3 and fails below; the fits agree with this for Cu, Al, KCl.

## The formula: print, choice of ν, argument, own fit (question 4)

- First print of formula (2) among the opened sources: V p. 496, lecture 6 April, issued 4 May 1911. V p. 500 cites an earlier derivation at Z. Elektrochem. 17, 268 (issue record April 1911, not opened). "First print" is therefore not settled.
- Words that introduce it: "Die erste Aufgabe löst folgende von uns durch Probieren gefundene Formel:".
- ν: from the data for Cu 320, Al 405, Ag 222, Pb 92, diamond 1940 (V); from the optical residual rays of Rubens and Hollnagel for KCl 232.4 and 203.2 and NaCl 265.2 and 309.3. Lindemann's melting formula is not used in V; a footnote (p. 500) says it stays good with the constant 2.80·10^12 in place of 2.12·10^12.
- Argument: half-size quanta for the potential energy (V p. 500; A p. 424).
- Own fits (least squares on the data): copper two-term βν = 320.5, rms 0.041 cal (Einstein 233.0, rms 0.169); diamond (T < 500 K) two-term βν = 1927, rms 0.038 (Einstein 1282, rms 0.106). The printed 320 and 1940 are confirmed.
- **Label proposed: "found by trial; supported by the authors' half-quantum hypothesis, which they say cannot be derived from mechanics".** "Regularity with no derivation" is too strong for the print of 1911.

## Chains of the main results

**C1. Mean specific heats (R5; paper I).** Sample in a silver vessel dropped into a copper calorimeter in vacuum → galvanometer deflections give the temperature changes → calibration with water or lead → c = mean over an interval (p. 250-251). Checkable by a reader. Gap: the calibration runs are not all printed.

**C2. True atomic heats (R6; II, III, A).** (1) The sample carries a platinum wire in vacuum (Eucken 1909 p. 586). (2) E = (J − J_V)·V·τ·0.2388 minus the lead wires (II p. 266). (3) ΔT from the change of resistance, with the drift taken to mid-heating (II p. 266-268; A p. 406). (4) WC = E/ΔT; subtract the water value; divide by gram-atoms. (5) T from the platinum calibration (III pp. 311-314; A pp. 401-405). Checks: the lead run gives 5.61 with ΔT = 1.195° and 5.50 with 1.219°. Gaps: II prints no calibration formula; the leak correction is a graphical extrapolation.

**C3. Two-term formula (R7; V).** (1) Einstein's formula from Planck's oscillator energy (input; heats task). (2) It falls too fast (V p. 494-495; III p. 309). (3) Trial form (p. 496). (4) One ν per element; optical ν for KCl, NaCl (p. 498-499). (5) Energy form and half quanta (p. 500). (6) Differentiation of (3) with respect to T gives (2): follows (agent's check: d/dT [βν/(e^(βν/T) − 1)] = (βν/T)^2 e^(βν/T)/(e^(βν/T) − 1)^2, and the same with βν/2). **Gap that stays: no derivation of the half quantum from mechanics, as the authors say.** A modern proof cannot supply one: the formula is not a consequence of quantum mechanics (agent's statement; Debye 1912 belongs to later text, not checked here).

**C4. Energy content and theorem (R8; A).** C_p = C_v + correction (p. 425: thermodynamic form, C_p^2 T A, or a T^(3/2)) → fits for many substances (pp. 426-434) → heats tend to zero (p. 435) → lim dU/dT = 0 "an experimental fact"; lim dA/dT = lim dU/dT only supported (p. 435). Mathematics: C → 0 gives dU/dT → 0; it does not give dA/dT → 0 (A = U0 + aT satisfies A − U = T dA/dT). The extrapolation from 16-23 K to T = 0 is itself an inference, not a measurement.

**C_p and C_v.** C_p − C_v = 9α^2 V T/K (A p. 425 eq. (3), written there as a factor on C_v). Since α is seldom known at low T: C_p − C_v = C_p^2 T A, and C_p − C_v = a T^(3/2) (found by Magnus and Lindemann 1910, p. 426). Sizes for copper: 0.014 cal at 88 K, 0.118 at 273 K; lead: 0.091 at 90 K, 0.31 at 273 K (script section 9). V p. 501 applies no correction to its tables.

## Inputs from other persons

| Input | Citation as printed | Page | Opened? |
|---|---|---|---|
| Electric method | Eucken, Physik. Zeitschr. 10, 586 (1909) | II p. 262; A p. 396 | yes, confirmed |
| Frequency from melting point | Lindemann, Phys. Zeitschr. 11, 609 (1910) | III p. 310; IV p. 318 (prints 509) | yes, confirmed at 609 |
| Einstein's formula | Ann. d. Phys. 22, 180 (1907); II p. 276 prints "[4] 22, 184" | II, III, IV | no (heats task) |
| Diamond at high T | H. F. Weber | V p. 498 | no (heats task) |
| Diamond curve in III's figure | Dewar, Proc. Roy. Soc. A 76, 325 (1905) | III p. 309; A p. 423 | no |
| Optical frequencies | Rubens and Hollnagel | V pp. 495, 498-499; Phil. Mag. May 1910 (Lindemann p. 612) | no |
| a T^(3/2) correction | Magnus and Lindemann, Z. Elektrochem. 16, 269 (1910) (Lindemann prints "8, 269") | A p. 426 | no |
| Platinum and lead resistance, H2 and O2 pressures | Kamerlingh Onnes (Leiden Comm. 95, 99, 107); Travers; Stock | II p. 263; III pp. 311-314 | no |
| Correction term | Pollitzer, Z. Elektroch. 17, 5 and 9 (1911) | III p. 310; V p. 501 | no |

## Ledger entries

### L38-M01
- claim: Eucken worked out the electric method at Nernst's suggestion (received 28 July 1909).
- class: tie
- source: A. Eucken, "Über die Bestimmung spezifischer Wärmen bei tiefen Temperaturen", Physik. Zeitschr. 10, 586-589 (1909); first printing.
- type: D
- quote: "regte mich Herr Professor Nernst gütigst an, einige Versuche anzustellen zur Ausarbeitung folgender Methode" (p. 586); "Herrn Prof. Nernst möchte ich auch an dieser Stelle für seine liebenswürdige Beihilfe bei dieser Arbeit meinen aufrichtigen Dank sagen." (p. 589)
- translation: Professor Nernst kindly prompted me to make experiments to work out the following method; I thank Professor Nernst for his kind help. (translation by the agent)
- edition opened: https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1909-09-01_17, leaves 17 and 20, IMG
- note: none.

### L38-M02
- claim: Nernst began platinum-wire measurements with Pollitzer's help on Eucken's method (lecture 17 February 1910).
- class: tie
- source: W. Nernst, "Untersuchungen ... II", Sitzungsber. Berlin 1910, 262; first printing.
- type: D
- quote: "Eine solche Methode hat nun kürzlich auf meinen Vorschlag Hr. Dr. EUCKEN ausgearbeitet, und so habe ich, von meinem Privatassistenten Hrn. Dr. POLLITZER mit Eifer und Verständnis unterstützt, zunächst auf diesem Wege in obiger Richtung zu arbeiten begonnen."
- translation: Dr. Eucken recently worked out such a method at my suggestion, and, supported with zeal and understanding by my private assistant Dr. Pollitzer, I began to work this way. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1910deut, leaf 304, IMG
- note: none.

### L38-M03
- claim: Nernst, Koref and Lindemann published a joint paper on a copper vacuum calorimeter; Koref proposed its envelope.
- class: tie
- source: Nernst, Koref, Lindemann, "Untersuchungen ... I", Sitzungsber. 1910, 247-261; first printing.
- type: D
- quote: "Diese sehr einfache und praktische Vorrichtung schlug uns Hr. Koref vor." (p. 249)
- translation: Mr. Koref proposed this very simple and practical device to us. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1910deut, leaf 291, IMG
- note: none.

### L38-M04
- claim: In February 1910 Nernst said Lindemann and Magnus were working out the comparison with Einstein's theory, with which the data agreed only qualitatively.
- class: content of a paper
- source: Nernst II, p. 276.
- type: D
- quote: "Dies ist qualitativ im Einklang mit der von Hrn. EINSTEIN entwickelten Theorie; mit der quantitativen Bearbeitung des Beobachtungsmaterials nach dieser Richtung sind die HH. LINDEMANN und MAGNUS beschäftigt."
- translation: This agrees qualitatively with the theory developed by Mr. Einstein; Messrs. Lindemann and Magnus are occupied with the quantitative treatment. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1910deut, leaf 318, IMG
- note: none.

### L38-M05
- claim: Lindemann derived the frequency formula from the melting point and thanked Nernst for continued interest (received 25 June 1910).
- class: tie
- source: F. A. Lindemann, "Über die Berechnung molekularer Eigenfrequenzen", Physik. Zeitschr. 11, 609-612 (1910); first printing.
- type: D
- quote: "Zum Schluß sei mir gestattet, Herrn Professor Nernst für sein stetes förderndes Interesse an dieser Arbeit meinen tiefsten Dank auszusprechen." (p. 612)
- translation: Allow me to express my deepest thanks to Professor Nernst for his constant helpful interest in this work. (translation by the agent)
- edition opened: https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1910-07-15_14, leaf 3, IMG
- note: p. 612 footnote announces a Berlin dissertation by Lindemann; it does not name a supervisor.

### L38-M06
- claim: On 26 January 1911 Nernst told the Academy that the measurements were undertaken to test his heat theorem, for which specific heats at low temperature were lacking.
- class: motive
- source: Nernst, "Über neuere Probleme der Wärmetheorie", Sitzungsber. 1911, 74-75; first printing.
- type: D (statement of the author about 5 years earlier)
- quote: "nunmehr eine andere dringendere Aufgabe an mich heran, nämlich die möglichst genaue Prüfung des neuen Wärmesatzes"
- translation: another, more urgent task now came to me, namely the most exact possible test of the new heat theorem. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaves 90-91, IMG
- note: agrees with M12. p. 75 adds that the missing data were "lediglich in der Bestimmung spezifischer Wärmen bis zu möglichst tiefen Temperaturen hinab" (only specific heats down to the lowest temperatures).

### L38-M07
- claim: In the same lecture Nernst credited Lindemann, one of his co-workers, with the melting-point formula.
- class: quote
- source: as M06, p. 84.
- type: D
- quote: "Aber Hrn. LINDEMANN, einem meiner Mitarbeiter, der sich auf meine Veranlassung mit Messungen der spezifischen Wärme beschäftigt, gelang es ganz kürzlich in sehr einfacher und origineller Weise, diese Schwingungszahl aus dem Schmelzpunkt Ts, dem Atomgewicht m und dem Atomvolum V des betreffenden Elementes zu berechnen."
- translation: Mr. Lindemann, one of my co-workers, who at my instance is occupied with measurements of specific heat, very recently succeeded in a very simple and original way in calculating this frequency from the melting point, atomic weight and atomic volume. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 100, IMG
- note: "ganz kürzlich", although the Phys. Zeitschr. paper was received in June 1910.

### L38-M08
- claim: In January 1911 Nernst reported that near the boiling point of hydrogen the fall seemed weaker than Einstein's formula requires, and proposed several frequencies as a possible cause.
- class: content of a paper
- source: as M06, p. 84.
- type: D
- quote: "allerdings scheint es, als ob bei sehr tiefen Temperaturen, etwa bei derjenigen des siedenden Wasserstoffs, die Abnahme nicht ganz so stark ist, als es die Formel EINSTEINS verlangen würde."
- translation: it does seem that at very low temperatures, about that of boiling hydrogen, the decrease is not quite as strong as Einstein's formula would require. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 100, IMG
- note: none.

### L38-M09
- claim: Professor Wiener and Dr. Lilienfeld supplied liquid hydrogen from a Leipzig plant for runs on lead and copper.
- class: tie
- source: Nernst, "Untersuchungen ... III", Sitzungsber. 1911, 306; first printing.
- type: D
- quote: "ich möchte auch hier Hrn. Prof. WIENER und Hrn. Dr. LILIENFELD für ihr großes Entgegenkommen vielmals danken."
- translation: here too I thank Prof. Wiener and Dr. Lilienfeld very much for their great helpfulness. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 336, IMG
- note: the date of the supply is not printed.

### L38-M10
- claim: Pollitzer helped with the experiments and apparatus of paper III.
- class: tie
- source: Nernst III, p. 315.
- type: D
- quote: "Bei den vorstehend mitgeteilten häufig recht schwierigen experimentellen Arbeiten wurde ich von meinem Privatassistenten Hrn. Dr. POLLITZER wiederum aufs eifrigste unterstützt"
- translation: in the often quite difficult experiments reported above my private assistant Dr. Pollitzer again supported me most zealously. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 345, IMG
- note: none.

### L38-M11
- claim: Nernst told Lindemann the resistance relations before publication and suggested the electron-theory reading of paper IV.
- class: tie
- source: F. A. Lindemann, "Untersuchungen ... IV", Sitzungsber. 1911, 316; first printing.
- type: D
- quote: "Hr. Prof. NERNST teilte mir schon vor der Publikation die oben bebeschriebenen interessanten Beziehungen zwischen der elektrischen Leitfähigkeit der Metalle und ihrem Energieinhalte mit; auf seine Anregung befaßte ich mich daraufhin mit der Deutung dieser Gesetze im Sinne der Elektronentheorie"
- translation: Prof. Nernst told me, before publication, the relations described above; at his suggestion I then took up their interpretation in electron theory. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 346, IMG
- note: "bebeschriebenen" as printed.

### L38-M12
- claim: Nernst wrote that quantum theory was not the occasion of the investigation; its preparations were more than 5 years old and its aim was the test of his heat theorem.
- class: motive
- source: Nernst, "Der Energieinhalt fester Stoffe", Ann. Phys. (4) 36, 395 (1911); first printing.
- type: D (own statement about earlier work)
- quote: "Doch war dies nicht der spezielle Anlaß zu der vorliegenden Untersuchung, zu der die Vorarbeiten schon mehr als 5 Jahre zurückliegen. Um das von mir aufgestellte Wärmetheorem einer genauen Prüfung zu unterziehen, mußte der Verlauf der Atomwärmen fester und flüssiger Stoffe bei sehr tiefen Temperaturen bekannt sein"
- translation: Yet this was not the particular occasion of the present investigation, whose preparations go back more than 5 years. To test my heat theorem exactly, the course of the atomic heats of solids and liquids at very low temperatures had to be known. (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1911_36_12, leaf 190, IMG
- note: refutes "to test a formula of Einstein" as the motive.

### L38-M13
- claim: Nernst and Lindemann found the two-term formula by trial (lecture 6 April, issued 4 May 1911).
- class: quote
- source: Nernst and Lindemann, "Untersuchungen ... V", Sitzungsber. 1911, 496; first printing.
- type: D
- quote: "Die erste Aufgabe löst folgende von uns durch Probieren gefundene Formel:"
- translation: the first problem is solved by the following formula, which we found by trial. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 544, IMG
- note: see M14.

### L38-M14
- claim: The authors offered half-size quanta for the potential energy and said neither the old nor the new hypothesis follows from mechanics.
- class: content of a paper
- source: as M13, p. 500.
- type: D
- quote: "Aus den Prinzipien der Mechanik läßt sich natürlich weder die alte noch die neue Hypothese ableiten"
- translation: from the principles of mechanics neither the old nor the new hypothesis can of course be derived. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 548, IMG
- note: the derivation referred to (Z. Elektrochem. 17, 268) is not opened.

### L38-M15
- claim: The court jeweller Marcus lent about 22 g of diamonds for the measurements.
- class: tie
- source: Ann. Phys. 36, 418; also V p. 497.
- type: D
- quote: "Hr. Hofjuwelier Marcus stellte mir für diesen Zweck mit größter Freundlichkeit, wofür ich auch an dieser Stelle danken möchte, 21,95 g schöner klarer Steine zur Verfügung"
- translation: Mr. Marcus, court jeweller, very kindly placed 21.95 g of fine clear stones at my disposal for this purpose, for which I thank him here. (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1911_36_12, leaf 213, IMG
- note: none.

### L38-M16
- claim: Nernst stated in August 1911 (date of receipt) that his 1910 values for lead and silver were too high at the lowest temperatures because the platinum coefficient below 70 K was not then known.
- class: act
- source: Ann. Phys. 36, 411.
- type: D
- quote: "Die in der früheren Mitteilung (l. c. p. 269) für Blei und Silber gegebenen Zahlen waren bei den tiefsten Temperaturen etwas zu hoch, weil damals der starke Abfall des Temperaturkoeffizienten des Platins unterhalb 70° abs. (vgl. p. 405) noch nicht bekannt war."
- translation: the numbers for lead and silver in the earlier paper were somewhat too high at the lowest temperatures, because the strong fall of the temperature coefficient of platinum below 70 abs. was not yet known. (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1911_36_12, leaf 206, IMG
- note: paper signed July 1911, received 17 August 1911.

### L38-M17
- claim: Nernst called the first part of his theorem an experimental fact and the second part only supported.
- class: content of a paper
- source: Ann. Phys. 36, 435.
- type: D
- quote: "Damit ist aber der erste Teil meines Wärmetheorems, nämlich der Ansatz (6) lim dU/dT = 0 (bei T = 0) eine experimentelle Tatsache geworden."
- translation: with this the first part of my heat theorem has become an experimental fact. (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1911_36_12, leaf 230, IMG
- note: second part (7) lim dA/dT = lim dU/dT: "erbringt diese Untersuchung mancherlei neues Material." (same page).

### L38-M18
- claim: Pollitzer supported the Annalen work as Nernst's private assistant for two years, with suggestions of his own.
- class: tie
- source: Ann. Phys. 36, 439.
- type: D
- quote: "hat mich mein Privatassistent Herr Dr. Pollitzer nicht nur durch seine unermüdliche Hingabe bei der Bewältigung der häufig großen und aufreibenden Schwierigkeiten, sondern auch durch eigene Vorschläge und selbstständige Initiative während der letzten beiden Jahre fortdauernd unterstützt."
- translation: my private assistant Dr. Pollitzer supported me throughout the last two years, not only by untiring devotion but also by his own proposals and independent initiative. (translation by the agent)
- edition opened: https://archive.org/details/sim_annalen-der-physik_1911_36_12, leaf 234, IMG
- note: none.

### L38-M19
- claim: Nernst and Lindemann praised Einstein's formula while replacing it.
- class: quote
- source: V p. 495.
- type: D
- quote: "man wird trotz der numerischen Diskrepanz dem glücklichen genialen Griff Einsteins die Bewunderung nicht versagen dürfen."
- translation: despite the numerical discrepancy one cannot refuse admiration to Einstein's fortunate stroke of genius. (translation by the agent)
- edition opened: https://archive.org/details/sitzungsberichte1911deut, leaf 543, IMG
- note: judgement in print, not a tie.

## Ties: verdict

| Pair | Verdict | Entries |
|---|---|---|
| Nernst - Lindemann | tie (joint papers, direction, thanks) | M03, M05, M07, M11, M13 |
| Nernst - Koref | tie (joint paper) | M03 |
| Nernst - Eucken | tie (suggestion, help) | M01, M02 |
| Nernst - Pollitzer | tie (assistant) | M02, M10, M18 |
| Nernst - Wiener, Lilienfeld | tie (supply of liquid hydrogen) | M09 |
| Nernst - Marcus | tie (loan of stones) | M15 |
| Nernst - Einstein, in these papers | judgement in print and use of work only | M19 |
| Nernst - Gaede, Dewar, Rubens | use of work | inputs table |

## Episode proposals
1. **The method.** Situation: Nernst prompts Eucken; Eucken's paper is received on 28 July 1909 (M01). Work: the sample as its own calorimeter, with a platinum wire in vacuum (II pp. 262-269). Consequence: Nernst reports the first platinum-wire series on 17 February 1910 (M02).
2. **The hydrogen.** Situation: little hydrogen (for zinc only final values, A p. 412); Wiener and Lilienfeld supply liquid from Leipzig (M09). Work: home-built liquefiers allow almost daily runs (III p. 307), reported 23 February 1911. Consequence: the two-term formula on 6 April 1911 (M13). Story inside it: the thermocouple on the expansion valve that showed the copper spiral losing its heat capacity (Festvortrag pp. 85-86, image checked for p. 86; the date of the event is not printed).
3. **The correction.** Situation: February 1910, lead at −212° is 5.61 (II p. 267). Work: new platinum calibration below 70 K. Consequence: August 1911, the same run is 5.50 and Nernst says the earlier numbers were too high (M16).

## Not found, not legible, not opened
- **Not opened:** Z. Elektrochem. 17, 265-275 (Nernst) and 817-827 (Nernst and Lindemann). Also not opened: Magnus and Lindemann 1910; Lindemann's dissertation; Dewar 1905; Rubens and Hollnagel; Leiden Communications; Pollitzer's Z. Elektrochem. papers.
- **Not settled:** whether formula (2) is printed on Z. Elektrochem. 17, 268.
- **Not found in the opened sources:** a printed platinum calibration formula for II; a statement that Nernst supervised Lindemann's doctorate (the chapter entry says so: confirm it from another source); Nernst's visit to Einstein in 1910 (chapter cross-over; not a matter for this task).
- **Machine text only:** A pp. 398-403, 408, 420-423, 428-434, 437-438 except the pictures and tables named as IMG; Festvortrag except pp. 74, 75, 79, 84, 86, 88; Eucken pp. 587-588; Lindemann p. 609; IV pp. 319-321.
- No illegible passage met.

## Sites and tools
- Opened: archive.org (metadata, machine text, page images of 2 Sitzungsberichte volumes, Annalen 36, 3 issues of Physikalische Zeitschrift); Exa search and fetch (found the HathiTrust record).
- Refused: HathiTrust page-image server, HTTP 403 (not tried another way); Google Books API, HTTP 429 with daily quota 0.
- Script: `code/ch38/step6-checks/coldmeasure/check_coldmeasure.py` (under 1 s, ends PASS, writes nothing); data `values.csv`.
- Picture candidates (public domain prints): A p. 398 figs. 1-3 (leaf 193); Eucken p. 586 fig. 1; III p. 308 curve figure (leaf 338); paper I p. 248 figs. 1-2 (leaf 290); Festvortrag p. 82 fig. 2.
