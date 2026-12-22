## 5. Chain of each main result

### R3 (infinite energy; N)
1. Kinetic theory: each linear oscillation of a bound electron has mean energy (R/N)T [p134-a, p. 134]. Premise: equipartition; assumed from gas theory (proofs: chapter 35).
2. Planck: Ē_ν = L³ρ_ν/(8πν²) [p135-a], under the disorder assumption (footnote 2, p. 135). Input, not derived in the paper.
3. Both Ē are the same: ρ_ν = (R/N)(8πν²/L³)T [p136-a].
4. ∫0^∞ diverges. Needs resonators of all frequencies.
5. N: Planck's formula → (α/β)ν²T; equate coefficients [p. 137].
Gaps: step 2 is from another paper; step 1 applies statistical equilibrium with the gas to a resonator that also radiates. A PhD reader can check steps 3-5 at once. A modern proof adds: count of the cavity modes, 8πν²/c³ per volume and frequency (two polarisations), times kT per mode (classical canonical ensemble); the sum over modes diverges. See task `modes` for the count of 1905.

### R4 (volume dependence)
1. ρ(ν) fixes all observable properties (assumption, footnote 1 p. 137).
2. Frequencies separable without work or heat → S = v∫φ(ρ,ν)dν.
3. Maximum of S at fixed energy → ∂φ/∂ρ independent of ν; dE = T dS → ∂φ/∂ρ = 1/T.
4. Wien's law (limit, large ν/T) → φ, with φ(0) = 0.
5. Fixed E, ν, dν; v0 → v: S − S0 = (E/βν) lg(v/v0).
6. Boltzmann's principle in Einstein's form S − S0 = (R/N) lg W (assumptions: independent systems have product probabilities; C = R/N from gas theory).
7. Independent points: W = (v/v0)^n.
8. Compare 5-6 with 7: W = (v/v0)^{(N/R)(E/βν)}; so n = E/(Rβν/N).
Gaps: (a) step 6 applied to radiation: the thermodynamic entropy of a state with all energy in v is read as the probability of a spontaneous fluctuation; (b) the state in v is not the result of a physical compression (compression by mirrors changes ν; the paper keeps ν fixed); (c) n need not be an integer; (d) the independence of the quanta is read from the form of W, not shown; volume elements are independent (additivity of S in v). The algebra of steps 3-5 and 8 passes a sympy check.
What follows: in Wien's range, the volume dependence of the entropy equals that of n = E/hν independent points. What does not follow: that the radiation consists of localised particles, or anything outside Wien's range.
Exact modern statement (modern, not from the source): for thermal radiation in a band with M modes and mean occupation n̄, the number of quanta is negative binomial; for n̄ → 0 with M n̄ fixed it tends to a Poisson distribution. Given n, and for a part volume v much larger than λ³, each quantum is in v with probability v/v0, independently; P(all in v) = (v/v0)^n. A proof needs: canonical state of the quantised field, the Bose count over modes, the limit, and localised wave packets in a band. The script checks only the first limit, numerically.

### R5 (predictions)
Premise for all: emission and absorption act as if light consisted of quanta (new assumption, pp. 143-144).
- Stokes: one quantum in, energy conserved, ν2 ≤ ν1. Also yield proportional to intensity, no lower threshold.
- Photoelectric: one quantum → one electron; work P; Πε = (R/N)βν − P. So Π is linear in ν with slope h/e, independent of the substance and the intensity; electron number proportional to intensity.
- Ionisation: Rβν ≥ J; j = L/(Rβν).
Checkable by any physics reader. These are derivations of predictions, not measured findings.

## 6. Inputs from other persons

