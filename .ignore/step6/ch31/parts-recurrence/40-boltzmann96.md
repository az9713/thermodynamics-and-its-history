## Boltzmann 1896, reply to Zermelo, read whole, IMG (result D:Boltzmann:R16)

### Head
- Title: "13. Entgegnung auf die wärmetheoretischen Betrachtungen des Hrn. E. Zermelo; von Ludwig Boltzmann."
- Annalen der Physik und Chemie (Wiedemann), vol. 57 (1896), pp. 773-784.
- Dateline, p. 784: "Wien, den 20. März 1896." Date of issue: not read on a page.
- Scan: https://archive.org/details/sim_annalen-der-physik_1896_57_4 ; printed p = leaf p - 589 (p. 773 = leaf 184, tested).

### Page map
- p. 773: "Schon Clausius, Maxwell u. A. haben wiederholt darauf hingewiesen, dass die Lehrsätze der Gastheorie den Charakter statistischer Wahrheiten haben." At the same places he stressed "dass der zweite Hauptsatz vom moleculartheoretischen Standpunkte ein blosser Wahrscheinlichkeitssatz ist." Footnote cites Wien. Sitzungsber. II 75 p. 67 (1877); 76 p. 373 (1877); 78 p. 740 (1878); the lecture of 29 May 1886; Nature 51 p. 413; Gastheorie p. 42 (1895). Zermelo's paper shows these works "nicht verstanden worden sind"; it is "den ersten Beweis, dass diesen Arbeiten in Deutschland überhaupt Aufmerksamkeit geschenkt wird". And: "Der von Hrn. Zermelo zu Anfang auseinander gesetzte Satz Poincaré's ist selbstverständlich richtig, aber dessen Anwendung auf die Wärmetheorie ist es nicht."
- p. 774: ordinate = H - H_min, "die sogenannte H-Curve". Order of limits: if (as in Gastheorie § 5) the number of molecules is first made infinite and only then the time large, the curve tends to the axis and Poincaré's theorem does not apply. If the time is infinite and the number large but finite, the curve runs nearly always close to the axis; rare humps ("Buckel"), "und zwar nimmt die Wahrscheinlichkeit eines Buckels mit wachsender Höhe desselben rapid ab". Zermelo's reading (approach to Maxwell only for singular states) "scheint mir nicht richtig"; example of a singular state that never becomes Maxwellian: all molecules on one line normal to the wall at both ends.
- p. 775: from a very high hump the state approaches Maxwell with enormous probability and stays near for an enormous time; in a still longer time higher humps and the old state return. "Hr. Zermelo hat daher vollständig recht, wenn er behauptet, dass die Bewegung im mathematischen Sinne eine periodische ist, aber, weit entfernt meine Sätze zu widerlegen, ist diese Periodicität vielmehr in vollster Harmonie mit denselben." The Maxwell distribution is not a singular one: the great majority of equally possible states have it.
- p. 776: footnote: for "equally possible" see the cited papers. First molecule: each place and each velocity component compatible with the energy equally probable. Comparisons: Gauss error law; 6000 dice throws. Return is "sogar zu erwarten".
- p. 777: a change of mechanics would follow only if Zermelo proved that the period is observable. Appendix gives the number; it claims no accuracy ("So wenig nun die im Anhange gegebene Rechnung irgend einen Anspruch auf Genauigkeit machen kann").
- p. 778: comparisons: water in detonating gas at room temperature; no molecule hitting a piston for one second; traces of reaction and the motion of very small bodies in gases are observed. Zermelo is like a dice player who concludes that the dice are false because 1000 ones in a row never came.
- p. 779: "Auch er ist nach den molecular-theoretischen Anschauungen lediglich ein Wahrscheinlichkeitssatz." Three cases: visible motion only (both directions equal); very many molecules (improbable to probable); single molecules (no direction to expect). The third "wurde noch niemals realisirt". Cites Helmholtz (Berl. Ber. 17 p. 172, 1884; p. 34, 1882, printed so) and quotes Gibbs, Trans. Conn. Acad. 3 p. 229 (1875): "The impossibility of an incompensated decrease of entropy seems to be reduced to an improbability."
- p. 780: result: with heat as molecular motion AND the assumption that the bodies we perceive are "jetzt gerade in einem sehr unwahrscheinlichen Zustande", one gets a theorem that agrees with the second law for all phenomena observed so far. Why they are in that state science cannot say, "ebenso wenig" as why there are phenomena at all. For very small bodies the theorem must fail.
- p. 781: the gas theory is not the theory of force centres. Conclusions about recurrence of the whole universe have no warrant. "Alle gegen die mechanische Naturanschauung erhobenen Einwände sind daher gegenstandslos und beruhen auf Irrthümern."
- pp. 782-783: appendix (below).
- p. 784: propositions that are theoretically only probability theorems are "praktisch mit Naturgesetzen gleichbedeutend".