| Input | From | Citation as printed | Opened |
|---|---|---|---|
| Equal mean energies of molecules and electrons (footnote remark) | Drude | none | no |
| Ē_ν = L³ρ_ν/(8πν²) | Planck | "M. Planck, Ann. d. Phys. 1. p. 99. 1900." | no (chapter 33/34 reports) |
| Radiation formula, α, β | Planck | "M. Planck, Ann. d. Phys. 4. p. 561. 1901." | not by this task; ch34 reports give h = 6,55·10^-27, k = 1,346·10^-16 |
| Argument of § 3 | W. Wien | "in einer berühmten Arbeit" (no page) | no |
| ρ = αν³e^{−βν/T} | W. Wien | none | no |
| Principle S = f(W) | Boltzmann | none | no |
| Difficulties and data of the photoeffect | Lenard | Ann. 8, p. 169 u. 170; p. 165 u. 184, Taf. I Fig. 2; p. 150, p. 166-168 | yes, IMG |
| Voltages for cathodoluminescence | Lenard | Ann. 12, p. 469, 1903 | yes, IMG |
| Longest active wavelength for air 1,9·10^-5 cm | Lenard | none printed | no |
| Ionisation voltage of air ca. 10 V | J. Stark | "Die Elektrizität in Gasen p. 57. Leipzig 1902." | no |
| Stokes's rule | Stokes | none | no |

## 7. Step 5 rows

- **P4:** confirmed (title, Ann. 17, pp. 132-148, dates; pages now IMG). Addition: issued 9 June 1905.
- **E:Einstein:R3:** formula of § 1 confirmed on the image (p. 136). N = 6,17·10^23 confirmed (p. 137). Heading of § 2 and "Dies ist genau der von Hrn. Planck gefundene Wert" confirmed. Corrected: "without Planck's theory" → the print says "bis zu einem gewissen Grade unabhängig" (p. 136).
- **E:Einstein:R4:** formula confirmed (p. 139; printed with v, v0, lg). The quoted sentence is on p. 143; corrected: restore the parenthesis on Wien's range and "so, wie wenn". "Rβ/N = h" is a modern identification. "A statement about entropy, not a theory of light": correct for §§ 3-6; the introduction (p. 133) and §§ 7-9 do put forward an assumption about light.
- **E:Einstein:R5:** equation confirmed (p. 146), with a second molar form ΠE = Rβν − P'. Linear and intensity-independent: confirmed (pp. 146-147). Stokes (p. 144) and Lenard citations (p. 145: "p. 169 u. 170") confirmed. "Order of magnitude only": confirmed (p. 146). "The linear law was measured after 1911": not testable by this task (nothing after 1911 opened).
- **EVIDENCE line 2272, item 13:** confirmed that § 1 has the law with the factor 8π and the infinite total. Refine: no mode count; it is equipartition plus Planck's resonator relation.

## 8. Ledger entries

All translations in the ledger are by the agent.

### L36-Q01
- claim: Einstein signed the paper at Bern on 17 March 1905, and the Annalen received it on 18 March 1905.
- class: date
- source: Einstein, Über einen die Erzeugung ... Gesichtspunkt, Ann. d. Phys. (4) 17, 1905, p. 148; first printing.
- type: D
- quote: "Bern, den 17. März 1905." / "(Eingegangen 18. März 1905.)"
- translation: "Bern, 17 March 1905." / "(Received 18 March 1905.)"
- edition opened: https://archive.org/details/sim_annalen-der-physik_1905_17_1, n159, IMG
- limits: none

### L36-Q02
- claim: The issue with the paper was published on 9 June 1905.
- class: date
- source: Annalen der Physik (4) 17, Heft 1, 1905, cover.
- type: D
- quote: "(Ausgegeben am 9. Juni 1905.)"
- translation: "(Issued 9 June 1905.)"
- edition opened: same, n0 and n8, IMG
- limits: the publisher's printed date.

### L36-Q03
- claim: Einstein put forward the assumption that light energy consists of a finite number of localised energy quanta.
- class: content of a paper
- source: as L36-Q01, p. 133.
- type: D
- quote: "es besteht dieselbe aus einer endlichen Zahl von in Raumpunkten lokalisierten Energiequanten, welche sich bewegen, ohne sich zu teilen und nur als Ganze absorbiert und erzeugt werden können."
- translation: "it consists of a finite number of energy quanta localised at points of space, which move without dividing and can be absorbed and produced only as wholes."
- edition opened: same, n144, IMG
- limits: stated as an assumption ("Nach der hier ins Auge zu fassenden Annahme").

### L36-Q04
- claim: Einstein expected the wave theory to remain the description of purely optical phenomena.
- class: quote
- source: as L36-Q01, p. 132.
- type: D
- quote: "und wird wohl nie durch eine andere Theorie ersetzt werden."
- translation: "and will probably never be replaced by another theory."
- edition opened: same, n143, IMG
- limits: none

### L36-Q05
- claim: Einstein stated that classical resonators and radiation give no definite share of energy between aether and matter and an infinite total.
- class: content of a paper
- source: as L36-Q01, p. 136.
- type: D
- quote: "daß in unserem Bilde von einer bestimmten Energieverteilung zwischen Äther und Materie nicht die Rede sein kann."
- translation: "that in our picture there can be no question of a definite distribution of energy between aether and matter."
- edition opened: same, n147, IMG
- limits: from the parts of task `modes` (in work): Rayleigh issued 13 April and 18 May 1905, Jeans 27 April 1905, state the difficulty; no priority claimed.

### L36-Q06
- claim: Einstein credited the resonator equilibrium relation to Planck.
- class: use of work
- source: as L36-Q01, p. 135.
- type: D
- quote: "Hr. Planck hat für diesen Fall die Bedingung des dynamischen Gleichgewichtes abgeleitet"
- translation: "Mr. Planck has derived the condition of dynamical equilibrium for this case"
- edition opened: same, n146, IMG
- limits: a citation, not a meeting.

### L36-Q07
- claim: Einstein obtained Planck's value of N from the long-wave limit and called it independent of Planck's theory only to a certain degree.
- class: content of a paper
- source: as L36-Q01, pp. 136-137.
- type: D
- quote: "bis zu einem gewissen Grade unabhängig ist."
- translation: "is independent to a certain degree."
- edition opened: same, n147-n148, IMG
- limits: the printed α is 10 times too large.

### L36-Q08
- claim: Einstein announced a separate work on the "statistical probability" in Boltzmann's principle.
- class: quote
- source: as L36-Q01, p. 140.
- type: D
- quote: "Ich will in einer besonderen Arbeit zeigen, daß man bei Betrachtungen über thermische Vorgänge mit der sogenannten „statistischen Wahrscheinlichkeit“ vollkommen auskommt"
- translation: "I shall show in a separate work that in considerations on thermal processes the so-called 'statistical probability' is fully sufficient"
- edition opened: same, n151, IMG
- limits: whether and where it appeared was not tested.

### L36-Q09
- claim: Einstein concluded that dilute monochromatic radiation in Wien's range behaves thermodynamically as if it consisted of independent quanta Rβν/N.
- class: content of a paper
- source: as L36-Q01, p. 143.
- type: D
- quote: "Monochromatische Strahlung von geringer Dichte (innerhalb des Gültigkeitsbereiches der Wienschen Strahlungsformel) verhält sich in wärmetheoretischer Beziehung so, wie wenn sie aus voneinander unabhängigen Energiequanten von der Größe Rβν/N bestünde."
- translation: "Monochromatic radiation of low density (within the range of validity of Wien's radiation formula) behaves in heat-theoretic respect as if it consisted of mutually independent energy quanta of magnitude Rβν/N."
- edition opened: same, n154, IMG
- limits: range of Wien's law only.

### L36-Q10
- claim: Einstein called Lenard's 1902 paper pioneering and pointed to the difficulties it sets out for the continuous theory.
- class: judgement in print
- source: as L36-Q01, p. 145.
- type: D
- quote: "besonders große Schwierigkeiten, welche in einer bahnbrechenden Arbeit von Hrn. Lenard dargelegt sind."
- translation: "especially great difficulties, which are set out in a pioneering work of Mr. Lenard."
- edition opened: same, n156, IMG
- limits: one direction only; not a tie.