### Appendix: the recurrence time, every input
| input (as printed) | value | page | check |
|---|---|---|---|
| vessel | 1 ccm of air at ordinary density | 782 | |
| molecules n | "eine Trillion" = 10^18 | 782 | German long scale; confirmed twice by b and by a. The later value near 2.7 x 10^19 per cm^3 is later (from memory, not checked), not his |
| initial speed, each | 500 m per second | 782 | |
| mean distance of neighbours | about 10^-6 cm | 782 | (10^-18 cm^3)^(1/3) = 10^-6 cm: agrees |
| position cell | cube of side 10^-7 cm around each centre | 782 | |
| velocity cell | cube of side 1 m (per second); a return means each component within 1 m | 782 | |
| collisions per molecule | 4 x 10^9 per second | 782 | |
| collisions in the gas, b | 2 x 10^27 per second | 782 | 10^18 x 4 x 10^9 / 2 = 2 x 10^27: agrees |
| largest speed of one molecule, a | 500 x 10^9 m per second | 783 | all energy on one molecule: 500 x sqrt(10^18): agrees. It exceeds the speed of light about 1700 times; no limit was known |

Printed count of velocity cells (p. 783):
N = (4 pi)^(n-1) * int_0^a v_1^2 dv_1 int_0^sqrt(a^2 - v_1^2) v_2^2 dv_2 ... int_0^sqrt(a^2 - v_1^2 - ... - v_(n-2)^2) v_(n-1)^2 dv_(n-1)
= pi^((3n-3)/2) a^(3(n-1)) / (2*3*4...[3(n-1)/2])  (n odd)
= 2 (2 pi)^((3n-4)/2) a^(3(n-1)) / (3*5*7...3(n-1))  (n even).
- Check: N is the volume of a ball of dimension 3(n-1) and radius a. Both printed forms are correct (script).
- Each cell lasts 1/b s on average; all are passed in N/b s. Then n-1 molecules have their old velocity cell. The direction of the last molecule is free and no position is fixed; for the positions the number must be multiplied by a second one "von ähnlicher Grössenordnung".
- Printed result: N/b has "viele Trillionen Stellen" (many times 10^18 decimal digits). No numeral is printed for the time.
- Recomputed: log10 N = 9.23 x 10^18; division by b removes only 27.3. So N/b is near 10^(9.23 x 10^18) seconds: 9.2 trillion digits. Agrees. The unit of time (seconds or years) does not change the digit count at this accuracy.
- Positions (own estimate of the second factor): 10^21 cells of side 10^-7 cm in 1 cm^3, per molecule, gives 2.1 x 10^19 more digits, 2.3 times the velocity exponent.
- Comparison as printed: every fixed star visible in the best telescope with as many planets as the Sun, each planet with the population of the Earth, each person living a trillion years: the sum of seconds has "noch lange nicht funfzig Stellen". He prints no values for the stars, planets or population. With 10^9 stars, 10 planets, 1.5 x 10^9 people (own values): about 5 x 10^44, 45 digits.
- Last comparison (p. 784): equal speeds, fairly uniform positions: nearly Maxwellian after 10^-8 s ("einhundertmilliontel Secunde"), 40 collisions per molecule (own arithmetic).

### What the estimate does and does not show
- It assumes that the gas passes every velocity cell once before it repeats one. Poincaré's theorem gives no such thing and gives no time. The printed words are that by the theorem the old state "braucht ... nicht früher wiederzukehren": the theorem does not force an earlier return. So the estimate is not a proof that the time is this long; it shows that the theorem alone cannot show a conflict with observation.
- It counts cells, not their probabilities.
- In January 1897 Boltzmann himself calls the number a "numerische obere Grenze" for the return time (Wien. Ber. 106; reprint p. 595; section 5c). By his theorem, such a bound holds for some states of a region, not for one given gas state.

### Chain of R16

Label: model of the time (probability theorem plus assumed present state); the recurrence time is an approximation (order of the digit count, velocity cells only).
1. Recurrence is granted (p. 773, p. 775). 2. H-curve: finite n gives rare humps, so recurrence and "H nearly always near its minimum" agree (pp. 774-775). 3. Most equally possible states are Maxwellian (pp. 775-776): this is the probability model, taken from the 1877-78 counting, not proved here. 4. Recurrence period far beyond observation (pp. 777, 782-783). 5. Second law = probability theorem plus the assumption of a present improbable state (pp. 779-780).
- Gaps: no proof that the fraction of time spent at a state equals its counting probability (ergodic question); no proof of the shape of the H-curve from the equations of motion.
- Step 5 row R16: confirmed. Addition: the estimate covers velocity cells only.