### L36-Q11
- claim: Einstein predicted a stopping potential linear in frequency with a slope that does not depend on the substance.
- class: content of a paper
- source: as L36-Q01, p. 146.
- type: D
- quote: "so muß Π, als Funktion der Frequenz des erregenden Lichtes in kartesischen Koordinaten dargestellt, eine Gerade sein, deren Neigung von der Natur der untersuchten Substanz unabhängig ist."
- translation: "Π, plotted against the frequency of the exciting light in Cartesian coordinates, must be a straight line whose slope is independent of the nature of the substance."
- edition opened: same, n157, IMG
- limits: a prediction; no datum of 1905 tests it.

### L36-Q12
- claim: Einstein compared one computed potential with Lenard's results as to order of magnitude.
- class: use of work
- source: as L36-Q01, p. 146.
- type: D
- quote: "welches Resultat der Größenordnung nach mit den Resultaten von Hrn. Lenard übereinstimmt."
- translation: "a result that agrees in order of magnitude with the results of Mr. Lenard."
- edition opened: same, n157, IMG
- limits: the frequency is that of the solar ultraviolet limit, not Lenard's sources.

### L36-Q13
- claim: Einstein named the test of the ionisation yield relation as of great importance.
- class: quote
- source: as L36-Q01, p. 148.
- type: D
- quote: "deren Prüfung durch das Experiment mir von großer Wichtigkeit zu sein scheint."
- translation: "whose test by experiment seems to me of great importance."
- edition opened: same, n159, IMG
- limits: none

### L36-Q14
- claim: Lenard measured that the initial velocities of the emitted electrons do not depend on the light intensity.
- class: content of a paper
- source: P. Lenard, Ueber die lichtelektrische Wirkung, Ann. d. Phys. (4) 8, 1902, p. 167; first printing.
- type: D
- quote: "jedoch nicht die mindeste Abhängigkeit der einen oder der anderen dieser Grössen von der Lichtintensität."
- translation: "but not the least dependence of either of these quantities on the light intensity."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1902_8_1, n176, IMG
- limits: Table X; author's bound 1 per cent.

### L36-Q15
- claim: Lenard preferred the view that the electrons' velocities come from motions inside the atoms and that light only triggers their release.
- class: content of a paper
- source: as L36-Q14, p. 170.
- type: D
- quote: "dass die Anfangsgeschwindigkeiten der ausgestrahlten Quanten überhaupt nicht der Lichtenergie entstammen"
- translation: "that the initial velocities of the emitted quanta do not come from the light energy at all"
- edition opened: same, n179, IMG
- limits: Lenard calls it the view that "for the present" seems nearer.

### L36-Q17
- claim: Einstein presented the argument of § 3 as taken from W. Wien.
- class: use of work
- source: as L36-Q01, p. 137.
- type: D
- quote: "Die folgende Betrachtung ist in einer berühmten Arbeit des Hrn. W. Wien enthalten und soll hier nur der Vollständigkeit halber Platz finden."
- translation: "The following consideration is contained in a famous work of Mr. W. Wien and shall find a place here only for completeness."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1905_17_1, n148, IMG
- limits: a citation, not a meeting; no title or page of Wien is printed.

### L36-Q18
- claim: Einstein named Boltzmann as the man who introduced into physics the principle that entropy is a function of probability.
- class: use of work
- source: as L36-Q01, p. 139-140.
- type: D
- quote: "des von Hrn. Boltzmann in die Physik eingeführten Prinzips, nach welchem die Entropie eines Systems eine Funktion der Wahrscheinlichkeit seines Zustandes ist."
- translation: "of the principle introduced into physics by Mr. Boltzmann, by which the entropy of a system is a function of the probability of its state."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1905_17_1, n150-n151, IMG
- limits: a citation, not a meeting; no work of Boltzmann is cited.

### L36-Q19
- claim: Einstein stated that Drude used the equality of the mean kinetic energies of molecules and electrons for the conductivity ratio of metals.
- class: use of work
- source: as L36-Q01, p. 133, footnote 1.
- type: D
- quote: "Mit Hilfe letzterer Voraussetzung hat Hr. Drude bekanntlich das Verhältnis von thermischem und elektrischem Leitungsvermögen der Metalle auf theoretischem Wege abgeleitet."
- translation: "With the help of the latter assumption Mr. Drude has, as is known, derived theoretically the ratio of the thermal and electrical conductivities of metals."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1905_17_1, n144, IMG
- limits: a citation, not a meeting; no work of Drude is cited.

### L36-Q20
- claim: Einstein took the smallest measured ionisation voltage of air from J. Stark.
- class: use of work
- source: as L36-Q01, p. 148.
- type: D
- quote: "Nach J. Stark ist die kleinste gemessene Ionisierungsspannung (an Platinanoden) für Luft ca. 10 Volt."
- translation: "According to J. Stark the smallest measured ionisation voltage (at platinum anodes) for air is about 10 volts."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1905_17_1, n159, IMG
- limits: a citation, not a meeting; Stark's book was not opened.

### L36-Q21
- claim: Einstein identified the inequality for the two frequencies as Stokes's rule.
- class: use of work
- source: as L36-Q01, p. 144.
- type: D
- quote: "Dies ist die bekannte Stokessche Regel."
- translation: "This is the well-known rule of Stokes."
- edition opened: https://archive.org/details/sim_annalen-der-physik_1905_17_1, n155, IMG
- limits: a citation, not a meeting; no work of Stokes is cited.

### L36-Q16
- claim: Lenard's paper was signed at Kiel in mid-March 1902, received on 17 March 1902 and issued on 29 April 1902.
- class: date
- source: as L36-Q14, p. 198 and cover.
- type: D
- quote: "Kiel, Mitte März 1902." / "(Eingegangen 17. März 1902.)" / "(Ausgegeben am 29. April 1902.)"
- translation: "Kiel, mid-March 1902." / "(Received 17 March 1902.)" / "(Issued 29 April 1902.)"
- edition opened: same, n207 and n0, IMG
- limits: none

## 9. Episode proposals

1. **A paper in March, printed in June.** Situation: Einstein signs at Bern, 17 March 1905 (p. 148). Work: §§ 1-6, pp. 133-144. Consequence: issue of 9 June 1905 (cover). Between the two, Rayleigh (13 April, 18 May) and Jeans (27 April) write in Nature (parts of task `modes`, in work). No document shows that either side saw the other.
2. **The same measurement, two readings.** Situation: Lenard, received 17 March 1902, finds no dependence of velocity on intensity (pp. 167-168) and proposes triggering (p. 170). Work: Einstein § 8, pp. 145-147. Consequence: a straight-line prediction, issued 9 June 1905. A later test is after 1911 (one labelled sentence; source not opened here).
3. No third episode: no dated next act was found in the pages of this task.

## 10. Not found, not opened, doubts

- Source of Lenard's 1,9·10^-5 cm: not identified (none printed), not searched.
- Not opened: Stark's book p. 57; Stokes 1852; Planck 1900 and 1901; Wien; Boltzmann; Drude; Lenard pp. 151-161, 171-174, 177-183, 185-197 (machine text searched only); Lenard's earlier Vienna paper; Jeans's papers before April 1905.
- Rayleigh and Jeans, 1905: dates and statements taken from the parts of task `modes` (its images), not re-read here.
- Not found: a signature of Rayleigh or Jeans in Einstein's paper (none on pp. 132-148); no statement of Einstein about an earlier view of his own.
- Doubts: (1) "lg" as natural logarithm and the CGS units are own readings; (2) whether the three misprints are in an errata list of the Annalen was not tested; (3) the α error could be a typesetting or a copying error, the print does not decide; (4) Lenard's plate was read for shape only.

## 11. Sites and tools

archive.org only (page images, djvu text, djvu XML, metadata); no refusal, no HTTP 429. User-Agent `research-script/1.0`. Python 3 with PIL and sympy. Check script: `code/ch36/step6-checks/quanta/check_quanta.py` (last line PASS). R = 8.31·10^7 erg/(mol K) and c = 3·10^10 cm/s in the script are modern values, not printed by Einstein. Images in the session scratch folder `ch36/quanta/`.
